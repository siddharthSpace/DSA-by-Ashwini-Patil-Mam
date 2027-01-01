import re

text = 'I have 2 laptops and 3 mobile phones'
print(re.findall(r'\d+' , text))

email = 'student@gmail.com'
email_pattern = r'^[\w.-]+\.\w+$'

if re.match(email_pattern , email):
    print('Valid email')
else:
    print('Invalid email')

mobile = '9876543210'
mobile_pattern = r'^[6-9]\d{9}$'
print('Valid  mobile ' if re.match(mobile_pattern , mobile) else 'Invalid mobile')
