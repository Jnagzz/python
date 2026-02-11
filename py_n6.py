import json
import os

# class Sach:
#     def __init__(self, ten_sach, tac_gia, nam_xb):
#         self.ten_sach = ten_sach
#         self.tac_gia = tac_gia
#         self.nam_xb = nam_xb

#     def to_dict(self):
#         return {
#             "ten_sach": self.ten_sach,
#             "tac_gia": self.tac_gia,
#             "nam_xb": self.nam_xb
#         }

# FILE_NAME = "thu_vien.json"

# def load_sach():
#     if os.path.exists(FILE_NAME):
#         with open(FILE_NAME, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return []

# def save_sach(ds_sach):
#     with open(FILE_NAME, "w", encoding="utf-8") as f:
#         json.dump(ds_sach, f, ensure_ascii=False, indent=4)

# def them_sach(ds_sach):
#     ten = input("Nhập tên sách: ")
#     tac_gia = input("Nhập tác giả: ")
#     while True: 
#         try:
#             nam_xb = int(input("Nhập năm xuất bản: "))
#             break
#         except ValueError:
#             print("Lỗi: Năm xuất bản phải là một con số. Thử lại nhé!")
    
#     sach = Sach(ten, tac_gia, nam_xb)
#     ds_sach.append(sach.to_dict())

#     save_sach(ds_sach)
#     print(" Thêm sách thành công!")

# def sua_sach(ds_sach):
#     hien_thi_sach(ds_sach)
#     if not ds_sach: return

#     try:
#         index = int(input("\nNhập số thứ tự sách muốn sửa: ")) - 1
#         if 0 <= index < len(ds_sach):
#             print("--- Để trống nếu không muốn thay đổi ---")
            
#             ten_moi = input(f"Tên mới ({ds_sach[index]['ten_sach']}): ")
#             tg_moi = input(f"Tác giả mới ({ds_sach[index]['tac_gia']}): ")
#             nam_moi = input(f"Năm XB mới ({ds_sach[index]['nam_xb']}): ")

#             if ten_moi: ds_sach[index]['ten_sach'] = ten_moi
#             if tg_moi: ds_sach[index]['tac_gia'] = tg_moi
#             if nam_moi: ds_sach[index]['nam_xb'] = int(nam_moi)

#             save_sach(ds_sach)
#             print("Cập nhật thông tin thành công!")
#         else:
#             print("Số thứ tự không tồn tại!")
#     except ValueError:
#         print("Lỗi dữ liệu không hợp lệ!")

# def xoa_sach(ds_sach):
#     hien_thi_sach(ds_sach) 
#     if not ds_sach: return

#     try:
#         index = int(input("\nNhập số thứ tự sách muốn xóa: ")) - 1
#         if 0 <= index < len(ds_sach):
#             sach_xoa = ds_sach.pop(index)
#             save_sach(ds_sach)
#             print(f"Đã xóa sách: {sach_xoa['ten_sach']}")
#         else:
#             print("Số thứ tự không tồn tại!")
#     except ValueError:
#         print("Lỗi: Vui lòng nhập một con số!")

# def hien_thi_sach(ds_sach):
#     if not ds_sach:
#         print("Thư viện chưa có sách.")
#         return

#     print("\n DANH SÁCH SÁCH")
#     for i, sach in enumerate(ds_sach, start=1):
#         print(f"{i}. {sach['ten_sach']} - {sach['tac_gia']} ({sach['nam_xb']})")


# def tim_kiem_sach(ds_sach):
#     tu_khoa = input("Nhập tên sách cần tìm: ").lower()

#     ket_qua = list(filter(
#         lambda s: tu_khoa in s["ten_sach"].lower(),
#         ds_sach
#     ))

#     if not ket_qua:
#         print(" Không tìm thấy sách.")
#         return

#     print("\n KẾT QUẢ TÌM KIẾM")
#     for sach in ket_qua:
#         print(f"- {sach['ten_sach']} - {sach['tac_gia']} ({sach['nam_xb']})")

# def menu():
#     ds_sach = load_sach()

#     while True:
#         print("\n" + "="*10 + " QUẢN LÝ SÁCH " + "="*10)
#         print("1. Thêm | 2. Hiển thị | 3. Tìm kiếm | 4. Sửa | 5. Xóa | 0. Thoát")
        
#         chon = input("Chọn chức năng: ")

#         if chon == "1":
#             them_sach(ds_sach)
#         elif chon == "2":
#             hien_thi_sach(ds_sach)
#         elif chon == "3":
#             tim_kiem_sach(ds_sach)
#         elif chon == "4":
#             sua_sach(ds_sach)
#         elif chon == "5":
#             xoa_sach(ds_sach)
#         elif chon == "0":
#             print("Tạm biệt!")
#             break

