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

import logging
import ntpath
import os

import numpy as np
from dicom_rt_context_extractor.storage_objects.rt_plan_storage_classes import LDRBrachyPlan, Sources
from dicom_rt_context_extractor.storage_objects.rt_struct_storage_classes import Structures
from dicom_rt_context_extractor.storage_objects.rt_dose_storage_classes import Dosimetry

from topas_file_generator.LDR_brachy.iodine125_selectseed import iodine125_selectseed_time_features
from topas_file_generator.additional_materials.material_definition_table import MATERIAL_DEFINITION_TABLE
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.geometries.tg186_patient import TG186_PATIENT
from topas_file_generator.LDR_brachy import iodine125_selectseed
from topas_file_generator.LDR_brachy import cesium131_isoray_cs_1_rev2
from topas_file_generator.LDR_brachy import iodine125_bard_stm_1251
from topas_file_generator.LDR_brachy import iodine125_best_2301
from topas_file_generator.LDR_brachy import iodine125_iso_aid_iai_125a
from topas_file_generator.LDR_brachy import iodine125_oncoseed_6711
from topas_file_generator.LDR_brachy import iodine125_sl_125
from topas_file_generator.LDR_brachy import iodine125_theragenic_agx100
from topas_file_generator.LDR_brachy import palladium103_best_2335
from topas_file_generator.LDR_brachy import palladium103_ia_pd103a
from topas_file_generator.LDR_brachy import palladium103_theraseed200_heavy
from topas_file_generator.LDR_brachy import palladium103_theraseed200_light
from topas_file_generator.geometries.tg43 import TG43_PATIENT
from topas_file_generator.scorers.dose_grid_from_dicom_rt import tle_scorer_and_dose_grid_geometry
from dicom_sr_builder.content_sequence_generator import CODE_generator, \
    CodeSequence_generator, CONTAINER_generator, TEXT_generator, NUM_generator


