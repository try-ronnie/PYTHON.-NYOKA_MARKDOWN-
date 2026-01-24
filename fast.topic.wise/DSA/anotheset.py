# ceating a set class

class Myset:
    def __init__(self , list = None): # initializing the memory
        self.dict = {} # we use a dict since it does not take in duplicates 
        if list is None and isinstance(list, list):
            for item in list:
                self.dict[item] = len(self.dict) #as the dict increases so does the length offering a better solution than indexing using sel.count
                # this is just another method of indexing my work
                # but this will be redone when i delete a value and add one to it to

    # methods
        # 1. what the current memory contains
        # 2. adding to memory 
        #3. memory
        #4. str method .... (Human readable)
    def __str__(self):
        set.list = []
        for key in self.dict:
            set.list.append(key)
        return f'My set has the following keys {{{','.join(set.list)}}}'
    #always remeber that __str__ always expects one str object being returned
    # and that it replaces print with this function 

    def add(self , value):
        if isinstance(value, int):
            if value in self.dict:
                return "VALUE IS ALREADY IN DICT"
            else:
                self.count += 1 
                self.dict[value] = self.count
        return self.dict # always remember to return the updated dict after the code 
    
    def delete(self,value):
        if value in self.dict:
            del self.dict[value]
            #but remember since we decided to make it indexed it is good that we check recheck the pattern
            new_count = 0 # we cant use self.count since it will mix us up .... its better just renaming the digits from scratch everytime the delete function is runs
            for item in self.dict:
                self.dict[item] = new_count
                new_count += 1
            self.count = new_count # remember to updated the self.count to the new existing number of values inside our dict
            return self.dict # always return  the updated dict after manipulation
    def has(self , value ):
        value in self.dict # this returns true or false 

    
        