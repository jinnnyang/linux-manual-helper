---
title: dpns-mkdir(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-mkdir"
---

# dpns-mkdir(1) - Linux man page

## Name

dpns-mkdir - make DPNS directory in the name server

## Synopsis

**dpns-mkdir** [ **-m** *mode* ] [ **-p** ] *path* ...

## Description

**dpns-mkdir** creates the specified DPNS directories in the name server.

This requires write permission in the parent directory. The owner ID and group ID of the new directories are set to the requestor's real user ID and group ID, respectively.

*path*
: specifies the DPNS pathname. If *path* does not start with **/** , it is prefixed by the content of the **DPNS_HOME** environment variable.

The **dpns-mkdir** command has the following options:

**-m**
: specifies the mode to be used. Default mode is 777.

**-p**
: creates all the non-existing parent directories first. The mode set for the created intermediate directories is the logical difference between 0777 and the user umask but at least 0300.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_chmod](https://linux.die.net/man/3/dpns_chmod)** (3)*** , *****[dpns_mkdir](https://linux.die.net/man/3/dpns_mkdir)** (3)*** , *****[dpns_umask](https://linux.die.net/man/3/dpns_umask)** (3)***

## Author

**LCG Grid Deployment** Team