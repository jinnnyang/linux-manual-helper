---
title: gnomemeeting(1) - Linux man page
source: "https://linux.die.net/man/1/gnomemeeting"
---

# gnomemeeting(1) - Linux man page

## Name

gnomemeeting - H.323 Videoconferencing for UN*X

## Synopsis

**gnomemeeting [-d level] [-c URL]**

## Description

**GnomeMeeting** is a H.323 Voip, Telephony and Video Conferencing application which uses the H.323 protocol (provided by the OpenH323 library). It can connect to a variety of other H323 applications including Microsoft NetMeeting. It also supports ILS (the Microsoft version of LDAP) servers. GnomeMeeting can work with or without a webcam, and is able to create pure audio communications or traditionnal audio+video communications. GnomeMeeting has been designed for the GNOME desktop and therefore uses ***gconfd-2** (1)* for storing its userdata. It offers to configure almost every option from within the GUI. Command-line options include **-d** to turn on debugging during calls. **-c** to call another URL.

## Options

-d
: turn on debugging (on the console), level should be between 1 and 4.

-c
: Calls the given URL. GnomeMeeting can be running or not when invoking that option. H.323 and CALLTO URLs are supported.

## Files

*/etc/gconf/gconf.xml.defaults/apps/gnomemeeting/*

> The system wide configuration file. See ***gconf-config** (1)* for further details on gconf. (The actual place can differ depending on your system's configuration)

*~/.gconf/apps/gnomemeeting*

> Per user configuration file. See ***gconf-config** (1)* for further details.

## Environment

On startup GnomeMeeting reads the system-wide gconf schemas (like every other GNOME2 app should do) from */etc/gconf/gconf.xml.defaults/apps* . Every modification of the gconf keys using the GUI, gconftool or gconf-editor is reflected in real-time by GnomeMeeting.

## Documentation

More documentation is available in the manual available through GnomeMeeting's Help menu. There is also a FAQ at: [http://www.gnomemeeting.org](http://www.gnomemeeting.org/)

## Getting Help

Feel free to join #gnomemeeting on irc.gnome.org (GIMPnet) or the ML at:

[http://mail.gnome.org/mailman/listinfo/gnomemeeting-list](http://mail.gnome.org/mailman/listinfo/gnomemeeting-list)

**after** having read the FAQ at

[http://www.gnomemeeting.org/](http://www.gnomemeeting.org/) .

## Author

Damien Sandras <dsandras at seconix dot com>

## Other Info

The webpage for GnomeMeeting is at [http://www.gnomemeeting.org](http://www.gnomemeeting.org/). You can find info about GnomeMeeting there and download the latest version. Either as packages for all major distributions or as sourcecode. Patched version of the libs are available, if neccessary.

## Copyright

Copyright © 2000-2004 Damien Sandras  
This is free software licensed under the GPLv2; see the LICENSE file in the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

***gconf-config** (1)* , ***gconfd-1** (1)* , ***gconfd-2** (1)* , ***gconftool-1** (1)* , ***[gconftool-2](https://linux.die.net/man/1/gconftool-2)** (1)* , ***gconfigger** (1)*

OpenH323 and PWLib

can be found at [http://openh323.sourceforge.net](http://openh323.sourceforge.net/)