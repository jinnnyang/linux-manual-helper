---
title: jpilot-dump(1) - Linux man page
source: "https://linux.die.net/man/1/jpilot-dump"
---

# jpilot-dump(1) - Linux man page

## Name

jpilot-dump - A command line tool for dumping jpilot databases device.

## Synopsis

**jpilot-dump** [ options ]

## Description

Dump jpilot databases.

## Options

**+B +M +A +T**
: format like date +format (use -? for more info).

**-?**
: give possible format strings

**-v**
: displays version and exits.

**-h**
: displays help and exits.

**-B**
: dump dateBook.

**-N** *YYYY/MM/DD*
: dump apps on YYYY/MM/DD in dateBook.

**-N**
: dump apps on today in dateBook.

**-M**
: dump Memos.

**-A**
: dump Address book.

**-T**
: dump Todo list as CSV.

## Bugs

See /usr/share/doc/jpilot/BUGS

## See Also

***[jpilot](https://linux.die.net/man/1/jpilot)** (1)*

## Author

September 2001 jpilot-dump 0.98-1 Copyright © [hvrietsc@yahoo.com](mailto:hvrietsc@yahoo.com).

Manpage by Pablo Averbuj <[pablo@debian.org](mailto:pablo@debian.org)>, updated Ludovic Rousseau <[rousseau@debian.org](mailto:rousseau@debian.org)>