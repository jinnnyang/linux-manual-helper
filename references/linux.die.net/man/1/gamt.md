---
title: "gamt(1): Intel AMT serial-over-lan client - Linux man page"
source: "https://linux.die.net/man/1/gamt"
---

# gamt(1) - Linux man page

## Name

gamt - Intel AMT serial-over-lan (sol) client.

## Synopsis

**gamt [ options ] [ host ]**

## Description

**gamt** provides access to the serial-over-lan port of Intel AMT managed machines. **host** is the hostname or IP address of the machine gamt should connect to.

For more inforamtions on Intel AMT check ***[amt-howto](https://linux.die.net/man/7/amt-howto)** (7)* .

## Options

**-h**
: Display help text.

**-u <user>**
: Specify username, defaults to "admin".

**-p <pass>**
: Specify password. **gamt** will prompt you if unspecified.

**-f <font>**
: Specify terminal font, defaults to "monospace 12".

**-c <color>**
: Specify terminal text color, defaults to "gray".

**-b <color>**
: Specify terminal background color, defaults to "black".

Font, colors can also be changed using menu options. These settings are also written to the **~/.gamtrc** config file, so they persistent.

## Environment

**AMT_PASSWORD**
: Default value for the password.

## See Also

***[amtterm](https://linux.die.net/man/1/amtterm)** (1)* , ***[amttool](https://linux.die.net/man/1/amttool)** (1)* , ***[amt-howto](https://linux.die.net/man/7/amt-howto)** (7)*

## Author

(c) 2007 Gerd Hoffmann <[kraxel@redhat.com](mailto:kraxel@redhat.com)>