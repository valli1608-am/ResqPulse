import pandas as pd

def load_hospitals():
    hospitals = pd.read_csv("hospitals.csv")
    return hospitals