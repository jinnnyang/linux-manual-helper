---
title: synce-serial-config(8) - Linux man page
source: "https://linux.die.net/man/8/synce-serial-config"
---

# synce-serial-config(8) - Linux man page

## Name

synce-serial-config - Configure a serial device for use with SynCE.

## Synopsis

**synce-serial-config** *serial-device* [ *local_ip_address:remote_ip_address* ]

## Description

**synce-serial-config** is used to setup a connection using serial cable or infrared.

This configuration must be done with root privileges.

## Options

**serial-device**
: The name of the serial device that is used for the serial connection.

**local_ip_address:remote_ip_address**
: The IP adresses used for the serial connection. See ***[pppd](https://linux.die.net/man/8/pppd)** (8)* for details about this configuration option.

## Author

This manual page was written by David Eriksson <[twogood@users.sourceforge.net](mailto:twogood@users.sourceforge.net)>.

## See Also

***[synce](https://linux.die.net/man/1/synce)** (1) **[pppd](https://linux.die.net/man/8/pppd)** (8) **[synce-serial-start](https://linux.die.net/man/8/synce-serial-start)** (8) **[synce-serial-abort](https://linux.die.net/man/8/synce-serial-abort)** (8)*