---
title: dahdi_monitor(8) - Linux man page
source: "https://linux.die.net/man/8/dahdi_monitor"
---

# dahdi_monitor(8) - Linux man page

## Name

dahdi_monitor - checks the rx/tx levels of DAHDI channels

## Synopsis

**dahdi_monitor *channel number **[-v] [-f *FILE **]********

## Description

dahdi_monitor monitors a DAHDI channel. It gives you a visual representation of the sound strengths

and makes it easy to see if the received or transmitted signals are too

high or out of balance

## Options

The first (mandatory) parameter is the number of the channel to monitor.

**-v**

> Display visual audio levels.

**-f *FILE***

> Write output to FILE

Some extra, yet undocumented, options.

## See Also

***[dahdi_tool](https://linux.die.net/man/8/dahdi_tool)** (8)* , ***[dahdi_cfg](https://linux.die.net/man/8/dahdi_cfg)** (8)* , ***[asterisk](https://linux.die.net/man/8/asterisk)** (8)* .

## Author

This manual page was written by Santiago Ruano Rinc['o]n <[santiago@unicauca.edu.co](mailto:santiago@unicauca.edu.co)> for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.

## Referenced By

**[fxotune](https://linux.die.net/man/8/fxotune)** (8)