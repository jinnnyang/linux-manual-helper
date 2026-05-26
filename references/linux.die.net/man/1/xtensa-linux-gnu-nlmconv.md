---
title: xtensa-linux-gnu-nlmconv(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-nlmconv"
---

# xtensa-linux-gnu-nlmconv(1) - Linux man page

## Name

nlmconv - converts object code into an NLM.

## Synopsis

nlmconv [ **-I** *bfdname* | **--input-target=** *bfdname* ] [ **-O** *bfdname* | **--output-target=** *bfdname* ] [ **-T** *headerfile* | **--header-file=** *headerfile* ] [ **-d** | **--debug** ] [ **-l** *linker* | **--linker=** *linker* ] [ **-h** | **--help** ] [ **-V** | **--version** ] *infile outfile*

## Description

**nlmconv** converts the relocatable **i386** object file *infile* into the NetWare Loadable Module *outfile* , optionally reading *headerfile* for NLM header information. For instructions on writing the NLM command file language used in header files, see the **linkers** section, **NLMLINK** in particular, of the *NLM Development and Tools Overview* , which is part of the NLM Software Developer's Kit (" NLM SDK "), available from Novell, Inc. **nlmconv** uses the GNU Binary File Descriptor library to read *infile* ;

**nlmconv** can perform a link step. In other words, you can list more than one object file for input if you list them in the definitions file (rather than simply specifying one input file on the command line). In this case, **nlmconv** calls the linker for you.

## Options

**-I** *bfdname*

**--input-target=** *bfdname*
: Object format of the input file. **nlmconv** can usually determine the format of a given file (so no default is necessary).

**-O** *bfdname*
**--output-target=** *bfdname*
: Object format of the output file. **nlmconv** infers the output format based on the input format, e.g. for a **i386** input file the output format is **nlm32-i386** .

**-T** *headerfile*
**--header-file=** *headerfile*
: Reads *headerfile* for NLM header information. For instructions on writing the NLM command file language used in header files, see see the **linkers** section, of the *NLM Development and Tools Overview* , which is part of the NLM Software Developer's Kit, available from Novell, Inc.

**-d**
**--debug**
: Displays (on standard error) the linker command line used by **nlmconv** .

**-l** *linker*
**--linker=** *linker*
: Use *linker* for any linking. *linker* can be an absolute or a relative pathname.

**-h**
**--help**
: Prints a usage summary.

**-V**
**--version**
: Prints the version number for **nlmconv** .

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXoVVRltfWia0GBWhTszFYothelH0_-l859L9oOjsGq7qddsi-5qGBBF7Vam0K3RpgNgnP7T3OwTFhDGFD01jluC2BQ2f7Bgp8RdoVkIIj6rw7kE3Wdt975FinsC6a6QJnEekk9BkhEmhqbf8X55VnwZBOiH5JYseiTalfj3aWiskR85F8Ui2meYJH_FufIo_QvrcF2sqJacQQZK7DXgIaMH9MI9ubbYUeQSiUeCvai1sG4jl245i19PqZ2_kA3CPKxpcFcMKQ4piS50yF3qwlZEbVpQrpB2EKor6ISAzctjteeNyNw7Kzd7tvQ4l6zKat9b2LXg7cy2Hkf0PRMDrwlgGWxagwhXb9kI4EAv-NZ27R03_TXPCk2vy7HgIrjOh2viMZqs0wS7Se7fPsm3GXOiB4xmx73oXsMllBaI-FUjyts1cWsFdpd3S8MQwo_b-O__JtdQYL-MdIi4h1Fma6j72i1LxLEJar7tYCcB189r-nLfhZwL1pzsg_d8MOPCIwmqceCJ6KIApi5t1cUldMnqDRdgVV2rUSViR_SonH3HXH61v2rkSnRNTSR6RoTtRAzXFRoEJCkZjcxCrzP1doL6rF70QzCbYlrG8J6u6gx0WZmQe1W2-WMhIS0NrFfUJfYVSfm_bguIzRU4pvX79RCaDTQC6DDlTogHECwMwwbXmWZyTlazPGDx01pFa-EA7JEfyK9W82vMcoGggNt7Q06o5bzlD0FdP_fCgsAUppG4pbNphkAVXSV6P8bBU-Bjie9edBWOUvPbUFtcDGken0oYJoV0pK6R_z1x_EeoigjM6uAw0E0bq-7HnquSNLAMzKxWX3EBFF2kzU-RIsLdfvXzrDAkYtM-SQ7VZ5c-C1rNrYL2f6soiqapdgLv9RWUWIfjyq57rsZNbcKkjHminpvO-BJ-xPiiyfOFSYSEfddfUpYtmqoQ3q4N2s-cwnPCBN9WHHTgJDUHf4P9MiXLumVaeIW7lmH8-oMr2ixBia0mdjbTOlvVh4JWFSrX0Dj6WLAZ4Kct8uDnphWet3awkqwuZkRLWMT6QdfVQ7k_MMP-5ipOUCpvKTsFyZ2PmVq57iOvzh7ezborKh_4w72STgLZarypOV3YESN9IiUAhhA66oaR2Sn0GUWde0zmZY13QDpxv4Wr2OfVelJQQoRC3-iww6qiFNMU5MFywNhnYjIueQ0FSBInEttrce18j3-XpvN6NTxjDyURgv6mbPPdEW4yJjA0A62leg9-tvdd6wPwDeUnlH6PZ1KEF7yuHCmPR4xDvdFBfnoHPBKzTuZJepAf8-81igc_nfpSngaRjfIEdgBxrnuE_FSxidQ472nEpsFIid8e73M7RioFrfYK4X3a8jr4RDX6sIuFJcz2EnXSFaJuf2NI_XtZDtq94mIDEfRIAo7R9y061ttAT-MgPHQwXy9i4a6I-UMLDtZirxlhMHwsFt04h8NTSy1Lyra7-VJJ7yQNKbOBYc9bxZP2OgEgsnOgvzIzV1JfQrtpYu5fpCSCY6j5MTWOmrxEEXrUn1C7mtTkDpSIVIUt_pxYe7w6ViU3a5JclRlpDKhmdK5Tx6weCw0MOfMJ-fqv74iaJOo8PHz9UvLrBzncOg8iPDzYgwwwnwkYrJDq9WVxY1o_gfxTlOKisJ6KHCulQVdbK-FfElcm3pp5xuDbMpKe4y0UDamlxE3QzOuLjrawzYUeeEFJOQ0ikeh27pNIl16pe5KnVwmPHZYdcb2jF-wUiglZRK6wBJvv1tkcxdCxJQtnUv82RNcwpHOM1k-sYD36cvkGWSb9x7Nw8nSVNq4LhU5CdSUgJin4WVW8KF-K6wjGkC97PQbmLFlKcq21_85DrkiyZJVXwwqulwVtzMItBzn_oH6xhmQ8aN24G5HN0hG4y1kkRHROj_y5BTJMCOk-m23LqUWWmgjGY6br1KH6Bld1TJykVK6gucU7nqFt-h4GCG_mhVq77O11eNVGwGjX2iIb8CZ0Nh57_X9ut1ZPSylr5Lxj1bgxGTc8NWC9k_CELy-QnKr1zc3O5zrZH-efImAgLwEvHQJWlf92cNOP63DVoHB7dGJsX2mpKKO8IvHewPIKxIAyMbtpM6flhoPiJ_7iNQ91YpVXVZxWNhtpQEoGvqHVCpr3c6619uvAN282mc9lvmbKVr_9HFUtTo809NfySUPQCQHD9MrTWZ5aO6kebLSOvq-e-XMwiax7pcd0jqO1OudCrHX15zFa9hH29G7FckDZ-OypmaojQcS0fqfcCzeZUFWuDpFARkgXcAsGzKFK8O-ESe7R9NJ9Pud_y2X-RU_uUaGK7BgBG2ca_6o2PbrTavTWKh8HnUj6iaydNtjQbqT7hs2UAUWb1V50_BnQQETGi6ZwNtptilIkl4MzT40YQiQs3135cxnWZxPZsuLb8RLPoKqHGXBBKkQ7LOC47WmOfB8RMIHQzQ7QPRsjbtBLmJX8KPEDTurvvEDzpJGAixbNnU1BHj-og4uZyXQYoWeYjWdkRw_CkhwN04t-vnNbGM8VBq9fRoRLCvygGagU_iZxqt_g6nTvjmIbKmR53RkPJ6Qncd-_w&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTN4vxH5yWpQ-OBa_sY-0NYQOksWfKcUNOkkgDOr8bRGSohmIXMyTPohIikBBiCHUHOXT0-oS4iBDRGNkGZhyl_c8cyoA)