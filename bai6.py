import csv

# =========================
# BƯỚC 1 & 2: Tạo file nhan_vien.csv và ghi dữ liệu
# =========================
with open("nhan_vien.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Ten", "Luong"])
    writer.writerow([1, "An", 45000])
    writer.writerow([2, "Binh", 60000])
    writer.writerow([3, "Chi", 52000])
    writer.writerow([4, "Dung", 40000])
    writer.writerow([5, "Ha", 75000])

# =========================
# BƯỚC 3 & 4: Đọc file bằng csv.DictReader
# và in nhân viên có lương > 50000
# =========================
print("Danh sach nhan vien co luong tren 50000:\n")

with open("nhan_vien.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for dong in reader:
        if int(dong["Luong"]) > 50000:
            print(
                "ID:", dong["ID"],
                "- Ten:", dong["Ten"],
                "- Luong:", dong["Luong"]
            )
