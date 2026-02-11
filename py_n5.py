from datetime import datetime

# class HinhChuNhat:
#     def __init__(self, chieu_dai, chieu_rong):
#         self.chieu_dai = chieu_dai
#         self.chieu_rong = chieu_rong

#     def dien_tich(self):
#         return self.chieu_dai * self.chieu_rong
    
#     def __str__(self):
#         return f"HCN ({self.chieu_dai}x{self.chieu_rong}) có diện tích là: {self.dien_tich()}"

# class HinhVuong(HinhChuNhat):
#     def __init__(self, canh):
#         super().__init__(canh, canh)
    
#     def __str__(self):
#         return f"Hình vuông cạnh {self.chieu_dai} có diện tích là: {self.dien_tich()}"

# hcn = HinhChuNhat(5, 3)
# hv = HinhVuong(4)

# print(hcn)
# print(hv) 

# class TaiKhoanNganHang:
#     def __init__(self, chu_tai_khoan, so_du):
#         self.chu_tai_khoan = chu_tai_khoan
#         self.so_du = so_du
    
#     def nap_tien(self, so_tien):
#         if so_tien > 0:
#             self.so_du += so_tien
#             print(f"Đã nạp {so_tien} VND thành công.")
#         else:
#             print("Số tiền nạp phải lớn hơn 0.")
    
#     def rut_tien(self, so_tien):
#         if so_tien > self.so_du:
#             print(f"Giao dịch thất bại: Số dư ({self.so_du}) không đủ để rút {so_tien} VND.")
#         elif so_tien <= 0:
#             print("Số tiền rút phải lớn hơn 0.")
#         else:
#             self.so_du -= so_tien
#             print(f"Đã rút {so_tien} VND. Số dư còn lại: {self.so_du} VND")

#     def hien_thi_so_du(self):
#         print(f"Số dư hiện tại của {self.chu_tai_khoan} là: {self.so_du} VND")

# try:
#     ten = input("Nhập tên chủ tài khoản: ")
#     tien_dau = float(input("Nhập số dư ban đầu: "))
    
#     tk = TaiKhoanNganHang(ten, tien_dau)
#     tk.hien_thi_so_du()
    
#     # Thử nạp tiền
#     tien_nap = float(input("Nhập số tiền muốn nạp: "))
#     tk.nap_tien(tien_nap)
#     tk.hien_thi_so_du()

# except ValueError:
#     print("Lỗi: Vui lòng chỉ nhập số con số cho các giá trị tiền tệ!")
# except Exception as e:
#     print(f"Có lỗi xảy ra: {e}")

# class NhanVien:
#     def __init__(self, ten, luong_co_ban):
#         self.ten = ten
#         self.luong_co_ban = luong_co_ban

#     def tinh_luong(self):
#         return self.luong_co_ban

# class NhanVienBanHang(NhanVien):
#     def __init__(self, ten, luong_co_ban, doanh_so):
#         super().__init__(ten, luong_co_ban)
#         self.doanh_so = doanh_so
    
#     def tinh_luong(self):
#         return self.luong_co_ban + (0.1 * self.doanh_so)

# class QuanLy(NhanVien):
#     def __init__(self, ten, luong_co_ban, luong_trach_nhiem):
#         super().__init__(ten, luong_co_ban)
#         self.luong_trach_nhiem = luong_trach_nhiem
    
#     def tinh_luong(self):
#         return self.luong_co_ban + self.luong_trach_nhiem

# ds_nhan_vien = [
#     NhanVien("An", 5000000),
#     NhanVienBanHang("Bình", 5000000, 20000000),
#     QuanLy("Chi", 10000000, 3000000)
# ]

# print("--- BẢNG LƯƠNG NHÂN VIÊN ---")
# for nv in ds_nhan_vien:
#     print(f"Nhân viên: {nv.ten} | Lương: {nv.tinh_luong():,.0f} VND")

