products = { 
      "1": {"name": "T-shirt","price":500},
      "2": {"name": "Jeans","price":1000},
      "3": {"name": "Shoes","price":1500}      
}

cart = {}

while True:
    print("\n === Shopping cart===")
    print("1.'View products',\n 2.'Add to cart',\n 3.'View cart',\n 4.'checkout',\n 5. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        for key, product in products.items():
            print(key, product["name"],"- rs",product["price"])
            
    elif choice =="2":
        product_id = input("Enter product number:")
        
        if product_id in products:
            quantity = int(input("Enter quantity:"))
            cart[product_id]=cart.get(product_id,0)+quantity
            print("product added to cart!")
        else:
            print("Invalid choice!")
    
    elif choice=="3":
        if not cart:
            print("cart is empty!")
            
        else:
            total = 0
            for product_id, quantity in cart.items():
                product= products[product_id]
                cost = product["price"]*quantity
                total+=cost
                
                print(product["name"],"x",quantity,"= rs",cost)
                print("Total amount: rs",total)
                
    elif choice=="4":
        total =0
        for product_id,quantity in cart.items():
            total += products[product_id]["price"]*quantity
            
            print("Total amount: rs",total)
            print("Thank you for shopping!")
            
        
    elif choice=="5":
       print("Goodbye! visit again.")
       break
    else:
        print("Invalid choice!")
        
    
      