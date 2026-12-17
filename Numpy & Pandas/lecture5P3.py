import re
text ="my contact is 123456234"
result=re.findall(r'\d+',text)
print(result)

text1="python is powerful"
print(re.findall("python",text1))
print(re.findall("power",text1))

text2="aaa aa  a a a a a aaa a aaaaaaa a"
print(re.findall(r'a*',text2))
print(re.findall(r'a+',text2))
print(re.findall(r'a?',text2))

text3="Python123 Fava345 C++"
print(re.findall(r'[A-Z]',text3))
print(re.findall(r'[0-9]',text3))
print(re.findall(r'[A-Za-z]',text3))