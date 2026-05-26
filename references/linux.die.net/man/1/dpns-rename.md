---
title: dpns-rename(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-rename"
---

# dpns-rename(1) - Linux man page

## Name

dpns-rename - rename a DPNS file or directory in the name server

## Synopsis

**dpns-rename** *oldpath newpath*

## Description

**dpns-rename** renames a DPNS file or directory in the name server.

This requires write permission in the parent directories.

If *oldpath* or *newpath* does not start with **/** , it is prefixed by the content of the **DPNS_HOME** environment variable.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_rename](https://linux.die.net/man/3/dpns_rename)** (3)***

## Author

**LCG Grid Deployment** Team