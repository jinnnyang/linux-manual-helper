---
title: "msgen(1): create English message catalog - Linux man page"
source: "https://linux.die.net/man/1/msgen"
---

# msgen(1) - Linux man page

## Name

msgen - create English message catalog

## Synopsis

**msgen** [ *OPTION* ] *INPUTFILE*

## Description

Creates an English translation catalog. The input file is the last created English PO file, or a PO Template file (generally created by xgettext). Untranslated entries are assigned a translation that is identical to the msgid.

Mandatory arguments to long options are mandatory for short options too.

### Input file location:

INPUTFILE
: input PO or POT file

**-D** , **--directory** = *DIRECTORY*
: add DIRECTORY to list for input files search

If input file is -, standard input is read.

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

The results are written to standard output if no output file is specified or if it is -.

### Input file syntax:

**-P** , **--properties-input**
: input file is in Java .properties syntax

**--stringtable-input**
: input file is in NeXTstep/GNUstep .strings syntax

### Output details:

**-e** , **--no-escape**
: do not use C escapes in output (default)

**-E** , **--escape**
: use C escapes in output, no extended chars

**--force-po**
: write PO file even if empty

**-i** , **--indent**
: indented output style

**--no-location**
: suppress '#: filename:line' lines

**--add-location**
: preserve '#: filename:line' lines (default)

**--strict**
: strict Uniforum output style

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

**-F** , **--sort-by-file**
: sort output by file location

### Informative output:

**-h** , **--help**
: display this help and exit

**-V** , **--version**
: output version information and exit

## Author

Written by Bruno Haible.

## Reporting Bugs

Report bugs to <[bug-gnu-gettext@gnu.org](mailto:bug-gnu-gettext@gnu.org)>.

## Copyright

Copyright © 2001-2007 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **msgen** is maintained as a Texinfo manual. If the **info** and **msgen** programs are properly installed at your site, the command

