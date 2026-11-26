vehicle=int(input("Enter vehicle type: "))
hours=int(input("Enter hours: "))
if(vehicle==2):
   parking_fee= hours*20
elif(vehicle==4):
      parking_fee= hours*50
else:
      parking_fee= hours*100
print("Vehicle type: ",vehicle)
print("Parking duration: ",hours,"hours")
print("Total parking Fee : ",parking_fee,"Rs")