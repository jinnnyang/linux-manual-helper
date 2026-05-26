---
title: blkrawverify(1) - Linux man page
source: "https://linux.die.net/man/1/blkrawverify"
---

# blkrawverify(1) - Linux man page

## Name

blkrawverify - verifies an output file produced by blkparse

## Synopsis

**blkrawverify < *dev* > [< *dev* >...]**

## Description

The *blkrawverify* utility can be used to verify data retrieved via *blktrace* . It will check for valid event formats, forward progressing sequence numbers and time stamps, also does reasonable checks for other potential issues within individual events.

Errors found will be tracked in < *dev* >.verify.out.

## Authors

*blkparse* was written by Jens Axboe, Alan D. Brunelle and Nathan Scott. This man page was created from the *blktrace* documentation by Bas Zoetekouw.

## Reporting Bugs

Report bugs to <[linux-btrace@vger.kernel.org](mailto:linux-btrace@vger.kernel.org)>

## Copyright

Copyright © 2006 Jens Axboe, Alan D. Brunelle and Nathan Scott.  
This is free software. You may redistribute copies of it under the terms of the GNU General Public License <[http://www.gnu.org/licenses/gpl.html](http://www.gnu.org/licenses/gpl.html)>. There is NO WARRANTY, to the extent permitted by law.  
This manual page was created for Debian by Bas Zoetekouw. It was derived from the documentation provided by the authors and it may be used, distributed and modified under the terms of the GNU General Public License, version 2.  
On Debian systems, the text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.

## See Also

*btrace (8)* , *blktrace (8)* , *blkparse (1)* , *verify_blkparse (1)* , *btt (1)*