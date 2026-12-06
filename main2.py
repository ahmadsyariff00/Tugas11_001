"""
Tugas Praktikum Week 11
"""

# ====================== VARIABEL GLOBAL (SET) ======================
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}


# ====================== FUNGSI BANTU ======================
def bersihkan_teks(teks):
    """Cleaning: strip, lower, dan hapus tanda baca !, ?, ., dan ,"""
    teks = teks.strip()
    teks = teks.lower()
    for tanda in ["!", "?", ".", ","]:
        teks = teks.replace(tanda, "")
    return teks.strip()


def tampilkan_menu():
    print("\n" + "=" * 45)
    print("   ANALISIS ULASAN PENGGUNA APLIKASI (NLP)")
    print("=" * 45)
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")
    print("=" * 45)


# ====================== FITUR 1 ======================
def input_ulasan(daftar_ulasan):
    """Fitur 1: Input, cleaning, validasi, lalu simpan ke list."""
    ulasan = input("Masukkan kalimat ulasan: ")
    bersih = bersihkan_teks(ulasan)

    if bersih == "":
        print("[ERROR] Ulasan kosong setelah dibersihkan. Data tidak disimpan.")
        return

    daftar_ulasan.append(bersih)
    print(f"[OK] Ulasan tersimpan: \"{bersih}\"")
    print(f"Total ulasan tersimpan: {len(daftar_ulasan)}")


# ====================== FITUR 2 ======================
def analisis_sentimen(daftar_ulasan):
    """Fitur 2: Hitung skor positif & negatif memakai set global."""
    if len(daftar_ulasan) == 0:
        print("[ERROR] Belum ada ulasan. Silakan input ulasan terlebih dahulu (Menu 1).")
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in daftar_ulasan:
        for kata in ulasan.split():
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1

    print("\n--- HASIL ANALISIS SENTIMEN ---")
    print(f"Skor Positif : {skor_positif}")
    print(f"Skor Negatif : {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Ulasan cenderung NEGATIF")
    else:
        print("Ulasan cenderung NETRAL (skor positif dan negatif sama)")


# ====================== FITUR 3 ======================
def frekuensi_kata(daftar_ulasan):
    """Fitur 3: Hitung frekuensi kata dengan dictionary, tampilkan Top 3."""
    if len(daftar_ulasan) == 0:
        print("[ERROR] Belum ada ulasan. Silakan input ulasan terlebih dahulu (Menu 1).")
        return

    teks_gabungan = " ".join(daftar_ulasan)
    frekuensi = {}

    for kata in teks_gabungan.split():
        if kata in frekuensi:
            frekuensi[kata] += 1
        else:
            frekuensi[kata] = 1

    terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    print("\n--- TOP 3 KATA TERPOPULER ---")
    for peringkat, (kata, jumlah) in enumerate(terurut[:3], start=1):
        print(f"{peringkat}. \"{kata}\" muncul {jumlah} kali")


# ====================== FITUR 4 ======================
def cek_keunikan_kata(daftar_ulasan):
    """Fitur 4: Total kata dan total kata unik (set)."""
    if len(daftar_ulasan) == 0:
        print("[ERROR] Belum ada ulasan. Silakan input ulasan terlebih dahulu (Menu 1).")
        return

    daftar_kata = " ".join(daftar_ulasan).split()

    print("\n--- KEUNIKAN KATA ---")
    print(f"Total jumlah kata      : {len(daftar_kata)}")
    print(f"Total jumlah kata unik : {len(set(daftar_kata))}")


# ====================== FITUR 5 ======================
def keluar():
    print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")


# ====================== PROGRAM UTAMA ======================
def main():
    daftar_ulasan = []  # "database" ulasan

    while True:
        tampilkan_menu()
        try:
            pilihan = int(input("Pilih menu (1-5): "))
        except ValueError:
            print("[ERROR] Input harus berupa angka 1-5.")
            continue
        except (EOFError, KeyboardInterrupt):
            keluar()
            break

        if pilihan == 1:
            input_ulasan(daftar_ulasan)
        elif pilihan == 2:
            analisis_sentimen(daftar_ulasan)
        elif pilihan == 3:
            frekuensi_kata(daftar_ulasan)
        elif pilihan == 4:
            cek_keunikan_kata(daftar_ulasan)
        elif pilihan == 5:
            keluar()
            break
        else:
            print("[ERROR] Pilihan tidak tersedia. Pilih angka 1-5.")


if __name__ == "__main__":
    main()