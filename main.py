import json
import random
import string
from pathlib import Path    # to know thw path od data.json file


class Bank:   #contains of all the helper functions
    database='data.json'
    data=[]   #dummy data (as a list)
    
    try:       #to handle errors
        if Path(database).exists():          #open the file only if it exists
            with open(database) as fs:          #file opened in default reading mode
                data = json.loads(fs.read())       # load all the data of the json file in data[]
        else:
            print("No such file exists")
   
    except Exception as err:
        print(f"An exception occured as {err}")
    
    @staticmethod        #beacuse we dont want anybody can use this method
    def __update():       # update all the data in data.json
        with open(Bank.database,'w') as fs :
            fs.write(json.dumps(Bank.data))

    ''' @classmethod        #beacuse we dont want anybody can use this method
    def update(cls):       # update all the data in data.json
        with open(cls.database,'w') as fs :   #cls will automatically target Bank 
            fs.write(json.dumps(Bank.data))'''

    @classmethod        #so that no-one can access and make changes from outside
    def __accountgenerate(cls):     #private class method      #can also use static method
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return"".join(id)     #shuffle will return object like it will return list so we use join


    def Createaccount(self):   #instance method
        info={                                                #dictionary , key value pairs
            "name":input("Tell your name : "),
            "age":int(input("Tell your age : ")),
            "email":input("Tell your email : "),
            "pin":input("Tell your 4 number pin : "),
            "accountNo.":Bank.__accountgenerate(),
            "balance":0
        }
        if info['age']<18 or len(str(info['pin']))!=4:
            print("Sorry you cannot create your account")
        else:
            print("Account has been created successfully")

        for i in info : #info is a dictionary so first keys will come and then values , i is key
            print(f"{i}:{info[i]}")  # to display all the info given by the user
        print("Please note down your account number")

        Bank.data.append(info) #we appended info in bank.data , a dictionary is formed in data-->[{}]
        Bank.__update()               #update function is called
        #beacuse of underscore only a class can call its object
    
    def depositmoney(self):
        accnumber = input("Please tell your account number : ")
        pin = (input("Please tell your pin aswell : ")) #pin is saved as a string "2546" not int

        userdata=[ i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin] #list comprehension
        #i ke andar dictionary aaegi aur uss dictionary ke andar account no. hoga -->[{},{}....]

        if userdata==False: #if userdata is empty so it is falsy value ########
            print("Sorry no data found")
        
        else:
            amount=int(input("How much you want to deposit? "))
            if amount>10000 or amount<0:
                print("sorry the amount is too much , you can deposit below 10000 and above 0")

            else:
                print(userdata)
                userdata[0]['balance']+=amount #this will update balance the dummy data
                #list ke andar dictionary hai usko access karna padega by index
                Bank.__update()              # this will update balance in the json file
                print("Amount deposited successfully")

        #print(Bank.data)

        ##for i in Bank.data 

    def withdrawmoney(self):
        accnumber=input("Please tell your account number : ")
        pin=(input("Please tell your pin aswell : "))

        userdata = [ i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        #userdata is a list comprehension so it will return list only
        if not userdata:
            print("Sorry no data found")
        
        else:
            amount=int(input("How much you want to withdraw ? "))

            if userdata[0]['balance']<amount:
                print("Sorry you don't have that much balance")

            else:
                print(userdata)
                userdata[0]['balance']-=amount
                Bank.__update() 
                print("Amount withdrawn successfully")

    def showdetails(self):      #self written because it will be called through object
        accnumber=input("Please tell your account number : ")
        pin=(input("Please tell your pin aswell : "))
        
        #extracting userdata
        userdata=[i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
    #list comprehension se ek list banegi aur uss list ke andar ek dictionary hogi joki userdata hoga

        print(userdata)

        #for loop on list ke andar joh dictionary hai uspe
        #userdata[0] for accessing dictinary in list 
        #[0] list ke andar zeroth means first element is dictinary here
        
        if not userdata:
            print("Sorry no data found")
        else:
            print("Your information are : ")
            for i in userdata[0]: #loop is on dictionary meaning i is key
                print(f"{i} : {userdata[0][i]}")
            #userdata[0] is dictionary and userdata[0][i] is value of the key

    def updatedetails(self): #can only update name , email and pin #object method
        accnumber=input("Please tell your account number : ")
        pin=int(input("Please tell your pin aswell : "))

        userdata=[i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        #pin=(input("Please tell your pin aswell : "))

        ## Ya phir unhone compare karte waqt type cast kiya hoga:
        #userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == int(pin)]

        if not userdata : #if userdata==False :
            print("No such user found")

        else:
            print("You cannot change the age, account number, balance")

            print("Fill the detail for change or leave it empty if no change")
            newdata={               #dummy data new #new data is a dictionary; newdata={......}
                "name":input("Please tell new name or press enter : "),
                "email":input("Please tell your new email or press enter to skip : "),
                "pin":input("Enter new pin or press enter to skip : ")
            }
            #if newdata["name"] == userdata[0]["name"]
             
            if newdata["name"] =="" :  #if user has left empty string or pressed enter then old data used
                newdata["name"] = userdata[0]['name']
            if newdata["email"] =="" :      
                newdata["email"] = userdata[0]['email']
            if newdata["pin"] =="" :       
                newdata["pin"] = userdata[0]['pin']

            newdata['age'] = userdata[0]['age']   #age is key

            newdata['accountNo.']=userdata[0]['accountNo.']
            newdata['balance']=userdata[0]['balance']
            
            #newdata is a dictionary whereas a userdata is a list containing dictionary
            #Use newdata["name"] because newdata is just a standard dictionary.
            #Use userdata[0]["name"] because userdata is a list, and you must open the list at 
            # index [0] to get to the dictionary inside.

            if type(newdata['pin']) == str:  #ERROR AS PIN IS STORED AS A STR IN JSON FILE
                newdata['pin'] = int(newdata['pin'])
            
            '''if type(newdata['pin']) == str:
    if newdata['pin'].isdigit():  # Yeh check karega ki input mein sirf digits hain ya nahi
        newdata['pin'] = int(newdata['pin'])
    else:
        print("Invalid PIN format. Keeping the old PIN.")
        newdata['pin'] = userdata[0]['pin'] # Galat daalne par purana PIN hi rakh lega'''

            # saving new data in original (userdata)
            for i in newdata:   #accessing keys of newdata through i
                if newdata[i] == userdata[0][i]:  #if keys are same of both newdata and userdata
                    continue   # if old info already exits then dont do any changes
                #If the values are exactly the same, the continue statement tells Python to immediately skip the rest of the loop and move on to the next key.
                else:
                    userdata[0][i] = newdata[i]  #change

            #for i in newdata:
            #Since newdata is a dictionary, looping through it means i becomes the key for each
            # iteration (e.g., first loop i is "name", second loop i is "email", etc.).
            Bank.__update()

            print("Details updated successfully")
    
    def Delete(self): #instance method
        accnumber=input("Please tell your account number : ")
        pin=int(input("Please tell your pin aswell : "))

        userdata=[i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata==False:     #if acc and pin is wrong
            print("sorry no such data exists")
        else:
            check=input("press y if you actually want to delete the account or press n : ")
            if check == 'n' or check == "N":
                pass #or print("bypassed")
            else:
                #extracting index
                index=Bank.data.index(userdata[0]) #index is at userdata[0] that is the data the user entered
                Bank.data.pop(index)
                print("Account deleted successfully")     #deleted from dummydata
                Bank.__update()          #deleted from original data i.e json file
#Yeh line Python se keh rahi hai, "Hey Python, meri Bank.data ki badi list mein check karo ki yeh 
# userdata[0] wali dictionary kis position (0, 1, 2, 3...) par rakhi hui hai, aur
#  us position number ko index naam ke variable mein save kar do."

#Yeh line Python se keh rahi hai, "Hey Python, meri Bank.data ki badi list mein check karo ki 
# yeh userdata[0] wali dictionary kis position (0, 1, 2, 3...) par rakhi hui hai, aur 
# us position number ko index naam ke variable mein save kar do."

user=Bank() #object
print("press 1 for creating the account")
print("press 2 for depositing the money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")

check = int(input("Tell your response : "))

if check == 1:
    user.Createaccount()

if check == 2:
    user.depositmoney() #user is the object that was created through oops 

if check == 3:
    user.withdrawmoney() 

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.Delete()