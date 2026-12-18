# Library

> Catatan library / SDK / package dari GitHub. Format entri: Nama · Link · Untuk kebutuhan · Tag · Lisensi · Status · Penilaian · Terakhir dicek.

## HarmoChrono
- **Link:** https://github.com/vovanphuc/HarmoChrono
- **Untuk kebutuhan:** Voice isolator/denoiser real-time streaming 16/48 kHz di CPU (<9 ms, ONNX murni tanpa PyTorch) untuk Voice AI/WebRTC — menekan suara orang lain, reverb, dan noise jalanan tanpa cloud/GPU
- **Tag:** voice-isolation, noise-suppression, onnx, realtime, webrtc, ai
- **Lisensi:** Kode Apache-2.0; bobot/model pra-latih CC-BY-NC-SA-4.0 (non-komersial, share-alike)
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat)
  - **Bukti:** GitHub API 2026-12-14: ★591 / fork 82, dibuat 2026-12-07, rilis v1.1.0 (2026-12-13), push terakhir 2026-12-13, kontributor hanya 1 (vovanphuc, akun 2020, 75 follower, 63 repo), GHSA: 0. README terverifikasi: arsitektur ONNX Opset-17 murni tanpa custom ops & tanpa runtime PyTorch; model dihosting di Hugging Face (v1.0 checkpoints). Pencarian publik untuk CVE/review independen spesifik repo ini tidak menghasilkan temuan — tidak ada bukti berbahaya, tetapi juga tidak ada audit pihak ketiga.
  - **Risiko/Catatan:** Repo sepekan & solo-author: menurunkan kepercayaan secara default. Risiko utama model AI: file `.onnx` dari Hugging Face dieksekusi oleh onnxruntime — hanya muat model dari revision/bucket resmi, verifikasi hash bila tersedia, dan sadari file INT8/INT4 custom-op (`com.microsoft::MatMulNBits`) memperluas permukaan parser. Lisensi bobot NC-SA: jangan dipakai komersial tanpa izin terpisah. Verdict bisa naik setelah ada adopsi/audit independen.
- **Penilaian:** Teknis menarik & tanpa cloud, tetapi masih harus dibuktikan sebelum GOOD
- **Terakhir dicek:** 2026-12-14

## Harness2 (Harness²)
- **Link:** https://github.com/google-research/harness2
- **Untuk kebutuhan:** Framework recursive agent harnessing (Google Research) — plug-and-play untuk mengoptimalkan harness agen secara rekursif (Propose–Probe–Compose) tanpa ground-truth feedback, mendukung eksekutor OpenCode/Codex dan benchmark JobBench/LAB/WorkBuddy-Bench
- **Tag:** agent-harness, ai-agent, google-research, benchmark, open-source
- **Lisensi:** Apache-2.0
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi — hanya di lingkungan terisolasi)
  - **Bukti:** GitHub API 2026-12-14: ★28.727 / fork 2.863, org google-research (sejak 2018, 19.658 follower), 11 kontributor, dibuat 2026-10-06, push terakhir 2026-11-02, tanpa rilis (tidak ada tag release), GHSA repo: 0. Review independen pihak ketiga memang ada dan bernada baik: Chibitek (2026-11-12, commit 6868817) PASS WITH NITS — tidak menemukan kode berbahaya, secret host di-strip, telemetry dimatikan untuk WorkBuddy; namun juga menegaskan bukan produk Google resmi yang didukung & tidak ikut Google OSS vulnerability rewards. Issue #252 (2026-12-04): review independen menemukan 5 kerentanan unik pada dependensi `litellm 1.95.0` (termasuk SSRF/eksfiltrasi kredensial proxy & privilege-escalation proxy-admin, reachable saat bridge LiteLLM berjalan) + `setuptools` build-time, dengan versi fix litellm 1.100.4 / setuptools 84.1.0.
  - **Risiko/Catatan:** Risiko utama bersifat desain-oleh-design: eksekutor agen berjalan dengan permission bypass (`--dangerously-skip-permissions` / `--dangerously-bypass-approvals-and-sandbox`), jaringan terbuka secara default (project sendiri mencatat Codex sempat mengunduh rubrik penilaian tanpa instruksi), workspace-limit OpenCode BUKAN isolasi OS. Syarat pakai yang diakui semua reviewer: VM/disposable sandbox, tanpa home directory & kredensial asli (SSH/cloud), API key khusus berbatas + billing alert, egress dibatasi dari host, dependensi dinaikkan melampaui GHSA #252, dan output agen diperlakukan sebagai untrusted. Tanpa syarat itu verdict turun ke BAD secara praktis.
- **Penilaian:** Kode dasar bersih & teraudit ringan, tetapi harness riset ini memang berbahaya-by-design di mesin pribadi biasa
- **Terakhir dicek:** 2026-12-14

