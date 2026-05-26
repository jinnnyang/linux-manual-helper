---
title: lfc-chmod(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-chmod"
---

# lfc-chmod(1) - Linux man page

## Name

lfc-chmod - change access mode of a LFC directory/file in the name server

## Synopsis

**lfc-chmod** *absolute_mode path* ...

## Description

**lfc-chmod** sets the access mode of LFC directory/ **file** (s) in the name server to the octal value in *absolute_mode* . Symbolic mode changes are not supported yet.

The effective user ID of the process must match the owner of the file or the caller must have ADMIN privilege in the Cupv database.

*path*
: specifies the LFC pathname. If *path* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chmod](https://linux.die.net/man/3/lfc_chmod)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team