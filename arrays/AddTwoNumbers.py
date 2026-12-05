class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        sayi1=""
        sayi2=""
        while l1:
            sayi1+=str(l1.val)
            l1=l1.next #bir soraki düğüme geçiş

        while l2:
            sayi2+=str(l2.val)
            l2=l2.next

        toplam=int(sayi1[::-1]) + int(sayi2[::-1])#sayilar tersten okunuyo
        ters=ListNode(0)
        mevcut=ters

        for rakam in str(toplam)[::-1]:
            mevcut.next=ListNode(int(rakam))
            mevcut=mevcut.next

        return ters.next


