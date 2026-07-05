def mw(words):
    c = 0
    l=[]
    for i in words:
        if len(i)>1 and i[0] == i[-1]:
            c += 1
            l.append(i)
    print("List of words with first and last characters same\n",l)
    return c
li = mw(['level','enter','challenge','absz','abvla'])
print("Number of words having first and last characters are: ",li)
    