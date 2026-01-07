def tong_tien():
    km = float(input("Nhap so km di duoc:"))
    gia_tien = 0
    if km <= 1:
        gia_tien = 15000
    elif km <= 10:
        gia_tien = 15000 + (km - 1) * 13500
    elif km > 10:
        gia_tien = 15000 + 9 * 13500 + (km - 10) * 11000
    elif km > 120:
        gia_tien = (15000 + 9 * 13500 + 11000 * (km - 10)) * 0.9
    return gia_tien
gia = tong_tien()
print("So tien phai tra la:", gia)





  
  
    

    