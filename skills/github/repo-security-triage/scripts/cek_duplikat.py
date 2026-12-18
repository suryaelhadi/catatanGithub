# Cek apakah repo sudah pernah dicatat di pohon catatan.
# Generalized duplicate-gate probe for repo note trees (see SKILL.md step 0).
#
# Pakai:
#   python cek_duplikat.py <url-repo>
#   python cek_duplikat.py --url https://github.com/owner/repo
#   python cek_duplikat.py "owner/repo"
#   python cek_duplikat.py --json <url-repo>
#   python cek_duplikat.py --root D:/catatanGithub <url-repo>
#
# Keluar:
#   0 = BELUM ada (aman dicatat)
#   1 = SUDAH ada (duplikat) — tampilkan lokasi kemunculan
#   2 = input tidak valid / bukan URL GitHub
#
# Normalisasi: huruf kecil, buang www., .git, trailing slash, dan path setelah owner/repo (deep link).
# Root dicari dari --root, lalu env CATATAN_GITHUB_ROOT, lalu parent dari folder script ini
# (script tinggal di <root>/_tools/), lalu cwd. File yang dipindai: inbox.md + file kategori +
# README.md + semua laporan/*.md. Bila tidak ada file catatan yang ditemukan, hasilnya adalah
# BELUM ADA dengan peringatan "tidak ada file catatan untuk dipindai" (bukan dianggap duplikat).
import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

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


def resolve_root(cli_root):
    """Cari root pohon catatan: --root > env CATATAN_GITHUB_ROOT > parent(_tools) > cwd."""
    candidates = []
    if cli_root:
        candidates.append(Path(cli_root))
    env_root = os.environ.get("CATATAN_GITHUB_ROOT")
    if env_root:
        candidates.append(Path(env_root))
    here = Path(__file__).resolve().parent
    # script di <root>/_tools/ atau <root>/scripts/ -> root adalah parent foldernya
    candidates.append(here.parent)
    candidates.append(Path.cwd())
    for c in candidates:
        try:
            if (c / "inbox.md").exists() or (c / "README.md").exists():
                return c
        except OSError:
            continue
    return candidates[0] if candidates else Path.cwd()


def scan_notes(root: Path):
    files = [root / f for f in SCAN_FILES if (root / f).exists()]
    for d in SCAN_DIRS:
        p = root / d
        if p.exists():
            files += sorted(p.rglob("*.md"))
    hits = {}  # (owner, repo) -> list Path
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


def locations_for(owner, repo, texts, root: Path):
    locs = []
    for fp, text in texts.items():
        for i, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            if "github.com/" in low:
                # ambil semua url di baris ini, normalisasi, cocokkan
                for m in re.finditer(r"https?://[^\s)\"'<>]+", line):
                    n = normalize_repo(m.group(0))
                    if n == (owner, repo):
                        locs.append(f"{fp.relative_to(root)}:{i}")
                        break
                    if n and n[1] == repo and n[0] != owner:
                        locs.append(f"{fp.relative_to(root)}:{i} (repo sama nama, owner lain: {n[0]})")
    return locs


def main(argv):
    ap = argparse.ArgumentParser(description="Cek duplikat repo di pohon catatan GitHub.")
    ap.add_argument("input", nargs="*", help="URL repo atau owner/repo")
    ap.add_argument("--url", dest="url", default=None, help="URL repo (alternatif)")
    ap.add_argument("--root", dest="root", default=None, help="Root pohon catatan (default: auto-detect)")
    ap.add_argument("--json", action="store_true", help="Output JSON mesin")
    args = ap.parse_args(argv[1:])
    raw_parts = [a for a in (args.input or [])]
    if args.url:
        raw_parts = [args.url] + raw_parts
    if not raw_parts:
        print("Pakai: python cek_duplikat.py <url-repo>  |  --json untuk output mesin", file=sys.stderr)
        return 2
    raw = " ".join(raw_parts)
    norm = normalize_repo(raw)
    root = resolve_root(args.root)
    if not norm:
        print(f"Input tidak valid / bukan repo GitHub: {raw!r}", file=sys.stderr)
        if args.json:
            print(json.dumps({"valid": False, "input": raw, "root": str(root)}))
        return 2
    owner, repo = norm
    hits, texts = scan_notes(root)
    key = (owner, repo)
    # pencocokan persis owner/repo; juga laporkan repo bernama sama dengan owner berbeda
    same_name_other_owner = sorted(k for k in hits if k[1] == repo and k[0] != owner)
    locs = locations_for(owner, repo, texts, root)
    duplicate = key in hits
    scanned_zero = len(texts) == 0
    result = {
        "valid": True,
        "owner": owner,
        "repo": repo,
        "url": f"https://github.com/{owner}/{repo}",
        "duplicate": duplicate,
        "locations": locs,
        "same_repo_name_other_owner": [f"{o}/{r}" for o, r in same_name_other_owner],
        "checked_at_files": len(texts),
        "root": str(root),
        "warning": "tidak ada file catatan untuk dipindai di root ini" if scanned_zero else None,
    }
    if args.json:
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
            if scanned_zero:
                print(f"Peringatan: tidak ada file catatan untuk dipindai di {root} — hasil BELUM ADA tidak terverifikasi.")
    return 1 if duplicate else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
