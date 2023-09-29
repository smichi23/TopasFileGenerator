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
import numpy as np

MATERIALS = """
##### Materials ######
sv:Ma/StainlessSteel/Components = 6 "Iron" "Chromium" "Nickel" "Manganese" "Silicon" "Carbon"
uv:Ma/StainlessSteel/Fractions  = 6 0.6792 0.19 0.1 0.02 0.01 0.0008
d:Ma/StainlessSteel/Density     = 8.2 g/cm3
"""

VOLUMETRIC_SOURCE = Template("""
##### Radioactive source #####
s:So/ActiveSource/Type                       = "Volumetric"
s:So/ActiveSource/Component                  = "IridiumCore"
s:So/ActiveSource/ActiveMaterial             = "G4_Ir"
s:So/ActiveSource/BeamParticle               = "gamma"
b:So/ActiveSource/RecursivelyIncludeChildren = "T"
ic:So/ActiveSource/NumberOfHistoriesInRun    = ${number_of_histories}
i:So/ActiveSource/MaxNumberOfPointsToSample  = 1000000000
s:So/ActiveSource/BeamEnergySpectrumType     = "Discrete"

##### Spectrum, NNDC Rivard 2010, 10 keV cut ######
dv:So/ActiveSource/BeamEnergySpectrumValues = 39 61.486 63.0 65.122 66.831 71.079 71.414 73.363 75.368 75.749 77.831 110.4 136.3426 176.98 201.3112 205.79430 280.27 283.2668 295.95650 308.45507 316.50618 329.17 374.4852 416.4688 420.52 468.0688 484.5751 485.30 489.06 588.5810 593.49 599.41 604.41105 612.4621 703.87 765.8 884.5365 1061.48 1089.9 1378.20 keV
uv:So/ActiveSource/BeamEnergySpectrumWeightsUnscaled = 39 0.0120 0.0205 0.0263 0.0446 0.00241 0.00466 0.00163 0.00533 0.01025 0.00365 0.000122 0.0020 0.000043 0.00473 0.0334 0.00009 0.00266 0.2872 0.2968 0.8271 0.000174 0.00726 0.00669 0.00069 0.4781 0.03187 0.000023 0.00438 0.04517 0.000421 0.000039 0.0820 0.0534 0.000053 0.000013 0.00291 0.000530 0.000012 0.000012
uv:So/ActiveSource/BeamEnergySpectrumWeights = 0.43492973 * So/ActiveSource/BeamEnergySpectrumWeightsUnscaled
""")

GROUP_COMPONENT = Template("""
##### Group component
s:Ge/Source/Type   = "Group"
s:Ge/Source/Parent = "World"
d:Ge/Source/TransX = ${trans_x}
d:Ge/Source/TransY = ${trans_y}
d:Ge/Source/TransZ = ${trans_z}
d:Ge/Source/RotX   = ${rot_x}
d:Ge/Source/RotY   = ${rot_y}
d:Ge/Source/RotZ   = ${rot_z}
b:Ge/Source/IsParallel        = "True"
s:Ge/Source/ParallelWorldName = "SourceWorld"
""")

