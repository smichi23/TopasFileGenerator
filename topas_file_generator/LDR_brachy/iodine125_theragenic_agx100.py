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
##### MATERIALS #####
sv:Ma/MatRadioactiveLayer/Components = 2 "Silver" "Iodine"
uv:Ma/MatRadioactiveLayer/Fractions  = 2 0.45946 0.54054
d:Ma/MatRadioactiveLayer/Density     = 5.675 g/cm3

sv:Ma/MatSilverRod/Components = 1 "Silver"
uv:Ma/MatSilverRod/Fractions  = 1 1
d:Ma/MatSilverRod/Density     = 10.49 g/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/TheragenicAgX${index}/Type   = "Group"
s:Ge/TheragenicAgX${index}/Parent = "World"
d:Ge/TheragenicAgX${index}/TransX = ${trans_x}
d:Ge/TheragenicAgX${index}/TransY = ${trans_y}
d:Ge/TheragenicAgX${index}/TransZ = ${trans_z}
d:Ge/TheragenicAgX${index}/RotX   = ${rot_x}
d:Ge/TheragenicAgX${index}/RotY   = ${rot_y}
d:Ge/TheragenicAgX${index}/RotZ   = ${rot_z}
b:Ge/TheragenicAgX${index}/IsParallel = "True"
s:Ge/TheragenicAgX${index}/ParallelWorldName = "SeedsWorld"

#=====================
#Cylinder of Titanium
#=====================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "TheragenicAgX${index}"
s:Ge/TitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/TitaniumCylinder${index}/RMin         = 0.35 mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.40 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 180. deg
d:Ge/TitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/TitaniumCylinder${index}/HL           = 1.85 mm
d:Ge/TitaniumCylinder${index}/TransX       = 0. mm
d:Ge/TitaniumCylinder${index}/TransY       = 0. mm
d:Ge/TitaniumCylinder${index}/TransZ       = 0. mm
d:Ge/TitaniumCylinder${index}/RotX         = 0. deg
d:Ge/TitaniumCylinder${index}/RotY         = 0. deg
d:Ge/TitaniumCylinder${index}/RotZ         = 0. deg
s:Ge/TitaniumCylinder${index}/Color        = "blue"
s:Ge/TitaniumCylinder${index}/DrawingStyle = "FullWireFrame"
b:Ge/TitaniumCylinder${index}/IsParallel   = "True"
s:Ge/TitaniumCylinder${index}/ParallelWorldName = "SeedsWorld"

#===============================
#Left half-sphere of Titanium 
#===============================

s:Ge/TitaniumLeftCap${index}/Type         = "TsSphere"
s:Ge/TitaniumLeftCap${index}/Parent       = "TheragenicAgX${index}"
s:Ge/TitaniumLeftCap${index}/Material     = "G4_Ti"
d:Ge/TitaniumLeftCap${index}/RMin         = 0. mm
d:Ge/TitaniumLeftCap${index}/RMax         = 0.4 mm
d:Ge/TitaniumLeftCap${index}/SPhi         = 0. deg
d:Ge/TitaniumLeftCap${index}/DPhi         = 360. deg
d:Ge/TitaniumLeftCap${index}/STheta       = 0. deg
d:Ge/TitaniumLeftCap${index}/DTheta       = 90. deg
d:Ge/TitaniumLeftCap${index}/TransX       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransY       = 0. mm
d:Ge/TitaniumLeftCap${index}/TransZ       = 1.85 mm
d:Ge/TitaniumLeftCap${index}/RotX         = 0. deg
d:Ge/TitaniumLeftCap${index}/RotY         = 0. deg
d:Ge/TitaniumLeftCap${index}/RotZ         = 0. deg
s:Ge/TitaniumLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumLeftCap${index}/Color        = "blue"
b:Ge/TitaniumLeftCap${index}/IsParallel   = "True"
s:Ge/TitaniumLeftCap${index}/ParallelWorldName = "SeedsWorld"

#================================
#Right half-sphere of titanium
#================================

s:Ge/TitaniumRightCap${index}/Type         = "TsSphere"
s:Ge/TitaniumRightCap${index}/Parent       = "TheragenicAgX${index}"
s:Ge/TitaniumRightCap${index}/Material     = "G4_Ti"
d:Ge/TitaniumRightCap${index}/RMin         = 0. mm
d:Ge/TitaniumRightCap${index}/RMax         = 0.4 mm
d:Ge/TitaniumRightCap${index}/SPhi         = 0. deg
d:Ge/TitaniumRightCap${index}/DPhi         = 360. deg
d:Ge/TitaniumRightCap${index}/STheta       = 0. deg
d:Ge/TitaniumRightCap${index}/DTheta       = 90. deg
d:Ge/TitaniumRightCap${index}/TransX       = 0. mm
d:Ge/TitaniumRightCap${index}/TransY       = 0. mm
d:Ge/TitaniumRightCap${index}/TransZ       = -1.85 mm
d:Ge/TitaniumRightCap${index}/RotX         = 180. deg
d:Ge/TitaniumRightCap${index}/RotY         = 0. deg
d:Ge/TitaniumRightCap${index}/RotZ         = 0. deg
s:Ge/TitaniumRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/TitaniumRightCap${index}/Color        = "blue"
b:Ge/TitaniumRightCap${index}/IsParallel   = "True"
s:Ge/TitaniumRightCap${index}/ParallelWorldName = "SeedsWorld"

