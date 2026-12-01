"""CLI untuk membersihkan dan menganalisis ulasan pengguna."""

kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}
daftar_ulasan = []


def bersihkan_ulasan(teks):
    """Membersihkan spasi, kapitalisasi, dan tanda baca yang diminta."""
    teks_bersih = teks.strip().lower()
    for tanda_baca in ("!", "?", ".", ","):
        teks_bersih = teks_bersih.replace(tanda_baca, "")
    return teks_bersih.strip()


def input_ulasan():
    teks = input("Masukkan ulasan: ")
    teks_bersih = bersihkan_ulasan(teks)

    if not teks_bersih:
        print("Error: ulasan tidak boleh kosong. Ulasan tidak disimpan.")
        return

    daftar_ulasan.append(teks_bersih)
    print("Ulasan berhasil dibersihkan dan disimpan.")


def analisis_sentimen():
    if not daftar_ulasan:
        print("Belum ada ulasan untuk dianalisis.")
        return

    for nomor, ulasan in enumerate(daftar_ulasan, start=1):
        skor_positif = 0
        skor_negatif = 0

        for kata in ulasan.split():
            if kata in kata_positif:
                skor_positif += 1
            elif kata in kata_negatif:
                skor_negatif += 1

        if skor_positif > skor_negatif:
            sentimen = "POSITIF"
        elif skor_negatif > skor_positif:
            sentimen = "NEGATIF"
        else:
            sentimen = "NETRAL"

        print(
            f'Ulasan {nomor}: "{ulasan}" -> '
            f"cenderung {sentimen} "
            f"(positif: {skor_positif}, negatif: {skor_negatif})"
        )


def tampilkan_top_kata():
    if not daftar_ulasan:
        print("Belum ada ulasan untuk dihitung.")
        return

    teks_gabungan = " ".join(daftar_ulasan)
    frekuensi_kata = {}

    for kata in teks_gabungan.split():
        frekuensi_kata[kata] = frekuensi_kata.get(kata, 0) + 1

    kata_terurut = sorted(
        frekuensi_kata.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    print("Top 3 kata paling sering muncul:")
    for kata, jumlah in kata_terurut[:3]:
        print(f"- {kata}: {jumlah} kali")


def cek_keunikan_kata():
    daftar_kata = []
    for ulasan in daftar_ulasan:
        daftar_kata.extend(ulasan.split())

    kata_unik = set(daftar_kata)
    print(f"Total jumlah kata: {len(daftar_kata)}")
    print(f"Total jumlah kata unik: {len(kata_unik)}")


def tampilkan_menu():
    print("\n=== ANALISIS ULASAN PENGGUNA ===")
    print("1. Input & validasi ulasan")
    print("2. Analisis sentimen")
    print("3. Tampilkan Top 3 kata")
    print("4. Cek jumlah kata dan keunikannya")
    print("5. Keluar")


def jalankan_program():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            input_ulasan()
        elif pilihan == "2":
            analisis_sentimen()
        elif pilihan == "3":
            tampilkan_top_kata()
        elif pilihan == "4":
            cek_keunikan_kata()
        elif pilihan == "5":
            print("Terima kasih. Sampai jumpa!")
            break
        else:
            print("Error: pilihan tidak valid. Masukkan angka 1 sampai 5.")


if __name__ == "__main__":
    try:
        jalankan_program()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan. Terima kasih.")
