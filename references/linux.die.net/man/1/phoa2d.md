---
title: "phoa2d(1): gcin's Bopomofo tools - Linux man page"
source: "https://linux.die.net/man/1/phoa2d"
---

# phoa2d(1) - Linux man page

## Name

phoa2d, phod2a - gcin's Bopomofo tools

## Synopsis

**phoa2d**  
**phod2a**

## Description

**phoa2d** converts $HOME/.gcin/pho.tab.src to $HOME/.gcin/pho.tab, which is used by Bopomofo and Tsin input methods.

**phod2a** converts $HOME/.gcin/pho.tab to $HOME/.gcin/pho.tab.src, which may be edited by users.

## Environment Variables

GCIN_NO_RELOAD
: Tell gcin server do not reload data after execution of phoa2d.

## See Also

***[gcin](https://linux.die.net/man/1/gcin)** (1)* .

## Author

phoa2d and phod2a were written by Edward Der-Hua Liu <[cp76@csie.nctu.edu.tw](mailto:cp76@csie.nctu.edu.tw)>.