#HOTEL ROOM RESERVATION SYSTEM
rooms={
    501:{"type":"single","price":1500,"status":"Available"},
    502:{"type":"Double","price":1700,"status":"Available"},
    503:{"type":"Twin" ,"price":1900,"status":"Not Available"},
    504:{"type":"Triple","price":2000,"status":"Available"},
    505:{"type":"suite","price":2200,"status":"Available"},
    506:{"type":"Deluxe","price":3000,"status":"Not Available"}
}
customers=[]
bookings=[]
food_orders=[]
services=[]
#1.display rooms
def display_rooms():
    print("\nHOTEL ROOM DETAILS")
    for room,details in rooms.items():
        print("Room Number:",room)
        print("Room Type:",details["type"])
        print("room price:",details["price"])
        print("room status:",details["status"])
#2.display rooms
def available_rooms():
    print("\nAVAILABLE ROOMS")
    for room,details in rooms.items():
        if details["status"]=="Available":
            print(room,details)
        else:
            print("Not Available")
#3.CUSTOMER REGISTRATION
def register_customer():
    name=input("Enter customer name:")
    phone=input("Enter phone number:")
    age=int(input("Enter age: "))
    id_proof=input("Enter ID proof type:")
    id_number=input("Enter ID number:")
    for customer in customers:
            if customer["phone"]==phone:
               print("customer already registered!")
               return
    customers.append({
        "name":name,
        "phone":phone,
        "age":age,
        "id_proof":id_proof,
        "id_number":id_number
    })
    print("Registration successful!")
#4.ROOM BOOKING
def book_room():
    name=input("Enter customer name:")
    phone=input("Enter phone number:")
    age=int(input("Ënter age:"))
    id_proof=input("Enter ID proof type:")
    id_number=input("Ënter ID proof number")
    room=int(input("Enter room number:"))
    if room not in rooms:
        print("Invalid room number!")
        return
    if rooms[room]["status"]=="Booked":
        print("Room is already booked!")
        return
    guests=int(input("Enter number of guests:"))
    check_in=input("Enter check-in date (DD-MM-YYYY):")
    check_out=input("Enter check-out date (DD-MM-YYYY):")
    days=int(input("Ënter number of days:"))
    if guests<=0 or days<=0:
         print("Invalid guests or days!")
         return
    price=rooms[room]["price"]
    total=price*days
    if days>=5:
        discount=total*5/100
        total=total-discount
        print("5% discount applied!")
        print("\nBOOKING SUMMARY")
    print("Customer",name)
    print("Age",age)
    print("ID proof:",id_number)
    print("ID Number:",id_number)
    print("Room:",room)
    print("Check-in:",check_in)
    print("check-out:",check_out)
    print("Total Amount:",total)
    confirm=input("confirm booking?yes/no:").lower()
    if confirm=="yes":
         rooms[room]["status"]="Booked"
         bookings.append({
            "name": name,
            "phone": phone,
            "room": room,
            "guests": guests,
            "check_in": check_in,
            "check_out": check_out,
            "days": days,
            "amount": total,
            "food_amount": 0,
            "service_amount": 0,
            "status": "Booked"
        })
         print("Booking successful!")
         print("Your booking ID:", len(bookings) + 1000)

    else:
        print("Booking cancelled!")
#5.CANCEL BOOKING
def cancel_booking():
    room=int(input("Enter room number:"))
    for booking in bookings:
        if booking["room"]==room and booking["status"]=="Booked":
            booking["status"]="cancelled"
            rooms[room]["status"]="Available"
            print("Booking cancelled successfully!")
            return
    print("Booking cancelled successfully!")
#6.SEARCH ROOM
def search_room():
    room=int(input("Enter room number:"))
    if room in rooms:
        print("Room Details",rooms[room])
    else:
        print("Room not found!")
#7.FOOD ORDERING
def order_food():
    room=int(input("Enter room number:"))
    booking_found=None
    for booking in bookings:
        if booking["room"]==room and booking["status"]=="checked-in":
            booking_found=booking
            break
    if booking_found is None:
        print("No checked-in customer found!")
        return
    print("\nFood MENU")
    print("1.Breakfast-Rs.100")
    print("2.Lunch-Rs.200")
    print("3.Dinner-Rs.250")
    choice=int(input("select food:"))
    quantity=int(input("Enter qunatity:"))
    if quantity<=0:
        print("Invalid quantity")
        return
    if choice==1:
        amount=100*quantity
    elif choice==2:
        amount=200*quantity
    elif choice==3:
        amount=250*quantity
    else:
        print("Invalid choice!")
        return
    booking_found["food_amount"]+=amount
    food_orders.append({
        "room":room,
        "amount":amount
    })
    print("Food ordered successfully!")
    print("Food bill:",amount)
#8.ROOM SERVICE
def room_service():
    room=int(input("Enter room number:"))
    booking_found=None
    for booking in bookings:
        if booking["room"]==room and booking["status"]=="checked-in":
            booking_found=booking
    if booking_found is None:
        print("No checked-in customer found!")
        return
    print("\nRoom SERVICES")
    print("1.cleaning-rs.100")
    print("2.Laundry-rs.200")
    print("3.Extra Bed-rs.500")
    choice=int(input("select service:"))
    if choice==1:
        service="cleaning"
        amount=100
    elif choice==2:
        service="Laundry"
        amount=200
    elif choice==3:
        service="Extra Bed"
        amount=500
    else:
        print("Invalid service!")
        return
    booking_found["service_amount"]+=amount
    services.append({
        "room":room,
        "service":service,
        "amount":amount
    })
    print(Service,"requested successfully!")
#9.CHECK-IN
def customer_check_in():
    room=int(input("Enter room number:"))
    for booking in bookings:
        if booking["room"]==room and booking["status"]=="Booked":
            booking["status"]="checked-in"
            print("check-in successful!")
            return
    print("Booking not found!")
#10.CHECK-OUT
def customer_check_out():
    room=int(input("Enter room number:"))
    for booking in bookings:
        if booking["room"]==room and booking["status"]=="checked-in":
            booking["status"]="completed"
            rooms[room]["status"]="Available"
            print("check-out successful!")
            print("Thank you for staying with us!")
            return
        print("Customer is not checked-in!")
while True:
    print("\n=========HOTEL ROOM RESERVATION SYSTEM=====")
    print("1.Display Rooms")
    print("2.Available Rooms")
    print("3. Register Customer")
    print("4. Book Room")
    print("5. Cancel Booking")
    print("6. Search Room")
    print("7. Food Ordering")
    print("8. Room Service")
    print("9. Check-in")
    print("10. Check-out")
    choice=int(input("Enter yout choice:"))
    if choice == 1:
        display_rooms()
    elif choice == 2:
        available_rooms()
    elif choice == 3:
        register_customer()
    elif choice == 4:
        book_room()
    elif choice == 5:
        cancel_booking()
    elif choice == 6:
        search_room()
    elif choice == 7:
        order_food()
    elif choice == 8:
        room_service()
    elif choice == 9:
        customer_check_in()
    elif choice == 10:
        customer_check_out()
    elif choice==11:
        print("Thank you for visiting our hotel!")
        break
    else:
        print("Invalid choice!")
    
    
    
        
    
        
    
        
        

    
            
            
    
    
