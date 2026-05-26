---
title: "lfc-mkdir(1): make LFC directory in name server - Linux man page"
source: "https://linux.die.net/man/1/lfc-mkdir"
---

# lfc-mkdir(1) - Linux man page

## Name

lfc-mkdir - make LFC directory in the name server

## Synopsis

**lfc-mkdir** [ **-m** *mode* ] [ **-p** ] *path* ...

## Description

**lfc-mkdir** creates the specified LFC directories in the name server.

This requires write permission in the parent directory. The owner ID and group ID of the new directories are set to the requestor's real user ID and group ID, respectively.

*path*
: specifies the LFC pathname. If *path* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable.

The **lfc-mkdir** command has the following options:

**-m**
: specifies the mode to be used. Default mode is 777.

**-p**
: creates all the non-existing parent directories first. The mode set for the created intermediate directories is the logical difference between 0777 and the user umask but at least 0300.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chmod](https://linux.die.net/man/3/lfc_chmod)** (3)*** , *****[lfc_mkdir](https://linux.die.net/man/3/lfc_mkdir)** (3)*** , *****[lfc_umask](https://linux.die.net/man/3/lfc_umask)** (3)***

## Author

**LCG Grid Deployment** Team