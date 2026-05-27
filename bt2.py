#Khi nhập working_days = 0, chương trình vào nhánh if và in cảnh báo.
#Sau đó, vì không có else, luồng thực thi vẫn chạy xuống phần tính thưởng.
#Biến bonus_amount được tính bằng 0 * 200000 = 0, rồi hệ thống vẫn gửi email "Chúc mừng nhận được 0 VND tiền thưởng!".
#Lỗi nằm ở cấu trúc điều kiện trong vòng lặp: chỉ có if mà không chặn luồng, dẫn đến xử lý sai logic nghiệp vụ.
print("---- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ----")
# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("---- Đang xử lý nhân viên số", employee_number, "----")

    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("→ Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VND tiền thưởng!")

    print("------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")
