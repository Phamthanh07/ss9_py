# Danh sách ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm "GE104" vào cuối danh sách
express_orders.append("GE104")

# Chèn "GE100-FAST" vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa "GE102-WRONG" thành "GE102-UPDATED"
express_orders[1] = "GE102-UPDATED"

# Xóa "GE103-CANCEL" vì khách đã hủy đơn
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra khỏi danh sách
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
