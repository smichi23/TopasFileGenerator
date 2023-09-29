# Copyright (C) 2023 Samuel Ouellet, Francisco Berumen and Luc Beaulieu

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.

# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

from string import Template
import os
import random

# with LDR_physics FROM AUDRAN ET fRANCISCO
from topas_file_generator.HDR_brachy.iridium192_flexisource import TIMELINE_PARAMETERS, \
    get_histories_proportional_to_dwell_times, get_positions_time_features_from_array, EXTRA_PARAMETERS, group_component

# / 100 / 3600 / 1.5951 to get in Gy cm^3/histories (1.5951 is average photons per desintegration)
AIR_KERMA_STRENGTH = ((2.0803e-08 / 100) / 3600) / 1.5951  # Gy cm^2/histories
# FROM https://onlinelibrary-wiley-com.acces.bibl.ulaval.ca/doi/pdf/10.1002/%28SICI%291098-2388%28199705/06%2913%3A3%3C157%3A%3AAID-SSU2%3E3.0.CO%3B2-6 59.6 days
MEAN_HALF_LIFE = 1430.4  # hours

MATERIALS = """
##### MATERIAL DEFINITION ######
sv:Ma/MatTitaniumTube/Components = 1 "Titanium"
uv:Ma/MatTitaniumTube/Fractions  = 1 1
d:Ma/MatTitaniumTube/Density     = 4.51 g/cm3

sv:Ma/MatRadioactiveLayer/Components = 3 "Silver" "Chlorine" "Iodine"
uv:Ma/MatRadioactiveLayer/Fractions  = 3 0.557 0.083 0.360
d:Ma/MatRadioactiveLayer/Density     = 5.64 g/cm3

sv:Ma/MatSilverRod/Components = 1 "Silver"
uv:Ma/MatSilverRod/Fractions  = 1 1
d:Ma/MatSilverRod/Density     = 10.5 g/cm3
"""

GROUP_OF_SEEDS_GROUP_COMPONENT = Template("""
s:Ge/GroupOfSeeds/Type              = "Group"
s:Ge/GroupOfSeeds/Parent            = ${parent}
b:Ge/GroupOfSeeds/IsParallel        = "True"
s:Ge/GroupOfSeeds/ParallelWorldName = "SeedsWorld"
d:Ge/GroupOfSeeds/TransX            = ${group_trans_x}
d:Ge/GroupOfSeeds/TransY            = ${group_trans_y}
d:Ge/GroupOfSeeds/TransZ            = ${group_trans_z}
""")

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/SelectSeed${index}/Type              = "Group"
s:Ge/SelectSeed${index}/Parent            = "GroupOfSeeds"
b:Ge/SelectSeed${index}/IsParallel        = "True"
s:Ge/SelectSeed${index}/ParallelWorldName = "SeedsWorld"
d:Ge/SelectSeed${index}/TransX            = ${trans_x}
d:Ge/SelectSeed${index}/TransY            = ${trans_y}
d:Ge/SelectSeed${index}/TransZ            = ${trans_z}
d:Ge/SelectSeed${index}/RotX              = ${rot_x}
d:Ge/SelectSeed${index}/RotY              = ${rot_y}
d:Ge/SelectSeed${index}/RotZ              = ${rot_z}

##### TITANIUM TUBE
s:Ge/SelectSeedTitaniumTube${index}/Type         = "TsCylinder"
s:Ge/SelectSeedTitaniumTube${index}/Material     = "MatTitaniumTube"
s:Ge/SelectSeedTitaniumTube${index}/Parent       = "SelectSeed${index}"
d:Ge/SelectSeedTitaniumTube${index}/RMin         = 0 mm
d:Ge/SelectSeedTitaniumTube${index}/RMax         = 0.4 mm
d:Ge/SelectSeedTitaniumTube${index}/HL           = 1.85 mm
d:Ge/SelectSeedTitaniumTube${index}/SPhi         = 0. deg
d:Ge/SelectSeedTitaniumTube${index}/DPhi         = 360. deg
s:Ge/SelectSeedTitaniumTube${index}/Color        = "transparentgray2"
s:Ge/SelectSeedTitaniumTube${index}/DrawingStyle = "Solid"
b:Ge/SelectSeedTitaniumTube${index}/IsParallel        = "True"
s:Ge/SelectSeedTitaniumTube${index}/ParallelWorldName = "SeedsWorld"

