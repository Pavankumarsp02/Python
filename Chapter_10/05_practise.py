# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats) 
# and get fare information of train running under Indian Railways. 
class Train():
    @staticmethod
    def avlseat():
        print("Available seats are 50")
    @staticmethod
    def fare():
        return 300
train1=Train()
train1.avlseat()
print(f"Fare: {train1.fare()}")