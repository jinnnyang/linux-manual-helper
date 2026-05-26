---
title: "msggrep(1): pattern matching on message catalog - Linux man page"
source: "https://linux.die.net/man/1/msggrep"
---

# msggrep(1) - Linux man page

## Name

msggrep - pattern matching on message catalog

## Synopsis

**msggrep** [ *OPTION* ] [ *INPUTFILE* ]

## Description

Extracts all messages of a translation catalog that match a given pattern or belong to some given source files.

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

[-N SOURCEFILE]... [-M DOMAINNAME]...
: [-J MSGCTXT-PATTERN] [-K MSGID-PATTERN] [-T MSGSTR-PATTERN] [-C COMMENT-PATTERN] [-X EXTRACTED-COMMENT-PATTERN]

A message is selected if it comes from one of the specified source files, or if it comes from one of the specified domains, or if **-J** is given and its context (msgctxt) matches MSGCTXT-PATTERN, or if **-K** is given and its key (msgid or msgid_plural) matches MSGID-PATTERN, or if **-T** is given and its translation (msgstr) matches MSGSTR-PATTERN, or if **-C** is given and the translator's comment matches COMMENT-PATTERN, or if **-X** is given and the extracted comment matches EXTRACTED-COMMENT-PATTERN.

When more than one selection criterion is specified, the set of selected messages is the union of the selected messages of each criterion.

MSGCTXT-PATTERN or MSGID-PATTERN or MSGSTR-PATTERN or COMMENT-PATTERN or EXTRACTED-COMMENT-PATTERN syntax:

[-E | **-F]** [-e PATTERN | **-f** FILE]...

PATTERNs are basic regular expressions by default, or extended regular expressions if **-E** is given, or fixed strings if **-F** is given.

**-N** , **--location** = *SOURCEFILE*
: select messages extracted from SOURCEFILE

**-M** , **--domain** = *DOMAINNAME*
: select messages belonging to domain DOMAINNAME

**-J** , **--msgctxt**
: start of patterns for the msgctxt

**-K** , **--msgid**
: start of patterns for the msgid

**-T** , **--msgstr**
: start of patterns for the msgstr

**-C** , **--comment**
: start of patterns for the translator's comment

**-X** , **--extracted-comment**
: start of patterns for the extracted comment

**-E** , **--extended-regexp**
: PATTERN is an extended regular expression

**-F** , **--fixed-strings**
: PATTERN is a set of newline-separated strings

**-e** , **--regexp** = *PATTERN*
: use PATTERN as a regular expression

**-f** , **--file** = *FILE*
: obtain PATTERN from FILE

**-i** , **--ignore-case**
: ignore case distinctions

**-v** , **--invert-match**
: output only the messages that do not match any selection criterion

### Input file syntax:

**-P** , **--properties-input**
: input file is in Java .properties syntax

**--stringtable-input**
: input file is in NeXTstep/GNUstep .strings syntax

### Output details:

**--no-escape**
: do not use C escapes in output (default)

**--escape**
: use C escapes in output, no extended chars

**--force-po**
: write PO file even if empty

**--indent**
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

**--sort-output**
: generate sorted output

**--sort-by-file**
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

The full documentation for **msggrep** is maintained as a Texinfo manual. If the **info** and **msggrep** programs are properly installed at your site, the command

