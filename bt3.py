order_list = ["GE001","GE002","GE003"]

while True :
    print("=== HE THONG QUAN LY DON HANG GRAB EXPRESS ===")
    print("1 . Hien thi danh sach don hang")
    print("2 . Them don hang")
    print("3 . Xoa don hang theo ma")
    print("4 . Thoat chuong trinh")
    choice = input("Nhap chuc nang tu (1-4) : ")
    match(choice):
        case "1":
            for index,value in enumerate(order_list,start=0):
                print(f"{index}. {value}")
        case "2":
            add_order = input("Nhap ma don hang moi : ").strip().upper()
            order_list.append(add_order)
            print("Da them thanh cong")
        case "3":
            del_order = input("Nhap ma don hang can xoa : ").strip().upper()
            if del_order in order_list:
                order_list.remove(del_order)
                print("Da xoa thanh cong")
            else:
                print("Khong tim thay ma don hang can xoa")
        case "4":
            print("THOAT CHUONG TRINH")
            break
        case _:
            print("Lua chon khong hop le")