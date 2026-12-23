import time
print("---Story--- \nYou are in a jungle, and it is already night. A lion is approaching and you from the front. You have to act quickly and do something.")

print("You have only three option")

while True:
    print("\n1. Climb a tree.")
    print("2. Lie down on the ground and pretend to be dead.")
    print("3. Run away!")

    option = input("Choose your own option (1-3) :")

    if option == "1":
        time.sleep(1)
        print("The lion spotted you, shook the tree, and made you fall down. Game Over")

    elif option == "2":
        time.sleep(2)
        print("The lion sniffed you, assumed you were dead, and walked away. You survived. You Win!")
        break
    elif option == "3":
        time.sleep(1)
        print("You ran, but the lion was faster than you. Game Over!")

    else:
        print("Wrong choice! The lion ate you. Game over! ")