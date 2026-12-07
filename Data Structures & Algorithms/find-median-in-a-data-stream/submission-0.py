class MedianFinder:

    def __init__(self):
        self.arr = []


    def addNum(self, num: int) -> None:
        self.arr.append(num)
        self.arr = sorted(self.arr)

    def findMedian(self) -> float:

        length = len(self.arr)
        
        if(length == 0):
            return 0
        
        if(length % 2 == 0):


            first = self.arr[length//2 - 1]
            second = self.arr[length//2 ]

            return (first + second) / 2
        
        else:
            return self.arr[length//2 ]
        