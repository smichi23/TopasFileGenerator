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

import os


def run_topas(topas_binary_path: str,
              filename: str) -> None:
    """
    Run TOPAS as $TOPAS_BIN_FILE full_path_parameter_file.txt
    :param topas_binary_path: TOPAS binary file path that is normally at installation_directory/topas/bin/topas
    :param filename: the fullpath of the text file containing the TOPAS parameters for simulation
    :return: None
    """
    os.system(topas_binary_path + " " + filename)
    return
