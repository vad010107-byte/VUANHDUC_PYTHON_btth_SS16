# Danh sách kho máu ban đầu
inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


# Hiển thị danh sách kho máu
def display_inventory(inventory):

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("--- DANH SÁCH KHO MÁU ---")

    print("Mã Túi | Người Hiến | Nhóm Máu | Thể Tích | Ngày Hết Hạn")

    total_volume = 0

    for blood_bag in inventory:

        # Tách chuỗi thành list
        data = blood_bag.split("-")

        bag_id = data[0]
        donor_name = data[1]
        blood_group = data[2]
        volume = data[3]
        expiry = data[4]

        total_volume += int(volume)

        print(
            f"{bag_id} | "
            f"{donor_name} | "
            f"{blood_group} | "
            f"{volume} ml | "
            f"{expiry}"
        )

    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


# Kiểm tra mã túi máu có tồn tại không
def find_blood_bag(inventory, bag_id):

    for i in range(len(inventory)):

        data = inventory[i].split("-")

        if data[0] == bag_id:
            return i

    return -1


# Nhập túi máu mới
def add_blood_bag(inventory):

    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ")
    bag_id = bag_id.strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    # Kiểm tra trùng mã
    if find_blood_bag(inventory, bag_id) != -1:
        print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại!")
        return

    donor_name = input("Nhập tên người hiến: ")
    donor_name = donor_name.strip().title()

    if donor_name == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_group = input("Nhập nhóm máu: ")
    blood_group = blood_group.strip().upper()

    volume = input("Nhập thể tích (ml): ")
    volume = volume.strip()

    # Kiểm tra thể tích
    if volume.isdigit() == False or int(volume) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ")
    expiry = expiry.strip()

    # Nối chuỗi
    new_blood_bag = "-".join([
        bag_id,
        donor_name,
        blood_group,
        volume,
        expiry
    ])

    inventory.append(new_blood_bag)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")


# Cập nhật ngày hết hạn
def update_expiry(inventory):

    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ")
    bag_id = bag_id.strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag(inventory, bag_id)

    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ")
    new_expiry = new_expiry.strip()

    # Tách chuỗi thành list
    data = inventory[index].split("-")

    # Sửa ngày hết hạn
    data[4] = new_expiry

    # Ghép lại thành chuỗi mới
    inventory[index] = "-".join(data)

    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")


# Xuất / hủy túi máu
def remove_blood_bag(inventory):

    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ")
    bag_id = bag_id.strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag(inventory, bag_id)

    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    inventory.pop(index)

    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")


# Chương trình chính
while True:

    print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
    print("1. Xem danh sách túi máu trong kho")
    print("2. Nhập túi máu mới")
    print("3. Gia hạn / Sửa ngày hết hạn")
    print("4. Xuất / Hủy túi máu")
    print("5. Thoát chương trình")
    print("========================================")

    choice = input("Chọn chức năng (1-5): ")
    choice = choice.strip()

    if choice == "1":
        display_inventory(inventory)

    elif choice == "2":
        add_blood_bag(inventory)

    elif choice == "3":
        update_expiry(inventory)

    elif choice == "4":
        remove_blood_bag(inventory)

    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
        break

    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")