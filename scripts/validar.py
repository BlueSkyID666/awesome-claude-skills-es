#!/usr/bin/env python3
"""Valida las skills de skills/: frontmatter, límites de claude.ai y secretos.

Uso: python3 scripts/validar.py [carpeta-de-skill ...]   (sin argumentos: todas)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "skills"
MAX_DESCRIPCION = 200
MAX_ARCHIVOS = 200
MAX_BYTES = 1_000_000
NOMBRE_VALIDO = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
SECRETOS = [
    (re.compile(r"sk-[A-Za-z0-9_-]{20,}"), "clave tipo sk-"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "clave de AWS"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"), "token de GitHub"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "clave privada"),
    (re.compile(r"https?://(bit\.ly|tinyurl\.com|t\.co|goo\.gl|cutt\.ly)/"), "enlace acortado"),
]


def frontmatter(texto: str) -> dict[str, str] | None:
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return None
    campos = {}
    for linea in m.group(1).splitlines():
        k, sep, v = linea.partition(":")
        if sep:
            campos[k.strip()] = v.strip().strip("\"'")
    return campos


def errores_de(skill: Path) -> list[str]:
    md = skill / "SKILL.md"
    if not md.exists():
        return ["falta SKILL.md"]
    fm = frontmatter(md.read_text(encoding="utf-8", errors="replace"))
    if fm is None:
        return ["SKILL.md debe empezar con el bloque --- name / description ---"]
    errores = []
    nombre, desc = fm.get("name", ""), fm.get("description", "")
    if nombre != skill.name:
        errores.append(f"name ({nombre!r}) debe ser igual a la carpeta ({skill.name!r})")
    if not NOMBRE_VALIDO.fullmatch(skill.name):
        errores.append("el nombre va en minúsculas, números y guiones")
    if not desc:
        errores.append("falta description")
    elif len(desc) > MAX_DESCRIPCION:
        errores.append(f"description tiene {len(desc)} caracteres (máximo {MAX_DESCRIPCION})")
    archivos = [p for p in skill.rglob("*") if p.is_file()]
    if len(archivos) > MAX_ARCHIVOS:
        errores.append(f"{len(archivos)} archivos (máximo {MAX_ARCHIVOS})")
    for p in archivos:
        rel = p.relative_to(skill)
        if p.stat().st_size > MAX_BYTES:
            errores.append(f"{rel} pesa más de 1 MB")
            continue
        texto = p.read_text(encoding="utf-8", errors="ignore")
        errores += [f"{rel}: parece contener {que}" for patron, que in SECRETOS if patron.search(texto)]
    return errores


def main(args: list[str]) -> int:
    skills = [Path(a).resolve() for a in args] or sorted(p for p in RAIZ.iterdir() if p.is_dir())
    fallos = 0
    for s in skills:
        errores = errores_de(s)
        print(f"{'✗' if errores else '✓'} {s.name}")
        for e in errores:
            print(f"    - {e}")
        fallos += bool(errores)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
