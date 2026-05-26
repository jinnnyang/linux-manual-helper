---
title: gl_wtriangle(3) - Linux man page
source: "https://linux.die.net/man/3/gl_wtriangle"
---

# gl_wtriangle(3) - Linux man page

## Name

gl_wtriangle - draw a shadowed pixmap mapped on a triangle

## Synopsis

**#include <triangle.h>**

**typedef struct {**  
**unsigned char *** *bitmap1* **;**  
**unsigned char *** *bitmap2* **;**  
**int** *bf* **;**  
**}** *TD_tridata* **;**

**void gl_wtriangle(int** *x0* **, int** *y0* **, int** *xd0* **, int** *yd0* **, int** *z0* **, int** *x1* **, int** *y1* **, int** *xd1* **, int** *yd1* **, int** *z1* **, int** *x2* **, int** *y2* **, int** *xd2* **, int** *yd2* **, int** *z2* **, TD_tridata *** *tri* **);**

## Description

Draws a triangle at points 0, 1, 2 by mapping the pixmaps defined in the **TD_triangle** structure into the triangle.

The *xd* and *yd* values represent the triangle on the bitmap and the *x* and *y* values represent the triangle on the screen. The *z* values represent an additional value which will be added to the color that is looked up from the pixmap data. Once again, if the current context is more than 8 bits then the result is interpreted as an index to the same lookup table. See ***[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)* for more details on shadowing.

**gl_wtriangle** is used to draw wrapped surfaces **with** shadowing interpolation. The function ***[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)* does it without shadowing.

*bitmap1* defines the back side of the triangle, *bitmap2* the front.

The *bf* value is used to tell the routine to draw the backside if it is facing the other way. *bf* tells which way the triangle should be facing to show the front, since you will more than likely require both combinations.

*bf* **= 2** defines the back to be drawn when the points are arranged clockwise, *bf* **= 3** defines the back to be drawn when the points are arranged counter clockwise, *bf* **= -1** will probably always draw the front.

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. Yo don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## See Also

