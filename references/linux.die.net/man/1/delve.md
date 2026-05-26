---
title: "delve(1): Inspect contents of Xapian database - Linux man page"
source: "https://linux.die.net/man/1/delve"
---

# delve(1) - Linux man page

## Name

delve - Inspect the contents of a Xapian database

## Synopsis

**delve** [ *OPTIONS* ] *DATABASE* ...

## Description

delve - Inspect the contents of a Xapian database

## Options

**-a**
: show all terms in the database

**-r** <recno>
: for term **list** (s)

**-t** <term>
: for posting **list** (s)

**-t** <term> **-r** <recno>
: for position **list** (s)

**-s** , **--stemmer** = *LANG*
: set the stemming language, the default is 'none'

**-1**
: output one list entry per line

**-V**
: output values for each document referred to

**-V** <valueno>
: output value valueno for each document referred to (or each document in the database if no **-r** options)

**-d**
: output document data for each document referred to

**-z**
: for db, count documents with length 0

**-v**
: extra info (wdf and len for postlist; wdf and termfreq for termlist; number of terms for db; termfreq when showing all terms)

**--help**
: display this help and exit

**--version**
: output version information and exit