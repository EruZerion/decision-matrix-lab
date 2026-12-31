# AHP Panduan Implementasi

## Keterangan

AHP (Analisis Hierarki Pertimbangan Múltitude) adalah metode MCDM yang memecahkan keputusan dengan hierarki kriteria dan bobot. Script `compare_methods.py` hanya mengimplementasikan **SAW** dan **TOPSIS**; implementasi **AHP** belum ada. Berkas ini menyediakan panduan langkah demi langkah untuk membangun matriks, menentukan bobot, menghitung skor, dan melakukan analisis sensitivitas.

## Contoh Analisis

Pilih satu studi kasus (mis. pemilihan laptop) dengan data yang sama untuk TOPSIS, SAW, dan AHP. Tulis sumber data agar bisa diulang.

## Langkah Pembuatan

1. Daftarkan semua alternatif yang akan dibandingkan.
2. Tentukan kriteria penilaian dan satuan masing-masing.
3. Isi nilai aktual untuk setiap pasang alternatif-kriteria.
4. Tandai kriteria mana yang jenisnya **benefit** (semakin tinggi semakin baik) dan mana yang **cost** (semakin rendah semakin baik).
5. Normalisasi lalu terapkan bobot sebelum perankingan.
6. Hitung skor menggunakan formula AHP:
   - Matriks bobot (BOBOT): jumlah bobot = 1.00
   - Normalisasi: bagi nilai by max jika benefit, atau by min jika cost
   - Skor = (normalisasi × bobot)

## Hasil

Tabel hasil perbandingan per metode (TOPSIS, SAW, AHP) dengan skor relatif.

## Matriks Bobot Umum (BOBOT)

```
BOBOT = [0.25, 0.30, 0.25, 0.20]  # jumlah 1.00
BENEFIT = [false, true, true, true]  # harga = cost, lainnya = benefit
```

## Implementasi Python (contoh)

```python
def normalisasi_saw(matriks):
    ...

def normalisasi_topsis(matriks):
    ...

def normalisasi_ahp(matriks):
    # Implementasi AHP: hitung matriks normalisasi berdasarkan bobot
    ...
```

## Checklist

- [ ] Setiap alternatif punya baris sendiri
- [ ] Setiap kriteria punya kolom sendiri dan satuan tertulis
- [ ] Jenis kriteria (benefit / cost) telah ditandai
- [ ] Tidak ada sel kosong di dalam matriks
- [ ] Nilai telah divalidasi sebelum disimpan
- [ ] Implementasi AHP lengkap (sisipkan fungsi `normalisasi_ahp` dan `skor_ahp`)

## Referensi

- `scripts/lore_index.py` (untuk index markdown)
- `scripts/compare_methods.py` (SAW & TOPSIS)
- Laporan studi kasus di `docs/studi-kasus.md`
