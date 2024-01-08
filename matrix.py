

class Matrix:
    
    def __init__(self, width=1, height=1, pad=0):
        self.pad = pad
        self.M = [ [ pad for i in range(width) ] for i in range(height) ]

    def clear(self):
        for row in range(self.getHeight()):
            self.setRow(row, [ self.pad for x in range(self.getWidth()) ])
    
    def fill(self, str):
        """ Fill the matrix from a string, by row

        Args:
            str (string): string of characters to be filled in the matrix
            The last line may have empty entries if the length of the string
            is not a multiple of the matrix width
        """
        start = 0
        for row in range(self.getHeight()):
            self.setRow(row, str[start:start+self.getWidth()])
            start += self.getWidth()

    def fillcol(self, str, fcol):
        """ Fill the matrix from a string by column
        Args:
            str (string): string of characters to be filled in the matrix
            fcol (list): array containing boolean for columns to be filled
                         otherwise, the column will have an empty entry in the last row
        """
        assert(len(fcol) == self.getWidth())
        start = 0
        for col in range(self.getWidth()):
            if fcol[col]:
                self.setCol(col, str[start:start+self.getHeight()])
                start += self.getHeight()
            else:
                self.setCol(col, str[start:start+(self.getHeight()-1)])
                start += (self.getHeight()-1)

    def transpose(self):
        """ Transpose matrix
        
        [[ 1, 2, 3 ]         [[ 1, 4, 7 ]
         [ 4, 5, 6 ]    ==>   [ 2, 5, 8 ]
         [ 7, 8 ,9 ]]         [ 3, 6, 9 ]]
        
        """
        mx = [ [ ] for i in range(self.getWidth()) ]
        for x in range(self.getWidth()):
            mx[x] = self.getCol(x)
        self.M = mx

    def getWidth(self):
        return len(self.M[0])

    def getHeight(self):
        return len(self.M)

    def get(self, row=0 , col=0):
        assert(row < self.getHeight())
        assert(col < self.getWidth())
        return self.M[row][col]

    def set(self, row=0 , col=0, val=0):
        assert(row < self.getHeight())
        assert(col < self.getWidth())
        self.M[row][col] = val

    def __str__(self):
        s = ''
        for row in range(self.getHeight()):
            s += '[ '
            for col in range(self.getWidth()):
                if col > 0:
                    s += ', '
                s += str(self.get(row, col))
            s += ' ]\n'
        return s

    def swapCol(self, c1, c2):
        if (c1 >= 0) and (c1 < self.getWidth()) and (c2 >= 0) and (c2 < self.getWidth()) and (c1 != c2):
            tmp = [ self.get(x, c1) for x in range(self.getHeight()) ]
            for i in range(self.getHeight()):
                self.set(i, c1, self.get(i, c2))
                self.set(i, c2, tmp[i])

    def swapRow(self, r1, r2):
        if (r1 >= 0) and (r1 < self.getHeight()) and (r2 >= 0) and (r2 < self.getHeight()) and (r1 != r2):
            tmp = [ self.get(r1, x) for x in range(self.getWidth()) ]
            for i in range(self.getWidth()):
                self.set(r1, i, self.get(r2, i))
                self.set(r2, i, tmp[i])

    def findInRow(self, row, val, start=0):
        if (row >= 0) and (row < self.getHeight()) and (start >= 0) and (start < self.getWidth()):
            for i in range(start, self.getWidth()):
                if self.get(row, i) == val:
                    return i
        return None
	
    def findInCol(self, col, val, start=0):
        if (col >= 0) and (col < self.getWidth()) and (start >= 0) and (start < self.getHeight()):
            for i in range(start, self.getHeight()):
                if self.get(i, col) == val:
                    return i
        return None

    def getCol(self, col):
        assert((col >= 0) and (col < self.getWidth()))
        val = []
        for x in range(self.getHeight()):
            val.append(self.get(x, col))
        return val

    def setCol(self, col, val):
        assert(len(val) <= self.getHeight())
        assert((col >= 0) and (col < self.getWidth()))
        for x in range(len(val)):
            self.set(x, col, val[x])

    def getRow(self, row):
        assert((row >= 0) and (row < self.getHeight()))
        val = []
        for x in range(self.getWidth()):
            val.append(self.get(row, x))
        return val

    def setRow(self, row, val):
        assert(len(val) <= self.getWidth())
        assert((row >= 0) and (row < self.getHeight()))
        for x in range(len(val)):
            self.set(row, x, val[x])


if __name__ == "__main__":
    import random

    field = 100
    print("Test matrix module")
    random.seed()
    
    M = Matrix(5, 8)
    print(f"Matrix size: width: {M.getWidth()}, height: {M.getHeight()}")
    print(M)
    print('----------------------')
    for row in range(M.getHeight()):
        for col in range(M.getWidth()):
            M.set(row, col, random.randint(0, field))
    print(M)
    print('----------------------')
    M.swapCol(0, 3)
    print(M)
    print('----------------------')
    M.swapRow(6, 7)
    print(M)
    print('----------------------')
    M.transpose()
    print(M)
    print('----------------------')
    for x in range(field+1):
        z = M.findInRow(3, x, 0)
        if z != None:
            print(f"Value {x} found in row 3 at index {z}")
    print('----------------------')
    for x in range(field+1):
        z = M.findInCol(0, x, 0)
        if z != None:
            print(f"Value {x} found in col 0 at index {z}")
    print('----------------------')
    M.clear()
    print(M)
    print('----------------------')
