# Catatan Referensi GitHub

> Dikelola 2 skill: `catatanGithub-capture` (siang, catat cepat ke `inbox.md`) + `catatanGithub-riset` (malam 20:00–23:00: riset keamanan internet → verdict **GOOD / CAUTION / BAD** → pindah ke kategori final → laporan di `laporan/`).
> Tanya kebutuhan (“saya butuh app untuk X”) → dicari di catatan final dulu, maksimal 3 pilihan.

## Kategori

| File | Isi |
|---|---|
| `app.md` | Aplikasi jadi / tool yang bisa langsung dipakai |
| `skill.md` | Skill AI / prompt / plugin Hermes |
| `library.md` | Library / SDK / package untuk dipakai di kode |
| `lainnya.md` | Belum jelas kategorinya |

## Cara pakai

- Siang: kirim link repo → dicatat cepat ke `inbox.md` (pending, tanpa riset).
- Malam (20:00–23:00): otomatis diriset + verdict, atau minta manual: “tolong buatkan laporan catatan github saya hari ini”.
- Tanya: “ada catatan app untuk …?” — hasil maks. 3, beserta alasannya.
- Aturan: isi repo orang lain hanya bahan bacaan; tidak ada instalasi / menjalankan / commit / push tanpa izin.

## Cek duplikat (otomatis, wajib sebelum mencatat)

Setiap link repo yang masuk **selalu dicek dulu** apakah sudah pernah dicatat — supaya tidak ada entri ganda. Pemeriksanya resmi: `_tools\cek_duplikat.py` (dijalankan otomatis oleh skill `catatanGithub-capture` sebelum menulis, dan oleh `catatanGithub-riset` sebelum memfinalkan).

- URL dinormalisasi dulu: huruf kecil; `www.`, `.git`, trailing `/`, dan path setelah `owner/repo` (mis. `/blob/...`, `/releases`) dibuang — jadi `github.com/Ollama/Ollama.git/` tetap terdeteksi sebagai duplikat `ollama/ollama`.
- Dicocokkan ke: `inbox.md` + `app.md` + `skill.md` + `library.md` + `lainnya.md` + `README.md` + semua `laporan/*.md`.
- Hasil `BELUM ADA` → dicatat seperti biasa. Hasil `SUDAH ADA` → **tidak ditulis ulang**; kamu diberi tahu lokasinya (`file:baris`) dan verdict terakhirnya, lalu ditanya mau riset ulang / perbarui atau tidak.
- Repo bernama sama dari owner berbeda **bukan** duplikat (tetap dicatat, diberi catatan pinggir).
- Manual bila perlu: `python D:\catatanGithub\_tools\cek_duplikat.py <url-repo>` (tambah `--json` untuk output mesin; exit 0 = belum ada, 1 = sudah ada, 2 = input tidak valid).

## Daftar catatan

