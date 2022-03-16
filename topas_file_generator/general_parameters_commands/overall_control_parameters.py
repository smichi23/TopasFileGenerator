from string import Template

OVERALL_CONTROL_ALL_PARAMETERS = Template("""
i:Ts/Seed                                    = ${seed}
i:Ts/MaxStepNumber                           = ${max_step_number}
i:Ts/MaxInterruptedHistories                 = ${max_interrupted_histories}
b:Ts/DumpParameters                          = ${dump_parameters}
b:Ts/DumpNonDefaultParameters                = ${dump_non_default_parameters}
b:Ts/ListUnusedParameters                    = ${list_unused_parameters}
i:Ts/ShowHistoryCountAtInterval              = ${show_history_count_at_interval}
b:Ts/ShowHistoryCountLessFrequentlyAsSimulationProgresses = ${show_history_count_less_frequently_as_simulation_progresses}
i:Ts/MaxShowHistoryCountInterval             = ${max_show_history_count_interval}
b:Ts/ShowHistoryCountOnSingleLine            = ${show_history_count_on_single_line}
b:Ts/IncludeTimeInHistoryCount               = ${include_time_in_history_count}
i:Ts/RunIDPadding                            = ${run_is_padding}
b:Ts/PauseBeforeInit                         = ${pause_before_init}
b:Ts/PauseBeforeSequence                     = ${pause_before_sequence}
b:Ts/PauseBeforeQuit                         = ${pause_before_quit}
i:Ts/RunVerbosity                            = ${run_verbosity}
i:Ts/EventVerbosity                          = ${event_verbosity}
i:Ts/TrackingVerbosity                       = ${tracking_verbosity}
i:Ts/SequenceVerbosity                       = ${sequence_verbosity}
b:Ts/QuitIfManyHistoriesSeemAnomalous        = ${quit_if_many_histories_seem_anomalous}
i:Ts/NumberOfAnomalousHistoriesToAllowInARow = ${number_of_anomalous_histories_to_allow_in_a_row}
b:Ts/RestoreResultsFromFile                  = ${restore_results_from_file}
i:Ts/NumberOfThreads                         = ${number_of_threads}
b:Ts/BufferThreadOutput                      = ${buffer_thread_output}
b:Ts/TreatExcitedIonsAsGroundState           = ${treat_excited_ions_as_ground_state}
s:Ts/G4DataDirectory                         = ${geant4_directory})
""")

OVERALL_CONTROL_REDUCED_LIST = Template("""
##### OVERALL CONTROL #####
i:Ts/Seed                       = ${seed}
i:Ts/NumberOfThreads            = ${number_of_threads}
b:Ts/PauseBeforeQuit            = ${pause_before_quit}
i:Ts/ShowHistoryCountAtInterval = ${show_history_count_at_interval}
b:Ts/IncludeTimeInHistoryCount  = ${include_time_in_history_count}
i:Ts/MaxStepNumber              = ${max_step_number}
""")


def overall_control_parameters(seed='1',
                               number_of_threads='0',
                               pause_before_quit='"False"',
                               show_history_count_at_interval='1000',
                               include_time_in_history_count='"True"',
                               max_step_number='100000000'):
    return OVERALL_CONTROL_REDUCED_LIST.substitute(seed=seed,
                                                   number_of_threads=number_of_threads,
                                                   pause_before_quit=pause_before_quit,
                                                   show_history_count_at_interval=show_history_count_at_interval,
                                                   include_time_in_history_count=include_time_in_history_count,
                                                   max_step_number=max_step_number)


#print(overall_control_parameters())
