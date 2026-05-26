---
title: sg_rdac(8) - Linux man page
source: "https://linux.die.net/man/8/sg_rdac"
---

# sg_rdac(8) - Linux man page

## Name

sg_rdac - Display or Modify RDAC Redundant Controller Page

## Synopsis

**sg_rdac** [ *-a* ] [ *-f=LUN* ] [ *-v* ] [ *-V* ] *DEVICE*

## Description

sg_rdac displays or modifies the RDAC controller settings via the Redundant Controller Page (0x2C). When modifying the settings it allows to transfer the ownership of individual drives to the controller the command was received on.

## Options

**-a**
: Transfer all (visible) devices

**-f** = *LUN*
: Transfer the device identified by *LUN* . This command will only work if the controller supports 'Dual Active Mode' (aka active/active mode).

**-v**
: be verbose

**-V**
: print version string then exit

## Exit Status

The exit status of sg_rdac is 0 when it is successful. Otherwise see the ***[sg3_utils](https://linux.die.net/man/8/sg3_utils)** (8)* man page.

## Author

Written by Hannes Reinecke <hare at suse dot com>, based on sg_emc_trespass.

## Reporting Bugs

Report bugs to <dgilbert at interlog dot com>.

## Copyright

Copyright © 2006-2007 Hannes Reinecke, Douglas Gilbert.  
This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.