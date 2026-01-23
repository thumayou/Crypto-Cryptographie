
def encode (toto:str, decal:int)->str:
    malist=list(toto)
    i:int=len (malist)
    n:int=0

    while n<i:
        f= ord (malist[n])
        malist[n]= chr (f+decal)
        if n != 0:
           malist[n]= chr (ord(malist[n-1])+ord(malist[n]))
        if n==0:
           malist[n]=chr (decal+1+ord(malist[n]))
        n=n+1
    toto= "".join(malist)
    return toto

def decode (toto:str, decal:int)->str:
    malist=list(toto)
    i:int=len (malist)-1
    n=i

    while n>=0:
        if n != 0:
           malist[n]= chr (ord(malist[n])-ord(malist[n-1])-decal)
        if n==0:
           malist[n]=chr (ord(malist[n])-(2*decal+1))
        n=n-1
        toto= "".join(malist)
    return toto
