# WRITE YOUR SOLUTION HERE:
class SimpleDate :
    def __init__(self, day:int, month:int, year:int):
        self.day = day
        self.month = month
        self.year = year
    
    def __str__(self):
        return f"{self.day}.{self.month}.{self.year}"
    
    def __eq__(self, another):
        return self.day == another.day and self.month == another.month and self.year == another.year
    
    def __ne__(self, another):
        return self.day != another.day or self.month != another.month or self.year != another.year

    
    def __gt__(self, another):
        if self.year != another.year:
            return self.year > another.year
        elif self.month != another.month:
            return self.month > another.month
        elif self.day != another.day:
            return self.day > another.day
        else :
            return False
        
    def __lt__(self, another):
        if self.year != another.year:
            return self.year < another.year
        elif self.month != another.month:
            return self.month < another.month
        elif self.day != another.day:
            return self.day < another.day
        else :
            return False
        
    def __add__(self, another):
        day = self.day
        month = self.month
        year = self.year
        for i in range(another):
            day += 1
            if day == 31:
                month += 1
                day = 1
                if month == 13:
                    year += 1
                    month = 1
        return SimpleDate(day, month, year)

    def __sub__(self, another):
        difference = ((self.year - another.year) * 360) + ((self.month - another.month) * 30) + self.day - another.day
        if difference < 0:
            return difference * -1
        else:
            return difference

if __name__ == "__main__":
    d1 = SimpleDate(4, 10, 2020)
    d2 = SimpleDate(28, 12, 1985)

    d3 = d1 + 3
    d4 = d2 + 400

    print(d1)
    print(d2)
    print(d3)
    print(d4)