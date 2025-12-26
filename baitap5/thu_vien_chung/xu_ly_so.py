def kiem_tra_so_nguyen_to(so):
    if so < 2:
        return False
    i = 2
    while i * i <= so:
        if so % i == 0:
            return False
        i += 1
    return True
