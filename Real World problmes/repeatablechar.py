## Problem  AABCCCDDDDEEE
 ## Ask Most repeated character and its count
 
 
 
def string_counter(input):
     string_count =0;
    # Longest_char
     
     for i in input:
        if i in input:
         string_count = string_count+1
        
        return string_count    
        
 
 
 
input = "AABCCCDDDDEEE"
string_counter(input)
print("longest char in string is ",string_counter )

 

 