KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")
daftar_barang = []
set_id_terdaftar = set()


def tampilkan_menu():
    print("\n" + "=" * 38)
    print(" INVENTARIS TOKO ELEKTRONIK MAJU JAYA")
    print("=" * 38)
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")


def pilih_kategori():
    print("\nPilih kategori:")
    for nomor, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"{nomor}. {kategori}")

    while True:
        pilihan = input("Kategori (1-4): ").strip()
        try:
            nomor = int(pilihan)
            if 1 <= nomor <= len(KATEGORI_BARANG):
                return KATEGORI_BARANG[nomor - 1]
        except ValueError:
            pass
        print("Pilihan kategori tidak valid. Masukkan angka 1-4.")


def minta_angka(prompt):
    while True:
        try:
            angka = int(input(prompt).strip())
            if angka < 0:
                print("Nilai tidak boleh negatif.")
                continue
            return angka
        except ValueError:
            print("Input harus berupa angka. Silakan coba lagi.")


def tambah_barang():
    print("\n--- TAMBAH BARANG ---")
    while True:
        id_barang = input("ID Barang: ").strip()
        if not id_barang:
            print("ID Barang tidak boleh kosong.")
        elif id_barang in set_id_terdaftar:
            print("Error: ID Barang sudah terdaftar.")
        else:
            break

    nama = input("Nama Barang: ").strip()
    while not nama:
        print("Nama Barang tidak boleh kosong.")
        nama = input("Nama Barang: ").strip()

    harga = minta_angka("Harga: ")
    stok = minta_angka("Stok: ")
    kategori = pilih_kategori()

    barang = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    }
    daftar_barang.append(barang)
    set_id_terdaftar.add(id_barang)
    print(f"Barang '{nama}' berhasil ditambahkan.")


def lihat_semua_barang():
    print("\n--- DAFTAR BARANG ---")
    if not daftar_barang:
        print("Belum ada barang di inventaris.")
        return

    print(
        f"{'ID BARANG':<14} {'NAMA':<22} {'HARGA':>12} "
        f"{'STOK':>6} {'KATEGORI':<13} STATUS"
    )
    print("-" * 87)
    for barang in daftar_barang:
        status = "Stok Menipis" if barang["stok"] < 3 else "-"
        print(
            f"{barang['id_barang']:<14} {barang['nama']:<22} "
            f"{barang['harga']:>12,} {barang['stok']:>6} "
            f"{barang['kategori']:<13} {status}"
        )


def hapus_barang():
    print("\n--- HAPUS BARANG ---")
    id_barang = input("ID Barang yang ingin dihapus: ").strip()
    barang = next(
        (item for item in daftar_barang if item["id_barang"] == id_barang),
        None,
    )
    if barang is None:
        print("Barang tidak ditemukan")
        return

    daftar_barang.remove(barang)
    set_id_terdaftar.remove(id_barang)
    print(f"Barang dengan ID {id_barang} berhasil dihapus.")


def jalankan_program():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_semua_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan program inventaris. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih angka 1-4.")


if __name__ == "__main__":
    jalankan_program()
