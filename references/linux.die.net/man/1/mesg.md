---
title: "mesg(1): control write access to your terminal - Linux man page"
source: "https://linux.die.net/man/1/mesg"
---

# mesg(1) - Linux man page

## Name

mesg - control write access to your terminal

## Synopsis

**mesg** [ **y** | **n** ]

## Description

**Mesg** controls the access to your terminal by others. It's typically used to allow or disallow other users to write to your terminal (see **[write](https://linux.die.net/man/1/write)** (1)).

## Options

**y**

Allow write access to your terminal.

**n**

Disallow write access to your terminal.
If no option is given, **mesg** prints out the current access state of your terminal.

## Notes

**Mesg** assumes that its standard input is connected to your terminal. That also means that if you are logged in multiple times, you can get/set the mesg status of other sessions by using redirection. For example "mesg n < /dev/pts/46".

## Author

Miquel van Smoorenburg ([miquels@cistron.nl](mailto:miquels@cistron.nl))

## See Also

**[talk](https://linux.die.net/man/1/talk)** (1), **[write](https://linux.die.net/man/1/write)** (1), **[wall](https://linux.die.net/man/1/wall)** (1)

## Referenced By

**[xterm](https://linux.die.net/man/1/xterm)** (1)