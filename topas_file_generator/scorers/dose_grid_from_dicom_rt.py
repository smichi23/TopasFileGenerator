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

DOSE_GRID_GEOMETRY_FROM_DICOM_RT = Template("""
###### SCORER GEOMETRY
s:Ge/DoseGrid/Type   = "TsBox"
s:Ge/DoseGrid/Parent = "World"
d:Ge/DoseGrid/HLX    = ${hlx}
d:Ge/DoseGrid/HLY    = ${hly}
d:Ge/DoseGrid/HLZ    = ${hlz}
i:Ge/DoseGrid/XBins  = ${nb_of_columns}
i:Ge/DoseGrid/YBins  = ${nb_of_rows}
i:Ge/DoseGrid/ZBins  = ${nb_of_slices}
d:Ge/DoseGrid/TransX = ${trans_x}
d:Ge/DoseGrid/TransY = ${trans_y}
d:Ge/DoseGrid/TransZ = ${trans_z}
d:Ge/DoseGrid/RotX   = ${rot_x}
d:Ge/DoseGrid/RotY   = ${rot_y}
d:Ge/DoseGrid/RotZ   = ${rot_z}
b:Ge/DoseGrid/IsParallel = "T"
""")

TLE_SCORER_ON_DOSE_GRID_GEOMETRY = Template("""
###### SCORER 
s:Sc/DoseOnRTGrid/Quantity   = "TrackLengthEstimator"
s:Sc/DoseOnRTGrid/Component  = "DoseGrid"
s:Sc/DoseOnRTGrid/InputFile  = "${mu_en_file_path}"
sv:Sc/DoseOnRTGrid/Report    = 2 "Mean" "Standard_Deviation"
s:Sc/DoseOnRTGrid/OutputType = "${output_type}"
s:Sc/DoseOnRTGrid/OutputFile = "${output_path}"
b:Sc/DoseOnRTGrid/OutputToConsole = "F"
s:Sc/DoseOnRTGrid/IfOutputFileAlreadyExists  = "Increment"
sv:Sc/DoseOnRTGrid/OnlyIncludeParticlesNamed = 1 "gamma"
d:Sc/DoseOnRTGrid/OnlyIncludeParticlesWithInitialKEAbove = ${low_energy_cut}
""")


def dose_grid_geometry(hlx, hly, hlz, nb_of_columns, nb_of_rows, nb_of_slices,
                       trans_x, trans_y, trans_z, rot_x, rot_y, rot_z):
    """
    Generates
    :param hlx:
    :param hly:
    :param hlz:
    :param nb_of_columns:
    :param nb_of_rows:
    :param nb_of_slices:
    :param trans_x:
    :param trans_y:
    :param trans_z:
    :param rot_x:
    :param rot_y:
    :param rot_z:
    :return:
    """
    dose_grid_geometry_params = DOSE_GRID_GEOMETRY_FROM_DICOM_RT.substitute(hlx=hlx,
                                                                            hly=hly,
                                                                            hlz=hlz,
                                                                            nb_of_columns=nb_of_columns,
                                                                            nb_of_rows=nb_of_rows,
                                                                            nb_of_slices=nb_of_slices,
                                                                            trans_x=trans_x,
                                                                            trans_y=trans_y,
                                                                            trans_z=trans_z,
                                                                            rot_x=rot_x,
                                                                            rot_y=rot_y,
                                                                            rot_z=rot_z)
    return dose_grid_geometry_params


def tle_scorer_on_dose_grid(mu_en_file_path, output_type, output_path, low_energy_cut):
    tle_scorer_on_dose_grid_params = TLE_SCORER_ON_DOSE_GRID_GEOMETRY.substitute(mu_en_file_path=mu_en_file_path,
                                                                                 output_type=output_type,
                                                                                 output_path=output_path,
                                                                                 low_energy_cut=low_energy_cut)
    return tle_scorer_on_dose_grid_params


def tle_scorer_and_dose_grid_geometry(hlx,
                                      hly,
                                      hlz,
                                      nb_of_columns_x_bins,
                                      nb_of_rows_y_bins,
                                      nb_of_slices_z_bins,
                                      mu_en_file_path,
                                      output_path,
                                      trans_x='0 cm',
                                      trans_y='0 cm',
                                      trans_z='0 cm',
                                      rot_x='0.0 deg',
                                      rot_y='0.0 deg',
                                      rot_z='0.0 deg',
                                      output_type='DICOM',
                                      low_energy_cut='5 keV'):
    dose_grid_geometry_params = dose_grid_geometry(hlx,
                                                   hly,
                                                   hlz,
                                                   nb_of_columns_x_bins,
                                                   nb_of_rows_y_bins,
                                                   nb_of_slices_z_bins,
                                                   trans_x,
                                                   trans_y,
                                                   trans_z,
                                                   rot_x,
                                                   rot_y,
                                                   rot_z)

    tle_scorer_on_dose_grid_params = tle_scorer_on_dose_grid(mu_en_file_path,
                                                             output_type,
                                                             output_path,
                                                             low_energy_cut)

    tle_scorer_and_dose_grid_geometry_params = dose_grid_geometry_params + tle_scorer_on_dose_grid_params
    return tle_scorer_and_dose_grid_geometry_params


