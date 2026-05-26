---
title: msgconv(1) - Linux man page
source: "https://linux.die.net/man/1/msgconv"
---

# msgconv(1) - Linux man page

## Name

msgconv - character set conversion for message catalog

## Synopsis

**msgconv** [ *OPTION* ] [ *INPUTFILE* ]

## Description

Converts a translation catalog to a different character encoding.

Mandatory arguments to long options are mandatory for short options too.

### Input file location:

INPUTFILE
: input PO file

**-D** , **--directory** = *DIRECTORY*
: add DIRECTORY to list for input files search

If no input file is given or if it is -, standard input is read.

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

The results are written to standard output if no output file is specified or if it is -.

### Conversion target:

**-t** , **--to-code** = *NAME*
: encoding for output

The default encoding is the current locale's encoding.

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

The full documentation for **msgconv** is maintained as a Texinfo manual. If the **info** and **msgconv** programs are properly installed at your site, the command

**info msgconv**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXQhgJc8nPigne_KXyZ1IJffHyzs4vL3uwaNYwHexWN-08EWz3xb_LF4kJxZdpOzo7In0gLrbmvtMMkYETjJXAhvcGgMBFUy_ZmLcSHuYrSpKeLSH2nZHbhww749XdrepCXMRDc89OZ4JpPBzAZtnqTdesbG-PhTdXlDOy_9bzj5jzppoQB2uPlt2i-ufny4GJFC3W7PjM7ntKiUZvpr0Wz14teekuaK6huH6ZdjXGt6cNHZqTHpN2gHj3ZBY-F9aCLISE6FAaB8btiP4rMDnwgfCCIyuHnUMUNI_DigiTsxqxFE1unYWh87ebm4KseLNkep1PshdU8sDw34DVdRVHtUq-jWtYvcXgdqqDQQEfDQi3Cd77GsNfSra1xCN9q_pYLFUm9VR1iVBSIw8e652BCy_o5UMe1-RUrCshl_iKu6fgGtA2Zl4euG8kjutaDL0PNdNaOSI2aYJrh-t0oxYYIkcr_TmOTgtfs613JJy3Q1fosunPYZGCoNaqZllPdXr3B0F1wmPhNe91jTJgTGLs0DvflJ7nxcA5a3_t9x1qHQVNXL8dMs5jQJISlPIxU7DzPrEDplF64jvE4RxIFRn7mpnGIDdREg-UiAJDsFiHlf6DL0vCYhWIccHPJdZHi7wviGOZZnt8QszmNImRcL9ku6FJiuGRD75IyXnwvs7rdcYflXc-eqsTKsXKOlzU88DFch2w3lQn3ezdnrItPB2hCEP587up5GOk_C0VvW4fyPueINU3dc7POVQznHPFTA0CSSxkKG6ow9gbyPfDV9mrgamzxqts20rfic4JdGVBL-Prk-TmzGvjCkTWnjXiynO01ThbLv1PKZQ3j2ebGEcCVkpN9P1qKEJvzNSIMyiEJGimr2Jo11agYNVfFU3bBMSeZA-2ozeLcQcrrce2VkHBUi9Pgybl1q-jZrn-UTtKo6tN9dYh9qs95ACbdp_c5DaIwpYeHfM8TADK0V3facN7IsTpPRxwX6LK3_XI7feaSmAQ4vwErsJhn1N2bc9SjRua9j1B8QWPPIYalhzRX1FOSUoSTid0K77tK7cDhlbzWA2_fZFNo4cdmwlsAQ0JqFIl2pEve_VSmAgdC3clH_LQp4_y6ZUhk3YUdzE3Q7889IHfDVInglVI6XOyWP0o_wwZrwf0CFeqk5-xugvHrce5LCGfsgg7l1IzZj1nxVemLcZeK3Bz4BAV58QUkXqGUuv22lkP-rSzgGI11nOxciE_zcc0xyfOQCbI9E2ObdrBdRIxbUFUafLzmjYf0QKJa7F1ErtEzaanItah_8GTFXAQVBBUDRf-99d_r4BrIfADo4c-CHjIvXPUnWYntoXcsSff_zGBda-EDLPmD_ukGbNOZPQukxO2DrIHbcx4GjmzSI1tA28X2_PmUhoctLiDzk3Ztl5pmbJP7Hm458jRrm-B8mV9r-CNuRvEaqRCgiywMW57To1_JsDf-tbimEzWvjfliztAmSGw-4GjWxLXq2xkJIisjcAU9qa0_HBNoPuh8GJHzYE4IQyBO1sSxG_oFaGzOtk6cxgm68taPyfJouM3JAILigPRqOfRgq8obJ8Ym3c6t41qBAD-5HunYpZMJeE-G3b9vtJRUq7SNvva8pDbl47C8AdrSrIYyZxGEBIwDfeuNgQtoVzv1bJLOMySswHq8fq276k5rvxwSlfmUha3HJblvAcgmpgs9mC6ZZmzu71CoqJHsI2QkpUuv5si_O4FIcFJr93f4FUtnmTOgCQZVKgxF8B6Fh3X751oQicpn1DgiNlrRDPMIBmmTeVbY_B4ezAsptu8WFWkns4pt5crIPJfImnZ9fN2qF3PG0AzNEjrTjt0WLmEM9k8vNWQu_NiS7akK_6F2iv6GcQiUEUXGpAqlWIShpTmhaKlil7rjQrQki9Bz4zNQU4GDmAZd5UD5YynMza2gR7CP_5peJC1RY05duw9PCgPpJdk8vceg-ZXB_lflfwhnZA3wJRpqjvj6dtdhHo7Rug_GbcNHLw9gNbiBTm0HTQuQE2-MTbbvhFOtKCXBbTCq6S0ajkK7R3nzNItP3XpZTQKDvAKu2fOqye1a7iNl7_84i0QHl8s6Tw-NVBkpBWszQPfpDuxVMMaqViRvBaLBSbwG5U9CXBGj4mFrkCs3UzsblH3l6b3Sm-Jq8JvwkcaNTS6YBr0bqtyGlRsP1ROWt4ckLJ5xo62wDq5sVHHSDLTpAHkHFZQV0TaierkNcu6rKJu7UBiuMvfbtuNH5qLzq6yAjmYvERWVXzM3KAkxCn_YJYftqRacWc4kOxNAsgvIgVMmVZhBHITlZQpIXagFDoV2G0QCpboV-bbLgp816hMoplf9ITZ_k38jv5BWGxQ6dHfl2ALZ72WXYANqMkYzjzX1Xg0hJWu25khnIBOOn_-MMresIq6wJrbkjSYEAoDDSQJHaed1HV3V17-tXud66o_UBxDKDEeel-hA2xptW0Axtd2Wb3AVP2Eo3rvXGfuGAqUi2EQVfNWMt18DxP4Ivi425Q58wkn0H6mjhqxMlBG5qm-v4fLztaAUEwVey3z8k1ZkZjqiGYM2y38&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTaloGmXPuvBzwgVBjodfHBJsD4IBg8AxJx88ZsBgv8g6uGEhsqgniXLSTElmcDUNmYH9WjMMtIwE6kJump-AdLKhCqTg)