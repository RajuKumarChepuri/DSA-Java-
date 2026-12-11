class Solution(object):
    def canMakeSubsequence(self, s, t):
        n=len(s)
        m=len(t)

        if n>m:
            return False
        
        left=[-1]*n
        j=0
        for i in range(n):
            while j<m and s[i]!=t[j]:
                j=j+1
            if j<m:
                left[i]=j
                j+=1
        if left[n-1]!=-1:
            return True
        right=[m]*n
        j=m-1

        for i in range(n-1,-1,-1):
            while j>=0 and s[i]!=t[j]:
                j-=1
            if j>=0:
                right[i]=j
                j-=1

        for i in range(n):
            p=-1 if i==0 else left[i-1]
            q=m if i==n-1 else right[i+1]

            if(i==0 or p!=-1)and (i==n-1 or q!=m):
                if p+1 <q:
                    return True
                
        return False


