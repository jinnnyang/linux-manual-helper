---
title: "zabbix_proxy(8): Zabbix proxy daemon - Linux man page"
source: "https://linux.die.net/man/8/zabbix_proxy"
---

# zabbix_proxy(8) - Linux man page

## Name

zabbix_proxy - Zabbix proxy daemon.

## Synopsis

**zabbix_proxy [-hV] [-c *<config-file> **] [-R *<option> **]********

## **Description**

**zabbix_proxy** is a daemon used for remote data collection.

### Options

-c, --config *<config-file>*
: Use the alternate *config-file* instead of the default one. Absolute path should be specified.

-R, --runtime-control *<option>*
: 
  Perform administrative functions according to *option* .
  
  > Runtime control options

config_cache_reload
: Reload configuration cache. Ignored if cache is being currently loaded. Active Zabbix proxy will connect to the Zabbix server and request configuration data. Default configuration file (unless **-c** option is specified) will be used to find PID file and signal will be sent to process, listed in PID file.

-h, --help
: Display this help and exit.

-V, --version
: Output version information and exit.

## Files

*/etc/zabbix_proxy.conf*
: Default location of Zabbix proxy configuration file

## See Also

***[zabbix_agentd](https://linux.die.net/man/8/zabbix_agentd)** (8)* , ***zabbix_get** (8)* , ***zabbix_sender** (8)* , ***[zabbix_server](https://linux.die.net/man/8/zabbix_server)** (8)*

## Author

Alexei Vladishev <[alex@zabbix.com](mailto:alex@zabbix.com)>

## Referenced By

**[zabbix_get](https://linux.die.net/man/1/zabbix_get)** (1), **[zabbix_sender](https://linux.die.net/man/1/zabbix_sender)** (1)