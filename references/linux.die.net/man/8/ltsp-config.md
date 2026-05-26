---
title: ltsp-config(8) - Linux man page
source: "https://linux.die.net/man/8/ltsp-config"
---

# ltsp-config(8) - Linux man page

## Name

ltsp-config - Configure certain parts of an LTSP server

## Synopsis

**ltsp-config** TOOL [OPTION]

## Description

**ltsp-config** generates or updates configuration files for certain parts of an LTSP server, like lts.conf, the DHCP server, nbd-server etc.

## Options

**dnsmasq**
: Configure dnsmasq.

**--no-proxy-dhcp**
: Don't enable proxyDHCP mode for detected subnets.

**isc-dhcp-server**
: Configure isc-dhcp-server.

**lts.conf**
: Create a sample lts.conf.

**nbd-server**
: Configure nbd-server.

### Generic options for most tools:

**-d --directory**
: A directory to search for configuration templates, in addition to "/usr/share/doc/ltsp-server/examples".

**-h --help**
: The application help page.

**-l --language**
: Preferred language for configuration files.

**-o --overwrite**
: Overwrite existing configuration files.

## See Also

***[dnsmasq](https://linux.die.net/man/8/dnsmasq)** (8)* , ***[dhcpd.conf](https://linux.die.net/man/5/dhcpd.conf)** (5)* , ***[lts.conf](https://linux.die.net/man/5/lts.conf)** (5)* , ***nbd-server** (5)*

## Availability

**ltsp-config** is part of **ltsp** package and the latest versions are available in source form from [https://launchpad.net/ltsp](https://launchpad.net/ltsp).

## Man Page Author

Copyright 2012 Alkis Georgopoulos <[alkisg@gmail.com](mailto:alkisg@gmail.com)>, distributed under the terms of the GNU General Public License version 2 or any later version.