# Membangun Matriks Keputusan

Matriks keputusan adalah tabel yang mencantumkan alternatif baris dan kriteria kolom, siap untuk analisis seperti TOPSIS atau Weighted Sum Model.

## Struktur

| Alternatif | Harga | Kualitas | Waktu Pengiriman | Dukungan |
|---|---|---|---|---|
| Vendor A | 10.000.000 | 8 | 7 hari | Baik |
| Vendor B | 12.000.000 | 9 | 5 hari | Sangat Baik |
| Vendor C | 8.000.000 | 6 | 10 hari | Cukup |

Setiap baris = satu alternatif, setiap kolom = satu kriteria yang dievaluasi.

## Langkah pembuatan

1. Daftarkan semua alternatif yang akan dibandingkan
2. Tentukan kriteria penilaian dan satuan masing-masing
3. Isi nilai aktual untuk setiap pasang alternatif-kriteria
4. Tandai kriteria mana yang jenisnya benefit (semakin tinggi semakin baik) dan mana yang cost (semakin rendah semakin baik)
5. Normalisasi lalu terapkan bobot sebelum perankingan

## Contoh kode (JavaScript)

```javascript
function buildMatrix(alternatives, criteria, values) {
  return alternatives.map((alt, i) => ({
    name: alt,
    scores: criteria.map((c, j) => values[i][j])
  }));
}
```

## Checklist

- [ ] Setiap alternatif punya baris sendiri
- [ ] Setiap kriteria punya kolom sendiri dan satuan tertulis
- [ ] Jenis kriteria (benefit / cost) telah ditandai
- [ ] Tidak ada sel kosong di dalam matriks
- [ ] Nilai telah divalidasi sebelum disimpan
