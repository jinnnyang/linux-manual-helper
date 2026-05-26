---
title: "lotrs(3): mbk logical transistor - Linux man page"
source: "https://linux.die.net/man/3/lotrs"
---

# lotrs(3) - Linux man page

## Name

lotrs - mbk logical transistor

## Description

The **lotrs** is used to describe a logical transistor. It is mostly used to describe leaf cells in terms of transistors interconnections, and as a result of layout extractions. Since the only target technology is CMOS, only NMOS and PMOS transistors are used.

The declarations needed to work on **lotrs** are available in the header file *"/labo/include/mlo.h"* .

The following C structure supports the description of the logical transistor :

: 
  ```
  typedef struct lotrs {
  ```
: 
  **struct lotrs**
  
  **∗NEXT;**
  
  **struct locon**
  
  **∗DRAIN;**
  
  **struct locon**
  
  **∗GRID;**
  
  **struct locon**
  
  **∗SOURCE;**
  
  **struct locon**
  
  **∗BULK;**
  
  **char**
  
  **∗TRNAME;**
  
  **long**
  
  **X,Y;**
  
  **unsigned short**
  
  **WIDTH, LENGTH;**
  
  **unsigned short**
  
  **PS, PD;**
  
  **unsigned short**
  
  **XS, XD;**
  
  **char**
  
  **TYPE;**
  
  **struct ptype**
  
  **∗USER;**
: **} lotrs_list;**

*NEXT*

Pointer to the next **lotrs** of the list.

*DRAIN*

