# chuoi_utility.py

def dao_nguoc_chuoi(chuoi):
    ket_qua = ""
    i = len(chuoi) - 1
    while i >= 0:
        ket_qua += chuoi[i]
        i -= 1
    return ket_qua


def dem_so_tu(chuoi):
    dem = 0
    trong_tu = False

    for ky_tu in chuoi:
        if ky_tu != " " and not trong_tu:
            dem += 1
            trong_tu = True
        elif ky_tu == " ":
            trong_tu = False

    return dem
