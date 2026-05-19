
# Chuỗi string là employee_id
# Chuỗi string là full_name
# Chuỗi Float là salary
# Chuỗi Float là performance_score
# Chuỗi INT là experience_years

# Bảng thiết kế dữ liệu
# Tên biến employee_id , full_name , salary , performance_score , experience_years
# Câu hỏi input Enter Employee ID , Enter Full Name , Enter Salary in VND , Enter KPI Score , Enter Years of Experience
# str , str , float , float , INT
# Không được rỗng , không được rỗng , > 0 , từ 1.0 đến 5.0 , >= 0

# Hiển thị tiêu đề hệ thống
# Lặp vô hạn:

#     Nhập mã nhân viên
#     Nếu rỗng:
#         bắt nhập lại

#     Nhập họ tên
#     Nếu rỗng:
#         bắt nhập lại

#     Nhập lương
#     Nếu <= 0:
#         bắt nhập lại

#     Nhập điểm KPI
#     Nếu ngoài khoảng 1.0 → 5.0:
#         bắt nhập lại

#     Nhập số năm kinh nghiệm
#     Nếu < 0:
#         bắt nhập lại

#     In hồ sơ điện tử

#     In kiểu dữ liệu

#     Hỏi người dùng có muốn tiếp tục không

#     Nếu khác "y":
#         thoát chương trình


print('====================================')
print('KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI')
print('====================================')


while True:


    print('[Nhập thông tin nhân viên]')

    # Chức năng nhập các thông tin nhân viên
    id_employee = input("1. Enter Employee ID: ")
    while id_employee == "":
        print("[!] LỖI: Mã nhân viên không được để trống!")
        id_employee = input("1. Enter Employee ID: ")



    # Chức năng nhập các thông tin nhân viên
    full_name = input("2. Enter Full Name: ")
    while full_name == "":
        print("[!] LỖI: Họ tên không được để trống!")
        full_name = input("2. Enter Full Name: ")



    # Chức năng nhập các thông tin nhân viên
    salary = float(input("3. Enter current Salary in VND (Number > 0): "))
    while salary <= 0:
        print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        salary = float(input("3. Enter current Salary in VND (Number > 0): "))


        
    # Chức năng nhập các thông tin nhân viên
    performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
    while performance_score < 1.0 or performance_score > 5.0:
        print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
        performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))



    # Chức năng nhập các thông tin nhân viên
    experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
    while experience_years < 0:
        print("[!] LỖI: Kinh nghiệm không được là số âm!")
        experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))


    # Chức năng hiển thị profile cập nhật các thông tin nhân viên
    print('===================================================')
    print('E-PROFILE CẬP NHẬT')
    print(f'ID        : {id_employee}')
    print(f'Name      : {full_name}')
    print(f'Salary    : {salary}')
    print(f'KPI Score : {performance_score}')
    print(f'Experience: {experience_years}')


    # Chức năng hiển thị những kiểu dữ liệu cần dùng
    print('====================================================')
    print(f'Employee_id        | {type(id_employee)}')
    print(f'Employee_name      | {type(full_name)}')
    print(f'Current_salary     | {type(salary)}')
    print(f'performance_score  | {type(performance_score)}')
    print(f'Experience_years   | {type(experience_years)}')
    print('=====================================================')

    # Dùng để tiếp tục cập nhật hay là không
    choice = input('Do you want to enter another employee? (y/n):')
    if choice != 'y':
        print('\n Đang tắt Kiosk... Tạm biệt!')
        break
