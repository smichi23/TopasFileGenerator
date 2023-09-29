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
##### MATERIAL DEFINITION #####
sv:Ma/Graphite/Components = 1 "Carbon"
uv:Ma/Graphite/Fractions  = 1 1
d:Ma/Graphite/Density     = 2.09 g/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/Theraseed200Heavy${index}/Type   = "Group"
s:Ge/Theraseed200Heavy${index}/Parent = "World"
d:Ge/Theraseed200Heavy${index}/TransX = ${trans_x}
d:Ge/Theraseed200Heavy${index}/TransY = ${trans_y}
d:Ge/Theraseed200Heavy${index}/TransZ = ${trans_z}
d:Ge/Theraseed200Heavy${index}/RotX   = ${rot_x}
d:Ge/Theraseed200Heavy${index}/RotY   = ${rot_y}
d:Ge/Theraseed200Heavy${index}/RotZ   = ${rot_z}

##### SOURCE GEOMETRY #####

s:Ge/ActiveSourceGeometry${index}/Type              = "Group"
s:Ge/ActiveSourceGeometry${index}/Parent            = "Theraseed200Heavy${index}"
b:Ge/ActiveSourceGeometry${index}/IsParallel        = "True"
s:Ge/ActiveSourceGeometry${index}/ParallelWorldName = "ActiveSourceWorld"

#===========================
#Left pellet of graphite 
#===========================

s:Ge/LeftGraphitePellet${index}/Type         = "TsCylinder"
s:Ge/LeftGraphitePellet${index}/Parent       = "LeftPalladiumCoating${index}"
s:Ge/LeftGraphitePellet${index}/Material     = "Graphite"
d:Ge/LeftGraphitePellet${index}/RMin         = 0. mm
d:Ge/LeftGraphitePellet${index}/RMax         = 0.28 mm
d:Ge/LeftGraphitePellet${index}/SPhi         = 0. deg
d:Ge/LeftGraphitePellet${index}/DPhi         = 360. deg
d:Ge/LeftGraphitePellet${index}/HL           = 0.445 mm
d:Ge/LeftGraphitePellet${index}/TransX       = 0. mm
d:Ge/LeftGraphitePellet${index}/TransY       = 0. mm
d:Ge/LeftGraphitePellet${index}/TransZ       = 0. mm
d:Ge/LeftGraphitePellet${index}/RotX         = 0. deg
d:Ge/LeftGraphitePellet${index}/RotY         = 0. deg
d:Ge/LeftGraphitePellet${index}/RotZ         = 0. deg
s:Ge/LeftGraphitePellet${index}/Color        = "green"
s:Ge/LeftGraphitePellet${index}/DrawingStyle = "FullWireFrame"
b:Ge/LeftGraphitePellet${index}/IsParallel   = "True"
s:Ge/LeftGraphitePellet${index}/ParallelWorldName = "ActiveSourceWorld"

#===========================
#Right pellet of graphite 
#===========================

s:Ge/RightGraphitePellet${index}/Type         = "TsCylinder"
s:Ge/RightGraphitePellet${index}/Parent       = "RightPalladiumCoating${index}"
s:Ge/RightGraphitePellet${index}/Material     = "Graphite"
d:Ge/RightGraphitePellet${index}/RMin         = 0. mm
d:Ge/RightGraphitePellet${index}/RMax         = 0.28 mm
d:Ge/RightGraphitePellet${index}/SPhi         = 0. deg
d:Ge/RightGraphitePellet${index}/DPhi         = 360. deg
d:Ge/RightGraphitePellet${index}/HL           = 0.445 mm
d:Ge/RightGraphitePellet${index}/TransX       = 0. mm
d:Ge/RightGraphitePellet${index}/TransY       = 0. mm
d:Ge/RightGraphitePellet${index}/TransZ       = 0. mm
d:Ge/RightGraphitePellet${index}/RotX         = 0. deg
d:Ge/RightGraphitePellet${index}/RotY         = 0. deg
d:Ge/RightGraphitePellet${index}/RotZ         = 0. deg
s:Ge/RightGraphitePellet${index}/Color        = "green"
s:Ge/RightGraphitePellet${index}/DrawingStyle = "FullWireFrame"
b:Ge/RightGraphitePellet${index}/IsParallel   = "True"
s:Ge/RightGraphitePellet${index}/ParallelWorldName = "ActiveSourceWorld"

#===========================
#Left Heavy coating of palladium 
#===========================

