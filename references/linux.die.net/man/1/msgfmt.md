---
title: msgfmt(1) - Linux man page
source: "https://linux.die.net/man/1/msgfmt"
---

# msgfmt(1) - Linux man page

## Name

msgfmt - compile message catalog to binary format

## Synopsis

**msgfmt** [ *OPTION* ] *filename.po* ...

## Description

Generate binary message catalog from textual translation description.

Mandatory arguments to long options are mandatory for short options too. Similarly for optional arguments.

### Input file location:

filename.po ...
: input files

**-D** , **--directory** = *DIRECTORY*
: add DIRECTORY to list for input files search

If input file is -, standard input is read.

### Operation mode:

**-j** , **--java**
: Java mode: generate a Java ResourceBundle class

**--java2**
: like **--java** , and assume Java2 (JDK 1.2 or higher)

**--csharp**
: C# mode: generate a .NET .dll file

**--csharp-resources**
: C# resources mode: generate a .NET .resources file

**--tcl**
: Tcl mode: generate a tcl/msgcat .msg file

**--qt**
: Qt mode: generate a Qt .qm file

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

**--strict**
: enable strict Uniforum mode

If output file is -, output is written to standard output.

### Output file location in Java mode:

**-r** , **--resource** = *RESOURCE*
: resource name

**-l** , **--locale** = *LOCALE*
: locale name, either language or language_COUNTRY

**-d** DIRECTORY
: base directory of classes directory hierarchy

The class name is determined by appending the locale name to the resource name, separated with an underscore. The **-d** option is mandatory. The class is written under the specified directory.

### Output file location in C# mode:

**-r** , **--resource** = *RESOURCE*
: resource name

**-l** , **--locale** = *LOCALE*
: locale name, either language or language_COUNTRY

**-d** DIRECTORY
: base directory for locale dependent .dll files

The **-l** and **-d** options are mandatory. The .dll file is written in a subdirectory of the specified directory whose name depends on the locale.

### Output file location in Tcl mode:

**-l** , **--locale** = *LOCALE*
: locale name, either language or language_COUNTRY

**-d** DIRECTORY
: base directory of .msg message catalogs

The **-l** and **-d** options are mandatory. The .msg file is written in the specified directory.

### Input file syntax:

**-P** , **--properties-input**
: input files are in Java .properties syntax

**--stringtable-input**
: input files are in NeXTstep/GNUstep .strings syntax

### Input file interpretation:

**-c** , **--check**
: perform all the checks implied by **--check-format** , **--check-header** , **--check-domain**

**--check-format**
: check language dependent format strings

**--check-header**
: verify presence and contents of the header entry

**--check-domain**
: check for conflicts between domain directives and the **--output-file** option

**-C** , **--check-compatibility**
: check that GNU msgfmt behaves like X/Open msgfmt

**--check-accelerators** [= *CHAR* ]
: check presence of keyboard accelerators for menu items

**-f** , **--use-fuzzy**
: use fuzzy entries in output

### Output details:

**-a** , **--alignment** = *NUMBER*
: align strings to NUMBER bytes (default: 1)

**--no-hash**
: binary file will not include the hash table

### Informative output:

**-h** , **--help**
: display this help and exit

**-V** , **--version**
: output version information and exit

**--statistics**
: print statistics about translations

**-v** , **--verbose**
: increase verbosity level

## Author

Written by Ulrich Drepper.

## Reporting Bugs

Report bugs to <[bug-gnu-gettext@gnu.org](mailto:bug-gnu-gettext@gnu.org)>.

## Copyright

Copyright © 1995-1998, 2000-2007 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **msgfmt** is maintained as a Texinfo manual. If the **info** and **msgfmt** programs are properly installed at your site, the command

**info msgfmt**

should give you access to the complete manual.

## Referenced By

