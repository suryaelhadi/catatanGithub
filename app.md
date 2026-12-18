# App

> Catatan aplikasi / tool jadi dari GitHub. Format entri: Nama · Link · Untuk kebutuhan · Tag · Lisensi · Status · Penilaian · Terakhir dicek.

## Ollama
- **Link:** https://github.com/ollama/ollama
- **Untuk kebutuhan:** Menjalankan model LLM secara lokal & privat (Llama, Qwen, Gemma, DeepSeek, dll); ada REST API di `localhost:11434` untuk dipakai aplikasi lain
- **Tag:** llm, lokal, ai, model, rest-api
- **Lisensi:** MIT
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat)
  - **Bukti:** pemilik perusahaan resmi di balik Ollama, MIT, ★190rb / fork 19,5rb, rilis terbaru v0.40.22 (2026-12-05), push terakhir 2026-12-13; halaman GHSA repo kosong tetapi database CVE publik mencatat banyak kerentanan lama yang sudah dipatch (dulu ada CVE-2026-42248/42249 di Windows terkait update senyap tanpa verifikasi tanda tangan, BSD/GGUF loader, path traversal `/api/pull` CVE-2026-103663, SSRF Pull API) — artinya tim aktif menambal, BUKAN bebas masalah. Review independen (audit privasi Dec 2026 + BetterClaw): model lokal hanya bicara ke 127.0.0.1, prompt tidak dikirim; tetapi server tetap menghubungi ollama.com saat start (metadata perangkat/versi, cek update tiap jam), dan fitur cloud/web-search mengirim prompt ke Ollama (klaim zero-retention, tidak ada training).
  - **Risiko/Catatan:** JANGAN expose port `11434` ke jaringan/internet (default 127.0.0.1 wajib dipertahankan) — banyak CVE RCE hanya tereksploitasi saat API terbuka; selalu pakai versi terbaru; model hanya dari registry resmi/tepercaya (model pihak ketiga bisa berbahaya); untuk lokal-murni aktifkan `OLLAMA_NO_CLOUD=1`.
- **Penilaian:** Sangat aktif; cocok sebagai backend AI lokal jika syarat di atas dipenuhi
- **Terakhir dicek:** 2026-12-13

## TailRemote
- **Link:** https://github.com/LewisOrton/tailremote
- **Untuk kebutuhan:** Alternatif AnyDesk/TeamViewer super ringan (~0.5 MB) — remote desktop host native macOS/Windows/Omarchy, dikontrol lewat browser langsung via Tailscale/LAN, tanpa relay server & tanpa akun
- **Tag:** remote-desktop, tailscale, webrtc, windows, macos, open-source
- **Lisensi:** AGPL-3.0
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat ketat)
  - **Bukti:** GitHub API 2026-12-14: ★3.836 / fork 293, dibuat 2026-12-02, rilis v2.0.0 (2026-12-12), push terakhir 2026-12-14, **kontributor hanya 1** (LewisOrton, akun sejak 2014, 118 follower). GHSA repo: 0 advisory. `SECURITY.md` pemilik mengklaim: mode Tailscale (default) semua signaling/media lewat tailnet WireGuard + WebRTC DTLS/SRTP, tanpa relay pihak ketiga & tanpa akun; klaim zero telemetry; mode LAN/VPN pakai token + rate-limit per IP + cookie HttpOnly/SameSite dan secara eksplisit melarang expose port LAN ke internet publik. **Tidak ditemukan review keamanan independen** — bukti keamanan saat ini hanya klaim pemilik + kode sumber AGPL.
  - **Risiko/Catatan:** Ini alat remote-desktop dengan helper istimewa (Windows Service / macOS LaunchDaemon untuk Remote Unlock/UAC) — artinya secara desain punya akses layar, input, dan unlock perangkat. Repo baru (12 hari) & solo-author, jadi belum ada rekam jejak untuk menurunkan risiko binary/tool istimewa. Syarat pakai: hanya mode Tailscale/LAN/VPN tepercaya, JANGAN port-forward/ekspos ke internet, prioritaskan build dari sumber + verifikasi, perlakukan Remote Unlock sebagai permukaan serangan utama.
- **Penilaian:** Desain peer-to-peer menjanjikan, tetapi terlalu baru & solo untuk verdict GOOD
- **Terakhir dicek:** 2026-12-14

