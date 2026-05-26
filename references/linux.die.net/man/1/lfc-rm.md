---
title: lfc-rm(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-rm"
---

# lfc-rm(1) - Linux man page

## Name

lfc-rm - remove LFC files or directories in the name server

## Synopsis

**lfc-rm** [ **-f** ] [ **-i** ] *filename* ...

**lfc-rm** [ **-f** ] [ **-i** ] **-r** *dirname* ...

## Description

**lfc-rm** removes LFC files or directories in the name server. For directories either **-r** or **-R** must be present. For regular files, it calls **lfc_unlink** while for directories, it calls **lfc_rmdir** .

This requires write permission in the parent directory and the file itself. If write permission on an entry is denied, the standard input is a terminal and the **-f** option is not given, the prompt "override write protection" appears and if the response is not **y** , the entry is not deleted. Entries directly under a protected directory are never deleted.

*path*
: specifies the LFC pathname. If *path* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable.

## Options

The following options are supported:

**-f**
: Do not give an error message if the file/directory does not exist.

**-i**
: Request acknowledge before removing each individual entry.

**-R**
: Recursive mode (equivalent to **-r** ).

**-r**
: Recursive mode.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_rmdir](https://linux.die.net/man/3/lfc_rmdir)** (3)*** , *****[lfc_unlink](https://linux.die.net/man/3/lfc_unlink)** (3)***

## Author

**LCG Grid Deployment** Team