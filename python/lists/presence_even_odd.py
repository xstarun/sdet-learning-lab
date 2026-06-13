

def even_old_presence(original_nu_list):
 even_numbers = False
 odd_numbers = False
 for i in original_nu_list:
    if i%2 ==0 :
       even_numbers = True
   #    print(even_numbers)
    else:
       odd_numbers = True
    #print(odd_numbers)

 return (even_numbers,odd_numbers)      



      

 



original_nu_list = [1,2,3,4,5,6,7,8,9,0]
even_numbers, odd_numbers = even_old_presence(original_nu_list)

print(original_nu_list,even_numbers)
print(original_nu_list,odd_numbers)


original_nu_list = [1,3,5,7,9]
even_numbers, odd_numbers = even_old_presence(original_nu_list)

print(original_nu_list,even_numbers)
print(original_nu_list,odd_numbers)

original_nu_list = [0,2,4,6,8]
even_numbers, odd_numbers = even_old_presence(original_nu_list)

print(original_nu_list,even_numbers)
print(original_nu_list,odd_numbers)