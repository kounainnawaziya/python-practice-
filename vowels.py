text=input("enter a string:")
vowels="aeiouAEIOU"
v_count=0
c_count=0
for char in text:
 if char.isalpha():
    if char in vowels:
     v_count+=1
    else:
     c_count+=1
print("number of vowels:",v_count)
print("number of consonents:",c_count)  
