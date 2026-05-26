---
title: lfc-ln(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-ln"
---

# lfc-ln(1) - Linux man page

## Name

lfc-ln - make a symbolic link to a file or a directory in the LFC Name Server

## Synopsis

**lfc-ln -s** *target* [ *linkname* ]

**lfc-ln -s** *target... directory*

## Description

**lfc-ln** makes a symbolic link to a file or a directory in the LFC Name Server.

This requires write permission in *linkname* parent directory.

If *linkname* does not start with **/** , it is prefixed by the content of the **LFC_HOME** environment variable. If *linkname* is not specified, the link is created in the current directory with the same basename as the target. In the second form, it creates in *directory* a link for each target.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_symlink](https://linux.die.net/man/3/lfc_symlink)** (3)***

## Author

**LCG Grid Deployment** Team