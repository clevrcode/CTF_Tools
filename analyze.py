
ctxt = '3760071305182200052413596570946076603505390349598741983778156170227331249894058669902296793514819590224422061705499365314961709589657094607647391351490575603579358175959791521366059683493743874935229093985713600713051822000524356005061863704950517435877013174589188460071305719907228298099149938871593760701789303788715975146024572275050618637049311745496570946076495457179010521330710090497973986996751290547560170265709460766035053903494917315965957973438460071305159693967013543095657094607693887159536997174930597935148176751359981770157117879398948749939405866996245912678487493522728918587094744335070205824217453754756017027459131859602435751243456017037113229458499363907935879135583113505917439135603113249411120765709460766035053907499859135849938271170254651735708930657094607649379443076007130518220005243560050618637049491760261790340749582624791790601596495005451789735094989017986707228486537349'

def analyzeFrequency(code):
    count = [0] * 100

    for k in code:
        count[k] += 1

    for c in range(len(code)-1, 0, -1):
        for k in range(100):
            if count[k] == c:
                print("{:02d} appears {:d} times".format(k, c))


def isSublistInList(sublst, lst):
    if len(sublst) > len(lst):
        return False

    for x, itm1 in enumerate(lst):
        if itm1 == sublst[0]:
            listmatch = True
            for y, itm2 in enumerate(sublst):
                if ((x+y) >= len(lst)) or (itm2 != lst[x+y]):
                    listmatch = False
                    break
            if listmatch:
                return True
    return False


def checkSublist(sublst, lst):
    for x in lst:
        if isSublistInList(sublst, x):
            return True
    return False


def findPatterns(code, minlength):
    startCode = 0
    minLength = minlength
    patterns = []
    idx1 = 0
    while idx1 < (len(code)-minLength):
        ptrn = []
        x = 0
        for idx2 in range(startCode+minLength, len(code)):
            # print(f"idx1: {idx1}, idx1+x: {idx1+x}, idx2: {idx2}")
            if code[idx1+x] == code[idx2]:
                ptrn.append(code[idx2])
                x += 1
                if (idx1 + x) >= len(code):
                    break
            else:
                x = 0
                if len(ptrn) >= minLength:
                    if not checkSublist(ptrn, patterns):
                        patterns.append(ptrn)
                ptrn = []
        idx1 += 1

    for p in patterns:
        print("length: {:02d} : ".format(len(p)), end='')
        print('"', end='')
        for x in p:
            print("{:02d}".format(x), end='')
        print('" ==> ', end='')
        print(p)
    pass

if __name__ == "__main__":

    def main():
        code = [int(ctxt[x:x+2]) for x in range(0, len(ctxt), 2)]
        print(f"code = '{ctxt}'")
        print(f"len(code): {len(code)}")
        print('------')
        print("[ ", end='')
        for i, x in enumerate(code):
            print("{:02d}, ".format(x), end='')
            if ((i+1) % 32) == 0:
                print("\n  ", end='')
        print("]\n")
        findPatterns(code, 3)

        print('------------------------------------')
        analyzeFrequency(code)
        print('------------------------------------')


    main()
