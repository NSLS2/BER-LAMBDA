metadata_key_mapping = {
  'Project': {
    'Project_ID': {'cbf': [], 'pdb': []},
    'PI': {'cbf': [], 'pdb': []},
    'Institution': {'cbf': [], 'pdb': []},
    'Beamline': {'cbf': [], 'pdb': []},
    'Date': {'cbf': [], 'pdb': []}
  },
  'Sample': {
    'Sample_Name': {'cbf': [], 'pdb': []},
    'Protein_Name': {'cbf': [], 'pdb': []},
    'Construct': {'cbf': [], 'pdb': []},
    'Tag': {'cbf': [], 'pdb': []},
    'Mutations': {'cbf': [], 'pdb': []},
    'Expression_System': {'cbf': [], 'pdb': []},
    'Buffer': {'cbf': [], 'pdb': []},
    'Ligand': {'cbf': [], 'pdb': []}
  },
  'Crystallization': {
    'Crystallization_Method': {'cbf': [], 'pdb': []},
    'Crystallization_Condition': {'cbf': [], 'pdb': []},
    'Drop_Volume_uL': {'cbf': [], 'pdb': []},
    'Protein_Concentration_mg_per_mL': {'cbf': [], 'pdb': []},
    'Crystal_Size_mm': {'cbf': [], 'pdb': []},
    'Cryo_Protectant': {'cbf': [], 'pdb': []},
    'Crystal_ID': {'cbf': [], 'pdb': []}
  },
  'Mounting': {
    'Loop_Size_mm': {'cbf': [], 'pdb': []},
    'Mounting_Temperature_K': {'cbf': [], 'pdb': []},
    'Mount_Type': {'cbf': [], 'pdb': []}
  },
  'Data_Collection': {
    'Wavelength_A': {'cbf': ['Wavelength'], 'pdb': ['_diffrn_radiation.wavelength',
                                                     '_diffrn_radiation_wavelength.wavelength',
                                                     '_exptl_crystal.wavelength',
                                                     '_emission.wavelength']},
    'Detector': {'cbf': ['Detector'], 'pdb': ['_diffrn_detector.type', '_diffrn_detector.details']},
    'Detector_Distance_mm': {'cbf': ['Detector_distance'], 'pdb': ['_diffrn_detector.distance']},
    'Beam_Center_X_px': {'cbf': ['Beam_xy'], 'pdb': ['_array_structure_list_axis.offset']},
    'Beam_Center_Y_px': {'cbf': ['Beam_xy'], 'pdb': ['_array_structure_list_axis.offset']},
    'Exposure_Time_s': {'cbf': ['Exposure_time'], 'pdb': ['_diffrn_radiation.exposure_time',
                                                           '_diffrn_frame_data.exposure_time']},
    'Oscillation_per_Image_deg': {'cbf': ['Angle_increment'], 'pdb': ['_diffrn_scan.angle_increment']},
    'Number_of_Images': {'cbf': ['Nimages', 'Number_of_Images'], 'pdb': ['_diffrn_scan.frames']},
    'Total_Rotation_deg': {'cbf': ['Total_Rotation'], 'pdb': ['_diffrn_scan.angle_range']},
    'Start_Angle_deg': {'cbf': ['Start_angle'], 'pdb': ['_diffrn_scan.start_angle']},
    'End_Angle_deg': {'cbf': ['End_angle'], 'pdb': ['_diffrn_scan.end_angle']},
    'Scan_Direction': {'cbf': ['Direction'], 'pdb': ['_diffrn_scan.scan_direction']},
    'Beamstop_Distance_mm': {'cbf': ['Beamstop_distance'], 'pdb': ['_diffrn_detector.beam_stop']},
    'Pixel_Size_um': {'cbf': ['Pixel_size'], 'pdb': ['_array_structure_list.paddle']}
  },
  'Data_Processing': {
    'Space_Group': {'cbf': [], 'pdb': ['_symmetry.space_group_name_h-m',
                                       '_symmetry.pdbx_full_space_group_name_h-m',
                                       '_space_group.name_h-m_alt']},
    'Unit_Cell_a': {'cbf': [], 'pdb': ['_cell.length_a']},
    'Unit_Cell_b': {'cbf': [], 'pdb': ['_cell.length_b']},
    'Unit_Cell_c': {'cbf': [], 'pdb': ['_cell.length_c']},
    'Unit_Cell_alpha': {'cbf': [], 'pdb': ['_cell.angle_alpha']},
    'Unit_Cell_beta': {'cbf': [], 'pdb': ['_cell.angle_beta']},
    'Unit_Cell_gamma': {'cbf': [], 'pdb': ['_cell.angle_gamma']},
    'Resolution_High_A': {'cbf': [], 'pdb': ['_reflns.d_resolution_high', '_reflns_shell.d_res_high']},
    'Resolution_Low_A': {'cbf': [], 'pdb': ['_reflns.d_resolution_low', '_reflns_shell.d_res_low']},
    'Completeness_Total_percent': {'cbf': [], 'pdb': ['_reflns.percent_possible_obs',
                                                      '_reflns.pdbx_percent_possible_obs',
                                                      '_reflns_shell.percent_possible_all']},
    'Multiplicity': {'cbf': [], 'pdb': ['_reflns.pdbx_redundancy', '_reflns_shell.redundancy']},
    'Mean_I_over_sigmaI': {'cbf': [], 'pdb': ['_reflns.pdbx_neti_over_sigmai',
                                              '_reflns.meani_over_sigi_all',
                                              '_reflns_shell.meanI_over_sigI_all']},
    'CC1/2': {'cbf': [], 'pdb': ['_reflns.pdbx_cc_half', '_reflns_shell.cc_half']},
    'Rmerge': {'cbf': [], 'pdb': ['_reflns.pdbx_rmerge_i_all',
                                  '_reflns.rmerge_f_all',
                                  '_reflns_shell.rmerge_i_obs']},
    'Rpim': {'cbf': [], 'pdb': ['_reflns.pdbx_rpim_i_all', '_reflns_shell.r_pim_i_obs']},
    'Wilson_B_A2': {'cbf': [], 'pdb': ['_reflns.b_iso_wilson_estimate']}
  },
  'PDB_Headers': {
    'TITLE': {'cbf': [], 'pdb': ['_struct.title']},
    'KEYWDS': {'cbf': [], 'pdb': ['_struct_keywords.text', '_struct_keywords.pdbx_keywords']},
    'AUTHOR': {'cbf': [], 'pdb': ['_audit_author.name']},
    'CRYST1': {'cbf': [], 'pdb': ['_cell.length_a',
                                  '_cell.length_b',
                                  '_cell.length_c',
                                  '_cell.angle_alpha',
                                  '_cell.angle_beta',
                                  '_cell.angle_gamma',
                                  '_symmetry.space_group_name_h-m']}
  },
  'Scaling': {
    'Program': {'cbf': [], 'pdb': []},
    'Version': {'cbf': [], 'pdb': []},
    'Anomalous': {'cbf': [], 'pdb': []},
    'Notes': {'cbf': [], 'pdb': []}
  },
  'Refinement': {
    'Program': {'cbf': [], 'pdb': []},
    'Version': {'cbf': [], 'pdb': []},
    'Resolution_Work_A': {'cbf': [], 'pdb': []},
    'Resolution_Free_A': {'cbf': [], 'pdb': []},
    'Rwork': {'cbf': [], 'pdb': []},
    'Rfree': {'cbf': [], 'pdb': []},
    'Number_Of_Atoms': {'cbf': [], 'pdb': []},
    'RMSD_Bonds_A': {'cbf': [], 'pdb': []},
    'RMSD_Angles_deg': {'cbf': [], 'pdb': []},
    'Ramachandran_Favored_percent': {'cbf': [], 'pdb': []},
    'Ramachandran_Outliers_percent': {'cbf': [], 'pdb': []},
    'Clashscore': {'cbf': [], 'pdb': []}
  },
  'Deposition': {
    'PDB_ID': {'cbf': [], 'pdb': []},
    'EMDB_ID': {'cbf': [], 'pdb': []},
    'BMRB_ID': {'cbf': [], 'pdb': []},
    'DOI': {'cbf': [], 'pdb': []}
  },
  'Files': {
    'Raw_Data_Path': {'cbf': [], 'pdb': []},
    'Processed_Data_Path': {'cbf': [], 'pdb': []},
    'PDB_File': {'cbf': [], 'pdb': []},
    'MTZ_File': {'cbf': [], 'pdb': []},
    'Log_Files': {'cbf': [], 'pdb': []}
  },
  'Notes': {
    'General_Notes': {'cbf': [], 'pdb': []}
  }
}

