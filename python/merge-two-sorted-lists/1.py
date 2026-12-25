'''

start: 020426

start again: 081826

'''

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoListsX(self, list1: Optional[ListBNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        print(f"{list1}")
        print(f"{list2}")

        node1.next = node2
        node2.next = node3
        node3.next = node4
        node4.next = node5
        node5.next = node6

        head = node1

        current = head
        while current:
            print(current.val, end=" -> ")
            current = current.next
        print("None")

        return True

    @staticmethod 
    def merge_sort_repeating_zero(list1, list2):
        print('merge_sort!!!: ')
        new_list = list1 + list2
        i = 0
        restart = 0
        ''' merge sort '''
        while i < len(new_list):
            if i + 1 < len(new_list):
                print(f"before: {new_list[i]}")
                print(f"before: {new_list[i+1]}")
                if new_list[i] > new_list[i+1]:
                    new_list[i],new_list[i+1] = new_list[i+1], new_list[i]
                    print(f"latest: ",new_list)
                    i = 0
            i+=1
        print(new_list)
        return True


    @staticmethod # inprogress
    def merge_sort_no_repeating(list1, list2):
        new_list = list1 + list2

        print(f'original value: {new_list}')
        print('\n' )

        list_length = len(new_list) -1
        print(f'length of the list: {list_length}')
        print('\n' )

        
        for i in range(list_length + 1):
            print(f'i: {i}  \n\n')
            for j in range(list_length + 1):
                if j != list_length:

                    if new_list[j] > new_list[j+1]:
                        new_list[j],new_list[j+1] = new_list[j+1],new_list[j]

                        print(f'swap: {new_list[j]} to {new_list[j+1]} ')
                        print(f'latest value: {new_list} \n')

            print('\n\n' )
 
     
    def merge_sort_no_repeating_node(self, list2: Optional[ListNode], list3: Optional[ListNode]) -> Optional[ListNode]:

        current = list2
        while current.next: 
            current = current.next

        current.next = list3 

        curr = list2

        #for swapping 
        while curr and curr.next:
            if curr.val > curr.next.val: 
                curr.val, curr.next.val = curr.next.val, curr.val
                curr = list2

            curr = curr.next


        currentnew = list2 

        #printing node 
        while currentnew:
            print(currentnew.val)
            currentnew = currentnew.next 


    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        current = list1

        if list1 is None and list2 is None:
            return None 
     
        
        if list1 is None or list2 is None:
            return 0 

        while current.next is not None: 
            current = current.next

        current.next = list2 

        curr = list1

        #displaying 
        # while curr:
        #     print(curr.val)
        #     curr = curr.next 



        # #for swapping 
        while curr and curr.next:
            if curr.val > curr.next.val: 
                curr.val, curr.next.val = curr.next.val, curr.val
                curr = list1

            curr = curr.next

        currentnew = list1

        while currentnew:
            print(currentnew.val)
            currentnew = currentnew.next 

        

        return list1
               
axe = Solution()

# node1 = ListNode(1)
# node2 = ListNode(4)
# node3 = ListNode(3)
# node4 = ListNode(6)
# node5 = ListNode(5)
# node6 = ListNode(2)

# head1 = node1

# head2 = node4

# node1.next = node2
# node2.next = node3 

# node4.next = node5
# node5.next = node6 


# node7 = ListNode(0)
# node8 = ListNode()

# head3 = node7
# head4 = node8

# test 2 


#[-2,5]
# [-9,-6,-3,-1,1,6]


node1 = ListNode(-2)
node2 = ListNode(5)

node3 = ListNode(-9)
node4 = ListNode(-6)
node5 = ListNode(-3)
node6 = ListNode(-1)
node7 = ListNode(1)
node8 = ListNode(6)

node1.next = node2 

# 

node3.next = node4
node4.next = node5
node5.next = node6
node6.next = node7
node7.next = node8

head1 = node1 
head2 = node3 

if __name__ == '__main__':
    #print(axe.mergeTwoLists(head1,head2))
    #print(axe.merge_sort_no_repeating_node([1,4,3],[6,5,2]))
    print(axe.mergeTwoLists(head1,head2))
