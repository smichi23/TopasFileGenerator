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

def save_parameters_to_file(parameters: str, filename: str) -> None:
    """
    Save the TOPAS parameters to a given file. It can be used as a general method to save a string as a file.

    :param parameters: string containing the parameters for the simulation, it can also be a general string
    :param filename: full path of the filename that will be saved
    :return: None
    """
    with open(filename, "w") as text_file:
        text_file.write(parameters)
    return
