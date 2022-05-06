import os


def run_topas(topas_binary_path: str,
              filename: str) -> None:
    """
    Run TOPAS as $TOPAS_BIN_FILE full_path_parameter_file.txt
    :param topas_binary_path: TOPAS binary file path that is normally at installation_directory/topas/bin/topas
    :param filename: the fullpath of the text file containing the TOPAS parameters for simulation
    :return: None
    """
    os.system(topas_binary_path + " " + filename)
    return
