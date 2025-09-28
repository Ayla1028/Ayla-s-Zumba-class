class_members = {"Intructor"}
while True:
    action = input("Welcome To Ayla's Zumba class! Please select an action: View, add, remove, check, clear or Exit ").strip().casefold()
    
    if action =="add":
        name = input ("Please enter the name of the new participant: ").strip().lower()
        if name not in class_members:
            class_members.add(name)
            print (name.title(), "has been added to the class. We can't wait to do zumba with you!")
            
        elif name in class_members:
            print (name, "has already been added to the class.")
            
    if action =="view":
        for name in class_members:
            print ("-",name)
            
    if action == "remove":
        name = input ("Please enter the name of the participent to be removed: ").strip().casefold()
        if name in class_members:
                class_members.remove(name)
                print (name, "has been removed from the session, don't forget to come next time!")
        if name not in class_members:
                print (name, "is not in registered for a session.")
                
    if action == "check". strip().casefold():
        name = input ("Enter the name of the participant that you want to check their registration: ").strip().casefold()
        if name in class_members:
            print ("Yes,",name.title(),"is in the session. We can't wait!")
            
        elif name not in class_members:
            print("teste")
            answer = input ("No,",name.title(),"is not in the session. Do you want to add them to the session? Yes or No.").strip().casefold()
            if answer == "no":
                 print ("Okay, maybe next time!")
                 
            elif answer == "yes":
                class_members.add(name)
                print (name.title(),"has been added to the class")

                
        
        
            
            

            