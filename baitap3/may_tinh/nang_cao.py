# nang_cao.py

def luy_thua(co_so, so_mu):
    ket_qua = 1
    i = 0
    while i < so_mu:
        ket_qua *= co_so
        i += 1
    return ket_qua

def can_bac_hai(so):
    return so ** 0.5
