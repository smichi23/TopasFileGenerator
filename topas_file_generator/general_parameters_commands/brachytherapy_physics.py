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

PHYSICS_ALL_PARAMETERS = Template("""
sv:Ph/Default/Modules           = ${modules}
d:Ph/Default/CutForAllParticles = ${cut_for_all_particles}     
d:Ph/Default/CutForGamma        = ${cut_for_gamma}
d:Ph/Default/CutForElectron     = ${cut_for_electron}
d:Ph/Default/CutForPositron     = ${cut_for_positron}
d:Ph/Default/CutForProton       = ${cut_for_proton}
d:Ph/Default/CutForAlpha        = ${cut_for_alpha}
d:Ph/Default/CutForDeuteron     = ${cut_for_deuteron}
d:Ph/Default/CutForTriton       = ${cut_for_triton}
d:Ph/Default/EMRangeMin         = ${em_range_min}
d:Ph/Default/EMRangeMax         = ${em_range_max}
i:Ph/Default/EMBins             = ${em_bins}
i:Ph/Default/EMBinsPerDecade    = ${em_bins_per_decade}
b:Ph/Default/Fluorescence       = ${fluorescence}
b:Ph/Default/Auger              = ${auger}
b:Ph/Default/AugerCascade       = ${auger_cascade}
b:Ph/Default/PIXE               = ${pixe} 
b:Ph/Default/DeexcitationIgnoreCut = ${deexcitation_ignore_cut}
""")

BRACHYTHERAPY_PHYSICS_GENERAL = Template("""
sv:Ph/Default/Modules           = ${modules}
d:Ph/Default/CutForAllParticles = ${cut_for_all_particles}     
d:Ph/Default/CutForGamma        = ${cut_for_gamma}
d:Ph/Default/CutForElectron     = ${cut_for_electron}
d:Ph/Default/CutForPositron     = ${cut_for_positron}
b:Ph/Default/Fluorescence       = ${fluorescence}
b:Ph/Default/Auger              = ${auger}
b:Ph/Default/AugerCascade       = ${auger_cascade}
b:Ph/Default/DeexcitationIgnoreCut = ${deexcitation_ignore_cut}
""")

BRACHYTHERAPY_PHYSICS_TLE = Template("""
sv:Ph/Default/Modules       = ${modules}
d:Ph/Default/CutForElectron = ${cut_for_electron}
b:Ph/Default/Fluorescence   = ${fluorescence}
b:Ph/Default/DeexcitationIgnoreCut = ${deexcitation_ignore_cut}
""")


def brachytherapy_physics_tle(modules: str = '1 "g4em-livermore"',
                              cut_for_electron: str = '10 cm',
                              fluorescence: str = '"True"',
                              deexcitation_ignore_cut: str = '"True"') -> str:
    """
    Create the TOPAS parameters of the physics used for brachytherapy simulations
    considering the track-length estimator (TLE) for dose scoring.

    :param modules: physics modules to be loaded by TOPAS
    :param cut_for_electron: range to consider local energy deposition by electrons
    :param fluorescence: enable fluorescence processes
    :param deexcitation_ignore_cut: True if fluorescence is enabled
    :return: string with TOPAS physics parameters
    """

    brachytherapy_physics_tle_params = BRACHYTHERAPY_PHYSICS_TLE.substitute(modules=modules,
                                                                            cut_for_electron=cut_for_electron,
                                                                            fluorescence=fluorescence,
                                                                            deexcitation_ignore_cut=deexcitation_ignore_cut)
    return brachytherapy_physics_tle_params
