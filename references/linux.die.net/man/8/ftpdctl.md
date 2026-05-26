---
title: "ftpdctl(8): ProFTPD control program - Linux man page"
source: "https://linux.die.net/man/8/ftpdctl"
---

# ftpdctl(8) - Linux man page

## Name

ftpdctl - ProFTPD control program

## Synopsis

**ftpdctl** [ **-hv** ] [ **-s** *Unix domain socket* ] **action** *action-parameters*

## Description

**ftpdctl** is the control program for the Professional File Transfer Protocol (FTP) server daemon. The control program is used to control the daemon while it is running, supporting actions like restarting or shutting down the daemon, disabling or enabling specific virtual servers, kicking FTP users, etc.

The specific **actions** available via **ftpdctl** depend on the modules compiled into **proftpd.** Check the modules documentation for more information on the specific **actions** supported by the modules.

## Options

**-h,--help**

Display a short usage description, including all available options.

**-s,--socket**

Specifies an alternate **path** to be used for communicating with **proftpd** rather than the default Unix domain socket. The default controls socket is **/var/run/proftpd/proftpd.sock**
**-v,--verbose**
: Display informational messages while communicating with the **proftpd** daemon.

## Authors

ProFTPD is written and maintained by a number of people, full credits can be found on **[http://www.proftpd.org/credits.html](http://www.proftpd.org/credits.html)**

## See Also

****[proftpd](https://linux.die.net/man/8/proftpd)** (8),** **[ftp](https://linux.die.net/man/1/ftp)** (1), ****[ftpwho](https://linux.die.net/man/1/ftpwho)** (1),** **[ftpcount](https://linux.die.net/man/1/ftpcount)** (1), ****[ftpshut](https://linux.die.net/man/8/ftpshut)** (8)**

Full documentation on ProFTPD, including configuration and FAQs, is available at **[http://www.proftpd.org/](http://www.proftpd.org/)**

For help/support, try the ProFTPD mailing lists, detailed on **[http://www.proftpd.org/lists.html](http://www.proftpd.org/lists.html)**

Report bugs at **[http://bugs.proftpd.org/](http://bugs.proftpd.org/)**

## Referenced By

**[ftpdctl_selinux](https://linux.die.net/man/8/ftpdctl_selinux)** (8)