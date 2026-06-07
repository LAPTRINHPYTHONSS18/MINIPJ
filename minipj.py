# Khởi tạo dữ liệu toàn cục
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def calculate_ticket_price(quantity, ticket_class):
    """
    Tính tổng chi phí vé máy bay dựa trên số lượng và hạng vé.
    :param quantity: int, số lượng vé muốn mua
    :param ticket_class: int, hạng vé (1: Economy, 2: Business)
    :return: float, tổng chi phí cuối cùng đã bao gồm 5% phí dịch vụ
    """
    price_per_ticket = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
    subtotal = quantity * price_per_ticket
    service_fee = subtotal * 0.05
    return subtotal + service_fee

def process_booking(quantity, ticket_class):
    """Xử lý logic đặt vé và cập nhật doanh thu."""
    global available_seats, flight_revenue
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return
    
    total_cost = calculate_ticket_price(quantity, ticket_class)
    available_seats -= quantity
    flight_revenue += total_cost
    
    print("\n-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {'Business' if ticket_class == 2 else 'Economy'}")
    print(f"Tổng thanh toán: ${total_cost:.1f}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

def process_refund(quantity):
    """Xử lý logic hoàn vé."""
    global available_seats, flight_revenue
    # Kiểm tra Bẫy 2: Hủy khống vé
    if (available_seats + quantity) > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return
    
    refund_amount = quantity * (BASE_PRICE * 0.8)
    available_seats += quantity
    flight_revenue -= refund_amount
    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
    print(f"Ghế trống hiện tại: {available_seats}")

def print_flight_status():
    """
    In báo cáo tình trạng chuyến bay hiện tại.
    """
    print(f"\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {50 - available_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay\n2. Hủy vé & Hoàn tiền\n3. Xem tình trạng chuyến bay\n4. Đóng hệ thống")
        print("=============================================")
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            try:
                qty = int(input("Nhập số lượng vé: "))
                cls = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if qty <= 0 or cls not in [1, 2]: print("Dữ liệu không hợp lệ!")
                else: process_booking(qty, cls)
            except ValueError: print("Vui lòng nhập số nguyên cho số lượng và hạng vé!")
        elif choice == '2':
            try:
                qty = int(input("Nhập số lượng vé muốn hủy: "))
                if qty <= 0: print("Số lượng không hợp lệ!")
                else: process_refund(qty)
            except ValueError: print("Vui lòng nhập số nguyên!")
        elif choice == '3':
            print_flight_status()
        elif choice == '4':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else: print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()