from pr_logger import PrLogger

print("====== PR LOGGER ======")

logger = PrLogger()
option = ""

def menu():
    print("1. Add PR")
    print("2. View PR's")
    print("3. Delete PR")
    print("4. Edit PR")
    print("5. Search by exercise")
    print("6. Quit")


while option != "6":
    menu()
    option = input("Choose an option: ")
    if option == "1":
        logger.add()
    elif option == "2":
        logger.view_prs()
    elif option == "3":
        logger.delete_pr()
    elif option == "4":
        logger.edit_pr()
    elif option == "5":
        logger.search_by_exercise()
    elif option == "6":
        logger.quit()
        print("Bye!")