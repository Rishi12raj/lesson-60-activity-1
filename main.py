count=0
totalmax=0
def maxconsecutive1(a,asize):
    count=0
    totalmax=0
    for i in range(0,asize):
        if a[i]==1:
            count+=1
            totalmax=max(count,totalmax)
        else:
            count=0
    return totalmax


a=[1,1,1,0,0,0,1,0,1,1,1,3,2,45,7,3,73,1,]
asize=len(a)
print("the longest consecutive one's in this array is :",maxconsecutive1(a,asize))
            

