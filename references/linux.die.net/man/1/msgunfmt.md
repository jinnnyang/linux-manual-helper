---
title: msgunfmt(1) - Linux man page
source: "https://linux.die.net/man/1/msgunfmt"
---

# msgunfmt(1) - Linux man page

## Name

msgunfmt - uncompile message catalog from binary format

## Synopsis

**msgunfmt** [ *OPTION* ] [ *FILE* ]...

## Description

Convert binary message catalog to Uniforum style .po file.

Mandatory arguments to long options are mandatory for short options too.

### Operation mode:

**-j** , **--java**
: Java mode: input is a Java ResourceBundle class

**--csharp**
: C# mode: input is a .NET .dll file

**--csharp-resources**
: C# resources mode: input is a .NET .resources file

**--tcl**
: Tcl mode: input is a tcl/msgcat .msg file

### Input file location:

FILE ...
: input .mo files

If no input file is given or if it is -, standard input is read.

### Input file location in Java mode:

**-r** , **--resource** = *RESOURCE*
: resource name

**-l** , **--locale** = *LOCALE*
: locale name, either language or language_COUNTRY

The class name is determined by appending the locale name to the resource name, separated with an underscore. The class is located using the CLASSPATH.

### Input file location in C# mode:

**-r** , **--resource** = *RESOURCE*
: resource name

**-l** , **--locale** = *LOCALE*
: locale name, either language or language_COUNTRY

**-d** DIRECTORY
: base directory for locale dependent .dll files

The **-l** and **-d** options are mandatory. The .dll file is located in a subdirectory of the specified directory whose name depends on the locale.

### Input file location in Tcl mode:

**-l** , **--locale** = *LOCALE*
: locale name, either language or language_COUNTRY

**-d** DIRECTORY
: base directory of .msg message catalogs

The **-l** and **-d** options are mandatory. The .msg file is located in the specified directory.

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

The results are written to standard output if no output file is specified or if it is -.

### Output details:

**-e** , **--no-escape**
: do not use C escapes in output (default)

**-E** , **--escape**
: use C escapes in output, no extended chars

**--force-po**
: write PO file even if empty

**-i** , **--indent**
: write indented output style

**--strict**
: write strict uniforum style

**-p** , **--properties-output**
: write out a Java .properties file

**--stringtable-output**
: write out a NeXTstep/GNUstep .strings file

**-w** , **--width** = *NUMBER*
: set output page width

**--no-wrap**
: do not break long message lines, longer than the output page width, into several lines

**-s** , **--sort-output**
: generate sorted output

### Informative output:

**-h** , **--help**
: display this help and exit

**-V** , **--version**
: output version information and exit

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

The full documentation for **msgunfmt** is maintained as a Texinfo manual. If the **info** and **msgunfmt** programs are properly installed at your site, the command