SOURCE_GEOMETRY = """
s:Ge/CenterStainlessSteelCylinder/Type         = "TsCylinder"
s:Ge/CenterStainlessSteelCylinder/Parent       = "Source"
s:Ge/CenterStainlessSteelCylinder/Material     = "StainlessSteel"
d:Ge/CenterStainlessSteelCylinder/RMin         = 0. mm
d:Ge/CenterStainlessSteelCylinder/RMax         = 0.425 mm
d:Ge/CenterStainlessSteelCylinder/SPhi         = 0. deg
d:Ge/CenterStainlessSteelCylinder/DPhi         = 360. deg
d:Ge/CenterStainlessSteelCylinder/HL           = 1.8 mm
d:Ge/CenterStainlessSteelCylinder/TransX       = 0. mm
d:Ge/CenterStainlessSteelCylinder/TransY       = 0. mm
d:Ge/CenterStainlessSteelCylinder/TransZ       = 0. mm
d:Ge/CenterStainlessSteelCylinder/RotX         = 0. deg
d:Ge/CenterStainlessSteelCylinder/RotY         = 0. deg
d:Ge/CenterStainlessSteelCylinder/RotZ         = 0. deg
s:Ge/CenterStainlessSteelCylinder/Color        = "blue"
s:Ge/CenterStainlessSteelCylinder/DrawingStyle = "FullWireFrame"
b:Ge/CenterStainlessSteelCylinder/IsParallel   = "True"
s:Ge/CenterStainlessSteelCylinder/ParallelWorldName = "SourceWorld"

s:Ge/AirFilling/Type         = "TsCylinder"
s:Ge/AirFilling/Parent       = "CenterStainlessSteelCylinder"
s:Ge/AirFilling/Material     = "G4_AIR"
d:Ge/AirFilling/RMin         = 0. mm
d:Ge/AirFilling/RMax         = 0.335 mm
d:Ge/AirFilling/SPhi         = 0. deg
d:Ge/AirFilling/DPhi         = 360. deg
d:Ge/AirFilling/HL           = 1.8 mm
d:Ge/AirFilling/TransX       = 0. mm
d:Ge/AirFilling/TransY       = 0. mm
d:Ge/AirFilling/TransZ       = 0. mm
d:Ge/AirFilling/RotX         = 0. deg
d:Ge/AirFilling/RotY         = 0. deg
d:Ge/AirFilling/RotZ         = 0. deg
s:Ge/AirFilling/DrawingStyle = "FullWireFrame"
s:Ge/AirFilling/Color        = "white"
b:Ge/AirFilling/IsParallel   = "True"
s:Ge/AirFilling/ParallelWorldName = "SourceWorld"

s:Ge/IridiumCore/Type         = "TsCylinder"
s:Ge/IridiumCore/Parent       = "AirFilling"
s:Ge/IridiumCore/Material     = "G4_Ir"
d:Ge/IridiumCore/RMin         = 0. mm
d:Ge/IridiumCore/RMax         = 0.3 mm
d:Ge/IridiumCore/SPhi         = 0. deg
d:Ge/IridiumCore/DPhi         = 360. deg
d:Ge/IridiumCore/HL           = 1.75 mm
d:Ge/IridiumCore/TransX       = 0. mm
d:Ge/IridiumCore/TransY       = 0. mm
d:Ge/IridiumCore/TransZ       = 0. mm
d:Ge/IridiumCore/RotX         = 0. deg
d:Ge/IridiumCore/RotY         = 0. deg
d:Ge/IridiumCore/RotZ         = 0. deg
s:Ge/IridiumCore/DrawingStyle = "FullWireFrame"
s:Ge/IridiumCore/Color        = "red"
b:Ge/IridiumCore/IsParallel   = "True"
s:Ge/IridiumCore/ParallelWorldName = "SourceWorld"

s:Ge/FullStainlessSteelCylinder/Type         = "TsCylinder"
s:Ge/FullStainlessSteelCylinder/Parent       = "Source"
s:Ge/FullStainlessSteelCylinder/Material     = "StainlessSteel"
d:Ge/FullStainlessSteelCylinder/RMin         = 0. mm
d:Ge/FullStainlessSteelCylinder/RMax         = 0.425 mm
d:Ge/FullStainlessSteelCylinder/SPhi         = 0. deg
d:Ge/FullStainlessSteelCylinder/DPhi         = 360. deg
d:Ge/FullStainlessSteelCylinder/HL           = 0.245 mm
d:Ge/FullStainlessSteelCylinder/TransX       = 0. mm
d:Ge/FullStainlessSteelCylinder/TransY       = 0. mm
d:Ge/FullStainlessSteelCylinder/TransZ       = 2.045 mm
d:Ge/FullStainlessSteelCylinder/RotX         = 0. deg
d:Ge/FullStainlessSteelCylinder/RotY         = 0. deg
d:Ge/FullStainlessSteelCylinder/RotZ         = 0. deg
s:Ge/FullStainlessSteelCylinder/DrawingStyle = "FullWireFrame"
s:Ge/FullStainlessSteelCylinder/Color        = "blue"
b:Ge/FullStainlessSteelCylinder/IsParallel   = "True"
s:Ge/FullStainlessSteelCylinder/ParallelWorldName = "SourceWorld"

s:Ge/LeftEndCone/Type              = "G4Cons"
s:Ge/LeftEndCone/Parent            = "Source"
s:Ge/LeftEndCone/Material          = "StainlessSteel"
d:Ge/LeftEndCone/TransX            = 0 mm
d:Ge/LeftEndCone/TransY            = 0 mm
d:Ge/LeftEndCone/TransZ            = 2.344 mm
d:Ge/LeftEndCone/RotX              = 0 deg
d:Ge/LeftEndCone/RotY              = 0 deg
d:Ge/LeftEndCone/RotZ              = 0 deg
d:Ge/LeftEndCone/RMin1             = 0 mm
d:Ge/LeftEndCone/RMax1             = 0.425 mm
d:Ge/LeftEndCone/RMin2             = 0 mm
d:Ge/LeftEndCone/RMax2             = 0.17 mm
d:Ge/LeftEndCone/HL                = 0.054 mm
d:Ge/LeftEndCone/SPhi              = 0 deg
d:Ge/LeftEndCone/DPhi              = 360 deg
s:Ge/LeftEndCone/Color             = "blue"
s:Ge/LeftEndCone/DrawingStyle      = "FullWireFrame"
b:Ge/LeftEndCone/IsParallel        = "True"
s:Ge/LeftEndCone/ParallelWorldName = "SourceWorld"

s:Ge/RightStainlessSteelCone/Type              = "G4Cons"
s:Ge/RightStainlessSteelCone/Parent            = "Source"
s:Ge/RightStainlessSteelCone/Material          = "StainlessSteel"
d:Ge/RightStainlessSteelCone/TransX            = 0 mm
d:Ge/RightStainlessSteelCone/TransY            = 0 mm
d:Ge/RightStainlessSteelCone/TransZ            = -2 mm
d:Ge/RightStainlessSteelCone/RotX              = 0 deg
d:Ge/RightStainlessSteelCone/RotY              = 180 deg
d:Ge/RightStainlessSteelCone/RotZ              = 0 deg
d:Ge/RightStainlessSteelCone/RMin1             = 0. mm
d:Ge/RightStainlessSteelCone/RMax1             = 0.425 mm
d:Ge/RightStainlessSteelCone/RMin2             = 0. mm
d:Ge/RightStainlessSteelCone/RMax2             = 0.25 mm
d:Ge/RightStainlessSteelCone/HL                = 0.2 mm
d:Ge/RightStainlessSteelCone/SPhi              = 0 deg
d:Ge/RightStainlessSteelCone/DPhi              = 360 deg
s:Ge/RightStainlessSteelCone/Color             = "blue"
s:Ge/RightStainlessSteelCone/DrawingStyle      = "FullWireFrame"
b:Ge/RightStainlessSteelCone/IsParallel        = "True"
s:Ge/RightStainlessSteelCone/ParallelWorldName = "SourceWorld"

s:Ge/CableStainlessSteelCylinder/Type         = "TsCylinder"
s:Ge/CableStainlessSteelCylinder/Parent       = "Source"
s:Ge/CableStainlessSteelCylinder/Material     = "StainlessSteel"
d:Ge/CableStainlessSteelCylinder/RMin         = 0. mm
d:Ge/CableStainlessSteelCylinder/RMax         = 0.25 mm
d:Ge/CableStainlessSteelCylinder/SPhi         = 0. deg
d:Ge/CableStainlessSteelCylinder/DPhi         = 360. deg
d:Ge/CableStainlessSteelCylinder/HL           = 2.5 mm
d:Ge/CableStainlessSteelCylinder/TransX       = 0. mm
d:Ge/CableStainlessSteelCylinder/TransY       = 0. mm
d:Ge/CableStainlessSteelCylinder/TransZ       = -4.7 mm
d:Ge/CableStainlessSteelCylinder/RotX         = 0. deg
d:Ge/CableStainlessSteelCylinder/RotY         = 0. deg
d:Ge/CableStainlessSteelCylinder/RotZ         = 0. deg
s:Ge/CableStainlessSteelCylinder/DrawingStyle = "FullWireFrame"
s:Ge/CableStainlessSteelCylinder/Color        = "blue"
b:Ge/CableStainlessSteelCylinder/IsParallel   = "True"
s:Ge/CableStainlessSteelCylinder/ParallelWorldName = "SourceWorld"
"""

