---
title: "openser.cfg(5): openser config file - Linux man page"
source: "https://linux.die.net/man/5/openser.cfg"
---

# openser.cfg(5) - Linux man page

## Name

opneser.cfg - openser configuration file

## Synopsis

*/usr/etc/openser/openser.cfg*

## Description

**openser** reads the configuration data from */usr/etc/openser/openser.cfg* (or the file specified with **-f** on the command line). The file contains global configuration parameters, module loading commands and the script that will be executed for each received request. Lines starting with **#** or enclosed in **/* ... */** are interpreted as comments.

This manual page is incomplete. For further information please read the *openser documentation ([http://www.openser.org/](http://www.openser.org/)).*

## Files

*/usr/etc/openser/openser.cfg*

## Authors

see **/usr/share/doc/openser/AUTHORS**

## See Also

****[openser](https://linux.die.net/man/8/openser)** (8)**

Full documentation on openser is available at [http://www.openser.org/](http://www.openser.org/).

Mailing lists:

```
users@openser.org - openser user community
devel@openser.org - openser development, new features and unstable version
```

## Referenced By

**[openserctl](https://linux.die.net/man/8/openserctl)** (8), **[openserunix](https://linux.die.net/man/8/openserunix)** (8)