##### TITANIUM CAP L
s:Ge/SelectSeedTitaniumCapL${index}/Type         = "TsSphere"
s:Ge/SelectSeedTitaniumCapL${index}/Material     = "MatTitaniumTube"
s:Ge/SelectSeedTitaniumCapL${index}/Parent       = "SelectSeed${index}"
d:Ge/SelectSeedTitaniumCapL${index}/RMin         = 0. mm
d:Ge/SelectSeedTitaniumCapL${index}/RMax         = 0.4 mm
d:Ge/SelectSeedTitaniumCapL${index}/SPhi         = 0. deg
d:Ge/SelectSeedTitaniumCapL${index}/DPhi         = 360. deg
d:Ge/SelectSeedTitaniumCapL${index}/STheta       = 0. deg
d:Ge/SelectSeedTitaniumCapL${index}/DTheta       = 90. deg
d:Ge/SelectSeedTitaniumCapL${index}/TransZ       = 1.85 mm
s:Ge/SelectSeedTitaniumCapL${index}/DrawingStyle = "Solid"
s:Ge/SelectSeedTitaniumCapL${index}/Color        = "transparentgray2"
b:Ge/SelectSeedTitaniumCapL${index}/IsParallel        = "True"
s:Ge/SelectSeedTitaniumCapL${index}/ParallelWorldName = "SeedsWorld"

##### TITANIUM CAP R
s:Ge/SelectSeedTitaniumCapR${index}/Type         = "TsSphere"
s:Ge/SelectSeedTitaniumCapR${index}/Material     = "MatTitaniumTube"
s:Ge/SelectSeedTitaniumCapR${index}/Parent       = "SelectSeed${index}"
d:Ge/SelectSeedTitaniumCapR${index}/RMin         = 0. mm
d:Ge/SelectSeedTitaniumCapR${index}/RMax         = 0.4 mm
d:Ge/SelectSeedTitaniumCapR${index}/SPhi         = 0. deg
d:Ge/SelectSeedTitaniumCapR${index}/DPhi         = 360. deg
d:Ge/SelectSeedTitaniumCapR${index}/STheta       = 90. deg
d:Ge/SelectSeedTitaniumCapR${index}/DTheta       = 180. deg
d:Ge/SelectSeedTitaniumCapR${index}/TransZ       = -1.85 mm
s:Ge/SelectSeedTitaniumCapR${index}/DrawingStyle = "Solid"
s:Ge/SelectSeedTitaniumCapR${index}/Color        = "transparentgray2"
b:Ge/SelectSeedTitaniumCapR${index}/IsParallel        = "True"
s:Ge/SelectSeedTitaniumCapR${index}/ParallelWorldName = "SeedsWorld"

##### AIR
s:Ge/SelectSeedInsideAir${index}/Type         = "TsCylinder"
s:Ge/SelectSeedInsideAir${index}/Material     = "G4_AIR"
s:Ge/SelectSeedInsideAir${index}/Parent       = "SelectSeedTitaniumTube${index}"
d:Ge/SelectSeedInsideAir${index}/RMin         = 0 mm
d:Ge/SelectSeedInsideAir${index}/RMax         = Ge/SelectSeedTitaniumTube${index}/RMax - 0.05 mm
d:Ge/SelectSeedInsideAir${index}/HL           = 1.85 mm
d:Ge/SelectSeedInsideAir${index}/SPhi         = 0. deg
d:Ge/SelectSeedInsideAir${index}/DPhi         = 360. deg
s:Ge/SelectSeedInsideAir${index}/Color        = "transparentgray"
s:Ge/SelectSeedInsideAir${index}/DrawingStyle = "Solid"
b:Ge/SelectSeedInsideAir${index}/IsParallel        = "True"
s:Ge/SelectSeedInsideAir${index}/ParallelWorldName = "SeedsWorld"

##### RADIOACTIVE LAYER
s:Ge/SelectSeedRadioactiveLayer${index}/Type         = "TsCylinder"
s:Ge/SelectSeedRadioactiveLayer${index}/Material     = "MatRadioactiveLayer"
s:Ge/SelectSeedRadioactiveLayer${index}/Parent       = "SelectSeedInsideAir${index}"
d:Ge/SelectSeedRadioactiveLayer${index}/RMin         = 0 mm
d:Ge/SelectSeedRadioactiveLayer${index}/RMax         = 0.258 mm
d:Ge/SelectSeedRadioactiveLayer${index}/HL           = 1.703 mm
d:Ge/SelectSeedRadioactiveLayer${index}/SPhi         = 0. deg
d:Ge/SelectSeedRadioactiveLayer${index}/DPhi         = 360. deg
b:Ge/SelectSeedRadioactiveLayer${index}/Invisible    = "True"
b:Ge/SelectSeedRadioactiveLayer${index}/IsParallel        = "True"
s:Ge/SelectSeedRadioactiveLayer${index}/ParallelWorldName = "SeedsWorld"

