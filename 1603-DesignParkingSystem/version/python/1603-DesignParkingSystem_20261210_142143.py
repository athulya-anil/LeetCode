# Last updated: 10/12/2026, 14:21:43
1class ParkingSystem:
2
3    def __init__(self, big: int, medium: int, small: int):
4        self.big_count = big
5        self.medium_count = medium
6        self.small_count = small
7        
8    def addCar(self, carType: int) -> bool:
9        if carType == 1 and self.big_count > 0:
10            self.big_count -=1
11            return True 
12        elif carType == 2 and self.medium_count > 0:
13            self.medium_count -=1
14            return True 
15        elif carType == 3 and self.small_count > 0:
16            self.small_count -=1
17            return True    
18
19        return False     
20
21
22# Your ParkingSystem object will be instantiated and called as such:
23# obj = ParkingSystem(big, medium, small)
24# param_1 = obj.addCar(carType)