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

AIR_CELL_GEOMETRY = Template("""
s:Ge/AirCell/Type     = "TsBox"
s:Ge/AirCell/Material = "Air"
s:Ge/AirCell/Parent   = "World"
d:Ge/AirCell/HLX      = ${hlx}
d:Ge/AirCell/HLY      = ${hly}
d:Ge/AirCell/HLZ      = ${hlz}
d:Ge/AirCell/TransY   = ${trans_y}
s:Ge/AirCell/Color    = "White"
""")

FLUENCE_SCORER_TG43 = Template("""
s:Sc/FluenceScorer/Quantity                   = "Fluence"
sv:Sc/FluenceScorer/Report                    = 2 "Mean" "Standard_Deviation"
s:Sc/FluenceScorer/Component                  = "AirCell"
b:Sc/FluenceScorer/OutputToConsole            = "False"
s:Sc/FluenceScorer/IfOutputFileAlreadyExists  = "Increment"
i:Sc/FluenceScorer/EBins                      = ${energy_bins}
d:Sc/FluenceScorer/EBinMin                    = ${energy_bin_min}
d:Sc/FluenceScorer/EBinMax                    = ${energy_bin_max}
sc:Sc/FluenceScorer/EBinEnergy                = "PreStep"
sv:Sc/FluenceScorer/OnlyIncludeParticlesNamed = 1 "gamma"
""")

OUTPUT_FILENAME = Template("""s:Sc/FluenceScorer/OutputFile                 = ${output_filename}
""")


def geometry_to_score_fluence_TG43(hlx='1.35 cm',
                                   hly='0.025 cm',
                                   hlz='1.35 cm',
                                   trans_y='10 cm',
                                   mode='LDR'):
    if mode == 'HDR':
        hlx = '5 cm'
        hly = '0.025 cm'
        hlz = '5 cm'
        trans_y = '100 cm'
        return AIR_CELL_GEOMETRY.substitute(hlx=hlx, hly=hly, hlz=hlz, trans_y=trans_y)
    else:
        return AIR_CELL_GEOMETRY.substitute(hlx=hlx, hly=hly, hlz=hlz, trans_y=trans_y)


def fluence_scorer_TG43 (energy_bins='355',
                         energy_bin_min='0 keV',
                         energy_bin_max='35.5 keV',
                         isotope='iodine125'):
    if isotope == 'iridium192':
        energy_bins = '1379'
        energy_bin_min = '0 keV'
        energy_bin_max = '1379 keV'
        return FLUENCE_SCORER_TG43.substitute(energy_bins=energy_bins, energy_bin_min=energy_bin_min,energy_bin_max=energy_bin_max)

    elif isotope == 'palladium103':
        energy_bins = '498'
        energy_bin_min = '0 keV'
        energy_bin_max = '498 keV'
        return FLUENCE_SCORER_TG43.substitute(energy_bins=energy_bins, energy_bin_min=energy_bin_min, energy_bin_max=energy_bin_max)

    elif isotope == 'cesium131':
        energy_bins = '350'
        energy_bin_min = '0 keV'
        energy_bin_max = '35 keV'
        return FLUENCE_SCORER_TG43.substitute(energy_bins=energy_bins, energy_bin_min=energy_bin_min, energy_bin_max=energy_bin_max)

    else:
        return FLUENCE_SCORER_TG43.substitute(energy_bins=energy_bins, energy_bin_min=energy_bin_min, energy_bin_max=energy_bin_max)


def air_kerma_strength_fluence_scorer_and_geometry_TG43 (mode='LDR', isotope='iodine125', output_filename='"fluence_in_air_cell"'):
    air_cell_geometry = geometry_to_score_fluence_TG43(mode=mode)
    fluence_scorer = fluence_scorer_TG43(isotope=isotope)
    return air_cell_geometry + fluence_scorer + OUTPUT_FILENAME.substitute(output_filename=output_filename)


# print(air_kerma_strength_fluence_scorer_and_geometry_TG43(mode='HDR', isotope='iridium192'))