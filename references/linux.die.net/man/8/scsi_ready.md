---
title: scsi_ready(8) - Linux man page
source: "https://linux.die.net/man/8/scsi_ready"
---

# scsi_ready(8) - Linux man page

## Name

scsi_ready - do SCSI TEST UNIT READY on devices

## Synopsis

**scsi_ready** [ *--brief* ] [ *--help* ] [ *--verbose* ] *DEVICE* [ *DEVICE* ]*

## Description

This bourne shell script calls the sg_turs utility on each given *DEVICE* . This will send a SCSI TEST UNIT READY command to each *DEVICE* . Disks, tape drives and DVD/BD players amongst others may respond to this SCSI command.

## Options

Arguments to long options are mandatory for short options as well.

**-b** , **--brief**
: for each *DEVICE* given output a line containing either ' ready' or ' device not ready'. If *DEVICE* is not found or there is another serious error then an error message will appear instead.

**-h** , **--help**
: print out the usage message then exit.

**-v** , **--verbose**
: increase level or verbosity.

## Exit Status

The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sg_turs utility called. See the ***[sg3_utils](https://linux.die.net/man/8/sg3_utils)** (8)* man page.

## Authors

Written by D. Gilbert

## Copyright

Copyright © 2009 Douglas Gilbert  
This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**sg_turs (sg3_utils)**