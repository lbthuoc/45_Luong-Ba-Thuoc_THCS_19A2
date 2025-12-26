# main.py

from chuoi_utility import dao_nguoc_chuoi

chuoi = "Python rat thu vi"
ket_qua = dao_nguoc_chuoi(chuoi)

print("Chuỗi ban đầu:", chuoi)
print("Chuỗi đảo ngược:", ket_qua)