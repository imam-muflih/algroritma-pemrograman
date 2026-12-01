jumlah_total=0
total=0
diskon=0
total_bayar=0
while True:
    print("===sistem pemesanan tiket===")
    print("1.Reguler-Rp 25.000")
    print("2.Premium-Rp 50.000")
    print("3.vip-Rp 75.000")
    print("0.selesai")
    
    tiket=int(input("masukkan pilihan tiket: "))
    
    if tiket==0:
        print("===Nota Pembayaran ===")
        print("jumlah tiket:",jumlah_total)
        print("total Pembelian:Rp ",total)
        print("Diskon:Rp ",diskon)
        print("Total Bayar:Rp ",total_bayar)
        print("program selesai")
        break
    elif tiket ==1:
        harga=25000
    elif tiket ==2:
        harga=50000
    elif tiket ==3:
        harga=75000
    else:
        print("pilihan tidak ada")
        continue
    jumlah=int(input("masukkan jumlah tiket:"))
    if jumlah<1:
        print("jumlah tiket tidak boleh kurang dari 1")
        continue
    
    subtotal=harga*jumlah
    jumlah_total+=jumlah
    total+=subtotal
    print("subtotal:Rp",subtotal)
    
    if total>=150000:
        diskon=total*10//100
    else:
        diskon=0
    total_bayar=total-diskon
