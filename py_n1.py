import math

# Chào thế giới bằng tiếng Việt
#print("Chào mừng bạn đến với Python 3.14!")

#ten = "Dung"          # Kiểu chuỗi (String)
#tuoi = 20             # Kiểu số nguyên (Integer)
#diem_tb = 8.5         # Kiểu số thực (Float)
#dang_hoc = True       # Kiểu đúng/sai (Boolean)

#print(ten, "năm nay", tuoi, "tuổi.")

#ten_nguoi_dung = input("Nhập tên của bạn: ")
#print("Chào mừng " + ten_nguoi_dung + " đến với thế giới Python!")

#tuoi = int(input("Bạn bao nhiêu tuổi? "))

#if tuoi >= 18:
#    print("Bạn đã đủ tuổi bầu cử.")
#else:
#    print("Bạn còn quá trẻ để bầu cử.")

# Chuyển đổi kiểu dữ liệu
#a = 100
#b = "200"
#print("a + b = ", str(a) + b )
#print("a + b = ", a + int(b) )
    
# Nhập hai số từ bàn phím và in tổng của chúnga
#a = int(input("Nhập so vao a: "))
#b = int(input("Nhập so vao b: "))
#print(f"Tổng của {a} và {b} là: {a + b}")
#print(f"Hiệu của {a} và {b} là: {a - b}")
#print(f"Tích của {a} và {b} là: {a * b}")
#if b == 0 :
#    print("Không thể chia cho 0")
#else :
#    print(f"Thương của {a} và {b} là: {a / b}")

# Bài tập chia kẹo
#so_keo = 17
#so_nguoi = 5

#print(f"Mỗi người nhận được chính xác: {so_keo / so_nguoi} cái kẹo")
#print(f"Số kẹo nguyên mỗi người nhận: {so_keo // so_nguoi} cái")
#print(f"Số kẹo còn dư lại trong giỏ: {so_keo % so_nguoi} cái")

# Bài tập chuyển đổi giây sang phút và giây
#tong_giay = int(input("Nhập vào tổng số giây: "))

#phut = tong_giay // 60

#giay_du = tong_giay % 60

#print(f"Kết quả: {tong_giay} giây = {phut} phút và {giay_du} giây")

# Toán tử logic
#x = int(input(" x: "))
#y = int(input(" y: "))
#z = int(input(" z: "))

#print(( x > y) and ( x > z ))
#print(( x > y) or ( x > z ))
#print( not( x > y) )

# Sử dụng hàm toán học
#x = float(input(" x: "))
#print (math.ceil(x))
#print (math.floor(x))
#print (round(x))
#print (abs(x))
#print (math.sqrt(x))
#print (math.log(x))

# Giải phương trình bậc hai
#print (" giai phuong trinh bac hai ax^2 + bx + c = 0")
#a = float(input(" nhap a: "))
#b = float(input(" nhap b: "))
#c = float(input(" nhap c: "))

#if a != 0: 
#    delta = b**2 - 4*a*c
#    if delta < 0:
#        print("Phương trình vô nghiệm.")
#    elif delta == 0:
#        x = -b/(2*a)
#        print("Phương trình có nghiệm kép: x1 = x2 =", x)
#    elif delta > 0:
#        x1 = -b + math.sqrt(delta)/(2*a)
#        x2 = -b - math.sqrt(delta)/(2*a)
#        print("Phương trình có hai nghiệm phân biệt:")
#        print("x1 =", x1)
#        print("x2 =", x2)
#else:
#    print("Phương trình không phải là phương trình bậc hai.")

#n = int(input("Nhập vào một số nguyên n: "))

#if n % 2 == 0:
#    print(f"Số {n} là số chẵn.")
#else: 
#    print(f"Số {n} là số lẻ.")

#diem = float(input("Nhập vào điểm số của bạn (0-10): "))

#if diem >= 8: print("Xếp loại: Giỏi")
#elif 5 < diem < 8 : print("Xếp loại: Khá")
#else: print("Xếp loại: Trung bình")

# Máy tính đơn giản
#a = float(input("Nhập vào số a: "))
#b = float(input("Nhập vào số b: "))
#p_t = input("Nhập vào phép toán (+, -, *, /): ")

#if p_t == "+":
#    print(f"Kết quả: {a} + {b} = {a + b}")
#elif p_t == "-":
#    print(f"Kết quả: {a} - {b} = {a - b}")
#elif p_t == "*":
#    print(f"Kết quả: {a} * {b} = {a * b}")
#elif p_t == "/":
#    if b == 0:
#        print("Lỗi: Không thể chia cho 0.")
#    else:
#        print(f"Kết quả: {a} / {b} = {a / b}")
#else:
#    print("Phép toán không hợp lệ! Vui lòng chỉ nhập +, -, * hoặc /.")

# Danh sách món đồ thanh toán
#thanh_toan = ["dien thoai", "may tinh", "tivi", "tu lanh", "quat"]

#print("Món đồ thứ hai là:", thanh_toan[1]) 

#thanh_toan.append("chuột máy tính")

#print("Số lượng món đồ hiện có:", len(thanh_toan))
#print("Toàn bộ danh sách hiện tại:", thanh_toan)