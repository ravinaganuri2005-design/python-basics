
#count how many times a element should apear in a list
s = [20,10,20,50,50,40,50,30]
frequencys ={}
for i in s:
    if i in frequencys:
        frequencys[i] +=1
    else:
        frequencys[i] = 1
for i in frequencys:
    if frequencys[i]>0:
        print(i,"appears",frequencys[i],"times")
