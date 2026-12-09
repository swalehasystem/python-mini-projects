user_input=input("Enter Sentence or Paragraph:")

#Count Characters
count_characters=len(user_input)

#Count Letters
count_letters=0
for ch in user_input:
    if ch.isalpha(): #It checks whether a character is aplhabet or not 
        count_letters=count_letters+1

#Count Words
count_words=0
count_words=len(user_input.split()) #separate the sentence at spaces 

#Count Sentences
count_sentences=0
for ch in user_input:
    if(ch=="." or ch=="!" or ch=="?"):
        count_sentences=count_sentences+1

print("\n-----TEXT ANALYSIS-----")
print("Total Characters:",count_characters)
print("Total Letters:",count_letters)
print("Total Words:",count_words)
print("Total Sentences:",count_sentences)
