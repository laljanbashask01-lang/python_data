import time
from concurrent.futures import ThreadPoolExecutor
def check(a):
    time.sleep(1)
    return a
start=time.time()
with ThreadPoolExecutor(max_workers=10) as executor:
    for i in executor.map(check,range(50)):
        print("count {0}".format(i))
print("count is {0}".format(time.time()-start))

