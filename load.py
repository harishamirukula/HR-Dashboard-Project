import pandas as pd
from sqlalchemy import create_engine, text
import os

engine = create_engine("postgresql+psycopg2://postgres:password@localhost:5432/HRDashboard")

def load_data():

    print("Starting load process...")

    # -----------------------------------
    # READ Raw DATA
    # -----------------------------------                       
    df = pd.read_csv("HR-Dashboard-Project/employees.csv")

    # -----------------------------------
    # LOAD EMPLOYEES        
    df.to_sql(
        "employees",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )       
    print("Employees loaded.")

    # -----------------------------------
    # LOAD DEPARTMENTS      
    df = pd.read_csv("HR-Dashboard-Project/departments.csv")
    df.to_sql(
        "departments",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )   
    print("Departments loaded.")
#     # -----------------------------------
#     # LOAD LOCATIONS      
    df = pd.read_csv("HR-Dashboard-Project/locations.csv")
    df.to_sql(
        "locations",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )
    print("Locations loaded.")

#     # -----------------------------------
#     # LOAD Performance Reviews      
    df = pd.read_csv("HR-Dashboard-Project/performance_reviews.csv")    
    df.to_sql(
        "performance_reviews",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )
    print("Performance reviews loaded.")

#     # -----------------------------------
#     # LOAD Promotions      
    df = pd.read_csv("HR-Dashboard-Project/promotions.csv") 
    df.to_sql(
        "promotions",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )
    print("Promotions loaded.")

    # -----------------------------------
    # LOAD PTO Records    
    df = pd.read_csv("HR-Dashboard-Project/pto_records.csv")
    df.to_sql(
        "pto_records",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )
    print("PTO records loaded.")

#     # -----------------------------------
#     # LOAD Salary History      
    df = pd.read_csv("HR-Dashboard-Project/salary_history.csv")
    df.to_sql(
        "salary_history",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )
    print("Salary history loaded.")

    # -----------------------------------
    # LOAD terminations    
    df = pd.read_csv("HR-Dashboard-Project/terminations.csv")   
    df.to_sql(
        "terminations",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )
    print("Terminations loaded.")

    # -----------------------------------
    # LOAD Trasfers    
    df = pd.read_csv("HR-Dashboard-Project/transfers.csv")
    df.to_sql(
        "transfers",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )   
    print("Transfers loaded.")




if __name__ == "__main__":
    load_data()



