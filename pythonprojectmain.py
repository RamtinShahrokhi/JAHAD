import tkinter as tk
import numpy as np
from tkinter import messagebox
import random as rn
import csv
from matplotlib import pyplot as plt
import pandas as pd
import os
class Student_page:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = self.entry_name.get()

        try:
            weight = float(self.entry_weight.get())
            height = float(self.entry_height.get())
        except:
            messagebox.showerror("khata","ghad va vazn baiad float ya intiger vared shavand")
            return
        student = {"name": name,
            "height": height,
            "weight": weight}
        self.students.append(student)

        self.entry_weight.delete(0, tk.END)
        self.entry_name.delete(0, tk.END)

        self.entry_height.delete(0, tk.END)

        messagebox.showinfo("Doorood","danesh amooz add shod")

    def average_height(self):
        if len(self.students) == 0:
            messagebox.showerror("khata","danesh amoozi peida nashod")
            return
        else:
            em_list = []
            for student in self.students:
                em_list.append(student["height"])
            height_average = sum(em_list)/len(self.students)
            messagebox.showinfo("motevaset ghad",height_average)

    def max_weight(self):
        if len(self.students) == 0:
            messagebox.showerror("khata","talash mojadad kon danesh amozi peida nashod")
            return
        else:
            maximum = self.students[0]["weight"]
            for student in self.students:
                if student["weight"] > maximum:
                    maximum = student["weight"]
            messagebox.showinfo("bishtarin vazn",maximum)
            return maximum

    def maximum_weight(self):
        if len(self.students) == 0:
            messagebox.showerror("khata","talash mojadad kon danesh amozi peida nashod")
            return
        else:
            maximum = self.students[0]["weight"]
            for student in self.students:
                if student["weight"] > maximum:
                    maximum = student["weight"]
            return maximum

    def max_height(self):
        if len(self.students) == 0:
            messagebox.showerror("khata", "danesh amoozi peida nashod")
            return
        else:
            maximum_hei = self.students[0]["height"]
            for student in self.students:
                if student["height"] > maximum_hei:
                    maximum_hei = student["height"]
            messagebox.showinfo("boland tarin ghad", maximum_hei)

    def maximum_height(self):
        if len(self.students) == 0:
            messagebox.showerror("khata", "danesh amoozi peida nashod")
            return
        else:
            maximum_hei = self.students[0]["height"]
            for student in self.students:
                if student["height"] > maximum_hei:
                    maximum_hei = student["height"]
            return maximum_hei


    def statistics(self):
        if len(self.students) == 0:
            messagebox.showerror("khata","danesh amoozi peida nashod")
            return
        min_height = self.students[0]["height"]
        min_weight = self.students[0]["weight"]

        for student in self.students:
            if student["height"] < min_height:
                min_height = student["height"]
            if student["weight"] < min_weight:
                min_weight = student["weight"]
        total_weight = 0
        for student in self.students:
            total_weight += student["weight"]
        mean_weight = total_weight / len(self.students)

        total_height = np.array([student['height'] for student in self.students])
        mean_height = np.mean(total_height)

        result = (f"max height: {self.maximum_height()}\n"
            f"min height: {min_height}\n"
            f"average height: {mean_height}\n"
            f"max weight: {self.maximum_weight()}\n"
            f"min weight: {min_weight}\n"
            f"average weight: {mean_weight}")

        messagebox.showinfo("statistics", result)



    def show_students(self):
        if len(self.students) == 0:
            messagebox.showerror("khata","danesh amoozi peida nashod")
            return
        else:
            result = str()
            for student in self.students:
                result += "Name: " + student["name"] + "\n"
                result += "Height:" + str(student["height"]) + "\n"
                result += "Weight:" + str(student["weight"]) + "\n"
                result += "**************\n"

            messagebox.showinfo("List danesh amoozan",result)


    def save_to_file(self):
        if len(self.students) == 0:
            messagebox.showerror(
                "khata",
                "danesh amoozi peida nashod"
            )
            return

        try:
            with open("main_project.csv","w",newline="") as csvfile:
                field = ["name", "height", "weight"]

                writer = csv.DictWriter(csvfile,fieldnames=field)
                writer.writeheader()

                for student in self.students:
                    writer.writerow(student)

            messagebox.showinfo("movafaghiat amiz bood 😍","Danesh amooz save shod")
        except :
            messagebox.showerror("khata")
    def bmi_calculate(self):
        name = self.entry_name.get()

        try:
            weight = float(self.entry_weight.get())
            height = float(self.entry_height.get())
            if weight<=0 or height <=0:
                messagebox.showerror("Khata", "ghad ya vazn baiad bishtar az 0 bashad")
                return
        except :
            messagebox.showerror("Khata","ghad va vazn baiad int ya float bashad")
            return

        bmi = weight / (height * height)
        result = f"Name: {name} "+ "\n""BMI: " + str(bmi)

        messagebox.showinfo("BMI",result)
    def numpy_analysis(self):
        if len(self.students) == 0:
            messagebox.showerror("khata","danesh amoozi peida nashod")
            return

        heights = np.array([student["height"] for student in self.students])
        weights = np.array([student["weight"] for student in self.students])

        bmi_list = weights / (heights ** 2)

        tallest_index = np.argmax(heights)
        heaviest_index = np.argmax(weights)

        result = ("Mean height: " + str(np.mean(heights)) + "\n"
            "Mean weight: " + str(np.mean(weights)) + "\n"
            "Height std: " + str(np.std(heights)) + "\n"
            "Weight std: " + str(np.std(weights)) + "\n"
            "Mean BMI: " + str(np.mean(bmi_list)) + "\n")

        messagebox.showinfo("Numpy analys", result)
    def charts(self):
        if len(self.students) == 0:
            messagebox.showerror("Khata","danesh amoozi peida nashood")
            return
        else:
            char_names =np.array([student["name"] for student in self.students])
            char_heights=np.array([student["height"] for student in self.students])
            char_weights=np.array([student["weight"] for student in self.students])
            char_bmi =  char_weights / (char_heights ** 2)

            fig, ax = plt.subplots(2, 2, figsize=(10, 10))
            fig.subplots_adjust(hspace=0.5, wspace=0.4)

            ax[0,0].set_title("ghad danesh amozan")
            ax[0,0].set_xlabel("Name")
            ax[0,0].set_ylabel("Height")
            ax[0,0].bar(char_names, char_heights, color="blue", label="Height",width=0.4)
            ax[0,0].legend(loc="upper right")
            ax[0,1].bar(char_names, char_weights, color="red", label="Weight",width=0.4)
            ax[0,1].legend(loc="upper right")
            ax[0,1].set_title("vazn danesh amoozan")
            ax[0,1].set_xlabel("Name")
            ax[0,1].set_ylabel("Weight")
            ax[1,0].set_title("shakhes bmi")
            ax[1,0].set_xlabel("Name")
            ax[1,0].set_ylabel("BMI")
            ax[1,0].bar(char_names, char_bmi, color="green", label="Bmi",width=0.4)
            ax[1,0].legend(loc="upper right")
            char_labels = ["Total height", "Total weight", "Total Bmi"]
            char_values = np.array([np.sum(char_heights),np.sum(char_weights),np.sum(char_bmi)])

            ax[1,1].set_title("Shakhes koli")
            ax[1,1].set_xlabel("Titles")
            ax[1,1].set_ylabel("Values")
            ax[1,1].grid(True, linestyle="--", alpha=0.5)
            ax[1,1].scatter(char_labels,char_values, c=["orange","red","gray"])
            ax[1,1].plot(char_labels, char_values, c="black",alpha=0.3)
            plt.show()
    def pandas_an(self):
        if len(self.students) == 0:
            messagebox.showerror("khata", "danesh amoozi peida nashod")
            return
        else:
            df = pd.DataFrame(self.students)
            df["Bmi"]=df["height"]/(df["weight"]**2)

            messagebox.showinfo("Students", df.to_string(index=False,col_space=20))
    def deleting(self):
        self.del_root = tk.Tk()
        self.del_root.geometry("300x350")
        self.del_root.title("Deleting page")

        button_delete = tk.Button(self.del_root,text="Delete All",command=self.deleting_all).pack(pady=5)
    def deleting_all(self):
        if len(self.students) == 0:
            messagebox.showerror("Error","daneshamoozi baray hazf vojood nadarad")
            return
        else:
            answer= messagebox.askyesno("Deleting","Aya motmaen hastid hamei danesh amoozan ra pak konid? ")
            if answer == True:
                self.students.clear()
                messagebox.showinfo("Tamam","Hame pak shodand")
                self.del_root.destroy()

