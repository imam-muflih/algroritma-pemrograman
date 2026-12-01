print("program rekap nilai")
n = int(input("jumlah data:"))

if n <= 0:
    print("jumlah data harus lebih dari 0.")
else:
    total_nilai=0
    jumlah_lulus=0
    jumlah_belum=0
    for i in range(1,n+1):
                   nilai = int(input(f"nilai ke-{i}:"))
                   total_nilai+=nilai
                   if nilai >= 60:
                    jumlah_lulus +=1
                    print("status lulus")
                   else:
                    jumlah_belum +=1
                    print("status: belum lulus")
    print(f"total nilai :{total_nilai}")
    print(f"total jumlah lulus:{jumlah_lulus}")
    print(f"total jumlah belum lulus:{jumlah_belum}")
    print("program selesai")
