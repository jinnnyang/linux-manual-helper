---
title: msgfilter(1) - Linux man page
source: "https://linux.die.net/man/1/msgfilter"
---

# msgfilter(1) - Linux man page

## Name

msgfilter - edit translations of message catalog

## Synopsis

**msgfilter** [ *OPTION* ] *FILTER* [ *FILTER-OPTION* ]

## Description

Applies a filter to all translations of a translation catalog.

Mandatory arguments to long options are mandatory for short options too.

### Input file location:

**-i** , **--input** = *INPUTFILE*
: input PO file

**-D** , **--directory** = *DIRECTORY*
: add DIRECTORY to list for input files search

If no input file is given or if it is -, standard input is read.

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

The results are written to standard output if no output file is specified or if it is -.

The FILTER can be any program that reads a translation from standard input and writes a modified translation to standard output.

### Useful FILTER-OPTIONs when the FILTER is 'sed':

**-e** , **--expression** = *SCRIPT*
: add SCRIPT to the commands to be executed

**-f** , **--file** = *SCRIPTFILE*
: add the contents of SCRIPTFILE to the commands to be executed

**-n** , **--quiet** , **--silent**
: suppress automatic printing of pattern space

### Input file syntax:

**-P** , **--properties-input**
: input file is in Java .properties syntax

**--stringtable-input**
: input file is in NeXTstep/GNUstep .strings syntax

### Output details:

**--no-escape**
: do not use C escapes in output (default)

**-E** , **--escape**
: use C escapes in output, no extended chars

**--force-po**
: write PO file even if empty

**--indent**
: indented output style

**--keep-header**
: keep header entry unmodified, don't filter it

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

The full documentation for **msgfilter** is maintained as a Texinfo manual. If the **info** and **msgfilter** programs are properly installed at your site, the command

