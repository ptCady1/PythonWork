from Seats import Seats


class EconomyClass(Seats):
     d=0
     x=0

     def __init__(self, seat_class, name, disabled_seat):
          super().__init__(name, disabled_seat)
          EconomyClass.d = 0
          EconomyClass.x = 1
          self.count = 0
          self.extra = 0
          self.seat_class = seat_class
          rows, cols = (3,5)
          self.economyList = [["empty" for i in range(cols)] for j in range(rows)]

     def add_new(self, name, disabled_seat):
            """Adding seats"""
            if(disabled_seat == 'no' and self.count != 10):
                for i in self.economyList:
                    if(EconomyClass.d == 5):
                        EconomyClass.x+=1
                        EconomyClass.d = 0
                    if(EconomyClass.x != 0 and EconomyClass.d < 5):
                        self.economyList[EconomyClass.x][EconomyClass.d] = name
                        self.count+=1
                        EconomyClass.d += 1
                        break
            else:
                    if(self.extra < 5):
                        c = 0
                        self.economyList[c][self.extra] = name
                        print(self.economyList)
                        self.extra += 1
                    else:
                        print("First Class is full. Sorry")
     
     def remove_replace(self, name):
         """Removing seats"""
         for i, rows in enumerate(self.economyList):
                if name in rows:
                    j = rows.index(name)
                    self.economyList[i][j] = "empty"
                    

     def totalSeats(self):
        """Getting total seats filled"""
        totalFull = 15
        totalEmpty = sum(row.count('empty') for row in self.economyList)
        totalSeat = totalFull - totalEmpty
        return totalSeat
        
     def totalEmp(self):
        """Getting total empty seats"""
        totalEmpty = sum(row.count('empty') for row in self.economyList)
        return totalEmpty
     
     def print_list(self):
        for rows1 in self.economyList:
            print(rows1)