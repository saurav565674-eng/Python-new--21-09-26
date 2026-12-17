import numpy as np
import matplotlib.pyplot as plt

student =np.array(["charu","bharat","sagar","ali","rohan"])

marks=np.array([
    [12,56,32,78],
    [92,96,72,28],
    [52,36,92,58],
    [62,86,12,88],
    [90,23,82,45],
])

subjects=["python","ADBMS","NT","DSA"]

#calculate sub wise avg
sub_avg=marks.mean(axis=0)
#calculate student wise avg
std_avg=marks.mean(axis=1)

print("subject wise marks :",sub_avg)
print("student wise marks :",std_avg)

plt.plot(subjects,sub_avg,
         color="blue",marker="*",linestyle="-",linewidth=2,markersize=8)

plt.title("subject wise average")
plt.xlabel("subject")
plt.ylabel("average marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()


#Bar chart
plt.bar(student,std_avg,color=["blue","green","yellow","red","orange"])
plt.title("subject wise average")
plt.xlabel("subject")
plt.ylabel("average marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()

plt.plot(subjects,marks[0],marker="o",label="charu")
plt.plot(subjects,marks[1],marker="s",label="bharat")
plt.plot(subjects,marks[2],marker="^",label="sagar")
plt.plot(subjects,marks[3],marker="d",label="ali")
plt.plot(subjects,marks[0],marker="*",label="rohan")


plt.title("subject wise student performane")
plt.xlabel("subject")
plt.ylabel("marks")
plt.legend()
plt.ylim(0,100)
plt.grid(True)
plt.show()

plt.scatter(
    sub_avg,
    sub_avg[:5],
    color="orange",
    s=100
)
plt.title("scatter plot demonstration")
plt.xlabel("subject average")
plt.ylabel("student average")
plt.grid(True)
plt.show()

study_hrs=np.array([1,2,3,5,7,6,4])
stud_marks=np.array([23,12,54,32,78,34,79])
plt.scatter(study_hrs,stud_marks,color="green")
plt.title("study hpurs vs marks")
plt.xlabel("study hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

all_marks=marks.flatten()
plt.hist(all_marks,
         bins=5,
         color="skyblue",
         edgecolor="black"
         )
plt.title("Distribution of Student marks")
plt.xlabel("marks")
plt.ylabel("Frequency")
plt.show()

