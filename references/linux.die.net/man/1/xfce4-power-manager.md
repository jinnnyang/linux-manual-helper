---
title: "xfce4-power-manager(1): Xfce 4 Power manager - Linux man page"
source: "https://linux.die.net/man/1/xfce4-power-manager"
---

# xfce4-power-manager(1) - Linux man page

## Name

xfce4-power-manager - The Xfce 4 Power manager

## Synopsis

**xfce4-power-manager** *[options]*

## Description

**xfce4-power-manager** manages the power sources on the computer and the devices that can be controlled to reduce their power consumption (such as LCD brightness level, monitor sleep, CPU frequency scaling). In addition, **xfce4-power-manager** provides a set of freedesktop-compliant DBus interfaces to inform other applications about current power level so that they can adjust their power consumption, and it provides the inhibit interface which allows applications to prevent automatic sleep actions via the power manager; as an example, the operating system's package manager should make use of this interface while it is performing update operations.

You can run **xfce4-power-manager** from the command line without specifying any extra arguments.

## Options

**--no-daemon**
: Starts the power manager in non-daemon mode: useful for debugging.

**--restart**
: Causes the running power manager to restart.

**--customize**
: Shows the configuration dialog.

**--quit**
: Causes any running instance of **xfce4-power-manager** to exit.

## Bugs

Please report any bugs to [http://bugzilla.xfce.org/](http://bugzilla.xfce.org/). Development discussion should be conducted on the *[goodies-dev@xfce.org](mailto:goodies-dev@xfce.org)* mailing list. Usage related questions should be directed to the *[xfce@xfce.org](mailto:xfce@xfce.org)* mailing list.

## Homepage

[http://goodies.xfce.org/](http://goodies.xfce.org/)

## Author

Ali Abdallah <[aliov@xfce.org](mailto:aliov@xfce.org)>

## Manpage Authors

Ali Abdallah <[aliov@xfce.org](mailto:aliov@xfce.org)>, Robby Workman <[rworkman@slackware.com](mailto:rworkman@slackware.com)>.