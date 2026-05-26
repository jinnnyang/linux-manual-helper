---
title: "dpgen_and3(3): AND3 Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_and3"
---

# dpgen_and3(3) - Linux man page

## Name

DPGEN_AND3 - AND3 Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_AND3, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits three inputs AND with an output power of *drive* named *modelname* .

Valid *drive* are : 2 or 4.

### Terminal Names

1. ..
2. i2 : input..
3. i1 : input..
4. i0 : input..
5. q : output..
6. vdd : power.
7. vss : ground.

### Behavior

```
q <= not(i0 and i1 and i2)
```

## Example

```
GENLIB_MACRO(DPGEN_AND3, "model_and3_32"
                       , F_BEHAV|F_PLACE
                       , 32
                       , 2
                       );
GENLIB_LOINS( "model_and3_32"
            , "instance1_and3_32"
            , "i2[31:0]"
            , "i1[31:0]"
            , "i0[31:0]"
            ,  "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX3Oc10KzIOysrWZhz5QGCEzAmikog3NeGguzg1YNHAVCs9vtPVWZY95xA6DmszrRlGKLJpDi1xPgfb2oz0ji1BypPDXFT8S1jGjzA_XcQmZYuHm77KFzHW5VjS6Xh5y6L20EET2t3NtGQoxCWaZUex_Y-dpQE4eWK18japMniY7WOPC4rNzV9PK1dhxm7I4zmnei2CqGjBbLiUVZAvzySSs3HBmlStLzGDxpgEP7QtAsQsLYjAkzH7hdcT-gkNshZ2GUeQrEGueEfowKDTuCQy4qU20vsMdKHZ_cgaEWSeJgzsb-PzeeP0l408yOocgJ8SG0WF3uGGNemempJUGoyjeX_NHUgMDKHXO3ZmwesGkFzFuGJSXumR0kKkashRXSieq5EC5SUuIBtaX7fimbRfhppjJbIv9VcPOYZfiNKva6A13TJzJ3cGkv2yiX1mGoRgpkWbB3yXGkZ0q56vq2WYKNfQHZTzGU8j_gAq3O-ytMQIcBiML04gURbeVL4SPtcAoR_SF3p1BIf3s58QnDv-fIFyhSCrNSwN0CRm7PfTHLjHlJ1ifmcshTRAVeo5wY2QbIkhavL_fS7x6eySAPxrHhuiWJNrqPLQtmMWlivRsv9lUgfoRcR2cOclg_y3CWYXGe5AwzIyXBMO1MDjGWZRizQBgOlz-7vU0O4KdMnB3xea1Cn1rDWmesVmJ88B91fj0UQpiNOQ9IrEq5aEITUL3r-vhDllvba9Y6M-73GR9Y-DDaf7yvgAZBwSqHOR12PUgZSlWvKNmt1yu1AKTOCl1cQFQhn2knr_mMUK9Rzr-gS6SFcvqmezOqGSwoxEef5LxRq2DBNqN4yZTaHfpqtHwEgWHEPnPpBLxVDHqCrLf_MezUINrbEuHZI6V3afQ_85YoUHVJGvV-kXrcyn40_x7mXKdsuEEWzb2UEdJKf-dTtF7ibqDQlCVVOM-tl6fAw3D5qvhKGGmZWQYCPVEEoLMwMVoELQweEL9BucIMZYIodZqhYRmxgAXJYbp1L6VkB1UXJE9R-KMVwk3inK2vAx3pljdi347sjUkm8qjyV2id_BW7GGP1HS2b8MKtZZc3oFlEPcm7mq4lJAitc7MV2dYTc5q_VfM3v0YVYDg8Xa7m50xxlmHQ0P7bmY-EPR5CS41NrVAet02h5VsC5DuXa0ODhu4JYLhzyTawecfg9K8Gfwt4wOQYBj-zwfD_MnAFPftHCdxK--QUE710AERGj6XrLJnTnKj4bN3UadqVHDZf60ib1zPl-RgNAyNRDFZ6PCG1yiYrLI7jrtrtwIK9J55qmCqGSudf_RKViE8AEWAcm94i6CUAwTsINoVy6we4vTyxu60wyS8V8ruwe_Q4FTbjhcrOr9Kofb-VME-dfL36ZcVNpsb8tlVRwKcFX-u90-PxE1O6Exsvot6XH8XnF3W6axK-9G-MVSI6SRWO1TJ3J5HYnoYtWi3OLc9xrR3Vcn4B0ztuScHo1MiRoUOmFpnyQiKir4Lx4XplpUYWEA75Q91tir1si_ZQXBkqbLfTVKX_Ebnt6jNhY3gMaYReIOnuZu2UQ7mTrGPHdRZlxO3RS8ak_ACjLoFQkDiVEfs9LdaXtqLeMFO7evoZv6KXa9eqr8MIAUL_dSw9kpAJguneJpVifWXWO2HeQNkj3F2Zo3wsYA9hVaWmS31_DXf-OB6WoZJP6HU82ObwU48_GbMeHrgkFn6WFyVvd-wkNjkRtkkm1rK5Y3ZIMCxd5ZTspegFx76lg25NpiSJcVO_G3CKkxxmzaqpq1PvpckhxzAt_ygAgWc9FDbPVJLGOGQakxceuhIdp_bUpy21XhfFgYx92Js1klMQq6HBq2J1jiRL_WFHM8NfgK-coDDJHVNUBlNUanK9tKFTIU6WijNV1QZctVnG4poEMikJJ_kwh9_bjx27NW1yTZvTA3kQc5lfREHHmwcAGHJKS-n4aKskuerbEEYNOY1eQRt8b_0PLlg-Tg3Ja8pFnzUJWnV_0kI9hRVzzyNWj-e-eoFJUF0MbWqGwYOUYEeooCntzMBBhHv_IiehQ9BeXbqF8ziC-9dlWRARf7RtwITMkAZOBQ8vC_VQMDm5cSPS24lROfyh_PS5U4jwHc7okEr3FYaiIYmdhsTz3_wL0mg-rYFj2nEZ1Nm7E_mmdwlYvRnQ4Jd5YxmsIKATFRPbyKKOtd1rdMPqvI2UldymgI5Y2f8crRZG1vcSh1M5XY3R_sraBWRlsdTLRkOfOrGnUMYhkPyVpDRSC2kGHZzXoAeTshlgYaqGKUQFzyOVd_sm7PwBOoM3zLGTx2SnTBTIS0DtTCmfSH73AYFq4f_GQjLVTIb1zPLqozCFqeas0fajEiMMnxmoKTjNoHdAYC89XNQ6AiuB-WIr87e683Xishrhm5ghUOF-t-_SAlh2Az6CgP491h3BzLVd3Cz_L88-gKT1q5VhnZIQr7aFYRyx0IXEsJU0yoz8StVgPa1Vx3hUgMug4OWcmDPXtlAs7K9YQW71kqdhWjnveh7KI6k8AQZst0rDekKSVy6RuQp-hW&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTMQg9yTvHbxGPh1PM7q6DcXET_dSGpcXnkQRz4dw-hlgqtzxVYwC_7Fv8qxW8d_rnn7eHb6QYYQDQ7fGAngvFI72jeSw)