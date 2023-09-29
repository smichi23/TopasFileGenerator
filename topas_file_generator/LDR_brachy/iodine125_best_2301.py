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

MATERIALS = """
##### MATERIALS ######
sv:Ma/MatOrganicMatrix/Components = 2 "Hydrogen" "Carbon"
uv:Ma/MatOrganicMatrix/Fractions = 2 0.077 0.923
d:Ma/MatOrganicMatrix/Density    = 1.06 g/cm3

sv:Ma/Tungsten/Components = 1 "Tungsten"
uv:Ma/Tungsten/Fractions  = 1 1 
d:Ma/Tungsten/Density     = 19.3 g/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
##### GROUP COMPONENT #####
s:Ge/Best2301Seed${index}/Type              = "Group"
s:Ge/Best2301Seed${index}/Parent            = "World"
d:Ge/Best2301Seed${index}/TransX            = ${trans_x}
d:Ge/Best2301Seed${index}/TransY            = ${trans_y}
d:Ge/Best2301Seed${index}/TransZ            = ${trans_z}
d:Ge/Best2301Seed${index}/RotX              = ${rot_x}
d:Ge/Best2301Seed${index}/RotY              = ${rot_y}
d:Ge/Best2301Seed${index}/RotZ              = ${rot_z}

##### SOURCE GEOMETRY #####
s:Ge/ActiveSourceGeometry${index}/Type              = "Group"
s:Ge/ActiveSourceGeometry${index}/Parent            = "Best2301Seed${index}"
b:Ge/ActiveSourceGeometry${index}/IsParallel        = "True"
s:Ge/ActiveSourceGeometry${index}/ParallelWorldName = "ActiveSourceWorld"

#====================
#Organic cylinder
#====================

s:Ge/OrganicCylinder${index}/Type         = "TsCylinder"
s:Ge/OrganicCylinder${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/OrganicCylinder${index}/Material     = "MatOrganicMatrix"
d:Ge/OrganicCylinder${index}/RMin         = 0.125 mm
d:Ge/OrganicCylinder${index}/RMax         = 0.225 mm
d:Ge/OrganicCylinder${index}/SPhi         = 0. deg
d:Ge/OrganicCylinder${index}/DPhi         = 360. deg
d:Ge/OrganicCylinder${index}/HL           = 1.75 mm
d:Ge/OrganicCylinder${index}/TransX       = 0. mm
d:Ge/OrganicCylinder${index}/TransY       = 0. mm
d:Ge/OrganicCylinder${index}/TransZ       = 0. mm
d:Ge/OrganicCylinder${index}/RotX         = 0. deg
d:Ge/OrganicCylinder${index}/RotY         = 0. deg
d:Ge/OrganicCylinder${index}/RotZ         = 0. deg
s:Ge/OrganicCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/OrganicCylinder${index}/Color        = "pink"
b:Ge/OrganicCylinder${index}/IsParallel   = "T"
s:Ge/OrganicCylinder${index}/ParallelWorldName = "ActiveSourceWorld"

#===============================
#Left cap of organic matrix 
#===============================

s:Ge/OrganicLeftCap${index}/Type         = "TsSphere"
s:Ge/OrganicLeftCap${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/OrganicLeftCap${index}/Material     = "MatOrganicMatrix"
d:Ge/OrganicLeftCap${index}/RMin         = 0.125 mm
d:Ge/OrganicLeftCap${index}/RMax         = 0.225 mm
d:Ge/OrganicLeftCap${index}/SPhi         = 0. deg
d:Ge/OrganicLeftCap${index}/DPhi         = 360. deg
d:Ge/OrganicLeftCap${index}/STheta       = 0. deg
d:Ge/OrganicLeftCap${index}/DTheta       = 90. deg
d:Ge/OrganicLeftCap${index}/TransX       = 0. mm
d:Ge/OrganicLeftCap${index}/TransY       = 0. mm
d:Ge/OrganicLeftCap${index}/TransZ       = 1.75 mm
d:Ge/OrganicLeftCap${index}/RotX         = 0. deg
d:Ge/OrganicLeftCap${index}/RotY         = 0. deg
d:Ge/OrganicLeftCap${index}/RotZ         = 0. deg
s:Ge/OrganicLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/OrganicLeftCap${index}/Color        = "pink"
b:Ge/OrganicLeftCap${index}/IsParallel   = "T"
s:Ge/OrganicLeftCap${index}/ParallelWorldName = "ActiveSourceWorld"

#===============================
#Right cap of organic matrix 
#===============================

s:Ge/OrganicRightCap${index}/Type         = "TsSphere"
s:Ge/OrganicRightCap${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/OrganicRightCap${index}/Material     = "MatOrganicMatrix"
d:Ge/OrganicRightCap${index}/RMin         = 0.125 mm
d:Ge/OrganicRightCap${index}/RMax         = 0.225 mm
d:Ge/OrganicRightCap${index}/SPhi         = 0. deg
d:Ge/OrganicRightCap${index}/DPhi         = 360. deg
d:Ge/OrganicRightCap${index}/STheta       = 0. deg
d:Ge/OrganicRightCap${index}/DTheta       = 90. deg
d:Ge/OrganicRightCap${index}/TransX       = 0. mm
d:Ge/OrganicRightCap${index}/TransY       = 0. mm
d:Ge/OrganicRightCap${index}/TransZ       = -1.75 mm
d:Ge/OrganicRightCap${index}/RotX         = 180. deg
d:Ge/OrganicRightCap${index}/RotY         = 0. deg
d:Ge/OrganicRightCap${index}/RotZ         = 0. deg
s:Ge/OrganicRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/OrganicRightCap${index}/Color        = "pink"
b:Ge/OrganicRightCap${index}/IsParallel   = "T"
s:Ge/OrganicRightCap${index}/ParallelWorldName = "ActiveSourceWorld"

#====================
#Tungsten cylinder
#====================

s:Ge/TungstenCylinder${index}/Type         = "TsCylinder"
s:Ge/TungstenCylinder${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/TungstenCylinder${index}/Material     = "Tungsten"
d:Ge/TungstenCylinder${index}/RMin         = 0. mm
d:Ge/TungstenCylinder${index}/RMax         = 0.125 mm
d:Ge/TungstenCylinder${index}/SPhi         = 0. deg
d:Ge/TungstenCylinder${index}/DPhi         = 360. deg
d:Ge/TungstenCylinder${index}/HL           = 1.75 mm
d:Ge/TungstenCylinder${index}/TransX       = 0. mm
d:Ge/TungstenCylinder${index}/TransY       = 0. mm
d:Ge/TungstenCylinder${index}/TransZ       = 0. mm
d:Ge/TungstenCylinder${index}/RotX         = 0. deg
d:Ge/TungstenCylinder${index}/RotY         = 0. deg
d:Ge/TungstenCylinder${index}/RotZ         = 0. deg
s:Ge/TungstenCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/TungstenCylinder${index}/Color        = "grey"
b:Ge/TungstenCylinder${index}/IsParallel   = "T"
s:Ge/TungstenCylinder${index}/ParallelWorldName = "ActiveSourceWorld"

#===============================
#Left cap of Tungsten 
#===============================

s:Ge/TungstenLeftCap${index}/Type         = "TsSphere"
s:Ge/TungstenLeftCap${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/TungstenLeftCap${index}/Material     = "Tungsten"
d:Ge/TungstenLeftCap${index}/RMin         = 0. mm
d:Ge/TungstenLeftCap${index}/RMax         = 0.125 mm
d:Ge/TungstenLeftCap${index}/SPhi         = 0. deg
d:Ge/TungstenLeftCap${index}/DPhi         = 360. deg
d:Ge/TungstenLeftCap${index}/STheta       = 0. deg
d:Ge/TungstenLeftCap${index}/DTheta       = 90. deg
d:Ge/TungstenLeftCap${index}/TransX       = 0. mm
d:Ge/TungstenLeftCap${index}/TransY       = 0. mm
d:Ge/TungstenLeftCap${index}/TransZ       = 1.75 mm
d:Ge/TungstenLeftCap${index}/RotX         = 0. deg
d:Ge/TungstenLeftCap${index}/RotY         = 0. deg
d:Ge/TungstenLeftCap${index}/RotZ         = 0. deg
s:Ge/TungstenLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TungstenLeftCap${index}/Color        = "grey"
b:Ge/TungstenLeftCap${index}/IsParallel   = "T"
s:Ge/TungstenLeftCap${index}/ParallelWorldName = "ActiveSourceWorld"

#===============================
#Right cap of Tungsten 
#===============================

s:Ge/TungstenRightCap${index}/Type         = "TsSphere"
s:Ge/TungstenRightCap${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/TungstenRightCap${index}/Material     = "Tungsten"
d:Ge/TungstenRightCap${index}/RMin         = 0. mm
d:Ge/TungstenRightCap${index}/RMax         = 0.125 mm
d:Ge/TungstenRightCap${index}/SPhi         = 0. deg
d:Ge/TungstenRightCap${index}/DPhi         = 360. deg
d:Ge/TungstenRightCap${index}/STheta       = 0. deg
d:Ge/TungstenRightCap${index}/DTheta       = 90. deg
d:Ge/TungstenRightCap${index}/TransX       = 0. mm
d:Ge/TungstenRightCap${index}/TransY       = 0. mm
d:Ge/TungstenRightCap${index}/TransZ       = -1.75 mm
d:Ge/TungstenRightCap${index}/RotX         = 180. deg
d:Ge/TungstenRightCap${index}/RotY         = 0. deg
d:Ge/TungstenRightCap${index}/RotZ         = 0. deg
s:Ge/TungstenRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TungstenRightCap${index}/Color        = "grey"
b:Ge/TungstenRightCap${index}/IsParallel   = "T"
s:Ge/TungstenRightCap${index}/ParallelWorldName = "ActiveSourceWorld"

##### SHIELDING #####

s:Ge/ShieldingGeo${index}/Type              = "Group"
s:Ge/ShieldingGeo${index}/Parent            = "Best2301Seed${index}"
b:Ge/ShieldingGeo${index}/IsParallel        = "True"
s:Ge/ShieldingGeo${index}/ParallelWorldName = "ShieldingWorld"

#=====================
#Cylinder of Titanium
#=====================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumCylinder${index}/Material     = "Titanium"
d:Ge/TitaniumCylinder${index}/RMin         = 0.32 mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.40 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 180. deg
d:Ge/TitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/TitaniumCylinder${index}/HL           = 2.1 mm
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
d:Ge/TitaniumLeftCap${index}/RMin         = 0.32 mm
d:Ge/TitaniumLeftCap${index}/RMax         = 0.4 mm
d:Ge/TitaniumLeftCap${index}/SPhi         = 0. deg
d:Ge/TitaniumLeftCap${index}/DPhi         = 360. deg
d:Ge/TitaniumLeftCap${index}/STheta       = 0. deg
d:Ge/TitaniumLeftCap${index}/DTheta       = 90. deg
d:Ge/TitaniumLeftCap${index}/TransX       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransY       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransZ       = 2.1 mm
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
d:Ge/TitaniumRightCap${index}/RMin         = 0.32 mm
d:Ge/TitaniumRightCap${index}/RMax         = 0.4 mm
d:Ge/TitaniumRightCap${index}/SPhi         = 0. deg
d:Ge/TitaniumRightCap${index}/DPhi         = 360. deg
d:Ge/TitaniumRightCap${index}/STheta       = 0. deg
d:Ge/TitaniumRightCap${index}/DTheta       = 90. deg
d:Ge/TitaniumRightCap${index}/TransX       = 0. mm
d:Ge/TitaniumRightCap${index}/TransY       = 0. mm
d:Ge/TitaniumRightCap${index}/TransZ       = -2.1 mm
d:Ge/TitaniumRightCap${index}/RotX         = 180. deg
d:Ge/TitaniumRightCap${index}/RotY         = 0. deg
d:Ge/TitaniumRightCap${index}/RotZ         = 0. deg
s:Ge/TitaniumRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumRightCap${index}/Color        = "blue"
b:Ge/TitaniumRightCap${index}/IsParallel   = "T"
s:Ge/TitaniumRightCap${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Left cap of air 
#===============================

s:Ge/AirLeftCap${index}/Type         = "TsSphere"
s:Ge/AirLeftCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/AirLeftCap${index}/Material     = "G4_AIR"
d:Ge/AirLeftCap${index}/RMin         = 0. mm
d:Ge/AirLeftCap${index}/RMax         = 0.32 mm
d:Ge/AirLeftCap${index}/SPhi         = 0. deg
d:Ge/AirLeftCap${index}/DPhi         = 360. deg
d:Ge/AirLeftCap${index}/STheta       = 0. deg
d:Ge/AirLeftCap${index}/DTheta       = 90. deg
d:Ge/AirLeftCap${index}/TransX       = 0. mm
d:Ge/AirLeftCap${index}/TransY       = 0. mm
d:Ge/AirLeftCap${index}/TransZ       = 2.1 mm
d:Ge/AirLeftCap${index}/RotX         = 0. deg
d:Ge/AirLeftCap${index}/RotY         = 0. deg
d:Ge/AirLeftCap${index}/RotZ         = 0. deg
s:Ge/AirLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/AirLeftCap${index}/Color        = "white"
b:Ge/AirLeftCap${index}/IsParallel   = "T"
s:Ge/AirLeftCap${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Right cap of air 
#===============================

s:Ge/AirRightCap${index}/Type         = "TsSphere"
s:Ge/AirRightCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/AirRightCap${index}/Material     = "G4_AIR"
d:Ge/AirRightCap${index}/RMin         = 0. mm
d:Ge/AirRightCap${index}/RMax         = 0.32 mm
d:Ge/AirRightCap${index}/SPhi         = 0. deg
d:Ge/AirRightCap${index}/DPhi         = 360. deg
d:Ge/AirRightCap${index}/STheta       = 0. deg
d:Ge/AirRightCap${index}/DTheta       = 90. deg
d:Ge/AirRightCap${index}/TransX       = 0. mm
d:Ge/AirRightCap${index}/TransY       = 0. mm
d:Ge/AirRightCap${index}/TransZ       = -2.1 mm
d:Ge/AirRightCap${index}/RotX         = 180. deg
d:Ge/AirRightCap${index}/RotY         = 0. deg
d:Ge/AirRightCap${index}/RotZ         = 0. deg
s:Ge/AirRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/AirRightCap${index}/Color        = "white"
b:Ge/AirRightCap${index}/IsParallel   = "T"
s:Ge/AirRightCap${index}/ParallelWorldName = "ShieldingWorld"

#====================
#Dry Air cylinder
#====================

s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/DryAirCylinder${index}/Material     = "G4_AIR"
d:Ge/DryAirCylinder${index}/RMin         = 0. mm
d:Ge/DryAirCylinder${index}/RMax         = 0.32 mm
d:Ge/DryAirCylinder${index}/SPhi         = 0. deg
d:Ge/DryAirCylinder${index}/DPhi         = 360. deg
d:Ge/DryAirCylinder${index}/HL           = 2.1 mm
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
s:So/ActiveSource${index}/ActiveMaterial             = "MatOrganicMatrix"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

##### SPECTRUM #####
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 7 3.77 27.202 27.472 30.944 30.995 31.704 35.3922 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 7 0.149 0.401 0.740 0.0683 0.132 0.0380 0.0668
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 0.6269199 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed, index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def iodine125_best_2301_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
    geometry_parameters_multiseed_with_index = ''
    if phsp:
        phsp_sources = ''
        for index in range(number_of_seeds):
            phsp_sources += phsp_source(histories_per_seed, index)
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





