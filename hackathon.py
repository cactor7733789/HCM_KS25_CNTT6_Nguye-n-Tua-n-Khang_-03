list_customer = [
    {
        'id': 'KH001',
        'name': 'Trần Minh Cường',
        'phone': '0987654321',
        'total_spending': 12500000,
        'purchase': 5,
        'discount': 0.05,
        'rank': 'Vàng'
    },
    {
        'id': 'KH002',
        'name': 'Lại Vũ Huyền Trân',
        'phone': '0922776555',
        'total_spending': 50000000,
        'purchase': 2,
        'discount': 0.1,
        'rank': 'Kim cương'
    },
    {
        'id': 'KH003',
        'name': 'Nguyễn Đăng Khoa',
        'phone': '0999232166',
        'total_spending': 7000000,
        'purchase': 2,
        'discount': 0.02,
        'rank': 'Bạc'
    },
    {
        'id': 'KH004',
        'name': 'Từ Nhân Đức',
        'phone': '0927287207',
        'total_spending': 1000000,
        'purchase': 1,
        'discount': 0,
        'rank': 'Đồng'
    }
]

def check_user_input(prompt:str , type_input:str = 'str'):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("dữ liệu không được để trống!")
            continue
        if type_input == 'int':
            try:
                value = int(user_input)
            except ValueError:
                print("dữ liệu không hợp lệ!")
                continue
            if value < 0:
                print("dữ liệu không được âm!")
                continue
            return value
        return user_input
    
def show_customer(list_customer):
    print(f'''
--------Danh sách khách hàng---------
{"ID":<10}|{"Name":<20}|{"Phone":<15}|{"Tổng chi tiêu":<15}|{"Số lần mua":<10}|{"Chiết khấu":<10}|{"Hạng":<10}
''')
    for item in list_customer:
        print(f'''
{item.get('id'):<10}|{item.get('name'):<20}|{item.get('phone'):<15}|{item.get('total_spending'):<15}|{item.get('purchase'):<10}|{int(item.get('discount')*100)}%    |{item.get('rank'):<10}
''')

def math_discount_rank(total_spend):
    if total_spend < 5000000:
        rank = 'Đồng'
        discount = 0
    elif total_spend >= 5000000 and total_spend < 15000000:
        rank = 'Bạc'
        discount = 0.02
    elif total_spend >= 15000000 and total_spend < 30000000:
        rank = 'Vàng'
        discount = 0.05
    elif total_spend >= 30000000:
        rank = 'Kim cương'
        discount = 0.1
    return rank,discount

def add_new_customer(list_customer):
    while True:
        new_id = check_user_input('Nhập mã khách hàng: ')
        flag = False
        for item in list_customer:
            if item.get('id') ==  new_id:
                print("Mã khách hàng bị trùng, nhập lại!")
                flag = True
                continue
        if flag == False:
            new_name = check_user_input('Nhập tên: ')
            new_phone = check_user_input('nhập số điện thoại: ')
            total_spend = check_user_input('nhập tổng chi tiêu: ','int')
            new_purchase = check_user_input('nhập số lần mua ban đầu: ','int')
            new_rank , new_discount = math_discount_rank(total_spend)
            new_customer = {
            'id': new_id,
            'name': new_name,
            'phone': new_phone,
            'total_spending': total_spend,
            'purchase': new_purchase,
            'discount': new_discount,
            'rank': new_rank
        }
            list_customer.append(new_customer)
            print("Thêm khách hàng mới thành công!")
            return

def update_transaction(list_customer):
    while True:
        update_id = check_user_input('Nhập mã khách hàng: ')
        flag = False
        for item in list_customer:
            if item.get('id') == update_id:
                new_phone_cs = check_user_input('Nhập số điện thoại mới: ')
                new_total_spend = check_user_input('Nhập tổng chi tiêu: ','int')
                new_purchase = check_user_input('Nhập số lần đã mua hàng: ','int')
                math_discount_rank(new_total_spend)
                new_rank , new_discount = math_discount_rank(new_total_spend)
                item['phone'] = new_phone_cs
                item['total_spending'] = new_total_spend
                item['purchase'] = new_purchase
                item['discount'] = new_discount
                item['rank'] = new_rank
                print(f"Đã cập nhật khách hàng {item.get('name')} thành công!")
                return
        if flag == False:
            print("Mã khách hàng không tồn tại!")
            continue