s:Ge/LeftPalladiumCoating${index}/Type         = "TsCylinder"
s:Ge/LeftPalladiumCoating${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/LeftPalladiumCoating${index}/Material     = "G4_Pd"
d:Ge/LeftPalladiumCoating${index}/RMin         = 0. mm
d:Ge/LeftPalladiumCoating${index}/RMax         = 0.2905 mm
d:Ge/LeftPalladiumCoating${index}/SPhi         = 0. deg
d:Ge/LeftPalladiumCoating${index}/DPhi         = 360. deg
d:Ge/LeftPalladiumCoating${index}/HL           = 0.4555 mm
d:Ge/LeftPalladiumCoating${index}/TransX       = 0. mm
d:Ge/LeftPalladiumCoating${index}/TransY       = 0. mm
d:Ge/LeftPalladiumCoating${index}/TransZ       = 1.0575 mm
d:Ge/LeftPalladiumCoating${index}/RotX         = 0. deg
d:Ge/LeftPalladiumCoating${index}/RotY         = 0. deg
d:Ge/LeftPalladiumCoating${index}/RotZ         = 0. deg
s:Ge/LeftPalladiumCoating${index}/Color        = "red"
s:Ge/LeftPalladiumCoating${index}/DrawingStyle = "FullWireFrame"
b:Ge/LeftPalladiumCoating${index}/IsParallel   = "True"
s:Ge/LeftPalladiumCoating${index}/ParallelWorldName = "ActiveSourceWorld"

#===========================
#Right Heavy coating of palladium 
#===========================

s:Ge/RightPalladiumCoating${index}/Type         = "TsCylinder"
s:Ge/RightPalladiumCoating${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/RightPalladiumCoating${index}/Material     = "G4_Pd"
d:Ge/RightPalladiumCoating${index}/RMin         = 0. mm
d:Ge/RightPalladiumCoating${index}/RMax         = 0.2905 mm
d:Ge/RightPalladiumCoating${index}/SPhi         = 0. deg
d:Ge/RightPalladiumCoating${index}/DPhi         = 360. deg
d:Ge/RightPalladiumCoating${index}/HL           = 0.4555 mm
d:Ge/RightPalladiumCoating${index}/TransX       = 0. mm
d:Ge/RightPalladiumCoating${index}/TransY       = 0. mm
d:Ge/RightPalladiumCoating${index}/TransZ       = -1.0575 mm
d:Ge/RightPalladiumCoating${index}/RotX         = 0. deg
d:Ge/RightPalladiumCoating${index}/RotY         = 0. deg
d:Ge/RightPalladiumCoating${index}/RotZ         = 0. deg
s:Ge/RightPalladiumCoating${index}/Color        = "red"
s:Ge/RightPalladiumCoating${index}/DrawingStyle = "FullWireFrame"
b:Ge/RightPalladiumCoating${index}/IsParallel   = "True"
s:Ge/RightPalladiumCoating${index}/ParallelWorldName = "ActiveSourceWorld"

#===========================
#Lead marker
#===========================

s:Ge/LeadMarker${index}/Type         = "TsCylinder"
s:Ge/LeadMarker${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/LeadMarker${index}/Material     = "G4_Pb"
d:Ge/LeadMarker${index}/RMin         = 0. mm
d:Ge/LeadMarker${index}/RMax         = 0.255 mm
d:Ge/LeadMarker${index}/SPhi         = 0. deg
d:Ge/LeadMarker${index}/DPhi         = 360. deg
d:Ge/LeadMarker${index}/HL           = 0.545 mm
d:Ge/LeadMarker${index}/TransX       = 0. mm
d:Ge/LeadMarker${index}/TransY       = 0. mm
d:Ge/LeadMarker${index}/TransZ       = 0. mm
d:Ge/LeadMarker${index}/RotX         = 0. deg
d:Ge/LeadMarker${index}/RotY         = 0. deg
d:Ge/LeadMarker${index}/RotZ         = 0. deg
s:Ge/LeadMarker${index}/Color        = "brown"
s:Ge/LeadMarker${index}/DrawingStyle = "FullWireFrame"
b:Ge/LeadMarker${index}/IsParallel   = "True"
s:Ge/LeadMarker${index}/ParallelWorldName = "ActiveSourceWorld"

##### FILLING GEOMETRY #####

s:Ge/FillingGeometry${index}/Type              = "Group"
s:Ge/FillingGeometry${index}/Parent            = "Theraseed200Heavy${index}"
b:Ge/FillingGeometry${index}/IsParallel        = "True"
s:Ge/FillingGeometry${index}/ParallelWorldName = "FillingWorld"

#====================
#Dry Air cylinder
#====================

s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "FillingGeometry${index}"
s:Ge/DryAirCylinder${index}/Material     = "G4_AIR"
d:Ge/DryAirCylinder${index}/RMin         = 0. mm
d:Ge/DryAirCylinder${index}/RMax         = 0.357 mm
d:Ge/DryAirCylinder${index}/SPhi         = 0. deg
d:Ge/DryAirCylinder${index}/DPhi         = 360. deg
d:Ge/DryAirCylinder${index}/HL           = 1.916 mm
d:Ge/DryAirCylinder${index}/TransX       = 0. mm
d:Ge/DryAirCylinder${index}/TransY       = 0. mm
d:Ge/DryAirCylinder${index}/TransZ       = 0. mm
d:Ge/DryAirCylinder${index}/RotX         = 0. deg
d:Ge/DryAirCylinder${index}/RotY         = 0. deg
d:Ge/DryAirCylinder${index}/RotZ         = 0. deg
s:Ge/DryAirCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/DryAirCylinder${index}/Color        = "white"
b:Ge/DryAirCylinder${index}/IsParallel   = "True"
s:Ge/DryAirCylinder${index}/ParallelWorldName = "FillingWorld"

##### SHIELDING #####

s:Ge/ShieldingGeo${index}/Type              = "Group"
s:Ge/ShieldingGeo${index}/Parent            = "Theraseed200Heavy${index}"
d:Ge/ShieldingGeo${index}/TransZ            = 0 mm
b:Ge/ShieldingGeo${index}/IsParallel        = "True"
s:Ge/ShieldingGeo${index}/ParallelWorldName = "ShieldingWorld"

#===========================
#Center Cylinder of Titanium
#===========================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/TitaniumCylinder${index}/RMin         = 0.357 mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.413 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 0. deg
d:Ge/TitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/TitaniumCylinder${index}/HL           = 1.916 mm
d:Ge/TitaniumCylinder${index}/TransX       = 0. mm
d:Ge/TitaniumCylinder${index}/TransY       = 0. mm
d:Ge/TitaniumCylinder${index}/TransZ       = 0. mm
d:Ge/TitaniumCylinder${index}/RotX         = 0. deg
d:Ge/TitaniumCylinder${index}/RotY         = 0. deg
d:Ge/TitaniumCylinder${index}/RotZ         = 0. deg
s:Ge/TitaniumCylinder${index}/Color        = "blue"
s:Ge/TitaniumCylinder${index}/DrawingStyle = "FullWireFrame"
b:Ge/TitaniumCylinder${index}/IsParallel   = "True"
s:Ge/TitaniumCylinder${index}/ParallelWorldName = "ShieldingWorld"

#=========================
#Left cylinder of titanium
#=========================

s:Ge/LeftTitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/LeftTitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/LeftTitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/LeftTitaniumCylinder${index}/RMin         = 0.306 mm
d:Ge/LeftTitaniumCylinder${index}/RMax         = 0.413 mm
d:Ge/LeftTitaniumCylinder${index}/SPhi         = 0. deg
d:Ge/LeftTitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/LeftTitaniumCylinder${index}/HL           = 0.167 mm
d:Ge/LeftTitaniumCylinder${index}/TransX       = 0. mm
d:Ge/LeftTitaniumCylinder${index}/TransY       = 0. mm
d:Ge/LeftTitaniumCylinder${index}/TransZ       = 2.083 mm
d:Ge/LeftTitaniumCylinder${index}/RotX         = 0. deg
d:Ge/LeftTitaniumCylinder${index}/RotY         = 0. deg
d:Ge/LeftTitaniumCylinder${index}/RotZ         = 0. deg
s:Ge/LeftTitaniumCylinder${index}/Color        = "blue"
s:Ge/LeftTitaniumCylinder${index}/DrawingStyle = "FullWireFrame"
b:Ge/LeftTitaniumCylinder${index}/IsParallel   = "True"
s:Ge/LeftTitaniumCylinder${index}/ParallelWorldName = "ShieldingWorld"

#=========================
#Right cylinder of titanium
#=========================

s:Ge/RightTitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/RightTitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/RightTitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/RightTitaniumCylinder${index}/RMin         = 0.306 mm
d:Ge/RightTitaniumCylinder${index}/RMax         = 0.413 mm
d:Ge/RightTitaniumCylinder${index}/SPhi         = 0. deg
d:Ge/RightTitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/RightTitaniumCylinder${index}/HL           = 0.167 mm
d:Ge/RightTitaniumCylinder${index}/TransX       = 0. mm
d:Ge/RightTitaniumCylinder${index}/TransY       = 0. mm
d:Ge/RightTitaniumCylinder${index}/TransZ       = -2.083 mm
d:Ge/RightTitaniumCylinder${index}/RotX         = 0. deg
d:Ge/RightTitaniumCylinder${index}/RotY         = 0. deg
d:Ge/RightTitaniumCylinder${index}/RotZ         = 0. deg
s:Ge/RightTitaniumCylinder${index}/Color        = "blue"
s:Ge/RightTitaniumCylinder${index}/DrawingStyle = "FullWireFrame"
b:Ge/RightTitaniumCylinder${index}/IsParallel   = "True"
s:Ge/RightTitaniumCylinder${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Left half-sphere of Titanium 
#===============================

s:Ge/TitaniumLeftCap${index}/Type         = "TsSphere"
s:Ge/TitaniumLeftCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumLeftCap${index}/Material     = "G4_Ti"
d:Ge/TitaniumLeftCap${index}/RMin         = 0.306 mm
d:Ge/TitaniumLeftCap${index}/RMax         = 0.346 mm
d:Ge/TitaniumLeftCap${index}/SPhi         = 0. deg
d:Ge/TitaniumLeftCap${index}/DPhi         = 360. deg
d:Ge/TitaniumLeftCap${index}/STheta       = 0. deg
d:Ge/TitaniumLeftCap${index}/DTheta       = 90. deg
d:Ge/TitaniumLeftCap${index}/TransX       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransY       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransZ       = 1.916 mm
d:Ge/TitaniumLeftCap${index}/RotX         = 0. deg
d:Ge/TitaniumLeftCap${index}/RotY         = 180 deg
d:Ge/TitaniumLeftCap${index}/RotZ         = 0. deg
s:Ge/TitaniumLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumLeftCap${index}/Color        = "blue"
b:Ge/TitaniumLeftCap${index}/IsParallel   = "True"
s:Ge/TitaniumLeftCap${index}/ParallelWorldName = "ShieldingWorld"

#================================
#Right half-sphere of titanium
#================================

s:Ge/TitaniumRightCap${index}/Type         = "TsSphere"
s:Ge/TitaniumRightCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumRightCap${index}/Material     = "G4_Ti"
d:Ge/TitaniumRightCap${index}/RMin         = 0.306 mm
d:Ge/TitaniumRightCap${index}/RMax         = 0.346 mm
d:Ge/TitaniumRightCap${index}/SPhi         = 0. deg
d:Ge/TitaniumRightCap${index}/DPhi         = 360. deg
d:Ge/TitaniumRightCap${index}/STheta       = 0. deg
d:Ge/TitaniumRightCap${index}/DTheta       = 90. deg
d:Ge/TitaniumRightCap${index}/TransX       = 0. mm
d:Ge/TitaniumRightCap${index}/TransY       = 0. mm
d:Ge/TitaniumRightCap${index}/TransZ       = -1.916 mm
d:Ge/TitaniumRightCap${index}/RotX         = 0 deg
d:Ge/TitaniumRightCap${index}/RotY         = 0. deg
d:Ge/TitaniumRightCap${index}/RotZ         = 0. deg
s:Ge/TitaniumRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumRightCap${index}/Color        = "blue"
b:Ge/TitaniumRightCap${index}/IsParallel   = "True"
s:Ge/TitaniumRightCap${index}/ParallelWorldName = "ShieldingWorld"

#========================================
#Left half-sphere of environment material 
#========================================

s:Ge/EnvironmentLeftCap${index}/Type         = "TsSphere"
s:Ge/EnvironmentLeftCap${index}/Parent       = "ShieldingGeo${index}"
d:Ge/EnvironmentLeftCap${index}/RMin         = 0. mm
d:Ge/EnvironmentLeftCap${index}/RMax         = 0.306 mm
d:Ge/EnvironmentLeftCap${index}/SPhi         = 0. deg
d:Ge/EnvironmentLeftCap${index}/DPhi         = 360. deg
d:Ge/EnvironmentLeftCap${index}/STheta       = 0. deg
d:Ge/EnvironmentLeftCap${index}/DTheta       = 90. deg
d:Ge/EnvironmentLeftCap${index}/TransX       = 0. mm
d:Ge/EnvironmentLeftCap${index}/TransY       = 0. mm
d:Ge/EnvironmentLeftCap${index}/TransZ       = 1.916 mm
d:Ge/EnvironmentLeftCap${index}/RotX         = 0. deg
d:Ge/EnvironmentLeftCap${index}/RotY         = 180 deg
d:Ge/EnvironmentLeftCap${index}/RotZ         = 0. deg
s:Ge/EnvironmentLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/EnvironmentLeftCap${index}/Color        = "grey"
b:Ge/EnvironmentLeftCap${index}/IsParallel   = "True"
s:Ge/EnvironmentLeftCap${index}/ParallelWorldName = "ShieldingWorld"

#=========================================
#Right half-sphere of environment material
#=========================================

s:Ge/EnvironmentRightCap${index}/Type         = "TsSphere"
s:Ge/EnvironmentRightCap${index}/Parent       = "ShieldingGeo${index}"
d:Ge/EnvironmentRightCap${index}/RMin         = 0. mm
d:Ge/EnvironmentRightCap${index}/RMax         = 0.306 mm
d:Ge/EnvironmentRightCap${index}/SPhi         = 0. deg
d:Ge/EnvironmentRightCap${index}/DPhi         = 360. deg
d:Ge/EnvironmentRightCap${index}/STheta       = 0. deg
d:Ge/EnvironmentRightCap${index}/DTheta       = 90. deg
d:Ge/EnvironmentRightCap${index}/TransX       = 0. mm
d:Ge/EnvironmentRightCap${index}/TransY       = 0. mm
d:Ge/EnvironmentRightCap${index}/TransZ       = -1.916 mm
d:Ge/EnvironmentRightCap${index}/RotX         = 0 deg
d:Ge/EnvironmentRightCap${index}/RotY         = 0. deg
d:Ge/EnvironmentRightCap${index}/RotZ         = 0. deg
s:Ge/EnvironmentRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/EnvironmentRightCap${index}/Color        = "grey"
b:Ge/EnvironmentRightCap${index}/IsParallel   = "True"
s:Ge/EnvironmentRightCap${index}/ParallelWorldName = "ShieldingWorld"
""")

CAPS_MATERIALS_WITH_INDEX = Template("""
##### Extra parameters for Theraseed200 models
##### User can define the material of both caps
s:Ge/EnvironmentRightCap${index}/Material = ${material}
s:Ge/EnvironmentLeftCap${index}/Material  = ${material}
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds =  3 "FillingWorld" "ShieldingWorld" "ActiveSourceWorld"
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "ActiveSourceGeometry${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "G4_Pd"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

##### SPECTRUM #####
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 15 2.7 20.074 20.216 22.699 22.724 23.172 39.748 53.29 62.41 241.88 294.98 317.72 357.45 443.79 497.08 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 15 0.0873 0.224 0.425 0.0354 0.0685 0.0164 0.000683 0.0000003 0.0000104 0.000000005 0.000028 0.00000015 0.000221 0.00000015 0.0000396
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 1.16607197 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed, index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def cap_materials(material, index):
    return CAPS_MATERIALS_WITH_INDEX.substitute(material=material, index=index)


def palladium103_theraseed200_heavy_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', cap_material='"Vacuum"', phsp = False):
    geometry_parameters_multiseed_with_index = ''
    if phsp:
        phsp_sources = ''
        for index in range(number_of_seeds):
            phsp_sources += phsp_source(histories_per_seed, index)
            geometry_with_cap_materials = SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                              trans_x=str(positions_in_cm_x[index])+' cm',
                                                                              trans_y=str(positions_in_cm_y[index])+' cm',
                                                                              trans_z=str(positions_in_cm_z[index])+' cm',
                                                                              rot_x='0.0 deg',
                                                                              rot_y='0.0 deg',
                                                                              rot_z='0.0 deg') + cap_materials(cap_material, index)

            geometry_parameters_multiseed_with_index += geometry_with_cap_materials

        return MATERIALS + geometry_parameters_multiseed_with_index + phsp_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

    else:
        volumetric_sources = ''
        for index in range(number_of_seeds):
            volumetric_sources += volumetric_source(histories_per_seed,index)
            geometry_with_cap_materials = SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                              trans_x=str(positions_in_cm_x[index]) + ' cm',
                                                                              trans_y=str(positions_in_cm_y[index]) + ' cm',
                                                                              trans_z=str(positions_in_cm_z[index]) + ' cm',
                                                                              rot_x='0.0 deg',
                                                                              rot_y='0.0 deg',
                                                                              rot_z='0.0 deg') + cap_materials(cap_material, index)

            geometry_parameters_multiseed_with_index += geometry_with_cap_materials

        return MATERIALS + geometry_parameters_multiseed_with_index + volumetric_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

