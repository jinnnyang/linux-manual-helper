---
title: portrelease(1) - Linux man page
source: "https://linux.die.net/man/1/portrelease"
---

# portrelease(1) - Linux man page

## Name

portrelease - release previously-reserved ports

## Synopsis

**portrelease** [ *SVC* ]

## Description

The **portrelease** program instructs the **portreserve** daemon to release the port associated with the given service configuration file.

It is intended that **portrelease** is run by the initscript of the service wanting the port. For example, the cups initscript might run **portrelease cups** .

## Exit Code

An exit code of zero means that a best effort attempt has been made to instruct the daemon to release the port. Non-zero exit codes mean that the daemon is running but couldn't be contacted.

## See Also

**[portreserve](https://linux.die.net/man/1/portreserve)** (1)

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.