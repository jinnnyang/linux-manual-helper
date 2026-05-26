---
title: "datafile(3): Stores Allegro datafile in memory - Linux man page"
source: "https://linux.die.net/man/3/datafile"
---

# datafile(3) - Linux man page

## Name

DATAFILE - Stores an Allegro datafile in memory.

## Synopsis

**#include <allegro.h>**

**typedef struct DATAFILE**

## Description

```
void *dat;     - pointer to the actual data
int type;      - type of the data
long size;     - size of the data in bytes
void *prop;    - list of object properties
```

Read chapter "Datafile routines", section "Using datafiles" for a description on how to obtain/use this structure.

## See Also

***[load_datafile](https://linux.die.net/man/3/load_datafile)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exdata](https://linux.die.net/man/3/exdata)** (3)* , ***[exexedat](https://linux.die.net/man/3/exexedat)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)* , ***[exunicod](https://linux.die.net/man/3/exunicod)** (3)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUdW7cGAn2c1FkNTo0bp2XIgR6C9c6QUqp4KXysKByQaSwbSKmf08ty9HJWfzgPEaS56ELk0cDCoxzSoz6C70Xk_JAMtPhFVHd4TRdi5HKKHYljBmYBNxEdVj9te0juK-8ow2VNI6AtWaomzo_dK_gHKfyS1xQiICikjqR1gjiHTuvvmUq1EoSKYqGJsWimQtcNYyZBGRjh-_LR0N6NdHhAuu6Cx29-9idDvyMwBtaShZUsVyxx90bL8_IU8ZSHD4yub0NtmKBBvxwOBU3FIOv9txNbaUEvkGdtAXssgUerwtN6XI5HsWfpFqeSAwKthz9lTjW1dpLiCY0H9ZhqPm1vHo9Z9zggLpA6duVCQxecIqI6QGXoxNUXXatTjuYlAlV63pnEl4y0GL_B5yyAczHLRrsmFgcUL523mS52NSPrzF2sy8gFxkHMiip23Wcdn6HDCIUjITbHkKZ7CEH7FTO2T4otAUBZZv_JJmpMuUgbPnVfqmtumRhqFi7To8Gb8ILbO9L4G9Za0p1znqH3GCzBRAxToYMPlneampOSxoDop85VthKknXvdsJsfMjelaleRI_sgOVTB0GGAhQc0fhMmNR2tDGsUgm5vUj703XHOqyBtXr1mgKd49bSacyEFEHZvQFNv9u5XAB4btAQCwfWCpnkO25sseMHvFPuUMWFEXBkaZ6q8e3Zy5EXyqYrjVjHSUZ1BVYqp-qpZ6dmDZ4q4Opqi7a4igw7JRSrTq5kLlHK29FIuIAxv0nHaKWYPiL4mXlibqoZebciqA8zMTPlY6MnQPjBx6pZOJbI-Ct47oxlqgy8K9OUGQf1cCyD8YqRKxH2lRzhYYr1UQ-uufnZ7pMliYZ3j1UEfbeCo8sPYIfEwjAs38y_7mXPLX33pEE_E-7iSENjZZC5F9IAsBBKQWNxmmwiTJ2znwQFkxykCyAGHnP02A2W-w7LHB03DbGqfkNCnvzVsR78BGaqMuin8_PEZpUVDQGK3Li8eKQQdAG8TVgecw1JhwarekTmLX4PUxbWD2YrPlmQP6v1bGaVGM9VnmGThQoNRihgcQXrVAl9u5_ILx13OrLbo18rcodPsMg2vcaQYvKvAoGG7AxKs7rmQFoOUVr3FcvUm4Q58_XqZKPsNJ2irgObfiJ1SK7qWsYxHHTrc9lv5z24gOMnTPg9zt7mGjwYDOKzSZXL2BugIwRHpYtUR4dT2AYk5pwBj0G5h6fjeXMsJ6vl_FbKR1hbraPSnQ5pDKUfbgG0F1d9vbKO20j9Z-4C6a7Tl15ZKjBJy7M4Wt5tZxjenBfM4N7pjujeJO4F8DU4TkNM75dmV1AUm5nAnuGnGGJ1y6XN3zP2pxnFNYA803OecwTCfud_qtbs01v4p0BXIj5wIo-iduyljPB4cFxsZ83KBBbmQ41Rlj_x-hw-RHEWVz9FYDLzgp07q-m5GOBuznS03dfmC8fYiMTkxy7h7cBt6XdUqjhj3EQQykl782uVdctF2VYa5ncT-2CVSWly4cguhHkVibEiddajB-mBwgGKdZryAj7KVoXv4OHPtIARYo1VPnljwiihsD-T1FX9LlJvX0TJPpIeX92B5DqWGxgYFT8oAEfKF3scI6_rm0gURbB2AetE0IBuc5f3-BNOxyAms0IaXxmn6RwSgcpp_WuRTDlvvE14EMUY9DzaC7fFwQrGg3R6sVifOX-Lcjs6UlZISzRkZV6A4ZjGrKiI4HkWHmVKdIf6r0Nya_fGZM1E19RHu64UMYxysEUjdbuVpQrMenEq6b_dQuRr3_apEEb9fWuZKR_Dm9_2h6iUuGiNO092eV4yBAHGB3Fk5UCYGe258nOAq4QpmeX__Xy_gktzy97XXcoFIyOItQPxhFvfQ3sVIeCtkNgO1447kbWhgAKPEM5GWSv07kYT-i8MaZY2JcXNxbH4u_UBZR32szVtrU9nKRArZArul0Mio0hI_mtW0Bczo-COVaYmR4zRLmur4wMJtruVCl_ezps0SkVsyw_EvofE7Y7tx46W-IENumfJtqIs4YjNGlL3DFuAUKECZ9gUp_as9aTyJaspZ__G2ze0c4ly_ETob_aYiTpzGU6jdpzX26qoRS2v2f_99YZlgP4z3NH-dijWF-CLz40wxfx1iLYExr9ggnEWIqGF95vlUNo2iV4TEvXIDa5DYtFeLP-f-hgwCTLBob4OwNFSfor1i8f2Tx7rM9mWmX9N06Ukri8YuMz07kIU8MA5WjUHLsBT5VZ-2yx4jOvA8SR-5xjdj2767dbH-wkZQGOKViJWOUylWSvs3tKL1_ZA7sESyuCXPd0ubi9dVSbJFM9lQa0DefFxk8ElZe2bdctJZocJjPPiilVRXVwHDXZHRkN9SFKNBQqJpNzHvYzpAPftLzqzHhTPsETpkPuP4sB5aFR-v-hb2bv74wHTjR-xEcUNhpXU4wI6xnMufz2yF3qMFQZsTT7TBw59hj52NREShpcxg0A7k0T7f55hVj4ztrTY1otJLAUjw_Saef1wH&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTQH5vd2bwkoDlqAjwk2P2WfMmC0jL2JFpnAav9eBOW0HUkcHrAyI11zGjwOWAQOcXVzQy2dZq19CLkGNtIBbruxZjxVg)