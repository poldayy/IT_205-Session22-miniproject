import logging
logging.basicConfig(
    filename='device.log',
    level=logging.DEBUG, # Nhìn thấy toàn bộ luồng điều tra từ mức DEBUG trở lên
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

ERRORS = {
    "ERR-E01": "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!",
    "ERR-E02": "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!",
    "ERR-E03": "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!",
    "ERR-E04": "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!",
    "ERR-E05": "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
}

devices_list = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1000,
        "new_index": 7000,
        "status": "Normal"
    },
    {
        "id": "M02",
        "location": "Factory B",
        "old_index": 2000,
        "new_index": 5000,
        "status": "Normal"
    },
    {
        "id": "M03",
        "location": "Factory C",
        "old_index": 1000,
        "new_index": 9000,
        "status": "Overload"
    }
]

def show_devices(devices_list):
    """
    Hiển thị danh sách thiết bị

    Args:
        devices_list (list): Danh sách thiết bị.

    Returns: None
    """
    logger.debug("Đang hiển thị danh sách thiết bị")
    if(len(devices_list) == 0):
        print("Danh sách hiện tại không có thiết bị nào")
        return

    max_id_length = len("MÃ THIẾT BỊ")
    max_location_length = len("VỊ TRÍ PHÂN XƯỞNG")
    max_old_idx_length = len("CHỈ SỐ CŨ")
    max_new_idx_length = len("CHỈ SỐ MỚI")
    max_status_length = len("TRẠNG THÁI")

    for device in devices_list:
        if(len(device['id']) > max_id_length):
            max_id_length = len(device['id'])
        if(len(device['location']) > max_location_length):
            max_location_length = len(device['location'])
        if(len(f"{device['old_index']}") > max_old_idx_length):
            max_old_idx_length = len(f"{device['old_index']}")
        if(len(f"{device['new_index']}") > max_new_idx_length):
            max_new_idx_length = len(f"{device['new_index']}")
        if(len(device['status']) > max_status_length):
            max_status_length = len(device['status'])

    header = f"{'MÃ THIẾT BỊ':<{max_id_length}} | {'VỊ TRÍ PHÂN XƯỞNG':<{max_location_length}} | {'CHỈ SỐ CŨ':<{max_old_idx_length}} | {'CHỈ SỐ MỚI':<{max_new_idx_length}} | {'TRẠNG THÁI':<{max_status_length}}"

    print(header)
    print("="*len(header))
    for device in devices_list:
        print(f"{device['id']:<{max_id_length}} | {device['location']:<{max_location_length}} | {device['old_index']:<{max_old_idx_length}} | {device['new_index']:<{max_new_idx_length}} | {device['status']:<{max_status_length}}")

    logger.info("[Thành công]: Đã hiển thị thành công danh sách thiết bị")

def find_device(devices_list, device_id):
    """
    Tìm thiết bị theo mã.

    Args:
        devices_list (list): Danh sách thiết bị.
        device_id (str): Mã thiết bị cần tìm.

    Returns:
        dict | None: Trả về thiết bị nếu tìm thấy, ngược lại trả về None.
    """
    for device in devices_list:
        if device["id"].lower() == device_id.lower():
            return device
    return None


def input_device_id(devices_list):
    """
    Nhập và kiểm tra mã thiết bị.

    Returns:
        dict: Thông tin thiết bị hợp lệ.
    """
    while True:
        device_id = input("Nhập mã thiết bị: ").strip()
        if len(device_id) == 0:
            print("Mã thiết bị không được để trống, vui lòng nhập lại!")
            continue
        device = find_device(devices_list, device_id)
        if device is None:
            print(ERRORS["ERR-E01"])
            logging.warning(
                "ERR-E01 - Device '%s' does not exist.",
                device_id.upper()
            )
            continue
        else:
            break

    logging.info("Device '%s' selected.", device_id.upper())
    return device


