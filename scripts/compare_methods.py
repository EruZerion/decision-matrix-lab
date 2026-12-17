"""Bandingkan SAW dan TOPSIS pada dataset yang sama."""
from dataclasses import dataclass

MATRIKS = [
    # nama,         [harga(juta), ram, layar, baterai]
    ("Laptop A", [12, 16, 14, 50]),
    ("Laptop B", [15, 32, 15, 70]),
    ("Laptop C", [9, 8, 13, 45]),
]

BOBOT = [0.25, 0.30, 0.25, 0.20]
BENEFIT = [False, True, True, True]  # harga = cost


@dataclass
class Hasil:
    nama: str
    skor: float

    def __str__(self) -> str:
        return f"{self.nama:12} {self.skor:8.4f}"


def normalisasi_saw(matriks):
    baris = []
    for i in range(len(matriks[0][1])):
        kolom = [r[i] for _, r in matriks]
        baris.append((max(kolom), min(kolom)))
    hasil = []
    for nama, nilai in matriks:
        row = []
        for i, v in enumerate(nilai):
            maks, mini = baris[i]
            row.append(v / maks if BENEFIT[i] else mini / v)
        hasil.append((nama, row))
    return hasil


def normalisasi_topsis(matriks):
    pembagi = []
    for i in range(len(matriks[0][1])):
        kolom = [r[i] for _, r in matriks]
        akar = sum(x ** 2 for x in kolom) ** 0.5 or 1
        pembagi.append(akar)
    return [(nama, [v / pembagi[i] for i, v in enumerate(nilai)]) for nama, nilai in matriks]


def saw() -> list[Hasil]:
    hasil = [
        Hasil(nama, sum(v * BOBOT[i] for i, v in enumerate(norm)))
        for nama, norm in normalisasi_saw(MATRIKS)
    ]
    return sorted(hasil, key=lambda h: h.skor, reverse=True)


def topsis() -> list[Hasil]:
    terbobot = [
        (nama, [v * BOBOT[i] for i, v in enumerate(norm)])
        for nama, norm in normalisasi_topsis(MATRIKS)
    ]
    ideal, anti = [], []
    for i in range(len(BOBOT)):
        kolom = [r[i] for _, r in terbobot]
        ideal.append(max(kolom) if BENEFIT[i] else min(kolom))
        anti.append(min(kolom) if BENEFIT[i] else max(kolom))

    hasil = []
    for nama, nilai in terbobot:
        d_plus = sum((v - ideal[i]) ** 2 for i, v in enumerate(nilai)) ** 0.5
        d_minus = sum((v - anti[i]) ** 2 for i, v in enumerate(nilai)) ** 0.5
        ci = d_minus / (d_plus + d_minus) if (d_plus + d_minus) else 0
        hasil.append(Hasil(nama, ci))
    return sorted(hasil, key=lambda h: h.skor, reverse=True)


if __name__ == "__main__":
    for judul, fn in (("SAW", saw), ("TOPSIS", topsis)):
        print(f"== {judul} ==")
        for h in fn():
            print(h)
        print()
