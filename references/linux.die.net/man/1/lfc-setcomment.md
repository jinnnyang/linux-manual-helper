---
title: lfc-setcomment(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-setcomment"
---

# lfc-setcomment(1) - Linux man page

## Name

lfc-setcomment - add/replace a comment associated with a file/directory

## Synopsis

**lfc-setcomment** *path comment*

## Description

**lfc-setcomment** adds/replaces a comment associated with a file/directory in the LFC name server.

The effective user ID of the process must match the owner of the file or the caller must have ADMIN privilege in the Cupv database.

*path*
: specifies the LFC pathname. If *path* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_setcomment](https://linux.die.net/man/3/lfc_setcomment)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team