class Rooting(Student_page):
    def __init__(self):
        super().__init__()
        self.root = tk.Tk()
        self.root.title("Student page")
        self.root.geometry("450x560")
        self.root_name()
        self.root_height()
        self.root_weight()
        self.button()

        self.root.mainloop()

    def root_name(self):
        label_name = tk.Label(self.root,text="Name").pack()
        self.entry_name = tk.Entry(self.root)
        self.entry_name.pack()
    def root_height(self):
        label_height = tk.Label(self.root,text="Height").pack()
        self.entry_height = tk.Entry(self.root)
        self.entry_height.pack()
    def root_weight(self):
        label_weight = tk.Label(self.root,text="Weight").pack()
        self.entry_weight = tk.Entry(self.root)
        self.entry_weight.pack()
    def button(self):
        button_add = tk.Button(self.root,text="Add student",command=self.add_student).pack(pady=5)
        button_save = tk.Button(self.root,text="Save to file",command=self.save_to_file).pack(pady=5)

        button_average = tk.Button(self.root,text="average height",command=self.average_height).pack(pady=5)
        button_maximum = tk.Button(self.root,text="max weight",command=self.max_weight).pack(pady=5)
        button_max_height = tk.Button(self.root,text="Max height",command=self.max_height).pack(pady=5)

        button_statistics = tk.Button(self.root,text="Statistics",command=self.statistics).pack(pady=5)
        button_show_students = tk.Button(self.root,text="Show students",command=self.show_students).pack(pady=5)

        button_bmi = tk.Button(self.root,text="Bmi",command=self.bmi_calculate).pack(pady=5)

        button_numpy = tk.Button(self.root,text="numpy analysis",command=self.numpy_analysis).pack(pady=5)
        button_charts = tk.Button(self.root,text="Charts",command=self.charts).pack(pady=5)
        button_panda = tk.Button(self.root,text="Pandas analysis",command=self.pandas_an).pack(pady=5)
        button_delete = tk.Button(self.root,text="Delete",command=self.deleting).pack(pady=5)



app = Rooting()