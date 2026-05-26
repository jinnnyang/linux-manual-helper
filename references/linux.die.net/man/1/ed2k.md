---
title: "ed2k(1): aMule ED2k link parser - Linux man page"
source: "https://linux.die.net/man/1/ed2k"
---

# ed2k(1) - Linux man page

## Name

ed2k - aMule ED2k link parser

## Synopsis

**ed2k** *<ED2k_link>*

**ed2k** [ **--help** ] [ **--config-dir,** -c **]** [ **--emulecollection,** -e **]** [ **--version** ]

## Description

aMule ED2k link parser v1.4.1. Sends the given *<ED2k_link>* to aMule, i.e. writes it to the file ~/.aMule/ED2KLinks, which will be checked by aMule every second for links. **ed2k** accepts file, server and serverlist links.

### Usage:

**--help**
: Prints a short usage description.

**-c** , **--config-dir** = *<dir>*
: Specifies the aMule configuration directory. This must be writeable by the user running **ed2k** .

**-e** , **--emulecollection *<file>***
: Loads all links of the emulecollection passed as parameter.

**--version**
: Displays the current version number.

## Files

~/.aMule/ED2KLinks

## Reporting Bugs

Please report bugs either on our forum ([http://forum.amule.org/](http://forum.amule.org/)), or in our bugtracker ([http://bugs.amule.org/](http://bugs.amule.org/)). Please do not report bugs in e-mail, neither to our mailing list nor directly to any team member.

## Copyright

aMule and all of its related utilities are distributed under the GNU General Public License.

## See Also

***[amule](https://linux.die.net/man/1/amule)** (1)*

## Referenced By

**[alcc](https://linux.die.net/man/1/alcc)** (1), **[amuled](https://linux.die.net/man/1/amuled)** (1)