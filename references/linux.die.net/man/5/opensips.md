---
title: "opensips.cfg(5): opensips config file - Linux man page"
source: "https://linux.die.net/man/5/opensips.cfg"
---

# opensips.cfg(5) - Linux man page

## Name

opensips.cfg - opensips configuration file

## Synopsis

*/usr/etc/opensips/opensips.cfg*

## Description

**opensips** reads the configuration data from */usr/etc/opensips/opensips.cfg* (or the file specified with **-f** on the command line). The file contains global configuration parameters, module loading commands and the script that will be executed for each received request. Lines starting with **#** or enclosed in **/* ... */** are interpreted as comments.

This manual page is incomplete. For further information please read the *opensips documentation ([http://www.opensips.org/](http://www.opensips.org/)).*

## Files

*/usr/etc/opensips/opensips.cfg*

## Authors

see **/usr/share/doc/opensips/AUTHORS**

## See Also

****[opensips](https://linux.die.net/man/8/opensips)** (8)**  
Full documentation on opensips is available at [http://www.opensips.org/](http://www.opensips.org/).  
Mailing lists:

```
users@lists.opensips.org - opensips user community
devel@lists.opensips.org - opensips development, new features and unstable version
```

## Referenced By

**[opensipsctl](https://linux.die.net/man/8/opensipsctl)** (8), **[opensipsunix](https://linux.die.net/man/8/opensipsunix)** (8)