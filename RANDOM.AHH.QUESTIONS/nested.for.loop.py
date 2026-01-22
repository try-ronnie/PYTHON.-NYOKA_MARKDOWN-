# if we wanted to return the first repeated number in alist using for loops only we would need to do nested ones
# in these loops understand that the inner loop has to be executed to complete a full loop


def repeated_num (list):
    for i in range (0 , len(list)):
        # this first loop iterates over the first number so
        # i = index value of the first number in the given list
        for j in range(i+1 , len(list)):
            # this now starts the second interation of the value just after i
            if list[i] == list[j]:
                return list[i]
    return None        


# so the first loop i short gets the first value so we can compare to the second>>>>
# and no variable is included since the value of the index of the number itereated upon is stored as i
# and the index of the second value iterated upon is stored as the second one as j


# for each value of i the inner loop runs from start to finish ...... 
# so first loop = pick i
# second loop = compare with it every number after i 
# its time complexity O(n²)


# to solve the problem of having to reloop 
# we use sets
#since it helps store non duplicate values so whena duplicate is found it adds it to the set as a unique balue
# now the set in this case will be used to store one case of the reptitive number

def set_sol(list):
    number_set = set()# set to store the duplicated values
    for i in list:
        if i in number_set:
            return i
        else:
            number_set.add(i)
    return None

def set_sol_range(list):
    numer_set = set()
    for i in range (0 , len(list)):
        if list[i] in numer_set:
            return list[i]
        else:
            numer_set.add(list[i])
    return None
