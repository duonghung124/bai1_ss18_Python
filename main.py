products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products():
    if not products:
        print("Cửa hàng chưa có sản phẩm nào!")
        return
    print("=" * 66)
    print(f"{'ID':<10} | {'name':<20} | {'price':<30}")
    for i in products:
        print(f"{i['id']:<10} | {i['name']:<20} | {i['price']:<30}")

def add_product():
    product_id = input('Nhập mã sản phẩm (ID): ').strip()
    while not product_id:
        product_id = input("Mã sản phẩm không được để trống! Nhập lại: ").strip()
        
    product_name = input("Nhập tên sản phẩm (name): ").strip()
    while not product_name:
        product_name = input("Tên không được để trống! Nhập lại: ").strip()
        
    price_str = input("Nhập giá tiền (price): ").strip()
    while True:
        try:
            product_price = int(price_str)
            if product_price > 0:
                break
            else:
                price_str = input("Giá bán phải lớn hơn 0! Nhập lại: ").strip()
        except ValueError:
            price_str = input("Giá bán phải là số nguyên! Nhập lại: ").strip()
            
    new_product = {
        "id": product_id,
        "name": product_name,
        "price": product_price
    }
    products.append(new_product)
    print("\nThêm sản phẩm thành công!")
def update_product():
    print("\n--- Cập nhật sản phẩm ---")
    id = input("Nhập ID cần cập nhật: ")
    for p in products:
        if p['id'] == id:
            p['name'] = input("Nhập tên mới: ")
            p['price'] = int(input("Nhập giá mới: "))
            print("Cập nhật thành công!")
            return
    print("Không tìm thấy ID sản phẩm!")
while True:
    print("\n" + "="*40)
    print("QUẢN LÝ CỦA HÀNG - MINI STOP")
    print("="*40)
    print("1. Xem danh sách sản phẩm hiện có")
    print("2. Thêm mới một sản phẩm")
    print("3. Cập nhật giá sản phẩm theo ID")
    print("4. Thoát chương trình")
    print("="*40)
    
    choice = input("Nhập vào lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        case "1":
            show_products()
        case "2":
            add_product()
        case "3":
            update_product()
        case "4":
            print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break 
        case _: 
            print("Lựa chọn không hợp lệ! Vui lòng chỉ nhập từ 1 đến 4.")