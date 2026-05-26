---
title: usbredirserver(1) - Linux man page
source: "https://linux.die.net/man/1/usbredirserver"
---

# usbredirserver(1) - Linux man page

## Name

usbredirserver - manual page for usbredirserver 0.4.3

## Synopsis

**usbredirserver** [ *-p|--port <port>* ] [ *-v|--verbose <0-5>* ] *<usbbus-usbaddr|vendorid:prodid>*

## Description

usbredirserver is a small standalone server for exporting an USB device for use from another (virtual) machine through the usbredir protocol.

You can specify the USB device to export either by USB id in the form of *<vendorid>:<prodid>* , or by USB bus number and device address in the form of *<usbbus>-<usbaddr>* .

Notice that an instance of usbredirserver can only be used to export a single USB device. If you want to export multiple devices you can start multiple instances listening on different TCP ports.

## Options

**-p** , **--port** = *PORT*
: Set the TCP port to listen on to *PORT*

**-v** , **--verbose** = *VERBOSE*
: Set usbredirserver's verbosity level to *VERBOSE* , this mostly affects USB redirection related messages. Valid values are 0-5:  
  0:Silent 1:Errors 2:Warnings 3:Info 4:Debug 5:Debug++

## Author

Written by Hans de Goede <[hdegoede@redhat.com](mailto:hdegoede@redhat.com)>

## Reporting Bugs

Report bugs to the spice-devel mailinglist: [http://lists.freedesktop.org/mailman/listinfo/spice-devel](http://lists.freedesktop.org/mailman/listinfo/spice-devel)

## Copyright

Copyright 2010-2012 Red Hat, Inc. License GPLv2+: GNU GPL version 2 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.