def generate_whole_tg43_permanent_implant_topas_input_file(plan: LDRBrachyPlan, total_particles: int, output_path,
                                                           path_to_save_input_file, output_type, muen_path, add="",
                                                           world_offset=100, custom_dose_grid=None, generate_sr=True,
                                                           code_version="3.9"):
    total_seeds = 0
    for sources in plan.list_of_sources:
        total_seeds += len(sources.positions)

    if plan.dosi_is_built and plan.structures_are_built:
        voxel_size_z, voxel_size_y, voxel_size_x = plan.dosimetry.pixel_spacing
        origin = plan.dosimetry.image_position_in_patient
        flip = -1
        flipped = True
        if plan.list_of_sources[0].positions[0][2] > origin[2]:
            flip = 1
            flipped = False

        nb_z, nb_y, nb_x = plan.dosimetry.dose_grid_shape
        transx = origin[0] + (nb_x * voxel_size_x - voxel_size_x) / 2
        transy = origin[1] + (nb_y * voxel_size_y - voxel_size_y) / 2
        transz = origin[2] + flip * (nb_z * voxel_size_z - voxel_size_z) / 2

        full_input_file, air_kerma_strength, sr_source_sequence = generate_sources_topas_string(plan.list_of_sources[0],
                                                                                                total_particles / total_seeds,
                                                                                                np.asarray(
                                                                                                    [transx, transy,
                                                                                                     transz]),
                                                                                                time_feature=True,
                                                                                                generate_sr=generate_sr)

        full_input_file += TG43_PATIENT.substitute(hlx=(nb_x * voxel_size_x + world_offset) / 2,
                                                   hly=(nb_y * voxel_size_y + world_offset) / 2,
                                                   hlz=(nb_z * voxel_size_z + world_offset) / 2) + "\n\n"

        if custom_dose_grid is not None:
            custom_pixel_spacing = custom_dose_grid["pixel_spacing"]
            custom_shape = custom_dose_grid["shape"]
            offsets = custom_dose_grid["scorer_origin"] - np.asarray(
                [(custom_shape[2] * custom_pixel_spacing[2] - custom_pixel_spacing[2]) / 2,
                 (custom_shape[1] * custom_pixel_spacing[1] - custom_pixel_spacing[1]) / 2,
                 flip * (custom_shape[0] * custom_pixel_spacing[0] - custom_pixel_spacing[0]) / 2]) - np.asarray(plan.structures.x_y_z_origin)
            scorer_relative_position = np.asarray(custom_dose_grid["scorer_origin"]) - np.asarray(
                [transx, transy, transz])
            scorer_input, sr_scorer_sequence = generate_topas_dose_grid(custom_pixel_spacing,
                                                                        custom_shape,
                                                                        scorer_relative_position, output_path,
                                                                        output_type, muen_path,
                                                                        True,
                                                                        generate_sr,
                                                                        TG43=False)
        else:
            offsets = np.asarray(plan.dosimetry.image_position_in_patient) - np.asarray(plan.structures.x_y_z_origin)
            scorer_input, sr_scorer_sequence = generate_topas_dose_grid(plan.dosimetry.pixel_spacing,
                                                                        plan.dosimetry.dose_grid_shape,
                                                                        np.asarray(
                                                                            [0, 0, 0]), output_path,
                                                                        output_type, muen_path,
                                                                        False,
                                                                        generate_sr=generate_sr, TG43=True)

        full_input_file += scorer_input + "\n\n" + add
        text_file = open(path_to_save_input_file, "w")
        text_file.write(full_input_file)
        text_file.close()

        if generate_sr:
            density_sequence = NUM_generator("HAS PROPERTIES",
                                             CodeSequence_generator("20", "CUSTOM", "Density"),
                                             CodeSequence_generator("g/cm^3", "CUSTOM",
                                                                    "g/cm^3"),
                                             1.000)
            material_name_sequence = TEXT_generator("HAS PROPERTIES",
                                                    "G4_WATER",
                                                    CodeSequence_generator("21", "CUSTOM", "Simulation material"))
            organ_used_sequence = CONTAINER_generator("CONTAINS", [density_sequence, material_name_sequence],
                                                      CodeSequence_generator("22", "CUSTOM", "Water"), "SEPERATE")
            sr_geo_sequence = CODE_generator("HAS ACQ CONTEXT",
                                             CodeSequence_generator("27", "CUSTOM", "Type of geometry"),
                                             CodeSequence_generator("28", "CUSTOM", "Water Cube"),
                                             [organ_used_sequence])
            number_of_histories = NUM_generator("HAS PROPERTIES",
                                                CodeSequence_generator("30", "CUSTOM", "Number of histories"),
                                                nValue=total_particles)
            physics_package = TEXT_generator("HAS PROPERTIES",
                                             "low_energy_default",
                                             CodeSequence_generator("29", "CUSTOM", "Physics package"))
            code_version = TEXT_generator("HAS PROPERTIES",
                                          code_version,
                                          CodeSequence_generator("29", "CUSTOM", "Version"))

            sr_physics_sequence = CODE_generator("HAS ACQ CONTEXT",
                                                 CodeSequence_generator("27", "CUSTOM", "MC transport code"),
                                                 CodeSequence_generator("28", "CUSTOM", "TOPAS"),
                                                 [number_of_histories, physics_package, code_version])

            all_sr_sequence = [sr_geo_sequence, sr_source_sequence, sr_scorer_sequence, sr_physics_sequence]
        else:
            all_sr_sequence = None

        meta_data_dict = {"image_position_offset": offsets, "dose_factor_offset": 1 / air_kerma_strength ,
                          "flipped": flipped}

        return meta_data_dict, all_sr_sequence
    else:
        logging.warning("Dosimetry or Structures not built")


