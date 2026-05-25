# 1. PHÂN TÍCH LỖI 
# Hàm input() luôn luôn trả về kiểu giá trị string 
# nguyên nhân do hàm input() trả về kiểu dữ liệu string nên khi nhập vào số thì vẫn trả về dưới dạng chuỗi 

# 2. SỬA LỖI 
print('--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---');
name_patient = input('Nhập tên bệnh nhân: ');
weight = float(input('Nhập cân nặng bệnh nhân: '));

print('--- KIỂM TRA DỮ LIỆU LỮU TRỮ --- ');
print('Bệnh nhân : ' , name_patient);
print('Cân nặng đã nhập : ', weight);

# kiểm tra kiểu dữ liệu 
print('Kiểu dữ liệu đã nhập : ', type(weight));