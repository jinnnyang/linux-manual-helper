---
title: "msginit(1): initialize message catalog - Linux man page"
source: "https://linux.die.net/man/1/msginit"
---

# msginit(1) - Linux man page

## Name

msginit - initialize a message catalog

## Synopsis

**msginit** [ *OPTION* ]

## Description

Creates a new PO file, initializing the meta information with values from the user's environment.

Mandatory arguments to long options are mandatory for short options too.

### Input file location:

**-i** , **--input** = *INPUTFILE*
: input POT file

If no input file is given, the current directory is searched for the POT file. If it is -, standard input is read.

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified PO file

If no output file is given, it depends on the **--locale** option or the user's locale setting. If it is -, the results are written to standard output.

### Input file syntax:

**-P** , **--properties-input**
: input file is in Java .properties syntax

**--stringtable-input**
: input file is in NeXTstep/GNUstep .strings syntax

### Output details:

**-l** , **--locale** = *LL_CC*
: set target locale

**--no-translator**
: assume the PO file is automatically generated

**-p** , **--properties-output**
: write out a Java .properties file

**--stringtable-output**
: write out a NeXTstep/GNUstep .strings file

**-w** , **--width** = *NUMBER*
: set output page width

**--no-wrap**
: do not break long message lines, longer than the output page width, into several lines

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

The full documentation for **msginit** is maintained as a Texinfo manual. If the **info** and **msginit** programs are properly installed at your site, the command

**info msginit**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV8IFCkpZu4xdTOeX4Tiv72YQvIBFQEwzmMR8Vw69i-5LiTJj5FU4emygmQEBoWYkUdwXgX5vzSHGeATWoQyBT_Sg2QLOG04wVoQuvYp9ROUKU4Ynbt4Y--p5q94_cPqSyyG-jw42iAytZ_NX8r5H2OOofu5SuCoYv3oL5Dc-nK_SN69J8Cvu05GO7f-TAciu9Iu3x1ptIB6aJHz7BAOZYKtjrNBEgl_MklMJ4Omne3H22YEImTlFb2Clmo_DhPNNA05cqlLju3DDJWeBO_bQFPUSHHnvnHIECD7xAtR-Ams_PNR04hsQn19bBmFaLMIdg800b3PmWkZCvVQtaXe7AIJxzQFbGizgfvIgmu61m7frfUAgAaE5Ae-HNaieDg_hLoi8Jx7PnOgO30qujnZ_szGQcHdN9qoJbDVXKK-BgNsxFEngnhSgDkU1cYUT2f65N8alRhzfzdU0h3dTiJXRm7X657oiHKp-mZ103FW1BjhvNDtxCxELb7cwpKY3r2xMBlrp4qN7wGs1KGE876OgJOLeK2biv3eXPr55dxL1ky1GvBYGmAF0drsXkFPAsFmDMRMjIoNMYdhiZ8GDnYXG-aM8pGnW9YVAiY97RIBnm5SZ3PsO9AhlICXM8K5CsZh8IHjeCj87SwUh3wJhLPKN3N3b4a4gmFgcX5YLjLyK8thR46Zi6t4wP1Fi9UP3buX82xOdM7FiHfP4lR0DrgHHYks6SHiycD75kzZvjNM-WXTjOFCc2uqyJgq7daP-g9KhyDKUnXNB5gPuKZhYGNZ_pd9_rJQcQN9kU_Q3i0LopNWwdF7E0Gdr6HI-6JGJV-mvkQP5AhgHR7hdgIdS_Y_eOAZke13LtIFdy-pMsH7rNGGjCnlt9tGNYEFFc_iYGrY9t-G-Vy2Oz95o30JqifWcz9kfO3n4-PD3J-YVZbQJy-DsrGjIJ1ZksuhzPr5LHAqT3K4HM6jX-y3ZX0_fpHzuD-EbQdVvLiGvyCONGlIo1Y2zS0ebYQe6LoeMXOpkSSDiime2RIGXLhdKPW2qR4Th4BNcOBBRi4NgZRGl2qD2L8zBBCS18arZ6-pnQr4sHlm5Q7DcEp5gJgo6-Ki5mrOp7nO42NlH_zwSRa6W65WwPZ_CjMz7XmQi1dEb4Nis4aTeD_-IBzLBMAjhNw0jCoVajbMBz6M5pJwzHQqi7Aaht3OwQMV0QVAuee3KrAivfSqJrC397HQsdP-WnGF8uAWun6B1_Ay7T18vzkgyIB2Q2Y60_brkQlK-18tUQZfu4IN-ChBC4X5Guu1aJXMenAehbwXWuDzKp1YRAQ0kisql4ti7Uk4nC0DEwj7hAVhRfvKxHsm0NY7LWgoHNnOwvGrjVb92HKMfqJCySeUiai3sc48pl5oJqpYhiQ3LoCYqoJjRUZBw1Gi8eH2i-BDYgMKWmfNe-3rktSj8aVXwoJWs6B726Rm7CjRoIJX-_VDzdS5CQbB1ZVftDSrhxeTTWU4t9ibgyLgh5rBgpAkZdIQyE4Sw2NCiJwo2okHmP-rEXACVLD6UP5bUIDokpDhPEf5Tuin-egDTyFzBdNyfne7UIhugKQkwXU8mEyo5XySCmKfurGWn51Wdt7iYovOFZGQ9sF-GUAVS2O-m2bFKI45_Y8L6PHyNr6Pdm11YwxAzxY22y4S_8pZpCpPmyiMYDPyr8s8TTbmDj9O78DGGJfr0qRurjhKxbRd7Uc3IM002HD4TTKrXvxYD6xkug6xzOqCTzoljHpBxFKRoswHUR2xScluJfqUsiZh3IZ67Cz3E9QTbPBa7jj2jjtW8577n73ZHcTmDuk-DyQXVoe48YOOo_tfXJ9-ZntkRrNJxVcST-xy2ju0vDQphe-o56dspHbKAorr5cZ68CiXm7yxUW9Tc4c8qyQ-y7dRGb8J4bD3HIXcNKJF59RTi-Dn3LX1LXYLKHXCEiuzPeLvyC7xxO87LInirQXmZQP-uXhNWGs9DQh2JthoG40vezi_85yL6pEgE3G383HmHkqX6Z_PIpRCexe5O_T_MTswXl5gL6ZQOlLkbLECPk78TkZfpl5psCfhdkQQM4dFdASYGBD2BH4o5BjvI_4CkWaAHhI4pjXZhuj_fpRaU-gIxX3p1cbbVdRTZcfzn1U1cHUGtFxdXhnx-_K6rlKNxpiOGhsZlVViDbGeeBKOxIdCY_DO_JObHWFQwRacCH8oCzMFG8AeZ9MZZCK6hISNUPwimzfhJp7gCy0iUH0Zbh2OW3DowkJ_8hvHmM_eoENXX-KXFfw2P13JZ8M9os5ROWNvQc2Ks8mL7LLQDBEDwy4jHUuoj6DT_zhHb983dJy4XeBh4jEih8wcZ46aKCplpXltWMSalsl0wxFSkSYdwGwWWm-4oVUFNTfZCptFzISVLSL2iviUAws85mavmh1icQky2ehK9AEbJC-k111jsww3VF_c5wlgSFGINEawsAaMKUZzFGCFUhzqGxr2T7Axw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRMJ9TdLDBgo7JSOW9pDVKBzMjLLCY5flHmp9MH5qnH45XdRS27u4hpUDtg5OuRgtfHuFWi60J5XOY-FgHd0c4T_T6Img)