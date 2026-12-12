"speedo_bars_h_off.res"{
    "barspeedos"
    {
        "combined_overlay" {    // invisible when either speedo is disabled
                "visible" "0"
        }
        "vspeedo_container" {
            "ypos"      "rs1"   // Compact: the bottom row (the same place as 0 for the upright, full-height bar)
            "vspeedo_overlay" { // visible when hspeedo is disabled
                "visible"   "1"
            }
        }
        "hspeedo_container" {
            "visible"   "0"
        }
        "background_container" {
            "vspeedo_background" {
                "YPos"      "rs1"   // Compact: the bottom row (already rs1 for the upright bar)
            }
            "hspeedo_background" {
                "visible"   "0"
            }
        }
    }
}