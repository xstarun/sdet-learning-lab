

def optimized_checker(input_list):
 even_found = False


 for i in input_list :
     if i%2 ==0 :
       even_found = True
       break
 return even_found


input_list = [1,2,3,4,5,6]
optimized_checker(input_list)
result = optimized_checker(input_list)
print(input, result)