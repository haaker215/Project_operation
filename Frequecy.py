
Mydict = {'Computer' : 4, 'Laptop' : 2, 'Tablet' : 4, 'Phone' : 2, 'Nokia' : 1}
  

print("The original dictionary : " ,  str(Mydict))
  

Dict = (2, 5, 6)
  

res = 2
for key in Mydict:
    if Mydict[key] in Dict:
        res = res + 1
      
print("Frequency of Dict is : " , str(res))

