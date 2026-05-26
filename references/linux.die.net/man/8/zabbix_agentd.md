---
title: "zabbix_agentd(8): Zabbix agent daemon - Linux man page"
source: "https://linux.die.net/man/8/zabbix_agentd"
---

# zabbix_agentd(8) - Linux man page

## Name

zabbix_agentd - Zabbix agent daemon.

## Synopsis

**zabbix_agentd [-hpV] [-c *<config-file> **] [-t *<item key> **]********

## **Description**

**zabbix_agentd** is a daemon for monitoring of various server parameters.

### Options

-c, --config *<config-file>*
: Use the alternate *config-file* instead of the default one. Absolute path should be specified.

-p, --print
: Print known items and exit.

-t, --test *<item key>*
: Test single item and exit.

-h, --help
: Display this help and exit.

-V, --version
: Output version information and exit.

## Files

*/etc/zabbix_agentd.conf*
: Default location of Zabbix agent configuration file

## See Also

***zabbix_get** (8)* , ***[zabbix_proxy](https://linux.die.net/man/8/zabbix_proxy)** (8)* , ***zabbix_sender** (8)* , ***[zabbix_server](https://linux.die.net/man/8/zabbix_server)** (8)*

## Author

Alexei Vladishev <[alex@zabbix.com](mailto:alex@zabbix.com)>

## Referenced By

**[zabbix_get](https://linux.die.net/man/1/zabbix_get)** (1), **[zabbix_sender](https://linux.die.net/man/1/zabbix_sender)** (1)