def generate_whole_topas_input_file(plan: LDRBrachyPlan, total_particles: int, list_of_desired_structures,
                                    material_dict, output_path,
                                    path_to_save_input_file,
                                    path_to_save_index, output_type, muen_path, add="",
                                    crop=False, crop_margin=20, sym=False, custom_dose_grid=None, generate_sr=True,
                                    code_version="3.9"):
    total_seeds = 0
    for sources in plan.list_of_sources:
        total_seeds += len(sources.positions)

    photon_per_seed = int(total_particles / total_seeds)
    if plan.dosi_is_built and plan.structures_are_built:
        voxel_size_z, voxel_size_y, voxel_size_x = plan.structures.z_y_x_spacing
        origin = plan.structures.x_y_z_origin
        flip = -1
        flipped = True
        if plan.list_of_sources[0].positions[0][2] > origin[2]:
            flip = 1
            flipped = False

        geo_string, new_shape, offsets, sr_geo_sequence = generate_topas_input_string_and_3d_mapping(plan.structures,
                                                                                                     list_of_desired_structures,
                                                                                                     material_dict,
                                                                                                     path_to_save_index,
                                                                                                     flip, crop,
                                                                                                     crop_margin, sym,
                                                                                                     generate_sr=generate_sr)

        transx = origin[0] + (new_shape[2] * voxel_size_x - voxel_size_x) / 2
        transy = origin[1] + (new_shape[1] * voxel_size_y - voxel_size_y) / 2
        transz = origin[2] + flip * (new_shape[0] * voxel_size_z - voxel_size_z) / 2
        seed_trans = np.asarray([transx, transy, transz]) + np.asarray([offsets[2], offsets[1], offsets[0]])


        if custom_dose_grid is not None:
            custom_pixel_spacing = custom_dose_grid["pixel_spacing"]
            custom_shape = custom_dose_grid["shape"]
            offsets = np.flip(custom_dose_grid["scorer_origin"] - np.asarray(
                [(custom_shape[2] * custom_pixel_spacing[2] - custom_pixel_spacing[2]) / 2,
                 (custom_shape[1] * custom_pixel_spacing[1] - custom_pixel_spacing[1]) / 2,
                 flip * (custom_shape[0] * custom_pixel_spacing[0] - custom_pixel_spacing[0]) / 2]) - np.asarray(plan.structures.x_y_z_origin))
            scorer_relative_position = np.asarray(custom_dose_grid["scorer_origin"]) - seed_trans
            full_input_file, sr_scorer_sequence = generate_topas_dose_grid(custom_pixel_spacing,
                                                                           custom_shape,
                                                                           scorer_relative_position, output_path,
                                                                           output_type, muen_path,
                                                                           True,
                                                                           generate_sr,
                                                                           TG43=False)
        else:
            full_input_file, sr_scorer_sequence = generate_topas_dose_grid(plan.structures.z_y_x_spacing,
                                                                           new_shape,
                                                                           [0, 0, 0], output_path,
                                                                           output_type, muen_path, False, generate_sr,
                                                                           TG43=False)
        full_input_file += "\n\n"
        seeds_text_input, air_kerma_strength, sr_source_sequence = generate_topas_seed_string(plan, photon_per_seed,
                                                                                              seed_trans,
                                                                                              generate_sr=generate_sr)
        full_input_file += seeds_text_input + "\n\n"
        full_input_file += geo_string + "\n\n" + add

        text_file = open(path_to_save_input_file, "w")
        text_file.write(full_input_file)
        text_file.close()

        if generate_sr:
            number_of_histories = NUM_generator("HAS PROPERTIES",
                                                CodeSequence_generator("30", "CUSTOM", "Number of histories"),
                                                nValue=total_particles)
            physics_package = TEXT_generator("HAS PROPERTIES",
                                             "low_energy_default",
                                             CodeSequence_generator("29", "CUSTOM", "Physics package"))
            code_version = TEXT_generator("HAS PROPERTIES",
                                          code_version,
                                          CodeSequence_generator("29", "CUSTOM", "Version"))

            sr_physics_sequence = CODE_generator("HAS ACQ CONTEXT",
                                                 CodeSequence_generator("27", "CUSTOM", "MC transport code"),
                                                 CodeSequence_generator("28", "CUSTOM", "TOPAS"),
                                                 [number_of_histories, physics_package, code_version])

            all_sr_sequence = [sr_geo_sequence, sr_source_sequence, sr_scorer_sequence, sr_physics_sequence]
        else:
            all_sr_sequence = None

        meta_data_dict = {"image_position_offset": np.asarray([offsets[2], offsets[1], offsets[0]]),
                          "dose_factor_offset": 1 / air_kerma_strength,
                          "flipped": flipped}

        return meta_data_dict, all_sr_sequence

    else:
        logging.warning("Dosimetry or Structures not built")


