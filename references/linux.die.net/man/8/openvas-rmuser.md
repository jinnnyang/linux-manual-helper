---
title: openvas-rmuser(8) - Linux man page
source: "https://linux.die.net/man/8/openvas-rmuser"
---

# openvas-rmuser(8) - Linux man page

## Name

openvas-rmuser - removes a user from the openvassd userbase

## Synopsis

**openvas-rmuser [** *<login>* **]**

## Description

The **OpenVAS Security Scanner** comes with its own user base which contains the list of who can use the services of **openvasad** , and what restriction (or *rules* ) each user has.

**openvas-rmuser** is a simple program which will remove user from the proper openvasad configuration files, as well as its data (saved KBs and saved sessions).

## See Also

**[openvas-adduser](https://linux.die.net/man/8/openvas-adduser)** (8), **[openvassd](https://linux.die.net/man/8/openvassd)** (8), **openvas** (1)

## More Information About The Openvas Project

The canonical places where you will find more information about the OpenVAS project are:

: [http://www.openvas.org/](http://www.openvas.org/) (Official site)  
  [http://cvs.openvas.org/](http://cvs.openvas.org/) (Developers site)

## Author

**openvas-rmuser** was quickly written by Renaud Deraison <[deraison@cvs.nessus.org](mailto:deraison@cvs.nessus.org)>