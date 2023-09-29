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
sv:Ma/MatSilverRod/Components = 1 "Silver"
uv:Ma/MatSilverRod/Fractions  = 1 1
d:Ma/MatSilverRod/Density     = 10.5 g/cm3

sv:Ma/MatRadioactiveLayer/Components = 1 "Iodine"
uv:Ma/MatRadioactiveLayer/Fractions  = 1 1
d:Ma/MatRadioactiveLayer/Density     = 4.93 g/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/SL125Seed${index}/Type   = "Group"
s:Ge/SL125Seed${index}/Parent = "World"
d:Ge/SL125Seed${index}/TransX = ${trans_x}
d:Ge/SL125Seed${index}/TransY = ${trans_y}
d:Ge/SL125Seed${index}/TransZ = ${trans_z}
d:Ge/SL125Seed${index}/RotX   = ${rot_x}
d:Ge/SL125Seed${index}/RotY   = ${rot_y}
d:Ge/SL125Seed${index}/RotZ   = ${rot_z}

##### SOURCE GEOMETRY #####

s:Ge/ActiveSourceGeometry${index}/Type              = "Group"
s:Ge/ActiveSourceGeometry${index}/Parent            = "SL125Seed${index}"
b:Ge/ActiveSourceGeometry${index}/IsParallel        = "True"
s:Ge/ActiveSourceGeometry${index}/ParallelWorldName = "ActiveSourceWorld"

========================
#125I sphere layer center
#========================

