class TimeMap:

    def __init__(self):
        self.tm = {} 

    def set(self, key: str, value: str, timestamp: int) -> None:
        temp = self.tm.get(key, []) 
        if not temp:
            self.tm[key] = [] 
        self.tm[key].append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        temp = self.tm.get(key, []) 
        if not temp: 
            return ""

        l, r = 0, len(temp) - 1

        # find largest value <= timestamp
        res = ""
        while l <= r:
            mid = l + (r - l)//2
            if temp[mid][0] <= timestamp:
                res = temp[mid][1]
                l = mid + 1 
            else:
                r = mid - 1 
        return res
