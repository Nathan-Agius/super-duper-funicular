import numpy as np
import sympy as sp
import os
import numbers as nums

sp.init_printing()

f = F = female = Female = "is_female"
m = M = male = Male = "is_male"

def crg(**kwargs):
    weight = 'false'
    age = 'false'
    scr = 'false'
    gender = 'false'

    kg_per_lb = 0.4535924
    
    if "kg" in kwargs:
        weight = kwargs["kg"]
    elif "k" in kwargs:
        weight = kwargs["k"]
    elif "lbs" in kwargs:
        weight = kwargs["lbs"] * kg_per_lb
    elif "lb" in kwargs:
        weight = kwargs["lb"] * kg_per_lb
    else:
        return "Please enter weight as kg, k, lbs, or lb"

    if "Age" in kwargs:
        age = kwargs["Age"]
    elif "age" in kwargs:
        age = kwargs["age"]
    elif "A" in kwargs:
        age = kwargs["A"]
    elif "a" in kwargs:
        age = kwargs["a"]
    else:
        return "Please enter age as Age, age, A, or a"

    if "SCr" in kwargs:
        scr = kwargs["SCr"]
    elif "Cr" in kwargs:
        scr = kwargs["Cr"]
    elif "scr" in kwargs:
        scr = kwargs["cr"]
    elif "cr" in kwargs:
        scr = kwargs["scr"]
    else:
        return "Please enter SCr as SCr, scr, Cr, or cr"

    if "Gender" in kwargs:
        gender = kwargs["Gender"]
    elif "gender" in kwargs:
        gender = kwargs["gender"]
    elif "Gend" in kwargs:
        gender = kwargs["Gend"]
    elif "gend" in kwargs:
        gender = kwargs["gend"]
    elif "G" in kwargs:
        gender = kwargs["G"]
    elif "g" in kwargs:
        gender = kwargs["g"]
    elif "Sex" in kwargs:
        gender = kwargs["Sex"]
    elif "sex" in kwargs:
        gender = kwargs["sex"]
    elif "S" in kwargs:
        gender = kwargs["S"]
    elif "s" in kwargs:
        gender = kwargs["s"]
    else:
        return "Please enter gender as Gender, gender, Gend, gend, G, g, Sex, sex, S, or s"

    if not (isinstance(weight,nums.Real) and isinstance(age,nums.Real) and isinstance(scr,nums.Real)):
        return "Please enter numbers for numeric values"

    if not (gender == "is_male" or gender == "is_female"):
        return "Valid symbols for gender: f, m, F, M, female, male, Female, and Male"

    return "CrCl = " + str(((140-age)*weight/(72*scr))*(0.85 if gender == "is_female" else 1)) + " mL/min"

CRG = crg
cockroftgault = crg
CockroftGault = crg
cge = crg
CGE = crg

os.system('clear')

print("Startup Succesful, Nathan's tools are available in this session.")
