import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from RF_Mushroom_Predictor import Prediction

class GUI:
    #initializes the instance of the GUI window
    def __init__(self):
        self.root = Tk()
        self.root.title("Mushroom Toxicity Classifier")
        subframe = ttk.Frame(self.root)
        subframe.grid(column=0, row=0, sticky = (N,W,E,S))
        ttk.Label(subframe, text = "Please Enter the Required Information to Utilize Our Model: ", font = ("Times New Roman", 20)).grid(column=0, row = 0, sticky = (W,E))
        #labels for user prompting
        tk.Label(subframe, text = "Cap Shape: ", font = ("Times New Roman", 20)).grid(column=0, row = 1, sticky = (W), padx=5)
        tk.Label(subframe, text = "Cap Surface: ", font = ("Times New Roman", 20)).grid(column=0, row = 2, sticky = (W), padx=5)
        tk.Label(subframe, text = "Cap Color: ", font = ("Times New Roman", 20)).grid(column=0, row = 3, sticky = (W), padx=5)
        tk.Label(subframe, text = "Odor: ", font = ("Times New Roman", 20)).grid(column=0, row = 4, sticky = (W), padx=5)
        tk.Label(subframe, text = "Habitat: ", font = ("Times New Roman", 20)).grid(column=0, row = 5, sticky = (W), padx=5)

        #drop down menus for user selection
        #drop down for cap choice
        self.cap_choice = StringVar()
        cap_options = ["Bell=b", "Conical=c", "Convex=x","Flat=f","Knobbed=k","Sunken=s"]
        cb = ttk.Combobox(subframe, textvariable = self.cap_choice, values = cap_options, font = ("Times New Roman", 20))
        cb.set("SELECT CAP SHAPE")
        cb.grid(column = 1, row = 1, sticky = ("nsew"),padx = 5, pady=5)
        #drop down for cap surface
        self.cap_surface = StringVar()
        surface_options = ["Fibrous=f", "Grooves=g", "Scaly=y", "Smooth=s"]
        cb1 = ttk.Combobox(subframe, textvariable = self.cap_surface, values = surface_options, font = ("Times New Roman", 20))
        cb1.set("SELECT CAP SURFACE")
        cb1.grid(column = 1, row = 2, sticky = ("nsew"),padx = 5, pady=5)
        #drop down for cap color
        self.cap_color = StringVar()
        color_options = ["brown=n","buff=b","cinnamon=c","gray=g","green=r", "pink=p","purple=u","red=e","white=w","yellow=y"]
        cb2 = ttk.Combobox(subframe, textvariable = self.cap_color, values = color_options, font = ("Times New Roman", 20))
        cb2.set("SELECT CAP COLOR")
        cb2.grid(column = 1, row = 3, sticky = ("nsew"),padx = 5, pady=5)
        #drop down for odor
        self.odor = StringVar()
        odor_options = ["almond=a","anise=l","creosote=c","fishy=y","foul=f", "musty=m","none=n","pungent=p","spicy=s"]
        cb3 = ttk.Combobox(subframe, textvariable = self.odor, values = odor_options, font = ("Times New Roman", 20))
        cb3.set("SELECT ODOR")
        cb3.grid(column = 1, row = 4, sticky = ("nsew"),padx = 5, pady=5)
        #drop down for habitat
        self.habitat = StringVar()
        habitat_options = ["grasses=g","leaves=l","meadows=m","paths=p", "urban=u","waste=w","woods=d"]
        cb4 = ttk.Combobox(subframe, textvariable = self.habitat, values = habitat_options, font = ("Times New Roman", 20))
        cb4.set("SELECT HABITAT")
        cb4.grid(column = 1, row = 5, sticky = ("nsew"),padx = 5, pady=5)
        #Button to run program
        ttk.Button(subframe, text = "Run Program", command = self.RunProgram).grid(column=1, row = 6, sticky = "nsew", padx = 5, pady=5)

        self.root.mainloop()

    def get_params(self):
        user_capshape = str(self.cap_choice.get()).split("=")[1]
        user_capsurface =  str(self.cap_surface.get()).split("=")[1]
        user_color =  str(self.cap_color.get()).split("=")[1]
        user_odor =  str(self.odor.get()).split("=")[1]
        user_habitat =  str(self.habitat.get()).split("=")[1]
        return user_capshape,user_capsurface,user_color,user_odor,user_habitat


    def RunProgram(self):
        a,b,c,d,e = self.get_params()
        model_prediction = Prediction(a,b,c,d,e)
        if (model_prediction == 'p'):
            messagebox.showinfo(title = "Prediction Result", message = "Based on your description, the model has predicted your mushroom to be poisonous!")
        else:
            messagebox.showinfo(title = "Prediction Result", message = "Based on your description, the model has predicted your mushroom to be edible!")

if __name__ == '__main__':
    GUI()