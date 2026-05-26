---
title: bcfg2-build-reports(8) - Linux man page
source: "https://linux.die.net/man/8/bcfg2-build-reports"
---

# bcfg2-build-reports(8) - Linux man page

## Name

bcfg2-build-reports - Generate state reports for Bcfg2 clients

## Synopsis

**bcfg2-build-reports** *[-A]* [-c] [-s] [-N]

## Description

**bcfg2-build-reports** Build all client state reports. See the Bcfg2 manual for report setup information.

## Options

**-A**

> Displays all data.

**-c <configuration file>**

> Specify an alternate report configuration path. The default is repo/etc/reports-configuration.xml.

**-h**

> Produce a help message.

**-s <statistics Path>**

> Use an alternative path for the statistics file. The default is repo/etc/statistics.xml

**-N**

> No pinging.

## See Also

*****bcfg** (1)*** **,** *****[bcfg2-server](https://linux.die.net/man/8/bcfg2-server)** (8)***

## Bugs

None currently known