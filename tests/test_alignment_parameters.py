import pytest

from MultiTrack.Parameters.AlignmentParameters import AlignmentParameters


def test_alignment_point_ratio_is_required():
    with pytest.raises(ValueError, match="minimum_valid_alignment_point_ratio is required"):
        AlignmentParameters({})


def test_alignment_point_ratio_can_be_disabled():
    parameters = AlignmentParameters({"minimum_valid_alignment_point_ratio": 0.0})

    assert parameters.minimum_valid_alignment_point_ratio == 0.0
    assert parameters.to_dict()["minimum_valid_alignment_point_ratio"] == 0.0


@pytest.mark.parametrize("ratio", [-0.01, 1.01])
def test_alignment_point_ratio_must_be_between_zero_and_one(ratio):
    with pytest.raises(ValueError, match="minimum_valid_alignment_point_ratio"):
        AlignmentParameters({"minimum_valid_alignment_point_ratio": ratio})
