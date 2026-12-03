
import json
import uuid
import datetime


class Student:
    def student_signup(self):
        with open("Liberary_management_system/database/student.json","r") as file:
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
            student={
                "student_id":student_id,
                "name":name,
                "age":age,
                "address":address,
                "qualification":qualification,
                "mobile":mobile,
                "email":email,
                "password":password,
                "role":"student"
            }
            data.append(student)
            with open("Liberary_management_system/database/student.json","w") as file:
                json.dump(data,file, indent= 4)
                print("data save succesfully")
    def student_signin(self):
        try:
            with open("Liberary_management_system/database/student.json","r") as file:
                data=json.load(file)
                email=input("please enter the email: ")
                password=input("please enter the password: ")
                
            for i in data:
                if i["email"]==email and i["password"]==password:
                    
                    print("signin succesfull")
                    break
            else:
                print("email and password invalid ")
        except Exception as e:
            print("error",e)        

    
    def view_student_records(self):
        try:
            with open("Liberary_management_system/database/student.json", "r") as file:
                data = json.load(file)
        
            if len(data) == 0:
                
                print("No student records found!")

            else:
                print("\n========== STUDENT RECORDS ==========")

                for student in data:
                
                    print("Student ID:", student["student_id"])
                    print("Name:", student["name"])
                    print("Age:", student["age"])
                    print("Address:", student["address"])
                    print("Qualification:", student["qualification"])
                    print("Mobile:", student["mobile"])
                    print("Email:", student["email"])
                    print("Role:", student["role"])
                    
                    print("-------------------------------------")
        except Exception as e:
            print("error",e)            
    def student_update(self):
        try:
            with open("Liberary_management_system/database/student.json",'r') as file:
                data=json.load(file)
            while True:
                print("1. Student Name Update") 
                print("2. age update")
                print("3. address update")
                print("4. qualification update")  
                print("5. mobile update ")
                print("6. email update")
                print("7. back") 
                choice=input("Enter Your Choice: ")
                if choice=="1":
                    old_student_name=input("Enter Old student Name: ")
                    for i in data:
                        if i["student_name"]==old_student_name:
                            new_student_name=input("Enter Your New student Name: ")
                            i["student_name"]=new_student_name
                            with open("Liberary_management_system/database/student.json",'w') as file:
                                json.dump(data,file,indent=4)
                            print(" student Name Update Successful")
                            break
                                
                elif choice=="2":
                    old_age=input("Enter your Old Age : ")
                    for i in data:
                        if i["age"]==old_age:
                            new_age=input("Enter Your New Age: ")
                            i["age"]=new_age
                            with open("Liberary_management_system/database/student.json",'w') as file:
                                json.dump(data,file,indent=4)
                            print("age Update Successful")
                            break
                elif choice=="3":
                    old_address=input("Enter Old Address : ")
                    for i in data:
                        if i["Address"]==old_address:
                            new_address=input("Enter New Address : ")
                            i["address"]=new_address
                            with open("Liberary_management_system/database/student.json",'w') as file:
                                json.dump(data,file,indent=4)
                            print("Address Update Successful")
                            break
                elif choice=="4":
                    old_qualification=input("Enter Old Available qualification: ")
                    for i in data:
                        if i["qualification"]==old_qualification:
                            new_qualification=input("Enter New Available qualification : ")
                            i["qualification"]=new_qualification
                            with open("Liberary_management_system/database/student.json",'w') as file:
                                json.dump(data,file,indent=4)
                            print("Qualification Update Successful")
                            break        
                        
                elif choice=="5":
                    old_mobile_number=input("Enter Old Mobile nuumber : ")
                    for i in data:
                        if i["Mobile"]==old_mobile_number:
                            new_mobile_number=input("Enter New Mobile number : ")
                            i["mobile"]=new_mobile_number
                            with open("Liberary_management_system/database/student.json",'w') as file:
                                json.dump(data,file,indent=4)
                            print("Mobile Number Update Successful")
                            break                
            
                        
                elif choice=="6":
                    old_email=input("Enter your Old Email: ")
                    for i in data:
                        if i["email"]==old_email:
                            new_email=input("Enter Your New Email: ")
                            i["email"]=new_email
                            with open("Liberary_management_system/database/student.json",'w') as file:
                                json.dump(data,file,indent=4)
                            print(" email Update Successful")
                            break                
                    
                elif choice=="7":
                    print("Exit Successful")
                    break
        
                print("data is not found ")
        except Exception as e:
            print("error",e)    

    def delete(self):
    
        try:
    
            with open("Liberary_management_system/database/student.json", "r") as file:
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
                else:
                    with open("Liberary_management_system/logs/error.log","a") as file:
                        file.write(f"[str{datetime.datetime.now}][ERROR] - email adn passowrd - invalid ")
                    print("invalid email ")    
    
            print("email and password invalid")
            
            
            print("please enter correct email and password")
                                    
        except Exception as  e:
                print("error",e)            
                
def student_menu():
    print("============================== ") 
    print("*     STUDENT MANAGEMENT     *" )   
    print("===============================")
    print("1. add student")
    print("2. view student")
    print("3. update student")
    print("4. delete student")
    print("5. back")
    
    choice=input("enter the choice")
    if choice=="1":
        obj=Student()
        obj.student_signup()
    elif choice=="2":
        obj=Student()
        obj.view_student_records()
    elif choice=="3":
        obj=Student()
        obj.student_update()
    elif choice=="4":
        obj=Student()
        obj.delete()
    elif choice=="5":
        print("back")
    else:
        print("invalid your choice ")    
                    