## Luna-Translator
- **Link:** https://github.com/VUILabsAI/Luna-Translator
- **Untuk kebutuhan:** Penerjemah speech-to-speech simultan real-time (caption bilingual live + suara terjemahan) untuk Web/iOS/macOS/Android, berbasis Luna API/OpenAI Realtime/Gemini Live
- **Tag:** translator, speech-translation, realtime, ai, open-source
- **Lisensi:** Apache-2.0
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat)
  - **Bukti:** GitHub API 2026-12-14: ★8.574 / fork 95, dibuat 2026-10-28, rilis v0.3.3 (2026-12-11), 12 kontributor, org VUI Labs (akun org dibuat 2026-04-07, baru, 3 follower, 3 public repo). GHSA: 1 advisory low GHSA-w7vj-vf9m-5r9j (DoS slot sesi `/ws/translate` tanpa auth, ≤0.3.1, **patched 0.3.2**); rilis keamanan v0.1.4 memperbaiki GO-2026-6278 & GO-2026-6859; release menyediakan SHA256SUMS. `SECURITY.md` sendiri menyarankan binding loopback untuk lokal dan HTTPS + kontrol akses untuk deployment remote, kunci model hanya di backend. Pola patch menunjukkan tim responsif.
  - **Risiko/Catatan:** Secara desain audio/terjemahan dikirim ke provider eksternal (Luna API / OpenAI Realtime / Gemini Live) kecuali self-host BYOK — jangan bicara sensitif lewat jalur cloud. Org sangat baru meski bintang tinggi (pertahankan skeptisisme terhadap angka bintang). Deployment "single-workspace" bukan multi-tenant: jangan expose server tanpa HTTPS + autentikasi di depannya.
- **Penilaian:** Aktif & responsif terhadap advisory; layak sebagai referensi self-host, bukan verdict GOOD karena org baru + egress audio ke provider
- **Terakhir dicek:** 2026-12-14

## x64dbg
- **Link:** https://github.com/x64dbg/x64dbg
- **Untuk kebutuhan:** Debugger biner Windows open-source (user-mode) untuk reverse engineering & analisis malware — debug executable 32-bit/64-bit, tampilan disassembler/grafik/memory map, dan sistem plugin
- **Tag:** debugger, reverse-engineering, malware-analysis, windows, disassembler
- **Lisensi:** GPL-3.0
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: GOOD** (core x64dbg, untuk perangkat pribadi)
  - **Bukti:** GitHub API 2026-12-14: ★50.591 / fork 3.002, repo sejak 2015-04-11, org x64dbg sejak 2014 (1.166 follower, 78 repo), 100+ kontributor (API dibatasi 100), rilis 2026.05.27, push terakhir 2026-12-06, GHSA repo: 0 advisory pada core. CVE yang ditemukan di pencarian NVD (CVE-2026-107824 auth-bypass RCE & CVE-2026-107820 DoS) adalah milik **plugin pihak ketiga terpisah** `duty1g/x64dbg-mcp-server`, BUKAN core x64dbg — jangan dicampur. Project lama, komunitas besar, dan tujuan anti-malware-nya terdokumentasi luas.
  - **Risiko/Catatan:** GOOD ini hanya untuk core resmi dari GitHub/situs resmi (jangan dari mirror/snapshot tak resmi). Risiko melekat pada pemakaian, bukan pada tool: JANGAN menjalankan malware/sample tak dikenal di OS utama — gunakan VM terisolasi tanpa kredensial; plugin pihak ketiga (terutama yang membuka service jaringan/MCP seperti kasus duty1g di atas) dinilai terpisah dan versi lama plugin tersebut tidak aman.
- **Penilaian:** Referensi tepercaya untuk analisis biner/malware di lab terisolasi
- **Terakhir dicek:** 2026-12-14

## Scrypted
- **Link:** https://github.com/koush/scrypted
- **Untuk kebutuhan:** Platform terpadu untuk menghubungkan, mengelola, dan mengotomatisasi semua kamera keamanan — NVR/integrasi video performa tinggi dengan deteksi objek berbasis AI, peringatan cerdas, dan streaming latensi rendah real-time ke HomeKit/Google Home/Alexa
- **Tag:** security-camera, nvr, home-automation, ai-detection, streaming
- **Lisensi:** Campuran per direktori (LICENSE.md repo menyatakan lisensi bervariasi; sebagian bisa GPL) — SPDX GitHub: NOASSERTION
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: BAD** (untuk perangkat pribadi saat ini — jangan pakai dulu; simpan sebagai peringatan)
  - **Bukti:** GitHub API 2026-12-14: ★6.212 / fork 457, rilis v0.150.0 (2026-12-07), push hari ini, owner koush (Koushik Dutta, akun 2009, 8.458 follower) — pemilik tepercaya & aktif, BUKAN indikasi malware. Namun GHSA repo memuat 4 advisory: (1) **Critical** GHSA-fgj8-7r76-h852 unauth admin RPC → RCE, ≤0.146.1, patched 0.147.0; (2) **High belum patched** GHSA-mww4-37j3-rpj5 / CVE-2026-77600 unauth path traversal di `@scrypted/core` (≤0.143.0, `patched_versions` kosong di GitHub) — baca file host termasuk credential DB → token admin → RCE; (3) **High belum patched** GHSA-43rj-xgj2-8jj8 token stream Google Home mudah ditebak & tak kedaluwarsa (`@scrypted/google-home` ≤0.0.61, patched kosong) — akses kamera tanpa auth bila endpoint publik terjangkau; (4) GHSL-2023 XSS lama. Per 2026-12-14 GitHub masih mencantumkan patched kosong untuk dua advisory high tersebut, jadi perbaikan TIDAK boleh diasumsikan hanya karena ada rilis v0.150.0.
  - **Risiko/Catatan:** Scrypted memegang kredensial semua kamera + kemampuan install plugin npm (eksekusi kode) — server yang selalu menyala dengan endpoint `/public`. Verdict ini bisa naik menjadi CAUTION hanya setelah maintainer menerbitkan patched_versions untuk GHSA-mww4 & GHSA-43rj dan itu terverifikasi, ditambah pemakaian strictly LAN-only di perangkat/VLAN terdedikasi tanpa tunnel/port-forward. Sampai saat itu: jangan instal di perangkat pribadi utama.
