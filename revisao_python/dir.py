import os

for i in range(3):
    folder_name = 'group_' + str(i) 
    os.makedirs(folder_name)

    for j in range(3):
        file_name = 'file_' + str(j) + '.txt'
        file_path = os.path.join(folder_name,file_name)
        with open(file_path,"w") as file:
            file.write('This is a sample.')