def input_index(message):
    """
    Nhập chỉ số điện hợp lệ.

    Args:
        message (str): Nội dung hiển thị khi nhập.

    Returns:
        float: Chỉ số điện hợp lệ.
    """
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print(ERRORS["ERR-E03"])
                logging.warning(
                    "ERR-E03 - Negative value: %.2f",
                    value
                )
                continue

            return value

        except ValueError:
            print(ERRORS["ERR-E03"])
            logging.warning(
                "ERR-E03 - Invalid numeric format."
            )


def update_indices(devices_list):
    """
    Cập nhật chỉ số điện tiêu thụ của thiết bị.

    Args:
        devices_list (list): Danh sách thiết bị.

    Returns:
        None
    """
    logging.info("Start updating electricity indices.")

    device = input_device_id(devices_list)

    if device.get("status") == "OVERLOAD":
        print(ERRORS["ERR-E04"])
        logging.warning(
            "ERR-E04 - Device '%s' is already OVERLOAD.",
            device["id"]
        )
        return

    while True:
        old_index = device.get("new_index")
        print(f"Chỉ số cũ: {old_index}")
        new_index = input_index("Nhập chỉ số mới: ")

        if new_index < old_index:
            print(ERRORS["ERR-E02"])
            logging.warning(
                "ERR-E02 - New index %.2f is smaller than old index %.2f.",
                new_index,
                old_index
            )
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index
    device["consumption"] = new_index - old_index

    logging.info(
        "Device '%s' updated successfully | old_index=%.2f | new_index=%.2f | consumption=%.2f",
        device["id"],
        old_index,
        new_index,
        device["consumption"]
    )

    print("Cập nhật chỉ số điện thành công!")

def trigger_overload_alert(devices_list):
    """
    Kích hoạt trạng thái cảnh báo OVERLOAD cho thiết bị giám sát.

    Chức năng:
    - Tiếp nhận mã thiết bị từ người dùng.
    - Kiểm tra thiết bị có tồn tại trong hệ thống hay không.
    - Kiểm tra trạng thái hiện tại của thiết bị.
    - Tính lượng điện tiêu thụ theo công thức:
        new_index - old_index
    - Nếu lượng điện tiêu thụ vượt quá 5000 kWh:
        + Chuyển trạng thái từ "Normal" sang "Overload".
        + Ghi log cảnh báo WARNING.
    - Nếu thiết bị đã ở trạng thái "Overload":
        + Hiển thị mã lỗi ERR-E04.
    - Nếu mã thiết bị không tồn tại:
        + Hiển thị mã lỗi ERR-E01.

    Args:
        devices_list (list):
            Danh sách chứa các thiết bị giám sát
            dưới dạng dictionary.

    Returns:
        None
    """

    logger.debug(
        f"Đang kiểm tra OVERLOAD cho "
        f"{len(devices_list)} thiết bị"
    )

    device_id = input(
        "Nhập mã thiết bị cần kích hoạt cảnh báo: "
    ).strip()

    logger.debug(
        f"Người dùng nhập mã thiết bị: {device_id}"
    )

    found_device = None

    # Tìm thiết bị
    for device in devices_list:

        if device["id"] == device_id:
            found_device = device
            break

    # Không tìm thấy thiết bị
    if found_device is None:

        logger.error(
            f"[Lỗi]: Không tìm thấy thiết bị "
            f"có mã {device_id}"
        )

        print(ERRORS["ERR-E01"])
        return

    # Đã overload từ trước
    if found_device["status"] == "Overload":

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} "
            f"đã ở trạng thái OVERLOAD"
        )

        print(ERRORS["ERR-E04"])
        return

    # Tính lượng điện tiêu thụ
    total_consumption = (
        found_device["new_index"] -
        found_device["old_index"]
    )

    logger.debug(
        f"Thiết bị {device_id} tiêu thụ "
        f"{total_consumption} kWh"
    )

    # Kiểm tra vượt ngưỡng
    if total_consumption > 5000:

        found_device["status"] = "Overload"

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} "
            f"đã vượt ngưỡng tiêu thụ an toàn "
            f"và được chuyển sang OVERLOAD"
        )

        print(
            f"Thiết bị {device_id} "
            f"đã được chuyển sang trạng thái OVERLOAD."
        )

    else:

        logger.info(
            f"[Thông tin]: Thiết bị {device_id} "
            f"không vượt ngưỡng tiêu thụ an toàn"
        )

        print(
            f"Thiết bị {device_id} "
            f"chưa vượt ngưỡng tiêu thụ an toàn."
        )

