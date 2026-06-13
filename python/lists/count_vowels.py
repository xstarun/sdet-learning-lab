
def vowel_counter(word):
  vowels= ('a','e','i','o','u')
  vowels_in_word =[]
  vowel_count = 0
  for ch in word:
    if ch in  vowels:
      vowel_count= vowel_count+1
      vowels_in_word.append(ch)

  return(vowel_count,vowels_in_word) 
       
  




word='education'
vowel_counter(word)
print(word,vowel_counter(word))

word = 'pallindrome'
vowel_counter(word)
print(word,vowel_counter(word))

