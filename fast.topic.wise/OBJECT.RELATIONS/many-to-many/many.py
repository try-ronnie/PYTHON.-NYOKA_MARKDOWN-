
# initialize supplier with name and truck 
# supplier holds many instances of pedis


# ANCHOR - EXP
# supplier instance can hold many pedis
# can only have one location

class Supplier:
   all = []
   def __init__(self , name , truck):
      self.name = name
      self.truck = truck
      self._pedis = [] #many pedis 
      self._location = None #this is where each location instance is pasted onto our suppliers .
      Supplier.all.append(self) # appends to list that stores all instances 

   @property
   def pedis(self):
      return self._pedis
   @pedis.setter
   def pedis (self , value):
      if isinstance(value, Pedi):
         self._pedis.append(value)
      else:
         raise TypeError('value should be an instnace of pedi')
   @property
   def location(self):
      return self._location
   @location.setter
   def location (self , value):
      if isinstance(value , Location):
         self._location = value
      else:
         raise TypeError('value should be an instance of location')
   
   #1.returns all instances of suppliers
   @classmethod
   def get_all_suppliers(cls):
      return Supplier.all
   
   #2.this is where all the pedis for the respected supplier are given
   #normal method
   def get_all_pedis(self):
      pedis = [] # this is where all the pedis for the respected supplier are given
      for pedi in self.pedis:
         pedis.append(pedi)
      return pedis
   
   












# a pedi has one location and one supplier

class Pedi:
   all = []
   def __init__(self,name : str, gram:int):
      if name == str and gram == int:
         self.name = name 
         self.gram = gram
         self._location = None #one 
         self._supplier = None #one 
         Pedi.all.append(self)
   @property
   def location(self):
      return self._location
   @location.setter
   # this is the setter for our pedi .... for his location and the respective supplier .....
   # this is for our intermediary class 
   def location(self,value):
      if isinstance(value , Location):
         self._location = value
   @property
   def supplier(self):
      return self._supplier
   @supplier.setter
   def supplier (self, value):
      if isinstance (value , Supplier):
         self._supplier = value


# location has only one supplier
# but can have many pedis
class Location:
   all = []
   def __init__(self , address):
      self.address = address
      self._pedis = []
      self._supplier = None
      Location.all.append(self)

   @property
   def pedis (self):
      return self._pedis
   @pedis.setter
   def pedis (self , value):
      if isinstance(value , Pedi):
         self._pedis.append(value)

   @property
   def supplier (self):
      return self._supplier
   @supplier.setter
   def supplier (self , value):
      if isinstance(value , Supplier):
         self._supplier = value
      else:
         raise TypeError('value should be an instance of supplier')
      




l1 = Location('NYERI')
S1 = Supplier('RAS' , 'kbu 441b')
p1 = Pedi('FARMER' , 145 )
p2 = Pedi ('baydman' , 300)
p3 = Pedi ('dongo' , 700)


l1.pedis(p1)
l1.pedis(p2)
l1.pedis(p3)
S1.location = l1
S1.location
# first instance is one loation
# then supplier
#then pedi 