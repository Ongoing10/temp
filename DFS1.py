class Node:
    def __init__ (self, ten , Cha = None):
        self.ten = ten
        self.Cha = Cha

    def display(self):
        print(self.ten)


from collections import defaultdict

data = defaultdict(list)

data['A'] = ['D','N','K']
data['D'] = ['G']
data['N'] = ['S']
data['S'] = ['T','C']
data['K'] = ['P','Z']
data['P'] = ['B']
data['Z'] = ['M']

def kiem_tra(a,b):
    for i in b:
        if a.ten == i.ten:
            return True
    return  False

def duong_di(n):
    if n.Cha is not None:
        duong_di(n.Cha)
    print(n.ten)

def DFS(To, Tg):
    Mo = []
    Dong = []

    Mo.append(To)

    while True:
        if (len(Mo) == 0):
            print ("Khong tim thay")
            return

        n = Mo.pop(0)

        if n.ten == Tg.ten:
            print("Tim thay duong di")
            duong_di(n)
            return

        Dong.append(n)
        pos = 0
        for i in data[n.ten]:
            tam = Node(i)
            oko1 = kiem_tra(tam,Mo)
            oko2 = kiem_tra(tam,Dong)

            if not oko1 and not oko2 :
                Mo.insert(pos,tam)
                pos+=1

            tam.Cha=n


DFS(Node('A'),Node('T'))






