import re

text = 'Amit is an amazing and active student'
print(re.findall(r'\bA\w*', text))

sentence = 'Python is very intresting'
print(re.sub(r'\s+', '-' , sentence))

text = 'Python Programming'
vowels = re.findall(r'[aeiouAEIOU]', text)
print('Vowel count :', len(vowels))
