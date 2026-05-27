delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm "GE004" vào cuối danh sách -> Dùng append()
delivery_orders.append("GE004")
print(f"{delivery_orders}")

# Thêm "GE000" vào đầu danh sách -> Dùng insert()
delivery_orders.insert(0, "GE000")
print(f"{delivery_orders}")

# Sửa "GE002" thành "GE002 - UPDATE" -> Dùng gán
delivery_orders[2] = "GE002 - UPDATE" # Ở code lỗi trong bài,
                                      # delivery_orders[1] = "GE002-UPDATED"
                                      # Vì đã thêm đơn "GE000" trước đó, nên
                                      # việc sửa "GE002" ở chỉ số index [1] là sai 
print(f"{delivery_orders}")

# Xóa "GE003-CANCEL" -> Dùng lệnh remove()
delivery_orders.remove("GE003-CANCEL")
# Ở Code mẫu lỗi đã dùng "delivery_orders.remove(3)",
# Nhưng lệnh remove() xóa dựa trên giá trị -> Nguyên nhân gây lỗi
print(f"{delivery_orders}")

# Lấy ra đơn cuối để giao cho khách -> Lấy và xóa đơn đó khỏi danh sách
transferred_order = delivery_orders.pop()
print(f"Đơn hàng đã gửi đi: {transferred_order}")