class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def add(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new
    def end(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
            return
        a = self.head
        while a.next:
            a = a.next
        a.next = new
    def delete(self, key):
        if not self.head:
            return
        if self.head.data == key:
            self.head = self.head.next
            return
        c = self.head
        while c.next:
            if c.next.data == key:
                c.next = c.next.next
                return
            c = c.next
    def search(self, key):
        c = self.head
        while c:
            if c.data == key:
                return True
            c = c.next
        return False
    def display(self):
        elements = []
        c = self.head
        while c:
            elements.append(str(c.data))
            c = c.next
        return '[' + '->'.join(elements) + ']'
    def __len__(self):
        count = 0
        c = self.head
        while c:
            count +=1
            c = c.next
        return count
list = LinkedList()
list.add(10)
list.add(20)
list.add(30)
print('Исходный список', list.display())
list.add(5)
list.add(1)
print('После добавления 5 и 1:', list.display())
list.add(40)
print('После добавления 40:', list.display())
print('Длина списка:', len(list))
print('Поиск 20:', list.search(20))
print('Поиск 99:', list.search(99))
list.delete(20)
print('После удаления 20:', list.display())