# My approche to find the solution

First I chose to store the devides substrings of ***`s`*** in a list (array) , the cide is simple : we loop while we our substring that left is greater then `k` and we form groupes of maximum size `k` 

```python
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
```

then for each element of the resulted array `group` we sum it digits and store them also in an array (list) at the end we return the list 

```python
    def SumElements (self , gr : list) :
        out = []
        for e in gr :
            sum = 0 ;
            for el in e : 
                sum = sum + int(el)
            out.append(str(sum))
        return out

```

we merge the result of the last resulted array `out` 

```python
    def assemble (self ,gr : list) :
        s = ''; 
        for e in gr : 
            s += e;
        return s
```

we repeat the those processes recursivly until the length of `s` is less or equal to `k` 

```python
    def digitSum(self, s: str, k: int) -> str:
        if len(s) <= k : return s
        gr = self.devide(s , k)
        out = self.SumElements( gr)
        s = self.assemble(out)
        return self.digitSum(s , k);
```