# isMember = false
# Are you a Blue Sky member? 
    # if yes
        # credentials
            #isMember true
    #if not 
        # break

#Check total price 
    #if member and (number_purchases + 1) % 10 == 0:
        #get a discount
    #if not member
        #show normal total price 

# Delivery options (delivery and pick up from store)
    #if isMember
        #faster delivery
    #if not isMember
        #normal delivery 

def checkout():
    print("\nCheckout fc")
