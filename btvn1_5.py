# Dữ liệu lô hàng
raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:

    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    # Chức năng 1
    if choice == "1":

        print("\nChuỗi dữ liệu gốc:")
        print(raw_batch)

    # Chức năng 2
    elif choice == "2":

        product_list = raw_batch.split(";")

        valid_count = 0
        total_count = 0

        print("\n{:<10} {:<10} {:<10} {:<10} {:<25}".format(
            "MÃ SP",
            "XUẤT XỨ",
            "NĂM SX",
            "SERIAL",
            "TRẠNG THÁI"
        ))

        print("-" * 65)

        for product in product_list:

            product = product.strip().upper()

            if product == "":
                continue

            total_count += 1

            parts = product.split("-")

            product_code = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            # Kiểm tra serial
            if serial.isdigit():
                status = "Pass"
                valid_count += 1
            else:
                status = "Lỗi Serial - Reject"

            print("{:<10} {:<10} {:<10} {:<10} {:<25}".format(
                product_code,
                country,
                year,
                serial,
                status
            ))

        print("\nĐã giải mã thành công",
              valid_count,
              "sản phẩm hợp lệ / Tổng số",
              total_count,
              "sản phẩm.")

    # Chức năng 3
    elif choice == "3":

        search_serial = input("Nhập 2 số cuối của Serial cần tìm: ")

        search_serial = search_serial.strip()

        product_list = raw_batch.split(";")

        found = False

        for product in product_list:

            product = product.strip().upper()

            if product == "":
                continue

            parts = product.split("-")

            product_code = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            # So sánh 2 ký tự cuối serial
            if serial[-2:] == search_serial:

                print("\nThông tin sản phẩm:")
                print("Mã SP:", product_code)
                print("Xuất xứ:", country)
                print("Năm sản xuất:", year)
                print("Serial:", serial)

                found = True

        if found == False:
            print("Không tìm thấy sản phẩm phù hợp")

    # Chức năng 4
    elif choice == "4":

        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break

    # Nhập sai menu
    else:

        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")