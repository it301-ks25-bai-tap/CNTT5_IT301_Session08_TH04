"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def view_menu(history):
    """Chức năng 1, menu phụ: 1 mới nhất trước, 2 cũ nhất trước."""
    print("1. Mới nhất trước  2. Cũ nhất trước")
    choice = input("Chọn thứ tự: ").strip()
    if choice == "1":
        print(history.to_text_backward())
        print(f"{history.size} mục")
    elif choice == "2":
        print(history.to_text())
        print(f"{history.size} mục")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = make_history()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(history)
        elif choice == "2":
            text = input("Tên phim: ")
            try:
                title, dropped = watch(history, text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            print(f"Đã ghi {title} vào lịch sử.")
            if dropped is not None:
                print(f"Đã bỏ mục cũ nhất: {dropped}.")
        elif choice == "3":
            try:
                removed = undo_last(history)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            print(f"Đã xóa {removed} khỏi lịch sử.")
        elif choice == "4":
            text = input("Tên phim cũ: ")
            try:
                title = import_old(history, text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            print(f"Đã nhập {title} vào đầu lịch sử.")
        elif choice == "5":
            print("Hẹn gặp lại trên Galaxy Play!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
