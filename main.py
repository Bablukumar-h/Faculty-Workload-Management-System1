import pandas as pd, os
LIMIT = 16
FILE = "workload.csv"

if not os.path.exists(FILE):
    print(f"Error: {FILE} file not found!")
    exit()

df = pd.read_csv(FILE)

def summary():
    print("\n--- Workload Summary ---")
    for f, t in df.groupby("Faculty")["Hours"].sum().items():
        print(f"{f} : {t} hours - OVERLOADED by {t-16} hours" if t > 16 else f"{f} : {t} hours ({16-t} free)")

while True:
    print("\n1. Show Summary  2. Assign Subject  3. Find Faculty  4. Exit")
    ch = input("Choice: ")

    if ch == "1":
        summary()

    elif ch == "2":
        f = input("Faculty: ")
        s = input("Subject: ")
        try:
            h = int(input("Hours: "))
            if h <= 0: raise ValueError
        except:
            print("Hours must be a positive whole number.")
            continue
        total = df[df.Faculty == f]["Hours"].sum() + h
        if total > 16:
            print(f"Cannot assign: {f} would have {total} hours, exceeding the 16-hour limit.")
        else:
            df.loc[len(df)] = [f, s, h]
            df.to_csv(FILE, index=False)
            print(f"Assigned. {f} now has {total} hours." + (" (limit reached)." if total == 16 else ""))

    elif ch == "3":
        n = int(input("Hours needed: "))
        print(f"Faculty available for {n} hours:")
        for f, t in df.groupby("Faculty")["Hours"].sum().items():
            if 16 - t >= n:
                print(f"{f} - {16-t} hours free")

    elif ch == "4":
        break