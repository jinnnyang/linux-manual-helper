---
title: sg_read_block_limits(8) - Linux man page
source: "https://linux.die.net/man/8/sg_read_block_limits"
---

# sg_read_block_limits(8) - Linux man page

## Name

sg_read_block limits - sends a SCSI READ BLOCK LIMITS command

## Synopsis

**sg_read_block_limits** [ *--help* ] [ *--hex* ] [ *--raw* ] [ *--verbose* ] [ *--version* ] *DEVICE*

## Description

Send a SCSI READ BLOCK LIMITS command to *DEVICE* and outputs the response. This command is defined for tape (drives) and its description is found in the SSC documents at [http://www.t10.org](http://www.t10.org/) .

## Options

Arguments to long options are mandatory for short options as well.

**-h** , **--help**
: output the usage message then exit.

**-H** , **--hex**
: output response in hex (rather than decode it).

**-r** , **--raw**
: output response in binary to stdout.

**-v** , **--verbose**
: increase the level of verbosity, (i.e. debug output).

**-V** , **--version**
: print the version string and then exit.

## Exit Status

The exit status of sg_read_block_limits is 0 when it is successful. Otherwise see the ***[sg3_utils](https://linux.die.net/man/8/sg3_utils)** (8)* man page.

## Authors

Written by Douglas Gilbert.

## Reporting Bugs

Report bugs to <dgilbert at interlog dot com>.

## Copyright

Copyright © 2009 Douglas Gilbert  
This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**sg3_utils(sg3_utils)**