import logging
import ntpath
import os

import numpy as np
from dicom_rt_context_extractor.storage_objects.rt_plan_storage_classes import LDRBrachyPlan, Sources
from dicom_rt_context_extractor.storage_objects.rt_struct_storage_classes import Structures
from dicom_rt_context_extractor.storage_objects.rt_dose_storage_classes import Dosimetry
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
from topas_file_generator.scorers.dose_grid_from_dicom_rt import tle_scorer_and_dose_grid_geometry

TOPAS_MATERIAL_CONVERTER = {"prostate": "TG186Prostate",
                            "vessie": "TG186MeanMaleSoftTissue",
                            "rectum": "Air",
                            "uretre": "TG186MeanMaleSoftTissue",
                            "Bladder Neck": "TG186MeanMaleSoftTissue",
                            "calcification": "CALCIFICATION_ICRU46"}


def generate_whole_topas_input_file(plan: LDRBrachyPlan, total_particles: int, list_of_desired_structures, output_path,
                                    path_to_save_input_file,
                                    path_to_save_index, output_type, muen_path, add=""):
    total_seeds = 0
    for sources in plan.list_of_sources:
        total_seeds += len(sources.positions)

    photon_per_seed = int(total_particles / total_seeds)
    if plan.dosi_is_built and plan.structures_are_built:
        voxel_size_z, voxel_size_y, voxel_size_x = plan.structures.z_y_x_spacing
        origin = plan.structures.x_y_z_origin
        nb_z, nb_y, nb_x = plan.structures.image_shape
        transx = origin[0] + (nb_x * voxel_size_x - voxel_size_x) / 2
        transy = origin[1] + (nb_y * voxel_size_y - voxel_size_y) / 2
        transz = origin[2] - (nb_z * voxel_size_z - voxel_size_z) / 2

        full_input_file = generate_topas_seed_string(plan, photon_per_seed, (transx, transy, transz)) + "\n\n"
        full_input_file += generate_topas_input_string_and_3d_mapping(plan.structures,
                                                                      list_of_desired_structures,
                                                                      path_to_save_index) + "\n\n"
        full_input_file += generate_topas_scorer(plan.dosimetry, output_path, output_type, muen_path) + "\n\n" + add

        text_file = open(path_to_save_input_file, "w")
        text_file.write(full_input_file)
        text_file.close()

    else:
        logging.warning("Dosimetry or Structures not built")


def generate_3d_index_mapping_for_structures(structures: Structures, list_of_desired_structures, path_to_save_to,
                                             save_to_file=False,
                                             ):
    """

    :param structures:
    :param save_to_file:
    :param path_to_save_to:
    :param list_of_desired_structures:
    :return:
    """
    slices, rows, columns = structures.image_shape
    new_index_3d_array = np.zeros([slices, rows, columns])
    it = 1
    for organs in list_of_desired_structures:
        organ_mask = structures.get_specific_mask(organs, organs)
        binary_mask = organ_mask.get_3d_mask()
        new_index_3d_array = np.ma.array(new_index_3d_array, mask=binary_mask).filled(it)
        it += 1

    new_index_3d_array = np.flip(new_index_3d_array, axis=0)
    if save_to_file:
        new_index_3d_array.astype(np.int16).tofile(path_to_save_to)

    return new_index_3d_array


