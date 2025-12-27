import os
os.makedirs("du_an/du_lieu", exist_ok=True)
os.makedirs("du_an/ma_nguon", exist_ok=True)
open("du_an/README.txt", "w").close()
open("du_an/du_lieu/data.txt", "w").close()
open("du_an/ma_nguon/main.py", "w").close()
print("Noi dung thu muc 'du_an':")
for muc in os.listdir("du_an"):
    print("-", muc)
print("\nNoi dung thu muc 'du_an/du_lieu':")
for muc in os.listdir("du_an/du_lieu"):
    print("-", muc)
print("\nNoi dung thu muc 'du_an/ma_nguon':")
for muc in os.listdir("du_an/ma_nguon"):
    print("-", muc)
