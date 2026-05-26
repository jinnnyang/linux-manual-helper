---
title: "msgcomm(1): match two message catalogs - Linux man page"
source: "https://linux.die.net/man/1/msgcomm"
---

# msgcomm(1) - Linux man page

## Name

msgcomm - match two message catalogs

## Synopsis

**msgcomm** [ *OPTION* ] [ *INPUTFILE* ]...

## Description

Find messages which are common to two or more of the specified PO files. By using the **--more-than** option, greater commonality may be requested before messages are printed. Conversely, the **--less-than** option may be used to specify less commonality before messages are printed (i.e. **--less-than** = *2* will only print the unique messages). Translations, comments and extract comments will be preserved, but only from the first PO file to define them. File positions from all PO files will be cumulated.

Mandatory arguments to long options are mandatory for short options too.

### Input file location:

INPUTFILE ...
: input files

**-f** , **--files-from** = *FILE*
: get list of input files from FILE

**-D** , **--directory** = *DIRECTORY*
: add DIRECTORY to list for input files search

If input file is -, standard input is read.

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

The results are written to standard output if no output file is specified or if it is -.

### Message selection:

-<, **--less-than** = *NUMBER*
: print messages with less than this many definitions, defaults to infinite if not set

->, **--more-than** = *NUMBER*
: print messages with more than this many definitions, defaults to 1 if not set

**-u** , **--unique**
: shorthand for **--less-than** = *2* , requests that only unique messages be printed

### Input file syntax:

**-P** , **--properties-input**
: input files are in Java .properties syntax

**--stringtable-input**
: input files are in NeXTstep/GNUstep .strings syntax

### Output details:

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

**--omit-header**
: don't write header with 'msgid ""' entry

### Informative output:

**-h** , **--help**
: display this help and exit

**-V** , **--version**
: output version information and exit

## Author

Written by Peter Miller.

## Reporting Bugs

Report bugs to <[bug-gnu-gettext@gnu.org](mailto:bug-gnu-gettext@gnu.org)>.

## Copyright

Copyright © 1995-1998, 2000-2007 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **msgcomm** is maintained as a Texinfo manual. If the **info** and **msgcomm** programs are properly installed at your site, the command

