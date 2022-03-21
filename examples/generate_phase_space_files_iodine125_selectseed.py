from topas_file_generator.phase_space.generate_multiple_phsp_files_iodine125_selectseed import *

TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas'
PHASE_SPACE_DIRECTORY = '/home/fberumenm/topas_workdir/templates'
NUMBER_OF_PHSP = 4
HISTORIES_PER_PHSP = 100000

generate_multiple_phsp_files_iodine125_selectseed(topas_binary_path=TOPAS_BINARY_PATH,
                                                  phase_space_directory=PHASE_SPACE_DIRECTORY,
                                                  number_of_phsp=NUMBER_OF_PHSP,
                                                  histories_per_phsp=HISTORIES_PER_PHSP)