- **Penilaian:** Produk legitimate & aktif, tetapi dua lubang high tanpa versi patched resmi membuatnya tidak layak untuk perangkat pribadi
- **Terakhir dicek:** 2026-12-14

## Gemini PC Agent
- **Link:** https://github.com/AmajinXLab/gemini-pc-agent
- **Untuk kebutuhan:** MCP server + dashboard admin lokal agar Gemini Web dapat mengontrol PC Windows/Linux secara aman — jalankan perintah shell, edit file, inspeksi UI, automasi browser, kelola Git, dengan guardrail keamanan granular
- **Tag:** mcp-server, pc-control, gemini, windows, linux, automation
- **Lisensi:** MIT
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: BAD** (untuk perangkat pribadi utama)
  - **Bukti:** GitHub API 2026-12-14: ★329 / fork 39, repo & org dibuat 2026-12-02 (12 hari), org 0 follower / 1 public repo, kontributor hanya 1, rilis melonjak ke v1.7.0 (2026-12-12), GHSA: 0. README: MCP server yang intinya memberi **LLM cloud (Gemini Web) kemampuan menjalankan shell, mengedit file, otomasi browser, dan mengelola Git** di PC pengguna, diakses lewat URL Tailscale `https://<host>.ts.net/<TOKEN>/mcp`; installer memakai `Invoke-WebRequest` untuk mengunduh `install-windows.ps1` + SHA256SUMS dari origin yang sama lalu `ExecutionPolicy Bypass`. Guardrail (preset `safe_coding`/`read_only`/`full_control`, dashboard localhost) adalah klaim pemilik — tidak ditemukan audit/review independen, GHSA, atau CVE.
  - **Risiko/Catatan:** Kombinasi terburuk untuk perangkat pribadi: org baru tak terverifikasi + kontrol shell jarak jauh oleh LLM cloud (rentan prompt-injection via konten web/file, kebocoran token, kompromi akun Gemini). Ketiadaan bukti malware bukanlah bukti aman untuk permukaan serangan sebesar ini. Jangan jalankan di PC utama; bila suatu hari dieksplorasi, hanya di VM disposable, profil read-only, token terdedikasi, tanpa kredensial asli — dan itu pun setelah ada audit independen.
- **Penilaian:** Ide berisiko tinggi dengan bukti kepercayaan hampir nol — disimpan sebagai peringatan, bukan kandidat pakai
- **Terakhir dicek:** 2026-12-14

## Myna
- **Link:** https://github.com/swole/myna
- **Untuk kebutuhan:** Voice typing gratis open-source untuk Windows (alternatif Wispr Flow) — tahan Ctrl+Win, bicara, lepas, teks bersih bertanda baca muncul di aplikasi apa pun; berjalan di free tier Groq (Whisper), ~20 MB RAM
- **Tag:** voice-typing, dictation, windows, speech-to-text, groq, open-source
- **Lisensi:** MIT
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat)
  - **Bukti:** GitHub API 2026-12-14: ★16 / fork 1, dibuat 2026-12-07, push terakhir & rilis v0.1.1 pada 2026-12-09, kontributor hanya 1 (swole, akun sejak 2014 tetapi 0 follower), GHSA: 0. README (dibaca langsung): Python/PySide6, global keyboard hook Ctrl+Win, audio dikirim ke Groq Whisper untuk transkripsi dan teks ke Groq (atau Anthropic bila pengguna menambahkan kunci sendiri) untuk cleanup, klaim tanpa server/akun/analytics, API key di Windows Credential Manager, history terenkripsi per akun Windows dengan opsi Private mode. Tidak ditemukan review independen khusus repo ini maupun bukti malware.
  - **Risiko/Catatan:** Project 1-minggu yang hampir tak dikenal — bukti kepercayaan sangat tipis. Secara desain audio & teks dikirim ke Groq (dan Anthropic bila diaktifkan): jangan diktasikan rahasia/kredensial, pahami kebijakan retensi provider, gunakan Private mode untuk konten sensitif. Keyboard hook + clipboard paste adalah permukaan yang harus disadari. Bila dicoba: build/periksa dari sumber, pakai API key milik sendiri, nonaktifkan history bila perlu.
- **Penilaian:** Arsitektur masuk akal & klaim privasi jelas, tetapi terlalu baru/kecil untuk verdict GOOD
- **Terakhir dicek:** 2026-12-14
