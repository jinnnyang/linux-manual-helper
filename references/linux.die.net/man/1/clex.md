---
title: "clex(1): file manager - Linux man page"
source: "https://linux.die.net/man/1/clex"
---

# clex(1) - Linux man page

## Name

clex - file manager

## Synopsis

**clex** [ *option* ]

## Description

CLEX is an interactive full-screen file manager. Refer to the on-line help for more information about usage.

## Options

**--log** *logfile*
: Append log information to the *logfile* .

**--version**
: Display program version and some basic information and exit.

**--help**
: Display help and exit.

## Environment

CLEX makes use of the following environment variables:

*SHELL*
: Determines the program to execute the commands. If not set, the shell from the user database is used instead.

*HOME*
: User's home directory. If not set, the directory from the user database is used instead.

## Files

*~/.clex/config*
: configuration file

*~/.clex/bookmarks*
: bookmarks file

*~/.clex/options*
: options file

## See Also

***[cfg-clex](https://linux.die.net/man/1/cfg-clex)** (1)*

## Author

Copyright © 2001-2009 Vlado Potisk <[vlado_potisk@clex.sk](mailto:vlado_potisk@clex.sk)>

## Notes

CLEX web page: ***[http://www.clex.sk](http://www.clex.sk/)***