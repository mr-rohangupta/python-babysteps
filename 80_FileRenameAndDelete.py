import os

current_file_name = 'RG.txt'

new_file_name = 'Rohan.txt'
if(os.path.exists(current_file_name)):
    os.rename(current_file_name,new_file_name)

    print(f"fileName '{current_file_name}' renamed to '{new_file_name}'" )

    os.remove(new_file_name)
else:
    with open(new_file_name,'w') as file:
        pass
print("Deleted Successfully..")

print(os.getcwd())