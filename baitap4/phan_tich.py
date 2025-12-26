from du_lieu.danh_sach import sap_xep_tang_dan
from du_lieu.tu_dien import lay_gia_tri

# Sắp xếp danh sách
ds = [5, 2, 9, 1, 7]
ds_sap_xep = sap_xep_tang_dan(ds)

print("Danh sách sau khi sắp xếp:", ds_sap_xep)

# Lấy giá trị từ từ điển
thong_tin = {
    "ten": "An",
    "tuoi": 18,
    "lop": "12A1"
}

gia_tri = lay_gia_tri(thong_tin, "tuoi")
print("Giá trị lấy được:", gia_tri)
