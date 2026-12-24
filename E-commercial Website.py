from data import Name,Account,products,wallet,Address
input_Name_Web= input("Search:").strip().lower().replace(" ","")
print(input_Name_Web)
if input_Name_Web=="kunalstore":
    print(f"WELCOME TO Kunal Store!! \nPlease Sign In or Create Account!!")
else :
    print("Error Not Found!!")

input_one= input("Enter Your Email or Phone No.: ")
is_Login=True
address=None
def sign_in():
    if input_one ==Account[Name]["email"] or input_one==str(Account[Name]["phone_No"]):
        print("Account Already created!! ")
        address==Account[Name]["city"]
        input_two = input("Enter Your Password!!")
        if input_two ==Account[Name]["password"]:
            print("Logged In Successfully!!")
            is_Login=True
        else:
            print("Invalid Password!!")
            is_Login=False

    else:
        print(f"It looks like you are new to Kunal Store!! \nLet's create an account")
        NAME = input("Enter Your Full Nmae:")
        EMAIL =input("Enter Your Email:")
        PHONE_NUMBER = input("Enter Your Phone Number:")
        PASSWORD = input("Create a Password:")
        ADDRESS=input("Enter Your City:")
        Account[NAME] ={"email":EMAIL,"phone_No":PHONE_NUMBER,"password":PASSWORD}
        print(f"Your Account Created Successfully!! \nSign In Please!!")
        input_new= input("Enter Your Email or Phone No. ")
        if input_new == Account[NAME]["email"] or input_new==Account[NAME]["phone_No"]:
            input_new_password =input("Enter Your Password:")
            if input_new_password==Account[NAME]["password"]:
                print("Logged In Successfull!!")
                is_Login=True
            else:
                print("Invalid Password!!")
                is_Login=False
            
New=sign_in()  
is_Login==True
def search():
        while is_Login ==True:
            print(f"1.Categeories \n2.Log Out")
            choice=input("Enter (number like if Product Search then 1):").strip().lower()
            if choice== "1":
                print(f"1.Electronic \n2.Mobile \n3.Fashon \n4.Book")
                select=input("Select the Product Categeories:").strip().lower().capitalize()
                if select in products:
                    for item in products[select]:
                        print(f"ID: {item['id']}   -- Name: {item['name']}   -- Price: ₹ {item['price']} ")
                    selected_names= input("Select Products:").strip().lower().capitalize()
                    for item in products[select]:
                        if selected_names== item["name"]:
                            quantity = int(input("Enter Quantity:"))
                            selected_products=[item,quantity]
                            print("Product Selected Successfully")
                            print(f"Select - 1.Buy \n2.Add to cart ")
                            choose=input("Choose Here:")
                            if choose=="1":
                                print("Proceeding to Buy Now......")
                                total=item["price"]*quantity
                                GST=total*18/100
                                Delivery =round(100*quantity//5,2)
                                final_amount= total +GST+Delivery
                                print(f"Amount: ₹ {total} \nGST (18%): ₹ {GST} \nDelivery Charges: ₹ {Delivery} \nTotal Amount: ₹ {final_amount}")
                                print("="*50)
                                print(f"{'Bill Summery':^50}")
                                print("="*50)
                                print(f"Product: {item['name']} \nPrice: ₹ {item['price']} \nQuantity: {quantity} \nGST (18%): ₹ {GST} \nDelivery Charges: ₹ {Delivery}")
                                print("="*50)
                                print("Total Amount: ₹", final_amount)
                                print("="*50)
                                print("Select Payment Method: 1.UPI   2.Cash On Delivery   3.Wallet  ")
                                payment=input("My choice:")
                                if payment=="1":
                                    print("Payment done by UPI Successfully!!!")
                                elif payment=="2":
                                    print("Cash on Delivery..")
                                elif payment=="3":
                                    if final_amount<=wallet:
                                        print("Payment done by Wallet Successfully!!")
                                        if address in Address:
                                         print("Delivery in 3 days!!")
                                        else:
                                            print("Delivery in 8 days!!")
                                    else:
                                        print("Insufficient Wallent Balance!!")
                            
                            elif choose=="2":
                                print("Successfully Added To Cart...")

                        
                        
            elif choice=="2":
                print("Logged Out Successfully!!")
                is_Login==False
                break
                        
search()




 

        



    
    