def generate_3d_index_mapping_for_structures(structures: Structures, list_of_desired_structures, path_to_save_to,
                                             flip, save_to_file=False, crop=False, crop_margin=20, sym=False):
    """

    :param sym:
    :param crop_margin:
    :param crop:
    :param structures:
    :param save_to_file:
    :param path_to_save_to:
    :param list_of_desired_structures:
    :return:
    """
    if crop:
        mask_dict, offsetz, offsety, offsetx = crop_phantom_to_structures(structures, list_of_desired_structures,
                                                                          crop_margin, sym)
        slices, rows, columns = mask_dict[list_of_desired_structures[0]].shape
        print("cropped:", slices, rows, columns)

    else:
        _, mask_dict = structures.get_3d_image_with_all_masks()
        slices, rows, columns = mask_dict[list_of_desired_structures[0]].shape
        offsetz, offsety, offsetx = 0, 0, 0

    new_index_3d_array = np.zeros([slices, rows, columns])
    it = 1
    for organs in list_of_desired_structures:
        binary_mask = mask_dict[organs]
        new_index_3d_array = np.ma.array(new_index_3d_array, mask=binary_mask).filled(it)
        it += 1

    new_index_3d_array = np.flip(new_index_3d_array, axis=0)
    if save_to_file:
        new_index_3d_array.astype(np.int16).tofile(path_to_save_to)

    return (slices, rows, columns), [flip * offsetz, offsety, offsetx]


