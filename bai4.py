# 1. Tạo tập tin san_pham.txt với nội dung ban đầu
f = open("san_pham.txt", "w", encoding="utf-8")
f.write("ID, Ten san pham, Gia\n")
f.write("1, Laptop, 1200\n")
f.write("2, Chuot may tinh, 25\n")
f.write("3, Ban phim, 75\n")
f.close()

# 2. Nhập ID sản phẩm cần cập nhật
id_can_sua = input("Nhap ID san pham can cap nhat: ")

# 3. Nhập giá mới
gia_moi = input("Nhap gia moi: ")

# 4. Đọc tập tin và tạo danh sách mới
f = open("san_pham.txt", "r", encoding="utf-8")
cac_dong = f.readlines()
f.close()

danh_sach_moi = []

for dong in cac_dong:
    dong = dong.strip()

    # Giữ nguyên dòng tiêu đề
    if dong.startswith("ID"):
        danh_sach_moi.append(dong)
    else:
        # Tách thủ công từng phần
        phan = ""
        cac_phan = []

        for ky_tu in dong:
            if ky_tu != ",":
                phan += ky_tu
            else:
                cac_phan.append(phan.strip())
                phan = ""
        cac_phan.append(phan.strip())

        # cac_phan = [ID, Ten, Gia]
        if cac_phan[0] == id_can_sua:
            dong_moi = cac_phan[0] + ", " + cac_phan[1] + ", " + gia_moi
            danh_sach_moi.append(dong_moi)
        else:
            danh_sach_moi.append(dong)

# 5. Ghi đè nội dung mới vào tập tin
f = open("san_pham.txt", "w", encoding="utf-8")
for dong in danh_sach_moi:
    f.write(dong + "\n")
f.close()
