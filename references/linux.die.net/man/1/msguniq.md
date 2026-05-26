---
title: msguniq(1) - Linux man page
source: "https://linux.die.net/man/1/msguniq"
---

# msguniq(1) - Linux man page

## Name

msguniq - unify duplicate translations in message catalog

## Synopsis

**msguniq** [ *OPTION* ] [ *INPUTFILE* ]

## Description

Unifies duplicate translations in a translation catalog. Finds duplicate translations of the same message ID. Such duplicates are invalid input for other programs like msgfmt, msgmerge or msgcat. By default, duplicates are merged together. When using the **--repeated** option, only duplicates are output, and all other messages are discarded. Comments and extracted comments will be cumulated, except that if **--use-first** is specified, they will be taken from the first translation. File positions will be cumulated. When using the **--unique** option, duplicates are discarded.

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

### Message selection:

**-d** , **--repeated**
: print only duplicates

**-u** , **--unique**
: print only unique messages, discard duplicates

### Input file syntax:

**-P** , **--properties-input**
: input file is in Java .properties syntax

**--stringtable-input**
: input file is in NeXTstep/GNUstep .strings syntax

### Output details:

**-t** , **--to-code** = *NAME*
: encoding for output

**--use-first**
: use first available translation for each message, don't merge several translations

**-e** , **--no-escape**
: do not use C escapes in output (default)

**-E** , **--escape**
: use C escapes in output, no extended chars

**--force-po**
: write PO file even if empty

**-i** , **--indent**
: write the .po file using indented style

**--no-location**
: do not write '#: filename:line' lines

**-n** , **--add-location**
: generate '#: filename:line' lines (default)

**--strict**
: write out strict Uniforum conforming .po file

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

The full documentation for **msguniq** is maintained as a Texinfo manual. If the **info** and **msguniq** programs are properly installed at your site, the command