##### CYLINDRICAL SILVER ROD
s:Ge/SelectSeedSilverRod${index}/Type         = "TsCylinder"
s:Ge/SelectSeedSilverRod${index}/Material     = "MatSilverRod"
s:Ge/SelectSeedSilverRod${index}/Parent       = "SelectSeedRadioactiveLayer${index}"
d:Ge/SelectSeedSilverRod${index}/RMin         = 0 mm
d:Ge/SelectSeedSilverRod${index}/RMax         = Ge/SelectSeedRadioactiveLayer${index}/RMax - 0.003 mm
d:Ge/SelectSeedSilverRod${index}/HL           = Ge/SelectSeedRadioactiveLayer${index}/HL - 0.003 mm
d:Ge/SelectSeedSilverRod${index}/SPhi         = 0. deg
d:Ge/SelectSeedSilverRod${index}/DPhi         = 360. deg
s:Ge/SelectSeedSilverRod${index}/Color        = "White"
s:Ge/SelectSeedSilverRod${index}/DrawingStyle = "Solid"
b:Ge/SelectSeedSilverRod${index}/IsParallel        = "True"
s:Ge/SelectSeedSilverRod${index}/ParallelWorldName = "SeedsWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds =  1 "SeedsWorld"

iv:Gr/Color/transparentgray = 4 255 255 255 100
iv:Gr/Color/transparentgray2 = 4 200 200 200 100
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
s:So/SelectSeedActiveSource${index}/Type                       = "Volumetric"
s:So/SelectSeedActiveSource${index}/Component                  = "SelectSeedRadioactiveLayer${index}"
sc:So/SelectSeedActiveSource${index}/ActiveMaterial            = "MatRadioactiveLayer"
s:So/SelectSeedActiveSource${index}/BeamParticle               = "gamma"
ic:So/SelectSeedActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}
i:So/SelectSeedActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
s:So/SelectSeedActiveSource${index}/BeamEnergySpectrumType     = "Discrete"

#### I-125 SPECTRUM ####
dv:So/SelectSeedActiveSource${index}/BeamEnergySpectrumValues = 7 3.77 27.202 27.472 30.944 30.995 31.704 35.4922 keV
uv:So/SelectSeedActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 7 0.149 0.401 0.740 0.0683 0.132 0.0380 0.0668
uv:So/SelectSeedActiveSource${index}/BeamEnergySpectrumWeights = 0.626919 * So/SelectSeedActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")

PHSP_SOURCE_WITH_INDEX = Template("""
##### PHASE SPACE SOURCE ######
s:So/SelectSeedPhSp${index}/Type                            = "PhaseSpace"
s:So/SelectSeedPhSp${index}/PhaseSpaceFileName              = ${phase_space_filename}
s:So/SelectSeedPhSp${index}/Component                       = "SelectSeed${index}"
b:So/SelectSeedPhSp${index}/PhaseSpaceIncludeEmptyHistories = "F"
b:So/SelectSeedPhSp${index}/PhaseSpacePreCheck              = "F"
""")


def group_component_seeds(parent, group_trans_x_in_cm, group_trans_y_in_cm, group_trans_z_in_cm):
    group_component_seeds_params = GROUP_OF_SEEDS_GROUP_COMPONENT.substitute(parent=parent,
                                                                             group_trans_x=group_trans_x_in_cm,
                                                                             group_trans_y=group_trans_y_in_cm,
                                                                             group_trans_z=group_trans_z_in_cm)
    return group_component_seeds_params


