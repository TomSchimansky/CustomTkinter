from customtkinter.windows.widgets.scaling.scaling_base_class import CTkScalingBaseClass


def test_reset_geometry_passes_through_scaling():
    window = object.__new__(CTkScalingBaseClass)
    window._CTkScalingBaseClass__scaling_type = "window"
    window._CTkScalingBaseClass__window_scaling = 2
    assert window._apply_geometry_scaling("") == ""
    assert window._apply_geometry_scaling("120x60") == "240x120"
