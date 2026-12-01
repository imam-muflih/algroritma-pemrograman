saldo=0
jumlah_transaksi=0

while True:
    print("===tabunganku===")
    print("1.cek saldo")
    print("2.tambah saldo")
    print("3.tarik saldo")
    print("0.keluar")
    pilihan=int(input("Pilih menu:"))
    if pilihan == 0:
        print(f"total saldo:{saldo}")
        print(f"jumlah transaksi:{jumlah_transaksi}")
        break
    elif pilihan ==1:
        print(f"saldo saat ini: Rp{saldo}")
    elif pilihan ==2:
        masuk =int(input("masukkan saldo:"))
        if masuk <= 0:
            print("masukkan nilai lebih dari 0")
        else:
            saldo += masuk                                                                                  
            jumlah_transaksi +=1
            print("saldo telah ditambahkan ")
    elif pilihan == 3:
        keluar=int(input("masukkan saldo yang ditarik:"))
        if keluar <=0:
            print("mohon masukkan angka lebih dari 0")
        else:
            if saldo < keluar:
                print("saldo kurang")
            else:
                saldo-=keluar
                jumlah_transaksi+=1
                print("saldo telah dikurangi")
    else:
         print("pilihan tidak ada")