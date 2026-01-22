class Myset :
    def __init__(self , list = None): # emembe to use a 
        self.dict = {}
        self.count = 0  # this can be used to accounts fo howmany items ae in the dict .... and
        # duing initialization it stats as zero inorder for the correct indexing
        if list is None and  isinstance(list , list): # this enofrces the incoming input value to be a list ..... 
            for item in list:
                self.dict[item] = self.count
                self.count +=1 
    # method to check if the dict contains a certain value
    def has (self , value):
        return value in self.dict
    # we use in and not of tbe normal way of looking for a vaue in a dict
    # return self.dict[value] since if it lacks it returns none and may cause a system crash
    #   
    def add (self , value):
        if value in self.dict:
            return f"{value} is already existing in memory"
        else:
            self.count += 1
            self.dict[value] = self.count
    

    #remember that when it comes to deleteing indexed items on your ds .... you need to know what rules you have broken and design an algo to work it out for you >>>>
    # this is like when remboving a value key-value pair from a dict
    # if you created an indexed pair .... you will need to rearrange the index once more 
    def delete (self , value):
        # confirm if the passed value is in the dict first
        if value not in self.dict:
            return f"{value} is not in the dict"
        del self.dict[value]
        # Reassign indexes starting from 0
        # when it comes to dicts eassgning is easie than rearrnging
        new_index = 0
        for item in self.dict:
            self.dict[item] = new_index
            new_index += 1
        self.count = len(self.dict)  # Update count to match remaining items
        return self.dict  # this is to return the update value in the dict#
    
    # making a human readable format
    def __str__(self):
        set_list = []
        for keys , value in self.dict.items():
            set_list.append(str(keys))
        return f'My set {{{",".join(set_list)}}}'
    
    # so the str 
    