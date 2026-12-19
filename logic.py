def cek_ukuran(teks):
    # Mengembalikan (angka, pesan_error)
    teks = teks.strip()
    if teks == "":
        return None, "Ukuran tidak boleh kosong"
    if not teks.isdigit():
        return None, "Ukuran harus berupa angka bulat"
    angka = int(teks)
    if angka < 1 or angka > 5:
        return None, "Ukuran harus antara 1 sampai 5"
    return angka, ""


def cek_elemen(teks):
    # Mengembalikan (nilai, pesan_error)
    teks = teks.strip().replace(",", ".")
    try:
        nilai = float(teks)
    except ValueError:
        return None, "Elemen harus berupa angka"
    if nilai != nilai or nilai in (float("inf"), float("-inf")):
        return None, "Elemen harus berupa angka biasa"
    return nilai, ""


def hitung_matriks(matriks):
    # Menghitung total, rata-rata, dan nilai maksimum dengan perulangan
    total = 0
    jumlah = 0
    maksimum = matriks[0][0]
    for baris in matriks:
        for nilai in baris:
            total = total + nilai
            jumlah = jumlah + 1
            if nilai > maksimum:
                maksimum = nilai
    rata_rata = total / jumlah
    return total, rata_rata, maksimum


def format_angka(x):
    # Angka bulat ditampilkan tanpa desimal
    if x == int(x):
        return str(int(x))
    return str(round(x, 2))
