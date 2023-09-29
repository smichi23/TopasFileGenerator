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

MATERIALS = """
##### MATERIALS ######
sv:Ma/MatRadioMatrix/Components = 3 "Silver" "Iodine" "Bromine"
uv:Ma/MatRadioMatrix/Fractions = 3 0.5416 0.30396 0.15444
d:Ma/MatRadioMatrix/Density    = 6.2 g/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/OncoSeed${index}/Type   = "Group"
s:Ge/OncoSeed${index}/Parent = "World"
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
sv:Ph/Default/LayeredMassGeometryWorlds = 2 "ShieldingWorld" "ActiveSourceWorld"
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


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(phase_space_directory, index):
    name_of_phsp_per_index = 'phase_space_oncoseed' + '_{ind}'.format(ind=str(index))
    topas_parameters_filename = '"'+os.path.join(phase_space_directory, name_of_phsp_per_index)+'"'
    return PHSP_SOURCE_WITH_INDEX.substitute(phase_space_filename=topas_parameters_filename, index=index)


def iodine125_oncoseed_6711_multiseed(number_of_seeds,
                                      positions_in_cm_x,
                                      positions_in_cm_y,
                                      positions_in_cm_z,
                                      histories_per_seed='100',
                                      phsp=False,
                                      phase_space_directory='my_directory'):
    geometry_parameters_multiseed_with_index = ''
    if phsp:
        phsp_sources = ''
        for index in range(number_of_seeds):
            phsp_sources += phsp_source(phase_space_directory, index)
            geometry_parameters_multiseed_with_index += SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                                            trans_x=str(positions_in_cm_x[index])+' cm',
                                                                                            trans_y=str(positions_in_cm_y[index])+' cm',
                                                                                            trans_z=str(positions_in_cm_z[index])+' cm',
                                                                                            rot_x='0.0 deg',
                                                                                            rot_y='0.0 deg',
                                                                                            rot_z='0.0 deg')

        return MATERIALS + geometry_parameters_multiseed_with_index + phsp_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

    else:
        volumetric_sources = ''
        for index in range(number_of_seeds):
            volumetric_sources += volumetric_source(histories_per_seed,index)
            geometry_parameters_multiseed_with_index += SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                                            trans_x=str(positions_in_cm_x[index])+' cm',
                                                                                            trans_y=str(positions_in_cm_y[index])+' cm',
                                                                                            trans_z=str(positions_in_cm_z[index])+' cm',
                                                                                            rot_x='0.0 deg',
                                                                                            rot_y='0.0 deg',
                                                                                            rot_z='0.0 deg')

        return MATERIALS + geometry_parameters_multiseed_with_index + volumetric_sources + SEED_EXTRA_PARAMETERS_NO_INDEX



# import numpy as np
# positions_in_cm_x = np.array([1, 2, -1, 0.5])
# positions_in_cm_y = np.array([1, 0, 0, 0.5])
# positions_in_cm_z = np.array([-1, -1, 1, 0.5])
# phase_space_directory = PHASE_SPACE_DIRECTORY = '/Users/fberumen/Documents/topas_workdir/templates/phsp'
# SOURCE = iodine125_oncoseed_6711_multiseed(number_of_seeds=4,
#                                         positions_in_cm_x=positions_in_cm_x,
#                                         positions_in_cm_y=positions_in_cm_y,
#                                         positions_in_cm_z=positions_in_cm_z,
#                                         phsp=True,
#                                         phase_space_directory = phase_space_directory)
#
# print(SOURCE)

