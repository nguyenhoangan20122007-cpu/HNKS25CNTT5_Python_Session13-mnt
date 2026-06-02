staff_list = [
    {
        'id': 101,
        'name': 'Nguyen Van A',
        'salary': 10.0
    },
    {
        'id': 102,
        'name': 'Le Thi B',
        'salary': 15.5
    }
]

next_id = 103

while True:
    choice = input("""
====================================
      STAFF MANAGER
====================================
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiếm nhân viên theo ID
4. Xóa nhân viên
5. Thoát chương trình
====================================
Nhập lựa chọn (1-5): """)

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice == 1:

        while True:
            new_name = input("Nhập tên nhân viên: ").strip().title()
            if new_name == "":
                print("Tên nhân viên không được để trống!")
            else:
                break
        while True:
            salary_input = input("Nhập mức lương: ").strip()
            try:
                new_salary = float(salary_input)

                if new_salary <= 0:
                    print("Mức lương phải lớn hơn 0!")
                    continue
                break
            except ValueError:
                print("Lương phải là số!")

        new_staff = {
            'id': next_id,
            'name': new_name,
            'salary': new_salary
        }

        staff_list.append(new_staff)

        print(f"Thêm nhân viên thành công! ID: {next_id}")

        next_id += 1
    elif choice == 2:
        if len(staff_list) == 0:
            print("Chưa có dữ liệu nhân sự!")
        else:
            print("ID    | Tên nhân viên         | Lương")

            for staff in staff_list:
                print(f"{staff['id']:<5} | "f"{staff['name']:<20} | "f"{staff['salary']:.2f}")

    elif choice == 3:

        find_id = input("Nhập ID cần tìm: ")

        if not find_id.isdigit():
            print("ID phải là số!")
            continue

        find_id = int(find_id)

        found = False

        for staff in staff_list:
            if staff['id'] == find_id:
                print(staff)
                found = True
                break

        if not found:
            print(f"Không tìm thấy nhân viên có ID {find_id}!")
    elif choice == 4:

        delete_id = input("Nhập ID cần xóa: ")

        if not delete_id.isdigit():
            print("ID phải là số!")
            continue
        delete_id = int(delete_id)
        found = False
        for staff in staff_list:
            if staff['id'] == delete_id:
                staff_list.remove(staff)
                print(f"Đã xóa nhân viên ID {delete_id} thành công!")
                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên để xóa!")

    elif choice == 5:
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")