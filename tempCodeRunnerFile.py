s = "(1+(2*3)+((8)/4))+1"
l = []
count = 0
for i in s :
    if i == "(" :
        count = count + 1
    else:
        l.append(count)
        if count == 0:
            pass
        else:
            count = count - count
out = max(l)
print(out)
        