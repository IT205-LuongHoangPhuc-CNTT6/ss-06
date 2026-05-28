laptop = 0
phone = 0
tablet = 0

while True:
    print("\n" + "="*35)
    print("      HỆ THỐNG QUẢN LÝ KHO")
    print("="*35)
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("-" * 35)
    
    choice = input("Vui lòng chọn chức năng (1-5): ")
    
    if choice == '1':
        print("\n--- 📊 BÁO CÁO TỒN KHO ---")
        print(f"Laptop ({laptop}): ", end="")
        for _ in range(laptop):
            print("*", end="")
        print()
        print(f"Điện thoại ({phone}): ", end="")
        for _ in range(phone):
            print("*", end="")
        print()
        print(f"Máy tính bảng ({tablet}): ", end="")
        for _ in range(tablet):
            print("*", end="")
        print()
        
    elif choice == '2':
        print("\n--- 📥 NHẬP KHO ---")
        print("1 - Laptop | 2 - Điện thoại | 3 - Máy tính bảng")
        item_choice = input("Chọn mặt hàng cần nhập (1-3): ")
        
        if item_choice in ['1', '2', '3']:
            while True:
                try:
                    qty = int(input("Nhập số lượng cần thêm: "))
                    if qty < 0:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
            
            if item_choice == '1':
                laptop += qty
            elif item_choice == '2':
                phone += qty
            elif item_choice == '3':
                tablet += qty
                
            print("✅ Nhập kho thành công!")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")
            
    elif choice == '3':
        print("\n--- 📤 XUẤT KHO ---")
        print("1 - Laptop | 2 - Điện thoại | 3 - Máy tính bảng")
        item_choice = input("Chọn mặt hàng cần xuất (1-3): ")
        
        if item_choice in ['1', '2', '3']:
            while True:
                try:
                    qty = int(input("Nhập số lượng cần xuất: "))
                    if qty < 0:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
            
            if item_choice == '1':
                if qty > laptop:
                    print("❌ Không đủ hàng! Hủy giao dịch.")
                else:
                    laptop -= qty
                    print("✅ Xuất kho thành công!")
                    
            elif item_choice == '2':
                if qty > phone:
                    print("❌ Không đủ hàng! Hủy giao dịch.")
                else:
                    phone -= qty
                    print("✅ Xuất kho thành công!")
                    
            elif item_choice == '3':
                if qty > tablet:
                    print("❌ Không đủ hàng! Hủy giao dịch.")
                else:
                    tablet -= qty
                    print("✅ Xuất kho thành công!")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")
            
    elif choice == '4':
        print("\n--- ⚠️ CẢNH BÁO TỒN KHO ---")
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm).")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone} sản phẩm).")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet} sản phẩm).")
            
        if laptop >= 10 and phone >= 10 and tablet >= 10:
            print("Tất cả mặt hàng đều ở mức an toàn (>= 10 sản phẩm).")
            
    elif choice == '5':
        print("\nĐã thoát hệ thống. Chúc bạn một ngày làm việc hiệu quả!")
        break
        
    else:
        print("\n❌ Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")