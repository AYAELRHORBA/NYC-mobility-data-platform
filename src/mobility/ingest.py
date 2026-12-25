"""Télécharge les fichiers sources et vérifie qu'ils sont utilisables.

Commande, depuis la racine du dépôt :
    python src/mobility/ingest.py

Un fichier téléchargé à la main et placé dans le bon dossier est seulement vérifié.

Résultats :
    data/bronze/           les fichiers bruts, jamais modifiés, ignorés par Git
    config/manifest.json   URL, date, taille, empreinte et nombre de lignes de chaque fichier
    docs/colonnes.md       colonnes et types de chaque fichier, pour les autres membres

Le script s'arrête avec le code 1 et un message clair si un lien ne marche plus
ou si le format d'un fichier a changé.
"""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import duckdb
import requests
import yaml

RACINE = Path(__file__).resolve().parents[2]
PAGE_TLC = "https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page"
ENTETES = {"User-Agent": "nyc-mobility-data-platform (projet etudiant)"}


class ErreurSource(Exception):
    """Problème sur un fichier source : lien, format ou contenu."""


def empreinte(chemin):
    """Calcule le SHA-256 : deux fichiers identiques ont la même empreinte."""
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        while bloc := f.read(1024 * 1024):
            h.update(bloc)
    return h.hexdigest()


def telecharger(url, destination):
    """Télécharge vers un fichier .part : un fichier incomplet n'est jamais utilisé."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporaire = destination.with_name(destination.name + ".part")
    try:
        with requests.get(url, stream=True, timeout=60, headers=ENTETES) as reponse:
            if reponse.status_code != 200:
                raise ErreurSource(
                    f"le lien répond avec le code HTTP {reponse.status_code}.\n"
                    f"    Lien : {url}\n"
                    f"    L'adresse a peut-être changé. Vérifier : {PAGE_TLC}"
                )
            attendu = int(reponse.headers.get("Content-Length", 0))
            recu = 0
            with open(temporaire, "wb") as f:
                for bloc in reponse.iter_content(1024 * 1024):
                    f.write(bloc)
                    recu += len(bloc)
                    if attendu:
                        print(f"\r    {recu / 1e6:.0f} / {attendu / 1e6:.0f} Mo", end="", flush=True)
            print()
    except requests.RequestException as e:
        raise ErreurSource(f"connexion impossible ou coupée ({type(e).__name__}).\n    Lien : {url}") from e
    return temporaire


def verifier_format(chemin, source):
    """Vérifie que le contenu est bien du Parquet, du CSV ou du PDF."""
    with open(chemin, "rb") as f:
        debut = f.read(5)
    signatures = {"parquet": b"PAR1", "pdf": b"%PDF"}
    signature = signatures.get(source["format"])
    if signature and not debut.startswith(signature):
        raise ErreurSource(f"le fichier reçu n'est pas au format {source['format']}. Lien : {source['url']}")


def lire_colonnes(chemin, source):
    """Renvoie [(colonne, type)] et le nombre de lignes. Rien n'est chargé en entier."""
    lecteur = "read_parquet" if source["format"] == "parquet" else "read_csv"
    try:
        with duckdb.connect() as con:
            colonnes = con.execute(f"DESCRIBE SELECT * FROM {lecteur}(?)", [str(chemin)]).fetchall()
            lignes = con.execute(f"SELECT count(*) FROM {lecteur}(?)", [str(chemin)]).fetchone()[0]
    except duckdb.Error as e:
        raise ErreurSource(f"fichier illisible : {str(e).splitlines()[0]}") from e
    colonnes = [(c[0], c[1]) for c in colonnes]
    manquantes = [c for c in source.get("colonnes_cles", []) if c not in dict(colonnes)]
    if manquantes:
        raise ErreurSource(
            f"le format a changé, colonnes introuvables : {', '.join(manquantes)}.\n"
            f"    Colonnes présentes : {', '.join(c for c, _ in colonnes)}"
        )
    return colonnes, lignes


