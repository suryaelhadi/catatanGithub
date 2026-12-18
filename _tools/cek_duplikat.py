# Cek apakah repo sudah pernah dicatat di D:\catatanGithub.
# Dipakai skill catatanGithub-capture (sebelum menulis ke inbox) dan skill catatanGithub-riset (sebelum memfinalkan entri).
#
# Pakai:
#   python cek_duplikat.py <url-repo>
#   python cek_duplikat.py --url https://github.com/owner/repo
#   python cek_duplikat.py "owner/repo"
#   python cek_duplikat.py --json <url-repo>
#
# Keluar:
#   0 = BELUM ada (aman dicatat)
#   1 = SUDAH ada (duplikat) — tampilkan lokasi kemunculan
#   2 = input tidak valid / bukan URL GitHub
#
# Normalisasi: huruf kecil, buang www., .git, trailing slash, dan path setelah owner/repo (deep link).
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent  # D:\catatanGithub
SCAN_FILES = ["inbox.md", "README.md", "app.md", "skill.md", "library.md", "lainnya.md"]
SCAN_DIRS = ["laporan"]


def normalize_repo(raw: str):
    """Kembalikan (owner, repo) huruf kecil, atau None jika bukan repo GitHub yang valid."""
    s = (raw or "").strip().strip("<>`\"'()[]{}| ")
    if not s:
        return None
    # bentuk owner/repo polos
    if "://" not in s and "/" in s and "." not in s.split("/")[0]:
        parts = [p for p in s.split("/") if p]
    else:
        u = urlparse(s if "://" in s else "https://" + s)
        host = (u.hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        if host != "github.com":
            return None
        parts = [p for p in u.path.split("/") if p]
    if len(parts) < 2:
        return None
    owner, repo = parts[0].lower(), parts[1].lower()
    if repo.endswith(".git"):
        repo = repo[:-4]
    # repo GitHub: owner 1-39 char alfanumerik/- ; repo boleh titik/underscore/strip
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,37}[a-z0-9])?", owner):
        return None
    if not re.fullmatch(r"[a-z0-9._-]+", repo) or repo in (".", ".."):
        return None
    return owner, repo


def find_repos_in_text(text: str):
    """Semua (owner, repo) dari URL github.com yang muncul di teks."""
    found = set()
    for m in re.finditer(r"https?://[^\s)\"'<>]+", text):
        n = normalize_repo(m.group(0))
        if n:
            found.add(n)
    return found


def scan_notes():
    files = [ROOT / f for f in SCAN_FILES if (ROOT / f).exists()]
    for d in SCAN_DIRS:
        p = ROOT / d
        if p.exists():
            files += sorted(p.rglob("*.md"))
    hits = {}  # (owner, repo) -> list lokasi "file:baris"
    texts = {}
    for fp in files:
        try:
            text = fp.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        texts[fp] = text
        for owner, repo in find_repos_in_text(text):
            hits.setdefault((owner, repo), []).append(fp)
    return hits, texts


def locations_for(owner, repo, texts):
    locs = []
    needle_repo = repo
    for fp, text in texts.items():
        for i, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            if "github.com/" in low:
                # ambil semua url di baris ini, normalisasi, cocokkan
                for m in re.finditer(r"https?://[^\s)\"'<>]+", line):
                    n = normalize_repo(m.group(0))
                    if n == (owner, repo):
                        locs.append(f"{fp.relative_to(ROOT)}:{i}")
                        break
                    if n and n[1] == needle_repo and n[0] != owner:
                        locs.append(f"{fp.relative_to(ROOT)}:{i} (repo sama nama, owner lain: {n[0]})")
    return locs


def main(argv):
    args = [a for a in argv[1:] if a not in ("--json",)]
    as_json = "--json" in argv
    if args and args[0] == "--url":
        args = args[1:]
    if not args:
        print("Pakai: python cek_duplikat.py <url-repo>  |  --json untuk output mesin", file=sys.stderr)
        return 2
    raw = " ".join(args)
    norm = normalize_repo(raw)
    if not norm:
        print(f"Input tidak valid / bukan repo GitHub: {raw!r}", file=sys.stderr)
        if as_json:
            print(json.dumps({"valid": False, "input": raw}))
        return 2
    owner, repo = norm
    hits, texts = scan_notes()
    key = (owner, repo)
    # pencocokan persis owner/repo; juga laporkan repo bernama sama dengan owner berbeda
    same_name_other_owner = sorted(k for k in hits if k[1] == repo and k[0] != owner)
    locs = locations_for(owner, repo, texts)
    duplicate = key in hits
    result = {
        "valid": True,
        "owner": owner,
        "repo": repo,
        "url": f"https://github.com/{owner}/{repo}",
        "duplicate": duplicate,
        "locations": locs,
        "same_repo_name_other_owner": [f"{o}/{r}" for o, r in same_name_other_owner],
        "checked_at_files": len(texts),
    }
    if as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        url = result["url"]
        if duplicate:
            print(f"SUDAH ADA (duplikat): {url}")
            for loc in dict.fromkeys(locs):
                print(f"  - {loc}")
            if same_name_other_owner:
                print("  repo bernama sama dari owner lain (BUKAN duplikat):")
                for s in result["same_repo_name_other_owner"]:
                    print(f"  - {s}")
        else:
            print(f"BELUM ADA (aman dicatat): {url}")
            if same_name_other_owner:
                print("Catatan: ada repo bernama sama dari owner lain:")
                for s in result["same_repo_name_other_owner"]:
                    print(f"  - {s}")
    return 1 if duplicate else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
