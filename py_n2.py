import math

# Tính chu vi và diện tích tam giác từ tọa độ ba điểm
#xA = float(input(" xA: "))
#yA = float(input(" yA: "))
#xB = float(input(" xB: "))
#yB = float(input(" yB: "))
#xC = float(input(" xC: "))
#yC = float(input(" yC: "))

#ab = math.sqrt((xB - xA)**2 + (yB - yA)**2)
#ac = math.sqrt((xC - xA)**2 + (yC - yA)**2)
#bc = math.sqrt((xC - xB)**2 + (yC - yB)**2)

#if ab + ac > bc and ab + bc > ac and ac + bc > ab:
#    print("Ba điểm A, B, C tạo thành tam giác.")
#    cv = (ab + ac + bc) 
#    p = cv / 2
#    s = math.sqrt( p * (p - ab) * (p - ac) * (p - bc) )
#    print(f"Chu vi tam giac ABC la: {cv}")
#    print(f"Dien tich tam giac ABC la: {s}")
#else: 
#    print("Ba điểm A, B, C không tạo thành tam giác.")

# Quản lý danh sách sinh viên
#student = ['An', 'Binh', 'Chi', 'Dung', 'Em'] 
#student.insert(2, 'Minh')
#student.extend(['Hoa', 'Khanh'])
#student[len(student):] = ['Linh']
#student.remove('Dung')
#student.pop(0)
#student.reverse()
#student.sort()
#student.clear()

#print("so sinh vien ten an",student.count('An'))

#print(student[1:4])

#if 'Nam' in student:
#    student.remove('Nam')
#else:
#    print("Khong co sinh vien ten Nam")

#print(student)
#print("Tổng số sinh viên hiện có:", len(student))

# Sắp xếp danh sách số
#number = [5, 2, 9, 1, 7, 6]
#number.sort()
#number.sort(reverse=True)
#print("Danh sách số sau khi sắp xếp:", number)

# In các số từ 0 đến 10
#for i in range(10, 0, -2):
#    print("Lần lặp thứ:", i)

# Tính tổng các số từ 1 đến 10
#tong = 0
#for i in range(1, 11): # Lấy từ 1 đến 10
#    tong = tong + i

#print("Tổng các số từ 1 đến 10 là:", tong)

# Tính tổng các số từ 0 đến n
#n = int(input("Nhập vào một số thực n: "))
#tong = 0

#for i in range ( n + 1 ):
#    tong += i
#print("Tổng các số từ 0 đến n là:", tong)

# In các màu trong danh sách
#color = ["red", "green", "blue", "yellow"]

#for c in range(len(color)):
#    print("Màu thứ", c, "là:", color[c])

# In bảng cửu chương từ 2 đến 9
#for i in range( 2, 10 ):
#    print("Bảng cửu chương của", i)
#    for j in range( 1, 11):
#        print(f"{i} x {j} = {i*j}")
#    print("-" * 25)

# Kiểm tra chuỗi con
#c1 = "Hello, welcome to the world of Python programming."
#c2 = "Python"
#c3 = "Java"

#if c2 in c1:
#    print(f"Cụm '{c2}' nằm trong chuỗi '{c1}'")
#else:
#    print(f"Cụm '{c2}' không nằm trong chuỗi '{c1}'")

#if c3 in c1:
#    print(f"Cụm '{c3}' nằm trong chuỗi '{c1}'")
#else:
#    print(f"Cụm '{c3}' không nằm trong chuỗi '{c1}'")

# Đếm số lần xuất hiện của chuỗi con
#c3 = input("Nhap chuoi can kiem tra: ")
#c4 = input("Nhap chuoi con can kiem tra: ")

#so_lan = c3.count(c4)

#if so_lan > 0:
#    print(f"Cụm '{c4}' xuất hiện {so_lan} lần trong chuỗi.")
#else:
#    print(f"Cụm '{c4}' không xuất hiện.")

# Nhập số nguyên dương n
n = int(input("Nhập vào số nguyên dương n: "))
while n <= 0: 
    n = int(input("Vui lòng nhập số nguyên dương n: "))

# Tính tổng các số từ 0 đến n
i = 0
tong = 0
while i <= n:
    tong += i
    i += 1
print("Tổng các số từ 0 đến n là:", tong)

# Sử dụng break trong vòng lặp
j = 0
while j <= 10:
    print(j, "trong")
    j += 1
    if j >= 5:
        break
else: 
    print(j, "ngoài")