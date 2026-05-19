import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="toko_online"
    )

def tambah_produk():
    print("\n=== Tambah Produk Baru ===")
    nama  = input("Nama produk  : ")
    harga = float(input("Harga        : "))
    stok  = int(input("Stok         : "))
    db     = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO produk (nama, harga, stok) VALUES (%s, %s, %s)",
        (nama, harga, stok)
    )
    db.commit()
    print(f"✓ Produk '{nama}' berhasil ditambahkan dengan ID: {cursor.lastrowid}")
    db.close()

def tampil_produk():
    print("\n=== Daftar Produk ===")
    db     = get_connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM produk")
    hasil  = cursor.fetchall()
    if not hasil:
        print("Belum ada data produk.")
    else:
        print(f"{'ID':<5} {'Nama':<25} {'Harga':>15} {'Stok':>6}")
        print("-" * 55)
        for baris in hasil:
            print(f"{baris[0]:<5} {baris[1]:<25} {baris[2]:>15,.2f} {baris[3]:>6}")
    db.close()

def update_produk():
    print("\n=== Update Produk ===")
    tampil_produk()
    id_produk  = int(input("\nMasukkan ID produk yang akan diubah: "))
    harga_baru = float(input("Harga baru : "))
    stok_baru  = int(input("Stok baru  : "))
    db     = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE produk SET harga = %s, stok = %s WHERE id = %s",
        (harga_baru, stok_baru, id_produk)
    )
    db.commit()
    if cursor.rowcount > 0:
        print(f"✓ Produk dengan ID {id_produk} berhasil diperbarui.")
    else:
        print(f"✗ Produk dengan ID {id_produk} tidak ditemukan.")
    db.close()

def hapus_produk():
    print("\n=== Hapus Produk ===")
    tampil_produk()
    id_produk  = int(input("\nMasukkan ID produk yang akan dihapus: "))
    konfirmasi = input(f"Yakin ingin menghapus produk ID {id_produk}? (y/n): ")
    if konfirmasi.lower() != 'y':
        print("Penghapusan dibatalkan.")
        return
    db     = get_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM produk WHERE id = %s", (id_produk,))
    db.commit()
    if cursor.rowcount > 0:
        print(f"✓ Produk dengan ID {id_produk} berhasil dihapus.")
    else:
        print(f"✗ Produk dengan ID {id_produk} tidak ditemukan.")
    db.close()

def menu():
    while True:
        print("\n" + "=" * 35)
        print("   APLIKASI MANAJEMEN PRODUK CLI")
        print("=" * 35)
        print("1. Tambah Produk")
        print("2. Tampilkan Produk")
        print("3. Update Produk")
        print("4. Hapus Produk")
        print("5. Keluar")
        print("-" * 35)
        pilihan = input("Pilih menu (1-5): ")
        if pilihan == '1':
            tambah_produk()
        elif pilihan == '2':
            tampil_produk()
        elif pilihan == '3':
            update_produk()
        elif pilihan == '4':
            hapus_produk()
        elif pilihan == '5':
            print("Terima kasih! Program selesai.")
            break
        else:
            print("✗ Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    menu()