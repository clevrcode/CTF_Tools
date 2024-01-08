# https://github.com/tqdm/tqdm
# pip install tqdm

from tqdm import tqdm

for i in tqdm(range(int(9e6))):
    # sleep()
    pass

for i in tqdm(range(int(9e6)), colour="yellow"):
    # sleep()
    pass

for i in tqdm(range(int(9e6)), ncols=0):
    # sleep()
    pass

for i in tqdm(range(int(9e6)), ascii=True):
    # sleep()
    pass

for i in tqdm(range(int(9e6)), desc="xfer"):
    # sleep()
    pass