s:Ge/SphereLayerCenter${index}/Type         = "TsSphere"
s:Ge/SphereLayerCenter${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SphereLayerCenter${index}/Material     = "MatRadioactiveLayer"
d:Ge/SphereLayerCenter${index}/RMin         = 0.249 mm
d:Ge/SphereLayerCenter${index}/RMax         = 0.25 mm
d:Ge/SphereLayerCenter${index}/SPhi         = 0. deg
d:Ge/SphereLayerCenter${index}/DPhi         = 360. deg
d:Ge/SphereLayerCenter${index}/STheta       = 0. deg
d:Ge/SphereLayerCenter${index}/DTheta       = 180. deg
d:Ge/SphereLayerCenter${index}/TransX       = 0. mm
d:Ge/SphereLayerCenter${index}/TransY       = 0. mm
d:Ge/SphereLayerCenter${index}/TransZ       = 0. mm
d:Ge/SphereLayerCenter${index}/RotX         = 0. deg
d:Ge/SphereLayerCenter${index}/RotY         = 0. deg
d:Ge/SphereLayerCenter${index}/RotZ         = 0. deg
s:Ge/SphereLayerCenter${index}/DrawingStyle = "FullWireFrame"
s:Ge/SphereLayerCenter${index}/Color        = "yellow"
b:Ge/SphereLayerCenter${index}/IsParallel   = "T"
s:Ge/SphereLayerCenter${index}/ParallelWorldName = "ActiveSourceWorld"

#========================
#125I sphere layer mid right
#========================

s:Ge/SphereLayerMidRight${index}/Type         = "TsSphere"
s:Ge/SphereLayerMidRight${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SphereLayerMidRight${index}/Material     = "MatRadioactiveLayer"
d:Ge/SphereLayerMidRight${index}/RMin         = 0.249 mm
d:Ge/SphereLayerMidRight${index}/RMax         = 0.25 mm
d:Ge/SphereLayerMidRight${index}/SPhi         = 0. deg
d:Ge/SphereLayerMidRight${index}/DPhi         = 360. deg
d:Ge/SphereLayerMidRight${index}/STheta       = 0. deg
d:Ge/SphereLayerMidRight${index}/DTheta       = 180. deg
d:Ge/SphereLayerMidRight${index}/TransX       = 0. mm
d:Ge/SphereLayerMidRight${index}/TransY       = 0. mm
d:Ge/SphereLayerMidRight${index}/TransZ       = -0.6 mm
d:Ge/SphereLayerMidRight${index}/RotX         = 0. deg
d:Ge/SphereLayerMidRight${index}/RotY         = 0. deg
d:Ge/SphereLayerMidRight${index}/RotZ         = 0. deg
s:Ge/SphereLayerMidRight${index}/DrawingStyle = "FullWireFrame"
s:Ge/SphereLayerMidRight${index}/Color        = "yellow"
b:Ge/SphereLayerMidRight${index}/IsParallel   = "True"
s:Ge/SphereLayerMidRight${index}/ParallelWorldName = "ActiveSourceWorld"

#========================
#125I sphere layer far right
#========================

s:Ge/SphereLayerFarRight${index}/Type         = "TsSphere"
s:Ge/SphereLayerFarRight${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SphereLayerFarRight${index}/Material     = "MatRadioactiveLayer"
d:Ge/SphereLayerFarRight${index}/RMin         = 0.249 mm
d:Ge/SphereLayerFarRight${index}/RMax         = 0.25 mm
d:Ge/SphereLayerFarRight${index}/SPhi         = 0. deg
d:Ge/SphereLayerFarRight${index}/DPhi         = 360. deg
d:Ge/SphereLayerFarRight${index}/STheta       = 0. deg
d:Ge/SphereLayerFarRight${index}/DTheta       = 180. deg
d:Ge/SphereLayerFarRight${index}/TransX       = 0. mm
d:Ge/SphereLayerFarRight${index}/TransY       = 0. mm
d:Ge/SphereLayerFarRight${index}/TransZ       = -1.2 mm
d:Ge/SphereLayerFarRight${index}/RotX         = 0. deg
d:Ge/SphereLayerFarRight${index}/RotY         = 0. deg
d:Ge/SphereLayerFarRight${index}/RotZ         = 0. deg
s:Ge/SphereLayerFarRight${index}/DrawingStyle = "FullWireFrame"
s:Ge/SphereLayerFarRight${index}/Color        = "yellow"
b:Ge/SphereLayerFarRight${index}/IsParallel   = "True"
s:Ge/SphereLayerFarRight${index}/ParallelWorldName = "ActiveSourceWorld"

#========================
#125I sphere layer mid left
#========================

s:Ge/SphereLayerMidLeft${index}/Type         = "TsSphere"
s:Ge/SphereLayerMidLeft${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SphereLayerMidLeft${index}/Material     = "MatRadioactiveLayer"
d:Ge/SphereLayerMidLeft${index}/RMin         = 0.249 mm
d:Ge/SphereLayerMidLeft${index}/RMax         = 0.25 mm
d:Ge/SphereLayerMidLeft${index}/SPhi         = 0. deg
d:Ge/SphereLayerMidLeft${index}/DPhi         = 360. deg
d:Ge/SphereLayerMidLeft${index}/STheta       = 0. deg
d:Ge/SphereLayerMidLeft${index}/DTheta       = 180. deg
d:Ge/SphereLayerMidLeft${index}/TransX       = 0. mm
d:Ge/SphereLayerMidLeft${index}/TransY       = 0. mm
d:Ge/SphereLayerMidLeft${index}/TransZ       = 0.6 mm
d:Ge/SphereLayerMidLeft${index}/RotX         = 0. deg
d:Ge/SphereLayerMidLeft${index}/RotY         = 0. deg
d:Ge/SphereLayerMidLeft${index}/RotZ         = 0. deg
s:Ge/SphereLayerMidLeft${index}/DrawingStyle = "FullWireFrame"
s:Ge/SphereLayerMidLeft${index}/Color        = "yellow"
b:Ge/SphereLayerMidLeft${index}/IsParallel   = "True"
s:Ge/SphereLayerMidLeft${index}/ParallelWorldName = "ActiveSourceWorld"

#========================
#125I sphere layer far left
#========================

s:Ge/SphereLayerFarLeft${index}/Type         = "TsSphere"
s:Ge/SphereLayerFarLeft${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SphereLayerFarLeft${index}/Material     = "MatRadioactiveLayer"
d:Ge/SphereLayerFarLeft${index}/RMin         = 0.249 mm
d:Ge/SphereLayerFarLeft${index}/RMax         = 0.25 mm
d:Ge/SphereLayerFarLeft${index}/SPhi         = 0. deg
d:Ge/SphereLayerFarLeft${index}/DPhi         = 360. deg
d:Ge/SphereLayerFarLeft${index}/STheta       = 0. deg
d:Ge/SphereLayerFarLeft${index}/DTheta       = 180. deg
d:Ge/SphereLayerFarLeft${index}/TransX       = 0. mm
d:Ge/SphereLayerFarLeft${index}/TransY       = 0. mm
d:Ge/SphereLayerFarLeft${index}/TransZ       = 1.2 mm
d:Ge/SphereLayerFarLeft${index}/RotX         = 0. deg
d:Ge/SphereLayerFarLeft${index}/RotY         = 0. deg
d:Ge/SphereLayerFarLeft${index}/RotZ         = 0. deg
s:Ge/SphereLayerFarLeft${index}/DrawingStyle = "FullWireFrame"
s:Ge/SphereLayerFarLeft${index}/Color        = "yellow"
b:Ge/SphereLayerFarLeft${index}/IsParallel   = "True"
s:Ge/SphereLayerFarLeft${index}/ParallelWorldName = "ActiveSourceWorld"

#==================
#Silver bead center
#==================

s:Ge/SBC${index}/Type         = "TsSphere"
s:Ge/SBC${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SBC${index}/Material     = "MatSilverRod"
d:Ge/SBC${index}/RMin         = 0. mm
d:Ge/SBC${index}/RMax         = 0.249 mm
d:Ge/SBC${index}/SPhi         = 0. deg
d:Ge/SBC${index}/DPhi         = 360. deg
d:Ge/SBC${index}/STheta       = 0. deg
d:Ge/SBC${index}/DTheta       = 180. deg
d:Ge/SBC${index}/TransX       = 0. mm
d:Ge/SBC${index}/TransY       = 0. mm
d:Ge/SBC${index}/TransZ       = 0. mm
d:Ge/SBC${index}/RotX         = 0. deg
d:Ge/SBC${index}/RotY         = 0. deg
d:Ge/SBC${index}/RotZ         = 0. deg
s:Ge/SBC${index}/DrawingStyle = "FullWireFrame"
s:Ge/SBC${index}/Color        = "red"
b:Ge/SBC${index}/IsParallel   = "True"
s:Ge/SBC${index}/ParallelWorldName = "ActiveSourceWorld"

#=====================
#Silver bead mid right
#=====================

s:Ge/SBmR${index}/Type         = "TsSphere"
s:Ge/SBmR${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SBmR${index}/Material     = "MatSilverRod"
d:Ge/SBmR${index}/RMin         = 0. mm
d:Ge/SBmR${index}/RMax         = 0.249 mm
d:Ge/SBmR${index}/SPhi         = 0. deg
d:Ge/SBmR${index}/DPhi         = 360. deg
d:Ge/SBmR${index}/STheta       = 0. deg
d:Ge/SBmR${index}/DTheta       = 180. deg
d:Ge/SBmR${index}/TransX       = 0. mm
d:Ge/SBmR${index}/TransY       = 0. mm
d:Ge/SBmR${index}/TransZ       = -0.6 mm
d:Ge/SBmR${index}/RotX         = 0. deg
d:Ge/SBmR${index}/RotY         = 0. deg
d:Ge/SBmR${index}/RotZ         = 0. deg
s:Ge/SBmR${index}/DrawingStyle = "FullWireFrame"
s:Ge/SBmR${index}/Color        = "red"
b:Ge/SBmR${index}/IsParallel   = "True"
s:Ge/SBmR${index}/ParallelWorldName = "ActiveSourceWorld"

#=====================
#Silver bead far right
#=====================

s:Ge/SBfR${index}/Type         = "TsSphere"
s:Ge/SBfR${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SBfR${index}/Material     = "MatSilverRod"
d:Ge/SBfR${index}/RMin         = 0. mm
d:Ge/SBfR${index}/RMax         = 0.249 mm
d:Ge/SBfR${index}/SPhi         = 0. deg
d:Ge/SBfR${index}/DPhi         = 360. deg
d:Ge/SBfR${index}/STheta       = 0. deg
d:Ge/SBfR${index}/DTheta       = 180. deg
d:Ge/SBfR${index}/TransX       = 0. mm
d:Ge/SBfR${index}/TransY       = 0. mm
d:Ge/SBfR${index}/TransZ       = -1.2 mm
d:Ge/SBfR${index}/RotX         = 0. deg
d:Ge/SBfR${index}/RotY         = 0. deg
d:Ge/SBfR${index}/RotZ         = 0. deg
s:Ge/SBfR${index}/DrawingStyle = "FullWireFrame"
s:Ge/SBfR${index}/Color        = "red"
b:Ge/SBfR${index}/IsParallel   = "True"
s:Ge/SBfR${index}/ParallelWorldName = "ActiveSourceWorld"

#====================
#Silver bead mid left
#====================

s:Ge/SBmL${index}/Type         = "TsSphere"
s:Ge/SBmL${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SBmL${index}/Material     = "MatSilverRod"
d:Ge/SBmL${index}/RMin         = 0. mm
d:Ge/SBmL${index}/RMax         = 0.249 mm
d:Ge/SBmL${index}/SPhi         = 0. deg
d:Ge/SBmL${index}/DPhi         = 360. deg
d:Ge/SBmL${index}/STheta       = 0. deg
d:Ge/SBmL${index}/DTheta       = 180. deg
d:Ge/SBmL${index}/TransX       = 0. mm
d:Ge/SBmL${index}/TransY       = 0. mm
d:Ge/SBmL${index}/TransZ       = 0.6 mm
d:Ge/SBmL${index}/RotX         = 0. deg
d:Ge/SBmL${index}/RotY         = 0. deg
d:Ge/SBmL${index}/RotZ         = 0. deg
s:Ge/SBmL${index}/DrawingStyle = "FullWireFrame"
s:Ge/SBmL${index}/Color        = "red"
b:Ge/SBmL${index}/IsParallel   = "True"
s:Ge/SBmL${index}/ParallelWorldName = "ActiveSourceWorld"

#====================
#Silver bead far left
#====================

s:Ge/SBfL${index}/Type         = "TsSphere"
s:Ge/SBfL${index}/Parent       = "ActiveSourceGeometry${index}"
s:Ge/SBfL${index}/Material     = "MatSilverRod"
d:Ge/SBfL${index}/RMin         = 0. mm
d:Ge/SBfL${index}/RMax         = 0.249 mm
d:Ge/SBfL${index}/SPhi         = 0. deg
d:Ge/SBfL${index}/DPhi         = 360. deg
d:Ge/SBfL${index}/STheta       = 0. deg
d:Ge/SBfL${index}/DTheta       = 180. deg
d:Ge/SBfL${index}/TransX       = 0. mm
d:Ge/SBfL${index}/TransY       = 0. mm
d:Ge/SBfL${index}/TransZ       = 1.2 mm
d:Ge/SBfL${index}/RotX         = 0. deg
d:Ge/SBfL${index}/RotY         = 0. deg
d:Ge/SBfL${index}/RotZ         = 0. deg
s:Ge/SBfL${index}/DrawingStyle = "FullWireFrame"
s:Ge/SBfL${index}/Color        = "red"
b:Ge/SBfL${index}/IsParallel   = "True"
s:Ge/SBfL${index}/ParallelWorldName = "ActiveSourceWorld"

##### FILLING GEOMETRY #####

s:Ge/FillingGeometry${index}/Type              = "Group"
s:Ge/FillingGeometry${index}/Parent            = "SL125Seed${index}"
b:Ge/FillingGeometry${index}/IsParallel        = "True"
s:Ge/FillingGeometry${index}/ParallelWorldName = "FillingWorld"

#====================
#Dry Air cylinder
#====================

s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "FillingGeometry${index}"
s:Ge/DryAirCylinder${index}/Material     = "G4_AIR"
d:Ge/DryAirCylinder${index}/RMin         = 0. mm
d:Ge/DryAirCylinder${index}/RMax         = 0.35 mm
d:Ge/DryAirCylinder${index}/SPhi         = 0. deg
d:Ge/DryAirCylinder${index}/DPhi         = 360. deg
d:Ge/DryAirCylinder${index}/HL           = 1.6 mm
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

#===============================
#Left cap of air 
#===============================

s:Ge/AirLeftCap${index}/Type         = "TsSphere"
s:Ge/AirLeftCap${index}/Parent       = "FillingGeometry${index}"
s:Ge/AirLeftCap${index}/Material     = "G4_AIR"
d:Ge/AirLeftCap${index}/RMin         = 0. mm
d:Ge/AirLeftCap${index}/RMax         = 0.35 mm
d:Ge/AirLeftCap${index}/SPhi         = 0. deg
d:Ge/AirLeftCap${index}/DPhi         = 360. deg
d:Ge/AirLeftCap${index}/STheta       = 0. deg
d:Ge/AirLeftCap${index}/DTheta       = 90. deg
d:Ge/AirLeftCap${index}/TransX       = 0. mm
d:Ge/AirLeftCap${index}/TransY       = 0. mm
d:Ge/AirLeftCap${index}/TransZ       = 1.6 mm
d:Ge/AirLeftCap${index}/RotX         = 0. deg
d:Ge/AirLeftCap${index}/RotY         = 0. deg
d:Ge/AirLeftCap${index}/RotZ         = 0. deg
s:Ge/AirLeftCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/AirLeftCap${index}/Color        = "white"
b:Ge/AirLeftCap${index}/IsParallel   = "True"
s:Ge/AirLeftCap${index}/ParallelWorldName = "FillingWorld"

#================================
#Right cap of air
#================================

s:Ge/AirRightCap${index}/Type         = "TsSphere"
s:Ge/AirRightCap${index}/Parent       = "FillingGeometry${index}"
s:Ge/AirRightCap${index}/Material     = "G4_AIR"
d:Ge/AirRightCap${index}/RMin         = 0. mm
d:Ge/AirRightCap${index}/RMax         = 0.35 mm
d:Ge/AirRightCap${index}/SPhi         = 0. deg
d:Ge/AirRightCap${index}/DPhi         = 360. deg
d:Ge/AirRightCap${index}/STheta       = 0. deg
d:Ge/AirRightCap${index}/DTheta       = 90. deg
d:Ge/AirRightCap${index}/TransX       = 0. mm
d:Ge/AirRightCap${index}/TransY       = 0. mm
d:Ge/AirRightCap${index}/TransZ       = -1.6 mm
d:Ge/AirRightCap${index}/RotX         = 180. deg
d:Ge/AirRightCap${index}/RotY         = 0. deg
d:Ge/AirRightCap${index}/RotZ         = 0. deg
s:Ge/AirRightCap${index}/DrawingStyle = "FullWireFrame"
s:Ge/AirRightCap${index}/Color        = "white"
b:Ge/AirRightCap${index}/IsParallel   = "True"
s:Ge/AirRightCap${index}/ParallelWorldName = "FillingWorld"

##### SHIELDING #####

s:Ge/ShieldingGeo${index}/Type              = "Group"
s:Ge/ShieldingGeo${index}/Parent            = "SL125Seed${index}"
b:Ge/ShieldingGeo${index}/IsParallel        = "True"
s:Ge/ShieldingGeo${index}/ParallelWorldName = "ShieldingWorld"

#=====================
#Cylinder of Titanium
#=====================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumCylinder${index}/Material     = "Titanium"
d:Ge/TitaniumCylinder${index}/RMin         = 0. mm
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
s:Ge/TitaniumCylinder${index}/ParallelWorldName = "ShieldingWorld"

#===============================
#Left half-sphere of Titanium 
#===============================

s:Ge/TitaniumLeftCap${index}/Type         = "TsSphere"
s:Ge/TitaniumLeftCap${index}/Parent       = "ShieldingGeo${index}"
s:Ge/TitaniumLeftCap${index}/Material     = "Titanium"
d:Ge/TitaniumLeftCap${index}/RMin         = 0 mm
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
s:Ge/TitaniumRightCap${index}/Material     = "Titanium"
d:Ge/TitaniumRightCap${index}/RMin         = 0 mm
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
sv:Ph/Default/LayeredMassGeometryWorlds =  3 "ShieldingWorld" "FillingWorld" "ActiveSourceWorld"
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "ActiveSourceGeometry${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "MatRadioactiveLayer"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

##### SPECTRUM ######
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 7 3.77 27.202 27.472 30.944 30.995 31.704 35.3922 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 7 0.149 0.401 0.740 0.0683 0.132 0.0380 0.0668
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 0.6269199 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def iodine125_sl_125_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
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