EXTRA_PARAMETERS = """
sv:Ph/Default/LayeredMassGeometryWorlds = 1 "SourceWorld"
"""

TIMELINE_PARAMETERS = Template("""
d:Tf/TimelineEnd = ${number_of_dwells} ms
i:Tf/NumberOfSequentialTimes = ${number_of_dwells}
""")

TIME_FEATURES_POSITIONS = Template("""
s:Tf/${parameter_name}/Function           = "Step"
dv:Tf/${parameter_name}/Times             = ${number_of_dwells} ${timeline_times} ms
dv:Tf/${parameter_name}/Values            = ${number_of_dwells} ${values} ${unit}
d:Tf/${parameter_name}/RepetitionInterval = ${number_of_dwells} ms
""")

TIME_FEATURES_HISTORIES = Template("""
s:Tf/HistoriesProportionalToDwellTimes/Function = "Step"
dv:Tf/HistoriesProportionalToDwellTimes/Times   = ${number_of_dwells} ${timeline_times} ms
iv:Tf/HistoriesProportionalToDwellTimes/Values  = ${number_of_dwells} ${histories_weight}
""")


def volumetric_source(number_of_histories: str) -> str:
    """
    Generates the string with the TOPAS volumetric source parameters
    :param number_of_histories:
    :return: string with the volumetric source
    """

    volumetric_source_params = VOLUMETRIC_SOURCE.substitute(number_of_histories=number_of_histories)
    return volumetric_source_params