def traiter(source, ancien, accepter):
    """Télécharge un fichier si besoin, le vérifie et renvoie sa fiche."""
    destination = RACINE / source["dossier"] / source["nom"]
    connu = ancien if ancien and ancien["url"] == source["url"] else None

    if destination.exists() and connu and empreinte(destination) == connu["sha256"]:
        print("    déjà présent et identique, rien à télécharger")
        return connu

    if destination.exists() and not connu:
        print("    fichier déjà dans le dossier : vérification sans téléchargement")
        temporaire = destination
        date = datetime.fromtimestamp(destination.stat().st_mtime, timezone.utc)
    else:
        temporaire = telecharger(source["url"], destination)
        date = datetime.now(timezone.utc)
    verifier_format(temporaire, source)
    sha = empreinte(temporaire)
    if connu and sha != connu["sha256"] and not accepter:
        raise ErreurSource(
            "le fichier publié est différent de la version utilisée par le groupe.\n"
            "    Le noter dans docs/decisions.md, puis relancer avec --accepter-nouvelle-version"
        )
    fiche = {"nom": source["nom"], "url": source["url"], "format": source["format"]}
    if source["format"] != "pdf":
        colonnes, fiche["lignes"] = lire_colonnes(temporaire, source)
        fiche["colonnes"] = [{"nom": n, "type": t} for n, t in colonnes]
    fiche["taille_octets"] = temporaire.stat().st_size
    fiche["sha256"] = sha
    if connu and sha == connu["sha256"]:
        fiche = connu  # même version que le groupe : on garde sa date d'origine
    else:
        fiche["telecharge_le"] = date.strftime("%Y-%m-%d %H:%M UTC")
    temporaire.replace(destination)
    return fiche


def ecrire_colonnes(fiches):
    """Écrit docs/colonnes.md, utile pour le mapping."""
    texte = ["# Colonnes des fichiers sources", "", "Fichier créé par `src/mobility/ingest.py`. Ne pas le modifier à la main.", ""]
    for f in fiches:
        if "colonnes" not in f:
            continue
        lignes = f"{f['lignes']:,}".replace(",", " ")
        texte += [f"## {f['nom']}", "", f"{lignes} lignes, {len(f['colonnes'])} colonnes", "", "| Colonne | Type |", "| --- | --- |"]
        texte += [f"| `{c['nom']}` | {c['type']} |" for c in f["colonnes"]] + [""]
    (RACINE / "docs").mkdir(exist_ok=True)
    (RACINE / "docs/colonnes.md").write_text("\n".join(texte), encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description="Télécharge et vérifie les fichiers sources.")
    parser.add_argument("--accepter-nouvelle-version", action="store_true")
    args = parser.parse_args()

    sources = yaml.safe_load((RACINE / "config/sources.yml").read_text(encoding="utf-8"))["fichiers"]
    chemin_manifeste = RACINE / "config/manifest.json"
    anciens = {}
    if chemin_manifeste.exists():
        anciens = {f["nom"]: f for f in json.loads(chemin_manifeste.read_text(encoding="utf-8"))["fichiers"]}

    fiches, erreurs = [], []
    for i, source in enumerate(sources, 1):
        print(f"[{i}/{len(sources)}] {source['nom']}")
        try:
            fiches.append(traiter(source, anciens.get(source["nom"]), args.accepter_nouvelle_version))
        except ErreurSource as e:
            print(f"    ERREUR : {e}")
            erreurs.append(source["nom"])

    if erreurs:
        print(f"\nÉCHEC : {len(erreurs)} fichier(s) en erreur : {', '.join(erreurs)}")
        print("Le manifeste n'a pas été modifié.")
        return 1

    chemin_manifeste.write_text(
        json.dumps({"fichiers": fiches}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    ecrire_colonnes(fiches)
    print("\nTerminé. Nombre de lignes :")
    for f in fiches:
        if "lignes" in f:
            print(f"    {f['nom']:<34}{f['lignes']:>12,}".replace(",", " "))
    return 0


if __name__ == "__main__":
    sys.exit(main())
