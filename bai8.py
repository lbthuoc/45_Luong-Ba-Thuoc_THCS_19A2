import os

# Bước 1: Tạo thư mục nếu chưa có
if not os.path.exists("temp_files"):
    os.mkdir("temp_files")

# Bước 2: Tạo file file.txt nếu chưa có
if not os.path.exists("temp_files/file.txt"):
    with open("temp_files/file.txt", "w", encoding="utf-8") as f:
        f.write("Day la tap tin tam.")

# Bước 3: Đổi tên file.txt -> new_file.txt (nếu new_file.txt chưa tồn tại)
if os.path.exists("temp_files/file.txt") and not os.path.exists("temp_files/new_file.txt"):
    os.rename("temp_files/file.txt", "temp_files/new_file.txt")

# Bước 4: Di chuyển new_file.txt ra ngoài (nếu chưa có)
if os.path.exists("temp_files/new_file.txt") and not os.path.exists("new_file.txt"):
    os.rename("temp_files/new_file.txt", "new_file.txt")

# Bước 5: Xóa thư mục nếu rỗng
if os.path.exists("temp_files") and len(os.listdir("temp_files")) == 0:
    os.rmdir("temp_files")

print("Chuong trinh chay xong, khong bi loi khi chay nhieu lan.")
