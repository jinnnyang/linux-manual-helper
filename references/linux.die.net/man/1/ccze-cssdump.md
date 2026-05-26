---
title: ccze-cssdump(1) - Linux man page
source: "https://linux.die.net/man/1/ccze-cssdump"
---

# ccze-cssdump(1) - Linux man page

## Name

ccze-cssdump - Dump CCZE color setup into CSS format

## Synopsis

**ccze-cssdump** [ *options* ]

## Description

This manual page documents briefly the **ccze-cssdump** utility, which is a simple tool to dump the color setup of CCZE into Cascading Style Sheet format, to be used later by **ccze -h -o cssfile** .

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-F, --rcfile *rcfile***
: Read *rcfile* as a configuration file upon startup.

**-l, --load**
: Load the default configuration files upon startup.

**--help**
: Show summary of options and exit.

**-V, --version**
: Show version of program.

## Files

*/etc/colorizerc* , *$HOME/.colorizerc*
: 
  > These files are the default configuration files for **colorize** , and are parsed by **ccze** for the sake of full compatibility.

*/etc/cczerc* , *$HOME/.cczerc*

> This two are the main configuration files, in which one can change the colors used by the program to his liking. See the comments in the beginning of */etc/cczerc* for a description on the files' structure.

## See Also

***[ccze](https://linux.die.net/man/1/ccze)** (1)*

## Author

ccze was written by Gergely Nagy <[algernon@bonehunter.rulez.org](mailto:algernon@bonehunter.rulez.org)>, based on colorize by Istvan Karaszi <[colorize@spam.raszi.hu](mailto:colorize@spam.raszi.hu)>.