---
title: dpns-chgrp(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-chgrp"
---

# dpns-chgrp(1) - Linux man page

## Name

dpns-chgrp - change group ownership of a DPNS directory/file in the name server

## Synopsis

**dpns-chgrp** [ **-h** ] [ **-R** ] *group path* ...

## Description

**dpns-chgrp** sets the group ownership of a DPNS directory/file in the name server to the value of *group* .

To change the group ID, the effective user ID of the process must match the owner ID of the file and the new group must be in the list of groups the caller belong to or the caller must have ADMIN privilege in the Cupv database.

*group*
: is either a valid group name or a valid numeric ID.

*path*
: specifies the DPNS pathname. If *path* does not start with **/** , it is prefixed by the content of the **DPNS_HOME** environment variable.

## Options

The following options are supported:

**-h**
: If *path* is a symbolic link, changes the ownership of the link itself.

**-R**
: Recursive mode.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_chown](https://linux.die.net/man/3/dpns_chown)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team