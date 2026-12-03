import json
import datetime
import uuid
class Authontication:
    
    def admin_signup(self):
        with open("Liberary_management_system/database/admin.json","r") as file:
            data=json.load(file)
            student_id=str(uuid.uuid4())[:5]
        
        while True:
            name = input("enter the name: ")
            if len(name)>2:
                if name.isalpha():
                    break
                else:
                    print("only alpha value")
            else: 
                with open("Liberary_management_system/logs/error.log","a")as file:
                    file.write(f"[str{datetime.datetime.now()}] [ERROR] - name - only minimum character \n")  
                print("name minimum character ")   
        while True:            
            age = input("enter the age: ")
            if len(age)>0:
                if age.isdigit():
                    break
                else:
                    print("not alpha value")
                    
            else:
                with open("Liberary_management_system/logs/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now()}][ERROR]-age\n")
                    print("age grether 0 ")
        while True:
            address = input("enter the address: ")
            if len(address)>4:
                if address.isalpha():
                    break
                else:
                    with open("Liberary_management_system/logs/error.log","a") as file:
                        file.write(f"[str{datetime.datetime.now}][ERROR] -address- address error \n")
                    print("only alpha value")
            else:        
                with open("Liberary_management_system/logs/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now}][ERROR] -address- address error \n")
                print("invalid your addres")
        
        while True:           
            qualification = input("enter the qualification: ")
            if len(qualification)>1:
                if qualification.isalnum():
                    break
                
                else:           
                    with open("Liberary_management_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - qualification - Invalid Your Qualification \n")
                    print("Invalid Your Qualification")  
            else:
                with open("Liberary_management_system/logs/error.log",'a')as file:
                    file.write(f"[str{datetime.datetime.now()}][ERROR] - qualification - invalid your qualification\n")
                    print("invalid qualification")    
    
        while True:    
            mobile = input("enter the number: ")
            if len(mobile)<11:
                if mobile.isdigit():
                    break
                else:
                    with open("Liberary_management_system/logs/error.log","a") as file:
                        file.write(f"[str{datetime.datetime.now}][ERROR] - number - invalid number \n")
                    print("invalid your number")
            else:
                with open("Liberary_management_system/logs/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now}] - [ERROR] - number - invalid mobile number") 
                    print("invalid your mobile number")     
        
        while True:
            email=input("Enter Email ID: ")
            if len(email)>6:
                if "@" in email and ".com" in email:
                    break
                else:
                    print("Invalid Your Email ID")
            else:
                with open("Liberary_management_system/logs/error.log",'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - email - Invalid Your    Email \n")
                print("Invalid email")
                    
                        
                            
        while True:
            password=input("Enter Password: ")
            if len(password)>5:
                if password.isalnum():
                    break
                else:
                    print("Invalid Your Password")
            else:
                print("Please 6 character password try again")
                
                with open("errors.log",'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - password - Invalid Your Password \n")
                print("Invalid password")
        admin={
            "student_id":student_id,
            "name":name,
            "age":age,
            "address":address,
            "qualification":qualification,
            "mobile":mobile,
            "email":email,
            "password":password,
            "role":"admin"
        }
        data.append(admin)
        with open("Liberary_management_system/database/admin.json","w") as file:
            json.dump(data,file, indent= 4)
        print("data save succesfully")        
    def admin_signin(self):
        try:

            with open("Liberary_management_system/database/admin.json", "r") as file:
                data = json.load(file)

            while True:
                email=input("Enter Email ID: ")
                if len(email)>6:
                    if "@" in email and ".com" in email:
                        break
                    else:
                        print("Invalid Your Email ID")
                else:
                    with open("Liberary_management_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - email - Invalid Your    Email \n")
                    print("Invalid email")
                                
            while True:
                password=input("Enter Password: ")
                if len(password)>5:
                    if password.isalnum():
                        break
                    else:
                        print("Invalid Your Password")
                else:
                    print("Please 6 character password try again")
                    
                    with open("errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - password - Invalid Your Password \n")
                    print("Invalid password")
            for i in data:

                if i["email"] == email and i["password"] == password:

                    print("signin successful")
                    return True
            print("email and password invalid")
            print("please enter correct email and password")
                                    
        except Exception as  e:
            print("error",e)            


                