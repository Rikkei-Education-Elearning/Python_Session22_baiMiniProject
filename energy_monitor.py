import logging


def show_devices(devices):
    """
    Hiển thị danh sách thiết bị.
    """
    if not devices:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\n—— DANH SÁCH THIẾT BỊ GIÁM SÁT ——")
    print(
        f"{'MÃ TB':<8}"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<25}"
        f"{'CHỈ SỐ CŨ':<15}"
        f"{'CHỈ SỐ MỚI':<15}"
        f"{'TRẠNG THÁI':<15}"
    )

    print("-" * 80)

    for device in devices:
        print(
            f"{device['id']:<8}"
            f"{device['location']:<25}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )

    print("-" * 80)


def find_device_by_id(devices, device_id):
    """
    Tìm thiết bị theo mã.
    """
    for device in devices:
        if device["id"] == device_id:
            return device

    return None


def input_non_negative_number(message):
    """
    Nhập số >= 0.
    """
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Giá trị phải >= 0!")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def update_indices(devices):
    """
    Cập nhật chỉ số điện.
    """
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy thiết bị!")
        logging.error("ERR-E01 - Device not found: %s", device_id)
        return

    old_index = input_non_negative_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_non_negative_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới phải >= chỉ số cũ!")
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(
        "Updated device %s from %s -> %s",
        device_id,
        old_index,
        new_index
    )

    print("Cập nhật dữ liệu thành công!")


def activate_overload(devices):
    """
    Kích hoạt trạng thái quá tải.
    """
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy thiết bị!")
        logging.error("ERR-E01 - Device not found: %s", device_id)
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload!")
        return

    consumption = (
        device["new_index"]
        - device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            "Device %s switched to OVERLOAD (%s kWh)",
            device_id,
            consumption
        )

        print("Kích hoạt cảnh báo quá tải thành công!")
    else:
        print(
            f"Thiết bị chưa vượt ngưỡng quá tải "
            f"({consumption} kWh)."
        )


def calculate_energy_financials(devices):
    """
    Trả về:
    (
        total_energy,
        discount_percent,
        final_cost
    )
    """
    total_energy = 0

    for device in devices:
        total_energy += (
            device["new_index"]
            - device["old_index"]
        )

    base_cost = total_energy * 3000

    discount_percent = 3 if total_energy >= 50000 else 0

    discount_amount = (
        base_cost * discount_percent / 100
    )

    final_cost = base_cost - discount_amount

    return (
        total_energy,
        discount_percent,
        final_cost
    )


def display_financial_report(devices):
    """
    Hiển thị báo cáo tài chính.
    """
    (
        total_energy,
        discount_percent,
        final_cost
    ) = calculate_energy_financials(devices)

    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
    print(f"Tổng điện tiêu thụ : {total_energy:,} kWh")
    print(f"Chiết khấu áp dụng : {discount_percent}%")
    print(f"Tổng chi phí       : {final_cost:,.0f} VND")
    print("=" * 35)


def setup_logging():
    """
    Cấu hình logging.
    """
    logging.basicConfig(
        filename="energy_monitor.log",
        level=logging.INFO,
        format=(
            "%(asctime)s - "
            "%(levelname)s - "
            "%(message)s"
        )
    )


def show_menu():
    """
    Hiển thị menu.
    """
    print("\nSMART ENERGY MONITOR")
    print("1. Xem danh sách thiết bị")
    print("2. Cập nhật chỉ số điện")
    print("3. Kích hoạt cảnh báo quá tải")
    print("4. Tính tổng điện & chi phí")
    print("5. Thoát")


def main():
    setup_logging()

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        show_menu()

        try:
            choice = int(
                input("\nMời chọn chức năng (1-5): ")
            )

        except ValueError:
            print("Vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 1:
                show_devices(devices)

            case 2:
                update_indices(devices)

            case 3:
                activate_overload(devices)

            case 4:
                display_financial_report(devices)

            case 5:
                print("Tạm biệt!")
                logging.info("Program closed")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()  