---
title: synce(1) - Linux man page
source: "https://linux.die.net/man/1/synce"
---

# synce(1) - Linux man page

## Name

SynCE - A project for connecting to devices running Windows CE or Pocket PC.

## Description

The following steps are required to get started with SynCE:

(1) Configure connection (as root)

Use ***[synce-serial-config](https://linux.die.net/man/8/synce-serial-config)** (8)* to setup a connection using serial cable or infrared. This configuration must be done with root privileges.

This only needs to be done the first time you run SynCE, or when you want to connect through a different port.

(2) Start the connection daemon (as user)

The ***[dccm](https://linux.die.net/man/1/dccm)** (1)* program handles the SynCE connection. This daemon is run by the user.

(3) Start the connection (as root)

Use ***[synce-serial-start](https://linux.die.net/man/8/synce-serial-start)** (8)* to make your device initiate a connection to dccm.

(4) Run tools that access the device (as user)

See for example ***[pls](https://linux.die.net/man/1/pls)** (1)* and ***[pcp](https://linux.die.net/man/1/pcp)** (1)* .

See [http://synce.sourceforge.net/](http://synce.sourceforge.net/) for more information about the SynCE project.

## Author

This manual page was written by David Eriksson <[twogood@users.sourceforge.net](mailto:twogood@users.sourceforge.net)>.

## See Also

***[dccm](https://linux.die.net/man/1/dccm)** (1) **[synce-serial-config](https://linux.die.net/man/8/synce-serial-config)** (8) **[synce-serial-start](https://linux.die.net/man/8/synce-serial-start)** (8) **[synce-serial-abort](https://linux.die.net/man/8/synce-serial-abort)** (8)*

## Referenced By

**[pmkdir](https://linux.die.net/man/1/pmkdir)** (1), **[pmv](https://linux.die.net/man/1/pmv)** (1), **[prm](https://linux.die.net/man/1/prm)** (1), **[prmdir](https://linux.die.net/man/1/prmdir)** (1), **[prun](https://linux.die.net/man/1/prun)** (1), **[pstatus](https://linux.die.net/man/1/pstatus)** (1), **[rapiconfig](https://linux.die.net/man/1/rapiconfig)** (1), **[synce-install-cab](https://linux.die.net/man/1/synce-install-cab)** (1), **[synce-list-programs](https://linux.die.net/man/1/synce-list-programs)** (1), **[synce-matchmaker](https://linux.die.net/man/1/synce-matchmaker)** (1), **[synce-remove-program](https://linux.die.net/man/1/synce-remove-program)** (1), **[synce-sound](https://linux.die.net/man/1/synce-sound)** (1)