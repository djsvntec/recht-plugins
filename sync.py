#!/usr/bin/env python3
"""Holt die in plugins.txt gelisteten Plugins aus Klotzkette/claude-fuer-deutsches-recht
und baut daraus eine kleine Marketplace-Sammlung.

Aufruf: python3 sync.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

UPSTREAM = "https://github.com/Klotzkette/claude-fuer-deutsches-recht.git"
ROOT = Path(__file__).resolve().parent
LICENSE_FILES = ["LICENSE", "LICENSE-APACHE", "LICENSE-MIT", "NOTICE"]


def run(cmd, cwd=None):
    subprocess.run(cmd, cwd=cwd, check=True)


def wanted_plugins():
    names = []
    for line in (ROOT / "plugins.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            names.append(line)
    return names


def main():
    names = wanted_plugins()
    if not names:
        sys.exit("plugins.txt ist leer.")

    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "upstream"
        run(["git", "clone", "--quiet", "--depth", "1", "--filter=blob:none", "--sparse", UPSTREAM, str(src)])
        run(["git", "sparse-checkout", "set", "--no-cone", "/.claude-plugin/",
             *[f"/{n}/" for n in names], *[f"/{f}" for f in LICENSE_FILES]], cwd=src)

        upstream = json.loads((src / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        entries = {p["name"]: p for p in upstream.get("plugins", [])}

        missing = [n for n in names if n not in entries or not (src / n).is_dir()]
        if missing:
            sys.exit("Im Original nicht gefunden: " + ", ".join(missing))

        # Plugin-Ordner ersetzen
        for n in names:
            dest = ROOT / n
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(src / n, dest)

        # Plugins entfernen, die nicht mehr in plugins.txt stehen
        old = ROOT / ".claude-plugin" / "marketplace.json"
        if old.exists():
            for p in json.loads(old.read_text(encoding="utf-8")).get("plugins", []):
                if p["name"] not in names and (ROOT / p["name"]).is_dir():
                    shutil.rmtree(ROOT / p["name"])

        for f in LICENSE_FILES:
            if (src / f).exists():
                shutil.copy2(src / f, ROOT / f)

        marketplace = {
            "$schema": upstream.get("$schema", "https://json.schemastore.org/claude-code-marketplace.json"),
            "name": "recht-plugins",
            "description": "Persönliche Auswahl aus Klotzkette German Legal Skills (github.com/Klotzkette/claude-fuer-deutsches-recht), täglich synchronisiert.",
            "owner": {"name": "djsvntec"},
            "version": upstream.get("version", "0"),
            "plugins": [{**entries[n], "source": f"./{n}"} for n in names],
        }
        (ROOT / ".claude-plugin").mkdir(exist_ok=True)
        old.write_text(json.dumps(marketplace, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("Synchronisiert:", ", ".join(names), "| Stand", marketplace["version"])


if __name__ == "__main__":
    main()
