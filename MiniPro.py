orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("[Lỗi]: Không được để trống!")

def input_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("[Lỗi]: Giá trị phải > 0!")
        except:
            print("[Lỗi]: Vui lòng nhập số hợp lệ!")

def display_orders(order_list):
    if len(order_list) == 0:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return

    rows = ""
    for o in order_list:
        rows += f"{o['id']:<10}{o['name']:<25}{o['price']:<20}{o['status']:<10}\n"

    print(f"""DANH SÁCH ĐƠN HÀNG ĐẠI LÝ
{'MÃ ĐƠN':<10}{'TÊN ĐẠI LÝ':<25}{'GIÁ TRỊ (VND)':<20}{'TRẠNG THÁI':<10}
{rows}""")

def create_order(order_list):
    order_id = input_non_empty("Nhập mã đơn hàng: ")

    for o in order_list:
        if o['id'] == order_id:
            print("[Lỗi]: Mã đơn hàng đã tồn tại (ERR-01)")
            return

    name = input_non_empty("Nhập tên đại lý: ")
    price = input_positive_int("Nhập giá trị đơn hàng: ")

    order_list.append({
        'id': order_id,
        'name': name,
        'price': price,
        'status': 'Unpaid'
    })

    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo!")

def update_payment(order_list):
    order_id = input_non_empty("Nhập mã đơn hàng: ")

    for o in order_list:
        if o['id'] == order_id:
            if o['status'] == 'Paid':
                print("[Lỗi]: Đã thanh toán trước đó (ERR-04)")
                return

            o['status'] = 'Paid'
            print(f"[Thành công]: {order_id} đã thanh toán!")
            return

    print(f"[Lỗi]: Không tìm thấy đơn hàng (ERR-03)")

def calculate_revenue(order_list):
    total = 0
    for o in order_list:
        if o['status'] == 'Paid':
            total += o['price']

    rate = 5 if total >= 100000000 else 0
    discount = total * rate / 100

    return total, rate, discount

def main():
    while True:
        print("""QUẢN LÝ ĐƠN HÀNG - AGENT ORDER
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình""")

        try:
            choice = int(input("Chọn (1-5): "))
        except:
            print("[Lỗi]: Sai định dạng")
            continue

        if choice == 1:
            display_orders(orders)

        elif choice == 2:
            create_order(orders)

        elif choice == 3:
            update_payment(orders)

        elif choice == 4:
            total, rate, discount = calculate_revenue(orders)

            print(f"""BÁO CÁO TÀI CHÍNH
Tổng doanh thu: {total} VND
Chiết khấu: {rate}%
Số tiền chiết khấu: {discount} VND""")

        elif choice == 5:
            print("Thoát chương trình")
            break

        else:
            print("[Lỗi]: Lựa chọn không hợp lệ!")
    main()