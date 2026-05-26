---
title: lfc-delcomment(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-delcomment"
---

# lfc-delcomment(1) - Linux man page

## Name

lfc-delcomment - delete the comment associated with a file/directory

## Synopsis

**lfc-delcomment** *path*

## Description

**lfc-delcomment** deletes the comment associated with a file/directory in the LFC name server.

The effective user ID of the process must match the owner of the file or the caller must have ADMIN privilege in the Cupv database.

*path*
: specifies the LFC pathname. If *path* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_delcomment](https://linux.die.net/man/3/lfc_delcomment)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team