**info msgunfmt**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWphCCZ3c0JNcsQ8SuHPtqVE6Y6wLcKQ7N5nJUXEE7-XNPnUM1vrcNJ-NRWCcM_0lZMhlm2KrOE2oKOxDBSBhNqXE9m6fl7Gw3OXR53BhRV0HiV7V_TwVHE4N_HgM8kJoL0mrkb9Uj8zKG1uIEejZmCLa5twAquaCxp4W6sCboUZZo_7WXIdTpY5Frq9NatLRXz4ooUEp_7ZCmCtxNYXG-FMGrECy6ZYNr18ViIe93W8sPD2UNvSo4T3QPtGKRXLLpTXXX3RWTOYf4adrPW3NUAv0361AFhwAv9I09eIUOqW2qQfeN7x-7vyOMPgLzRXfYxAvqUzFMoIjr6wK9GTmVOMJzkrhmAuf0OWWSlAKIj36y5aNTOQGQHSmzhqCZtKXtTcTzvBlww0vszo6flKj-w7bndnQNKCR8zyDlJ1IWys-j0JmJMfVhbKS7ieQB81HusyIJRKKalIjwpLtBXLgMvJY3NQuQRUJx9x5x3CHWdWvw0lKxvHKcmcBtOtXVBnu4IlY8RMaXcBmP5grMef00Yt9VMesHQLIDzUKigd7X7DGkK0BTX6dmyrMLH8-yarr2Or9XlpS6Dk6GBG4aZ_U5ZZybwdjAYYR2NNrPXci73qCVMD5OwfGNjtki2iSYtJxklx3KEw2yt5qEi9XrnxLQwESvTOOJq_8zKEj2Sl2RT_VQ8xlKBgFLZyucFMxW9zjUO6ob6ze0Q3eb2jdOkDGEeAnXyzOjYD2d2WSBj2Z7qPM4f4oHHTNggHDTppmgmz5VLID-0rv12tu4UFpAUTvl4bYbiAEgNOLtl3c2yO8U9hp1BXTUwYeg3mpdOT1okrQKwBtabZZ-jfaC-rRuQCHK8YYljTcVO_x9fNr2Ex4fYwb1uKRXwbMNZjiW_oTPvTB_BtZIooeNDUXIZWiwfdBymZQrUsnHG4imys4TC0hh2OUUMJ9SRj1PkNmDdviJjHFcbH96Kq497a784Aw1BBdUjy9kgd7jq_LlH-qdzohXZJIxVCBohm3SVmZAA6Ikb-Lzc1OWsHxhFEKXK63rbGP183_X-OiWBf14Omi8dFM8p08S8zoWALm49QUOVK9JF5J2oteObdd35i2zxDi22MpCAw1plgGI2zZrDDp3blgmR5iNrkb97V3cmclEweOfFEsI5Kqd7D107J7XwVD-k8ecHVT1wqYfTVxz-gffBvcGhOF0qDNlT3XDpBB0bpT1WAs2JyVEnpWnx8aUWSrkKLOQc_fV-hZrM9AFf7Esg1bLrmA9Eipa_VhcmWQRlqhhyXR6cNOF_F7C1JcNssNIaoG1PvXF7zcXhD8pYsFbU5a0tz0PZkmqUQqsujC7FCrNxG6VYZChTwWZSf2NsXJeGU4qVePecEPuijtQds7_y0Zj5rj7dsakmkNSD1D0jUniT2t7e0qABtHUZGMSr55jjscGxEIHvZo5VBtbWZvo35TDLwon91ygB0C6j_lljBdT2f1JJU1RxBfAJ3r3WmIyb10A1ipploplVfxM-OZf2E97QDMLIOVSimcDkw5oko3e8Yeq0jk6NYO0pKPhqaMDna1NU9wp7ncDB3Upzo1l1ard3Ef9X8SXEOG-LGJOV8ZCotzO0_1uBiCoJFw7-qU5PdQzKjxUy8iXoojmPfWSCpejJlK2183JUmJ-H9w_0zfaZchdJWHoHkTxUM_rJsSJsSN5u8V9hFbIMgZXKAmd8-4Zl7V5OvXAApJy7lLfNfGCnERSw7GwWhDEGTkFedCktL0mX8L-MVd031_MDh9TiXSnKURgaMK4N3zfwMOPQ9XDlkIug8jqJmItmOEHqJSmwfuY5WJmo8YTJLogNnSCeUjVlr9h5trbkmvLPoczDAs7ORwBt2w-L5bG-t-AkWOmFdWPh7KW6RrtOusm65xZzp-KwIL1OtZs2wye2FDhxsbVGAfmfyDI4NDV3IwP7y9EB224QfOfi1qhueIEH4O3gfROCVG2VRUrcSzlgpmu1HAvamWTrHHZwvCveDZcf27Q2aLPk9Hpovdx3ScjkEMsuKxW45AhtGMAnSWXnaQgo_OcKvb3y1_vPb4ByrRze5zg1PY0ezI45rWhUlEiCg_FqR4sm4387Ck6_zqH3MQBU5733nJxlvJkq0TggNOryFLSavz-EeMsCn3ljni1-fNPCO0g7TYM0kKcwlTL-Sii-gJdaAfVlwpBgxYBfKeN4G-pQBY_9yZF1KUpfj6ccik9B-5atlELOaZn73DUe5P0aVrClDBfczDg9xE7HsM6F44jimhnEAOM_-Vo6FsRxMwvA1LSvoycoDAEsjXvavV7BPnTQU3ILgtLyIXJso_vtPItVVFpd0bzyplIN-y4ggLet80nHVpvVukkGm48aXYinb3Og5-DkdHCAwF6YI5nkFlaMSHp96f6bizYxmUrgbYCV1fOks30-sUwVrVLtNb0e4GdDW7a83ttf7dCncAkFET1X_RoiiNMYzjFSghCbasI4psY61swHA7ppRLeZrStpr7yWlKmAro43rD5wr8AjktneNpgOCZ917cCaKTevvYYwfTf5FVBAw0PqwLKFB1jaoowYx3wvuy0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSMn_B6y1TYTZqc0Da1wZPZyrscmmBO8AdibZronIxHJq63E7epd6Mjk8GoS-Fnogg9XKl0JgZzsy7BO1ub_rgPpFynsQ)