#====================
#Dry Air cylinder
#====================

s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "TheragenicAgX${index}"
s:Ge/DryAirCylinder${index}/Material     = "G4_AIR"
d:Ge/DryAirCylinder${index}/RMin         = 0. mm
d:Ge/DryAirCylinder${index}/RMax         = 0.35 mm
d:Ge/DryAirCylinder${index}/SPhi         = 0. deg
d:Ge/DryAirCylinder${index}/DPhi         = 360. deg
d:Ge/DryAirCylinder${index}/HL           = 1.85 mm
d:Ge/DryAirCylinder${index}/TransX       = 0. mm
d:Ge/DryAirCylinder${index}/TransY       = 0. mm
d:Ge/DryAirCylinder${index}/TransZ       = 0. mm
d:Ge/DryAirCylinder${index}/RotX         = 0. deg
d:Ge/DryAirCylinder${index}/RotY         = 0. deg
d:Ge/DryAirCylinder${index}/RotZ         = 0. deg
s:Ge/DryAirCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/DryAirCylinder${index}/Color        = "white"
b:Ge/DryAirCylinder${index}/IsParallel   = "True"
s:Ge/DryAirCylinder${index}/ParallelWorldName = "SeedsWorld"

#========================
#Active Source of I_125.
#========================

s:Ge/ActiveSource${index}/Type         = "TsCylinder"
s:Ge/ActiveSource${index}/Parent       = "DryAirCylinder${index}"
s:Ge/ActiveSource${index}/Material     = "MatRadioactiveLayer"
d:Ge/ActiveSource${index}/RMin         = 0. mm
d:Ge/ActiveSource${index}/RMax         = 0.295 mm
d:Ge/ActiveSource${index}/SPhi         = 180. deg
d:Ge/ActiveSource${index}/DPhi         = 360. deg
d:Ge/ActiveSource${index}/HL           = 1.75 mm
d:Ge/ActiveSource${index}/TransX       = 0. mm
d:Ge/ActiveSource${index}/TransY       = 0. mm
d:Ge/ActiveSource${index}/TransZ       = 0. mm
d:Ge/ActiveSource${index}/RotX         = 0. deg
d:Ge/ActiveSource${index}/RotY         = 0. deg
d:Ge/ActiveSource${index}/RotZ         = 0. deg
s:Ge/ActiveSource${index}/Color        = "yellow"
s:Ge/ActiveSource${index}/DrawingStyle = "FullWireFrame"
b:Ge/ActiveSource${index}/IsParallel   = "True"
s:Ge/ActiveSource${index}/ParallelWorldName = "SeedsWorld"

#=====================
#Silver X-Ray Marquer
#=====================

s:Ge/SilverXRayMarker${index}/Type         = "TsCylinder"
s:Ge/SilverXRayMarker${index}/Parent       = "ActiveSource${index}"
s:Ge/SilverXRayMarker${index}/Material     = "MatSilverRod"
d:Ge/SilverXRayMarker${index}/RMin         = 0. mm
d:Ge/SilverXRayMarker${index}/RMax         = 0.293 mm
d:Ge/SilverXRayMarker${index}/SPhi         = 180. deg
d:Ge/SilverXRayMarker${index}/DPhi         = 360. deg
d:Ge/SilverXRayMarker${index}/HL           = 1.748 mm
d:Ge/SilverXRayMarker${index}/TransX       = 0. mm
d:Ge/SilverXRayMarker${index}/TransY       = 0. mm
d:Ge/SilverXRayMarker${index}/TransZ       = 0. mm
d:Ge/SilverXRayMarker${index}/RotX         = 0. deg
d:Ge/SilverXRayMarker${index}/RotY         = 0. deg
d:Ge/SilverXRayMarker${index}/RotZ         = 0. deg
s:Ge/SilverXRayMarker${index}/Color        = "red"
s:Ge/SilverXRayMarker${index}/DrawingStyle = "FullWireFrame"
b:Ge/SilverXRayMarker${index}/IsParallel   = "True"
s:Ge/SilverXRayMarker${index}/ParallelWorldName = "SeedsWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds = 1 "SeedsWorld"
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                      = "Volumetric"
s:So/ActiveSource${index}/Component                 = "ActiveSource${index}"
s:So/ActiveSource${index}/ActiveMaterial            = "MatRadioactiveLayer"
s:So/ActiveSource${index}/BeamParticle              = "gamma"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample = 1000000000
s:So/ActiveSource${index}/BeamEnergySpectrumType    = "Discrete"
ic:So/ActiveSource${index}/NumberOfHistoriesInRun   = ${histories_per_seed}

##### SPECTRUM ######
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 7 3.77 27.202 27.472 30.944 30.995 31.704 35.3922 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 7 0.149 0.401 0.740 0.0683 0.132 0.0380 0.0668
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 0.6269199 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def iodine125_theragenic_agx100_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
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


