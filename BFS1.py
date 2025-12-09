class Node:
    def __init__(self, ten, Cha = None):
        self.ten = ten
        self.Cha = Cha
    def display(self):
        print(self.ten)

from collections import defaultdict

data = defaultdict(list)
data['A'] = ['D', 'N', 'K']
data['D'] = ['G']
data['N'] = ['S']
data['K'] = ['P', 'Z']
data['S'] = ['T', 'C']
data['P'] = ['B']
data['Z'] = ['M']

def kiemTra(tam, MO):
    for v in MO:
        if v.ten == tam.ten:
            return True
    return False

def DuongDi(n):
    if n.Cha is not None:
        DuongDi(n.Cha)
    print(n.ten)

def BFS(To, Tg):
    MO = []
    DONG = []
    MO.append(To)
    while True:
        if len(MO) == 0:
            print('Tim kiem khong thanh cong')
            return
        n = MO.pop(0)
        if n.ten == Tg.ten:
            print('Tim kiem thanh cong')
            DuongDi(n)
            return
        DONG.append(n)
        for v in data[n.ten]:
            tam = Node(v)
            ok1 = kiemTra(tam, MO)
            ok2 = kiemTra(tam, DONG)
            if not ok1 and not ok2:
                MO.append(tam)
                tam.Cha = n



BFS(Node('A'), Node('T'))
