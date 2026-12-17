a='kd.nsj#?!krgj?@@45'
#['#','?','!','@','@']
b=list(a)
target_ch = list('#?!@')
Result=[]
for ch in b :
    if ch in target_ch:
        Result.append(ch)
print (Result)
