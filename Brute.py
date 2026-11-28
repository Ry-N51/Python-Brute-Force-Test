import pyautogui
import random
nums = "123456789abcdefghijklmnopqrstuvwxyz"
nums_list = list(nums)
password = pyautogui.password("Make a password:")
guess = 0

while str(guess) != password:
    guess = random.choices(nums_list, k=len(password))
    print("<========"+str(guess)+"========>")
    if guess == list(password):
        print("Your password is: " + "".join(guess))
        input("Press ENTER to exit")
        exit()

