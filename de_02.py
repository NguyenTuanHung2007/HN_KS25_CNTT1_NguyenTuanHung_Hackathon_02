product_list = [
    {
        'id': 'SP001',
        'product_name': 'Chuot khong day Logitech',
        'price': 250000,
        'stock': 15,
        'safety_stock': 20,
    },
    {
        'id': 'SP002',
        'product_name': 'May tinh bang Apple',
        'price': 500000,
        'stock': 33,
        'safety_stock': 10,
    },
    {
        'id': 'SP003',
        'product_name': 'Ban phim Dare-u',
        'price': 300000,
        'stock': 30,
        'safety_stock': 30,
    }
]

def calc_total(p):
    return p['stock'] * p['price']


def status_classify(p):
    if p['stock'] == 0:
        return 'Hết hàng'
    if p['stock'] < p['safety_stock']:
        return 'Cảnh báo'
    if p['stock'] >= p['safety_stock'] and p['stock'] <= 3 * p['safety_stock']:
        return 'An toàn'
    return 'Quá tải'

def show_product(product_list):
    if not product_list:
        print('Kho đang trống')
        return

    print('---- Danh sách sản phẩm ----')
    for p in product_list:
        total = calc_total(p)
        status = status_classify(p)
        print(
            f"ID: {p['id']} | Name: {p['product_name']} | Price: {p['price']} | "
            f"Stock: {p['stock']} | Safety stock: {p['safety_stock']} | "
            f"Total: {total} | Status: {status}"
        )


def add_product(product_list):
    print('---- Khai báo sản phẩm mới ----')
    new_id = input('Nhập ID sản phẩm: ').strip()

    for p in product_list:
        if p['id'] == new_id:
            print('ID đã tồn tại')
            return

    new_name = input('Nhập tên sản phẩm: ').strip()
    try:
        new_price = int(input('Nhập giá vốn (price): ').strip())
        new_stock = int(input('Nhập số lượng tồn kho (stock): ').strip())
        new_safety = int(input('Nhập mức an toàn (safety_stock): ').strip())
    except ValueError:
        print('Dữ liệu không hợp lệ. Vui lòng nhập số nguyên')
        return

    if new_price < 0 or new_stock < 0 or new_safety < 0:
        print('Giá trị nhập vào không được âm')
        return

    product_list.append(
        {
            'id': new_id,
            'product_name': new_name,
            'price': new_price,
            'stock': new_stock,
            'safety_stock': new_safety,
        }
    )
    print('Đã thêm sản phẩm thành công')


def update_stock_and_price(product_list):
    print('---- Cập nhật số lượng và giá vốn ----')
    target_id = input('Nhập ID sản phẩm cần cập nhật: ').strip().upper()

    for p in product_list:
        if p['id'] == target_id:
            try:
                new_price = int(input('Nhập giá vốn mới (price): ').strip())
                new_stock = int(input('Nhập số lượng tồn kho mới (stock): ').strip())
            except ValueError:
                print('Dữ liệu không hợp lệ. Vui lòng nhập số nguyên')
                return

            if new_price < 0 or new_stock < 0:
                print('Giá/stock không được âm')
                return

            p['price'] = new_price
            p['stock'] = new_stock
            print('Cập nhật thành công')
            return

    print('Không tìm thấy sản phẩm với ID đã nhập')


def delete_product(product_list):
    print('---- Xoá sản phẩm khỏi danh mục ----')
    target_id = input('Nhập ID sản phẩm cần xoá: ').strip().upper()

    for i, p in enumerate(product_list):
        if p['id'] == target_id:
            confirm = input('Bạn có muốn xoá sản phẩm này khỏi danh mục không? (Y/N): ').strip().upper()
            if confirm == 'Y':
                product_list.pop(i)
                print('Đã xoá sản phẩm thành công')
                return
            else:
                return
    print('Không tìm thấy sản phẩm với ID đã nhập')


def find_product_by_id(product_list):
    print('---- Tìm kiếm sản phẩm theo ID ----')
    target_id = input('Nhập ID sản phẩm: ').strip().upper()

    for p in product_list:
        if p['id'] == target_id:
            total = calc_total(p)
            status = status_classify(p)
            print(
                f"ID: {p['id']} | Name: {p['product_name']} | Price: {p['price']} | "
                f"Stock: {p['stock']} | Safety stock: {p['safety_stock']} | "
                f"Total: {total} | Status: {status}"
            )
            return

    print('Không tìm thấy sản phẩm với ID đã nhập')
    
def display_status(product_list):
    if not product_list:
                print('Kho đang trống')
    else:
        counts = {'Hết hàng': 0, 'Cảnh báo': 0, 'An toàn': 0, 'Quá tải': 0}
        for p in product_list:
            counts[status_classify(p)] += 1
        print('---- Thống kê trạng thái kho hàng ----')
        for k, v in counts.items():
            print(f'{k}: {v}')

def main():
    while True:
        print('---- QUẢN LÝ SẢN PHẨM TRONG KHO ----')
        print('1. Hiển thị danh sách')
        print('2. Khai báo sản phẩm mới')
        print('3. Cập nhật số lượng và giá vốn')
        print('4. Xoá sản phẩm khỏi danh mục')
        print('5. Tìm kiếm sản phẩm theo id')
        print('6. Thống kê trạng thái kho hàng')
        print('7. Phân loại trạng thái tự động')
        print('8. Thoát chương trình')

        choice = input('Vui lòng nhập lựa chọn (1-8): ').strip()

        if choice == '1':
            show_product(product_list)
        elif choice == '2':
            add_product(product_list)
        elif choice == '3':
            update_stock_and_price(product_list)
        elif choice == '4':
            delete_product(product_list)
        elif choice == '5':
            find_product_by_id(product_list)
        elif choice == '6':
            display_status(product_list)
        elif choice == '7':
            show_product(product_list)
        elif choice == '8':
            print('Thoát chương trình')
            break
        else:
            print('Lựa chọn không hợp lệ')
            
main()

