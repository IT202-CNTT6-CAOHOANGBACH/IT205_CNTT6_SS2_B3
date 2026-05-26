print("---- PATIENT REGISTRATION SYSTEM ----")

patient_name = input("Nhập họ và tên bệnh nhân: ")

patient_age = int(input("Nhập tuổi bệnh nhân: "))

print(f'ten benh nhan{patient_name}')
if  patient_name == '' or patient_age <0 or patient_age>120:
    print('vui long nhap lai vi bạn đã nhập sai logic')
else:
    if patient_age <6:
        print('ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.');
    elif patient_age>=80:
        print('ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.');
    elif patient_age >= 6 and patient_age <80:
        print('KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.');


# (1) Phân tích và thiết kế giải pháp

#  Input:
# - patient_name: Họ và tên bệnh nhân (chuỗi ký tự)
# - patient_age: Tuổi bệnh nhân (số nguyên)

#  Output:
# - Nếu dữ liệu hợp lệ: In ra Phiếu khám bệnh điện tử gồm Tên, Tuổi, Kết quả phân luồng
# - Nếu dữ liệu không hợp lệ: In ra thông báo lỗi và kết thúc chương trình

# Giải pháp:
# - Kiểm tra dữ liệu rác: tên bỏ trống hoặc chỉ toàn khoảng trắng
# - Kiểm tra tuổi phi logic: < 0 hoặc > 150
# - Nếu dữ liệu hợp lệ → phân luồng theo quy tắc:
#   + Tuổi < 6 → ƯU TIÊN: Bệnh nhi
#   + Tuổi ≥ 80 → ƯU TIÊN: Người cao tuổi
#   + Tuổi từ 6–79 → KHÁM THƯỜNG

#  Thuật toán (Pseudocode):
# Nhập tên, tuổi
# Nếu tên rỗng hoặc chỉ toàn khoảng trắng → LỖI
# Nếu tuổi < 0 hoặc tuổi > 150 → LỖI
# Ngược lại:
#     Nếu tuổi < 6 → ƯU TIÊN Bệnh nhi
#     Nếu tuổi ≥ 80 → ƯU TIÊN Người cao tuổi
#     Nếu 6 ≤ tuổi < 80 → KHÁM THƯỜNG
# In phiếu khám bệnh (Tên, Tuổi, Kết quả)