**info msgcomm**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWi_Gh3zwIhZvX4-livHcK8ZdjvO3WZwcWArN-ZeCR4HFwVNlbW372aokU7PYTHOJIDQ1S2uVJlDLAiwLdMWRIdc1sMZ7TFKfvIESgFzOvozAUHXgxydUYCk4lOx2U3GnVr6TmfPxjXaLj78T-D4Uq_3V-StZkgeN4NvXSucyagipdEC-mFKBBuMVtbJo2B525EjBz3XpFimEj0fDZfuUviSJs4WDOWiXRBtxJhRqubNweCOclMF0VEJp_i90Qk0A6wBnBhl_TDXLXVOhy7kEXp5Y-SqGxGPpTtlwV508bqTBY6jA9-hv3aC4dvqGi1z-PL-GWPz_SgvXnWIVB9hxc62TdYKZVgV7i0UGnVYw12dKpktw5sZ38Kw0-ImGm7wN84pyUx3Y1Xav7UB6ex8KRmuMcnQdPFFFrjxbfg2UxC6wR1kazmY3dnrNT-gvyuTaTw70l-QyWcPWRgaYYM0qrj08FPW_I4m23ZCd30N7KMIOnUJBQnAGjckAerQuojWmFocHQ7b8JHy3QGqYGqqdEfyf39PRndAGeLL1yrfyubUj5ZqJ5LdOQRkUBicXmERzOISeizqUfVcLYumKeSBYZFF04ryre-vr3MQF_mZvHQRBKqrOgM_XJmxFrOJaS-Q4K8olz1OF8GFEv2wcNSGsI7y9OF0xdZXB-JR8xAALIG1eF5hv_lilS8PkunB5LdrJVOxTPsLcOjaWU6RhLkK1gDHdijWLClRSjBNA7iWSXvLIHWGf4IXnrnIGnVm0uEJ61vf5OXDEoHy60OqSaFE2LgF2HG98bpw5y_2qd8_jXBD_bziwoMwydo-H9FGFiEeJV0PlQCB3Xo9W_tEAgE5OIlV-ONAfxBHY03cXXXywcMPMuYqMOlVApIA2noPyV6P4fEoxVaMYkF904ER6TbTnpfZWClNrq0uCksInCsDdJGNKbLdzz0NTDZ536m35ULyppLwKJA82BVYZxY9zFNou9oe9UULsC80hVjBGHlH9EGBw3f_aTKSUuXxhXEOPCiJxODlCkA5Ku82LBbwl_l1YxWiPPpDzDhdQ0nKNgBJKf2l1ShnBmQQZ5qEkcJZvxjy8CKljOaW-oS6a4M11xw87KvYUS4ImdO9JFw62YtIqOdiizV6F419tB1m9mu224-ZzEGwTIXvjOJPtabXi97_QoDm8Q68ZF_2o1kZgBWEVc7kacNj593o5HKCfxuu9XqTB-MF5hGZF9DsGujCtSSQWJzTrRztCsw1NUNOtRNPN4OGUNfj6JeePfj36j2OLPhfSigWSqCSH_suERnQgsAPYix_nxSu7004sFguw1oIRYPowCQxRJlmLvZ000uMOp0HQgwOSK9uX9VuulExDHFjuiLNZuVzIOezrN_CJVqhZmv7mR6DJaDXxgSmz0XFM42Q-F-s32Cbkyh6CprcQ_yoiefgXVJH3kMfgTsMnlsa23cIMBh9FKGYHYc-tBzP7YQ0LYYdaHx0kM98nSHr8w192GnhnLpjNXz36AtfJh4AthD8i6SyupGDRTUmhG_rSCvGUg4KZRxUrnjCX7FbDPCae1aPvhQP2r6G11NXOwMN8WbxSQukJDq2C0MOnb1nS2bjuZ-ReP1eGQnL-tL6R8SKaji7weDKdsBavvfbSiJuVpYERmH6P7JvaotO--TGNZ0RxMSBDW1RU-C6IvfkkPmcS7qUaz9s2DNq-QqMEmAKwdbcU7ngNfcLk4CAdIVCu-rvUR6J3hYIbpgWmPVuAeW_YZy749LBa1ak8Ob4qyUbYRhG1AyaNpK6lWLyyIJ8QJ-y2clZuHA7A8cnhaf_ZTEbtJlaOlNBzPl4Es9FE6dFgcFiGu4XSy4J_w_TmTpUqLoULcWh1-fQn3YRPx0a0oa_2rbgXFwa7kQFSmcyg5pyCT_m4vx0igPSRNqHLb35Zai1ccvEXITUTAmMVVEEXKd5zvv1Zp6f1ogrja3lRXbcyWXu26LjnHvfJ4lHDEsIsopoRhad9LMxFbf8bhPo6VhxoCZzYDSQwxlOWfJtKhg2FdFHMQwbMwMrSQguUEStf1ZFVylHUwIgP0QGYrB-X-oB6CDWVdPLFRl94e-wMG9PPrM5dL_nEltlyJ_a3l_9Fto42MHjhE48eTHvIzDYc-tbQ_P-ynE-6wNrwI1keufxQu5gGVT4RBU6oKUaS7NG6nsJL_arQqEItyfVMwLAmCPF0cQMqNVVBVbtd5Jh92SzBh9P6FFi_Ptj3txHKNRayx5MBPy8KqdYyb_dyxNckwfxUUJWxKlTFSRutoifzcPujFP5Ixeuku4qI5v7vRZEhCvWrHzjO7bl87eTNu6X_Stx-gDv-2UNqRsp37oFm3YG2QbI1tCr9Yp4_vQKQttP7QmRi5W0H_-lxZwafAPPY4MBE18xOixYN-E7TFTO_iUhsBoTPLKtG9s-OMhpN_GZZXJmoAceT4X6s4q6uxBCIfMFrDilwPqAavX1C5AAzJ3nHlRVvMtjFIEZmDfDtBOztLLJknrpmYr0lk8472pewwqVFnKaCiKqhY-fQvHt7Jyb6FIhoaz-r4Mg-mSWH_sVOgtO4dJxOsDPd8O7G4E5LjHKIXbEM0kd0TNKuH12PehyHJiWEb0HwL73APVqDhyyLKnwmnMrg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTfu5LZKuw46OsNeQ_iZX3uRKdoRRTJt9Ap5u_ISAxkQ7UP-TwEIAoKbwZ_zg5mWhOLka7Nj1hWrb2ChSmRDSk0DYMuEg)