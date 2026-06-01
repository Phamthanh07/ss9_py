order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    print("=== HE THONG QUAN LY DON HANG GRAB EXPRESS ===")
    print("1.Hien thi danh sach don hang")
    print("2.Cap nhat danh sach don hang")
    print("3.Thong ke don hang theo trang thai")
    print("4.Thoat chuong trinh")
    choice = input("Nhap chuc nang tu (1-4) : ")

    match(choice):
        case "1":
            print("Danh sach don hang hien tai :")
            for index,value in enumerate(order_list,start=1):
                print(f"{index}. {value}")
        case "2":
            while True:
                print("---- CAP NHAT DON HANG ----")
                print("1.Them don hang moi")
                print("2.Sua don hang theo vi tri")
                print("3.Xoa don hang theo vi tri")
                print("4. Quay lai menu chinh")

                choice = input("Nhap chuc nang cap nhat don hang(1-4) :")
                match(choice):
                    case "1":
                        add_order_id = input("Nhap ma don hang : ").strip().upper()
                        add_order_status = input("Nhap trang thai don hang :").strip().upper()
                        order = (f"{add_order_id} - {add_order_status}").strip().upper()
                        order_list.append(order)
                        print("Da them thanh cong")
                    case "2":
                        order_index = input("Nhap vi tri can sua : ")
                        if order_index.isdigit():
                            new_id_order = input("Nhap ma don hang moi : ").strip().upper()
                            new_status_order = input("Nhap trang thai don hang moi : ").strip().upper()
                        order_list[int(order_index) - 1] = (f"{new_id_order} - {new_status_order}").strip().upper()
                    case "3":
                        del_id_order = int(input("Nhap vi tri can xoa : "))
                        if 1<= del_id_order <= len(order_list):
                            order_list.pop(del_id_order - 1)
                            print("Xoa thanh cong")
                        else:
                            print("khong ton tai")
                    case "4":
                        print("Quay lai menu chinh")
                        break
                    case _:
                        print("Khong hop le")
        case "3":
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            for order in order_list:
                parts = order.split(" - ")
                status = parts[1]

                if status == "PENDING":
                    pending += 1
                elif status == "DELIVERING":
                    delivering += 1
                elif status == "COMPLETED":
                    completed += 1
                elif status == "CANCELLED":
                    cancelled += 1

            print("===== THONG KE DON HANG =====")
            print(f"PENDING: {pending}")
            print(f"DELIVERING: {delivering}")
            print(f"COMPLETED: {completed}")
            print(f"CANCELLED: {cancelled}")
            print(f"Tong so don hang: {len(order_list)}")

        case "4":
            print("THOAT CHUONG TRINH")
            break
        case _:
            print("Lua chon khong hop le")
