import string

class BruteForce:

    def __init__(self, length, alphabet=None):
        self.alphabet = string.ascii_uppercase
        if alphabet:
            self.alphabet = alphabet
        self.maxindex = len(self.alphabet)
        self.length = length
        self.indexes = [ 0 ] * (length + 1)
        self.setCode()
        self.stopCode = self.alphabet[-1] * length

    def __iter__(self):
        return self
    
    def setStartCode(self, scode):
        idx = 0
        for s in scode:
            for (i,c) in enumerate(self.alphabet):
                if s == c:
                    self.indexes[idx] = i
                    idx += 1
                    break
        self.setCode()

    def getAlphabet(self):
        return self.alphabet

    def getCode(self):
        return self.code

    def setCode(self):
        self.code = ''
        for x in range(self.length-1, -1, -1):
            self.code += self.alphabet[self.indexes[x]]
        return self.code

    def __next__(self):
        if self.indexes[-1] != 0:
            self.indexes = [ 0 ] * (self.length + 1)
            raise StopIteration
        code = self.code
        for x in range(self.length + 1):
            self.indexes[x] = (self.indexes[x] + 1) % self.maxindex
            if self.indexes[x] != 0:
                break
        self.setCode()

        return code

if __name__ == "__main__":
    bf = BruteForce(5, 'ABCDEFGHIJ')
    print(bf.getAlphabet())
    bf.setStartCode('EEEEE')
    count = 0
    for x in bf:
        count += 1
        print(x)
    print(f"total codes: {count}")

