# Task 1 — Data Parsing & Profile Cleaning

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students=[]

for s in raw_students:
 #Cleaning Student Data and converting to title case
 name=s["name"].strip().title()

 #Converting 'Roll' from a string to an integer
 roll=int(s["roll"])

 #Converting marks string to an integer
 marks=[]
 parts=s["marks_str"].split(",")
 for p in parts:
  marks.append(int(p.strip()))

 valid=True
 for w in name.split():
  if w.isalpha()==False:
   valid=False

 if valid:
  print(name,"✓ Valid name")
 else:
  print(name,"✗ Invalid name")

 print("================================")
 print("Student :",name)
 print("Roll No :",roll)
 print("Marks   :",marks)
 print("================================")

 cleaned_students.append({"name":name,"roll":roll,"marks":marks})

for s in cleaned_students:
 if s["roll"]==103:
  print(s["name"].upper())
  print(s["name"].lower())

  
# Task 2 — Marks Analysis Using Loops & Conditionals

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]
print("\nSubject wise grades:")

#Assigning grade based on Marks
for i in range(len(subjects)):
 m=marks[i]

 if m>=90:
  grade="A+"
 elif m>=80:
  grade="A"
 elif m>=70:
  grade="B"
 elif m>=60:
  grade="C"
 else:
  grade="F"

 print(subjects[i],":",m,"-",grade)

# Calculating total and average marks
total=0
for m in marks:
 total+=m

avg=round(total/len(marks),2)
print("\nTotal Marks:",total)
print("Average Marks:",avg)

# highest and lowest scoring subjects
high=marks[0]
low=marks[0]
high_sub=subjects[0]
low_sub=subjects[0]

for i in range(len(marks)):
 if marks[i]>high:
  high=marks[i]
  high_sub=subjects[i]
 if marks[i]<low:
  low=marks[i]
  low_sub=subjects[i]
print("\nHighest Scoring Subject:",high_sub,high)
print("Lowest Scoring Subject:",low_sub,low)

# while loop to add new subjects
count=0
while True:
 sub=input("\nEnter subject name: ")
 if sub.lower()=="done":
  break
 mark_input=input("Enter marks: ")

 try:
  mark=int(mark_input)
 except:
  print("Warning: Please enter valid marks")
  continue

 if mark<0 or mark>100:
  print("Warning: Please enter valid marks")
  continue

 subjects.append(sub)
 marks.append(mark)
 count+=1

# new average
total2=0
for m in marks:
 total2+=m
avg2=round(total2/len(marks),2)
print("\nNew subjects added:",count)
print("Updated average:",avg2)


# Task 3 - Class Performance Summary

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]
print("\nName              | Average | Status")
print("----------------------------------------")

pass_count=0
fail_count=0
top_name=""
top_avg=0
class_total=0

#Calculating average for each student
for student in class_data:
 name=student[0]
 marks=student[1]

 total=0
 for m in marks:
  total+=m

 avg=round(total/len(marks),2)
 
 #Checking for pass or fail
 if avg>=60:
  status="Pass"
  pass_count+=1
 else:
  status="Fail"
  fail_count+=1

 print(f"{name:<17} | {avg:>6}  | {status}")

 class_total+=avg

 #Finding topper
 if avg>top_avg:
  top_avg=avg
  top_name=name

class_avg=round(class_total/len(class_data),2)

print("\nNumber of students who passed:",pass_count)
print("Number of students who failed:",fail_count)
print("\nClass topper:",top_name,"-",top_avg)
print("Class average:",class_avg)


# Task 4 - String Manipulation Utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

#1: Stripping whitespace
clean_essay = essay.strip()
print("\nClean essay:")
print(clean_essay)

#2: Converting to Title Case
title_version = clean_essay.title()
print("\nTitle case:")
print(title_version)

#3 Countin the number of times 'Python' appears
count = clean_essay.count("python")
print("\nCount of 'python':",count)

#4: Replacing the word - Python
replaced = clean_essay.replace("python","Python 🐍")
print("\nReplaced text:")
print(replaced)

#5: Splitting into sentences
sentences = clean_essay.split(". ")
print("\nSentences list:")
print(sentences)

#6: Printing numbered sentences
print("\nNumbered sentences:")
i=1
for s in sentences:
 s=s.strip()
 if s.endswith(".")==False:
  s=s+"."
 print(i,".",s)
 i+=1