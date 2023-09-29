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

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/IAPd103ASeed${index}/Type   = "Group"
s:Ge/IAPd103ASeed${index}/Parent = "World"
d:Ge/IAPd103ASeed${index}/TransX = ${trans_x}
d:Ge/IAPd103ASeed${index}/TransY = ${trans_y}
d:Ge/IAPd103ASeed${index}/TransZ = ${trans_z}
d:Ge/IAPd103ASeed${index}/RotX   = ${rot_x}
d:Ge/IAPd103ASeed${index}/RotY   = ${rot_y}
d:Ge/IAPd103ASeed${index}/RotZ   = ${rot_z}


##### SOURCE GEOMETRY #####

s:Ge/ActiveSourceGeometry${index}/Type              = "Group"
s:Ge/ActiveSourceGeometry${index}/Parent            = "IAPd103ASeed${index}"
b:Ge/ActiveSourceGeometry${index}/IsParallel        = "True"
s:Ge/ActiveSourceGeometry${index}/ParallelWorldName = "ActiveSourceWorld"

#=====================
#Polystyrene bead mid left
#=====================

s:Ge/PolystyreneSphereMidLeft${index}/Type         = "TsSphere"
s:Ge/PolystyreneSphereMidLeft${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/PolystyreneSphereMidLeft${index}/Material     = "G4_POLYSTYRENE"
d:Ge/PolystyreneSphereMidLeft${index}/RMin         = 0. mm
d:Ge/PolystyreneSphereMidLeft${index}/RMax         = 0.25 mm
d:Ge/PolystyreneSphereMidLeft${index}/SPhi         = 0. deg
d:Ge/PolystyreneSphereMidLeft${index}/DPhi         = 360. deg
d:Ge/PolystyreneSphereMidLeft${index}/STheta       = 0. deg
d:Ge/PolystyreneSphereMidLeft${index}/DTheta       = 180. deg
d:Ge/PolystyreneSphereMidLeft${index}/TransX       = 0. mm
d:Ge/PolystyreneSphereMidLeft${index}/TransY       = 0. mm
d:Ge/PolystyreneSphereMidLeft${index}/TransZ       = 0.968 mm
d:Ge/PolystyreneSphereMidLeft${index}/RotX         = 0. deg
d:Ge/PolystyreneSphereMidLeft${index}/RotY         = 0. deg
d:Ge/PolystyreneSphereMidLeft${index}/RotZ         = 0. deg
s:Ge/PolystyreneSphereMidLeft${index}/DrawingStyle = "FullWireFrame"
s:Ge/PolystyreneSphereMidLeft${index}/Color        = "green"
b:Ge/PolystyreneSphereMidLeft${index}/IsParallel   = "T"
s:Ge/PolystyreneSphereMidLeft${index}/ParallelWorldName = "ActiveSourceWorld"

#========================
#Polystyrene bead mid right
#========================

s:Ge/PolystyreneSphereMidRight${index}/Type         = "TsSphere"
s:Ge/PolystyreneSphereMidRight${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/PolystyreneSphereMidRight${index}/Material     = "G4_POLYSTYRENE"
d:Ge/PolystyreneSphereMidRight${index}/RMin         = 0. mm
d:Ge/PolystyreneSphereMidRight${index}/RMax         = 0.25 mm
d:Ge/PolystyreneSphereMidRight${index}/SPhi         = 0. deg
d:Ge/PolystyreneSphereMidRight${index}/DPhi         = 360. deg
d:Ge/PolystyreneSphereMidRight${index}/STheta       = 0. deg
d:Ge/PolystyreneSphereMidRight${index}/DTheta       = 180. deg
d:Ge/PolystyreneSphereMidRight${index}/TransX       = 0. mm
d:Ge/PolystyreneSphereMidRight${index}/TransY       = 0. mm
d:Ge/PolystyreneSphereMidRight${index}/TransZ       = -0.968 mm
d:Ge/PolystyreneSphereMidRight${index}/RotX         = 0. deg
d:Ge/PolystyreneSphereMidRight${index}/RotY         = 0. deg
d:Ge/PolystyreneSphereMidRight${index}/RotZ         = 0. deg
s:Ge/PolystyreneSphereMidRight${index}/DrawingStyle = "FullWireFrame"
s:Ge/PolystyreneSphereMidRight${index}/Color        = "green"
b:Ge/PolystyreneSphereMidRight${index}/IsParallel   = "T"
s:Ge/PolystyreneSphereMidRight${index}/ParallelWorldName = "ActiveSourceWorld"

#=====================
#Polystyrene bead far left
#=====================

s:Ge/PolystyreneSphereFarLeft${index}/Type         = "TsSphere"
s:Ge/PolystyreneSphereFarLeft${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/PolystyreneSphereFarLeft${index}/Material     = "G4_POLYSTYRENE"
d:Ge/PolystyreneSphereFarLeft${index}/RMin         = 0. mm
d:Ge/PolystyreneSphereFarLeft${index}/RMax         = 0.25 mm
d:Ge/PolystyreneSphereFarLeft${index}/SPhi         = 0. deg
d:Ge/PolystyreneSphereFarLeft${index}/DPhi         = 360. deg
d:Ge/PolystyreneSphereFarLeft${index}/STheta       = 0. deg
d:Ge/PolystyreneSphereFarLeft${index}/DTheta       = 180. deg
d:Ge/PolystyreneSphereFarLeft${index}/TransX       = 0. mm
d:Ge/PolystyreneSphereFarLeft${index}/TransY       = 0. mm
d:Ge/PolystyreneSphereFarLeft${index}/TransZ       = 1.56 mm
d:Ge/PolystyreneSphereFarLeft${index}/RotX         = 0. deg
d:Ge/PolystyreneSphereFarLeft${index}/RotY         = 0. deg
d:Ge/PolystyreneSphereFarLeft${index}/RotZ         = 0. deg
s:Ge/PolystyreneSphereFarLeft${index}/DrawingStyle = "FullWireFrame"
s:Ge/PolystyreneSphereFarLeft${index}/Color        = "green"
b:Ge/PolystyreneSphereFarLeft${index}/IsParallel   = "T"
s:Ge/PolystyreneSphereFarLeft${index}/ParallelWorldName = "ActiveSourceWorld"

#========================
#Polystyrene bead far right
#========================

s:Ge/PolystyreneSphereFarRight${index}/Type         = "TsSphere"
s:Ge/PolystyreneSphereFarRight${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/PolystyreneSphereFarRight${index}/Material     = "G4_POLYSTYRENE"
d:Ge/PolystyreneSphereFarRight${index}/RMin         = 0. mm
d:Ge/PolystyreneSphereFarRight${index}/RMax         = 0.25 mm
d:Ge/PolystyreneSphereFarRight${index}/SPhi         = 0. deg
d:Ge/PolystyreneSphereFarRight${index}/DPhi         = 360. deg
d:Ge/PolystyreneSphereFarRight${index}/STheta       = 0. deg
d:Ge/PolystyreneSphereFarRight${index}/DTheta       = 180. deg
d:Ge/PolystyreneSphereFarRight${index}/TransX       = 0. mm
d:Ge/PolystyreneSphereFarRight${index}/TransY       = 0. mm
d:Ge/PolystyreneSphereFarRight${index}/TransZ       = -1.56 mm
d:Ge/PolystyreneSphereFarRight${index}/RotX         = 0. deg
d:Ge/PolystyreneSphereFarRight${index}/RotY         = 0. deg
d:Ge/PolystyreneSphereFarRight${index}/RotZ         = 0. deg
s:Ge/PolystyreneSphereFarRight${index}/DrawingStyle = "FullWireFrame"
s:Ge/PolystyreneSphereFarRight${index}/Color        = "green"
b:Ge/PolystyreneSphereFarRight${index}/IsParallel   = "T"
s:Ge/PolystyreneSphereFarRight${index}/ParallelWorldName = "ActiveSourceWorld"

#====================
#Silver marker
#====================

s:Ge/SilverMarker${index}/Type         = "TsCylinder"
s:Ge/SilverMarker${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SilverMarker${index}/Material     = "G4_Ag"
d:Ge/SilverMarker${index}/RMin         = 0. mm
d:Ge/SilverMarker${index}/RMax         = 0.25 mm
d:Ge/SilverMarker${index}/SPhi         = 0. deg
d:Ge/SilverMarker${index}/DPhi         = 360. deg
d:Ge/SilverMarker${index}/HL           = 0.625 mm
d:Ge/SilverMarker${index}/TransX       = 0. mm
d:Ge/SilverMarker${index}/TransY       = 0. mm
d:Ge/SilverMarker${index}/TransZ       = 0. mm
d:Ge/SilverMarker${index}/RotX         = 0. deg
d:Ge/SilverMarker${index}/RotY         = 0. deg
d:Ge/SilverMarker${index}/RotZ         = 0. deg
s:Ge/SilverMarker${index}/DrawingStyle = "FullWireFrame"
s:Ge/SilverMarker${index}/Color        = "grey"
b:Ge/SilverMarker${index}/IsParallel   = "True"
s:Ge/SilverMarker${index}/ParallelWorldName = "ActiveSourceWorld"

##### SHIELDING #####

s:Ge/ShieldingGeo${index}/Type              = "Group"
s:Ge/ShieldingGeo${index}/Parent            = "IAPd103ASeed${index}"
b:Ge/ShieldingGeo${index}/IsParallel        = "True"
s:Ge/ShieldingGeo${index}/ParallelWorldName = "ShieldingWorld"

#====================
#Dry Air cylinder
#====================

s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "ShieldingGeo${index}"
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
s:Ge/DryAirCylinder${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Left cap of air 
#===============================

s:Ge/LeftAirCap${index}/Type             = "G4Paraboloid"
s:Ge/LeftAirCap${index}/Parent           = "TitaniumLeftCap${index}"
s:Ge/LeftAirCap${index}/Material         = "G4_AIR"
d:Ge/LeftAirCap${index}/TransX           = 0 mm
d:Ge/LeftAirCap${index}/TransY           = 0 mm
d:Ge/LeftAirCap${index}/TransZ           = 0.025 mm
d:Ge/LeftAirCap${index}/RotX             = 0 deg
d:Ge/LeftAirCap${index}/RotY             = 180 deg
d:Ge/LeftAirCap${index}/RotZ             = 0 deg
d:Ge/LeftAirCap${index}/HLZ              = 0.025 mm
d:Ge/LeftAirCap${index}/R1               = 0 mm
d:Ge/LeftAirCap${index}/R2               = 0.35 mm
s:Ge/LeftAirCap${index}/Color            = "white"
s:Ge/LeftAirCap${index}/DrawingStyle     = "FullWireFrame"
b:Ge/LeftAirCap${index}/IsParallel       = "True"
s:Ge/LeftAirCap${index}/ParallelWorldName = "ShieldingWorld"

#================================
#Right cap of air
#================================

s:Ge/RightAirCap${index}/Type             = "G4Paraboloid"
s:Ge/RightAirCap${index}/Parent           = "TitaniumRightCap${index}"
s:Ge/RightAirCap${index}/Material         = "G4_AIR"
d:Ge/RightAirCap${index}/TransX           = 0 mm
d:Ge/RightAirCap${index}/TransY           = 0 mm
d:Ge/RightAirCap${index}/TransZ           = 0.025 mm
d:Ge/RightAirCap${index}/RotX             = 0 deg
d:Ge/RightAirCap${index}/RotY             = 180 deg
d:Ge/RightAirCap${index}/RotZ             = 0 deg
d:Ge/RightAirCap${index}/HLZ              = 0.025 mm
d:Ge/RightAirCap${index}/R1               = 0 mm
d:Ge/RightAirCap${index}/R2               = 0.35 mm
s:Ge/RightAirCap${index}/Color            = "white"
s:Ge/RightAirCap${index}/DrawingStyle     = "FullWireFrame"
b:Ge/RightAirCap${index}/IsParallel       = "True"
s:Ge/RightAirCap${index}/ParallelWorldName = "ShieldingWorld"

#=====================
#Cylinder of Titanium
#=====================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/TitaniumCylinder${index}/RMin         = 0.35 mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.40 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 0. deg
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
s:Ge/TitaniumCylinder${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Left half-sphere of Titanium 
#===============================

s:Ge/TitaniumLeftCap${index}/Type         = "TsSphere"
s:Ge/TitaniumLeftCap${index}/Parent       = "ShieldingGeo${index}"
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
s:Ge/TitaniumLeftCap${index}/ParallelWorldName = "ShieldingWorld"

#================================
#Right half-sphere of titanium
#================================

s:Ge/TitaniumRightCap${index}/Type         = "TsSphere"
s:Ge/TitaniumRightCap${index}/Parent       = "ShieldingGeo${index}"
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
s:Ge/TitaniumRightCap${index}/ParallelWorldName = "ShieldingWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds =  2 "ShieldingWorld" "ActiveSourceWorld"
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "ActiveSourceGeometry${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "G4_POLYSTYRENE"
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


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def palladium103_ia_pd103a_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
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

        return geometry_parameters_multiseed_with_index + phsp_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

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

        return geometry_parameters_multiseed_with_index + volumetric_sources + SEED_EXTRA_PARAMETERS_NO_INDEX



