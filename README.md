# Klasifikasi Batuk Kering dan Batuk Berdahak dari Rekaman Audio Berbasis Analisis Spektral

Proyek UAS Digital Signal Processing, S1 Sains Data Universitas Negeri Surabaya, Gasal 2026/2027.
Tema 2: *Discrete-time systems, including signal representations in both time and frequency domains*.

| Nama | Peran |
| --- | --- |
| Akmal Abiyu | Penyiapan dataset |
| Rajendra Alif | Laporan dan kode |
| Dentar | Animasi |

## Ringkasan

Rekaman batuk dari COUGHVID diubah menjadi sinyal waktu diskrit 16 kHz, lalu melewati tiga sistem:

1. **Pre-emphasis (FIR):** y[n] = x[n] − 0,97·x[n−1]
2. **Detektor envelope:** pengkuadratan diikuti moving average 20 ms, lalu segmentasi per batuk
3. **Filter bank Butterworth (IIR):** orde 4, pita 100–1000 Hz, 1–4 kHz, dan 4–7,5 kHz

Dari setiap rekaman diambil 26 fitur domain waktu dan domain frekuensi (termasuk MFCC). Fitur diuji dengan Mann–Whitney berkoreksi Bonferroni, lalu dipakai untuk klasifikasi dengan regresi logistik, SVM, dan random forest (stratified 5-fold CV). Terakhir, ketahanan model diuji terhadap derau pada SNR 20, 10, 5, dan 0 dB.

## Hasil utama (2.077 rekaman, 1.585 kering, 492 berdahak)

| Model | Balanced accuracy | Sensitivitas | Spesifisitas | AUC |
| --- | --- | --- | --- | --- |
| Regresi logistik | 0,643 | 0,652 | 0,635 | 0,681 |
| SVM (RBF) | 0,616 | 0,547 | 0,685 | 0,668 |
| Random forest | 0,545 | 0,134 | 0,956 | 0,654 |

- 7 dari 26 fitur berbeda signifikan. Fitur terkuat adalah jumlah puncak envelope (p = 2,8 × 10⁻¹⁷) dan durasi batuk.
- AUC bertahan di 0,67–0,70 sampai SNR 10 dB, lalu turun ke 0,58 pada 0 dB.

## Isi repositori

| Berkas | Isi |
| --- | --- |
| `DSP_Final.ipynb` | Notebook final (sudah berisi output) |
| `DSP_Minggu2_Progress.ipynb` | Notebook progres minggu 2 |
| `run_chunk.py` | Menjalankan notebook secara bertahap, dengan cache ekstraksi |
| `outputs_final/` | Hasil final (CSV dan `ringkasan.json`) |
| `outputs/` | Hasil awal minggu 2 (400 rekaman) |
| `dry_or_wet_EN_voice.mp4` | Video animasi penjelasan (bahasa Inggris) |
| `Logbook_UAS_DSP_Kelompok_Batuk.docx` | Logbook kelompok |

## Menjalankan

1. Unduh `public_dataset_v3.zip` (COUGHVID v3, [Zenodo](https://zenodo.org/records/7024894)), lalu ekstrak ke `data/coughvid/`. Notebook juga bisa mengunduhnya sendiri dari folder Google Drive kelompok.
2. Pasang dependensi: `pip install numpy pandas scipy scikit-learn librosa soundfile joblib matplotlib`. `ffmpeg` juga harus terpasang.
3. Jalankan `DSP_Final.ipynb`. Kalau waktu eksekusi dibatasi, gunakan `python run_chunk.py DSP_Final.ipynb 120` berulang kali sampai muncul `SELESAI SEMUA`.

## Rujukan

- Renjini, A., dkk. (2023). Time series and mel frequency analyses of wet and dry cough signals: A neural net classification. *Physica A*, 626, 129039. https://doi.org/10.1016/j.physa.2023.129039
- Orlandic, L., Teijeiro, T., & Atienza, D. (2021). The COUGHVID crowdsourcing dataset. *Scientific Data*, 8, 156. https://doi.org/10.1038/s41597-021-00937-4
