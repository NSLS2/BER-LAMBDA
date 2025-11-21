metadata_key_mapping_mmcif_only = {
    "Project": {
        "Project_ID": [],
        "PI": [
            "_audit_author.name",
        ],
        "Institution": [
        ],
        "Beamline": [
        ],
        "Date": [
            "_pdbx_audit_revision_history.revision_date"
        ]
    },

    "Sample": {
        "Sample_Name": [
        ],
        "Protein_Name": [
            "_entity_src_gen.pdbx_gene_src_scientific_name",
            "_entity.pdbx_description",
            "_struct.title"
        ],
        "Construct": [
        ],
        "Tag": [
        ],
        "Mutations": [
        ],
        "Expression_System": [
            "_entity_src_gen.host_org_scientific_name",
            "_entity_src_gen.pdbx_host_org_strain",
            "_entity_src_gen.pdbx_host_org_cell_line"
        ],
        "Buffer": [
            "_exptl_crystal_grow.pdbx_details",
            "_pdbx_buffer_info.buffer_name"
        ],
        "Ligand": [
        ]
    },

    "Crystallization": {
        "Crystallization_Method": [
            "_exptl_crystal_grow.method"
        ],
        "Crystallization_Condition": [
            "_exptl_crystal_grow.pdbx_details",
            "_exptl_crystal_grow.solution_id"
        ],
        "Drop_Volume_uL": [
            "_exptl_crystal_grow.details"
        ],
        "Protein_Concentration_mg_per_mL": [
            "_exptl_crystal_grow.pdbx_crystal_concentration"
        ],
        "Crystal_Size_mm": [
            "_exptl_crystal_grow.crystal_id"
        ],
        "Cryo_Protectant": [
            "_exptl_crystal_grow.pdbx_details"
        ],
        "Crystal_ID": [
            "_exptl_crystal_grow.details"
        ]
    },

    "Mounting": {
        "Loop_Size_mm": [
        ],
        "Mounting_Temperature_K": [
        ],
        "Mount_Type": [
            "_diffrn.crystal_id",
            "_diffrn.crystal_treatment"
        ]
    },

    "Data_Collection": {
        "Wavelength_A": [
            "_diffrn_radiation.wavelength",
            "_diffrn_radiation_wavelength.wavelength",
            "_exptl_crystal.wavelength",
            "_emission.wavelength"
        ],
        "Detector": [
            "_diffrn_detector.type",
            "_diffrn_detector.details"
        ],
        "Detector_Distance_mm": [
            "_diffrn_detector.distance"
        ],
        "Beam_Center_X_px": [
            "_array_structure_list_axis.offset"
        ],
        "Beam_Center_Y_px": [
            "_array_structure_list_axis.offset"
        ],
        "Exposure_Time_s": [
            "_diffrn_radiation.exposure_time",
            "_diffrn_frame_data.exposure_time"
        ],
        "Oscillation_per_Image_deg": [
            "_diffrn_scan.angle_increment"
        ],
        "Number_of_Images": [
            "_diffrn_scan.frames"
        ],
        "Total_Rotation_deg": [
            "_diffrn_scan.angle_range"
        ],
        "Start_Angle_deg": [
            "_diffrn_scan.start_angle"
        ],
        "End_Angle_deg": [
            "_diffrn_scan.end_angle"
        ],
        "Scan_Direction": [
            "_diffrn_scan.scan_direction"
        ],
        "Beamstop_Distance_mm": [
            "_diffrn_detector.beam_stop"
        ],
        "Pixel_Size_um": [
            "_array_structure_list.paddle"
        ]
    },

    "Data_Processing": {
        "Space_Group": [
            "_symmetry.space_group_name_h-m",
            "_symmetry.pdbx_full_space_group_name_h-m",
            "_space_group.name_h-m_alt"
        ],
        "Unit_Cell_a": [
            "_cell.length_a"
        ],
        "Unit_Cell_b": [
            "_cell.length_b"
        ],
        "Unit_Cell_c": [
            "_cell.length_c"
        ],
        "Unit_Cell_alpha": [
            "_cell.angle_alpha"
        ],
        "Unit_Cell_beta": [
            "_cell.angle_beta"
        ],
        "Unit_Cell_gamma": [
            "_cell.angle_gamma"
        ],
        "Resolution_High_A": [
            "_reflns.d_resolution_high",
            "_reflns_shell.d_res_high"
        ],
        "Resolution_Low_A": [
            "_reflns.d_resolution_low",
            "_reflns_shell.d_res_low"
        ],
        "Completeness_Total_percent": [
            "_reflns.percent_possible_obs",
            "_reflns.pdbx_percent_possible_obs",
            "_reflns_shell.percent_possible_all"
        ],
        "Multiplicity": [
            "_reflns.pdbx_redundancy",
            "_reflns_shell.redundancy"
        ],
        "Mean_I_over_sigmaI": [
            "_reflns.pdbx_neti_over_sigmai",
            "_reflns.meani_over_sigi_all",
            "_reflns_shell.meanI_over_sigI_all"
        ],
        "CC1/2": [
            "_reflns.pdbx_cc_half",
            "_reflns_shell.cc_half"
        ],
        "Rmerge": [
            "_reflns.pdbx_rmerge_i_all",
            "_reflns.rmerge_f_all",
            "_reflns_shell.rmerge_i_obs"
        ],
        "Rpim": [
            "_reflns.pdbx_rpim_i_all",
            "_reflns_shell.r_pim_i_obs"
        ],
        "Wilson_B_A2": [
            "_reflns.b_iso_wilson_estimate"
        ]
    },

    "PDB_Headers": {
        "TITLE": [
            "_struct.title"
        ],
        "KEYWDS": [
            "_struct_keywords.text",
            "_struct_keywords.pdbx_keywords"
        ],
        "AUTHOR": [
            "_audit_author.name"
        ],
        "CRYST1": [
            "_cell.length_a",
            "_cell.length_b",
            "_cell.length_c",
            "_cell.angle_alpha",
            "_cell.angle_beta",
            "_cell.angle_gamma",
            "_symmetry.space_group_name_h-m"
        ]
    },

    "Scaling": {
        "Program": [
            "_software.name"
        ],
        "Version": [
            "_software.version"
        ],
        "Anomalous": [
            "_reflns.pdbx_anomalous_flag"
        ],
        "Notes": [
            "_reflns.details"
        ]
    },

    "Refinement": {
        "Program": [
            "_software.name",
            "_refine.pdbx_refine_id",
            "_refine.details"
        ],
        "Version": [
            "_software.version"
        ],
        "Resolution_Work_A": [
            "_refine.ls_d_res_high",
            "_refine.ls_d_res_low"
        ],
        "Resolution_Free_A": [
            "_refine.ls_d_res_high"
        ],
        "Rwork": [
            "_refine.R_factor_work",
            "_refine.ls_R_factor_R_work"
        ],
        "Rfree": [
            "_refine.R_free"
        ],
        "Number_Of_Atoms": [
            "_refine.ls_number_atoms_all",
            "_refine_hist.number_atoms_total"
        ],
        "RMSD_Bonds_A": [
            "_refine.ls_rms_bond"
        ],
        "RMSD_Angles_deg": [
            "_refine.ls_rms_angle"
        ],
        "Ramachandran_Favored_percent": [
            "_pdbx_validate_rama.percent_favored",
            "_pdbx_validate_rama.favored"
        ],
        "Ramachandran_Outliers_percent": [
            "_pdbx_validate_rama.percent_outliers",
            "_pdbx_validate_rama.outliers"
        ],
        "Clashscore": [
            "_pdbx_validate_close_contact.overall_clashscore",
            "_pdbx_validate_close_contact.global_clashscore"
        ]
    },

    "Deposition": {
        "PDB_ID": [
            "_entry.id"
        ],
        "EMDB_ID": [
            "_em_3d_reconstruction.entry_id",
            "_em_depui.deposit_group_id"
        ],
        "BMRB_ID": [
            "_database_2.database_code",
            "_database_2.database_id"
        ],
        "DOI": [
            "_pdbx_database_status.entry_id_doi",
            "_citation.pdbx_database_id_DOI"
        ]
    },

    "Files": {
        "Raw_Data_Path": [
        ],
        "Processed_Data_Path": [
            "_pdbx_data_processing_file.file_name",
        ],
        "PDB_File": [
        ],
        "MTZ_File": [
        ],
        "Log_Files": [
        ]
    },

    "Notes": {
        "General_Notes": [
            "_database_PDB_remark.text"
        ]
    }
}