## VoxCPM
- **Link:** https://github.com/OpenBMB/VoxCPM
- **Untuk kebutuhan:** Text-to-Speech tokenizer-free (VoxCPM2, 2B parameter) untuk generasi suara multibahasa (30 bahasa), voice design dari deskripsi teks, dan voice cloning — output audio 48kHz kualitas studio
- **Tag:** text-to-speech, voice-cloning, multilingual, ai, open-source
- **Lisensi:** Apache-2.0
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, dengan syarat)
  - **Bukti:** GitHub API 2026-12-14: ★44.099 / fork 5.033, org OpenBMB (sejak 2021, 7.675 follower, 94 repo), 28 kontributor, dibuat 2025-09-16, rilis 2.0.3 (2026-05-11), push terakhir 2026-11-09, GHSA repo: 0. Isu keamanan konkret ditemukan & sudah ditangani: LoRA `.ckpt/.pth` dimuat dengan `weights_only=False` (issue #267, risiko eksekusi pickle tak tepercaya) — rilis 2.0.3 memperbaikinya ke `weights_only=True` dan PR #249 menutup unpinned remote model download. Sisi lain, scan independen Pitauri (2026-11-23) memberi grade F/provisional karena 26 paket dependensi rentan (5 critical, 14 high; antara lain brotli CVE-2026-111497 CVSS 9.8 known-exploited, pillow/aiohttp/starlette) serta 8 unpinned Hugging Face downloads (CWE-494) — itu kondisi dependensi saat scan, bukan bukti backdoor.
  - **Risiko/Catatan:** Pakai hanya versi ≥2.0.3 dari sumber resmi, muat bobot safetensors (hindari `audiovae.pth` pickle bila tersedia alternatif safetensors), pin revision model Hugging Face, dan perbarui dependensi Python melampaui daftar Pitauri sebelum dipakai. Voice cloning membawa risiko penyalahgunaan suara orang lain (penipuan/implikasi hukum) — gunakan hanya suara sendiri/izin. Pemilik tepercaya menaikkan kepercayaan, tetapi rantai dependensi yang gemuk mencegah verdict GOOD hari ini.
- **Penilaian:** Project serius & responsif terhadap laporan keamanan; layak riset lanjutan setelah dependensi diperbarui
- **Terakhir dicek:** 2026-12-14

## Docling
- **Link:** https://github.com/docling-project/docling
- **Untuk kebutuhan:** Library & SDK parsing dokumen multi-format untuk generative AI — konversi PDF, DOCX, PPTX, XLSX, HTML, LaTeX, AsciiDoc, dan OCR ke representasi terpadu DoclingDocument, siap diekspor ke Markdown/JSON dan terintegrasi LangChain/LlamaIndex
- **Tag:** document-parsing, pdf, ocr, gen-ai, rag, open-source
- **Lisensi:** MIT
- **Status:** Referensi — belum diinstal/dicoba
- **Verdict keamanan: CAUTION** (untuk perangkat pribadi, gunakan rilis terbaru ≥2.154.0)
  - **Bukti:** GitHub API 2026-12-16: ★72.047 / fork 5.635, org docling-project (didukung IBM Research), rilis v2.159.1 (2026-12-16), dibuat 2024-07-09, 490 kontributor, GHSA repo: 30 advisory. Semua 30 advisory keamanan (termasuk CVE-2026-105742 s/d CVE-2026-105751 dan GHSA-73f3-fm24-hwwp) telah **100% dipatch resmi** oleh pengembang. Kerentanan yang telah ditutup meliputi: eksekusi arbitrary command via pemuatan file `.env` direktori kerja di CLI (GHSA-73f3-fm24-hwwp, patched di 2.154.0), path traversal file read via embedded ODF images (CVE-2026-105751, patched 2.120.3), SSRF & TOCTOU pada resource loader (CVE-2026-105743, patched 2.132.0), kebocoran token header pada remote redirect (CVE-2026-105742, patched 2.132.0), shell escape via Tectonic TikZ (CVE-2026-105744, patched 2.132.0), serta berbagai bounded limits untuk decompression bomb (ZIP, Tar, PPTX, XLSX, LaTeX). Rilis aktif saat ini (v2.159.1) sepenuhnya melampaui rentang rentan.
  - **Risiko/Catatan:** Parsing file biner dan dokumen kompleks (PDF, DOCX, LaTeX, XML) secara fundamental merupakan attack surface yang luas. Meskipun bug yang diketahui sudah diperbaiki: (1) Wajib gunakan versi terbaru (minimal ≥2.154.0, disarankan rilis mutakhir ≥2.159.1); (2) Jangan aktifkan `enable_remote_fetch` atau `enable_remote_services` saat memproses dokumen dari sumber publik tak tepercaya guna mencegah risiko SSRF atau kebocoran data; (3) Hindari menjalankan CLI docling di dalam folder repositori git tak dikenal yang memiliki file `.env` asing jika masih memakai versi lama.
- **Penilaian:** Library parsing dokumen paling komprehensif dan matang untuk RAG; tim pengembang sangat transparan dan responsif menangani CVE
- **Terakhir dicek:** 2026-12-16
