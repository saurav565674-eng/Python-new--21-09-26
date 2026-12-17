import re
text ="my contact is 123456234"
result=re.findall(r'\d+',text)
print(result)