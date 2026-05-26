---
title: gl_trisetdrawpoint(3) - Linux man page
source: "https://linux.die.net/man/3/gl_trisetdrawpoint"
---

# gl_trisetdrawpoint(3) - Linux man page

## Name

gl_trisetdrawpoint - set a triangle drawing function

## Synopsis

**#include <triangle.h>**

**void gl_trisetdrawpoint(void (** *setpixelfunc* **) (int** *x* **, int** *y* **, int** *color* **) );**

## Description

If this function is called with *setpixelfunc* non-zero, then the function *setpixelfunc* is used from there after to draw each pixel (instead of the usual direct screen buffer writes).

This function need never be used, except if you want to use your own pixel drawing function for extra effects. If you use this feature, you can be assured that none of the triangle routines will access the hardware, enabling portability to other environments.

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. Yo don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o*

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## See Also

***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)* , ***[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)* , ***[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)* , ***[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3)* , ***[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3)* , ***[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVxEkOu5kTDK-FxJF6VgfJEqtf7he20to_PuvyfEJfQ364h7os28doR41iw14fRNG343EpUMMyW9vrMg6C6lPHJv-H-6X0055_3KOSzATgKJ405vF00FUyiCMV-Y5Tv0A4pwdIzU2HeiIRuusLUFfeyR6C8XpKIPqXt8-sbLpJYEBdxl7ClDHi6cdjBvVDOTHwPbfH1n-y4wW5fgPppBABVJ3-ksS1kkJ0UPu2XQTx2lgg26L4VaGFBu8tNXGso4s2JhmjOB2xY6Ko6qG-CH7eKyzdlMR07GedSkxZZJFtQHb_ona5gAPdNaaiRZw3Rn_DlJMp0MYRVkdRNay3Jy92eSaDx7uV5zzLpHnjrnviWGqH7mV1siQi3Xzi8UsF-H_GUAhmBkVWx_yU8ofl35Fczb7UkrfxN8VXPT44_uk5T4v1SJxCNOmO4b-8HY5NVR3yL5ZrCRybharzVYpq4ZFTmetQiibN1VE0LPfGxLvfggQwlRfueMcXKC_CIui4twY_cxYl52VggIpct6Kb4yhsd2IAbxaJwJWy2Fg8YSRm2T0dj5ebyVN_icHrehQuCAVgxdZAmUxHooEF51YSqlrXIR9PYtT5AYI3xqYmxRRo8C_g3B5JqL3ohjf2V_GVlI2OGMYHIMqCZCmWj3sze2iYBit2nWNDwgB_mN5L0K_wdoCIfeXKRB2H4pwzS3TrRMazsVQTRmCMqLq63urBBqxXQGVBjCZgBuql6x_Z3D6UlD7CkpIlhZvHFEdD7Nk1JXJmzEDux_QR1Ie3SONsl38bJHl7ALOxLPs3fuizsfCNfRMSueffcbsfPkn2b0DqrDWsFk4FrAknyq_qTpDbKArs6S9Hvkepo2kHrycZZ4rRe6DtWGseGM668DyQUHxp62MlT3tRCdkZ0qboQJDH34Yat_YjY44klxlKUKknFK54C4_e9e8CWOhyjHVMYQWUmpJ99QQzeWxBOhlta31j_zYwuIX018q-PqyjceS0OO0v3GpIDEzbRs0q7G2hcDpLJSrAyf6hwhRmaD6Pk8uA8fOR0YwDlbDwVIISqejw-60reya3PldFTQLzqQH1B_-qmLnYb9lU2FldB0RKFedpAdjMau8VCauT7DYrEpjANoyMjHePFl_wr2jvCiRut08KeasAefHbv-hiIQIVM5UyjBqkOgG3Mm2ISpXfnKRyMV0l7fj0aKp13ReTD-dJklwQ1A-2BgaATWAfAnfbMIM5gWMHE8RtetpH9G5Tg0_eeYuJt41RCcWF5Ul1QbX1Ihpdlc7i3cx8bWIRooqbGaPc_t1aW7NKasvKcxwA5OQDPDG610828spvBWrTQiMRV3AwjIiGh6RbR7iKSApDPVzG45f_B0Eeatd4Mh4NUeZk1uys_6nTvYMfUfBX7mok0E4n9HQUyW3thcyB5OzQd680UsVcREMFs9O3zdFxq7_0-GzHtI89jMJk74CdJ_dUo9KT02SYYa4OvX0PKh3wS_wWGBRuHcRweKcZ03dSRnPsaQygAJ7oayjglFmxvZM76YKH1rVxNCk_Y26m7mW9R3mMflSFc2m1KGTmPRB2pjcAj0wQ2h3Q3XgBTzXfP_UJNyY2zdDkNSFdwegsQCDiwhlwZnHaGMlplWAkyZanjXTuWvseukfEt9B8-6L4pJM29r7vudV12fhsn5r-NNJ1rNdwhoSAiWutiLWBj5Bu0-FKHO7O91lE3ttiI8XX22PW7-TZkU6Dim-RX9oiutIOy7Ir-6zSCbYx_JxxjMP9M0WsTIhrnbJiuKY7HCxNrgQZt43oQ4g5ObDdvpHsFPxPxm3UEj4ScRF0JUPl3KbSWWPEw65qlUP9CahRuOyVCrZ2LnkSk384fIe2EoFM-AimFH2ODJ4jqMv4_EtFM-W3bozox9l6KWr3i4bl6i_L2l122wR9AEXPTyRXhdflw_SodYhuJSMDe5FhYHm3xu5VX7sBavrKzoM3CXmdV1mNV3srvSJuRoC41wy22enmbf5N5diij-ImrTe1OX2pRigE8wS7O1vwfq3Ci7ucrFf23Y9mgaRBVDBG6J0lpXvN8iW0ylTQ-iHQXioIloGXtxRZQ4nzUw7Q9-CBBLwA3aFaRM6HnsV7ponWXd7veQ_Tt_C1IjSiu06-3816obb0HEwyzu_WwFrnHleUSedGN17lRujBHCx3GoaV8vqFHkp0OkqZOrwfHqpgmZQEkLUMow8X0hSoRnm6vZ4RslSobSzXZK68y7hmwm61i2nx6zLl-u473KmYmJeKjrv5FXSyMm_IbakOzUxZjk1Q0S1MRmaPQIhXfsxxfRO0BMIAudYexOCI5Qm1Fgi33babYOx3aN3-oAQGgRHm6CoPgPkvoSpc4LpRgTtcr7Svj5yVKxZhWxX9Dv3L_T8ESsrTEBHU3BXmxrKgKGdrV61JgLeGk5bF9tuAMLk2j92tZQSP8-DFdpwDsIq_Eyqve5zwdm78ctl0ThMi2H-XixbHlmMTwCo-0ZTbMo9l08dAvbHAzXbQ6kyBLcWfnZxdk4ZPoRpffX9Et6zNrPcH1yNoR5_Ef1k_Rfraav9g1tV5ujq8LSF8lvCrsdZXD&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS5NilN-Gl0pG2eGmqYupjY-UrM52xZXHK5wV5-R8QJHMoTCBO6Dvk575Bdd770lD5CLvVB_74ZGId65oyWmTs72_VvuA)