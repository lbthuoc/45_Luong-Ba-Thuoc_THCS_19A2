with open("vanban.txt", "w", encoding="utf-8") as f:
    f.write(
        "Python là một ngôn ngữ lập trình mạnh mẽ, dễ học và có nhiều ứng dụng. "
        "Nó được sử dụng rộng rãi trong phát triển web, khoa học dữ liệu, "
        "trí tuệ nhân tạo và tự động hóa. Cộng đồng Python rất lớn và hỗ trợ "
        "tuyệt vời, với nhiều thư viện phong phú để giải quyết mọi vấn đề."
    )


with open("vanban.txt", "r", encoding="utf-8") as f:
    noi_dung = f.read()


dem = 0
trong_tu = False

for ky_tu in noi_dung:
    if ky_tu != " " and not trong_tu:
        dem += 1
        trong_tu = True
    elif ky_tu == " ":
        trong_tu = False


print("Tổng số từ trong tập tin là:", dem)
