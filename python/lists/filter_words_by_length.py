

def filter_word_length(word_list):
    long_words =[]
    
    for word in word_list:
        if len(word) >4:
            long_words.append(word)
            
    print("long words with lenght greater than 4  are", long_words)  
    
    
    
word_list = ["tarun", "admin", "john", "qa"]

filter_word_length(word_list)