Pointer to the drain connector of the transistor. This connector is, of course unique. See **[locon](https://linux.die.net/man/3/locon)** (3) for details.

*GRID*

Pointer to the grid connector of the transistor. This connector is, of course unique. See **[locon](https://linux.die.net/man/3/locon)** (3) for details.

*SOURCE*

Pointer to the source connector of the transistor. This connector is, of course unique. See **[locon](https://linux.die.net/man/3/locon)** (3) for details.

*BULK*

Pointer to the bulk connector of the transistor. This connector is, of course unique. See **[locon](https://linux.die.net/man/3/locon)** (3) for details.

*TRNAME*

Transistor instance name

*X, Y*

Coordinates of the transistor in a layout. These informations have sens only if the transistor netlist is the result of a layout extraction. They are otherwise set to zero. These coordinates are given in micron times the scale factor **SCALE_X** , since the extracted view is technology dependant.

*WIDTH, LENGTH*

Respectivly width and length of the transistor grid.

*PS, PD*

Respectivly perimeter of the source and drain, in micron times the scale factor **SCALE_X** .

*XS, XD*

These values are needed to compute respectivly the source and drain areas. Let *As* be the source area in square microns, and *Width* be the transistor grid width in micron, then *lotrs->XS = As / Width * SCALE_X*

*TYPE*

Canal type of the transistor. Six legal values are available :
**TRANSN**

N type MOS transistor

**TRANSP**

P type MOS transistor

**TRANSN_FAST**

High speed N type MOS transistor

**TRANSP_FAST**

High speed P type MOS transistor

**TRANSN_HVIO**

Low Leakage N type MOS transistor

**TRANSP_HVIO**

Low Leakage P type MOS transistor

*USER*
Pointer to a ptype list, see **[ptype](https://linux.die.net/man/3/ptype)** (3) for details, that is a general purpose pointer used to share informations on the transistor.
Remark :

In integrated techniques, NMOS transistor bulk for digital circuits is always set to ground, and PMOS transistor bulk for digital circuits is always set to positive supply.

## See Also

**mbk** (1), **[addlotrs](https://linux.die.net/man/3/addlotrs)** (3), **[dellotrs](https://linux.die.net/man/3/dellotrs)** (3), **[locon](https://linux.die.net/man/3/locon)** (3), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[ptype](https://linux.die.net/man/3/ptype)** (3).

## Referenced By

**[mlodebug](https://linux.die.net/man/3/mlodebug)** (3), **[viewlotrs](https://linux.die.net/man/3/viewlotrs)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXdk0YojgCK-6uP_Y2g3TDErMF7y7fP_QfUh_1pCFgcnZwlmkTU5OQp2Rta1P3GvpWyrl4Ja3OnjuPZDoLvD2mAL8_dF0DpTbnXJfQBDnkGrQWhy6g_wD39wjseJiyjjWKzplqXtXocHH8uGEC4NQfDryd8oYl7FyvN_JAhywvjvOew_NZ0aCeq37ufkTg0osXYkqlvIJ_tS8vH1_UsWkZgMaY2RTe05VAyCuHdeXjkeRxafZ3LFJ_Nk0jv1qIy6L8TqpwGTNzTFkSP9z73KD6chxWJMYBDf7PpG7iOSNghRvKqv5Eg78MQqPwn292kOcD50Ri5EikEih7tsWer311V_J3V7Reg8u9bQybFyv4OC5fN28GAwAqGtKK1MadA12_Endtu4Ga_9C_SJy1jfb19SfqhDC8fSgz_z-sL93GY8QeRj4QtDtWhyB7W61B6XXfc1nShIKAWtA0QbbGvHKOQdYkKmfGeSAEPtstY8NqFKR4dIx_RBdnYxKEc1Fh1Ygsj71hVfI7WLJC0gIkKr-6Kcf1biRXc9lhI0sXBzMb6NmB7KsM83Ts_3jOpNHOdwXScZupImbV-WkSKUrlthWJtW0CfxymU4wF724GG5svFovDhqy1RD0UdYVyJM1LI4px96pSQToYYwsisesdncasdLXZD5zHz2GDvZB5648_PUk4fastMW6-KjQ8kVdjAfvX4hASudUpN5DZAC2arVx-qNQnmySlTNvsvqUgMr3ttgYcYEiCAnJmjoyXTPgmSmUSwx9MlyU6uPtvh7HcU3zaWxiwlCZmvYBB5-CuszLFQrlUTKbKpPAft65L0ML6slyZ5TlxDCGrmQ11O2J8GpMNPK9pyDwtWrdV1blxqxrFdf88gaYgNda_6HTPG-Ch_XpD731erTiyBNn25_56iCasI2A01BsceFBu2m2Mfoci79DGqchu98iQxF-Znm2n_2SMNZU_xMxiX9SjpxrJnHZzlN6pRp1Y9eKnvUQW68adEdSGwa17H9MzGxF6DvZGBB8NgVcYx31is_Ak-mVvDxkWacYCjgTnOo9yVojdZEhV92qcUohwN4IDHJIKWR8Wfrtioa5cyKXXf7KLy9ALYdlqzSO3lmUCjeezgmb6-IRMWAEEWsZXjXEEoOEHIw3VTyBi_kZkS8CaZe2o-0IYxNgNZ4YrB3W5ItMA0oqc6S5wMOEWtf7lFMjXnBXYZp2zmuucf2EInFFUfXAxT_R_4hM_enHCuUWLR_Eq6xAMki6ydSoUEJEvaP8RntfpA4JD9VE-gBkKGypjDD9LiXS1rccPyIiYoECZE_WS5xTMCzCAFvE2T1khbhH7UU0SbtDC3DtBNOx36Q5d7FH3DMAwH9d5K-SEeBG9iuXPG7owot7ge9RtngvCH58ng1YBBd5Lt5s0M55kcvEnaGFWluIxzXA7Cvw0o4QA3S9lxlKwGXcz7qBi9HYqILVbcKOM7xJ8QFEirKuYYzKUvXJaQUNKVStcHgEaDv7VEcQfntCWJhlQMyjc7AMHumpNxgXX7FmZ32TUjwGB3A2TfiOj7eJG-pnVDCtqXqLMcDkWKSmS2RQRtsJTCxq2BErWsNZMIaFDqGjmdHKnWsb2ss8ruUYoIbC8TfNLK9eUGXp_PFbFHou1L4E0OHH7CrVbK16pwMfiUiYyYFxtH_UrKQknnA-q62Hx9iongNWRDK8V1esA18xJQQo6_GArDD_BWAdyDLT28t4tNJEFTTguqxmDuLsQymJp7QO4ctH35PJdoQ3r8ntd2pcbBXF71QTv-z7ZeGVyWjV7S5Ki2FENrfJ4uFem_R3PCHp4Eg6-coCFCnUxIJ_Z6f7Fht9XnupVgdujEbXPZ-i1l4FdsRLha1OT_XfArJwDEA2_0tFfGxsEkdvbzN0Z0UtWmemo3Eu7rqxiA0WN8kXdwTOT1rJTgGO-IGDN7Nye1TLVFDQ8_gB2V34iIq5lyRU1Tj_8BXHUiOD7-x7Bz5zJYwiD_SuIxCqxZlH8XNtwQ8GRUifvLvb8OQ47sKADAMVJfPqXZ2GVM2DGB8k1RcvKaI0nZbkOKDrRsLguQglBO_HpdKHvGAjuvxWo_o9evus9NtASwq__DvElrdGi1g6LMRZr6jJfV1oFFnXdLW5CQeIQKxppsM_OeQnl6NZGclJfz6CmeAJsonSNJq-VhkLtTSrQJ6TiA_aw9CTIWrAmXutyL8qH4veJ73aIFZabHjpw00pgzTwsCPRzj3Bo60lmy-1Tu_evCmbx5BM_EAIfMVihTEBkpzxdtwGb_cBLSldhnq3QOiqIpjqfKEoHgtC-8ailZx5jxfND5MZVPtnTNVfgpEXCDjM6qw_TOMYrBbAdAw_UUoqCRE9JqlnK9gZk2DilozBNAAV1sCaC_BYq96NNhq8UpYRapYI60k5lPloOyAe9EdReAXTA9U8hDJBXIJniTCAi9pSJvsmBjpz0HnEekUgPuQ89p7jt7M7JKyfwYGPJRBGGCqTPMD_FbM1m2U3bq3q9-3XrKH78acVs3sDo594Lv4vIdEJ30skj7DDXseUz0vMEB6puYUf2jljeXvoUDFqEUzJywDBKlHzk&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTahyE0XvV2qK6cdKnAh_-gsf4tgBHBio9yex1CxKdZCQmshoq7BGOOf1fwZSlEjdhJfGdJuQzKrvILif5EXHRByiKlAA)