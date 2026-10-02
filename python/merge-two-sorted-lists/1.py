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
    def mergeTwoLists(self, list1: Optional[ListBNode], list2: Optional[ListNode]) -> Optional[ListNode]:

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
 
    @staticmethod # inprogress
   # def merge_sort_no_repeating_node(self, list1: Optional[ListBNode], list2: Optional[ListNode]) -> Optional[ListNode]:
     
    def merge_sort_no_repeating_node(self, list2: Optional[ListBNode], list3: Optional[ListNode]) -> Optional[ListNode]:

        #  node1.next = node2
       # node2.next = node3
        #node3.next = node4
        #node4.next = node5
        #node5.next = node6

     #   head = node1

      #  current = head
       # while current:
        #    print(current.val, end=" -> ")
         #   current = current.next
        #print("None")

        return True

      
       
               
axe = Solution()


node1 = ListNode(1)
node2 = ListNode(4)
node3 = ListNode(3)
node4 = ListNode(6)
node5 = ListNode(5)
node6 = ListNode(2)

head1 = node1

head2 = node4


print(head1)
print(head2)

if __name__ == '__main__':
    #print(axe.mergeTwoLists(head1,head2))
    #print(axe.merge_sort_no_repeating_node([1,4,3],[6,5,2]))
    print(axe.merge_sort_no_repeating_node(head1,head2))
