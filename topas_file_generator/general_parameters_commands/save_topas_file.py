import os


def save_parameters_to_file(parameters: str, filename: str) -> None:
    """
    Save the TOPAS parameters to a given file. It can be used as a general method to save a string as a file.

    :param parameters: string containing the parameters for the simulation, it can also be a general string
    :param filename: full path of the filename that will be saved
    :return: None
    """
    with open(filename, "w") as text_file:
        text_file.write(parameters)
    print('File', filename, 'was created: ', os.path.exists(filename))
