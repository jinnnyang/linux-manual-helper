---
title: "msgmerge(1): merge message catalog/template - Linux man page"
source: "https://linux.die.net/man/1/msgmerge"
---

# msgmerge(1) - Linux man page

## Name

msgmerge - merge message catalog and template

## Synopsis

**msgmerge** [ *OPTION* ] *def.po ref.pot*

## Description

Merges two Uniforum style .po files together. The def.po file is an existing PO file with translations which will be taken over to the newly created file as long as they still match; comments will be preserved, but extracted comments and file positions will be discarded. The ref.pot file is the last created PO file with up-to-date source references but old translations, or a PO Template file (generally created by xgettext); any translations or comments in the file will be discarded, however dot comments and file positions will be preserved. Where an exact match cannot be found, fuzzy matching is used to produce better results.

Mandatory arguments to long options are mandatory for short options too.

### Input file location:

def.po
: translations referring to old sources

ref.pot
: references to new sources

**-D** , **--directory** = *DIRECTORY*
: add DIRECTORY to list for input files search

**-C** , **--compendium** = *FILE*
: additional library of message translations, may be specified more than once

### Operation mode:

**-U** , **--update**
: update def.po, do nothing if def.po already up to date

### Output file location:

**-o** , **--output-file** = *FILE*
: write output to specified file

The results are written to standard output if no output file is specified or if it is -.

Output file location in update mode: The result is written back to def.po.

**--backup** = *CONTROL*
: make a backup of def.po

**--suffix** = *SUFFIX*
: override the usual backup suffix

The version control method may be selected via the **--backup** option or through the VERSION_CONTROL environment variable. Here are the values:

none, off
: never make backups (even if **--backup** is given)

numbered, t
: make numbered backups

existing, nil
: numbered if numbered backups exist, simple otherwise

simple, never
: always make simple backups

The backup suffix is '~', unless set with **--suffix** or the SIMPLE_BACKUP_SUFFIX environment variable.

### Operation modifiers:

**-m** , **--multi-domain**
: apply ref.pot to each of the domains in def.po

**-N** , **--no-fuzzy-matching**
: do not use fuzzy matching

**--previous**
: keep previous msgids of translated messages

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

**-v** , **--verbose**
: increase verbosity level

**-q** , **--quiet** , **--silent**
: suppress progress indicators

## Author

Written by Peter Miller.

## Reporting Bugs

Report bugs to <[bug-gnu-gettext@gnu.org](mailto:bug-gnu-gettext@gnu.org)>.

## Copyright

Copyright © 1995-1998, 2000-2007 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **msgmerge** is maintained as a Texinfo manual. If the **info** and **msgmerge** programs are properly installed at your site, the command

**info msgmerge**

should give you access to the complete manual.

## Referenced By

