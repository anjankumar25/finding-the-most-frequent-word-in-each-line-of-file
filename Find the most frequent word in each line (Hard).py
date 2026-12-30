

with open("practice.txt","r") as f:
    for lines in f:
        d={}
        aa=lines.split()
        for i in aa:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        print(d)
        c=0
        p=[]
        for i,j in d.items():
            if j>c:
                c=j

            for i,j in d.items():
                if c == j:
                    if i not in p:
                        p.append(i)
        for i in p:
            print(f"{i} and {c}")
