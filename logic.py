def hitung_total(harga: float, jumlah: int, diskon_persen: float = 0.0) -> dict:
    if harga < 0 or jumlah < 0:
        raise ValueError("Harga dan jumlah tidak boleh negatif.")
    if not (0 <= diskon_persen <= 100):
        raise ValueError("Diskon harus di antara 0 sampai 100.")

    subtotal = harga * jumlah
    potongan = subtotal * (diskon_persen / 100.0)
    total = subtotal - potongan
    return {
        "subtotal": subtotal,
        "potongan": potongan,
        "total": total,
    }
