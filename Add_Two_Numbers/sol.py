# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        num1 = self.parcourir(l1)
        num2 = self.parcourir(l2)

        sum = int(num1) + int(num2)
        strSum = str(sum)
        l = self.makeList(strSum[::-1])
        self.traverseAndPrint(l)
        return l

    def parcourir(self , head : ListNode) -> str : 
        current = head; 
        num = ''
        while current : 
            num+= str(current.val)
            current = current.next
            pass
        return num[::-1]

    def makeList (self , addedNum : str) -> ListNode:
        l = len(addedNum)
        head = ListNode(int(addedNum[0]) , None)
        current = head
        for i in range(1,l) : 
            current.next = ListNode(int(addedNum[i]) , None)
            current = current.next
        return head
        

    def traverseAndPrint(self ,head):
        current = head
        while current:
            print(current.val, end=" -> ")
            current = current.next
        print("null")

#list 1
node1 = ListNode(2)
node2 = ListNode(4)
node3 = ListNode(3)


node1.next = node2
node2.next = node3
 # list 2 
node4 = ListNode(5)
node5 = ListNode(6)
node6 = ListNode(4)


node4.next = node5
node5.next = node6

s = Solution()
s.addTwoNumbers(node1, node4)   # ✅
