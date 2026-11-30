tiket = ["Rakyat Pass", "Raja Pass"]
harga = [100000,200000]
stok = [50, 30]

penjualan = [
    [0, 0, 0],
    [0, 0, 0]
]

def tampilkan():
    print("\n=== DAFTAR TIKET ===")
    for i in range(len(tiket)):
        print(i + 1, tiket[i], "| Rp", harga[i],
              "| Stok:", stok[i])

def total_jual(data, i=0, j=0):
    if i == len(data):
        return 0
    if j == len(data[i]):
        return total_jual(data, i + 1, 0)
    return data[i][j] + total_jual(data, i, j + 1)

while True:
    print("\n=== TIKET FESTIVAL ===")
    print("1. Lihat Tiket")
    print("2. Tambah Tiket")
    print("3. Cari Tiket")
    print("4. Lihat Total Penjualan")
    print("5. Keluar")

    pilih = input("Pilih Menu: ")
    if pilih == "1":
        tampilkan()

    elif pilih == "2":
        nama = input("Nama Tiket: ")
        try:
            h = int(input("Harga Tiket: "))
            s = int(input("Stok Tiket:  "))

            if h <= 0 or s < 0:
                print("Harga dan stok tidak valid!")
                continue

            tiket.append(nama)
            harga.append(h)
            stok.append(s)
            penjualan.append([0, 0, 0])
            print("Tiket berhasil ditambahkan!")
        except ValueError:
            print("Harga dan stok harus berupa angka!")

    elif pilih == "3":
        cari = input("Nama Tiket: ").lower()
        ditemukan = False

        for i in range(len(tiket)):
            if tiket[i].lower() == cari:
                print("Tiket Ditemukan!")
                print("Harga: Rp", harga[i])
                print("Stok:", stok[i])
                ditemukan = True
                break
        if not ditemukan:
            print("Tiket tidak ditemukan!")

    elif pilih == "4":
        print("\n=== LAPORAN PENJUALAN ===")

        for i in range(3):
            total_hari = 0
            for j in range(len(penjualan)):
                total_hari += penjualan[j][i]
            print("Hari", i + 1, ":", total_hari, "Tiket")

        print("Total Seluruh Penjualan:",
              total_jual(penjualan), "Tiket")

    elif pilih == "5":
        print("Terima Kasih!")
        break

    else:
        print("Pilihan tidak valid!")
        