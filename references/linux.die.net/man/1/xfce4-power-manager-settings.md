---
title: xfce4-power-manager-settings(1) - Linux man page
source: "https://linux.die.net/man/1/xfce4-power-manager-settings"
---

# xfce4-power-manager-settings(1) - Linux man page

## Name

xfce4-power-manager-settings - Settings dialog for the Xfce 4 Power manager

## Synopsis

**xfce4-power-manager-settings** *[options]*

## Description

**xfce4-power-manager-settings** is a utility that comes with the Xfce4 power manager to access/change its configuration. It is a separate program that uses xfconf to load/save settings according to the user's choices. **xfce4-power-manager-settings** requires the Xfce4 power manager to be running because it connects to it via DBus and gets information about which settings should and should not be displayed; for example, the **xfce4-power-manager-settings** utility will not show the LCD brightness settings if no device was detected by the running instance of the Xfce4 power manager.

**xfce4-power-manager-settings** does not have any command line options.

## Bugs

Please report bugs to [http://bugzilla.xfce.org/](http://bugzilla.xfce.org/). Development discussion should be conducted on the *[goodies-dev@xfce.org](mailto:goodies-dev@xfce.org)* mailing list. Usage-related questions should be directed to the *[xfce@xfce.org](mailto:xfce@xfce.org)* mailing list.

## Homepage

[http://goodies.xfce.org/](http://goodies.xfce.org/)

## Author

Ali Abdallah <[aliov@xfce.org](mailto:aliov@xfce.org)>

## Manpage Authors

Ali Abdallah <[aliov@xfce.org](mailto:aliov@xfce.org)>, Robby Workman <[rworkman@slackware.com](mailto:rworkman@slackware.com)>.