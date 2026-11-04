print("=== SISTEM PENILAIAN MAHASISWA ===")

jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa (5-10): "))

if jumlah_mahasiswa >= 5 and jumlah_mahasiswa <= 10:

    total_nilai = 0

    for i in range(1, jumlah_mahasiswa + 1):
        nilai = float(input(f"Masukkan nilai mahasiswa {i}: "))
        total_nilai += nilai

    rata_rata = total_nilai / jumlah_mahasiswa

    print("\n=== HASIL PENILAIAN ===")
    print("Jumlah mahasiswa:", jumlah_mahasiswa)
    print("Nilai rata-rata:", rata_rata)

    if rata_rata >= 75:
        print("Keterangan: LULUS")
    else:
        print("Keterangan: TIDAK LULUS")

else:
    print("Jumlah mahasiswa harus antara 5 sampai 10!")