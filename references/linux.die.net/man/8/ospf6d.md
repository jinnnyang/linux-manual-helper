---
title: ospf6d(8) - Linux man page
source: "https://linux.die.net/man/8/ospf6d"
---

# ospf6d(8) - Linux man page

## Name

ospf6d - an OSPFv3 routing engine for use with Quagga routing software.

## Synopsis

**ospf6d** [ **-dhv** ] [ **-f** *config-file* ] [ **-i** *pid-file* ] [ **-P** *port-number* ] [ **-A** *vty-address* ] [ **-u** *user* ] [ **-g** *group* ]

## Description

**ospf6d** is a routing component that works with the **Quagga** routing engine.

## Options

Options available for the **ospf6d** command:

## Options

**-d** , **--daemon**
: Runs in daemon mode, forking and exiting from tty.

**-f** , **--config-file** *config-file*
: Specifies the config file to use for startup. If not specified this option will likely default to ***/usr/local/etc/ospf6d.conf*** .

**-g** , **--group** *group*
: Specify the group to run as. Default is *quagga* .

**-h** , **--help**
: A brief message.

**-i** , **--pid_file** *pid-file*
: When ospf6d starts its process identifier is written to ***pid-file*** . The init system uses the recorded PID to stop or restart ospf6d. The likely default is ***/var/run/ospf6d.pid*** .

**-P** , **--vty_port** *port-number*
: Specify the port that the ospf6d VTY will listen on. This defaults to 2606, as specified in ***/etc/services*** .

**-A** , **--vty_addr** *vty-address*
: Specify the address that the ospf6d VTY will listen on. Default is all interfaces.

**-u** , **--user** *user*
: Specify the user to run as. Default is *quagga* .

**-v** , **--version**
: Print the version and exit.

## Files

**/usr/local/sbin/ospf6d**
: The default location of the **ospf6d** binary.

**/usr/local/etc/ospf6d.conf**
: The default location of the **ospf6d** config file.

**$(PWD)/ospf6d.log**
: If the **ospf6d** process is config'd to output logs to a file, then you will find this file in the directory where you started **ospf6d** .

## Warning

This man page is intended to be a quick reference for command line options. The definitive document is the Info file **Quagga** .

## Diagnostics

The ospf6d process may log to standard output, to a VTY, to a log file, or through syslog to the system logs. **ospf6d** supports many debugging options, see the Info file, or the source for details.

## See Also

***[bgpd](https://linux.die.net/man/8/bgpd)** (8)* , ***[ripd](https://linux.die.net/man/8/ripd)** (8)* , ***[ripngd](https://linux.die.net/man/8/ripngd)** (8)* , ***[ospfd](https://linux.die.net/man/8/ospfd)** (8)* , ***[isisd](https://linux.die.net/man/8/isisd)** (8)* , ***[zebra](https://linux.die.net/man/8/zebra)** (8)* , ***[vtysh](https://linux.die.net/man/1/vtysh)** (1)*

## Bugs

**ospf6d** eats bugs for breakfast. If you have food for the maintainers try ***[http://bugzilla.quagga.net](http://bugzilla.quagga.net/)***

## Authors

See ***[http://www.zebra.org](http://www.zebra.org/)*** and **[http://www.quagga.net](http://www.quagga.net/)** or the Info file for an accurate list of authors.