def correct():
    print ("Correct Password!!")

def wrong():
    print ("Wrong Password!!")

import time

for i in range(5000):
    password = input("Enter the password: (hint 1234)")
    if password == "1234":
        
        correct() 
        time.sleep(1)
        print("Terminal Access Granted")
        time.sleep(1)
        print("^-^") 
        time.sleep(1)
        break
    else:
        wrong()
        time.sleep(1)
        print("Access Denied")
        time.sleep(1)
