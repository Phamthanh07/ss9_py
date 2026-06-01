# students = ["Hào","Hải","Hiếu","Hưng"]
# # students.append("Việt thành")
# # students.insert(3,"Gia hưng")
# # students.extend(("Thạch","Duy"))
# # print(students)
# # for i in range (0,len(students)) :
# #     print(students[i])

# # for std in students:
# #     print(std)

# for index,value in enumerate(students,start = 1):
#     print(f"Sinh viên thứ {index} là {value}")

# Yêu cầu tạo 1 mảng sinh viên cho  người dùng nhập vào số lượng sinh viên thêm từng sinh viên vào bên trong list
# hiển thị từng sinh viên ra màn hình
students = []

number_student = int(input("Nhap so luong sinh viên : "))

for i in range(number_student):
    std_name = input(f"Nhập tên sinh viên thứ {i +1} :")
    students.append(std_name)

# print(f"Danh sách sinh viên là : {students}")
print("DANH SÁCH SINH VIÊN")
for index,value in enumerate(students,start=1):
    print(f"Sinh viên thứ {index} là {value}")

find_student = input("Nhập tên sinh viên cần tìm : ")
# for i in range(0,len(students)):
#     if (students[i] == find_student) :
#         print(f"Tìm thấy sinh viên tại vị trí thứ {i}")
#         break
#     else:
#         print("Không tìm thấy")

for index,value in enumerate(students,start=0):
    if find_student.lower() in value.lower():
        print(f"Tìm thấy sinh viên tại vị trí thứ {index} và tên là {value}")
        

# tạo 1 mảng số nguyên gồm 10 số và dùng thuật toán bubble sort để sắp xếp
# Mảng số nguyên gồm 10 số (chưa sắp xếp)
number = [9, 3, 7, 1, 10, 2, 8, 5, 4, 6]
n = len(number)
for i in range(n - 1):
    for j in range(n - i - 1):
        if number[j] > number[j + 1]:
            number[j], number[j + 1] = number[j + 1], number[j]
print("Mảng sau khi sắp xếp:", number)