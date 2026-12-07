def cari_pembagi_terkecil(N):
    for i in range(2, int(N**0.5) + 1):
        if N % i == 0:
            return i
    return N