**[gettext](https://linux.die.net/man/3/gettext)** (3), **[itstool](https://linux.die.net/man/1/itstool)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXFXCxD7p781eUWaoaNGh_jwkwH6xhm1gcwpVijfLPL-cYEqomO2pUzAKMZDLCXE1Yy3p9aGFk7E3OuOdvhWUnHpVyF3LnqqeE7rbj4NkCwo2lO3UIYZfVdWrsfSWmlZ2FFSq5jYA42bEUiig9BpfNqPblPxdE6AvhXquvdxVUb2xYJLMgGaDRHzkl571UVazOgWIGtEUCEEa-Ea_ZvSquRsTwAo2P30uT7Xp03_AZJ7VyGWuwTKe7bE-3KeaAxncl3u9CU-Lzb5BojTUedxWrVBcwo19vvjp_fE8gGN1qCRcItEKc5Mo4Z_sUVVe1B4-MA57heKmGWP0K7m2Hcg-nxYt6MKpQc9fqM-0iNC2-vIK5IHbGnZ2A-l_KbgWugDSlfpGj1VOAmAV7LaDm-37_aQ3hcVHN0QAIUid2V8VU2xJWE66v4pTmQSXi6asY84ChIhISBVX3GL9TgO6tFZvnWgvJOjECIdRjNk1dJggownKDu-1sNfHtgwzeMivamneXH9VY5dwwwTzXX34O_IUrLpbj4-JWlBlQHRr7mA1lpuPmhNJ-Ch22wZIRYZoMGDu1DelCQlVAUzIJCdeaxKpMahyLZJhNwpuD3uMvOrrbxDiSbwxtNQDfo_j_Hd1xlCKjgxEI6Ac5b78DwSxrD3a6LaHGiQ7InH2xjttOTHEBum33Dmm-wmBrhPRouPNFhpMiCeFp6ruKJQTM39-IilGsjKr1gU1E9l_1ihKbaFyNsK_AfPSJsx0QPYaLHfP8UkH-55-zjG5fpku2THpR1Ebz6JrX_9WRAdzaTs3XUCV_EnxuVAC564G5hhADTe_mhpALp4dw-Mn6H_9zv6yh4QCClpSfrvUFCpGBFjxisBxyL-wmHAiREfbfmZIQeBy6Xp3d1gz4KGrxYt-OHKnmZZ6DnAKLyoMBJ0kH-lOGjk6r9Q36CJJhUSJCMuM8ZIqEvNpKea31fYL_S0axAWDCaxL-tFg9kMTbX4fjBTUudVsZVW35BO42ewifuSuvfxqbmoSWV3A5ezlgZ7fDCWiIXZXT-AfGpIiRKXyL2BOP19cehTzpSyTgIj-Vw53ofAZc1AZ6PVDBP8S2fVSafVih2bj8-P_t9qe5Dosf9P9VJIOIGk5titmReoKqymwHptRBh07f5G0Z65m8JQVkgDZ-ZzmOPjF-g6HOjjr_yVPLNToLQB74qJq3Fh8WDHwiLX_tKwB6IMp_PI1uijNvRpOxKcdtyeGmRfsiiUoQKJpu_hkzrnBOHhSNvSbGx1UgzFmPHQO5KxDZy2HxqTZ5sUK4t4ioihUWz7Auonaj1spiBZo8YhNtwaMRFf9gpZCHC_ZGY7e-47FzoN37_JBq6w6fXpqQZItlrX9tZ1K_UHp6OCWvcdyLJOWrv5AKlAOdmoEafXr2JSaFThxou_U-L2dc-eJd61XK-IQafS_5MGzkaG45b0RvctYrYnFcSp4mhshlq58R87Q2UFUD6lHYcxE3ZFeO_AGSqIA_oVCwoLPvGg8USzs5XmA8VUNYnsLQFHf3p6Pr3oZj0sSIKqrD24e4GMPiQ6zeYA_NEBQgqNDwJz0iBqX3-EsEsj_RB_L1N712q-A_8lwj4cy7qdsUZX0q899M1gXp6QJDM98AUhAPSBbvJ3OG0c3kHh9krCYtIjLaMguufbL7njfgZlxRs5URsWmHIAkCb_WTdxCSnLsUMZYkAasbIY1NZJUs6sxuv6qnZKWt79XrJ6e-BqQWdDpzy7dBYCZA4uKiM8qOxSf2FLfZbleFriS8T5HmCjzYXfyowRQeITF5UzxfBsWcAPJTJOmgrDDP33gh4X0mLnYs40seEHCeq9mJKX2nzt_P16Uj5cELaGCX3LhS5tvfrJbEBuYGggR70vExqWuMRa3vOwa4GQ7ZEjBtOuR6of3udYFVcz3tFXvTcFhbeZMviG9CFBuDJ12aggNwB9Ib-vlUftbhjOY6iYeA-KOiMNWadKrSOrYNlSZMUetmq8z66WltWA-or6os82m7owDocTO16FfrXkETjsiY_luf83L9flz_NttrRaWSZNkJYDdkWtb0g2Q2qXU4pBu1zvEQnGFE__nb1TxNs7HxjsvYxqrCUyWnt9EbqwrTKx5fN_Q7gtkfv_qQCNV1Q-5pCl5GUfh5oc1mF1x8e5MzMCKH5v0mUfSRWKWWF1Vp3EVYGyPiSiAMval1y4sw5ZohKRK4z7NddQzHLGfxh7_Xz0OwJvHShW_W0ZuC1hQ8gchB775NJ1jYcZvDohHaGN8KnDlk8lzas1patShhl6kAAdT9AymBoXE5om62gb6AVPiShMA8XFQpg9KV5tAqBw4-9PiNoSiCDAxBpKl44TwB672QUu69ZRoJ58O1u8zM06FmOn44J5t8vTzRfIwKjCS6VmeyxEry55VWZpx7Lkn70IKFCpEgok5C_aTQzgHCFsnqKjR0YcL8SiTfZuaAcRBLB1qatjubsFLkBz25z4DHYprC2HoQX0rt4iY0q6rUYig7tan7hNWhbjwJko_x10L4WTlIiaNgYL-XzISiWJZmbn5vrzA_um9z2OcI0vg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTXEQJHyzKQhtvdkNYkw3PGhy3anBgiJ9q5LoSUT-EXJBdWYLeLivg6g0vdpJgc4fHv8jezrssSg_dRZw5EXfRD2syzOA)