***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)* , ***[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)* , ***[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)* , ***[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3)* , ***[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3)* , ***[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW2PKaGXUvRRWdoa9wMbJSLExgXgrO3t8yJehqDnHBHiPd6qahm03YwLdVShxbA0obvIm9WM7fHYVzGYX8X4l16zz0JQrvBnMsla9UOJoPOp-J9bxqiYojLeFbenjmXJm_8H89J2w911_TkQK_KTziwZ0c85TJbDtEUZ7s69FXUlHRkrR4KL8cBxlFDxpmqBATZJLvrvNU7dSflcgbSOqpXb961KVdcxJx-cYy2SRCICM_Y3RNsOEc6JPY4kkULYeqI-Oq9CCnPTLVWSVnbmBeYP8eFl6mXOocU_uxC4mI3R3JSe2hxbuttQcd9R7orzZ7dsXK4aukbLMWGmhDIuGfxKmT8d8okEaXiyMDUESc9LoNsGKdiy2SnKCPpx0mQEghdzUrXebJ6xWzjEI65mNKNvdksTcx2JIaFxXohNaRturf9MqLXr3-lB6TzRvguk-LVi0C1cv4S2kaOhQn2N9-hPtgc33TyCo5z_iqjoGHJrC36784sasWL-evPt25Z54S2IhG0mVdAT1_M3VUs-OjpveDzZv9qSxc6QigLzCl1GKHIcU8b7zrl92El-fbrcnvTfvQ1gsvW_JRPxewzP7noe3Hky2oqJk-cv6kPTaqSKMBQnmsMTZmw6c7AVj5vF07zBrIuuTEjpHCsKx80crp-PSWx0P33_NrAfWThcsJakOlpr1xH-_jKObye6oApG9rtlpSwRLcZ1eHMdq-T5-lQhHB2hSgnpxw53IC96G3qmoXdTl-_QhUINd4TWXTR-AOeZkBrrwe5vCT9kBEdTHf3wDmKNCnpl-R_gY3v69ERW5fFSs6JO_epd6ChMHQ5jHcbIOgm0Rw9h2epdmqRgU92B_WXI3arcmlH6GgLIoisOwYRpsy_zkllasnjvUXLRAuXUIZJrsGgvraGmdd2RJUbkbVYo7IWvfTstyCXoIss-J52U286TyehHj-NP9IedGDkC0jn8khIwPtGoKuXDETEwy9ugvl2qvNk6iDqbgkcfcup6pu7kBKiPXi3xoppKQnOlEyvshdBjSdoujN_7-Bg-qmdE3nSMF2Cbh18q7knrzwuUp7SGdErOLa2Xx1KpFEJbyULLQvUjJoUon8diOVHtdhUWbyLSEJhW_LMcfK8EqliP4dSgFwVQE7kvAm2g2XaAvj4InIhdGNJnyuJgOJ9MyLei-H5OrUf3uW27AQIXgvZbueS3daPcbQubpSuTSrnb_gbLIP-kk8GNFMMDVu4AGsZRhGQO4SCzM3zCKohoH1NiLBUoyw4Xrks7sq9Hnf2hDsK9tBCtg8r7qtEuUCrVRaTEwVY0nRmNcWXGhp6qt4b3Mt6a-Kuviw9TK1pzudrprFP_K7va2fP94bJpNx_E49ic7ey8W9DCAXKqVcWiT19OC7UYXBYF8BUgbjRA3GkLZwNJVrLS-spR6b9nP3Um_r5d0iW7Fipchm6iAaqDvBGUQENHyNWEfCmL9yR9GG4VtK9UgSp26QftGN3lJ1_CrUFIZTe7ZriDTDuop3Iy1DX4oMbxpdPDCzAC19yr68VCGH8CDQOZ3AveP7bumppnau3HUgHKxawfCcMJMp4LtA75EYeQyVS9TXteFTvrTYZyY9WFAqXbEy-8YqPlMNW0Eb7Zen1t32vUStHqcw0xAwOXLrWsvl84Cjt1AW67HO2O_7aR3A0pv9SkCjLp9_12kojVyQ1Ua80eExcVs5-WswPIJj-cBd0L5tgyEdyBXRTzYs_AGVCDhCt_o_abhFyt7rLKMTor_olYR8yJE6xBvnP8SQ81ydUCRdnhHxEARmmIhr6BSdkaQ7S144WP2CgIssfmmnuYGn9AhYo8X1kTAUPFbv8AVa6MsUWVIhIuNkmpWT2MK6Nk47szrY4jRcv1tvS8HlMkzTj8UXi4qXN1dLbFrItpSdDBDQLvN9xsD0UiAr09FBRHqzdy06zQ_qfUbTo_1R4Hd4wHwK5xa64iJK6FfFdNJt5Df9KuZaC2VuYbXCVDLzteOL4NQ3ayDugLapcjyMbDWzguH3t5EBy-hTi-rTmPSphs6uLzuf-sgNMQBoBXVqPytu-4rEkl4PIpRHIZM9jSwDIvn1yGeqHeXZxm6bKDor2t6_TG9RvqKirgrhwzJdgmN8H1O4micqaqA66JvEFumpa27t2IbEcTgb87Xe1dVYIRo3am7hmwMGjK4kkvcE8oGFfl4MVV4qqNo1jrU9liYnz6GhyeW9VP_miEu3xL9LErP_-zOspTB7qmySuFeNYXdy-FmDi9WpI8B7OSd8A8GIsP1T9mmyyS1cKAHiSgozJ7MLQUFuosUx5B5V0K0qA5J34KSs3tZspVtWZQ5rIYFR61ztteCRBOOMNhKxQNXnC3-IQkKbiXgN68cKSVAhV4pbbzr0Gzg9JxSGkFuxuxhz49fsK_JPV6vWdE8O5ltDSXp_2XAFENoFTZDeOIkwQGDG0leZX77mVSQ-y8rGKbYQ3xtcxL8gExB32lz_fSr1W6lCFjXw0lABpThPJrBARlyeql3OiojhFEPSUHJaYyFr4XZEYhg&opi=122715837)Learn moreReplayLearn more