# def tinh_bmi(can_nang, chieu_cao):
#     if chieu_cao > 3:
#         chieu_cao = chieu_cao / 100
#     bmi = can_nang / (chieu_cao ** 2)
#     if bmi < 18.5:
#         phan_loai = "Gầy"
#     elif 18.5 <= bmi < 25:
#         phan_loai = "Bình thường"
#     else:
#         phan_loai = "Thừa cân"
    
#     return round(bmi, 2), phan_loai

# try:
#     cn = float(input("Nhập cân nặng (kg): "))
#     cc = float(input("Nhập chiều cao (m): "))

#     chi_so, danh_gia = tinh_bmi(cn, cc)

#     print(f"Chỉ số BMI của bạn là: {chi_so}")
#     print(f"Phân loại: {danh_gia}")

# except ValueError:
#     print("Vui lòng nhập số hợp lệ!")

# def kiem_tra_so_nguyen_to(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# print("Các số nguyên tố từ 1 đến 100 là:")
# for i in range(1, 101):
#     if kiem_tra_so_nguyen_to(i):
#         print(i, end=" ")

# def tinh_tong_tat_ca(*args):
#     return sum(args)

# print(tinh_tong_tat_ca(1, 2, 3, 4))

# numbers = [1, 2, 3, 4, 5]
# kq = list(map(lambda x: x * 2, numbers))

# print(kq)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# kq = list(filter(lambda x: x > 1, numbers))

# print(kq)

# Ghi mới hoàn toàn
# with open("vidu.txt", "w", encoding="utf-8") as f:
#     f.write("Chào bạn, đây là dòng đầu tiên.\n")
#     f.write("Dòng thứ hai trong file.\n")

# # Ghi thêm vào cuối file
# with open("vidu.txt", "a", encoding="utf-8") as f:
#     f.write("Dòng này được thêm vào sau.\n")

# with open("vidu.txt", "r", encoding="utf-8") as f:
#     noi_dung = f.read()
#     print(noi_dung)

# with open("vidu.txt", "r", encoding="utf-8") as f:
#     cac_dong = f.readlines()
#     print(cac_dong) 

# with open("vidu.txt", "r", encoding="utf-8") as f:
#     for dong in f:
#         print(dong.strip()) 

# nhap = input("Viết nhật ký cho hôm nay: ")
# bay_gio = datetime.now().strftime("%H:%M:%S %d/%m/%Y")

# with open("nhat_ky.txt", "a", encoding="utf-8") as f:
#     f.write(f"[{bay_gio}] {nhap}\n") 

# print("-" * 30)
# print("NỘI DUNG NHẬT KÝ HIỆN TẠI:")

# try:
#     with open("nhat_ky.txt", "r", encoding="utf-8") as f:
#         for dong in f:
#             print(dong.strip())
# except FileNotFoundError:
#     print("Chưa có file nhật ký nào được tạo.")

class GiaoDich:
    def __init__(self, noi_dung, so_tien, ngay = None):
        self.noi_dung = noi_dung
        self.so_tien = so_tien
        self.ngay = ngay if ngay else datetime.now().strftime("%H:%M:%S %d/%m/%Y")

    def nhap_giao_dich(self):
        return f"[{self.ngay}] {self.noi_dung}: {self.so_tien} VND"
    
    def luu_vao_file(self, ten_file="lich_su_giao_dich.txt"):
        with open(ten_file, "a", encoding="utf-8") as f:
            f.write(self.nhap_giao_dich() + "\n")
    
    def xem_bao_cao(self, ten_file="lich_su_giao_dich.txt"):
        tong = 0
        try:
            with open(ten_file, "r", encoding="utf-8") as f:
                for dong in f:
                    print(dong.strip())
                    try:
                        phan_so = dong.split(":")[-1].replace("VND", "").strip()
                        tong += float(phan_so)
                    except:
                        continue
            print(f"--- Tổng chi tiêu: {tong:,.0f} VND ---")
        except FileNotFoundError:
            print("Chưa có lịch sử.")

nd = input("Nhập nội dung giao dịch: ")
st = float(input("Nhập số tiền giao dịch (VND): "))
gd = GiaoDich(nd, st)
gd.luu_vao_file()
print("Giao dịch đã được lưu.")
    
    