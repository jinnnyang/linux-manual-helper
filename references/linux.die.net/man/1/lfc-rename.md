---
title: lfc-rename(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-rename"
---

# lfc-rename(1) - Linux man page

## Name

lfc-rename - rename a LFC file or directory in the name server

## Synopsis

**lfc-rename** *oldpath newpath*

## Description

**lfc-rename** renames a LFC file or directory in the name server.

This requires write permission in the parent directories.

If *oldpath* or *newpath* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_rename](https://linux.die.net/man/3/lfc_rename)** (3)***

## Author

**LCG Grid Deployment** Team