**info msggrep**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWUGuOlDZy9g9D0KVjYkl-6OF6BFo5VpJ6D9yPF8xTAE8NwHw0iG9Ln9yfVnDDg2zws5JyrFvM8FioOy0wFUd6VYdEpoAHridCF9ifoxV1-z49DZXmbqnxQBjHbauXFtFmtx_x-n6ifziVJjOCpG7C2hPsj4khawqQuMc7PSNVl_w0utCT75BcYsYhZcaVh3jacdYDsOxbSVqzkmcon7oXzB3i6_KN3u8HBA9sZcU3yevcSG77NeqaHPoNIREu6B79PefJl3tUp-8lRywkppJUtD6WjsVulKZiXiKMYQ28JnxBnbJFGKeCaV_lOAfc1e6DIHs6owzOeWcfDUBQq2hgAhbL3812Ij_bQLT5PqzxTsV2Xf0Le4gSm_C7YrMUMIFR4cdIfTs6XFjjFDYgHKS53oJ10R28FDOk_TQOzh3skj9b3QFf9OHpFX1nfzILGH2eDwFw1hhoi5aYDbW4JaIvk9RQ-0qWrGMhf3_C9dy736kBMxkok1xbFrDWvmgVZOPDx7Lj_vtdZVoNcFshIyXcUXZ6TajzOR2wkyH7Q2_tSqia8Xw_0-tYOIi1tFGpDHA52OWhqVm61Dl6wvrt55OK8gP3M_t81-YgNtG5dwbbKV9hzpsyUNJZbYF7jAjogFq0XxeFuX3gnO4uxAHe-b1Tnc2U-nvHVZSQaK0DDVgRscEF_V1xvtWr8wy7SFioZL7Xfc0FiXJcwul8l-O0Ru4jV9GxQa94d8_TbZFQMZPfLDAZcJZGch33OOnJS0_Emzy0FpPSx5u9Q_RM92PzuYTaA-Lb-dUb5p-CEnDqG09Mn43QjJDS_MkQM6BvocJolQozeFhERIulyfZAIGWvnLmA6vxIILYsROUu5Kv45Hz5cGdgLwQjwsBj-ljZyij7AAc4kWepQSnp61-pC1KMiGDbFZgYbnqzlPdlszeuIsnSid_qoBcHFTy9phdAhUe3-JlDPzf3dKM5VZuj1m9aPRHbTovldSY0taLEyDZvdW_NPvAFukUGQow21oJ4_cDFmzARhjHzmrxI2K7xAuu4HrpXn4JDMLAg3T27jB4UAMGRqE0nvodZwNp_PIHC4GK2twsLzFfLa9gLok2PT0I7rKzWNIp2weuN-S8WL3wIfSDqWTUeSVV60zykCy50SO0I8pDYlV93SoGLcMEyC22j5_4gzV2g9sQJG2u7gCGZnTFG1-CofULWv30wGL-bkarcChHE8elguki84umYJVYuXhc4FEHsppusdzyhoZR21Zw0FnPj3Zr6J3PtsmOjsqpQEkGaWDP39Cj12rc73VkNgUTPJvPblHELYcAdxZeruSpokMsI7rvvzlZa5TbzfG3zG4rsHvqFxLJG9y8ItdVO4QVRRuudo-NtXlhm6rTOBxfe-U0RcWrSPA2Wd4JKD-XZGKveOOHNq2c3IpDJrSH5gk_dzRWijoHuKrdshnHVUTwZuVuNl5z1cxs6TR9EWZAsSdIVQMe5F1Gi0mtcs8jfqbzan67tCLB4LT_fz_9gvyI43DrMa0E_BFbXcW-mCCWn3gmOyboKCrwqv21MVu1bw17fWKHDeDri1JjOx2UjiXZaqt1U5N20t73c2B4Nmz91uB2mv_-E92Xq9VOnnfTUkkapJk-hVGIeoItomfPZy7gEyfdY4QheKKZ7JVzbBwEHqhMMAJ8mH0GoxehahAdjNVBuzMojPB21HTD6gdvxuXGlEe6mQRU2fe5QlGDZLFhI1venxr_DVxXRxk3Ulba02wc5LTC2RH3JEGqqGD5GbzanuiISKDLbT2zKL8xL2yGnGoRSP6cxyvvMFAZPrvQLWZzOzr7nDaeALXZCRQP8Od6jKbnEAeOObSS4da7cGrCytYDXRtTh3RcRvzLMcacQbNTuuvA9W0SI_rKzYqB9vti93-wGeYwXe23uHhIJXA6c1FmZnglScCgt0Bcx2vndZ9Lz0Ivmdhku2OH89frlv7QkDkK6gnrGlOkb3KZTUhLnHdp3szByfXGr1tSaJ6rkqgcfNtHeHeAz3ii69BYBA3U6i93dcbdu1JvgXVpS5WIGlvvddecZbghi2M-xIFqG6o69ASV2VqqasuhsjS4JbYwjmjAWvNWRnRObAiXrrXRgLU6CHiAxAqfyNq7Y-zF7zgbaXQTH41dccLjuv2wyrBT4ZohkjZTgR-xUHD67niTs1a2VHjOJjsYWLoTENJgvZ4TKnW5wD2i_bEndJH29CdfV8PypjW-2tk7I5ynpDVoXVGtrw8ENPku0KYzPPwqFFPeuo24pbrMQFowzE93nAANsvfvyxUArHbwIjhoA9RUMpZHRfm9BVKJiw0TG1xh4btF4682SRXL168AsuHvx76shCIQ0X1_3kHXMAxSTVKl_kbP9rQ1dsZ3te1KrzfDBNuNLOqsn2p7BrmgzkPkw0BK5GFQDtUzpUVvTMLHOvJckZ1Hi1yCapcv6RGtUdVEq7fVOToXv9eTMm1ff5ZjTXtqMiPVe_w08IG-bl0Z1DyRfe9_1lLLmR_oTUyZbU7VXAHB2jNQXixG8LfP1LQJ7lTcrsSMemGohCIb61_qFQaGYkcvRjnMM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRHuklPDKRQq0BV0GqhaVlH8pNfCGcqJDVABGDRf8zAD4JV6Md2N6xOtxzElkQn30nYs7zoV09umCzPQYUx21qE9LO5Cw)