def volumetric_source(histories_per_seed, index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(phase_space_directory, index, random_choice=False, nb_of_phase_spaces=100):
    if random_choice:
        phsp_file_number = random.randint(0, nb_of_phase_spaces - 1)
        name_of_phsp_per_index = 'phase_space_selectseed' + '_{ind}'.format(ind=str(phsp_file_number))
        topas_parameters_filename = '"' + os.path.join(phase_space_directory, name_of_phsp_per_index) + '"'

    else:
        name_of_phsp_per_index = 'phase_space_selectseed' + '_{ind}'.format(ind=str(index))
        topas_parameters_filename = '"' + os.path.join(phase_space_directory, name_of_phsp_per_index) + '"'
    return PHSP_SOURCE_WITH_INDEX.substitute(phase_space_filename=topas_parameters_filename, index=index)


def iodine125_selectseed_time_features(number_of_dwells,
                                       dwell_times,
                                       trans_in_mm_x,
                                       trans_in_mm_y,
                                       trans_in_mm_z,
                                       total_histories=100000):
    time_line = TIMELINE_PARAMETERS.substitute(number_of_dwells=number_of_dwells)

    group_component_params = group_component_seeds(parent=r'"World"', group_trans_x_in_cm='Tf/PositionX/Value mm',
                                                   group_trans_y_in_cm='Tf/PositionY/Value mm',
                                                   group_trans_z_in_cm='Tf/PositionZ/Value mm')

    volumetric_source_params = volumetric_source('Tf/HistoriesProportionalToDwellTimes/Value', 0)

    histories_params = get_histories_proportional_to_dwell_times(number_of_dwells, dwell_times, total_histories)

    position_x_params = get_positions_time_features_from_array(number_of_dwells=number_of_dwells,
                                                               values_array=trans_in_mm_x,
                                                               parameter_name='PositionX',
                                                               unit='mm')

    position_y_params = get_positions_time_features_from_array(number_of_dwells=number_of_dwells,
                                                               values_array=trans_in_mm_y,
                                                               parameter_name='PositionY',
                                                               unit='mm')

    position_z_params = get_positions_time_features_from_array(number_of_dwells=number_of_dwells,
                                                               values_array=trans_in_mm_z,
                                                               parameter_name='PositionZ',
                                                               unit='mm')

    time_features_params = histories_params + position_x_params + position_y_params + position_z_params

    source = SEED_GEOMETRY_WITH_INDEX.substitute(index=0,
                                                 trans_x='0 mm',
                                                 trans_y='0 mm',
                                                 trans_z='0 mm',
                                                 rot_x='0.0 deg',
                                                 rot_y='0.0 deg',
                                                 rot_z='0.0 deg')

    return MATERIALS + source + time_line + volumetric_source_params + group_component_params + time_features_params + SEED_EXTRA_PARAMETERS_NO_INDEX


def iodine125_selectseed_multiseed(number_of_seeds,
                                   positions_in_cm_x,
                                   positions_in_cm_y,
                                   positions_in_cm_z,
                                   group_trans_x_in_cm=0,
                                   group_trans_y_in_cm=0,
                                   group_trans_z_in_cm=0,
                                   parent='"World"',
                                   histories_per_seed='100',
                                   phsp=False,
                                   phase_space_directory='my_directory',
                                   random_phsp_choice=False):
    group_component_params = group_component_seeds(parent=parent,
                                                   group_trans_x_in_cm=str(group_trans_x_in_cm) + ' cm',
                                                   group_trans_y_in_cm=str(group_trans_y_in_cm) + ' cm',
                                                   group_trans_z_in_cm=str(group_trans_z_in_cm) + ' cm')
    geometry_parameters_multiseed_with_index = ''
    if phsp:
        phsp_sources = ''
        for index in range(number_of_seeds):

            if random_phsp_choice:
                phsp_sources += phsp_source(phase_space_directory, index, random_choice=True)
            else:
                phsp_sources += phsp_source(phase_space_directory, index)

            geometry_parameters_multiseed_with_index += SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                                            trans_x=str(
                                                                                                positions_in_cm_x[
                                                                                                    index]) + ' cm',
                                                                                            trans_y=str(
                                                                                                positions_in_cm_y[
                                                                                                    index]) + ' cm',
                                                                                            trans_z=str(
                                                                                                positions_in_cm_z[
                                                                                                    index]) + ' cm',
                                                                                            rot_x='0.0 deg',
                                                                                            rot_y='0.0 deg',
                                                                                            rot_z='0.0 deg')

        return MATERIALS + group_component_params + geometry_parameters_multiseed_with_index + phsp_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

    else:
        volumetric_sources = ''
        for index in range(number_of_seeds):
            volumetric_sources += volumetric_source(histories_per_seed, index)
            geometry_parameters_multiseed_with_index += SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                                            trans_x=str(
                                                                                                positions_in_cm_x[
                                                                                                    index]) + ' cm',
                                                                                            trans_y=str(
                                                                                                positions_in_cm_y[
                                                                                                    index]) + ' cm',
                                                                                            trans_z=str(
                                                                                                positions_in_cm_z[
                                                                                                    index]) + ' cm',
                                                                                            rot_x='0.0 deg',
                                                                                            rot_y='0.0 deg',
                                                                                            rot_z='0.0 deg')

        return MATERIALS + group_component_params + geometry_parameters_multiseed_with_index + volumetric_sources + SEED_EXTRA_PARAMETERS_NO_INDEX
