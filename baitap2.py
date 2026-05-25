# Phân tích lỗi:
# Đặc điểm của hàm input trong Python là luôn trả về kiểu dữ liệu string
# Vì dùng input để nhập cân nặng, mà input khi nhập vào sẽ là kiểu dữ liệu chuỗi nên nhập số vào cũng sẽ chuyển thành chuỗi
# Nếu muốn nhập vào kiểu dữ liệu là số, cần phải ép kiểu dữ liệu

# Sửa lỗi
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân: "))

print("\n--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là:", type(weight))