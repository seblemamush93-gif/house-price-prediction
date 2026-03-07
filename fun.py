import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


student_name = "Alex"
student_age = 21
grades = [85, 92, 78, 90]

# Print information
# print(f"Student: {student_name}")
# print(f"Average grade: {sum(grades)/len(grades)}");
# print(f"subtract: {grades[0] - grades[1]}");
student= "sara";
grade=[89,90,78,84,94,76]
print(f"sara grade:{sum(grade)/len(grade)}");
# def calculate_grade(score):
#     su = ""
#     st = score%10
#     if st>5 and st<=100:
#         su = "+"
#     if score >90:
       
#        return "A"+su
#     elif score >88:
#          return "B"+su
#     elif score >70:
#          return "C"+su
#     elif score >60:
#          return "D"+su
    
#     elif score >50:
#          return "F"
#     else:
#          return "not found"
# test_score=[89,34,90,96,65,54];
# for s in test_score:
#     print(f"score{s}:{calculate_grade(s)}");
def calcgra(gade):
    si = ""
    st =gade%10
    if st>5 and st>=9:
         si = "+"
    if gade >90:
        return "A"+si
    elif gade >80:
        return "B"+si
    elif gade >70:
        return "C"+si
    elif gade >60:
        return "D"+si
    else:
        return "F"
test=[99,83,70,77,69,40];
for s in test:
        print(f"test{s}:{ calcgra(s)}");
arry1=np.array([1,2,3,4])
arry2=np.zeros((3,4))
arry3=np.random.rand(5)
# print(f"arry1:{arry1}")
# print(f"shape:{arry2.shape}");
# print(f"random:{arry3}");
arr1=np.array([1,2,3,4,5])
arr2=np.array([2,3,4,6,7])
print(f"arr1+arr2=:{arr1+arr2}");
print(f"arr1+arr2=:{arr1-arr2}");
print(f"arr1+arr2=:{arr1*arr2}");
print(f"arr1+arr2=:{arr1/arr2}");
print(f"dot=:{np.dot(arr1,arr2)}");
print(f"sum=:{np.add(arr1,arr2)}");
print(f"median=:{np.median(arr1)}");
data={
     'name':['alexa','sama','nik'],
     'grade':[89,78,90],
     'pass':[True,True,False]
}
df=pd.DataFrame(data)

print(df)
print(f"length:{len(df)}");
print(f"mean grade:{df['grade'].mean()}");
password=df[df['pass']==True]
print(password)
high=df[df['grade']>80]
print(high)
a=np.array([[2,2],
   [4,5]])
b=np.array([[4,7],
   [6,7]])

c=np.dot(a,b)
print(c)
