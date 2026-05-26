---
title: "xfce4-session-logout(1): Logs out from Xfce - Linux man page"
source: "https://linux.die.net/man/1/xfce4-session-logout"
---

# xfce4-session-logout(1) - Linux man page

## Name

xfce4-session-logout - Logs out from Xfce

## Synopsis

**xfce4-session-logout**

## Description

This manual page documents briefly the **xfce4-session-logout** command.

The **xfce4-session-logout** command allows you to programmatically logout from your Xfce session. It requests the session manager to display the logout confirmation screen, or, if given one of the command-line options below, causes the session manager to take the requested action immediately.

## Options

**xfce4-session-logout** takes the following command line options:

**--logout**
: Log out without displaying the logout dialog.

**--halt**
: Halt without displaing the logout dialog.

**--reboot**
: Reboot without displaying the logout dialog.

**--suspend**
: Suspend without displaying the logout dialog.

**--hibernate**
: Hibernate without displaying the logout dialog.

**--fast**
: Do a fast shutdown. This instructs the session manager not to save the session, but instead to quit everything quickly.

**--help**
: Print a help screen and exit.

**--version**
: Output version information and exit.

## Author

**xfce4-session-logout** and this manual page were written by Brian Tarricone <[kelnos@xfce.org](mailto:kelnos@xfce.org)> and Benedikt Meurer <[benny@xfce.org](mailto:benny@xfce.org)> as part of the Xfce project.

## Reporting Bugs

Report bugs to [http://bugzilla.xfce.org/](http://bugzilla.xfce.org/).

## Copyright

Copyright © 2004 Benedikt Meurer.  
Copyright © 2008 Brian Tarricone.