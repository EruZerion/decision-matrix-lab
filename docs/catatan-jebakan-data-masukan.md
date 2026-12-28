# Jebakan Data Masukan pada `compare_methods.py`

Sebelum membandingkan SAW dan TOPSIS, pastikan matriks keputusan Anda aman. Dokumen ini
mencatat perilaku nyata skrip `scripts/compare_methods.py` ketika data masukan tidak ideal,
disertai cara mereproduksinya.

## Struktur data yang diharapkan

```python
MATRIKS = [
    # nama,         [harga(juta), ram, layar, baterai]
    ("Laptop A", [12, 16, 14, 50]),
]
BOBOT = [0.25, 0.30, 0.25, 0.20]   # diasumsikan total 1.00
BENEFIT = [False, True, True, True] # False = cost
```

| Asumsi implisit | Konsekuensi bila dilanggar |
|---|---|
| Semua baris punya jumlah kriteria sama | Kolom dihitung dari `matriks[0][1]`; baris lebih pendek/panjang menghasilkan nilai salah atau `IndexError` |
| `len(BOBOT) == len(BENEFIT) == jumlah kriteria` | Kriteria ekstra tidak terbobot; kriteria kurang memicu `IndexError` |
| Total bobot = 1 | Skor SAW membesar/mengecil, tetapi peringkat relatif tetap |
| Tidak ada nilai **0** pada kriteria *cost* | `normalisasi_saw` membagi `min / v` → `ZeroDivisionError` |
| Tidak ada kolom yang seluruhnya 0 | Normalisasi benefit `v / maks` juga bisa gagal |
| Kolom tidak seragam | Lihat kasus di bawah |

## Kasus terverifikasi

### 1. Nilai nol pada kriteria cost

```python
m1 = [("X", [0, 10, 10, 10]), ("Y", [5, 10, 10, 10])]
cm.normalisasi_saw(m1)
# ZeroDivisionError: division by zero
```

Harga 0 valid secara data, tetapi tidak aman untuk rumus `min / v`. Ganti dengan nilai
minimum kecil atau tangani nol secara eksplisit sebelum memanggil fungsi.

### 2. Semua kolom seragam

```python
cm.MATRIKS = [("X", [10, 10, 10, 10]), ("Y", [10, 10, 10, 10])]
# SAW    : X 1.0000, Y 1.0000
# TOPSIS : X 0.0000, Y 0.0000
```

Pada data seragam, nilai ideal dan anti-ideal TOPSIS sama sehingga `d_plus` dan `d_minus`
keduanya 0; skrip mengembalikan `ci = 0` (cabang `else`), bukan 0.5. SAW memberi 1.0000
karena setiap nilai dibagi maksimumnya sendiri. Artinya skor tidak bisa dipakai untuk
membedakan alternatif saat seluruh kriteria identik.

## Keluaran normal sebagai pembanding

```text
$ python scripts/compare_methods.py
== SAW ==
Laptop B       0.9000
Laptop A       0.7137
Laptop C       0.6702

== TOPSIS ==
Laptop B       0.7427
Laptop A       0.3479
Laptop C       0.2573
```

Peringkat sama, tetapi nilai tidak sebanding: skor SAW adalah jumlah terbobot, sedangkan
TOPSIS adalah closeness coefficient di rentang 0-1. Bandingkan **peringkat**, bukan angka.

## Checklist data masukan

- [ ] Setiap baris memiliki jumlah nilai sama dengan jumlah kriteria.
- [ ] `BOBOT`, `BENEFIT`, dan jumlah kriteria konsisten panjangnya.
- [ ] Total bobot sudah dicek (idealnya 1.00).
- [ ] Tidak ada nilai 0 pada kriteria cost; tidak ada kolom yang seluruhnya 0.
- [ ] Tidak ada dua alternatif dengan seluruh nilai identik.
- [ ] Perubahan `MATRIKS` dilakukan di salinan, bukan menimpa dataset contoh tanpa catatan.
- [ ] Kesimpulan diambil dari peringkat, bukan dari selisih angka antar metode.
