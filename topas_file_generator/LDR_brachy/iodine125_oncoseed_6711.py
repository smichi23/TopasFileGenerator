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
from topas_file_generator.HDR_brachy.iridium192_flexisource import TIMELINE_PARAMETERS, \
    get_histories_proportional_to_dwell_times, get_positions_time_features_from_array, EXTRA_PARAMETERS, group_component

# / 100 / 3600 / 1.5951 to get in Gy cm^3/histories (1.5951 is average photons per desintegration)
AIR_KERMA_STRENGTH = ((1.9544e-08 / 100) / 3600) / 1.5951  # Gy cm^2/histories
# FROM https://onlinelibrary-wiley-com.acces.bibl.ulaval.ca/doi/pdf/10.1002/%28SICI%291098-2388%28199705/06%2913%3A3%3C157%3A%3AAID-SSU2%3E3.0.CO%3B2-6 59.6 days
MEAN_HALF_LIFE = 1430.4  # hours

MATERIALS = """
##### MATERIALS ######
sv:Ma/MatRadioMatrix/Components = 3 "Silver" "Iodine" "Bromine"
uv:Ma/MatRadioMatrix/Fractions = 3 0.5416 0.30396 0.15444
d:Ma/MatRadioMatrix/Density    = 6.2 g/cm3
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
s:Ge/OncoSeed${index}/Type   = "Group"
s:Ge/OncoSeed${index}/Parent = "GroupOfSeeds"
b:Ge/OncoSeed${index}/IsParallel        = "True"
s:Ge/OncoSeed${index}/ParallelWorldName = "SeedsWorld"
d:Ge/OncoSeed${index}/TransX = ${trans_x}
d:Ge/OncoSeed${index}/TransY = ${trans_y}
d:Ge/OncoSeed${index}/TransZ = ${trans_z}
d:Ge/OncoSeed${index}/RotX   = ${rot_x}
d:Ge/OncoSeed${index}/RotY   = ${rot_y}
d:Ge/OncoSeed${index}/RotZ   = ${rot_z}

##### SOURCE GEOMETRY #####

s:Ge/ActiveSourceGeometry${index}/Type              = "Group"
s:Ge/ActiveSourceGeometry${index}/Parent            = "OncoSeed${index}"
b:Ge/ActiveSourceGeometry${index}/IsParallel        = "True"
s:Ge/ActiveSourceGeometry${index}/ParallelWorldName = "ActiveSourceWorld"

#====================
#Radioactive cylinder
#====================

s:Ge/RadioactiveCylinder${index}/Type         = "TsCylinder"
s:Ge/RadioactiveCylinder${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/RadioactiveCylinder${index}/Material     = "MatRadioMatrix"
d:Ge/RadioactiveCylinder${index}/RMin         = 0.25 mm
d:Ge/RadioactiveCylinder${index}/RMax         = 0.25175 mm
d:Ge/RadioactiveCylinder${index}/SPhi         = 0. deg
d:Ge/RadioactiveCylinder${index}/DPhi         = 360. deg
d:Ge/RadioactiveCylinder${index}/HL           = 1.325 mm
d:Ge/RadioactiveCylinder${index}/TransX       = 0. mm
d:Ge/RadioactiveCylinder${index}/TransY       = 0. mm
d:Ge/RadioactiveCylinder${index}/TransZ       = 0. mm
d:Ge/RadioactiveCylinder${index}/RotX         = 0. deg
d:Ge/RadioactiveCylinder${index}/RotY         = 0. deg
d:Ge/RadioactiveCylinder${index}/RotZ         = 0. deg
s:Ge/RadioactiveCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/RadioactiveCylinder${index}/Color        = "yellow"
b:Ge/RadioactiveCylinder${index}/IsParallel   = "T"
s:Ge/RadioactiveCylinder${index}/ParallelWorldName = "ActiveSourceWorld"

#=====================
#Radioactive left end
#=====================
s:Ge/RadioactiveLeftEnd${index}/Type                   = "G4Cons"
s:Ge/RadioactiveLeftEnd${index}/Parent                 = "ActiveSourceGeometry${index}"
s:Ge/RadioactiveLeftEnd${index}/Material               = "MatRadioMatrix"
d:Ge/RadioactiveLeftEnd${index}/TransX                 = 0 mm
d:Ge/RadioactiveLeftEnd${index}/TransY                 = 0 mm
d:Ge/RadioactiveLeftEnd${index}/TransZ                 = 1.363375 mm
d:Ge/RadioactiveLeftEnd${index}/RotX                   = 0 deg
d:Ge/RadioactiveLeftEnd${index}/RotY                   = 0 deg
d:Ge/RadioactiveLeftEnd${index}/RotZ                   = 0 deg
d:Ge/RadioactiveLeftEnd${index}/RMin1                  = 0. mm
d:Ge/RadioactiveLeftEnd${index}/RMax1                  = 0.25175 mm
d:Ge/RadioactiveLeftEnd${index}/RMin2                  = 0. mm
d:Ge/RadioactiveLeftEnd${index}/RMax2                  = 0.17675 mm
d:Ge/RadioactiveLeftEnd${index}/HL                     = 0.038375 mm
d:Ge/RadioactiveLeftEnd${index}/SPhi                   = 0 deg
d:Ge/RadioactiveLeftEnd${index}/DPhi                   = 360 deg
s:Ge/RadioactiveLeftEnd${index}/Color                  = "yellow"
s:Ge/RadioactiveLeftEnd${index}/DrawingStyle           = "FullWireFrame"
b:Ge/RadioactiveLeftEnd${index}/IsParallel             = "T"
s:Ge/RadioactiveLeftEnd${index}/ParallelWorldName      = "ActiveSourceWorld"

#=====================
#Radioactive right end
#=====================
s:Ge/RadioactiveRightEnd${index}/Type                   = "G4Cons"
s:Ge/RadioactiveRightEnd${index}/Parent                 = "ActiveSourceGeometry${index}"
s:Ge/RadioactiveRightEnd${index}/Material               = "MatRadioMatrix"
d:Ge/RadioactiveRightEnd${index}/TransX                 = 0 mm
d:Ge/RadioactiveRightEnd${index}/TransY                 = 0 mm
d:Ge/RadioactiveRightEnd${index}/TransZ                 = -1.363375 mm
d:Ge/RadioactiveRightEnd${index}/RotX                   = 0 deg
d:Ge/RadioactiveRightEnd${index}/RotY                   = 180 deg
d:Ge/RadioactiveRightEnd${index}/RotZ                   = 0 deg
d:Ge/RadioactiveRightEnd${index}/RMin1                  = 0. mm
d:Ge/RadioactiveRightEnd${index}/RMax1                  = 0.25175 mm
d:Ge/RadioactiveRightEnd${index}/RMin2                  = 0. mm
d:Ge/RadioactiveRightEnd${index}/RMax2                  = 0.17675 mm
d:Ge/RadioactiveRightEnd${index}/HL                     = 0.038375 mm
d:Ge/RadioactiveRightEnd${index}/SPhi                   = 0 deg
d:Ge/RadioactiveRightEnd${index}/DPhi                   = 360 deg
s:Ge/RadioactiveRightEnd${index}/Color                  = "yellow"
s:Ge/RadioactiveRightEnd${index}/DrawingStyle           = "FullWireFrame"
b:Ge/RadioactiveRightEnd${index}/IsParallel             = "T"
s:Ge/RadioactiveRightEnd${index}/ParallelWorldName      = "ActiveSourceWorld"

#====================
#Silver cylinder
#====================

s:Ge/SilverCylinder${index}/Type         = "TsCylinder"
s:Ge/SilverCylinder${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SilverCylinder${index}/Material     = "G4_Ag"
d:Ge/SilverCylinder${index}/RMin         = 0. mm
d:Ge/SilverCylinder${index}/RMax         = 0.25 mm
d:Ge/SilverCylinder${index}/SPhi         = 0. deg
d:Ge/SilverCylinder${index}/DPhi         = 360. deg
d:Ge/SilverCylinder${index}/HL           = 1.325 mm
d:Ge/SilverCylinder${index}/TransX       = 0. mm
d:Ge/SilverCylinder${index}/TransY       = 0. mm
d:Ge/SilverCylinder${index}/TransZ       = 0. mm
d:Ge/SilverCylinder${index}/RotX         = 0. deg
d:Ge/SilverCylinder${index}/RotY         = 0. deg
d:Ge/SilverCylinder${index}/RotZ         = 0. deg
s:Ge/SilverCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/SilverCylinder${index}/Color        = "grey"
b:Ge/SilverCylinder${index}/IsParallel   = "T"
s:Ge/SilverCylinder${index}/ParallelWorldName = "ActiveSourceWorld"

#=================
#Silver left end
#=================

s:Ge/SilverLeftEnd${index}/Type                   = "G4Cons"
s:Ge/SilverLeftEnd${index}/Parent                 = "RadioactiveLeftEnd${index}"
s:Ge/SilverLeftEnd${index}/Material               = "G4_Ag"
d:Ge/SilverLeftEnd${index}/TransX                 = 0 mm
d:Ge/SilverLeftEnd${index}/TransY                 = 0 mm
d:Ge/SilverLeftEnd${index}/TransZ                 = -0.000875 mm
d:Ge/SilverLeftEnd${index}/RotX                   = 0 deg
d:Ge/SilverLeftEnd${index}/RotY                   = 0 deg
d:Ge/SilverLeftEnd${index}/RotZ                   = 0 deg
d:Ge/SilverLeftEnd${index}/RMin1                  = 0 mm
d:Ge/SilverLeftEnd${index}/RMax1                  = 0.25 mm
d:Ge/SilverLeftEnd${index}/RMin2                  = 0 mm
d:Ge/SilverLeftEnd${index}/RMax2                  = 0.175 mm
d:Ge/SilverLeftEnd${index}/HL                     = 0.0375 mm
d:Ge/SilverLeftEnd${index}/SPhi                   = 0 deg
d:Ge/SilverLeftEnd${index}/DPhi                   = 360 deg
s:Ge/SilverLeftEnd${index}/Color                  = "grey"
s:Ge/SilverLeftEnd${index}/DrawingStyle           = "FullWireFrame"
b:Ge/SilverLeftEnd${index}/IsParallel             = "T"
s:Ge/SilverLeftEnd${index}/ParallelWorldName      = "ActiveSourceWorld"

#=================
#Silver right end
#=================

s:Ge/SilverRightEnd${index}/Type                   = "G4Cons"
s:Ge/SilverRightEnd${index}/Parent                 = "RadioactiveRightEnd${index}"
s:Ge/SilverRightEnd${index}/Material               = "G4_Ag"
d:Ge/SilverRightEnd${index}/TransX                 = 0 mm
d:Ge/SilverRightEnd${index}/TransY                 = 0 mm
d:Ge/SilverRightEnd${index}/TransZ                 = -0.000875 mm
d:Ge/SilverRightEnd${index}/RotX                   = 0 deg
d:Ge/SilverRightEnd${index}/RotY                   = 0 deg
d:Ge/SilverRightEnd${index}/RotZ                   = 0 deg
d:Ge/SilverRightEnd${index}/RMin1                  = 0 mm
d:Ge/SilverRightEnd${index}/RMax1                  = 0.25 mm
d:Ge/SilverRightEnd${index}/RMin2                  = 0 mm
d:Ge/SilverRightEnd${index}/RMax2                  = 0.175 mm
d:Ge/SilverRightEnd${index}/HL                     = 0.0375 mm
d:Ge/SilverRightEnd${index}/SPhi                   = 0 deg
d:Ge/SilverRightEnd${index}/DPhi                   = 360 deg
s:Ge/SilverRightEnd${index}/Color                  = "grey"
s:Ge/SilverRightEnd${index}/DrawingStyle           = "FullWireFrame"
b:Ge/SilverRightEnd${index}/IsParallel             = "T"
s:Ge/SilverRightEnd${index}/ParallelWorldName      = "ActiveSourceWorld"

##### SHIELDING #####

s:Ge/ShieldingGeo${index}/Type              = "Group"
s:Ge/ShieldingGeo${index}/Parent            = "OncoSeed${index}"
b:Ge/ShieldingGeo${index}/IsParallel        = "True"
s:Ge/ShieldingGeo${index}/ParallelWorldName = "ShieldingWorld"


#=====================
#Cylinder of Titanium
#=====================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumCylinder${index}/Material     = "Titanium"
d:Ge/TitaniumCylinder${index}/RMin         = 0.33 mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.40 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 180. deg
d:Ge/TitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/TitaniumCylinder${index}/HL           = 1.875 mm
d:Ge/TitaniumCylinder${index}/TransX       = 0. mm
d:Ge/TitaniumCylinder${index}/TransY       = 0. mm
d:Ge/TitaniumCylinder${index}/TransZ       = 0. mm
d:Ge/TitaniumCylinder${index}/RotX         = 0. deg
d:Ge/TitaniumCylinder${index}/RotY         = 0. deg
d:Ge/TitaniumCylinder${index}/RotZ         = 0. deg
s:Ge/TitaniumCylinder${index}/Color        = "blue"
s:Ge/TitaniumCylinder${index}/DrawingStyle = "FullWireFrame"
b:Ge/TitaniumCylinder${index}/IsParallel   = "T"
s:Ge/TitaniumCylinder${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Left half-sphere of Titanium 
#===============================

s:Ge/TitaniumLeftCap${index}/Type         = "TsSphere"
s:Ge/TitaniumLeftCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumLeftCap${index}/Material     = "Titanium"
d:Ge/TitaniumLeftCap${index}/RMin         = 0. mm
d:Ge/TitaniumLeftCap${index}/RMax         = 0.4 mm
d:Ge/TitaniumLeftCap${index}/SPhi         = 0. deg
d:Ge/TitaniumLeftCap${index}/DPhi         = 360. deg
d:Ge/TitaniumLeftCap${index}/STheta       = 0. deg
d:Ge/TitaniumLeftCap${index}/DTheta       = 90. deg
d:Ge/TitaniumLeftCap${index}/TransX       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransY       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransZ       = 1.875 mm
d:Ge/TitaniumLeftCap${index}/RotX         = 0. deg
d:Ge/TitaniumLeftCap${index}/RotY         = 0. deg
d:Ge/TitaniumLeftCap${index}/RotZ         = 0. deg
s:Ge/TitaniumLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumLeftCap${index}/Color        = "blue"
b:Ge/TitaniumLeftCap${index}/IsParallel   = "T"
s:Ge/TitaniumLeftCap${index}/ParallelWorldName = "ShieldingWorld"

#================================
#Right half-sphere of titanium
#================================

s:Ge/TitaniumRightCap${index}/Type         = "TsSphere"
s:Ge/TitaniumRightCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumRightCap${index}/Material     = "Titanium"
d:Ge/TitaniumRightCap${index}/RMin         = 0. mm
d:Ge/TitaniumRightCap${index}/RMax         = 0.4 mm
d:Ge/TitaniumRightCap${index}/SPhi         = 0. deg
d:Ge/TitaniumRightCap${index}/DPhi         = 360. deg
d:Ge/TitaniumRightCap${index}/STheta       = 0. deg
d:Ge/TitaniumRightCap${index}/DTheta       = 90. deg
d:Ge/TitaniumRightCap${index}/TransX       = 0. mm
d:Ge/TitaniumRightCap${index}/TransY       = 0. mm
d:Ge/TitaniumRightCap${index}/TransZ       = -1.875 mm
d:Ge/TitaniumRightCap${index}/RotX         = 180. deg
d:Ge/TitaniumRightCap${index}/RotY         = 0. deg
d:Ge/TitaniumRightCap${index}/RotZ         = 0. deg
s:Ge/TitaniumRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumRightCap${index}/Color        = "blue"
b:Ge/TitaniumRightCap${index}/IsParallel   = "T"
s:Ge/TitaniumRightCap${index}/ParallelWorldName = "ShieldingWorld"

#====================
#Dry Air cylinder
#====================

s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/DryAirCylinder${index}/Material     = "G4_AIR"
d:Ge/DryAirCylinder${index}/RMin         = 0. mm
d:Ge/DryAirCylinder${index}/RMax         = 0.33 mm
d:Ge/DryAirCylinder${index}/SPhi         = 0. deg
d:Ge/DryAirCylinder${index}/DPhi         = 360. deg
d:Ge/DryAirCylinder${index}/HL           = 1.875 mm
d:Ge/DryAirCylinder${index}/TransX       = 0. mm
d:Ge/DryAirCylinder${index}/TransY       = 0. mm
d:Ge/DryAirCylinder${index}/TransZ       = 0. mm
d:Ge/DryAirCylinder${index}/RotX         = 0. deg
d:Ge/DryAirCylinder${index}/RotY         = 0. deg
d:Ge/DryAirCylinder${index}/RotZ         = 0. deg
s:Ge/DryAirCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/DryAirCylinder${index}/Color        = "white"
b:Ge/DryAirCylinder${index}/IsParallel   = "T"
s:Ge/DryAirCylinder${index}/ParallelWorldName = "ShieldingWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds = 3 "ShieldingWorld" "ActiveSourceWorld" "SeedsWorld"
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "ActiveSourceGeometry${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "MatRadioMatrix"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

###### SPECTRUM ######
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 7 3.77 27.202 27.472 30.944 30.995 31.704 35.3922 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 7 0.149 0.401 0.740 0.0683 0.132 0.0380 0.0668
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 0.6269199 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")

PHSP_SOURCE_WITH_INDEX = Template("""
##### PHASE SPACE SOURCE ######
s:So/OncoSeedPhSp${index}/Type                            = "PhaseSpace"
s:So/OncoSeedPhSp${index}/PhaseSpaceFileName              = ${phase_space_filename}
s:So/OncoSeedPhSp${index}/Component                       = "OncoSeed${index}"
b:So/OncoSeedPhSp${index}/PhaseSpaceIncludeEmptyHistories = "F"
b:So/OncoSeedPhSp${index}/PhaseSpacePreCheck              = "F"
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
        name_of_phsp_per_index = 'phase_space_oncoseed_6711' + '_{ind}'.format(ind=str(phsp_file_number))
        topas_parameters_filename = '"' + os.path.join(phase_space_directory, name_of_phsp_per_index) + '"'

    else:
        name_of_phsp_per_index = 'phase_space_oncoseed_6711' + '_{ind}'.format(ind=str(index))
        topas_parameters_filename = '"' + os.path.join(phase_space_directory, name_of_phsp_per_index) + '"'
    return PHSP_SOURCE_WITH_INDEX.substitute(phase_space_filename=topas_parameters_filename, index=index)


def iodine125_oncoseed_6711_multiseed(number_of_seeds,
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


def iodine125_oncoseed_6711_time_features(number_of_dwells,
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
