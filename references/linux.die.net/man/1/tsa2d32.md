---
title: "tsa2d32(1): gcin's Tsin tools - Linux man page"
source: "https://linux.die.net/man/1/tsa2d32"
---

# tsa2d32(1) - Linux man page

## Name

tsa2d32, tsd2a32, tsd2a - gcin's Tsin tools

## Synopsis

**tsa2d32**  
**tsd2a32 [** -nousecount]  
**tsd2a [** -nousecount]

## Description

**tsa2d32** is a tool to import Tsin input method phrase database.

**tsd2a32** is a tool to export Tsin input method phrase database.

**tsd2a** is an old tool only for back-compatibility.

## Options

**-nousecount**
: Do not record usecount when exporting phrase database of Tsin input method.

## Environment Variables

GCIN_NO_RELOAD
: Tell gcin server do not reload data after execution of tsa2d32.

## See Also

***[gcin](https://linux.die.net/man/1/gcin)** (1)* , **tslearn.**

## Author

tsa2d32, tsd2a32, and tsd2a were written by Edward Der-Hua Liu <[cp76@csie.nctu.edu.tw](mailto:cp76@csie.nctu.edu.tw)>.

## Referenced By

**[tslearn](https://linux.die.net/man/1/tslearn)** (1)