**info msgen**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWyUu3we7kRP1i1GgflyhPky8dq7nuREbluZ8Q6XK0U4g4vKu1iBaqENQ5JQ3fSixGABnJxtq8U_aEbagq_B6R_hZRKfiYtltj8YnaKotDROEtksibcUMevocClwFJRTguoYTVCGyQmxhYdt5B4Te4fE38JBoIesJMaJDt-trNmaKr85-cZbYQJJzdUKhXnXh0fHqFhPcQ56otmQdWJG5uVcfup4Defq0_KFPK6bQ76a415a0Ktcwnigj4qtHd-s7UwSh1Yru-fe0adhgevntffuzBaUeCI1_PVzsWL30GRNQfS76msLnEQoTED6EXZfRN4UrYzfkRaajUkmZB4gXQ5aFCGL1-WEWlVHUH51zeNoGipUkHWKfr4ZiFYx3vH8Rdm0wH4taOmKX__1KmQjxQsLPTJgr15WuRhGoeuBUSby3Yy3wMbIeEx6YIWFM4Urr3WlQ4p-o8cwi-UapLndw56359ZTspHSnemqLEuSdYj_51pecVh9Em3EZQouiamyptFlvodtSdEXYhklm52XmYN9OgKJLtjpegRgFBR2SxvnWoYsK_EvUk50Uu25yNDIgJ5WWU0c4r_JHIwGvl6UnKahC-S8-AhnXb2AlOxRBRtkDoxZGJf31gSqdN7EdWom7tABdGD8CIJeXBheTgUpCt7ex0jso5WV7m4dVpMoH4-VK2XtICTulyXebXR1XgLamUvDMRS_8UN-rw1elycfibs9LNfx15gC6UanI-k1k25VN8HQeHD0itCFGEY2K5P2Ot3w7_jHMUl7qBdcYKFBW73NY5kHyolTxHZynMahQYjyauvcZmlnij28uLm04sHQza16j34Es2_T87fAGJUFNTTUCYWBe6rJpgXo4W_cDQH4-PegW7AghChdVfFIIWqAzZTRszFO2SqyFZArNLDQ73TPiGumGIjfjJxFEFTw51CTOZNXMfMAuOGFYWRHn89Sih8KPpb0ff2K0FFXGS8zt7CK8e-CizjG0lmtoaYICRuUJoNJ7a_OlH8_zFLMrW3DHg77Ipb-v_KLDIo2B89DP6hRVsbJ5aPiF8hW8vh0oEVHDV89-klQ7URBaY7F9rXoRHn8LW2GxjGx9qPjC8-3FWxtBu4LXZe69GtuilTk7e7g-9ty5ocALQ_Ixmds0v1phrQ5p_L-tQBn9oMDVmeSsRG9DU1MNINxJb9wx5DnT8RnaaJj9A0Lo5GhnEf4B2lDoBAn1IUWR2pGVqiOGqYGSrPv6kWXwziOtf95NhFDYeitVuYV8UcC9VkkXjDMcGbAqKRC6MPS7Ito1gjx9Jl9dorRjXaXenvyxo7LOlnUaDlvlwwz__PA6tyJIdy1uN1MnSaXCvekabVOkfA-1vORsmDCyHNo17YPuKiGGnQpXPDCQYqhi24u1JthG8O1FjBWOj6WCSIPHBtqnMXGebZjyExotSEFxPWwIkDophyFCEYLgIFB-RNQ-C2iM4zhR0hIemHFHi5eE6nnbKBIUZL_wjQSNMMH-v_DMNGJkOX2bOXP02SwVBeRUQK1f16sZ3EszMgOCxgk_ln6Phm_bRZTJnMf3LSRGqhMn748W3wghNMVTxBBsij2PY5zVWFQyIFzFnGFiM-ztD3V04zcBrT7RRusP8s2kozvhzraNwg_IJRWUvgMnykRpR9NF9rz_zdLF6XyVKQqP4THUEhIr-EPqsCXCsYpzfWd3G69kg7ibmGJL-at3ufEF21-DzOGphMG7oUg7WbiYTX0tNVki6NLfDK_zCJOzs8tmiNd5NpLywAqTkKOqAv8HbF0YzDlC-T5LyAUgeFf4wLYu8OQLOFX2KKMX9yAnBqMUHF2l_f1oRtnHkU1oyjF-bU9wXJum4jUH42D6Zy4YKWCpu_ZlysNPs9Kv0zzCk54u6bL8ycb3XlBe75uPmJ2t-NenNQvCwymWQRHlO8ryR6b7mEiWDR52puQseaUHm0NmA2NFdzCFi7AbKvgLW7fbFTUdDeIxA3MlJO7xGryj18vOrxIsp_wpw9x5muy6MNz6rXH8zZ7APhcMm77CsYvPSefFUb3H4ADh1rXgZXsScb3GoCPrFatYHbGHxRchuF7n8uIxfGOtQ6nDvvtDyeFJXsNIa6W_u2dO7VLcxOOAH0_JeAWTbDJdrSAyraMqL-6j7Cv5s-vM6RJxnN0qre2lpPltGXqBuRpNHK0ZU8MbGsaxjXmOdHKy9FQisddLGiDx_LDlSS5kP8Y8sNSI9rWX3Zh0fxF-KV9mfpc5q_A6LlVYqcoy_0ywdwJcnk_p7Z8Dy-PKko-vfV27-kxtFha3VN0X3qS0goPpNS1RDGY-AtTKJMDq_Uif5ncFDAsX5IYTECnXMXjLtCXbSdMLptutRxG8SptLB8YJ-1JK-1ir7KPDWB_Qex3uL20AUE2_t5-QHeeBO7oqSB-VMKNsyHTM1eJbcs7-hLH156WtV_GTrunxbPbPDrhrZlYieNq7emNFQyh5OvRmv9mtZm5bithAvLfWA4cX0kmae8xJYddLXUC1IxKjZukh-vaumkIM_E-zDoCU321EzQvooKIsIuVyieRGz91YgRE505yqw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRRrN1dc4Z2I5lnlG_EuE8NyHjPK2LYJli608ut6jXEV4Xo3xGDzAkIUBhUshvK5fVox3lYSL6xDn7_K1rVr29AOJlOXA)