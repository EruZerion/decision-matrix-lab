# 🔍 Analisis Sensitivitas Perbandingan Metode MCDM

## Keterangan
Analisis sensitivitas menilai kestabilan hasil perbandingan metode MCDM (TOPSIS, SAW, AHP) terhadap perubahan bobot atau nilai data. Ini membantu memastikan keandalan keputusan.

## Contoh Analisis
Berikut contoh studi kasus dengan data:

| Metode   | Bobot A | Bobot B | Bobot C | Perbandingan Hasil |
|----------|---------|---------|---------|-------------------|
| TOPSIS   | 0.4     | 0.3     | 0.3     | A > B > C        |
| SAW      | 0.5     | 0.25    | 0.25    | A > C > B        |
| AHP      | 0.6     | 0.2     | 0.2     | A > B > C        |

Perubahan bobot A dari 0.4 menjadi 0.6 membuat perbandingan tetap konsisten (A > B > C), tetapi jika bobot B berubah menjadi 0.4, hasil bisa berubah menjadi C > B > A.

## Checklist
- [ ] Memahami pengaruh bobot terhadap hasil perbandingan
- [ ] Mampu membuat skenario sensitivitas (ubah 1-2 parameter)
- [ ] Mampu merumuskan dampak perubahan bobot pada perbandingan
- [ ] Memahami bahwa hasil sensitivitas menunjukkan stabilitas/kelemahan metode
- [ ] Memastikan analisis mencakup minimal 2 variasi nilai