def remove_customer(list_customer):
    while True:
        id_input = check_user_input('Nhập mã khách hàng: ')
        flag = False
        for item in list_customer:
            if item.get('id') == id_input:
                flag = True
                user_choice = check_user_input('Bạn chắc chắn muốn xoá chứ! (Y/N): ').lower()
                if user_choice == 'y':
                    list_customer.remove(item)
                    print("Xoá khách hàng thành công!")
                    return
                elif user_choice == 'n':
                    print("Thoát!")
                    return
        if flag == False:
            print("Không tìm thấy khách hàng!")

def find_customer(list_customer):
    while True:
        print('''
------Menu-------
1. Tìm chính xác theo mã KH
2. Tìm gần đúng (Tên KH)                  
''')
        choice_input = check_user_input("nhập lựa chọn của bạn (1-2): ",'int')
        if not choice_input in (1,2):
            print("Vui lòng nhập đúng!")
            continue
        else:
            if choice_input == 1:
                input_id = check_user_input('Nhập mã KH: ')
                for item in list_customer:
                    if item.get('id') == input_id:
                        print(f'''
--------Danh sách khách hàng---------
{"ID":<10}|{"Name":<20}|{"Phone":<15}|{"Tổng chi tiêu":<15}|{"Số lần mua":<10}|{"Chiết khấu":<10}|{"Hạng":<10}
''')
                        print(f'''
{item.get('id'):<10}|{item.get('name'):<20}|{item.get('phone'):<15}|{item.get('total_spending'):<15}|{item.get('purchase'):<10}|{int(item.get('discount')*100)}%    |{item.get('rank'):<10}
''')
                        return
            if choice_input == 2:
                input_name = check_user_input('Nhập tên KH: ').lower()
                for item in list_customer:
                    if input_name in item.get('name').lower():
                        print(f'''
--------Danh sách khách hàng---------
{"ID":<10}|{"Name":<20}|{"Phone":<15}|{"Tổng chi tiêu":<15}|{"Số lần mua":<10}|{"Chiết khấu":<10}|{"Hạng":<10}
''')
                        print(f'''
{item.get('id'):<10}|{item.get('name'):<20}|{item.get('phone'):<15}|{item.get('total_spending'):<15}|{item.get('purchase'):<10}|{int(item.get('discount')*100)}%    |{item.get('rank'):<10}
''')
                        return

def count_rank(list_customer):
    copper = 0
    silver = 0
    gold = 0
    diamond = 0
    for item in list_customer:
        if item.get('rank') == 'Đồng':
            copper = copper + 1
        elif item.get('rank') == 'Bạc':
            silver = silver + 1
        elif item.get('rank') == 'Vàng':
            gold = gold + 1
        elif item.get('rank') == 'Kim cương':
            diamond = diamond + 1
    print('-----Thống kê hạng------')
    print(f'ĐỒNG: {copper} khách hàng') 
    print(f'BẠC: {silver} khách hàng') 
    print(f'VÀNG: {gold} khách hàng') 
    print(f'KIM CƯƠNG: {diamond} khách hàng')   
    return

def main():
    while True:
        print('''
---------Menu---------
1. Hiển thị danh sách khách hàng
2. Đăng kí khách hàng mới
3. Cập nhật thông tin giao dịch
4. Xoá dữ liệu khách hàng
5. Tìm kiếm khách hàng
6. Thống kê phân hạng thành viên
7. Phân hạng khách hàng tự động
8. Thoát chương trình                                                                                                  
''')
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case '1':
                show_customer(list_customer)
            case '2':
                add_new_customer(list_customer)
            case '3':
                update_transaction(list_customer)
            case '4':
                remove_customer(list_customer)
            case '5':
                find_customer(list_customer)
            case '6':
                count_rank(list_customer)
            case '7':
                print('Hàm ở line 50!')
            case '8':
                print("thoát chương trình!")
                break
            case _:
                print("Vui lòng nhập từ (1-8)!")
main()