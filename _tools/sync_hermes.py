import os
import shutil
import sys
from pathlib import Path

def get_hermes_dir():
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        p = Path(local_app_data) / "hermes"
        if p.exists() or (Path(local_app_data)).exists():
            return p
    # Fallback to home dir
    home = Path.home()
    if (home / ".hermes").exists():
        return home / ".hermes"
    if (home / "AppData" / "Local" / "hermes").exists():
        return home / "AppData" / "Local" / "hermes"
    return home / ".hermes"

def merge_memories(src_file: Path, dst_file: Path, label: str):
    if not src_file.exists():
        print(f"[-] Berkas sumber {src_file.name} tidak ditemukan.")
        return

    dst_file.parent.mkdir(parents=True, exist_ok=True)
    
    src_content = src_file.read_text(encoding="utf-8")
    src_entries = [e.strip() for e in src_content.split("§") if e.strip()]

    dst_entries = []
    if dst_file.exists():
        dst_content = dst_file.read_text(encoding="utf-8")
        dst_entries = [e.strip() for e in dst_content.split("§") if e.strip()]

    added = 0
    for entry in src_entries:
        # Check if already present by exact match or first 40 chars
        key_snippet = entry[:40].strip()
        already_exists = any(key_snippet in existing for existing in dst_entries)
        if not already_exists:
            dst_entries.append(entry)
            added += 1

    if added > 0:
        new_content = "\n§\n".join(dst_entries) + "\n"
        dst_file.write_text(new_content, encoding="utf-8")
        print(f"[+] {label}: Berhasil menambahkan {added} entri baru ke {dst_file}")
    else:
        print(f"[*] {label}: Semua entri sudah ada di {dst_file} (tidak ada perubahan).")

def sync():
    root = Path(__file__).resolve().parent.parent
    hermes_dir = get_hermes_dir()
    print(f"=== Sinkronisasi Hermes ===")
    print(f"Sumber Catatan & Skill : {root}")
    print(f"Target Direktori Hermes : {hermes_dir}\n")

    # 1. Sync Skills
    skills_src = root / "skills"
    skills_dst = hermes_dir / "skills"
    skills_dst.mkdir(parents=True, exist_ok=True)

    skill_list = [
        ("catatanGithub-capture", skills_src / "catatanGithub-capture", skills_dst / "catatanGithub-capture"),
        ("catatanGithub-riset", skills_src / "catatanGithub-riset", skills_dst / "catatanGithub-riset"),
        ("github/repo-security-triage", skills_src / "github" / "repo-security-triage", skills_dst / "github" / "repo-security-triage"),
    ]

    print("--- 1. Sinkronisasi Skills ---")
    for name, s_path, d_path in skill_list:
        if s_path.exists():
            d_path.parent.mkdir(parents=True, exist_ok=True)
            if d_path.exists():
                shutil.rmtree(d_path)
            shutil.copytree(s_path, d_path)
            print(f"[+] Skill terpasang: {name} -> {d_path}")
        else:
            print(f"[-] Skill sumber tidak ditemukan: {s_path}")

    # 2. Sync Memories
    print("\n--- 2. Sinkronisasi Memory & User Profile ---")
    memories_src = root / "memory"
    memories_dst = hermes_dir / "memories"
    merge_memories(memories_src / "MEMORY.md", memories_dst / "MEMORY.md", "MEMORY")
    merge_memories(memories_src / "USER.md", memories_dst / "USER.md", "USER PROFILE")

    print("\n=== Sinkronisasi Selesai ===")
    print("Hermes di PC ini siap digunakan untuk catatanGithub!")

if __name__ == "__main__":
    sync()
