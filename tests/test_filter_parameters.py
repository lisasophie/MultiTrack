from MultiTrack.Parameters.FilterParameters import FilterParameters


def test_none_strings_disable_filter_parameters():
    parameters = FilterParameters({
        "cross_correlation_threshold_movement": "none",
        "level_of_detection_quantile": "none",
        "number_of_points_for_level_of_detection": "none",
        "difference_movement_bearing_threshold": "none",
        "difference_movement_bearing_moving_window_size": "none",
        "standard_deviation_movement_bearing_threshold": "none",
        "standard_deviation_movement_bearing_moving_window_size": "none",
        "difference_movement_rate_threshold": "none",
        "difference_movement_rate_moving_window_size": "none",
        "standard_deviation_movement_rate_threshold": "none",
        "standard_deviation_movement_rate_moving_window_size": "none",
        "maximal_fraction_depth_change_of_3d_displacement": "none",
    })

    assert all(value is None for value in vars(parameters).values())


def test_none_matching_is_case_insensitive_and_whitespace_tolerant():
    parameters = FilterParameters({
        "cross_correlation_threshold_movement": " NONE ",
        "level_of_detection_quantile": "Null",
        "number_of_points_for_level_of_detection": "",
    })

    assert parameters.cross_correlation_threshold_movement is None
    assert parameters.level_of_detection_quantile is None
    assert parameters.number_of_points_for_level_of_detection is None

