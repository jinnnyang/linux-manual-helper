---
title: "edit-faxcover(1): edit faxcover.ps - Linux man page"
source: "https://linux.die.net/man/1/edit-faxcover"
---

# edit-faxcover(1) - Linux man page

## Name

edit-faxcover - edit faxcover.ps

## Synopsis

**edit-faxcover** [ *options* ]

## Description

*edit-faxcover* Edits the 10 header lines of the P OST S CRIPT ® cover page document.

## Options

**--with-LINEx=string**

: Set variable *LINEx* where x is 1-10 to be the contents of "string". Warning null strings will not blank out existing lines. Use --with-LINE1=" " to blank out line 1 (actually it'll be a single space)

**--with-FAXCOVER=ARG**

: Edit some other faxcover.ps file The faxcover template file can also be specified by setting the FAXCOVER environment variable.

**--help**

print this message.

**--nointeractive**

: do not prompt for input [INTERACTIVE=no]

**--quiet**

do not print messages

**--verbose**

opposite of -quiet

## Diagnostics

Complaints about not being able to locate/write a template file.

## Files

/etc/hylafax/faxcover.ps

default cover page template

## Bugs

null strings will not blank out existing lines.

## Referenced By

**[faxcover](https://linux.die.net/man/1/faxcover)** (1), **[hylafax](https://linux.die.net/man/8/hylafax)** (8)