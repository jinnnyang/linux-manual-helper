---
title: "scsi_stop(8): stop one/more SCSI disks - Linux man page"
source: "https://linux.die.net/man/8/scsi_stop"
---

# scsi_stop(8) - Linux man page

## Name

scsi_stop - stop (spin down) one or more SCSI disks

## Synopsis

**scsi_stop** [ *--help* ] [ *--verbose* ] [ *--wait* ] *DEVICE* [ *DEVICE* ]*

## Description

This bourne shell script calls the sg_start utility on each given *DEVICE* . The purpose is to spin down (stop) each given *DEVICE* .

## Options

Arguments to long options are mandatory for short options as well.

**-h** , **--help**
: print out the usage message then exit.

**-v** , **--verbose**
: increase level or verbosity.

**-w** , **--wait**
: wait for the spin down (stop) on each given *DEVICE* to complete. The default action is to do each stop in immediate mode.

## Notes

The sg_start utility calls the SCSI START STOP UNIT command and can either start (spin up) or stop (spin down) a SCSI disk depending on the given command line options.

## Exit Status

The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sg_start utility called. See the ***[sg3_utils](https://linux.die.net/man/8/sg3_utils)** (8)* man page.

## Authors

Written by D. Gilbert

## Copyright

Copyright © 2009 Douglas Gilbert  
This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**sg_start (sg3_utils)**