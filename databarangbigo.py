
data_barang = [10, 20, 30, 40, 50, 60, 70, 80]

def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i
    return -1

def binary_search(data, target):
    kiri = 0
    kanan = len(data) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2

        if data[tengah] == target:
            return tengah
        elif data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1


print("================================")
print("   PROGRAM PENCARIAN BARANG")
print("================================")
print("Data Barang:", data_barang)

cari = int(input("Masukkan kode barang: "))

print("\nPilih Metode Pencarian:")
print("1. Linear Search")
print("2. Binary Search")

pilihan = input("Masukkan pilihan (1/2): ")

if pilihan == "1":
    hasil = linear_search(data_barang, cari)
    print("\nMetode: Linear Search")

elif pilihan == "2":
    hasil = binary_search(data_barang, cari)
    print("\nMetode: Binary Search")

else:
    print("Pilihan tidak tersedia!")
    exit()

if hasil != -1:
    print("Barang ditemukan!")
    print("Kode Barang:", cari)
    print("Posisi Index:", hasil)
else:
    print("Barang tidak ditemukan!")