**info msgfilter**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU1qzOg34DD0JgkhtJtSjPdbn0rBn2zrmjoS3RlHz4WMA-sHrHNTxV8vOo9_kUKmJY_C3Ha67WnzuMzt7Ll7ah2eXBVWNATvzErsQlAB1GWiQxtu0c1Laz0cqIvaGcAyjyxr5SHQJ4pLZLe2ns9s-I7SNxmS1QbI3lzJqhL6M19pWSlW4EiGQ4IvtGIoNiU-LpQu8u82hKSDoS2VoGrjJdNFGjHalKJeKE-jffEI5uP7qRV6Tp3LMViDx3dQDzE8TgKVo-8o5UC63Mu-TB2IKCwzkQ0OmjvlQHJVsRJxPSvGJeQmrE5CLt77Sp0i5072TMJetwB4NtnUUsrcq7PdeBqqyhG0UUz5SxxkYhQkiKV6l0TNTMx_N79qOtG-9aTm4RHkgD69hRVtf1Ra1kJYw7nAShj8nmbfK1BQsL1l3Nhr0kfI-DcqYgOxtNPbdowVaYkItZFh1Y-p-mYMo8qCkb2FiAa3c-gM2AOE4dtD9wzcfMy32qbY-O5glfqG1gSspn7yMX8nRE0PLE2SwQWARpsq4KFvKpskGvPiCcK2bPBL_omngQKO1vE8qLxQM3s_6BsIImOX8cQMZ1_503mJSqJnnuKSA2rhupGRUFGZPDhEldF2ASu-6BLNkgUBeGdsS2ha-KJEJJPp0vhbSKQua0saQxOsUD2M3rGaMkLa1Ipcx-ovem9pygF99tKEhAt2xJwqLnhUT2KS2PJZvbji2E603w94uoQPu37TIBLSRBiKM5cWksnAvzDe0t-NAT4seEr26SulwC5i8B3cCa2xPvWejGr9la94nEc-M2FIcqzqrWN8XeWlRNdwe0vlPK9TJtu3vwlAbOL0yviTppCPNR8FbPLh-nClI_D6ZZND8odQ0PWvxWA2X9LgsffgwnEv8op8-8oPMzhqeR1RCawQcMvYHdI_olgzcEiqmVmBwdT2aOXOGLVkaDYrYDtF9fEN10wTfljbB8yYgnTXcYW5SaCyW_PGpyGyHrMGE4OjPydqjztIBtXqnUk32zmfssatTHwAmgho0lwYa4aM4OeLlxKaDENQixXgkRcSkBnYcUV0fyZP0Ui2AaX7C_VlSua_FqYXipW47cKSJWMmez6d-sMqsYYoXzeaNzCnUrAvjt4LwIqQQ7-F6sZK2O2KAFr7SrOCtQwWuHBHXY6t0wOvfOkw0lywJE-Kvwezlfiti09dE3i8Btf_JHWObV_L8cF92l4DMT5PYAwFoPZ6viF6w1_S9VbbajgI5pk31FENj-7bywAFCPdNE7-x7OttKad_O-Z0u6jJHToo_rc-gB5wFxxa-x2EtZc3mz8RxMNWxJ9gsBfqJZJRsNd0ZBehpTNE6dt3KLlCMuu6CmQ_b0kcuM5ycD6GZ2e1gaA3iMn5o1ivHZGNqG60R8z_D_uLwk0mAx-p-fuDQkpf_DLYfeao6TXbDP84L4hHMjXtbGfubjnLD2BB_tYiXZu4Nsu0nya4h_8gvG3S-lqSnCHso2FyRCxkb_cX3bXOawjQda2yYkPcte4Sj_eAnOepas9mt-_TmztE4ZEgMyV0C5IkWRPbTvLU4zOgA8Z9MH0OhWpjFT5miuZee_nUxBaUBS5P-t-Lw6Qm1NcCIXt3urv7bskXbasUQCADfYh87zILyGet4TM5E0gFUr5UjsqLNrurQmKMnCOJWPu3g1dj9wY-r7anmCqptVaMxGYr79hnav-8SvlwSiFnsCifaWd909OakSIIGccclefVdjRbwVxkfUkrAgjCLCRqyyUW6hHl6nYCMMLUawZtxjJ8VcBYRq6vsc2JNklucN4Nw2lDVMp38qqy6hywQCU0G5w2X6YCDYIpgGbW89I_dOL_KkD1DwqqGMoDiEm4lWFxyScH1DDaDPC6ZNKGh7PzFltxlch9y2xR5F_CB0uN2QIQicMul2LI8QYYEVFV2Oy5wDk1XmFOwHDBDrV78LSxL6vur4OMf_IBP5uzx0S877fUGoMk1gMvp1T_ZnKx_lUnupgQevEuzM0ApBsPgEcvtrjtu1LZePBtvyFupmFWb0CQUmCKVMrdLQwiV6gbQ4AZzrCUJmua-fvi6zgg6WhxQL14JnjjmMHzfsJzsx2TNmJhLDJBzS4mOdVcEOY7HieMZ79TnOVi3okeRSNlomuu7oUa-EUmijfvfPP9wppFByUelJqFwtxXkhwZs7JqGK70bhWAdiBnKS4mGpV-QiY64WRbnK2--V1lUd8QxiHoo9vrLtaVAoYe0_mUv1q4B6_Hklfu0jlfFZdToTqTIbgCgZvC2LQvsSF-yec-gl5zH_9C1jDy-xiEuWNl--H0xUdTqDI_-12enYn_Zy_DOu8tlVkN_a7Qnh2PAmeo2UI0aWlQaGFDmSIebLGS9oWbbe73dH6dawr_PpwW4VTABX8emngDLDPnSBqQMUl8rQGRuFCAUkVNAX6bqN2Cq83pejVX-w9IhNR9Q3-jrBDpWIDZ9zXlT43YCyOGd4tC-GbcuQ0DUGAybvfiADcye8yqcq0QN1adUvsBmEtgyBeNHab_kt54RlJ9jJ2LpTViY3US3th24ZehDIl8XmpvJ7aqw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRxLVvV-D4LhLXq9YyRz8rGUbb3P2xv3pk0uzF0cJbRzReQsldj_sQbM8o2ClIT5gCQLd2woDccnFMHdkleImcBDmcOjw)