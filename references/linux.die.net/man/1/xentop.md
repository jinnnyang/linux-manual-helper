---
title: xentop(1) - Linux man page
source: "https://linux.die.net/man/1/xentop"
---

# xentop(1) - Linux man page

## Name

**xentop** - displays real-time information about a Xen system

and domains

## Synopsis

**xentop** [ **-h** ] [ **-V** ] [ **-d** SECONDS] [ **-n** ] [ **-r** ] [ **-v** ] [ **-b** ] [ **-i** ITERATIONS]

## Description

**xentop** displays information about the Xen system and domains, in a continually-updating manner. Command-line options and interactive commands can change the detail and format of the information displayed by **xentop** .

## Options

**-h** , **--help**
: display help and exit

**-V** , **--version**
: output version information and exit

**-d** , **--delay** = *SECONDS*
: seconds between updates (default 3)

**-n** , **--networks**
: output network information

**-x** , **--vbds**
: output vbd block device data

**-r** , **--repeat-header**
: repeat table header before each domain

**-v** , **--vcpus**
: output VCPU data

**-b** , **--batch**
: output data in batch mode (to stdout)

**-i** , **--iterations** = *ITERATIONS*
: 
  maximum
  
  number of iterations xentop should produce before ending

## Interactive Commands

All interactive commands are case-insensitive.

**D**
: set delay between updates

**N**
: toggle display of network information

**Q, Esc**
: quit

**R**
: toggle table header before each domain

**S**
: cycle sort order

**V**
: toggle display of VCPU information

**Arrows**
: scroll domain display

## Authors

Written by Judy Fischbach, David Hendricks,

and Josh Triplett

## Reporting Bugs

Report bugs to <[dsteklof@us.ibm.com](mailto:dsteklof@us.ibm.com)>.

## Copyright

Copyright © 2005 International Business Machines Corp  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## Referenced By

**[xm](https://linux.die.net/man/1/xm)** (1)