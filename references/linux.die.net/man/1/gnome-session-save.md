---
title: gnome-session-save(1) - Linux man page
source: "https://linux.die.net/man/1/gnome-session-save"
---

# gnome-session-save(1) - Linux man page

## Name

gnome-session-save - Ends the current GNOME session

## Synopsis

**gnome-session-save [--logout] [--force-logout] [--logout-dialog] [--shutdown-dialog] [--gui] [--kill [--silent]]**

## Description

*gnome-session-save* can be used to log out of a GNOME session. It's called *gnome-session-save* instead of gnome-session-logout for historical reasons.

The **--gui** option will report errors in dialog boxes instead of printing to stderr.

If called with the **--logout** option, the current GNOME session will be ended, unless logging out has been inhibited by an application. The **--force-logout** option can be used to end the session regardless of the inhibition state.

When the **--logout-dialog** option is given, the standard dialog displaying logout options is displayed. When **--shutdown-dialog** option is given, the standard dialog displaying shutdown options is displayed.

The **--kill** and **--silent** options are deprecated. The **--kill** option is equivalent to the **--logout-dialog** option. If **--silent** is used with **--kill** , then it will behave as if **--logout** was used.

## See Also

*****[gnome-session](https://linux.die.net/man/1/gnome-session)** (1)***

## Bugs

If you find bugs in the *gnome-session-save* program, please report these on [http://bugzilla.gnome.org](http://bugzilla.gnome.org/).

## Referenced By

**[gnome-session-properties](https://linux.die.net/man/1/gnome-session-properties)** (1)