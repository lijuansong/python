list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lsit1 = [
    "zhangsan",
    "lisi",
    "wangwu",
    "zhaoliu"
]
t = (1, 2, 3)

print(t[:])  # 输出: 1

s = "Hello, World!"
print(s[0])       # 输出: H
print(s.upper())  # 输出: HELLO, WORLD!
s[:2]
print(s[:2])
print(s[2:])

st = {1, 2, 3, 3}
print(st)  # 输出: {1, 2, 3}
st[2:]
print(st[2:])

def qidong():
    list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    return "qidong",list,2

name, data, number = qidong()
print(name)   # 输出: qidong
print(data)   # 输出: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(number) # 输出: 2


