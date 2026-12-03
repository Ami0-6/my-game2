#  question1
name=input("enter your name")
age=int(input("enter your age"))
height=int(input("enter your height"))
print(f"your name is {name} you are {age} year's old and your height is {height}")

#   question2
number1=int(input("enter a number"))
number2=int(input("enter another number"))
sum=number1+number2
print(sum)

#   question3
number=int(input("enter a number"))
if number%2==0:
     print(f"{number} even")
else:
     print(f"{number} odd")

#   question4
user_name="admin"
password="1234"
while True:
    user_name1=input("enter your username")
    user_password=(input("enter the password"))
    if user_name1==user_name and user_password==password:
        print("your credentials are valid you have sucessfully logged in")
        break
    else:
        print("your credentials are invalid try again")

#   question5
for i in range(10,0,-1):
    print(i)
    if i==5:
        continue

#  question6
foods=["pizza","burger","pizza","sushi"]
unique_food=[]
for food in foods:
    if food not in unique_food:
        unique_food.append(food)
        print(unique_food)

#  question7
numbers=[1,2,3,4,5]
squared_number=[]
for n in numbers:
     squared_number.append(n**2)
print(squared_number)

#  question8
students={"name":"alex","age":20,"grade":"A"}
students.update({"grade":"A+"})
students.update({"city":"newyork"})
print(students)

#  question9
capitals={"india":"delhi","USA":"washington","japan":"tokyo"}
user_country=input("enter a country name ")
if user_country in capitals:
     print(capitals.get("user_name"))
else:
     print("not found")

# question10
animals={"wild animal":"tiger","pet animal":"cat","venomous animal":"inland taipan"}
print(animals.keys())
print(animals.values())
print(animals.items())

#  question11
sentence=input("enter any sentence you like")
s=sentence.split()
sd={}
for word in s:
    if word not in sd:
        sd[word]=1
    else:
        sd[word]=sd[word]+1
print(sd)

#   question 12
numbers=[4,1,8,3]
second_largest=0
largest=0
for n in numbers:
    if(n>largest):
        second_largest=largest
        largest=n
    elif(n>second_largest and n!=largest):
        second_largest=n
print(second_largest)

#  question 13
original_list=[1,2,3,4,5,6,7,8]
even_list=[]
for num in original_list:
    if(num%2==0):
        even_list.append(num)
print(even_list)

# question 14
number=[42,56,89,5,23,10]
smallest_number=0
largest=0
for n in number:
    if(n>largest):
        smallest_number=largest
        largest=n
    elif(n<smallest_number):
         smallest_number=n
print(smallest_number)

# question 15
fruits=["apple","banana","apple","orange","banana","grape"]
new_list=[]
for fruit in fruits:
    if fruit not in new_list:
        new_list.append(fruit)
print(new_list)

#  question 16
str1=input("enter a string")
str2=input("enter another string")
str3=input("enter the substring")
result=str1+str2
if str3 in result:
    print("substing found")
else:
    print("substring not found")

# #  question 17
list1=[]
list2=[]
even=[]
odd=[]
n1=int(input("enter the first set number"))
n2=int(input("enter the 2nd set number"))
for i in range(1,n1+1):
     term1=int(input(f"enter the number {i}"))
     list1.append(term1)
for i in range(1,n2+1):
     term2=int(input(f"enter the number {i}"))
     list2.append(term2)
merged=list1+list2
for n in merged:
     if n%2==0:
         even.append(n)
     else:
         odd.append(n)
even.sort()
odd.sort()
final=even+odd
print(final)

#  question 18
def valid(mobile):
     number=[7,8,9]
     if len(mobile)!=10:
       return False
     if int(mobile[0]) in number:
        return True
n=input("enter the mobile number")
if valid(n):
   print("valid mobile number")
else:
   print("invalid mobile number")


# question 18
def summarize_scores(subject_name,passing_thereshold=50,*indiviual_score,**bonus_penalty_points):
    index=0
    scores=list(indiviual_score)
    while index<len(scores):
        adjustment_key=f"index_{index}"
        if adjustment_key in bonus_penalty_points:
            scores[index]+=bonus_penalty_points[adjustment_key]
        index+=1
        if len(scores)>0:
            average=sum(scores)//len(scores)
    passing_count=0
    for score in scores:
        if score>=passing_thereshold:
            passing_count+=1
    summary={"subject":subject_name,"passing_count":passing_count,"class_average":average}
    return summary
print(summarize_scores("physics",50,12,33,41,34,index_0=2,index_3=1))
# the custom data filter
def filter_scores(*student_score,**optional_filters):
    new_score=list(student_score)
    min_limit=optional_filters.get("min_limit")
    max_limit=optional_filters.get("max_limit")
    min_filter=[]
    max_filter=[]
    for score in new_score:
        if min_limit is not None and score<min_limit:
           min_filter.append(score)
        if max_limit is not None and score>max_limit:
                    max_filter.append(score)
    return min_filter,max_filter
print(filter_scores(45,66,78,23,89,115,400,405,max_limit=345,min_limit=90))
# iterables
number=[1,2,3]
digit=(5,6,7)
sample={"a":1,"b":2,"c":3}
sets={1,2,3}
for num in number:
    print(num,end=" ")
for digi in digit:
    print(digi,end="-")
for key,value in sample.items():             #if only want key can use keys() meathod or for both can use items() meathod
    print(f"{key}={value}")
for value in sample.values():
    print(value)
# for s in reversed(sets):  #shows error message cause set can't be reversed
    # print(s)
for s in sets:
    print(s)
# membership operator
letter=input("enter the letter")
substing=input("enter the substring")
if substing in letter:
    print("substring found")
else:
    print("substring not found")
# list comperhensions 
doubles=[]
for x in doubles:
    doubles.append(x*2)
print(doubles)
#list=[expression for value in iterable if condition]
print(doubles:=[x*2 for x in range(1,21)])                       # walrus operator assings and returs and the same time could avoid repetation of lines
print(triples:=[y*3 for y in range(1,11) if y>=3])
fruits=["apple","orange","banana","kiwi"]
fruits=[fruit.upper() for fruit in fruits]        #reassinging with uppercase letters
print(fruits)
fruits=[fruit.upper() for fruit in ["apple","banana","orange","kiwi"]]
print(fruits)
fruits_chara=[fruit[0] for fruit in fruits]
print(fruits_chara)
numbers=[1,-3,-5,6,3,-2]
positive_number=[num for num in numbers if num>=0]
negative_number=[num for num in numbers if num<0]
even_number=[num for num in numbers if num%2==0]
odd_number=[num for num in numbers if num%2!=0]
print(positive_number,negative_number,even_number,odd_number)
strings=["singapore","korea","dubai","nyc","og"]
formatted_strings=[string.upper()[::-1] for string in strings if len(string)>3]
print(formatted_strings)







        
            

        



    
      






    



        
