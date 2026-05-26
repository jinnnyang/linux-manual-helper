---
title: "ikea(1): Internet Key Exchange Access Manager - Linux man page"
source: "https://linux.die.net/man/1/ikea"
---

# ikea(1) - Linux man page

## Name

**ikea** - Internet Key Exchange Access Manager

## Description

The **ikea** Qt GUI application is used to manage remote Site Configurations. A remote Site Configuration describes all the parameters used to establish an IPsec VPN Client connection with a remote gateway. In addition to the creation, removal and modificaion of remote Site Configurations, the **ikea** application also allows a user to launch the **[ikec](https://linux.die.net/man/1/ikec)** (1) ( Shrew Soft IKE Connect ) Qt GUI application for the selected Site.

## Return Values

The command exits with 0 on success, and non-zero on errors.

## Files

All user related configuration data is stored under the *~/.iked* directory. Site Configuration files are stored under the *~/.iked/sites* directory. Certificates and keys are are typically stored under the *~/.iked/certs* directory. These directories are automatically created when the **ikea** application is run for the first time by a user.

## See Also

**[ikec](https://linux.die.net/man/1/ikec)** (1), **[iked](https://linux.die.net/man/8/iked)** (8)

## History

The **ikea** program was written by Matthew Grooms ( [mgrooms@shrew.net](mailto:mgrooms@shrew.net) ) as part of the Shrew Soft ( [http://www.shrew.net](http://www.shrew.net/) ) family of IPsec products.

BSD Febuary 2, 2007 BSD