**[po4a-updatepo](https://linux.die.net/man/1/po4a-updatepo)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVUuOpp8p1MIrH2-KUV7l49IMKLA49HuTsz-hiBHa2TalOP24gRwB35XiqiRElg-ctUmvwnOGUvjgddyD7GEfLfDi3ovfsIbX2MM6uq2cAYCsQCjGIPYWdxxGRfXehapSD3__ILIiQnOpdHApI6z7EJBsVPorT5o20hRCRhUF5ln13oJFxV44Y_7ALSmNGKSXcoRqknmfzkR4eyi2_RZ7L-25Sd7zcMstDF052hnDqOY1oo3-P8R9mNRZgkCOjIDBsAyy9Q-jL8lolbRTX0X9hZZ4ieUaR4yLRDqNlSnFFxdebmFxdIyRmMI0xgC6vTBqvbnA-e1uW8c6F_Zy2Ra3WljvqyMY8FwW4o9S_jt5bmGnzip9yime_Nyf5q7vDS8dtWRUsMTvbPNcfqxB4CAZplrp-dGDi2HkqcifD1HuA4dXLE2ae3RDTDFOJW3Hd3km0V0gCBFaxdOsNa9zgeMyItZ6VMrLv2RHRHun_xklF5pyQ2NbHjbBTLj59QH33hilNvYJNmOPtpx7EZYyiWOk87BMhQngPSEJDdYvc9wOj6yU0-4UpIsddeEy-mtjOLV2x3lojFu7B4_-Y2Sf6aVdY-BuwVhVHfNf7mgZ0I-qylyexKSTVyaJRg2SfwogfKCQx8sz7q5u2xxDRHATlODBHPHqYo0pQ4UXIbkQBEOrzqScFUOekm0HLb6VEPTCcm9bpacY4OvBqPcsRQ4POjWM62ls5Ub8q9ONluibT1F7QzU8HZdM0MV4yYi0I1p55yrxaYFg8gqonTYqRhTffx5d8ywOmiEwJ9zbu2FOp2e1uB0srz484KKtrCEBlw_uoLfjjK2k4BMhKGjIQTws9stlupFBojl6wO7v2jJnCJwKfGRDcGc1PeZrlrgAADQ83E45zo_fQ5gRfaYI-i6rHOGveaz-Uo6YOmcWCxYb7wwqxfj7KafP8dAYhV5nIJjrfyO7dMX7coE5Rl7z-adQ8ibeXv-5Ynjoc_3NW7aIDZKgKWjjRO1dC7kXDZcCKumcxVUgxH5fTLGA1oB-ZaTLwL6Ig0w0Ssrbv7Yk806pNU0yd8lkKBSrQjXUjBb8BZUpxkHHWTy80YMwgn5WQjUVlMUf10Prb9RrGBAXCLYc5oOmVEARsJ67Xn5-LXPoWRzHb2-PPLcL4miKsUzHhIJ5QmttAZN4N8uhKclMmtK9pOAKLJD0m67u5WDmPTitabCdddHOQktBAijd84ZFOnxhXqErokp2-w-8oduPUiW089lt4w3Yrpp2Xp0yO_Z3cXOx6uSKAvfMw5Wx2g3BcboP8NzuOX5GvZQfuPBLhDn238c2JMr6WJYzCOlf-vzYyqEaX70hozaybJ_Z3uCvsVxIeOmsX7eMIMALw7GwJpyk9VejMTFbT9aQj3mwhT5ZbhX8sJTVoNEHf8Rzb9t09WL9X24voL3ugASWVRXX4yMmCzjQv2luuVksDqWA3Dtf9HwXfSj7OTlYhgFsQK6IpPhYT70slr2Sq63hSgzHCLqF1UgswNJIRILBYDNdMTz8V97hncQSy4WkqsEeC6qoTXuBSYvI8BuPpLMUK9xkry8L0qSCoRBD9K7DX6nDjlFeBfK2hLtPK77g5DmSzzfvQf3ZIpf0XvXSL2vq-159fAoJagHd6y8X3peDUMGSsit2cMDfPloaZdac5IdlICkpEJkUvK4yz_0l5zRwbTErBUshDhzKn_6GeI4P12S1QZMPqdBKbGUkTSNoT66shRCxwWZ1KfuF2o8Zhme2DvFATiPXa7t0JXCq6zkvg4Zat385E9Ewz-SlCtfNej2aIJro01k8wp-bPfexaWdYu9_oCA0_UeuZmiNBuN7C5waKbq1ZHEW6SeuhbqarS5eiE2CHdgxWOW-0guoRKnaYQtCV1UF8kT56xiddB3Sl0LqwYbybeVLzIBO0IBqXtDZQ8dl6bfjRXrNVaVKEuhqd-oIfA-bgj-4B0VrEL66Uwmn7aiYKOOvDJiRqKdQt-gVa8m9OaCEGlFpfKZOjEWZfm32QY5KWRIiYHMoMJ0r1qzyisdMWjsTGscEmWHJAKpmEo1434cjmOskv2ZLnewVvug10lYy0sDCfyXdaQGgA3PmgXdgGvoCBIxHZgkR_ucRLcyjIFtrmlP1aGdPwRdMkt8v9RbqkYHdDe_UBHMURb-A5aLE6N2DVgReLo4mH1vOjrx8XPNYzsw6JP2zQA0Wt7gfoIkzNeUyfJmd-L05CQATyVXf6TBHSqkV_n8PJszft8b16AEv4puyuvo1Fynze8QaSD_n9ePaZgyBp1HXKR-xzqhmn7o_EUCIK5KpurCg5-PRC-PsUoUmajgejhhBu0hendHbFEf99SKp9V8R78x_dUlxZaZySXQWyYn_2ySPhhTxdebXmdZmP_DaCAj2vznJHOfYhTquAfFd0KdAe5JTQDYTwvY7Tp5myzL1oSYjDsIks_or_JGhtVgI39qtVpTIsoBlpVK-6G0dAw2IRf9QHJRSiWxhl6RwIZTWedIUAV9b9MUxlILNEtiBLaxn2e9a0OR1_gdh-WIrueR2-pQf08Tp2V22JIY59xdgVEuyAcTd7S_s5mz4LNoALatsXKMgwWLukumi1FemF5IOgkQMVepsq_mPxbx0iheFA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQu4CLTxNn3xdUNX3IO_AIdKhEGaWgVD-X1UCb870cwOt4wPo8Q1HxWOWgjLtkXBjnHi9RlVxzROONwGR2ejHFPYNVKjA)