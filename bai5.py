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

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:

        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")

        else:
            print("Danh sách đơn hàng hiện tại:")

            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    elif choice == 2:

        order_code = input(
            "Nhập mã đơn hàng cần gán tài xế: "
        )

        order_code = order_code.strip().upper()

        found = False

        for index in range(len(order_list)):

            parts = order_list[index].split(" - ")

            code = parts[0]

            status = parts[1]

            if code == order_code:

                found = True

                if status == "PENDING":

                    order_list[index] = (
                        code + " - ASSIGNED"
                    )

                    print(
                        "Đã gán tài xế cho đơn hàng",
                        code
                    )

                else:
                    print(
                        "Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý."
                    )

                break

        if found == False:
            print("Không tìm thấy mã đơn hàng.")

    elif choice == 3:

        order_code = input(
            "Nhập mã đơn hàng cần cập nhật: "
        )

        order_code = order_code.strip().upper()

        found = False

        for index in range(len(order_list)):

            parts = order_list[index].split(" - ")

            code = parts[0]

            status = parts[1]

            if code == order_code:

                found = True

                if status == "ASSIGNED":

                    order_list[index] = (
                        code + " - DELIVERING"
                    )

                    print(
                        "Đơn hàng đã chuyển sang trạng thái DELIVERING"
                    )

                elif status == "DELIVERING":

                    order_list[index] = (
                        code + " - COMPLETED"
                    )

                    print(
                        "Đơn hàng đã hoàn tất."
                    )

                elif status == "PENDING":

                    print(
                        "Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng."
                    )

                elif status == "COMPLETED":

                    print(
                        "Đơn hàng đã hoàn tất, không thể cập nhật tiếp."
                    )

                elif status == "CANCELLED":

                    print(
                        "Đơn hàng đã bị hủy, không thể cập nhật."
                    )

                break

        if found == False:
            print("Không tìm thấy mã đơn hàng.")

    elif choice == 4:

        order_code = input(
            "Nhập mã đơn hàng cần hủy: "
        )

        order_code = order_code.strip().upper()

        found = False

        for index in range(len(order_list)):

            parts = order_list[index].split(" - ")

            code = parts[0]

            status = parts[1]

            if code == order_code:

                found = True

                if status == "PENDING" or status == "ASSIGNED":

                    order_list[index] = (
                        code + " - CANCELLED"
                    )

                    print("Đơn hàng đã được hủy.")

                elif status == "DELIVERING":

                    print(
                        "Đơn hàng đang được giao, không thể hủy."
                    )

                elif status == "COMPLETED":

                    print(
                        "Đơn hàng đã hoàn tất, không thể hủy."
                    )

                elif status == "CANCELLED":

                    print(
                        "Đơn hàng đã được hủy trước đó."
                    )

                break

        if found == False:
            print("Không tìm thấy mã đơn hàng.")

    elif choice == 5:

        print("Thoát chương trình")

        break