def group_component(trans_x: str,
                    trans_y: str,
                    trans_z: str,
                    rot_x: str,
                    rot_y: str,
                    rot_z: str) -> str:
    """
    Generates the string of the component that groups all geometry components.

    :param trans_x: string with the x-axis translation value and its unit
    :param trans_y: string with the y-axis translation value and its unit
    :param trans_z: string with the z-axis translation value and its unit
    :param rot_x: string with the x-axis rotation value and its unit
    :param rot_y: string with the y-axis rotation value and its unit
    :param rot_z: string with the z-axis rotation value and its unit
    :return: string of the group component
    """
    group_component_params = GROUP_COMPONENT.substitute(trans_x=trans_x,
                                                        trans_y=trans_y,
                                                        trans_z=trans_z,
                                                        rot_x=rot_x,
                                                        rot_y=rot_y,
                                                        rot_z=rot_z)
    return group_component_params


def iridium192_flexisource(number_of_histories: str = '100',
                           trans_x: str = '0.0 cm',
                           trans_y: str = '0.0 cm',
                           trans_z: str = '0.0 cm',
                           rot_x: str = '0.0 deg',
                           rot_y: str = '0.0 deg',
                           rot_z: str = '0.0 deg') -> str:
    """
    Generates the string corresponding to the geometry of the Ir-192 flexisource model.

    :param number_of_histories: integer of the number of histories in run
    :param trans_x: string with the x-axis translation value and its unit
    :param trans_y: string with the y-axis translation value and its unit
    :param trans_z: string with the z-axis translation value and its unit
    :param rot_x: string with the x-axis rotation value and its unit
    :param rot_y: string with the y-axis rotation value and its unit
    :param rot_z: string with the z-axis rotation value and its unit
    :return: string to build the geometry of the Ir-192 flexisource model.
    """
    volumetric_source_params = volumetric_source(number_of_histories)
    group_component_params = group_component(trans_x, trans_y, trans_z, rot_x, rot_y, rot_z)
    iridium192_flexisource_params = MATERIALS + volumetric_source_params + group_component_params + SOURCE_GEOMETRY + EXTRA_PARAMETERS

    return iridium192_flexisource_params


