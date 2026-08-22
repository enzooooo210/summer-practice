import random
print("="*40)
print("      欢迎来到猜数字游戏！")
print("="*40)
print("请选择模式：")
print("1.电脑想你来猜")
print("2.你想电脑来猜")
mode=input("请输入1或2以选择模式：")

if mode=="1":
    print("\n---你猜电脑---")
    print("我已经想好一个1-100的数字，你来猜猜吧！")
    num=random.randint(1,100)
    guess=0
    count=0
    while guess!=num:
        guess=int(input("猜一个数字："))
        count=count+1
        if guess<num:
            print("小了")
        elif guess>num:
            print("大了")
    print("猜对啦！你一共猜了"+str(count)+"次")

elif mode=="2":
    print("\n---电脑猜你---")
    print("请在心里想一个1-100的数字，让我来猜！")
    print("如果我猜大了，那你就说‘大了’；如果我猜小了，那你就说‘小了’；如果我猜对了，你就说‘对了’")
    input("想好了嘛...按下回车键开始游戏...")
    low=1
    high=100
    guess=50
    count=0
    while True:
        count=count+1
        anwser=input("第"+str(count)+"次猜：你心里想的是"+str(guess)+"吗?(大了/小了/对了)：")
        if anwser=="对了":
            print("哈哈我猜到啦！一共猜了"+str(count)+"次")
            break
        elif anwser=="小了":
            low=guess+1
        elif anwser=="大了":
            high=guess-1
        else:
            print("请输入‘大了’‘小了’或‘对了’")
            count=count-1
            continue
        guess=(low+high)//2
        if low>high:
            print("你骗人！这个范围没有数字了！")
            break
else:
    print("输入错误，请重新运行程序选择1或2")