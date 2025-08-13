from Seats import Seats


class FirstClass(Seats):
     d = 0
     x = 0
     
     def __init__(self, seat_class, name, disabled_seat):
          Seats.__init__(self, name, disabled_seat)
          self.seat_class = seat_class
          FirstClass.d = 0
          FirstClass.x = 1
          self.count = 0
          self.extra = 0
          rows, cols = (3,2)
          self.firstList = [["empty" for i in range(cols)] for j in range(rows)]

     def add_new(self, name, disabled_seat):
            """Adding seats"""
            if(disabled_seat == 'no' and self.count != 4): #this makes sure that the first row is reserved for the disabled and isn't accessed by others unless there are no other seats
                for i in self.firstList:
                    if(FirstClass.d == 2):
                        FirstClass.x+=1
                        FirstClass.d = 0
                        #print(FirstClass.d)
                    if(FirstClass.x != 0 and FirstClass.d < 2):
                        self.firstList[FirstClass.x][FirstClass.d] = name
                        self.count+=1
                        FirstClass.d += 1
                        #print(self.firstList)
                        break
            else:
                    if(self.extra < 2):
                        c = 0
                        self.firstList[c][self.extra] = name
                        print(self.firstList)
                        self.extra += 1
                    else:
                        print("First Class is full. Sorry")
     
     def remove_replace(self, name):
         """Removing seats"""
         for i, rows in enumerate(self.firstList):
                if name in rows:
                    j = rows.index(name)
                    self.firstList[i][j] = "empty"
                    

     def totalSeats(self):
        """Getting total seats filled"""
        totalFull = 6
        totalEmpty = sum(row.count('empty') for row in self.firstList)
        totalSeat = totalFull - totalEmpty
        return totalSeat

     def totalEmp(self):
        """Getting total empty seats"""
        totalEmpty = sum(row.count('empty') for row in self.firstList)
        return totalEmpty
     
     def print_list(self):
        for rows1 in self.firstList:
            print(rows1)