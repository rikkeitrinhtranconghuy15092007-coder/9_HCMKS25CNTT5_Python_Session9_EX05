# Phân tích và thiết kế giải pháp (Ngắn gọn)1. Phân tích Input/OutputDữ liệu hệ thống: List chứa chuỗi định dạng "MÃ_ĐƠN - TRẠNG_THÁI".Input: Lựa chọn menu (String) và Mã đơn hàng cần xử lý từ bàn phím (String).Output: Thông báo cập nhật thành công hoặc báo lỗi nghiệp vụ tương ứng trên Console.2. Phương pháp giải quyết Edge Cases (Bẫy dữ liệu)Bẫy 1 & 2 (Tìm đơn/Chuẩn hóa): Dùng .strip().upper() để làm sạch chuỗi nhập. Duyệt qua list, dùng .startswith(ma_chuan + " - ") để định vị index của đơn hàng. Nếu duyệt hết list không thấy thì báo "Không tìm thấy mã đơn hàng."Bẫy 3, 4, 5 (Kiểm soát luồng trạng thái): Tách chuỗi bằng .split(" - ") lấy trạng thái hiện tại, sau đó ép điều kiện:Gán tài (2): Chỉ cho phép khi trạng thái là PENDING.Cập nhật giao hàng (3): Chỉ cho phép ASSIGNED $\rightarrow$ DELIVERING $\rightarrow$ COMPLETED.Hủy đơn (4): Chỉ cho phép khi đang là PENDING hoặc ASSIGNED.Bẫy 6 (Nhập sai menu): Dùng nhánh else cuối cùng của cấu trúc menu để lọc các giá trị ngoài '1' đến '5'.

order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")
    
    user_choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    print("-" * 50)
    
    if user_choice == "1":
        if not order_list:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
                
    elif user_choice in ["2", "3", "4"]:
        input_id = input("Nhập mã đơn hàng cần xử lý: ")
        target_id = input_id.strip().upper()
        
        found_index = -1
        current_status = ""
        
        for i in range(len(order_list)):
            if order_list[i].startswith(target_id + " - "):
                found_index = i
                current_status = order_list[i].split(" - ")[1].strip()
                break
                
        if found_index == -1:
            print("Không tìm thấy mã đơn hàng.")
            continue
            
        if user_choice == "2":
            if current_status == "PENDING":
                order_list[found_index] = f"{target_id} - ASSIGNED"
                print(f"Thành công: Đã gán tài xế cho đơn hàng '{target_id}'.")
            else:
                print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                
        elif user_choice == "3":
            if current_status == "ASSIGNED":
                order_list[found_index] = f"{target_id} - DELIVERING"
                print(f"Thành công: Đơn hàng '{target_id}' đã chuyển sang trạng thái: DELIVERING.")
            elif current_status == "DELIVERING":
                order_list[found_index] = f"{target_id} - COMPLETED"
                print(f"Thành công: Đơn hàng '{target_id}' đã hoàn tất giao hàng (COMPLETED).")
            elif current_status == "PENDING":
                print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
            elif current_status == "COMPLETED":
                print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
            elif current_status == "CANCELLED":
                print("Đơn hàng đã bị hủy, không thể cập nhật.")
                
        elif user_choice == "4":
            if current_status in ["PENDING", "ASSIGNED"]:
                order_list[found_index] = f"{target_id} - CANCELLED"
                print(f"Thành công: Đơn hàng '{target_id}' đã được hủy (CANCELLED).")
            elif current_status == "DELIVERING":
                print("Đơn hàng đang được giao, không thể hủy.")
            elif current_status == "COMPLETED":
                print("Đơn hàng đã hoàn tất, không thể hủy.")
            elif current_status == "CANCELLED":
                print("Đơn hàng đã được hủy trước đó.")
                
    elif user_choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        