def generate_topas_input_string_and_3d_mapping(structures: Structures, list_of_desired_structures,
                                               material_dict, path_to_save_to, flip=1, crop=False,
                                               crop_margin=20, sym=False, generate_sr=True):
    voxel_size_z, voxel_size_y, voxel_size_x = structures.z_y_x_spacing

    nb_z, nb_y, nb_x = structures.image_shape
    directory = os.path.dirname(path_to_save_to)
    file_name = ntpath.basename(path_to_save_to)
    origin = structures.x_y_z_origin
    tag_numbers = f"{len(list_of_desired_structures) + 1} 0"
    material_names = f"""{len(list_of_desired_structures) + 1} "TG186Water" """

    it = 1
    added_material = ["TG186Water"]
    sr_organ_list = []
    for organs in list_of_desired_structures:
        material_name = material_dict[organs]
        if generate_sr:
            material_def = MATERIAL_DEFINITION_TABLE[material_name]
            units = material_def.split(" ")[-1]
            density = float(material_def.split(" ")[-2])
            density_sequence = NUM_generator("HAS PROPERTIES",
                                             CodeSequence_generator("20", "CUSTOM", "Density"),
                                             CodeSequence_generator(units, "CUSTOM",
                                                                    units),
                                             density)
            material_name_sequence = TEXT_generator("HAS PROPERTIES",
                                                    material_name,
                                                    CodeSequence_generator("21", "CUSTOM", "Simulation material"))
            binary_mask_volume = NUM_generator("HAS PROPERTIES",
                                               CodeSequence_generator("109", "CUSTOM", "Binary Mask Volume"),
                                               CodeSequence_generator("mm^3", "CUSTOM",
                                                                      "mm^3"),
                                               structures.get_specific_mask(roi_name=organs,
                                                                            observation_label=organs).binary_volume)
            organ_used_sequence = CONTAINER_generator("CONTAINS",
                                                      [density_sequence, material_name_sequence, binary_mask_volume],
                                                      CodeSequence_generator("22", "CUSTOM", organs), "SEPERATE")
            sr_organ_list.append(organ_used_sequence)
        if material_name not in added_material:
            added_material.append(material_name)

        tag_numbers = tag_numbers + f" {it}"
        it += 1
        material_names = material_names + f""""{material_name}" """

    header = """
                # ====================================================== #
                #                      Materials                         #
                # ====================================================== #
            """
    material_definition = header + "\n\n"
    for material in added_material:
        if material in MATERIAL_DEFINITION_TABLE.keys():
            material_definition = material_definition + MATERIAL_DEFINITION_TABLE[material] + "\n\n"

    new_shape, offsets = generate_3d_index_mapping_for_structures(structures, list_of_desired_structures,
                                                                  flip=flip,
                                                                  save_to_file=True,
                                                                  path_to_save_to=path_to_save_to, crop=crop,
                                                                  crop_margin=crop_margin, sym=sym)
    transx = origin[0] + offsets[2] + (voxel_size_x * new_shape[2] - voxel_size_x) / 2
    transy = origin[1] + offsets[1] + (voxel_size_y * new_shape[1] - voxel_size_y) / 2
    transz = origin[2] + offsets[0] + flip * (new_shape[0] * voxel_size_z - voxel_size_z) / 2
    material_and_physics = material_definition + brachytherapy_physics_tle()
    patient_and_physics = material_and_physics + TG186_PATIENT.substitute(input_directory=directory,
                                                                          input_file_name=file_name,
                                                                          transx=transx,
                                                                          transy=transy,
                                                                          transz=transz,
                                                                          rotx="0.",
                                                                          roty="0.",
                                                                          rotz="0.",
                                                                          nb_of_columns=new_shape[2],
                                                                          nb_of_rows=new_shape[1],
                                                                          nb_of_slices=new_shape[0],
                                                                          voxel_size_x=voxel_size_x,
                                                                          voxel_size_z=voxel_size_z,
                                                                          voxel_size_y=voxel_size_y,
                                                                          tag_numbers=tag_numbers,
                                                                          material_names=material_names,
                                                                          hlx=new_shape[2] * voxel_size_x,
                                                                          hly=new_shape[1] * voxel_size_y,
                                                                          hlz=new_shape[0] * voxel_size_z)

    if generate_sr:
        contours_sequence = CONTAINER_generator("CONTAINS",
                                                sr_organ_list,
                                                CodeSequence_generator("24", "CUSTOM", "Contours"),
                                                "SEPERATE")
        material_attribution_sequence = CODE_generator("HAS CONCEPT MOD", CodeSequence_generator("25", "CUSTOM",
                                                                                                 "Material attribution method"),
                                                       CodeSequence_generator("26", "CUSTOM", "TG186"),
                                                       [contours_sequence])
        geo_sr_sequence = CODE_generator("HAS ACQ CONTEXT", CodeSequence_generator("27", "CUSTOM", "Type of geometry"),
                                         CodeSequence_generator("28", "CUSTOM", "Patient specific"),
                                         [material_attribution_sequence])
    else:
        geo_sr_sequence = None

    return patient_and_physics, new_shape, offsets, geo_sr_sequence


