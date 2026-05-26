---
title: wishwn(1) - Linux man page
source: "https://linux.die.net/man/1/wishwn"
---

# wishwn(1) - Linux man page

## Name

wishwn - default version of the Tcl_AppInit procedure for ***[wnb](https://linux.die.net/man/1/wnb)** (1)*

## Synopsis

it is intended to be run from wnb (see wnb.1)

## Description

Provides a default version of the Tcl_AppInit procedure for use in wish and similar Tk-based applications.

Acts as a gateway between Tcl and the Wordnet C library. It contains stubs for all the commands added to the default Tcl and Tk set for this Wordnet application, as well as the routine that initializes them.

## See Also

***[wn](https://linux.die.net/man/1/wn)** (1)* , ***[wnb](https://linux.die.net/man/1/wnb)** (1)* .

## Author

**wishwn** was written by the authors of wordnet 1.6.

This manual page was created by Andreas Tille <[tille@debian.org](mailto:tille@debian.org)> for the Debian GNU/Linux system. Feel free to improve this!