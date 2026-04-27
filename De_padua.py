class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


node1 = Node('Buksan mo by Willie Revillame')
head = node1


def traverseLinkedList():
    current = head
    while (current):
        print(current.data, end=" -> ")
        current = current.next


def insertNodeAtTheBeggining(data):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode


insertNodeAtTheBeggining('Young and Beautiful by lana delrey')
insertNodeAtTheBeggining('Dulo ng Pahina by Wilbert Ross')
insertNodeAtTheBeggining('Duyan by Ben&Ben')
traverseLinkedList()


def insertNodeAtTheEnd(data):
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        current = head
        while (current.next != None):
            current = current.next
        current.next = newNode


insertNodeAtTheBeggining('Hindi Ako Mawawala by El Man')
insertNodeAtTheBeggining('Traitor by Olivia Rodrigo')


def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        current = head.next
        prev = head
        while (prev.data != node):
            prev = current
            current = current.next

            if (prev == None):
                print('The node does not exist')
                return

    newNode.next = current
    prev.next = newNode