def generate_topas_dose_grid(voxel_spacing, scorer_shape, scorer_center, output_path, output_type, muen_path,
                             custom_dose_grid=False, generate_sr=True, TG43=False):
    if custom_dose_grid:
        defined_from = "Custom dose grid"
    else:
        if TG43:
            defined_from = "Clinical dose grid"
        else:
            defined_from = "CT"

    voxel_size_z, voxel_size_y, voxel_size_x = voxel_spacing
    nb_z, nb_y, nb_x = scorer_shape
    transx = scorer_center[0]
    transy = scorer_center[1]
    transz = scorer_center[2]
    hlx = voxel_size_x * nb_x / 2
    hly = voxel_size_y * nb_y / 2
    hlz = voxel_size_z * nb_z / 2

    dosimetry_string = tle_scorer_and_dose_grid_geometry(output_path=output_path, trans_x=str(transx) + " mm",
                                                         trans_y=str(transy) + " mm", trans_z=str(transz) + " mm",
                                                         rot_x="0. deg", rot_y="0. deg", rot_z="0. deg",
                                                         nb_of_columns_x_bins=nb_x,
                                                         nb_of_rows_y_bins=nb_y, nb_of_slices_z_bins=nb_z,
                                                         hlx=str(hlx) + " mm", hlz=str(hlz) + " mm",
                                                         hly=str(hly) + " mm",
                                                         output_type=output_type, mu_en_file_path=muen_path)

    if generate_sr:
        dose_mesurements_sequence = CODE_generator("HAS CONCEPT MOD",
                                                   CodeSequence_generator("12", "CUSTOM", "Dose mesured"),
                                                   CodeSequence_generator("13", "CUSTOM", "Tracklength estimator"))

        dose_grid_definition_sequence = CODE_generator("HAS CONCEPT MOD",
                                                       CodeSequence_generator("14", "CUSTOM", "Defined from"),
                                                       CodeSequence_generator("15", "CUSTOM", defined_from),
                                                       [dose_mesurements_sequence])

        scorer_type = CODE_generator("HAS CONCEPT MOD", CodeSequence_generator("16", "CUSTOM", "Scorer Type"),
                                     CodeSequence_generator("17", "CUSTOM", "Dose grid"),
                                     [dose_grid_definition_sequence])
        sr_scorer_sequence = CODE_generator("HAS ACQ CONTEXT", CodeSequence_generator("18", "CUSTOM", "MC measurement"),
                                            CodeSequence_generator("19", "CUSTOM", "Dose scorer"),
                                            [scorer_type])

    else:
        sr_scorer_sequence = None

    return dosimetry_string, sr_scorer_sequence


def generate_topas_seed_string(plan: LDRBrachyPlan, photon_per_seed: int, world_trans, generate_sr=True):
    all_sources_string = ""
    air_kerma_strength = None
    sr_source_sequence = None
    for sources in plan.list_of_sources:
        sources_string, air_kerma_strength, sr_source_sequence = generate_sources_topas_string(sources, photon_per_seed,
                                                                                               world_trans, False,
                                                                                               generate_sr)
        all_sources_string += sources_string + "\n\n"

    return all_sources_string, air_kerma_strength, sr_source_sequence


