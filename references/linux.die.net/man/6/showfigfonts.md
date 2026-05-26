---
title: showfigfonts(6) - Linux man page
source: "https://linux.die.net/man/6/showfigfonts"
---

# showfigfonts(6) - Linux man page

## Name

showfigfonts - prints a list of available figlet fonts

## Synopsis

**showfigfonts** [ **-d** *directory* ] [ *word* ]

## Description

Prints a list of available figlet fonts, along with a sample of each font. If directory is given, lists fonts in that directory; otherwise uses the default font directory. If word is given, prints that word in each font; otherwise prints the font name.

## Examples

To use **showfigfonts** with its default settings, simply type

> **example% showfigfonts**

To print all the fonts in /usr/share/fonts/figlet

> **example% showfigfonts -d /usr/share/fonts/figlet**

To print the word foo using all available fonts

> **example% showfigfonts foo**

## Authors

showfigfonts was written by Glenn Chappell <[ggc@uiuc.edu](mailto:ggc@uiuc.edu)>

This manual page was written by Jonathon Abbott for the Debian Project.

## See Also

***[figlet](https://linux.die.net/man/6/figlet)** (6)* , ***[chkfont](https://linux.die.net/man/6/chkfont)** (6)* , ***[figlist](https://linux.die.net/man/6/figlist)** (6)*