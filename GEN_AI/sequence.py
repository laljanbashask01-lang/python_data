l=list(map(int,input().split()))
freq = {}
i = 0

while i < len(l):
    freq[l[i]] = freq.get(l[i], 0) + 1
    i += 1

print(freq)




