import os


def run_topas(TOPAS_binary_path:str,filename:str):
    return os.system(TOPAS_binary_path + " " + filename)