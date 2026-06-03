available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_ticket_cost(quantity, ticket_class):
    if ticket_class == 1:
        price_per_ticket = BASE_PRICE
    else:
        price_per_ticket = BASE_PRICE * 1.5
    subtotal = quantity * price_per_ticket
    service_fee = subtotal * 0.05
    total = subtotal + service_fee
    return total


def book_ticket(quantity, ticket_class, total_cost):
    global available_seats
    global flight_revenue
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return
    available_seats -= quantity
    flight_revenue += total_cost

    if ticket_class == 1:
        class_name = "Economy"
        price_per_ticket = BASE_PRICE
    else:
        class_name = "Business"
        price_per_ticket = BASE_PRICE * 1.5

    subtotal = quantity * price_per_ticket
    service_fee = subtotal * 0.05
    print("-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Phí dịch vụ (5%): ${service_fee}")
    print(f"Tổng thanh toán: ${total_cost}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def cancel_ticket(quantity):
    global available_seats
    global flight_revenue

    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0
    refund = quantity * BASE_PRICE * 0.8
    available_seats += quantity
    flight_revenue -= refund
    return refund


def show_flight_status():
    """
    Hiển thị báo cáo tình trạng chuyến bay:
    - Sức chứa tối đa
    - Ghế đã đặt
    - Ghế trống
    - Tổng doanh thu hiện tại
    """
    booked_seats = 50 - available_seats

    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


while True:
    print("============= SKYBOOKING SYSTEM =============")
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("=============================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case "1":
            print("--- ĐẶT VÉ MÁY BAY ---")

            quantity = int(input("Nhập số lượng vé: "))

            if quantity <= 0:
                print("Lỗi: Số lượng vé phải lớn hơn 0.")
                continue

            ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

            if ticket_class != 1 and ticket_class != 2:
                print("Lỗi: Hạng vé không hợp lệ.")
                continue

            total_cost = calculate_ticket_cost(quantity, ticket_class)
            book_ticket(quantity, ticket_class, total_cost)

        case "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")

            quantity = int(input("Nhập số lượng vé muốn hủy: "))

            if quantity <= 0:
                print("Lỗi: Số lượng vé phải lớn hơn 0.")
                continue

            refund = cancel_ticket(quantity)

            if refund > 0:
                print(
                    f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund} (80% giá cơ bản)."
                )
                print(f"Ghế trống hiện tại: {available_seats}")

        case "3":
            show_flight_status()

        case "4":
            print("Đóng hệ thống SKYBOOKING...")
            print("Kết thúc phiên làm việc.")
            break

        case _:
            print("Lựa chọn không hợp lệ.")