def generate_topas_input_string_and_3d_mapping(structures: Structures, list_of_desired_structures,
                                               path_to_save_to):
    voxel_size_z, voxel_size_y, voxel_size_x = structures.z_y_x_spacing
    nb_z, nb_y, nb_x = structures.image_shape
    directory = os.path.dirname(path_to_save_to)
    file_name = ntpath.basename(path_to_save_to)
    transx = (nb_x * voxel_size_x - voxel_size_x) / 2
    transy = (nb_y * voxel_size_y - voxel_size_y) / 2
    transz = - (nb_z * voxel_size_z - voxel_size_z) / 2

    tag_numbers = f"{len(list_of_desired_structures) + 1} 0"
    material_names = f"""{len(list_of_desired_structures) + 1} "TG186Water" """

    it = 1
    added_material = ["TG186Water"]
    for organs in list_of_desired_structures:
        material_name = TOPAS_MATERIAL_CONVERTER[organs]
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

    generate_3d_index_mapping_for_structures(structures, list_of_desired_structures, save_to_file=True,
                                             path_to_save_to=path_to_save_to)

    material_and_physics = material_definition + brachytherapy_physics_tle()
    patient_and_physics = material_and_physics + TG186_PATIENT.substitute(input_directory=directory,
                                                                          input_file_name=file_name,
                                                                          transx=transx,
                                                                          transy=transy, transz=transz, rotx="0.",
                                                                          roty="0.",
                                                                          rotz="0.",
                                                                          nb_of_columns=nb_x, nb_of_rows=nb_y,
                                                                          nb_of_slices=nb_z,
                                                                          voxel_size_x=voxel_size_x,
                                                                          voxel_size_z=voxel_size_z,
                                                                          voxel_size_y=voxel_size_y,
                                                                          tag_numbers=tag_numbers,
                                                                          material_names=material_names,
                                                                          hlx=nb_x * voxel_size_x,
                                                                          hly=nb_y * voxel_size_y,
                                                                          hlz=nb_z * voxel_size_z)

    return patient_and_physics


def generate_topas_scorer(clinical_dosi: Dosimetry, output_path, output_type, muen_path):
    # TODO actually use the values from the DIcom
    voxel_size_z, voxel_size_y, voxel_size_x = 2, 0.37109375, 0.37109375
    nb_z, nb_y, nb_x = 99, 512, 512
    originx = 0.0
    originy = 0.0
    originz = 0.0
    transx = originx + (nb_x * voxel_size_x - voxel_size_x) / 2
    transy = originy + (nb_y * voxel_size_y - voxel_size_y) / 2
    transz = originz - (nb_z * voxel_size_z - voxel_size_z) / 2
    hlx = voxel_size_x * nb_x / 2
    hly = voxel_size_y * nb_y / 2
    hlz = voxel_size_z * nb_z / 2

    dosimetry_string = tle_scorer_and_dose_grid_geometry(output_path=output_path, trans_x=transx,
                                                         trans_y=transy, trans_z=transz, rot_x="0.", rot_y="0.",
                                                         rot_z="0.", nb_of_columns_x_bins=nb_x, nb_of_rows_y_bins=nb_y,
                                                         nb_of_slices_z_bins=nb_z, hlx=hlx, hlz=hlz, hly=hly,
                                                         output_type=output_type, mu_en_file_path=muen_path)

    return dosimetry_string


def generate_topas_seed_string(plan: LDRBrachyPlan, photon_per_seed: int, struct_center_coords):
    all_sources_string = ""
    for sources in plan.list_of_sources:
        all_sources_string = all_sources_string + generate_sources_topas_string(sources,
                                                                                photon_per_seed,
                                                                                struct_center_coords) + "\n\n"

    return all_sources_string


def generate_sources_topas_string(source: Sources, photon_per_seed, struct_center_coords):
    """

    :param struct_center_coords:
    :param source:
    :param photon_per_seed:
    :return:
    """
    if source.source_manufacturer == "Nucletron B.V." and source.source_isotope_name == "I-125":
        sources_topas_string = iodine125_selectseed.iodine125_selectseed_multiseed(source.positions.shape[0],
                                                                                   source.positions[:, 0],
                                                                                   source.positions[:, 1],
                                                                                   source.positions[:, 2],
                                                                                   struct_center_coords[0],
                                                                                   struct_center_coords[1],
                                                                                   struct_center_coords[2],
                                                                                   histories_per_seed=photon_per_seed)

    else:
        raise NotImplementedError

    return sources_topas_string
