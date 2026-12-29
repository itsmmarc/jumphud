// CLASS: SOLDIER, #based by cfg/jumphud/jh_bspeedo_class.txt. The horizontal bar uses Soldier's ranges with 1100 in the
// middle (hspeedo_bar_sol). Soldier's vertical speed has no range (jh_bspeedo_class_v.txt), so no markers.
"speedo_bars_soldier.res"{
    "barspeedos"
    {
        "hspeedo_container" {
            "hspeedo" {
                "image"     "../speedo/bar/hspeedo_bar_sol"
            }
            "hspeedo_sweetspots" {
                "hspeedo_sweetspot_1" {
                    "image"     "../speedo/bar/sweetspot_v_h_1"     // 1100
                }
                "hspeedo_sweetspot_2" {
                    "visible"   "0"
                }
            }
        }
        "vspeedo_container" {
            "vspeedo_sweetspots" {
                "visible"   "0"
            }
        }
    }
}
