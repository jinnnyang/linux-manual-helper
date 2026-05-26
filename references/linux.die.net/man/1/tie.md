---
title: "tie(1): merge/apply WEB change files - Linux man page"
source: "https://linux.die.net/man/1/tie"
---

# tie(1) - Linux man page

## Name

tie - merge or apply WEB change files

## Synopsis

**tie -c|-m** *outputfile* masterfile changefile...

## Description

The *tie* program is used to process multiple change files used with the WEB system for literate programming. The WEB programs allow to apply patches to a source file (the *masterfile* ) by means of a number of change files (often only a single change file is allowed). *Tie* can be used to either merge up to nine change files into a single one or to apply the changes to the *masterfile* in order to create a new one. Output of either the new change file or the patched master file goes into *outputfile.*

### Options

**-c**
: Create a single change file from the given *changefiles.*

**-m**
: Create a new master file by applying the given *changefiles.*

## See Also

***web** (1)* , ***cweb** (1l)* .

## Author

Klaus Guntermann, TH Darmstadt, Institut f. Theoretische Informatik. Man page by Joachim Schnitter, TH Darmstadt, Phys. Chemie I.

## Referenced By

**[ctie](https://linux.die.net/man/1/ctie)** (1)