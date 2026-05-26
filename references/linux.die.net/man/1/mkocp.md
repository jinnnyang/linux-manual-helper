---
title: "mkocp(1): frontend to otp2ocp - Linux man page"
source: "https://linux.die.net/man/1/mkocp"
---

# mkocp(1) - Linux man page

## Name

mkocp - frontend to ***[otp2ocp](https://linux.die.net/man/1/otp2ocp)** (1)*

## Synopsis

**mkocp** *OTPFILE*

## Description

**mkocp** is used to create or recreate Omega Compiled Process files (binary) from Omega Translation Process (text) files.

Omega Translation Processes are used to translate one character set to another and to choose between characters with one or more context-sensitive variants. OTPs could also be used to change the case or hyphenation of text.

OTPs are defined in text files, and compiled into binary code (OCPs) using **mkocp** (this script) or directly with ***[otp2ocp](https://linux.die.net/man/1/otp2ocp)** (1)* .

## Files

*OTPFILE*
: An Omega Typesetting Process filter file.

## See Also

***[omega](https://linux.die.net/man/1/omega)** (1)* , ***[otp2ocp](https://linux.die.net/man/1/otp2ocp)** (1)* .

*Draft Manual for the Omega System* ( *omega-manual.dvi* ).

Web page: <[http://www.gutenberg.eu.org/omega/](http://www.gutenberg.eu.org/omega/)>

## Bugs

None known, but report any bugs found to <[omega@ens.fr](mailto:omega@ens.fr)> (mailing list).

## Author

**mkocp** is part of Omega. The primary authors of Omega are John Plaice <[plaice@cse.unsw.edu.au](mailto:plaice@cse.unsw.edu.au)> and Yannis Haralambous <[yannis@fluxus-virus.com](mailto:yannis@fluxus-virus.com)>.

This manual page was written by C.M. Connelly <[cmc@debian.org](mailto:cmc@debian.org)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).