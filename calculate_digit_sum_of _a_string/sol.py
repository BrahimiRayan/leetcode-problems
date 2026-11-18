class Solution:
    def devide (self ,s : str, k : int) -> list : 
        group = [];
        isTrue = False;
        while not isTrue : 
            group.append(s[0:k])
            s = s[k:];
            if(len(s) <= k) : 
                group.append(s)
                isTrue = True;
        return group

    def SumElements (self , gr : list) :
        out = []
        for e in gr :
            sum = 0 ;
            for el in e : 
                sum = sum + int(el)
            out.append(str(sum))
        return out

    def assemble (self ,gr : list) :
        s = ''; 
        for e in gr : 
            s += e;
        return s

    def digitSum(self, s: str, k: int) -> str:
        if len(s) <= k : return s
        gr = self.devide(s , k)
        out = self.SumElements( gr)
        s = self.assemble(out)
        return self.digitSum(s , k);
        
s = "00000000"
k = 3
sol = Solution()
print(sol.digitSum(s, k))