def calculate_energy_financials(devices_list):
    logger.debug(
        "Đang tính toán chi phí năng lượng cho %d thiết bị",
        len(devices_list)
    )

    if not devices_list:
        logger.warning(
            "[Cảnh báo]: Danh sách thiết bị rỗng."
        )
        return 0.0, 0.0, 0.0

    total_kwh = 0.0

    for device in devices_list:
        consumption = (
            device["new_index"]
            - device["old_index"]
        )
        total_kwh += consumption

    PRICE_PER_KWH = 3000
    total_cost = total_kwh * PRICE_PER_KWH

    discount_percent = 0.0

    if total_kwh >= 50000:
        discount_percent = 3.0

    discount_amount = (
        total_cost
        * discount_percent
        / 100
    )

    total_cost_after_discount = (
        total_cost
        - discount_amount
    )

    logger.info(
        "Tính toán thành công | "
        "total_kwh=%.2f | "
        "discount=%.1f%% | "
        "total_cost=%.2f",
        total_kwh,
        discount_percent,
        total_cost_after_discount
    )

    return (
        total_kwh,
        discount_percent,
        total_cost_after_discount
    )

# =========================
# MAIN
# =========================
def main():

    logger.info(
        "[Thành công]: Hệ thống Smart Energy Monitor khởi động"
    )

    while True:

        print("\n" + "=" * 95)
        print(f"{'SMART ENERGY MONITOR SYSTEM':^95}")
        print("=" * 95)

        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát hệ thống")

        print("=" * 95)

        try:

            choice = int(
                input("Nhập lựa chọn chức năng: ")
            )

            logger.debug(
                f"Người dùng chọn chức năng: {choice}"
            )

            match choice:

                case 1:                   
                    show_devices(devices_list)
                case 2:
                    update_indices(devices_list)

                case 3:
                    trigger_overload_alert(devices_list)

                case 4:
                    logger.debug(
                        "Người dùng chọn chức năng 4: "
                        "Tính tổng lượng điện và chi phí."
                    )

                    total_kwh, discount, total_cost = (
                        calculate_energy_financials(
                            devices_list
                        )
                    )

                    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
                    print(
                        f"Tổng điện tiêu thụ: "
                        f"{total_kwh:,.2f} kWh"
                    )
                    print(
                        f"Chiết khấu áp dụng: "
                        f"{discount}%"
                    )
                    print(
                        f"Tổng tiền sau chiết khấu: "
                        f"{total_cost:,.0f} VND"
                    )

                    logger.info(
                        "[Thành công]: Đã hiển thị "
                        "báo cáo năng lượng."
                    )
                case 5:

                    logger.info(
                        "[Thành công]: Người dùng đã thoát hệ thống"
                    )

                    print(
                        "Đã thoát khỏi hệ thống Smart Energy Monitor."
                    )

                    break

                case _:

                    logger.error(
                        "[Lỗi]: Người dùng nhập sai lựa chọn menu"
                    )

                    print(ERRORS["ERR-E05"])

        except ValueError:

            logger.error(
                "[Lỗi]: Người dùng nhập sai kiểu dữ liệu menu"
            )

            print(ERRORS["ERR-E05"])


# RUN PROGRAM
if __name__ == "__main__":
    main()

