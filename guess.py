# -*- coding: utf-8 -*-

import random
print("欢迎来到猜数字游戏")
print("我心里想了一个1-100之间的整数，你能猜到吗？")

secret = random.randint(1,100)
attempts = 0

while True:
    try:
        guess = int(input("请输入你的猜测："))
        attempts += 1
        if guess < secret:
            print("太小了，再试试看~")
        elif guess > secret:
            print("太大了，再试试看~")
        else:
            print(f"㊗️恭喜你!你太棒了！！！用了{attempts}次猜中了数字{secret}!")

            break
    except ValueError:
        print("请输入一个整数！")
input("按回车键退出......")