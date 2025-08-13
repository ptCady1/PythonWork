"""
* Name         : <Plane.py>
* Author       : <Paul Cady>
* Created      : <7/16/2024>
* Course       : CIS189
* IDE          : <Visual Studio Code with Python 3.12>
* Description  : <Creating a final project. It is adding and removing seats on a plane>
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""


from FirstClass import FirstClass
from BusinessClass import BusinessClass
from EconomyClass import EconomyClass
import tkinter

def profit_loss(totalFirst, totalBusiness, totalEconomy):
     """Counculating profit or loss with seats"""
     proftFirst = totalFirst * 7000
     proftBusiness = totalBusiness * 4000
     proftEconomy = totalEconomy * 500
     
     fuel = 400000
     crewCost = 50000
     cateringFirst = 90 * totalFirst
     cateringBusiness = 25 * totalBusiness
     cateringEconomy = 7 * totalEconomy

     expenses = fuel + crewCost + cateringFirst + cateringBusiness + cateringEconomy
     profit = proftFirst + proftBusiness + proftEconomy
     if(profit > expenses):
          difference = profit - expenses
          return "Our total profit for this flight is $" + str(difference)
     else:
          difference = expenses - profit
          return "Our total losses for this flight is $" + str(difference)



def add_seat(firstSeat):
    """Adding seats for first class"""
    name = input("please give your name: ")
    disabled_seat = input("Are you disabled and in need of a front seat and wheelchair? Yes or No ")
    firstSeat.add_new(name, disabled_seat)


def remove_seat(firstSeat):
    """Removing seats for first class"""
    name = input("please give your name: ")
    firstSeat.remove_replace(name)

def add_seat(businessSeat):
    """Adding seats for business class"""
    name = input("please give your name: ")
    disabled_seat = input("Are you disabled and in need of a front seat and wheelchair? Yes or No ")
    businessSeat.add_new(name, disabled_seat)


def remove_seat(businessSeat):
    """Removing seats for business class"""
    name = input("please give your name: ")
    businessSeat.remove_replace(name)

def add_seat(economySeat):
    """Adding seats for economy class"""
    name = input("please give your name: ")
    disabled_seat = input("Are you disabled and in need of a front seat and wheelchair? Yes or No ")
    economySeat.add_new(name, disabled_seat)


def remove_seat(economySeat):
    """Removing seats for economy class"""
    name = input("please give your name: ")
    economySeat.remove_replace(name)

m = tkinter.Tk()
m.title('Total seats and profit')
firstSeat = FirstClass("","","")
businessSeat = BusinessClass("","","")
economySeat = EconomyClass("","","")
answer = input("Would you like to have a seat on the plane or remove one? y or n ")
while(answer == 'y'):
    try: #Asking for the seat class and seeing if they want to add or remove a seat
        seat_class = int(input("What class? type 1 for first, type 2 for business,or type 3 for economy class? "))
        if(seat_class == 1):
            add_remove = input("add or remove a seat? a or r ")
            if(add_remove == 'a'):
                add_seat(firstSeat)
            elif(add_remove == 'r'):
                remove_seat(firstSeat)
        elif(seat_class == 2):
                add_remove = input("add or remove a seat? a or r ")
                if(add_remove == 'a'):
                    add_seat(businessSeat)
                elif(add_remove == 'r'):
                    remove_seat(businessSeat)
        elif(seat_class == 3):
                add_remove = input("add or remove a seat? a or r ")
                if(add_remove == 'a'):
                    add_seat(economySeat)
                elif(add_remove == 'r'):
                    remove_seat(economySeat)
        else:
             print("Invalid number. Please type 1, 2, or 3.")
    except ValueError:
         print("This is not a integer. Please type 1, 2, or 3")
    answer = input("Would you like to have another seat on the plane or remove one? y or n")

firstSeat.print_list()
economySeat.print_list()
businessSeat.print_list()

#total full and total empty seats for all classes
totalFirst = firstSeat.totalSeats()
emptyFirst = firstSeat.totalEmp()

totalBusiness = businessSeat.totalSeats()
emptyBusiness = businessSeat.totalEmp()

totalEconomy = economySeat.totalSeats()
emptyEconomy = economySeat.totalEmp()

first = tkinter.Label(m, text="Total filled seats for first class are " + str(totalFirst) + " with " + str(emptyFirst) + " empty.")
first.grid(row=0)
business = tkinter.Label(m, text="Total filled seats for business class are " + str(totalBusiness) + " with " + str(emptyBusiness) + " empty.")
business.grid(row=1)
economy = tkinter.Label(m, text="Total filled seats for economy class are " + str(totalEconomy) + " with " + str(emptyEconomy) + " empty.")
economy.grid(row=2)
money = tkinter.Label(m, text=profit_loss(totalFirst, totalBusiness, totalEconomy))
money.grid(row=3)
m.mainloop()
