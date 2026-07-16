from database import DataBase
from datetime import datetime

class PrLogger:
    def __init__(self):
        self.db = DataBase()

    def pr_data(self):
        exercise = input("Exercise: ")
        while True:
            try:
                weight = float(input("Weight Kg: "))
                break
            except ValueError:
                print("Invalid format")
        while True:
            try:
                reps = int(input("Repetitions: "))
                break
            except ValueError:
                print("Invalid format")
        while True:
            try: 
                date = input("date (DD-MM-YYYY): ")
                datetime.strptime(date, "%d-%m-%Y")
                break
            except ValueError:
                print("Invalid date, please use DD-MM-YYYY ")
        notes = input("Anything to note? ")
        return exercise, weight, reps, date, notes

    def add(self):
        exercise, weight, reps, date, notes = self.pr_data()
        self.db.add_pr(exercise, weight, reps, date, notes)
        print("PR added succesfully!")

    def view_prs(self):
        if self.db.is_empty():
            print("You dont have any prs")
        else:
            self.db.get_all_prs()


    def delete_pr(self):
        if self.db.is_empty():
            print("You dont have any prs")
        else:
            self.db.get_all_prs()
            while True:
                try:
                    pr_to_delete = int(input("Write the pr you would like to delete: "))
                    break
                except ValueError:
                    print("Invalid format")
            if self.db.pr_exists(pr_to_delete):
                self.db.delete(pr_to_delete)
                print("Pr deleted succesfully!")
            else:
                print("That pr doesnt exists")

    def edit_pr(self):
        if self.db.is_empty():
            print("You dont have any prs")
        else:
            self.db.get_all_prs()
            while True:
                try:
                    pr_to_edit = int(input("Write the pr you would like to edit: "))
                    break
                except ValueError:
                    print("Invalid format")
            if self.db.pr_exists(pr_to_edit):
                exercise, weight, reps, date, notes = self.pr_data()
                self.db.edit(pr_to_edit, exercise, weight, reps, date, notes)
                print("Pr edited succesfully!")
            else:
                print("That pr doesnt exists")

    def search_by_exercise(self):
        exercise_search = input("Write the exercise you are looking for: ")
        exercise_search = f"{exercise_search}%"
        self.db.search(exercise_search)
    
    def quit(self):
        self.db.close()

