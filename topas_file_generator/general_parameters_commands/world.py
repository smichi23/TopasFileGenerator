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

WORLD = Template("""
##### WORLD #####
d:Ge/World/HLX      = ${hlx}
d:Ge/World/HLY      = ${hly}
d:Ge/World/HLZ      = ${hlz}
s:Ge/World/Material = ${world_material}
""")


def world(hlx: str = '25 cm',
          hly: str = '25 cm',
          hlz: str = '25 cm',
          world_material: str = '"G4_WATER"') -> str:
    """
    Create the TOPAS parameters of the world. Users can use their own world size and material.

    :param hlx: half-length in the x direction
    :param hly: half-length in the y direction
    :param hlz: half-length in the z direction
    :param world_material: material of the world
    :return: string with TOPAS world parameters
    """
    world_params = WORLD.substitute(hlx=hlx,
                                    hly=hly,
                                    hlz=hlz,
                                    world_material=world_material)
    return world_params
