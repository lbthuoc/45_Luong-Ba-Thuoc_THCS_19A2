
with open("vanban.txt", "r", encoding="utf-8") as f:
    noi_dung = f.read()

tan_suat = {}

tu = ""

for ky_tu in noi_dung:
    if ky_tu != " " and ky_tu != "\n":
        tu += ky_tu
    else:
        if tu != "":
            if tu in tan_suat:
                tan_suat[tu] += 1
            else:
                tan_suat[tu] = 1
            tu = ""


if tu != "":
    if tu in tan_suat:
        tan_suat[tu] += 1
    else:
        tan_suat[tu] = 1


print("Tần suất xuất hiện của các từ:\n")
for tu in tan_suat:
    print(tu, ":", tan_suat[tu])
