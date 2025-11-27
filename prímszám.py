import math
# bekért_szám = int(input("Kérek egy számot: "))
def prime(szám):
    if szám <= 1:
        return False
    osztó = 2
    gyök = math.sqrt(szám)
    while osztó < gyök:
        if szám%osztó == 0:
            return False
        osztó += 1
    return True

for alap in range(1,1000):
    if prime(alap):
        mersenne = math.pow(2, alap)-1
        if prime(mersenne):
            print("Mersenne prím:",alap,":",mersenne)