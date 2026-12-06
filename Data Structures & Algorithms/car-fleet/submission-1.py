class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed = []
        fleets = 1
        for p, s in zip(position, speed):
            pos_speed.append([p, s])
        
        pos_speed.sort()
        n = len(pos_speed)
        time = (target - pos_speed[-1][0]) / pos_speed[-1][1]
        while pos_speed:
            car = pos_speed.pop()
            if car[0] + car[1] * time < target:
                time = (target - car[0]) / car[1]
                fleets += 1
            
        return fleets