def generate_sources_topas_string(source: Sources, photon_per_seed, world_offset, time_feature=False, generate_sr=True):
    """

    :param struct_center_coords:
    :param source:
    :param photon_per_seed:
    :return:
    """

    if source.source_manufacturer == "Nucletron B.V." and source.source_isotope_name == "I-125":
        air_kerma_strength = iodine125_selectseed.AIR_KERMA_STRENGTH
        air_kerma_strength_units = "Gy cm^2/history"
        if not time_feature:
            seed_model = "iodine125_selectseed.iodine125_selectseed_multiseed"
            sources_topas_string = iodine125_selectseed.iodine125_selectseed_multiseed(source.positions.shape[0],
                                                                                       (source.positions[:, 0] -
                                                                                        world_offset[0]) / 10,
                                                                                       (source.positions[:, 1] -
                                                                                        world_offset[1]) / 10,
                                                                                       (source.positions[:, 2] -
                                                                                        world_offset[2]) / 10,
                                                                                       0,
                                                                                       0,
                                                                                       0,
                                                                                       histories_per_seed=photon_per_seed)
        else:
            times = np.ones(source.positions.shape[0])
            seed_model = "iodine125_selectseed_time_features"
            sources_topas_string = iodine125_selectseed_time_features(source.positions.shape[0], times,
                                                                      source.positions[:, 0] - world_offset[0],
                                                                      source.positions[:, 1] - world_offset[1],
                                                                      source.positions[:, 2] - world_offset[2],
                                                                      photon_per_seed * source.positions.shape[0])
    elif source.source_manufacturer == "IsoAid" and source.source_isotope_name == "I-125":
        air_kerma_strength = iodine125_iso_aid_iai_125a.AIR_KERMA_STRENGTH
        air_kerma_strength_units = "Gy cm^2/history"
        if not time_feature:
            seed_model = "iodine125_iso_aid_iai_125a.iodine125_iso_aid_iai_125a_multiseed"
            sources_topas_string = iodine125_iso_aid_iai_125a.iodine125_iso_aid_iai_125a_multiseed(source.positions.shape[0],
                                                                                       (source.positions[:, 0] -
                                                                                        world_offset[0]) / 10,
                                                                                       (source.positions[:, 1] -
                                                                                        world_offset[1]) / 10,
                                                                                       (source.positions[:, 2] -
                                                                                        world_offset[2]) / 10,
                                                                                       0,
                                                                                       0,
                                                                                       0,
                                                                                       histories_per_seed=photon_per_seed)
        else:
            times = np.ones(source.positions.shape[0])
            seed_model = "iodine125_iso_aid_iai_125a_time_features"
            sources_topas_string = iodine125_iso_aid_iai_125a.iodine125_iso_aid_iai_125a_time_features(source.positions.shape[0], times,
                                                                      source.positions[:, 0] - world_offset[0],
                                                                      source.positions[:, 1] - world_offset[1],
                                                                      source.positions[:, 2] - world_offset[2],
                                                                      photon_per_seed * source.positions.shape[0])

    elif source.source_manufacturer == "Amersham" and source.source_isotope_name == "I-125":
        air_kerma_strength = iodine125_oncoseed_6711.AIR_KERMA_STRENGTH
        air_kerma_strength_units = "Gy cm^2/history"
        if not time_feature:
            seed_model = "iodine125_oncoseed_6711.iodine125_oncoseed_6711_multiseed"
            sources_topas_string = iodine125_oncoseed_6711.iodine125_oncoseed_6711_multiseed(source.positions.shape[0],
                                                                                       (source.positions[:, 0] -
                                                                                        world_offset[0]) / 10,
                                                                                       (source.positions[:, 1] -
                                                                                        world_offset[1]) / 10,
                                                                                       (source.positions[:, 2] -
                                                                                        world_offset[2]) / 10,
                                                                                       0,
                                                                                       0,
                                                                                       0,
                                                                                       histories_per_seed=photon_per_seed)
        else:
            times = np.ones(source.positions.shape[0])
            seed_model = "iodine125_oncoseed_6711_time_features"
            sources_topas_string = iodine125_oncoseed_6711.iodine125_oncoseed_6711_time_features(source.positions.shape[0], times,
                                                                      source.positions[:, 0] - world_offset[0],
                                                                      source.positions[:, 1] - world_offset[1],
                                                                      source.positions[:, 2] - world_offset[2],
                                                                      photon_per_seed * source.positions.shape[0])
    else:
        raise NotImplementedError

    if generate_sr:
        air_kerma_squence = NUM_generator("HAS PROPERTIES", CodeSequence_generator("1", "CUSTOM", "AIR KERMA STRENGTH"),
                                          CodeSequence_generator(air_kerma_strength_units, "CUSTOM",
                                                                 air_kerma_strength_units), air_kerma_strength)
        brachy_source_sequence = CODE_generator("HAS CONCEPT MOD",
                                                CodeSequence_generator("2", "CUSTOM", "Source Model"),
                                                CodeSequence_generator("3", "CUSTOM",
                                                                       "TopasFileGenerator " + seed_model),
                                                [air_kerma_squence])
        source_origin_sequence = CODE_generator("HAS CONCEPT MOD", CodeSequence_generator("4", "CUSTOM", "Origin"),
                                                CodeSequence_generator("5", "CUSTOM", "Existing source"),
                                                [brachy_source_sequence])
        source_type_sequence = CODE_generator("HAS CONCEPT MOD", CodeSequence_generator("6", "CUSTOM", "Source type"),
                                              CodeSequence_generator("7", "CUSTOM", "LDR Brachytherapy"),
                                              [source_origin_sequence])
        particle_generation_sequence = CODE_generator("HAS CONCEPT MOD",
                                                      CodeSequence_generator("8", "CUSTOM", "Particle generation"),
                                                      CodeSequence_generator("9", "CUSTOM", "Volumetric"),
                                                      [source_type_sequence])
        sr_source_sequence = CODE_generator("HAS ACQ CONTEXT",
                                            CodeSequence_generator("10", "CUSTOM", "Source configuration"),
                                            CodeSequence_generator("11", "CUSTOM", "Reproduce patient treatment"),
                                            [particle_generation_sequence])

    else:
        sr_source_sequence = None

    return sources_topas_string, air_kerma_strength, sr_source_sequence


