import codecs

actual_encoding = ""
encodings = [
    "utf-8",
    "utf-16",
    "windows-1250",
    "windows-1252",
    "iso-8859-1",
    "latin-1",
]  # add more

for e in encodings:
    try:
        fh = codecs.open("file.txt", "r", encoding=e)
        fh.readlines()
        fh.seek(0)
    except UnicodeDecodeError:
        print("got unicode error with %s , trying different encoding" % e)
    else:
        print("opening the file with encoding:  %s " % e)
        actual_encoding = e
        fh.close()
        break

if len(actual_encoding) > 0:
    # continue with actual encoding
    with open("file.txt", encoding=actual_encoding) as f:
        content = f.read().splitlines()
        for line in content:
            print(line)

else:
    print("No suitable codec found for this file!")
