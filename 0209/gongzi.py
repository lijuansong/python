import random




def fagongzi(salary, i):
    ra = random.randint(0, 10)
    if ra >= 5:
        if salary >= 1000:
            print("第%s个，绩效%d,合格，发工资" % (i, ra))

            salary = salary - 1000
        else:
            print("第%s个，绩效%d,公司没钱了，不发工资" % (i, ra))
    else:
        print("第%s个，绩效%d,不合格，不发工资" % (i, ra))
    return  salary;

def xinzefafang():
    i = 0
    salary = 10000
    while i < 20:
        i = i + 1
        salary = fagongzi(salary,i)
        print("公司剩余%s",salary)


xinzefafang()



