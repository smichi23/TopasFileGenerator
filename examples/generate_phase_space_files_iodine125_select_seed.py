from topas_file_generator.phase_space.score_phase_space_iodine125_select_seed import *
import random
import os

TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas'
PHASE_SPACE_DIRECTORY = '/home/fberumenm/topas_workdir/templates'
NAME_OF_PHASE_SPACE = 'phase_space_select_seed_test'

NUMBER_OF_PHSP = 3
HISTORIES_PER_PHSP = 100000

for i in range(NUMBER_OF_PHSP):
    name_of_phsp_per_index = NAME_OF_PHASE_SPACE + '_{index}'.format(index=str(i+1))
    topas_parameters_filename = os.path.join(PHASE_SPACE_DIRECTORY, name_of_phsp_per_index+'.txt')
    random_seed = random.randint(1, 1000000000)

    score_and_merge_phase_space_iodine125_select_seed(topas_binary_path=TOPAS_BINARY_PATH,
                                                      topas_parameters_full_path=topas_parameters_filename,
                                                      directory_to_save_phsp=PHASE_SPACE_DIRECTORY,
                                                      name_of_merged_phsp=name_of_phsp_per_index,
                                                      histories_per_phsp=HISTORIES_PER_PHSP,
                                                      seed=random_seed)

