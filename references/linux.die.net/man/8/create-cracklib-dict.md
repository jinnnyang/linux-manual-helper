---
title: create-cracklib-dict(8) - Linux man page
source: "https://linux.die.net/man/8/create-cracklib-dict"
---

# create-cracklib-dict(8) - Linux man page

## Name

create-cracklib-dict - Check passwords using libcrack2

## Synopsis

**create-cracklib-dict wordlist ...**

## Description

**create-cracklib-dict** takes one or more word list files as arguments and converts them into cracklib dictionaries for use by password checking programs. The results are placed in the default compiled-in dictionary location.

If you wish to store the dictionary in a different location, use the cracklib-format and cracklib-packer commands directly.

## See Also

***[cracklib-format](https://linux.die.net/man/8/cracklib-format)** (8)* , ***cracklib-packer** (8)* , ***[cracklib-check](https://linux.die.net/man/8/cracklib-check)** (8)* ,

## Author

This man page was written by Jan Dittberner <[jandd@debian.org](mailto:jandd@debian.org)> for the Debian GNU/Linux System (but may be used by others).