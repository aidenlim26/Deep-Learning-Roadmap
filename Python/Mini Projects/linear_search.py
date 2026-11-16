def linear_search(my_list, target, case_sensitive):
    if case_sensitive == True:
        for i in range(len(my_list)):
            if target == my_list[i]:
                print(f"Located in index:{i}, True") 
                break
        else:
            print("False") 

    elif case_sensitive == False:
        for i in range(len(my_list)):
            if target.lower() == my_list[i].lower():
                print(f"Located in index: {i}, True") 
                break
        else:
            print("False") 

list = ['apple','Banana','orange','Grapefruit']

linear_search(list, "Banana", True)



