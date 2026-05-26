---
title: chkfont(6) - Linux man page
source: "https://linux.die.net/man/6/chkfont"
---

# chkfont(6) - Linux man page

## Name

chkfont - checks figlet 2.0 and up font files for format

errors

## Synopsis

**chkfont** [ *fontfile* ]

## Description

This program checks figlet 2.0 and up font files for format errors. It also looks for signs of common problems and gives warnings. chkfont does not modify font files.

## Examples

To use **chkfont** on the "big" font

> **example% chkfont /usr/share/figlet/big.flf**

## Bugs

Doesn't work on compressed font files.

## Authors

chkfont was written by Glenn Chappell <[ggc@uiuc.edu](mailto:ggc@uiuc.edu)>

This manual page was written by Jonathon Abbott for the Debian Project.

## See Also

***[figlet](https://linux.die.net/man/6/figlet)** (6)* , ***[showfigfonts](https://linux.die.net/man/6/showfigfonts)** (6)* , ***[figlist](https://linux.die.net/man/6/figlist)** (6)*