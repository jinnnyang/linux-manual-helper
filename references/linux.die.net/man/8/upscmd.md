---
title: upscmd(8) - Linux man page
source: "https://linux.die.net/man/8/upscmd"
---

# upscmd(8) - Linux man page

## Name

upscmd - UPS administration program for instant commands

## Synopsis

**upscmd** -h

**upscmd** -l *ups*

**upscmd** [-u *username* ] [-p *password* ] *ups command*

## Description

**upscmd** allows you to invoke "instant commands" in your UPS hardware. Not all hardware supports this, so check the list with -l to see if anything will work on your equipment.

On hardware that supports it, you can use this program to start and stop battery tests, invoke a front panel test (beep!), turn the load on or off, and more.

## Options

**-h**

: Display the help message.

**-l** *ups*
: Show the list of supported instant commands on that UPS. Some hardware may not support any of them.

**-u** *username*
: Set the username for the connection to the server. This is optional, and you will be prompted for this when invoking a command if -u is not used.

**-p** *password*
: Set the password to authenticate to the server. This is also optional like -u, and you will be prompted for it if necessary.

*ups*
: Connect to this UPS. The format is upsname[@hostname[:port]]. The default hostname is "localhost".

## Unattended Mode

If you run this program inside a shell script or similar to invoke a command, you will need to specify all of the information on the command line. This means using -u and -p. Otherwise it will put up a prompt and your program will hang.

This is not necessary when displaying the list, as the username and password are not required for read-only mode.

## Dangerous Commands

Some drivers like **[apcsmart](https://linux.die.net/man/8/apcsmart)** (8) have built-in paranoia for the dangerous commands like load.off. To make them actually turn off the load, you will have to send the command twice within a short window. That is, you will have to send it once, then send it again after 3 seconds elapse but before 15 seconds pass.

This paranoia is entirely defined within the driver. upsd and upscmd have no control over the timing.

## Diagnostics

upscmd won't work unless you provide a valid username and password. If you get "access denied" errors, make sure that your **[upsd.users](https://linux.die.net/man/5/upsd.users)** (5) has an entry for you, and that the username you are using has permissions to SET variables.

## Bugs

There is currently no way to tell the user when the driver requires confirmation to invoke a command such as load.off. Similarly, there is not yet a way to tell the user if a command succeeds or fails.

This is on the list of things to fix in the future, so don't despair. It involves magic cookies.

## See Also

**[upsd](https://linux.die.net/man/8/upsd)** (8), **[upsrw](https://linux.die.net/man/8/upsrw)** (8)

## Internet Resources

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[blazer](https://linux.die.net/man/8/blazer)** (8), **[megatec](https://linux.die.net/man/8/megatec)** (8), **[megatec_usb](https://linux.die.net/man/8/megatec_usb)** (8), **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8), **[oneac](https://linux.die.net/man/8/oneac)** (8), **[safenet](https://linux.die.net/man/8/safenet)** (8), **[snmp-ups](https://linux.die.net/man/8/snmp-ups)** (8), **[upslog](https://linux.die.net/man/8/upslog)** (8), **[upsmon](https://linux.die.net/man/8/upsmon)** (8), **[upsset.cgi](https://linux.die.net/man/8/upsset.cgi)** (8)