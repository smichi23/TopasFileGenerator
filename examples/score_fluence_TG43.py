from topas_file_generator.HDR_brachy.iridium192_TG186 import *

from topas_file_generator.general_parameters_commands.overall_control_parameters import *
from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *
from topas_file_generator.scorers.fluence_scorer_TG43 import *

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas' # '/home/fberumenm/topas/bin/topas'
TOPAS_PARAMETERS_FILENAME = '/Users/fberumen/Documents/topas_workdir/templates/test.txt' #'/home/fberumenm/test.txt'
OUTPUT_FILENAME = '"/Users/fberumen/Documents/topas_workdir/templates/fluence"'

OVERALL_CONTROL_PARAMETERS = overall_control_parameters(pause_before_quit='"True"')
WORLD = world(hlx='105 cm',
              hly='105 cm',
              hlz='105 cm',
              world_material='"Vacuum"')
PHYSICS = brachytherapy_physics_tle(cut_for_electron='10 cm')
SOURCE = iridium192_TG186(number_of_histories=10000)
SCORER = air_kerma_strength_fluence_scorer_and_geometry_TG43(mode='HDR', isotope='iridium192', output_filename=OUTPUT_FILENAME)
GRAPHICS = graphics(enable='"False"')

parameters_for_simulation = OVERALL_CONTROL_PARAMETERS + WORLD + PHYSICS + SOURCE + SCORER + GRAPHICS

save_topas_parameters_to_file(parameters_for_simulation, TOPAS_PARAMETERS_FILENAME)

run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