# menu()


class NhanVien:
    def __init__(self, ma_nv, ho_ten, chuc_vu, luong_co_ban):
        self.ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.chuc_vu = chuc_vu
        self.luong_co_ban = luong_co_ban

    def to_dict(self):
        return {
            "ma_nv": self.ma_nv,
            "ho_ten": self.ho_ten,
            "chuc_vu": self.chuc_vu,
            "luong_co_ban": self.luong_co_ban
        }

FILE_NAME = "nhan_vien.json"

def load_nhan_vien():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_nhan_vien(ds_nv):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(ds_nv, f, ensure_ascii=False, indent=4)

def them_nhan_vien(ds_nv):
    ma = input("nhap ma nhan vien:")

    for nv in ds_nv:
        if nv["ma_nv"] == ma:
            print("ma nhan vien da ton tai")
            break

    ho_ten = input("nhap ho va ten:")
    chuc_vu = input("nhap chuc vu:")

    while True:
        try:
            luong = float(input("nhap luong:"))
            break
        except ValueError:
            print("luong phai la so")

    nv = NhanVien(ma, ho_ten, chuc_vu, luong)
    ds_nv.append(nv.to_dict())
    save_nhan_vien(ds_nv)

    print("them thanh cong") 

def hien_thi_nhan_vien(ds_nv):
    if not ds_nv:
        print("Chưa có nhân viên.")
        return

    print("\n{:<10} {:<20} {:<15} {:>15}".format(
        "Mã NV", "Họ tên", "Chức vụ", "Lương"
    ))
    print("-" * 60)

    for nv in ds_nv:
        print("{:<10} {:<20} {:<15} {:>15,.0f}".format(
            nv["ma_nv"],
            nv["ho_ten"],
            nv["chuc_vu"],
            nv["luong_co_ban"]
        ))

def sua_nhan_vien(ds_nv):
    ma = input("nhap ma nhan vien can sua:")

    for nv in ds_nv:
        if nv["ma_nv"] == ma:
            print("de trong neu khong can sua")

            cv_moi = input(f"chuc vu moi({nv["chuc_vu"]}):")
            luong_moi = input(f"luong moi({nv["luong_co_ban"]}):")

            if cv_moi:
                nv["chuc_vu"] = cv_moi
            if luong_moi:
                nv["luong_co_ban"] = float(luong_moi)

            save_nhan_vien(ds_nv)
            print("sua thanh cong")
            return

    print("khong tim thay nhan vien")

def xoa_nhan_vien(ds_nv):
    ma = input("nhap ma nhan vien can xoa:")

    for nv in ds_nv:
        if nv["ma_nv"] == ma:
            ds_nv.remove(nv)
            save_nhan_vien(ds_nv)
            print("xoa thanh cong")
            return
    print("khong tiem thay ma nhan vien")

def thong_ke_luong(ds_nv):
    tong = sum(nv["luong_co_ban"] for nv in ds_nv)
    print(f"Tổng quỹ lương hàng tháng: {tong:,.0f} VNĐ")

def tim_kiem_nhan_vien(ds_nv):
    tu_khoa = input("Nhập tên hoặc chức vụ cần tìm: ").lower()

    ket_qua = [
        nv for nv in ds_nv
        if tu_khoa in nv["ho_ten"].lower()
        or tu_khoa in nv["chuc_vu"].lower()
    ]

    if not ket_qua:
        print("Không tìm thấy nhân viên!")
        return

    hien_thi_nhan_vien(ket_qua)

def menu():
    ds_nv = load_nhan_vien()

    while True:
        print("\n===== QUẢN LÝ NHÂN VIÊN =====")
        print("1. Thêm nhân viên")
        print("2. Hiển thị danh sách")
        print("3. Sửa nhân viên")
        print("4. Xóa nhân viên")
        print("5. Thống kê quỹ lương")
        print("6. Tìm kiếm nhân viên")
        print("0. Thoát")

        chon = input("Chọn chức năng: ")

        if chon == "1":
            them_nhan_vien(ds_nv)
        elif chon == "2":
            hien_thi_nhan_vien(ds_nv)
        elif chon == "3":
            sua_nhan_vien(ds_nv)
        elif chon == "4":
            xoa_nhan_vien(ds_nv)
        elif chon == "5":
            thong_ke_luong(ds_nv)
        elif chon == "6":
            tim_kiem_nhan_vien(ds_nv)
        elif chon == "0":
            print("Thoát chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

menu()

n = int(input("Nhập n: "))

for i in range(1, n + 1):
    print(i, end=" ")