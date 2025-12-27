with open("tep_nguon.bin", "wb") as f:
    f.write(b"Day la du lieu mau cho tap tin nguon.\n")
    f.write(b"Tap tin nay se duoc sao chep sang vi tri moi.")
with open("tep_nguon.bin", "rb") as f_nguon:
    with open("tep_dich.bin", "wb") as f_dich:
        while True:
            du_lieu = f_nguon.read(1024)
            if du_lieu == b"":
                break
            f_dich.write(du_lieu)

print("Da sao chep xong tap tin tu tep_nguon.bin sang tep_dich.bin")
