import datetime

while True:
    print("\n1.Add Expense  2.View Expenses  3.Exit")
    ch=input("Choice: ")

    if ch=="1":
        amt=input("Amount: ")
        note=input("Note: ")
        with open("expenses.txt","a") as f:
            f.write(f"{datetime.date.today()} | {amt} | {note}\n")
        print("Saved.")

    elif ch=="2":
        try:
            with open("expenses.txt") as f:
                print(f.read())
        except:
            print("No expenses yet.")

    else:
        break
