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

text4="1 like python and java"
pattern=r"python|java|1"
print(re.findall(pattern,text4))

text5='2024-12-16'
pattern =r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern,text5)

if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))

    