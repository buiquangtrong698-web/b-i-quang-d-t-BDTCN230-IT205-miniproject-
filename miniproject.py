list = []
newID =101
while True :
    choice = input("""
    QUẢN LÝ NHÂN SỰ - STAFF MANAGER
    1. Thêm nhân viên mới
    2. Danh sach nhân viên
    3. Tìm kiem nhân viên (theo mã)
    4. Xóa nhân viên khỏi hệ thông
    5. Thoát chương trình
""")
    match choice :
        case "1" :
            for i in range(3):
                name = input("nhập tên : ")
                luong = float(input("nhập lương : "))
                if luong == "":
                    print("lương không hợp lệ")
                list = {"name" : name, "id" : newID, "luong":luong}
            print("thêm nhân viên thành công")
        case "2" :
            if len(list) == 0 :
                print('chữa có dữ liệu nhân sự') 
            else :
                print(list)

        case "3" :
            
        case "5" :
            print("thoát chương trình")
            break
        case _:
            print("lỗi nhập lại")