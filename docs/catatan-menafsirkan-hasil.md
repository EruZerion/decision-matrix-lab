# Menafsirkan Hasil `compare_methods.py`

`scripts/compare_methods.py` menghitung dua metode MCDM pada dataset yang sama
(`MATRIKS`, `BOBOT`, `BENEFIT`) lalu mencetak hasil masing-masing metode secara
berurutan menurun. Dokumen ini menjelaskan arti angka yang muncul dan cara
membandingkannya tanpa salah tafsir.

## Apa yang dicetak

| Blok | Nilai | Rumus di kode | Rentang |
|---|---|---|---|
| `== SAW ==` | skor preferensi | `sum(v * BOBOT[i])` dari normalisasi `v/maks` (benefit) atau `min/v` (cost) | mendekati 0-1 |
| `== TOPSIS ==` | koefisien kedekatan (`ci`) | `d_minus / (d_plus + d_minus)` | 0-1 |

Kedua fungsi mengembalikan `list[Hasil]` yang sudah diurutkan menurun berdasarkan
`skor`, sehingga baris pertama adalah peringkat teratas.

## Hasil pada data bawaan

```text
== SAW ==
Laptop B       0.9000
Laptop A       0.7137
Laptop C       0.6702

== TOPSIS ==
Laptop B       0.7427
Laptop A       0.3479
Laptop C       0.2573
```

| Peringkat | SAW | TOPSIS |
|---|---|---|
| 1 | Laptop B (0.9000) | Laptop B (0.7427) |
| 2 | Laptop A (0.7137) | Laptop A (0.3479) |
| 3 | Laptop C (0.6702) | Laptop C (0.2573) |

## Yang boleh dan tidak boleh dibandingkan

- **Boleh:** urutan peringkat antar metode. Pada data bawaan keduanya sepakat
  `B > A > C`.
- **Jangan:** nilai absolut antar metode. Skor SAW adalah jumlah terbobot,
  sedangkan TOPSIS adalah rasio jarak ke solusi ideal; keduanya punya skala
  berbeda meski sama-sama mendekati 0-1.
- **Perhatikan:** selisih antar alternatif. TOPSIS pada contoh di atas memberi
  jarak yang jauh lebih lebar (0.74 vs 0.35) dibanding SAW (0.90 vs 0.71),
  sehingga urutan di TOPSIS lebih tegas terhadap data saat ini.

## Contoh kode membandingkan peringkat

```python
from scripts.compare_methods import saw, topsis

peringkat = lambda hasil: [h.nama for h in hasil]
print(peringkat(saw()))    # ['Laptop B', 'Laptop A', 'Laptop C']
print(peringkat(topsis())) # ['Laptop B', 'Laptop A', 'Laptop C']
```

Jalankan dari akar repo agar paket `scripts` dapat diimpor.

## Checklist

- [ ] Kedua metode dijalankan pada `MATRIKS`, `BOBOT`, dan `BENEFIT` yang sama
- [ ] Perbandingan dilakukan pada peringkat, bukan skor mentah antar metode
- [ ] Selisih skor antar alternatif ikut dicatat, bukan hanya urutannya
- [ ] Kesimpulan "metode sepakat" hanya ditulis jika urutan benar-benar identik
- [ ] Perubahan data diuji ulang sebelum menyimpulkan peringkat stabil
