---
title: "dpgen_and4(3): AND4 Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_and4"
---

# dpgen_and4(3) - Linux man page

## Name

DPGEN_AND4 - AND4 Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_AND4, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits four inputs AND with an output power of *drive* named *modelname* .

Valid *drive* are : 2 or 4.

### Terminal Names

1. ..
2. i3 : input..
3. i2 : input..
4. i1 : input..
5. i0 : input..
6. q : output..
7. vdd : power.
8. vss : ground.

### Behavior

```
q <= i0 and i1 and i2 and i3
```

## Example

```
GENLIB_MACRO(DPGEN_AND4, "model_and4_32"
                        , F_BEHAV|F_PLACE
                        , 32
                        , 2
                        );
GENLIB_LOINS( "model_and4_32"
            , "instance1_and4_32"
            , "i3[31:0]"
            , "i2[31:0]"
            , "i1[31:0]"
            , "i0[31:0]"
            ,  "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVKJ3P-gC6P1ntrgU0pdMXkPao7ekvWWpwfOR46iJK3jgwGs1ZQ1dTSoodVMH-g457CgUQGrLg0uEQh_wi_P-lLyDj1YWEMa-HyrwpNxOApRAIzVqSmjvR8uNuq4zWNftjXXIYoFI-Tu8H4BqJ0S-g6bLQ9IXv4iQ36V8zNG0lGNyp8pKR8VOGNA2DG_Rc2F_MQr1DSE_4nyFeMezlrQy17NIaNLmPJGijQRNqC4kpTjPY9XT5UqFiHVrqSOYyGniwjEDK2eO3xjWU7XXOvtyxGvcFv4VRC0oICre72jqmdt4XgwB_LtW8jkWTJPhFsuKx3HEa8Vv1dDYlGvgrQoGPilma46lJ7Tt570NGZQ8uSXINHAx7JGY16JRLtYhC4AEq3zh5gvf9SPWuN0MfI9MjCGZZT-uPmUOP_bHapNSvX2pp8-4tUPt3Yf57ES90Jvs6zVPRvPtj7wJyHwPOLbQwLLyQmQJE05BX_Mc0rTfxCGKgkc29YzsVy4M7xJVroKsW6OsRYSB5L5n05wDsEfgb1r66gOaDFopMQUMTRFhvwIZmaalH9KYZ54kF9T0Ad7wiNAwaraZqadQAfiLjD6vurxaRjzyECh1TeYOq6C2ur9kIctPGEabyq3nbk71v1JPcInXOqeGpYP4hGFufDiiyVqps9r0OzgeFbMGNonvINv_9RrsPVc3or2BXyN_1hzLpefp3hfYJf7VCj3FvLTmAzX63HTtpzydgZTvotL8Xxk-YSDl7t8VNsnYaosLmDK3Q7BSDm_mzrY5XwraVt-gFJ7t2VQ0fm9A-tmSjiVQUI_vYHWPOVRMe0_dPikzXDnzWE8224D2_xqCuG7pZDqbDZLSQ4U0nG2DF5M03DfscUGAtMmYI1xNqMjr3rpPBYL2j2WCHS8q8y14bw_lVXa3NV0ui_7wp5gkKo088_wmW7YizMSVz0wmVAv7GhJQGqpS3eBtYPovpMB_46fvOXW_SnzG8oCneJIcvzovzPCcMRCWMG6d4aj-3LyVOOPwZI0kLz0pCD2JGGJ39ApptW2JalNv2eNf9weGya1LXqoQ52v2xVvPPm6_HwctQLayE4cS90e-Hrt6UPGGjs9HMQuCrESEUgNjVtI-Y3l79hD6xBO6hKzW4Tk8eDTcVtdA2_Ha2MXRasYBJBE9KKlx9-RAusBBKl7agWB1UoOWUERM3tOW9OpUcKbC8eGyBuRIUnDFyiK8OEPRXo28PXkk0KHxdyaej-hZaL4blK8stTxDJyJFGo4oNxoKzHKHSCmxFxKYbfreaE_0UlGh-26LjlcR0ErZbWIrVc2jIqXoC5P_zqcipoD2i3SRW0dY7CEIa4_BbwINL9L1mytqRNWs3Yw4rRBbfsByTqlD87XeP7aYT_O8sqtWYL3FGOqCG66JTQknnkZwRJuROqf4zT-xGDTzQkrRbAleXljkgd840MxuX0bdFewPM27v55y5fhxd_O67dWYRIpAdEWMZ4cA5kKcBscfy0xQuh0BxeMAiGxkq0TeUtK0VEKYerZMjh7JkMGhIF2T82xykBvFHTh6EnNI9-tz8hdVI2InRlcVKXbAA64VCm8f-su6-9I4jNdkpV0P8kSWun74GsrtF73shndik5AscPOSOqL1jyxx0XcFX679wyuZdLroRkwwG-9cmDJB0dLyxUATwV2ogf0ms_5HrfUsKufvj-BQiPmoc6m9nvNtLIjnTMeUQp_Go5V2V2Ca3bb62A2_sEdckCrIqTQjLOJTZ8hlewCoEBmFksc0qDMLHB-EKuHn4sA6LLeZCFja0mFradc04vkmkK5szv-LS2E2Vve2Mw1kX3W4vwX6kcwa_aGHZ8eRaq9mdDYYw0KxpsynmH40R2nhX2lOSew0IlRNihYIH--HfFowQObbtDF7k610KolTi9AeTk4Jafuxn3p-f_XFWGtHCVr3WiVopkEhKnOvctvWQs7a6UHGUer1HbTC3XXtM7eaG5yNxwIyhOT0bu5lNJmeCjfnjRIK5D_Zc0clPMd0U7kAvyPG8vsiqk4KeUCVFoRXHeghU2Wmvmpo7b-3Og5oKD8r3CFBDjSOrIvMeCAqBk6-prlgLTHPMWyxnW84fLzEsia3UnLzFsvdWM8bCws_LIfIAaBH99jFOroerZdSt1SUjHwkDPiRj4PeZWGeop3RJfkVzC7MsRqjb_DlZ-k8_TbbLibQ-KhRN7S9a1N8ph0x4OR8uTBJDsDsJZgj2WQkQupL5P5WpghO33RlzTqAtiefVG9kqcWW-JMzLkvLC1SXZEan3lrRs9T5XDJmO8LiB7KDjc--p1KsVd-1QVe07N4z9NisKUjCn0n9urXFVDjl1GeIwtkDOlWgAMKKVo1IPbigtnFdcjSa-rjvoVtbFwFTn-Zc1CgUzFqHQiCTojx0Ht8AQZ1A45JxflFUMfssRyHYXyeqQrL0g6UEcM5MOwTqQ9MQAHERI5psomrODaZK4qUY9oViSPgLLu2PQF3arzwvvYQ89JO8gv-OWF2THyjsn0n-zs-OeYJ9q1kjrCeIaOazPbTznE_wXDi&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSWk_UB6qJ2gHJ9b1iQj3pHsfK6zSw9ZzP5LiVG5hjjBtivHuU9I9dq0mSO3weKjZ-SEW9HwfoqTlytU4mh5PxTq7skGA)