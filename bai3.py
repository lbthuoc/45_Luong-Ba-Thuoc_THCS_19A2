# 1. Tạo một danh sách các số nguyên
danh_sach_so = [1, 2, 3, 4, 5, 6, 7]

# 2. Mở tập tin so_nguyen.txt để ghi dữ liệu
f = open("so_nguyen.txt", "w", encoding="utf-8")

# 3. Dùng vòng lặp for để ghi từng số vào tập tin
for so in danh_sach_so:
    f.write(str(so))
    f.write("\n")   # 4. Thêm ký tự xuống dòng sau mỗi số

# Đóng tập tin
f.close()

# In thông báo ra màn hình
print("Đã ghi danh sách số nguyên vào tập tin so_nguyen.txt")