def crop_phantom_to_structures(structures: Structures, list_of_mask_names, crop_margin=30, sym=False):
    _, mask_dict = structures.get_3d_image_with_all_masks()

    image_shape = structures.image_shape
    spacing_z = structures.z_y_x_spacing[0]
    spacing_y = structures.z_y_x_spacing[1]
    spacing_x = structures.z_y_x_spacing[2]
    total_mask = np.zeros((image_shape[0], image_shape[1], image_shape[2]))
    for mask_name in list_of_mask_names:
        total_mask += mask_dict[mask_name]

    true_points = np.argwhere(total_mask)
    min_z = true_points[:, 0].min() - int(crop_margin / spacing_z)
    if min_z < 0:
        min_z = 0
    max_z = true_points[:, 0].max() + int(crop_margin / spacing_z)
    if max_z >= image_shape[0] - 1:
        max_z = image_shape[0] - 2
    min_y = true_points[:, 1].min() - int(crop_margin / spacing_y)
    if min_y < 0:
        min_y = 0
    max_y = true_points[:, 1].max() + int(crop_margin / spacing_y)
    if max_y >= image_shape[1] - 1:
        max_y = image_shape[1] - 2
    min_x = true_points[:, 2].min() - int(crop_margin / spacing_x)
    if min_x < 0:
        min_x = 0
    max_x = true_points[:, 2].max() + int(crop_margin / spacing_y)
    if max_x >= image_shape[2] - 1:
        max_x = image_shape[2] - 2

    if sym:
        i_min = max(min_z, image_shape[0] - max_z)
        j_min = max(min_y, image_shape[1] - max_y)
        k_min = max(min_x, image_shape[2] - max_x)
        i_max = max(-min_z, max_z - image_shape[0])
        j_max = max(-min_y, max_y - image_shape[1])
        k_max = max(-min_x, max_x - image_shape[2])
    else:
        i_min = min_z
        j_min = min_y
        k_min = min_x
        i_max = max_z - image_shape[0]
        j_max = max_y - image_shape[1]
        k_max = max_x - image_shape[2]

    offset_z = i_min * spacing_z
    offset_y = j_min * spacing_y
    offset_x = k_min * spacing_x

    cropped_masks = {}
    for mask_name in list_of_mask_names:
        cropped_masks[mask_name] = mask_dict[mask_name][i_min: i_max + 1, j_min: j_max + 1, k_min: k_max + 1]

    return cropped_masks, offset_z, offset_y, offset_x
