---
title: "dselect.cfg(5): dselect config file - Linux man page"
source: "https://linux.die.net/man/5/dselect.cfg"
---

# dselect.cfg(5) - Linux man page

## Name

dselect.cfg - dselect configuration file

## Description

This file contains default options for dselect. Each line contains a single option which is exactly the same as a normal commandline option for dselect except for the leading dashes which are not used here. Quotes surrounding option values are stripped. Comments are allowed by starting a line with a hash sign (" **#** ").

## Files

*/etc/dpkg/dselect.cfg.d/[0-9a-zA-Z_-]**  
*/etc/dpkg/dselect.cfg*  
*~/.dselect.cfg*

## Author

See */usr/share/doc/dpkg/THANKS* for the list of people who have contributed to **dselect** .

## See Also

***[dselect](https://linux.die.net/man/1/dselect)** (1)* .