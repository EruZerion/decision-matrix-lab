# Perbedaan Normalisasi (SAW vs TOPSIS)

## Keterangan
Script `compare_methods.py` menjalankan dua metode normalisasi berbeda pada data laptop:

- **SAW (Weighted Sum Model)**: normalisasi min-max per kriteria: 
  - benefit → nilai / maksimum
  - cost → minimum / nilai
  
- **TOPSIS**: normalisasi vektor Euclidean per kriteria:
  - setiap kolom dibagi dengan norm kolom sqrt(sum(x^2))

## Data contoh (MATRIKS)
| Alternatif | Harga | Ram | Layar | Baterai |
|---|---|---|---|---|
| Laptop A | 12 | 16 | 14 | 50 |
| Laptop B | 15 | 32 | 15 | 70 |
| Laptop C | 9 | 8 | 13 | 45 |

BOBOT = [0.25, 0.30, 0.25, 0.20] (jumlah 1.00)
BENEFIT = [false, true, true, true] (harga = cost, others = benefit)

## Hasil normalisasi (contoh)
SAW:
- Harga: A=0.75, B=0.60, C=1.00
- Ram: A=0.50, B=1.00, C=0.25
- Layar: A=0.933, B=1.000, C=0.867
- Baterai: A=0.514, B=0.721, C=0.463

TOPSIS:
- Harga: A=0.566, B=0.707, C=0.424
- Ram: A=0.436, B=0.873, C=0.218
- Layar: A=0.576, B=0.617, C=0.535
- Baterai: A=0.515, B=0.721, C=0.464

*(Perhatikan perbedaan: SAW menggunakan min-max per kriteria, TOPSIS menggunakan jarak Euclidean per kriteria.)*

## Implementasi Python (kode compare_methods.py)
```python
def normalisasi_saw(matriks): ...
def normalisasi_topsis(matriks): ...
```

## Checklist
- [ ] Pilih kriteria yang benar (benefit/cost)
- [ ] Hitung maksimum/minimum per kriteria
- [ ] SAW: value/max jika benefit, min/value jika cost
- [ ] TOPSIS: Euclidean norm per kolom, lalu divide
- [ ] Jumlah bobot = 1.00
