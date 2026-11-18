# My approche to find the solution

The problem is simple , the only small problem is to know how to use linked listes and to understand them .

Firstly we need to go throw the nodes of each list and assemble the number , i chose to simplify the approche by returning them into a strings so it simplifies the process of inverssing them , as shown in the ***parcourir*** function

```python
    def parcourir(self , head : ListNode) -> str : 
        current = head; 
        num = ''
        while current : 
            num+= str(current.val)
            current = current.next
            pass
        return num[::-1]
```

After getting both strings from each list , we cast them back to int -> sum them -> cast the sum to string --> reverse it , i chose to keep them as strings bcs it simpler to treat them like an array ... 

```python
        num1 = self.parcourir(l1)
        num2 = self.parcourir(l2)

        sum = int(num1) + int(num2)
        strSum = str(sum)
        l = self.makeList(strSum[::-1])
```

At the end we need to return a linked list containing the sum so we create the head fists then we inialize a counter *"current"* to head then loop throw the second carecters until the end , in each ittiration we insert the casted value of the char to int .

```python
    def makeList (self , addedNum : str) -> ListNode:
        l = len(addedNum)
        head = ListNode(int(addedNum[0]) , None)
        current = head
        for i in range(1,l) : 
            current.next = ListNode(int(addedNum[i]) , None)
            current = current.next
        return head
```

&nbsp;

## *Useful Links* 

- *[Bassic Linked listes in python](https://www.w3schools.com/python/python_dsa_linkedlists.asp "Bassic Linked listes in python") <- know how to use linked lists in python*
- *[DSA Linked Lists in Memory](https://www.w3schools.com/dsa/dsa_theory_linkedlists_memory.php "DSA Linked Lists in Memory") <- linked lists and theire behaviour in the memory*