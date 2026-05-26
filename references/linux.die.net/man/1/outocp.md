---
title: "outocp(1): debug OCP file - Linux man page"
source: "https://linux.die.net/man/1/outocp"
---

# outocp(1) - Linux man page

## Name

outocp - debug an OCP file

## Synopsis

**outocp** *OCPFILE* [.ocp]

## Description

**outocp** is used for debugging Omega Compiled Translation Process (OCP) files. It generates some statistics about the OCP file, and then runs through the states that the file defines.

Omega Translation Processes are rules used to translate one character set to another and to choose between characters with one or more context-sensitive variants. OTPs could also be used to change the case or hyphenation of text.

## Bugs

None known, but report any found to <[omega@ens.fr](mailto:omega@ens.fr)> (mailing list).

## See Also

***ocp2otp** (1)* , ***[otp2ocp](https://linux.die.net/man/1/otp2ocp)** (1)* , ***[omega](https://linux.die.net/man/1/omega)** (1)* .

*Draft Manual for the Omega System* ( *omega-manual.dvi* ).

Web page: <[http://www.gutenberg.eu.org/omega/](http://www.gutenberg.eu.org/omega/)>

## Author

The primary authors of Omega are John Plaice <[plaice@cse.unsw.edu.au](mailto:plaice@cse.unsw.edu.au)> and Yannis Haralambous <[yannis@fluxus-virus.com](mailto:yannis@fluxus-virus.com)>.

This manual page was written by C.M. Connelly <[cmc@debian.org](mailto:cmc@debian.org)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).