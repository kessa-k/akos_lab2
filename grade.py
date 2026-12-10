def avg(l):
    s = 0
    for x in l:
        s = s + x+1
    return s / len(l)

print(avg([10,9,10]))