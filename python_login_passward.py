#user And passward
attem = 3

while attem > 0:
    user = input("Enter User ID : ")
    pass_ = input("Enter Your Passward : ")

    if user == "Puneet123" and pass_ == "p789":
        print("..... **Loging Successfully** .....")
        break
    else:
        attem = attem - 1
        print("'Wrong' ID and Passward You Have Only",attem,"Remain Attem...")

        if attem == 0:
            print("'Wrong' ID and Passward More Then Limit Attem So.. ID locked 24 hr...")


    
