# Chuyển đổi số nguyên dương sang biểu diễn nhị phân
#n = -1
#while n <= 0:
#    n = int(input("Nhập một số nguyên dương: "))

#x = n # Lưu giá trị ban đầu của n 
#ketQua = ""
#while n > 0:
#    ketQua = str(n % 2) + ketQua 
#    print("n%2 =", n % 2)
#    n = n // 2
#    print("n =", n)
#print(f"Biểu diễn nhị phân của số {x} là: {ketQua}")

# Ví dụ về vòng lặp for với câu lệnh break
#for i in range(0, 10):
#    if (i > 5):
#        break
#    print(i)

# Ví dụ về vòng lặp while với câu lệnh break
#n = 100
#while n > 0:
#    print(n)
#    n = n // 2
#    if ( n < 50):
#        break

# Ví dụ về vòng lặp lồng nhau với câu lệnh break
#for j in range (1, 10):
#    for k in range (2, 10):
#        if ( k > 5):
#            break
#        print(f"{j} x {k} = {j*k}")
#    print("-" * 20)

# Ví dụ về vòng lặp for với câu lệnh continue
#for i in range (0, 10):
#    if ( i % 2 == 1):
#        continue
#    print(i)

# Tuple trong Python
#gioiTinh = ("Nam", "Nữ", "Khác")
#traiCay = ("Táo", "Cam", "Chuối", "Xoài")
#lopHoc = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

#print(gioiTinh[0])
#print(traiCay[0:4])

#for x in traiCay:
#    print("Tôi thích ăn:", x)

#print("Chuoi" in traiCay)

#y = (1, 2, 3, 4, 5) + (6, 7, 8, 9, 10)
#a = (1,2,3) * 2
#print(y)
#print(a)

#print(min(gioiTinh))
#print(max(traiCay))
#print(sum(lopHoc))

# diem_so = (8.5, 4.0, 9.2, 7.5)
# print("Điểm cao nhất là:", max(diem_so))
# print("diem trung binh la:", sum(diem_so)/len(diem_so))

# Set trong Python
# monHoc = {"toan", "ly", "hoa", "van", "su", "dia"}
# monHoc.add("anh")

# # for x in monHoc:
# #     print("Môn học:", x)

# hocThem = {"gdcd", "theduc", "amnhac"}
# monHoc.update(hocThem)

# hocPhuDao = ["tin", "khoa hoc"]
# monHoc.update(hocPhuDao)

# monHoc.remove("su")
# monHoc.discard("lich su")  
# monHoc.pop()
# #monHoc.clear()
# #del monHoc

# print(monHoc)

# Dictionary trong Python
# 

#Function trong Python
# def xinChao(hoVaTen):
#     print("xin chao: " + hoVaTen)

# xinChao("A")

# def tkb(*monHoc):
#     print("Mon 1:", monHoc[0])
#     print("Mon 2:", monHoc[1])
# tkb("Toan", "Ly", "Hoa")

# def tinhTong(*giaTri):
#     sum = 0
#     for i in giaTri:
#         sum += i
#     print("Tong gia tri:", sum)
# tinhTong(1, 2, 3, 4, 5)

# def xinChao(**ten):
#     print("Xin chao:", ten['ho'], ten['ten'])
# xinChao(ho="Nguyen", ten="An", tuoi=20)

# def tinhTich(*giaTri):
#     tich = 1
#     for i in giaTri:
#         tich *= i
#     return tich # Trả về giá trị tich
# kq1 = tinhTich(1, 2, 3, 4, 5)
# kq2 = tinhTich(6, 7, 8)
# tong = kq1 + kq2
# print("Tich gia tri:", tong)

# def gcd(a,b):
#     while a != b:
#         if a > b:
#             a = a - b
#         else: 
#             b = b - a
#     return a
# print("Uoc chung lon nhat la:", gcd(48, 18))

# Bài tập: Nhập n số nguyên dương và tính tổng của chúng
# n = 0
# list_number = []

# while True:
#     try:
#         n = int(input("Nhập một số nguyên dương n: "))
#     except:
#         print("Vui lòng nhập một số nguyên dương hợp lệ.")
#     if n >= 1:
#         break

# def nhap(n, list_number):
#     for i in range(n):
#         list_number.append(int(input(f"Nhập số thứ" + str(i+1) + ": ")))

# def tinh_tong(list_number):
#     tong = 0 
#     for x in list_number:
#         tong += x
#     return tong

# nhap(n, list_number)
# print("Tổng các số đã nhập là:", tinh_tong(list_number))