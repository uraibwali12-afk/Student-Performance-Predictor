from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from tkinter import *
import pandas as pd

data={
    "Study_Hours":[8,6,5,4,2],
    "Attendance":[95,90,85,70,55],
    "Assignments":[10,9,8,6,3],
    "Sleep_Hours":[7,7,6,5,4],
    "Performance":["Excellent","Good","Good","Average","Poor"]
    }

df=pd.DataFrame(data)
print(df)

X=df[["Study_Hours","Attendance","Assignments","Sleep_Hours"]]
y=df["Performance"]

X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
    )

model=DecisionTreeClassifier()
model.fit(X_train,y_train)




def predict_performance():
    hours=float(entry_study_hours.get())
    attendance=float(entry_attendance.get())
    assignment=float(entry_assignments.get())
    sleep=float(entry_sleep_hours.get())
    predict_123=model.predict([[hours,attendance,assignment,sleep]])
    prediction_456=label_predictor.config(text=f"Performance: {predict_123}")
    y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)

    accuracy_789=label_accuracy.config(text=f"Accuracy: {accuracy}")



root=Tk()
root.geometry("450x450")
root.title("student performance")

label_title=Label(root,text="Student Performance Predictor")
label_title.pack()

label_study_hours=Label(root,text="Study_Hours")
label_study_hours.pack()
entry_study_hours=Entry(root)
entry_study_hours.pack()

label_attendance=Label(root,text="Attendance")
label_attendance.pack()
entry_attendance=Entry(root)
entry_attendance.pack()

label_assignments=Label(root,text="Assignments")
label_assignments.pack()
entry_assignments=Entry(root)
entry_assignments.pack()


label_sleep_hours=Label(root,text="Sleep_Hours")
label_sleep_hours.pack()
entry_sleep_hours=Entry(root)
entry_sleep_hours.pack()

btn_predict=Button(root,text="Prediction",bd=4,command=predict_performance)
btn_predict.pack(pady=20)

label_predictor=Label(root,text="")
label_predictor.pack()

label_accuracy=Label(root,text="")
label_accuracy.pack()

root.mainloop()