def get_positions_time_features_from_array(number_of_dwells: int,
                                           values_array: np.ndarray,
                                           parameter_name: str,
                                           unit: str) -> str:
    """
    Creates the string to use the Time Feature System given the corresponding plan positions as a numpy array.

    :param number_of_dwells: integer indicating the number of dwell positions in the plan
    :param values_array:
    :param parameter_name:
    :param unit:
    :return:
    """
    timeline_times = ' '.join(map(str, np.arange(1, number_of_dwells + 1)))
    values = ' '.join(map(str, values_array))
    time_features_params = TIME_FEATURES_POSITIONS.substitute(parameter_name=parameter_name,
                                                              number_of_dwells=number_of_dwells,
                                                              timeline_times=timeline_times,
                                                              values=values,
                                                              unit=unit)
    return time_features_params


def get_histories_proportional_to_dwell_times(number_of_dwells, dwell_times, total_histories):
    timeline_times = ' '.join(map(str, np.arange(1, number_of_dwells + 1)))
    weights = (total_histories / np.sum(dwell_times)) * dwell_times
    weight_values = ' '.join(map(str, np.rint(weights).astype(int)))
    return TIME_FEATURES_HISTORIES.substitute(number_of_dwells=number_of_dwells,
                                              timeline_times=timeline_times,
                                              histories_weight=weight_values)


def iridium192_flexisource_time_features(number_of_dwells,
                                         dwell_times,
                                         trans_in_mm_x,
                                         trans_in_mm_y,
                                         trans_in_mm_z,
                                         rot_in_deg_x,
                                         rot_in_deg_y,
                                         rot_in_deg_z,
                                         total_histories=100000):

    time_line = TIMELINE_PARAMETERS.substitute(number_of_dwells=number_of_dwells)

    group_component_params = group_component(trans_x='Tf/PositionX/Value mm',
                                             trans_y='Tf/PositionY/Value mm',
                                             trans_z='Tf/PositionZ/Value mm',
                                             rot_x='Tf/RotationX/Value deg',
                                             rot_y='Tf/RotationY/Value deg',
                                             rot_z='Tf/RotationZ/Value deg')

    volumetric_source_params = volumetric_source('Tf/HistoriesProportionalToDwellTimes/Value')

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

    rot_x_params = get_positions_time_features_from_array(number_of_dwells=number_of_dwells,
                                                          values_array=rot_in_deg_x,
                                                          parameter_name='RotationX',
                                                          unit='deg')

    rot_y_params = get_positions_time_features_from_array(number_of_dwells=number_of_dwells,
                                                          values_array=rot_in_deg_y,
                                                          parameter_name='RotationY',
                                                          unit='deg')

    rot_z_params = get_positions_time_features_from_array(number_of_dwells=number_of_dwells,
                                                          values_array=rot_in_deg_z,
                                                          parameter_name='RotationZ',
                                                          unit='deg')

    time_features_params = histories_params + position_x_params + position_y_params + position_z_params + rot_x_params + rot_y_params + rot_z_params

    return MATERIALS + SOURCE_GEOMETRY + EXTRA_PARAMETERS + time_line + volumetric_source_params + group_component_params + time_features_params


# number_of_dwells = 4
# dwell_times = np.array([10, 30, 50, 15])
# trans_x = np.array([1, 2, -1, 0.5])
# trans_y = np.array([1, 0, 0, 0.5])
# trans_z = np.array([-1, -1, 1, 0.5])
# rot_x = np.array([90, 2, -1, 0.5])
# rot_y = np.array([0, 90, 0, 0.5])
# rot_z = np.array([-1, -1, 90, 0.5])
# total_histories = 1000
#
# print(iridium192_flexisource_time_features(number_of_dwells=number_of_dwells,
#                                            dwell_times=dwell_times,
#                                            trans_in_mm_x=trans_x,
#                                            trans_in_mm_y=trans_y,
#                                            trans_in_mm_z=trans_z,
#                                            rot_in_deg_x=rot_x,
#                                            rot_in_deg_y=rot_y,
#                                            rot_in_deg_z=rot_z,
#                                            total_histories=total_histories))
