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

VIEW = Template("""
##### Graphics #####
b:Gr/Enable           = ${enable}
s:Gr/View/Type        = "OpenGL"
u:Gr/View/Zoom        = ${zoom}
d:Gr/View/Phi         = ${phi_angle}
d:Gr/View/Theta       = ${theta_angle}
b:Gr/View/IncludeAxes = ${include_axes}
d:Gr/View/AxesSize    = ${axes_size}
i:Gr/View/WindowSizeX = ${window_size_x}
i:Gr/View/WindowSizeY = ${window_size_y}
""")


def graphics(enable: str = '"True"',
             zoom: str = '75.0',
             phi_angle: str = '0 deg',
             theta_angle: str = '90 deg',
             include_axes: str = '"True"',
             axes_size: str = '5 mm',
             window_size_x: str = '900',
             window_size_y: str = '900') -> str:
    """
    Create the parameters to enable the TOPAS viewer and visualize geometries.

    :param enable: enable TOPAS viewer
    :param zoom: value to adjust zoom
    :param phi_angle: value to adjust the polar angle (inclination)
    :param theta_angle: value to adjust the azimuthal view (horizontal)
    :param include_axes: boolean to include reference axes
    :param axes_size: value to change the size of axes
    :param window_size_x: horizontal size of viewer window
    :param window_size_y: vertical size of viewer window
    :return: string with TOPAS viewer parameters
    """

    viewer_params = VIEW.substitute(enable=enable,
                                    zoom=zoom,
                                    phi_angle=phi_angle,
                                    theta_angle=theta_angle,
                                    include_axes=include_axes,
                                    axes_size=axes_size,
                                    window_size_x=window_size_x,
                                    window_size_y=window_size_y)
    return viewer_params
