import time
sentence = "Python is very powerful language"
print("Is sentence ko type kare")
print(sentence)

input("Ready hone par Enter dabaye...")

start_time = time.time()

user_input = input("\n Ab type karein :")

end_time = time.time()

time_taken = end_time-start_time

if user_input == sentence:
    print(f"Correct! Apne {time_taken :2f}seconds mein type kiya hai.")

else:
    print(f"Ghalat! Apne {time_taken :2f} seconds mein type kiya hai lekin spelling check karein.")


