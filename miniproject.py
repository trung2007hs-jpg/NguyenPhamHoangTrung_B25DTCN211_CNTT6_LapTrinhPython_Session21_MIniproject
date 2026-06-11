import logging

logging.basicConfig(
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

devices = [
    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
]

def show_devices(list_device):
    if not list_device:
        print('Hệ thống hiện chưa có thiết bị giám sát nào!')
        return
    print('--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---')
    print(f"{'MÃ TB':<6} | {'VỊ TRÍ PHÂN XƯỞNG':<20} | {'CHỈ SỐ CŨ':>9} | {'CHỈ SỐ MỚI':>10} | {'TRẠNG THÁI':<10}")
    print('-'*70)
    for device in list_device:
        print(f"{device['id']:<6} | {device['location']:<20} | {device['old_index']:>9} | {device['new_index']:>10} | {device['status']:<10}")
    print('-'*70)
    
def find_device(list_device, device_id):
    for device in list_device:
        if device_id.strip().upper() == device['id']:
            return device
    return

def input_electricity_index(message):
    while True:
        try:
            ele_index = int(input(message))
            if ele_index >= 0:
                return ele_index
            print('Chỉ số điện phải là số không âm')
        except ValueError:
            print('Chỉ số điện phải là số')
    
def update_index(list_device):
    input_id = input('Nhập mã thiết bị: ').strip().upper()
    if not input_id:
        print('Mã thiết bị không được để trống')
        return
    device = find_device(list_device, input_id)
    if device is None:
        print(f'[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống')
        return
    old_index = input_electricity_index('Nhập chỉ số cũ: ')
    while True:
        new_index = input_electricity_index('Nhập chỉ số mới: ')
        if new_index >= old_index:
            break
        print('[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ! Vui lòng nhập lại.')
    device['old_index'] = old_index
    device['new_index'] = new_index
    print(f'[Thành công]: Thiết bị {input_id} đã được cập nhật số liệu mới')
    
def calculate_electricity(old_idx, new_idx):
    return new_idx - old_idx
    
def active_warning_overload(list_device):
    input_id = input('Nhập mã thiết bị cần duyệt: ').strip().upper()
    if not input_id:
        print('Mã thiết bị không được để trống')
        return
    device = find_device(list_device, input_id)
    if device is None:
        print(f'[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống')
        return
    calculate = calculate_electricity(device['old_index'], device['new_index'])
    if device['status'] == 'Overload':
        print(f'[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!')
        return
    if calculate > 5000 and device['status'] == 'Normal':
        device['status'] = 'Overload' 
        print(f"Tìm thấy thiết bị tại: {device['location']} (Lương tiêu thụ: {calculate} kwh)")
        logging.warning(f'[Cảnh báo]: Thiết bị {input_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!')
        print(f'[Thành công]: Thiết bị {input_id} đã được kích hoạt trạng thái OVERLOAD!')
    else:
        print(f"Thiết bị {input_id} hoạt động bình thường (Tiêu thụ: {calculate} kWh). Chưa đạt ngưỡng Overload.")
        
def calculate_total_electric(list_device):
    total_consumption = 0
    for device in list_device:
        total_consumption += (device['new_index'] - device['old_index'])
    base_price = 3000
    total_money_before = total_consumption * base_price
    if total_consumption >= 50000:
        discount_percent = 3
    else:
        discount_percent = 0
    discount_amount = total_money_before * (discount_percent / 100)
    total_money_after = total_money_before - discount_amount
    return (total_consumption, discount_percent, total_money_after)
        
    
def main():
    while True:
        print('''
==============================================
    SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
==============================================
1. Xem danh sách thiết bị giám sát
2. Cập nhật chỉ số điện tiêu thụ (Check-in)
3. Kích hoạt trạng thái cảnh báo quá tải
4. Tính tổng lượng điện & Chi phí năng lượng
5. Thoát chương trình
==============================================''')
        try:
            choice = int(input('Mời chọn chức năng (1-5): '))
            match choice:
                case '1':
                    show_devices(devices)
                case '2':
                    update_index(devices)
                case '3':
                    active_warning_overload(devices)
                case '4':
                    print('\n--- TÍNH TOÁN CHI PHÍ NĂNG LƯỢNG TOÀN NHÀ MÁY ---')
                    total_kwh, discount, total_vnd = calculate_total_electric(devices)
                    print(f"Tổng lượng điện tiêu thụ thực tế : {total_kwh:,} kWh")
                    print(f"Phần trăm chiết khấu áp dụng    : {discount}%")
                    print(f"Tổng tiền điện sau chiết khấu   : {total_vnd:,.0f} VND")
                case '5':
                    print('Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!')
                    print('[Chương trình kết thúc]')
                    break
                case _:
                    print('Lựa chọn không hợp lệ')
        except ValueError:
            print('Lựa chọn phải là số')

if __name__ == '__main__':
    main()