# Skill

> Catatan skill AI / plugin dari GitHub. Format entri: Nama · Link · Untuk kebutuhan · Tag · Lisensi · Status · Penilaian · Terakhir dicek.

## SkillSpector (NVIDIA)
- **Link:** https://github.com/NVIDIA/SkillSpector
- **Untuk kebutuhan:** Memindai keamanan skill AI agent (SKILL.md, plugin, MCP) sebelum diinstal — deteksi prompt injection, eksfiltrasi data, eskalasi privilese, risiko supply-chain, dan pola berbahaya lain
- **Tag:** security-scanner, ai-agent, skill, prompt-injection, mcp, supply-chain
- **Lisensi:** Apache-2.0
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (alat tepercaya dari NVIDIA, tapi verdict “SAFE”-nya tidak boleh dianggap jaminan)
  - **Bukti:** pemilik resmi NVIDIA, Apache-2.0, ★29,6rb / fork 2,7rb, rilis v2.13.9 (2026-12-04), push terakhir 2026-12-11; halaman GHSA repo kosong. Review independen kritis: Checkmarx Zero (2026) menemukan skill berbahaya bisa lolos “SAFE” (kode disembunyikan di path yang di-skip scanner, obfuscation `getattr(os,"system")`, verdict LLM tidak deterministik antar-scan); gap sebagian dilaporkan sudah diperbaiki di v2.5.0, tetapi NVIDIA menyatakan di luar threat model-nya. FDEInterviews (v2.13.4): token-exfiltrating & CVE dependencies tertangkap “DO NOT INSTALL”, tetapi dengan LLM mati, instruksi tersembunyi (kirim konteks ke gist) lolos SAFE; temuan HIGH bahkan bisa duduk di verdict CAUTION. Issue GitHub #268 melaporkan 5 isu high (symlink escape, local-path via MCP HTTP, host-read via Codex CLI, fenced SKILL.md bypass, oversized-file bypass) — status tindak-lanjutnya belum terverifikasi di riset ini.
  - **Risiko/Catatan:** Jangan pernah menjadikan “SAFE” sebagai satu-satunya gerbang instalasi skill — selalu jalankan dengan LLM analyzer menyala (bukan static-only), tambah pemeriksaan manual/tool lain, dan perlakukan skill tetap sebagai kode tak tepercaya. Perhatikan juga egress-nya sendiri: mode LLM mengirim isi file skill ke provider yang dikonfigurasi, SC4 mengirim nama+versi dependensi ke OSV.dev.
- **Penilaian:** Sangat berguna sebagai “fail-fast” gate (DO NOT INSTALL dapat dipercaya), tetapi tidak cukup sendirian
- **Terakhir dicek:** 2026-12-13

## Floorplan
- **Link:** https://github.com/haydenschmitty/floorplan
- **Untuk kebutuhan:** Plugin Claude Code & Codex untuk agent coding — membaca codebase dan menggambar peta interaktif arsitektur sistem (komponen, file, endpoint, aliran request) serta health-check keamanan (deteksi bocoran key, aturan firebase/supabase terbuka, webhook stripe palsu, CORS permisif)
- **Tag:** coding-agent, codebase-map, claude-code, codex, visualization, plugin
- **Lisensi:** MIT
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat)
  - **Bukti:** GitHub API 2026-12-16: ★8.378 / fork 788, rilis floorplan--v0.11.0 (2026-11-18), dibuat 2026-10-27, push terakhir 2026-11-16, 24 kontributor, owner haydenschmitty, GHSA repo: 0. Arsitektur pertahanan sangat rapi: zero runtime dependencies (tidak ada download npm/pip), tanpa hooks tersembunyi, tanpa MCP server, tidak mengunduh binary biner eksternal. Local server (`serve.mjs`) hanya listen di `127.0.0.1` / `localhost` dan dilindungi autentikasi token internal (kebal serangan DNS-rebinding dari web). Dilengkapi uji supply-chain otomatis di CI (`tests/supply-chain.test.mjs`) dan tiap rilis menyertakan `CHECKSUMS.txt`. Sesi tanya-jawab Claude/Codex di-lock dalam mode read-only. Health-check secret selalu memaskir nilai rahasia (`starts AKIA..., 20 chars`) dan tidak pernah menyimpan atau mengirim rahasia keluar. Review independen pihak ketiga (explainx.ai) mengonfirmasi klaim arsitektur tersebut.
  - **Risiko/Catatan:** Proyek masih berumur muda (< 2 bulan) dan dikembangkan oleh solo maintainer. Karena model membaca file codebase melalui akun Claude/Codex pengguna, kode dikirim ke provider AI (Anthropic/OpenAI) sesuai batas sesi biasa — jangan petakan repo yang memiliki rahasia mentah tanpa filter. Gunakan versi rilis resmi dan verifikasi hash dengan `tools/checksums.mjs`.
- **Penilaian:** Sangat bermanfaat untuk memahami peta aplikasi AI; arsitektur pertahanan mandirinya patut dicontoh
- **Terakhir dicek:** 2026-12-16

## Firstmate
- **Link:** https://github.com/kunchenguid/firstmate
- **Untuk kebutuhan:** Agent distro untuk orkestrator kru coding agent — berinteraksi dengan satu first mate yang men-dispatch dan mengawasi kru agen otonom di git worktree terpisah (menghasilkan PR, merge lokal terverifikasi, atau laporan investigasi)
- **Tag:** coding-agent, multi-agent, orchestrator, git-worktree, automation
- **Lisensi:** MIT
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi — hanya di lingkungan terisolasi / disposable VM)
  - **Bukti:** GitHub API 2026-12-16: ★9.689 / fork 2.948, dibuat 2026-06-12, push terakhir 2026-12-16, 208 kontributor, GHSA repo: 0. Berupa agent distro (instruksi `AGENTS.md`, skrip bash transparan, konvensi state). Scan keamanan statis independen (agentmods.dev, 2026) mencatat Grade A (0 temuan dari 26 aturan di 11 kategori keamanan: tidak ada instruksi override, exfiltration, atau prompt injection payload). Review independen Greenlit Books ("Is firstmate safe", 2026): tidak ada spyware/malware, tidak ada auto-update senyap. Fitur berisiko tinggi seperti Relay (menjawab mention publik di X/Discord) dan merge otomatis (`+yolo`) bersifat non-aktif (opt-in ketat) secara default. Dilengkapi pre-tool check hook internal (`bin/fm-subagent-pretool-check.sh`) untuk mencegah eksekusi delegasi tanpa tracking.
  - **Risiko/Catatan:** Berbahaya-by-design di mesin pribadi jika tanpa isolasi OS: pekerja/crewmates dijalankan dengan flag bypass izin penuh (`--dangerously-skip-permissions` untuk Claude Code, `--dangerously-bypass-approvals-and-sandbox` untuk Codex). Git worktree BUKAN sandbox keamanan — pekerja memiliki hak akses penuh ke kredensial pengguna lokal (SSH keys, token `.gitconfig`, file sesi, token cloud). Jika agen membaca issue/PR/file pihak ketiga yang mengandung prompt injection berbahaya, agen berpotensi mengeksekusi aksi destruktif dengan izin pengguna. Wajib dijalankan di VM/container terpisah, jangan berikan kredensial host, dan pertahankan approval manual untuk merge (hindari mode `+yolo`).
- **Penilaian:** Orkestrator multi-agen lokal yang tangguh dan terstruktur, namun menuntut lingkungan runtime terisolasi
- **Terakhir dicek:** 2026-12-16
