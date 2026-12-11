import gc

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        cars = [(position[i], speed[i]) for i in range(n)]
        cars = sorted(cars, reverse=True)
        times = [(target - cars[i][0]) / cars[i][1] for i in range(n)]
        fleet = []  # stack
        del cars
        gc.collect()

        for time in times:
            if not fleet: 
                fleet.append(time)
                continue
            if time <= fleet[len(fleet) - 1]:
                continue
            fleet.append(time)
        
        return (len(fleet))
