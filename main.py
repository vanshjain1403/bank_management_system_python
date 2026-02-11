import random
import json
import string
from pathlib import Path
import hashlib

class Bank:
    database = "data.json"
    data = []
    try:
        if (Path(database).exists()):
            with open(database) as fs:
                data = json.load(fs)
        else:
            with open(database, 'w') as fs:
                json.dump([], fs)
    except Exception as err:
        print(f"An exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,"w") as fs:
            fs.write(json.dumps(Bank.data, indent=2))
    
    @classmethod
    def __hash_pin(cls, pin):
        return hashlib.sha256(pin.encode()).hexdigest()
    
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*()_",k=1)
        id = alpha+num+spchar
        random.shuffle(id)
        return "".join(id)

    def createaccount(self):
        info = {
            "name":input("Name: "),
            "age":int(input("Age: ")),
            "email":input("Email: "),
            "pin":input("Pin(4 digits): "),
            "account_no": Bank.__accountgenerate(),
            "balance":0
        }

        if info['age']<18:
            print("Sorry you are not eligible to open an account (must be 18+)")
            return
        
        if len(info['pin'])!=4 or not info['pin'].isdigit():
            print("Invalid PIN! Must be exactly 4 digits.")
            return
        
        info['pin'] = Bank.__hash_pin(info['pin'])
        print("Account has been created successfully!")
        for i in info:
            if i != 'pin':
                print(f"{i} : {info[i]}")
        print("***REMEMBER YOUR ACCOUNT NUMBER***")
        Bank.data.append(info)
        Bank.__update()
    
    def depositmoney(self):
        accnumber = input("Enter account number: ")
        pin = input("Enter pin: ")
        pin_hash = Bank.__hash_pin(pin)
        userdata = [i for i in Bank.data if i['account_no']==accnumber and i["pin"]==pin_hash]
        if len(userdata)==0:
            print("Sorry! No data found..." )
        else:
            try:
                amount = int(input("Enter deposit amount: "))
                if amount>10000 or amount<=0:
                    print("Sorry, invalid amount. Must be between 1 and 10000.")
                else:                     
                    userdata[0]["balance"] += amount
                    Bank.__update()
                    print(f"Amount deposited successfully! New balance: {userdata[0]['balance']}")
            except ValueError:
                print("Please enter a valid number!")
            
    def withdrawmoney(self):
        accnumber = input("Enter account number: ")
        pin = input("Enter pin: ")
        pin_hash = Bank.__hash_pin(pin)
        userdata = [i for i in Bank.data if i['account_no']==accnumber and i["pin"]==pin_hash]
        if len(userdata)==0:
            print("Sorry! No data found..." )
        else:
            try:
                amount = int(input("Enter withdraw amount: "))
                if amount<=0:
                    print("Sorry, amount must be positive.")
                elif userdata[0]["balance"]<amount:
                    print("Sorry, insufficient balance.")
                else:                     
                    userdata[0]["balance"] -= amount
                    Bank.__update()
                    print(f"Amount withdrawn successfully! New balance: {userdata[0]['balance']}")
            except ValueError:
                print("Please enter a valid number!")
            
    def showdetails(self):
        accnumber = input("Enter account number: ")
        pin = input("Enter pin: ")
        pin_hash = Bank.__hash_pin(pin)
        userdata = [i for i in Bank.data if i['account_no']==accnumber and i["pin"]==pin_hash]
        if len(userdata)==0:
            print("Sorry! No data found..." )
        else:
            for i in userdata[0]:
                if i != 'pin':
                    print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("Enter account number: ")
        pin = input("Enter pin: ")
        pin_hash = Bank.__hash_pin(pin)
        userdata = [i for i in Bank.data if i['account_no']==accnumber and i["pin"]==pin_hash]
        if len(userdata)==0:
            print("Sorry! No data found..." )
        else:
            newdata={
               "name":input("New name (press enter to skip): "),
               "email":input("New email (press enter to skip): "),
               "pin":input("New pin - 4 digits (press enter to skip): ")
            }
            
            if newdata['name']=="":
               newdata['name']=userdata[0]['name']
            if newdata['email']=="":
               newdata['email']=userdata[0]['email']
            if newdata['pin']=="":
               newdata['pin']=userdata[0]['pin']
            else:
                if len(newdata['pin'])!=4 or not newdata['pin'].isdigit():
                    print("Invalid PIN! Update cancelled.")
                    return
                newdata['pin'] = Bank.__hash_pin(newdata['pin'])
            
            newdata["age"] = userdata[0]["age"]
            newdata["account_no"] = userdata[0]["account_no"]
            newdata["balance"] = userdata[0]["balance"] 

            for i in newdata:
                userdata[0][i] = newdata[i]
            
            Bank.__update()
            print("Details updated successfully!")

    def delete(self):
        accnumber = input("Enter account number: ") 
        pin = input("Enter pin: ")
        pin_hash = Bank.__hash_pin(pin)
        userdata = [i for i in Bank.data if i['account_no']==accnumber and i["pin"]==pin_hash]
        if len(userdata)==0:
            print("Sorry! No data found..." )
        else:
            final = input("Press Y to confirm deletion: ")
            if final.lower()=="y":
                Bank.data.remove(userdata[0])
                Bank.__update()
                print("Account deleted successfully!")
            else:
                print("Deletion cancelled!")

def main():
    while True:
        print("\n" + "="*40)
        print("         BANKING SYSTEM")
        print("="*40)
        print("1 : Create Account")
        print("2 : Deposit Money")
        print("3 : Withdraw Money")
        print("4 : Details")
        print("5 : Update details")
        print("6 : Delete Account")
        print("7 : Exit")
        print("="*40)
        
        try:
            check = int(input("Choose an option: "))
            
            user = Bank()
            if check==1:
                user.createaccount()
            elif check==2:
                user.depositmoney()
            elif check==3:
                user.withdrawmoney()
            elif check==4:
                user.showdetails()
            elif check==5:
                user.updatedetails()
            elif check==6:
                user.delete()
            elif check==7:
                print("Thanks for using our banking system!")
                break
            else:
                print("Invalid option! Please choose 1-7.")
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break

if __name__ == "__main__":
    main()