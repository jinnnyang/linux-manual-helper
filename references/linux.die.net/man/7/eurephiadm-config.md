---
title: eurephiadm-config(7) - Linux man page
source: "https://linux.die.net/man/7/eurephiadm-config"
---

# eurephiadm-config(7) - Linux man page

## Name

eurephiadm-config - Show and modify eurephia configuration settings

## Description

The config command let you add, change or delete configuration parameters in the eurephia database in an easy way. To be allowed to do so, you must have been granted 'config' access.

## Options

The following arguments are accepted:

**-l** | **--list**
: List all parameters set in the database

**-s** | **--set** <key> <value>
: Add or change a parameter.

**-D** | **--delete** <key>
: Remove the parameter.

If no arguments is given, you can give a key name, and the associated value will be printed.

## See Also

***[eurephiadm](https://linux.die.net/man/7/eurephiadm)** (7)*

## Author

Copyright © 2008-2012 David Sommerseth <[dazo@users.sourceforge.net](mailto:dazo@users.sourceforge.net)>

## Referenced By

**[eurephia-variables](https://linux.die.net/man/7/eurephia-variables)** (7)