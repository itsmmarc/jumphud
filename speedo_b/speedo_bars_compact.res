// COMPACT: the vertical bar on its side, 2 units above the horizontal one, both 90 long (SpeedoBars.svelte in the
// mockup). Each bar draws its own caps and outline, as when the other one is off. vspeedo_bar_h and the v_h markers
// use a 1 / 4400 scale, so 1100 sits in the middle and 2200 at the right cap.
// #based after the visibility files: speedo_bars_h_off.res moves the bar down to the bottom row and wins.
"speedo_bars_compact.res"{
    "barspeedos"
    {
        "combined_overlay" {    // the L's shared corner
            "visible"   "0"
        }
        "vspeedo_container" {
            "ypos"      "rs1-7"
            "wide"      "f0"
            "tall"      "5"
            "vspeedo" {
                "image"     "../speedo/bar/vspeedo_bar_h"
            }
            "vspeedo_overlay" {
                "visible"   "1"
                // same names as the upright bar's, so the overlay type files still show and hide them
                "vspeedo_overlay_top" {     // the right cap (2200)
                    "xpos"      "0"
                    "wide"      "f0"
                    "image"     "../speedo/bar/overlay_h_minimal_right"
                }
                "vspeedo_overlay_bottom" {  // the left cap (0)
                    "xpos"      "0"
                    "wide"      "f0"
                    "image"     "../speedo/bar/overlay_h_minimal_left"
                }
                "vspeedo_overlay_left" {    // outline: top line
                    "xpos"      "0"
                    "ypos"      "0"
                    "wide"      "f0"
                    "tall"      "1"
                    "image"     "../speedo/bar/overlay_h_outline_top"
                }
                "vspeedo_overlay_right" {   // outline: bottom line
                    "xpos"      "0"
                    "ypos"      "rs1"
                    "wide"      "f0"
                    "tall"      "1"
                    "image"     "../speedo/bar/overlay_h_outline_top"
                }
            }
            "vspeedo_sweetspots" {
                "vspeedo_sweetspot_1" {
                    "image"     "../speedo/bar/sweetspot_v_h_1"
                }
                "vspeedo_sweetspot_2" {
                    "image"     "../speedo/bar/sweetspot_v_h_2"
                }
            }
        }
        "hspeedo_container" {
            "hspeedo_overlay" {
                "visible"   "1"
            }
        }
        "background_container" {
            // both as the horizontal bar's when the vertical one is off (speedo_bars_v_off.res)
            "vspeedo_background" {
                "XPos"      "1"
                "YPos"      "rs1-7"
                "Wide"      "p0.5"
                "Tall"      "5"
            }
            "hspeedo_background" {
                "XPos"      "1"
                "Wide"      "p0.5"
            }
        }
    }
}
