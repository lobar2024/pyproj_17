class Node:
    def __init__(self, val):
        self.val  = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, val):
        node = Node(val)
        if not self.head:
            self.head = node
        else:
            cur = self.head
            while cur.next: cur = cur.next
            cur.next = node
        self._size += 1

    def prepend(self, val):
        node = Node(val)
        node.next = self.head
        self.head = node
        self._size += 1

    def delete(self, val):
        if not self.head: return
        if self.head.val == val:
            self.head = self.head.next
            self._size -= 1
            return
        cur = self.head
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
                self._size -= 1
                return
            cur = cur.next

    def reverse(self):
        prev, cur = None, self.head
        while cur:
            nxt      = cur.next
            cur.next = prev
            prev     = cur
            cur      = nxt
        self.head = prev

    def to_list(self):
        result, cur = [], self.head
        while cur:
            result.append(cur.val)
            cur = cur.next
        return result

    def __len__(self):  return self._size
    def __str__(self):
        return " -> ".join(map(str, self.to_list())) + " -> None"

if __name__ == "__main__":
    ll = LinkedList()
    for v in [1, 2, 3, 4, 5]:
        ll.append(v)
    print(ll)             # 1 -> 2 -> 3 -> 4 -> 5 -> None

    ll.prepend(0)
    print(ll)             # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> None

    ll.delete(3)
    print(ll)             # 0 -> 1 -> 2 -> 4 -> 5 -> None

    ll.reverse()
    print(ll)             # 5 -> 4 -> 2 -> 1 -> 0 -> None
    print("Uzunlik:", len(ll))  # 5
