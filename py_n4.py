# Viết chương trình in ra các số chẵn trong một danh sách các số nguyên sử dụng hàm filter và lambda.
# so = [1, 2, 3, 4, 5, 6]
# so_chan = list(filter(lambda x: x % 2 == 0, so))
# print(so_chan) 

# Viết chương trình sử dụng lambda để tính tổng hai số.
# tinhTong = lambda a, b: a + b
# print(tinhTong(3, 5))

# def hMH (a):
#     return a**2

# def hMB (a):
#     return a**3

# def hamMu (n):
#     return lambda x : x**n

# hMH = hamMu(2)
# hMB = hamMu(3)
# hamMu4 = hamMu(4)

# print(hMH(5))  
# print(hMB(2))    
# print(hamMu4(2)) 

# Xử lý ngoại lệ trong Python với try, except, else và finally
# try:
#     a = int(input("Nhập số a: "))
#     print (str(a) + "+5 = " + str(a+5))
# except Exception as e:
#     print(e)
# else:
#     print("Không có lỗi xảy ra.")
# finally:
#     print("Kết thúc chương trình.")

# Định nghĩa một lớp đơn giản với biến lớp và biến thể hiện trong Python.
# class simpleClass:
#     i = 5

#     def __init__(self):
#         self.j = 7
    
#     def printMe(self):
#         print(self.j)

# objA = simpleClass()
# objB = simpleClass()

# objA.j = 10
# objB.i = 20
# print(objA.i)
# print(objB.i)
# objA.printMe()

# Định nghĩa một lớp với phương thức khởi tạo và phương thức tĩnh trong Python.
# class constructorClass:
#     def __init__(self):
#         self.name = "Nguyen Van A"

#     def hello(self):
#         print("Hello " + self.name)
    
#     @staticmethod
#     def h1(name):
#         print("Hello " + name)

# objectA = constructorClass()
# objectB = constructorClass()

# objectA.hello()
# objectA.h1("Peter")
# constructorClass.h1("John")

# Định nghĩa một lớp để tính số ngày trong năm dựa trên ngày, tháng, năm đã cho.
# class Ngay:
#     def __init__(self, gtr_ngay, gtr_thang, gtr_nam):
#         self.ngay = gtr_ngay
#         self.thang = gtr_thang
#         self.nam = gtr_nam
    
#     @staticmethod
#     def soNgayTrongThang(thang, nam):
#         if thang in [1, 3, 5, 7, 8, 10, 12]:
#             return 31
#         elif thang in [4, 6, 9, 11]:
#             return 30
#         elif thang == 2:
#             if (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0):
#                 return 29
#             else:
#                 return 28
#         else:
#             return "Tháng không hợp lệ"
    
#     def ngayTrongNam(self):
#         gtrNgayTrongNam = 0
#         for x in range(1, self.thang): 
#             gtrNgayTrongNam += self.soNgayTrongThang(x, self.nam)
#         gtrNgayTrongNam += self.ngay
#         return gtrNgayTrongNam
    
# ngayA = Ngay(15, 3, 2026)
# print(ngayA.ngayTrongNam())

# Định nghĩa một lớp cơ sở và một lớp dẫn xuất trong Python với phương thức ghi đè.
class Animal:

    def __init__(self, animalTypeA, nameA, widthA, hieghtA, weightA):
        self.animalType = animalTypeA
        self.name = nameA
        self.width = widthA
        self.height = hieghtA
        self.weight = weightA
    
    def makeVoice(self):
        print("Unknown voice")

    def printMe(self):
        print(f"Type: {self.animalType}, Name: {self.name}, Width: {self.width}, Height: {self.height}, Weight: {self.weight}")
    
a1 = Animal("Con nguoi", "Nguyen Van A", "", "170cm", "70kg")
a1.printMe()
a1.makeVoice()

class Dog(Animal):
    def __init__(self, nameA, widthA, hieghtA, weightA):
        super().__init__("Cho", nameA, widthA, hieghtA, weightA)

    def makeVoice(self): 
        print("Gau Gau!")

d1 = Dog("Ki", "30cm", "50cm", "10kg")
d1.printMe() 
d1.makeVoice() 

class Cat(Animal):
    def __init__(self, nameA, widthA, hieghtA, weightA):
        super().__init__("Meo", nameA, widthA, hieghtA, weightA)

    def makeVoice(self): 
        print("Meo Meo!")

c1 = Cat("Mun", "20cm", "40cm", "5kg")
c1.printMe()
c1.makeVoice()