**info msguniq**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUmW9GVENVL4R9fymjW3gzsnhsxUugLuodjT97Hn4nah9s68T3VSGIvGiim8AprXbGluVdbbtimG7dN09kp1boblFZ7llU7jhsyQtnEM3njZmDsssD9BLi5OdEcK8VcdyQiNtEN3IOV1xZOIq-aJasX-9ohU8_SaW-a5dqNoViejF5qAReeCCkDNTDXutH9esWhVxUGqRLKxCb0JINCAImDLngB0v1AeqrjTbf-evWLFEdQbeWmmWTtXv2eLdxEPdlthALHy9Z0WDAnf4QhmQJdPiABUQ2u22YuorIi8ACcBAEZ7WqGCtjJqoYj7MgR29wQ2ZK2Pp8nm0KH0YTcQvOOy-rS5Mk9v7VuVJWiTdEIwYj8Xu5EQe1rLi-Jom_MIexbhgZAm3K2WyPJ3gmtliWnUjeqJrX52ApvtaDdJs-Tz25d1UJcflGnOzPcbIgQ2tDiNxux8NXxgaUGipk2x7xYB7wGrrF00VfpZ9i75t0y5m2cEJFOQq3Pq4kNKvDGvQsyp5tS1_f5vNqbyK23mBKQRllh7rqo-z42q8l5su_osSPo-7XGqRghmKOUb35tVeYUFfwUM_WUCytJPcz7G4SWbVDzmEO7VZO1TLdyOOkn0KJWMm4Mo-QjmYYz9LSpluEEI0AxZikYpLpeIKbejA7tdUVr_yJCH9jB8CXqF9iga4dRSSKEZlTZYJ21-1gEis85q3m1PpKe8mNydIBqWkhOxs_f7-C4BqJ4MzGq13fim4mFdPuDkIRBoT66c_6ldDAc1fN5bHFS-hAtS50ex7Pgs-ZzHkBaH4jXnOI-maY3WY_7DRuIN9cGkEekgJCsU01F0sAbKdhvvoVnFufkNht6czvIuhhBhnNsESRPr6xo817lmVjPbyNu40CqR_DWQCL9HIq1tx4Hm3wwMRdXMx9oQgFu0WRyLK1jeTVeUfcVokbFZmmf49St6x9LAW-2NieKX4SmkY384GZriHQC8fkSqneQKJB9UZVO26HVPWF9deU8L0m11lME21b8KU66iWedAN-l0VU4wpaatEszb-J7EAks71qWc8J1nQBYVcM2Ath6lzXF7g5ktJIocgctesTYaIh12OMeNZ3et2rI4zCOU5VKD6VJbTz66XinzxgE0M2FDqjHJIjLvtMWt6E3wnlCim5AzSUaCiYWvpZ9iP1k470IJaHaQHHC796mlFsZfo1pE9cLIuoGPPIeU_lU7Mtd2d59MfdKDq96ILbuw8pIfsztjb8xwBLnSEMFt5ymNiwxgSmDiO8iXMpuTUVANNITskwYd8Ga1Xr0FpvLv7x_Uca0PZX_MNYYY5N2bYWJiD1j6wvSozf0zoVXHzGOO96WweBjAZaw7gHzpwnRzpMnTn5oM4qblmM-1OnY8Wj7lYWCaYL68bJw76XtABMW1eqvEj62rgfJQaWvbgVbE94YE56FJNgsI4HeW9JF8TmXLhq0P1UtAOy3ZjDxjNFwQ0wrfrQWUK4In9Fh4mOXOabgNgXUspmderDKM71Ywnmxd3qhJoD-oYJN0WwNMKsG1OyF03ojctiJwAkcA-sTsg1HYvvyk-hU8dP-OUEkSXQY4fTHlh8UXrEE1AP-pMZ4dGKZ9nbSOLOix7ckBKIf-X0KdjxxsuMS3Ujdmn2O0eykrT-SoVCy7BGr-K_qe6X5NP1hNx-rjmlaOOLiHMLVf0D7Z9T0eKpL4Nr9g8NR2O3sR_1rNIjZi7xd7i-2Ys7yj2ys74SqJB9IntCXK8HoCtf3Httykrk9bibENCG5K7HLsIzENTb25SkOLtOpA7MtVq7_ciSa3ZqM-xLskGR7bzGwhA-jO_bJwPeBXS-nXaWBR59afsLpY4c1hmyXapj-fWHSM0vnwO_VojuTM2wWDo1CT45dmn_gAEHZ-mkMLzpRouxYDK23zPjgKNGjq0P9i6NsK88uOF-dOYAYbymEbEzpHZv69Ot-VxCVn7n2kI7BIMO7Ium_2crIJM7BxJ8yYs2OJinHJ4Y-_c6JqN6EP5joQbuhgw-eaysUrB8GkmOc1JkLda7Y-qrwA0Vx2XzRphLiqv6wEYPpYWiN2AVQrp5MM7KyLMsPaJQ09WtbhIgjNJNYQ1zotfONKOW9G9dTtts_6-dRCWFsNWxOSw-ab6Dgw-KfIfpIHzUF1QqwhTY9wo1-oMyadi3TkyZsUPdgYF_zD16KAhTbNIorREbx9JmA91D9FdTiUkpOrTxK4YgMm5Id2Ont4tyFnQZtYl_k9v3XZKyLw4ycBAX1mEbTQ_Hhfwn9_qnzYeUxlyRrbWvg3Na0Sp-xdpvdOA_M1J8lsKV3Cg4blaEsrdAQo8jwb2eoiyMeKpgnCStXZbjHwrwSTeP82TgIJo2JUTa--MaQbHhWJI-Dj8gGQ2hxQE2rFrBfbClCAwBXFYqp-OG7HrppK-OQNlbuapQeoiLMIfc4w9aqf6EzLN2L4RCATP8elHzz3_OkzZDjZsZIq3qJCev_xJ2usd2GKX3Vz9gV4RwS7wlBUSxXtKysUJsKt5eKlL3b8c-jE90oJVQrCpbAvqoJ9lT4jwcZGJ36S3jseEOgpRp9FXM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTGNLLV0ZLjU74SokNEb2XoZW2Hsb3bHKvFMkTSVgWkfUdcZyvIdeGJ7bFbtpiRXK-fQJEKzH8PSWOffLhMTcO7ZCtMxQ)