---
title: "yaz-config(8): get info about YAZ - Linux man page"
source: "https://linux.die.net/man/8/yaz-config"
---

# yaz-config(8) - Linux man page

## Name

yaz-config - Script to get information about YAZ.

## Synopsis

**yaz-config** [ **--prefix[=** *DIR* **]** ] [ **--version** ] [ **--libs** ] [ **--lalibs** ] [ **--cflags** ] [ **--comp** ] [ **-V** ] [libraries...]

## Description

**yaz-config** is a script that returns information that your own software should use to build software that uses YAZ.

The following libraries are supported:

threads

: Use the threaded version of YAZ.

## Options

--prefix[= *DIR* ]

: Returns prefix of YAZ or assume a different one if DIR is specified.

--version
: Returns version of YAZ.

--libs
: Library specification be used when using YAZ.

--lalibs
: Return library specification.

--cflags
: Return C Compiler flags.

--comp
: Returns full path to YAZ' ASN.1 compiler: yaz-asncomp.

-V
: veturns YAZ SHA1 ID (from Git) and version.

## Files

*/usr/local/bin/yaz-config*

*/usr/local/lib/libyaz*.a*

*/usr/local/include/yaz/*.h*

## See Also

**[yaz](https://linux.die.net/man/7/yaz)** (7)

Section "How to make apps using YAZ on UNIX" in the YAZ manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWOG5hprlF7RouLqSxWAgf6K0Ap8GMHKTr_VId3qDXU4Jgx5GH2IvAIXWNCuZq5GjB9BXcGA06UftzcHjEm9pN6WbJDfZka5F_1K4lwKyf-0trMdlbOZdGZKLvpVmvwIxftrbQtcvtm7Y2RS9YevbjJyhn39GB4lh1FuPoy3z6xlRb-fxTji07c7Zefjsw3z5QFWl5Z3U-vkkmiUMyimUBHxXEX6j9KchSgR5oR3f3XAQSDpHETPuOTRxbUq-VaDWqXSMx8VARlGMbVnIO9GU3T7tRNU0rAj6Y9O5xA3Ju4I0xXi5T9EEVxsIhZZ6jTUcviTRmtly9BaVqmKGDLT3GoY7526mPCdfkVrro-q4uEEftNPsMxTyh0HvYx8EErEEPbm9tmrtYWqmayhjB7k9GnQdxBjiqGVJ9EN6KyZpfPfhbLtGGah4J6-YRi0YczpUC72zIlZ-jh8hZ_IhMcIRF4czT-2Nzf5aJDLH7UFKlbQhbGRclsXkzT8Q0l7coLApPpH-hbgarYiCOQqMpsho6zNLa8AQ2Ir9tOaK6zVK3krHB1rQ_o3xkj5SBqQAIRePIqFSZFXUEi0cN5bahbuTDKI7YDdlkz0NRhVgK64MmxoLSd0Dj8cn2TbcYQGMZeh2GXO40u7AyMtIfrGSS4aqdGPCzMd_CW_V7lJKppV84HTLsJ-IjBnDEsNu9sbWq-VH_Qw5SG65Nqg7H7OqY5fFHmwkUZyfslbha8FH-7hzu3T-CKvAXpNp0vvV0sBwt6AD2oN1rijklvPEhA4tvzVOZousGax-SjhoX_PGG2wG93C8DcwCPvz8VytTLOC39woeUVM0ljMtmZIY3h1BZFiZvFOg3pQpuWT8xyc1fvqIIU-McYH0Tvr9nDF4H-7jHCe4QEg-xB1NuApoMWyffkdn0Nb1Ugql2DRci4aXZPhWmrrDePbpDocrfOOxzQPfHKrwW30wCLj_e6mwCvO36HzWFv_3wzmjCYSnfTtsE0F3Cfr7hvN-_ncIPmZV-789Q-XYhJuudEGFwmb8rhqOpSAbPUe7vqWc_G_fqxjlPmJVKmFBmrobMIaT9IK-n9XgDTVmee2fYLtR0tzr4cWTO1HB_hDzxLGqMaK3zDV884F1ViUWqgI-WrgbrWGQWjSEJZbM2GlBr2DmOn42s6M1JPG0XQdfDTJ2XM1LvHkQ7oRpaV5ENmHpgvjyKQK-z509V9x7Gs0CYsAWL0gBBuU2rY71f_9sCf7Fsv6yLqpAkqrh2g2f0-X23kmeuS7wjNxyM8R6fTOUqRrvDNkw-KUvStT8FIv4RhGn3ojuimqSSO5Jl35cXEgpZ_b54hmVXhSlc3diKetehk4SVCGu9Qy6zk3glB1tXJvwsKwaeszlArq3EbzJDOav4lcAFQy2hIqGwZueOc6ODm-XmGITQQZb7E6ZZjqcD5DetP41xNcuT2A4M1oKdwAjRHn3EzVwuV5REOcO6LwfuJEBO_fpNHwC9EJTlQ0bImEnEyFUD-aPCkZ1DN10Pt1J2NEEU0xtE4uOlaq6VmoNPaaCohi50MwcKAPO9jPxvSVAPn4ira8G2Nzo8IUzCa8pi4GJPdKwSaEH4eg9fnd5IRYXXQVFCyknI6tm2kaj51QuPPWGlb4XQhmjn7R0h47Uv0cyt3U-Zyv0781nM7thA7hlqfp-t2eyZ8NZVL3RH4L9EXwhwgCjwSy-3F5bBm4tXFT3BsHoGeeSFLbUy2uIEF01ZaOO6WaFPFajUYMt2o0YAm9Jyj2HMyzZ6-k3uDWWP_o-vWdxDGir4xlNMU6KK1rlLzUnlNuHWw176V3R3gkbrbH7GiDdqj3G1B0qNWrszsUocYll6Bxq5gMsbSAb8TRVlXSY2n3xdo4Bej5wJs8eS9xshlK7wBeoX9IGTDGrgSc6VSFh-iB9_BFZAKEm7Ooy8dbUUeO7fRJzsfI9aHtIeO6hoWUsTXPMe3fS_wx56IhrLUGypR089Ib0xZ0Sip61OuHlMMO6ajsxVVDxV6QW2-BjRY9qxClBKO8sC8qy_eWfNQjjcYcKM0T75WQziOsDIPWGzryk-YLESyWhkuyQva8SpYagyzt9FvKIU0m7cQzACmrnYlycXD5F12Os3l5X_CQj87LVZ9Ev9MnBLXU3jj4nyVcsQmlZC43nO2j6YR93qLWFNa3dfSLCGp-fhF7HwErslF8D_dlcgWOqu2AGYp6lKYlw66wIiRIKNuyUxlZ9hvf28qVNhoECTcGde5hMiyooLYfvaRznVPtMYfTy8Vl0TKYqcAgf51FR4ebZ3KsFzY6lIPP-o-yZc4KzpVOri4xxbD0EB7tHQ5AZln0oLZRtB-0-EBw3Warsd_vGS4k2nHBo0RL5Xh9Uz5ZxoHyYx3BC0MGXFWuH2yoDvnb041B5RmGsIzKm8Wgx72QlCEHy5mNKaJPQ7cz82IezR578AXiBuNPDBjUuGWFdCIQXwdrZV1rFAnew1vSGNZuHpEbnsf_-nelPYhHfTNOGZe-Kj4QXFB0secOr-Y2_bi2mUpQQ&opi=122715837)Learn moreReplayLearn more