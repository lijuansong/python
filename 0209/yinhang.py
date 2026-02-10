global money
global name
money = 50000

def queryMoney():
    print("查询余额:"+str(money))

def addMoney(mon):
    global money
    print("存入金额:"+str(mon))
    money = money + mon
    print("查询余额:"+str(money))

def getMoney(mon):
    global money
    print("取款金额:"+str(mon))
    money = money - mon
    print("查询余额:"+str(money))


def main(name):

    print("查询余额:1")
    print("取款:2")
    print("存钱:3")
    print("退出:4")
    choice = input("欢迎"+name+",请输入操作项")
    operations = {
        "1": queryMoney,
        "2": lambda: getMoney(int(input("请输入取款金额:"))),
        "3": lambda: addMoney(int(input("请输入存款金额:"))),
        "4": exit
    }
    if choice in operations:
        try:
            operations[choice]()
        except ValueError:
            print("输入无效，请输入数字。")
    else:
        print("无效选项，请重新输入。")

def start():
    user_input = input("请输入客户姓名:")

    while True:
        if user_input == 'exit':
            break
        else:
            main(user_input)

start()