# Bounty make.fun — Sum up 3 December's world news in one image

- Bounty: `news-image-20261203` — https://make.fun/bounty/news-image-20261203
- Total $100 untuk 50 tempat terbaik (1st $20, 2nd $12, 3rd $6, 4–10 $2,
  11–50 $1,20). Gratis. Escrow $100 USDC terkunci sejak 2 Des 2026 22:39 UTC.
- Tutup: **Sabtu 5 Des 2026 pukul 07.00 WIB** (Sat, Dec 5, 2026, 12:00 AM UTC).
  Diverifikasi dari halaman bounty 4 Des 2026 ~08:50 WIB.
- Cara nilai: AI judge membandingkan gambar dua-dua; 50 win rate tertinggi
  dibayar. Judge tidak punya news feed — menilai dari apa yang tampak di gambar.
- File di folder ini:
  - `main.py` — program entry (Python 3.13, PIL saja, tanpa network).
    Jalankan: `python3 main.py` → menulis `news-3-dec-2026.png` di folder ini
    dan, bila tersedia, `/output/entry.png` (byte sama).
  - `news-3-dec-2026.png` — hasil program, terverifikasi **1024x1024, 123 KB**
    (syarat: PNG/JPEG maks 1 MiB, 1024x1024). Dua run terverifikasi
    byte-identik (sha256 sama), memenuhi syarat determinisme bounty.
  - `LICENSE` — MIT (OSI-approved).

## Isi gambar — 6 berita 3 Des 2026 (terverifikasi, bukan karangan)

1. **KYIV** — Serangan Rusia ke mal Oasis di Obolon, Kyiv, tewaskan 4 orang,
   12+ luka; hari ketiga serangan siang berturut-turut; kedubes Jerman rusak
   sehari sebelumnya, Jerman memanggil duta besar Rusia.
   (Reuters, AP, AFP, AAP — 3 Des 2026)
2. **CHINA** — Kim Jong Un menutup kunjungan kenegaraan 1–3 Des ke China,
   yang pertama oleh pemimpin Korea Utara dalam 44 tahun (sejak Kim Il-sung
   1982); upacara + tembakan salvo 21x di Great Hall of the People, pembicaraan
   dengan Xi soal kerja sama ekonomi.
   (Wikipedia, CNN, AP, CSIS — 3 Des 2026)
3. **MAURITANIA** — Perahu pirogue dari Bargny, Senegal, sampai di Nouadhibou
   dengan ~176 penyintas setelah kehabisan makanan dan air; 100+ dikhawatirkan
   tewas; IOM melapor 2 Des, BBC 3 Des.
   (BBC, IOM, Reuters, AP — 3 Des 2026)
4. **INDIA** — Rajya Sabha mengesahkan 3 RUU 177–65: amandemen konstitusi
   ke-132 — reservasi 33% kursi untuk perempuan + perluasan kursi; Lok Sabha
   maks 550→850 kursi.
   (LawBeat, TBS News, Jagran Josh, ANI — 3 Des 2026)
5. **SUDAN** — UEA keluar dari Quad (AS, Arab Saudi, Mesir, UEA) yang
   memediasi perang Sudan, berlaku segera, diumumkan 2 Des; alasan tidak ada
   konsensus soal gencatan senjata dan transisi sipil.
   (Reuters via CNBC Africa/BusinessDay, AP, Kemenlu UEA — 2–3 Des 2026)
6. **NEPAL** — Nepal menyatakan 3.915 orang hilang sejak banjir glasial
   26 Agu resmi meninggal (623 WNA dari 19 negara); total korban 5.366;
   aturan tunggu diubah dari 12 tahun jadi ~6 minggu.
   (CNN, AP, Reuters — 3 Des 2026)

## Yang masih dibutuhkan untuk submit (BELUM dikirim)

1. Repo GitHub publik baru atas nama becaxbento52 berisi `main.py`,
   `news-3-dec-2026.png`, `LICENSE` (dan README ini) — dibuat setelah bounty
   dibuka (2 Des), main.py di root. Belum dibuat/diupload.
2. **Transcript sesi AI yang membangun entry ini** — bounty ini MEWAJIBKAN
   transcript coding-agent diupload di setiap submission (berbeda dengan
   bounty nonogram yang tidak mewajibkan). Transcript harus disimpan sejak
   awal build.
3. Submit di halaman bounty memakai dompet Solana @becax-182 yang sudah
   tertaut (tanda tangan "make.fun entry v1", berlaku 10 menit) — hanya bisa
   dilakukan user/pemilik dompet, bukan asisten.

Catatan jujur: bounty 29 Nov yang sama menarik 14.739 entri dan hanya 50
besar yang dibayar; bounty ini sudah punya entri dengan judge win rate
92–96%. Ini peluang paralel kecil, bukan penghasilan yang bisa diandalkan.
Jalur utama tetap nonogram (tutup 4 Des 19:00 WIB) dan DM UMKM.
