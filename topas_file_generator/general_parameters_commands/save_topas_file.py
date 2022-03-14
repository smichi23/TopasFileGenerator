import os


def save_topas_parameters_to_file(topas_parameters:str, filename:str):
    with open(filename, "w") as text_file:
        text_file.write(topas_parameters)
    return print('File with TOPAS parameters was created: ',os.path.exists(filename), '\nSize of file in bytes: ', os.path.getsize(filename))


# from topas_file_generator.HDR_brachy.iridium192_TG186 import *
# topas_parameters = iridium192_TG186(number_of_histories='100000', trans_z='234.0 cm')
# filename = '/Users/fberumen/Documents/topas_workdir/templates/test.txt'
# save_topas_parameters_to_file(topas_parameters,filename)
