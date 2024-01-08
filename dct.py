import math
from matrix import Matrix

def encrypt2(plaintext, key1, key2):
    c1 = encrypt(plaintext, key1)
    return encrypt(c1, key2)

def encrypt(plaintext, key):
    M1 = Matrix(len(key), math.ceil(len(plaintext)/len(key)))
    M1.fill(plaintext)
    # print(M1)
    k1 = getTranspositionList(key)
    ctxt = ''
    for x in k1:
        txt = [ c for c in M1.getCol(x) if c != 0 ]
        ctxt += ''.join(txt)
    return ctxt

def getTranspositionList(key):
    k1 = list(key)
    k1.sort()
    k2 = []
    for x in k1:
        if x not in k2:
            k2.append(x)

    k = []    
    for c in k2:
        cnt = key.count(c)
        if cnt > 0:
            start = 0
            for i in range(cnt):
                idx = key.index(c, start)
                k.append(idx)
                start = idx + 1
    return k

def decrypt(ctext, key):
    k = getTranspositionList(key)
    h = math.ceil(len(ctext) / len(key))
    full = len(ctext) % len(key)
    kl = [ h if x < full else (h-1) for x in k ]
    M1 = Matrix(len(key), h)
    start = 0
    for x in range(len(k)):
        M1.setCol(k[x], list(ctext[start:start+kl[x]]))
        start += kl[x]
    ptxt = ''
    for x in range(M1.getHeight()):
        txt = [ c for c in M1.getRow(x) if c != 0 ]
        ptxt += ''.join(txt)
    return ptxt

def decrypt2(ctext, key1, key2):
    txt = decrypt(ctext, key2)
    return decrypt(txt, key1)

if __name__ == "__main__":
    print("Double Columnar Transposition")
    plaintext = "TRANSPOSITIONCIPHERSSCRAMBLELETTERSLIKEPUZZLEPIECESTOCREATEANINDECIPHERABLEARRANGEMENT"
    key1 = "JANEAUSTEN"
    key2 = "AEROPLANES"

    print(f"plaintext     : {plaintext}")
    # Simple column transposition    
    ctxt1 = encrypt(plaintext, key1)
    print(f"encrypt 1     : {ctxt1}")
    ctxt2 = encrypt(ctxt1, key2)
    print(f"encrypt 2     : {ctxt2}")
    # Double column transposition
    c2 = encrypt2(plaintext, key1, key2)
    print(f"dbl encryption: {c2}")
    print("----------------" + ("-" * len(plaintext)))
    print(f"ciphertext    : {c2}")
    p1 = decrypt(c2, key2)
    print(f"decrypt 1     : {p1}")
    p2 = decrypt(p1, key1)
    print(f"decrypt 2     : {p2}")

    p2 = decrypt2(c2, key1, key2)
    print(f"dbl decryption: {p2}")
    print("----------------" + ("-" * len(plaintext)))

