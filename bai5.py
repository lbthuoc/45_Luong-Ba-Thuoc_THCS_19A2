# =========================
# BƯỚC 1: Tạo tập tin nguồn (ví dụ)
# =========================
with open("tep_nguon.bin", "wb") as f:
    f.write(b"Day la du lieu mau cho tap tin nguon.\n")
    f.write(b"Tap tin nay se duoc sao chep sang vi tri moi.")

# =========================
# BƯỚC 2: Mở tập tin nguồn và tập tin đích bằng with
# =========================
with open("tep_nguon.bin", "rb") as f_nguon:
    with open("tep_dich.bin", "wb") as f_dich:

        # =========================
        # BƯỚC 3: Đọc từng khối 1024 byte và ghi sang tập tin đích
        # =========================
        while True:
            du_lieu = f_nguon.read(1024)
            if du_lieu == b"":
                break
            f_dich.write(du_lieu)

# =========================
# BƯỚC 4: In thông báo hoàn thành
# =========================
print("Da sao chep xong tap tin tu tep_nguon.bin sang tep_dich.bin")
