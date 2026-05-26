---
title: dahdi_cfg(8) - Linux man page
source: "https://linux.die.net/man/8/dahdi_cfg"
---

# dahdi_cfg(8) - Linux man page

## Name

dahdi_cfg - configures DAHDI kernel modules from /etc/dahdi/system.conf

## Synopsis

**dahdi_cfg [-c *CFG_FILE **] [-s] [-f] [-t] [-v [-v ... ] ]*****

**dahdi_cfg -h**

## Description

**dahdi_cfg** configures DAHDI interface cards from a config file.

You generally need to run it with a valid configurations in order for DAHDI modules to work properly.

It must be run to configure every DAHDI span. Normally it is run from the DAHDI init script.

## Options

**-c *CFG_FILE***

> Use an alternative configuration file instead of */etc/dahdi/system.conf*

**-s**

> Only shutdown spans.

**-f**

> Always configure every channel, even if it appears not to have changed.

**-t**

> Test mode. Don't do anything, just report what you wanted to do.

**-v**

> Be more verbose. Add extra v-s for extra verbosity.

**-h**

> Display a brief help message.

## Files

*/etc/dahdi/system.conf*

> The default location for the configuration file.

## See Also

***[dahdi_tool](https://linux.die.net/man/8/dahdi_tool)** (8)* , ***[dahdi_monitor](https://linux.die.net/man/8/dahdi_monitor)** (8)* , ***[asterisk](https://linux.die.net/man/8/asterisk)** (8)* .

## Author

This manual page was written by Santiago Ruano Rinc['o]n <[santiago@unicauca.edu.co](mailto:santiago@unicauca.edu.co)> for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.

## Referenced By

**[dahdi_scan](https://linux.die.net/man/8/dahdi_scan)** (8), **[dahdi_test](https://linux.die.net/man/8/dahdi_test)** (8), **[fxotune](https://linux.die.net/man/8/fxotune)** (8)