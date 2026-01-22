#Note - pop removes the last element in an array
# unshift - adds one or more elements in the beginning
# push adds to the end 
# shift removes from the beginning
class array:
    def __init__(self):
        self.dict = {}
        self.count = 0
    # we mimic creating an array when giving the values of the keys as indexes
    #methods
    def push(self , value):
        self.dict[self.count] = value
        self.count += 1
    def pop(self):
        if self.count == 0:
            return None
        self.count-= 1# we do this since indexes start from zero
        # then inorder to remove from the last index
        return self.dict.pop(self.count)
    def shift(self):
        if self.count == 0:
            return None
        # Get the first element
        value = self.dict[0]
        # Remove it and shift all remaining elements back by one position
        del self.dict[0]
        for i in range(1, self.count):
            self.dict[i - 1] = self.dict[i]
        # Remove the last key and decrement count
        del self.dict[self.count - 1]
        self.count -= 1 
        return value
    def unshift():
        pass
a1 = array()
a1.push(1)
a1.push(2)
a1.push(3)
a1.push(4)
print(a1.pop())