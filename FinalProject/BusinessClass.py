from Seats import Seats


class BusinessClass(Seats):
     d=0
     x=0
     def __init__(self, seat_class, name, disabled_seat):
          super().__init__(name, disabled_seat)
          self.seat_class = seat_class
          BusinessClass.d = 0
          BusinessClass.x = 1
          self.count = 0
          self.extra = 0
          rows, cols = (3,5)
          self.businessList = [["empty" for i in range(cols)] for j in range(rows)]

     def add_new(self, name, disabled_seat):
            """Adding seats"""
            if(disabled_seat == 'no' and self.count != 10):
                for i in self.businessList:
                    if(BusinessClass.d == 5):
                        BusinessClass.x+=1
                        BusinessClass.d = 0
                    if(BusinessClass.x != 0 and BusinessClass.d < 5):
                        self.businessList[BusinessClass.x][BusinessClass.d] = name
                        self.count+=1
                        BusinessClass.d += 1
                        break
            else:
                    if(self.extra < 5):
                        c = 0
                        self.businessList[c][self.extra] = name
                        print(self.businessList)
                        self.extra += 1
                    else:
                        print("Business Class is full. Sorry")
     
     def remove_replace(self, name):
         """Removing seats"""
         for i, rows in enumerate(self.businessList):
                if name in rows:
                    j = rows.index(name)
                    self.businessList[i][j] = "empty"
                    

     def totalSeats(self):
        """Getting total seats filled"""
        totalFull = 15
        totalEmpty = sum(row.count('empty') for row in self.businessList)
        totalSeat = totalFull - totalEmpty
        return totalSeat

     def totalEmp(self):
        """Getting total empty seats"""
        totalEmpty = sum(row.count('empty') for row in self.businessList)
        return totalEmpty
     
     def print_list(self):
        for rows1 in self.businessList:
            print(rows1)