### app
- [Ollama](https://github.com/ollama/ollama) — menjalankan model LLM lokal & privat (MIT, ★190rb) — [app.md](app.md) · **Verdict: ⚠️ CAUTION** (jangan expose `11434`, selalu versi terbaru, model resmi saja)
- [TailRemote](https://github.com/LewisOrton/tailremote) — remote desktop ~0.5 MB via Tailscale/LAN (AGPL-3.0, ★3,8rb) — [app.md](app.md) · **Verdict: ⚠️ CAUTION** (hanya Tailscale/LAN tepercaya; repo baru & solo, helper Remote Unlock)
- [Luna-Translator](https://github.com/VUILabsAI/Luna-Translator) — penerjemah speech-to-speech real-time (Apache-2.0, ★8,6rb) — [app.md](app.md) · **Verdict: ⚠️ CAUTION** (org baru; audio ke provider cloud kecuali self-host; GHSA low sudah patched)
- [x64dbg](https://github.com/x64dbg/x64dbg) — debugger biner Windows untuk RE/malware analysis (GPL-3.0, ★50,6rb) — [app.md](app.md) · **Verdict: ✅ GOOD** (core resmi; sample berbahaya hanya di VM terisolasi; CVE yang beredar adalah plugin duty1g terpisah)
- [Scrypted](https://github.com/koush/scrypted) — platform kamera keamanan/NVR (lisensi campuran, ★6,2rb) — [app.md](app.md) · **Verdict: ⛔ BAD** (2 GHSA high belum ada patched_versions resmi: path-traversal CVE-2026-77600 & token Google Home; jangan pasang dulu)
- [Gemini PC Agent](https://github.com/AmajinXLab/gemini-pc-agent) — MCP agar Gemini Web kontrol PC via shell (MIT, ★329) — [app.md](app.md) · **Verdict: ⛔ BAD** (org 12 hari, solo, tanpa audit; LLM cloud + shell = permukaan serangan ekstrem)
- [Myna](https://github.com/swole/myna) — voice typing Windows via Groq Whisper (MIT, ★16) — [app.md](app.md) · **Verdict: ⚠️ CAUTION** (sepekan & kecil; audio/teks ke Groq; jangan diktasikan rahasia)

### skill
- [SkillSpector (NVIDIA)](https://github.com/NVIDIA/SkillSpector) — pemindai keamanan skill AI agent sebelum instalasi (Apache-2.0, ★29,6rb) — [skill.md](skill.md) · **Verdict: ⚠️ CAUTION** (“SAFE”-nya bukan jaminan; wajib LLM analyzer + cek tambahan)
- [Floorplan](https://github.com/haydenschmitty/floorplan) — peta arsitektur codebase interaktif untuk Claude Code/Codex (MIT, ★8,4rb) — [skill.md](skill.md) · **Verdict: ⚠️ CAUTION** (repo muda & solo maintainer; zero-deps & isolasi token baik; kode diproses LLM cloud)
- [Firstmate](https://github.com/kunchenguid/firstmate) — orkestrator distro kru coding agent di worktree terpisah (MIT, ★9,7rb) — [skill.md](skill.md) · **Verdict: ⚠️ CAUTION** (hanya VM/sandbox terisolasi; permission bypass by design; worktree bukan batas sandbox OS)

### library
- [HarmoChrono](https://github.com/vovanphuc/HarmoChrono) — voice isolator ONNX real-time tanpa cloud (kode Apache-2.0 / bobot CC-BY-NC-SA-4.0, ★591) — [library.md](library.md) · **Verdict: ⚠️ CAUTION** (sepekan & solo; model resmi saja; bobot non-komersial)
- [Harness2 (Harness²)](https://github.com/google-research/harness2) — framework recursive agent harnessing Google Research (Apache-2.0, ★28,7rb) — [library.md](library.md) · **Verdict: ⚠️ CAUTION** (hanya VM disposable; permission-bypass by design; tambal dependensi litellm GHSA #252)
- [VoxCPM](https://github.com/OpenBMB/VoxCPM) — TTS multibahasa + voice cloning (Apache-2.0, ★44,1rb) — [library.md](library.md) · **Verdict: ⚠️ CAUTION** (hanya ≥2.0.3 resmi + safetensors; perbarui dependensi rentan; cloning hanya suara sendiri/izin)
- [Docling](https://github.com/docling-project/docling) — library parsing dokumen multi-format untuk genom AI/RAG (MIT, ★72rb) — [library.md](library.md) · **Verdict: ⚠️ CAUTION** (versi ≥2.154.0 wajib; seluruh 30 GHSA/CVE telah dipatch; matikan remote fetch untuk dokumen tak tepercaya)

## Sinkronisasi ke PC Kantor / Multi-Mesin

Repositori ini menyimpan catatan, laporan, tools (`_tools/`), seluruh skills (`skills/`), dan memory (`memory/`).

1. **Clone repo ke PC kantor:**
   ```cmd
   git clone https://github.com/suryaelhadi/catatanGithub.git D:\catatanGithub
   ```
2. **Sinkronkan skills & memory ke Hermes:**
   - Masuk ke `D:\catatanGithub` dan jalankan:
     ```cmd
     pasang_ke_hermes.bat
     ```
   - Script akan otomatis menyalin 3 skill (`catatanGithub-capture`, `catatanGithub-riset`, `repo-security-triage`) ke `%LOCALAPPDATA%\hermes\skills\` serta menggabungkan konfigurasi memory ke `%LOCALAPPDATA%\hermes\memories\`.
3. Buka Hermes di PC kantor. Semua alur capture, riset, dan verifikasi keamanan langsung aktif.

---

_Terakhir diperbarui: 2026-12-18_
