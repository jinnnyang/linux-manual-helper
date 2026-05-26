---
title: anyremote(1) - Linux man page
source: "https://linux.die.net/man/1/anyremote"
---

# anyremote(1) - Linux man page

## Name

anyremote - control PC with Bluetooth cell phone

## Synopsis

anyremote [-f file] [-s connect string] [-b baudrate] [-log] [-n] [-a]

[-fe port] [- *http]* [-u username] [-name SDP service name] [-password]

anyremote -h|-v

## Description

The overall goal of this project is to provide remote control service on Linux through Bluetooth, InfraRed, Wi-Fi or just TCP/IP connection.

anyRemote supports wide range of modern cell phones like Nokia, SonyEricsson, Motorola and others.

It was developed as thin "communication" layer between Bluetooth (IR, Wi-Fi)-capabled phone and Linux, and in theory could be configured to manage almost any software.

anyRemote is console application, but in addition there are GUI front-ends for Gnome and KDE.

## Options

### -h

print short help and exit

### -v

print version number and exit

### -f /path/to/configuration/file

By default anyremote will try to find and use $HOME/.anyremote.cfg, then ./.anyremote.cfg. It is possible to specify configuration file directly with -f option.

### -s connect string

where connect string can be one of:

bluetooth:_channel_ (Server mode - bluetooth connection)

socket:_port_ (Server mode - TCP/IP connection)

local:/dev/ircommX (Server mode - IR connection)

/dev/rfcomm# (AT mode - bluetooth connection)

/dev/ttyACM# (AT mode - cable connection)

/dev/ircomm# (AT mode - IR connection)

ilirc:_AF_LOCAL socket file_ (use with inputlircd)

stdin

### -b baudrate

specify baudrate, default value is 19200

### -n

do not send any AT+CKPD command to the phone, used only in AT-mode

### -log

print verbose logging information to $HOME/.anyRemote/anyremote.log

### -a

reconnect automatically in case of connection failure, used only in AT-mode

### -fe _port_

Work as backend for GUI frontend. Use specified port to connect to frontend.

### - *http*

Tune work with anyremote2html

### -name SDP_service_name

if bluetooth connection is used, allows to specify SDP service name.

Default value for SDP service name is "anyRemote"

### -password

If this option is specified, then anyRemote will ask java client for password.

Password phrase should be stored in $HOME/.anyRemote/password file in plain text.

### -u|--user _username_

if started from root, allows to set effective user ID to specified user

## Authors

Mikhail Fedotov *[anyremote@mail.ru](mailto:anyremote@mail.ru)*

[http://anyremote.sf.net](http://anyremote.sf.net/)

## Bugs

If you find any bugs, please report to *[anyremote@mail.ru](mailto:anyremote@mail.ru)*

## Licence

This is free software. You may redistribute copies of it under the terms of the GNU General Public License [http://www.gnu.org/licenses/gpl.html](http://www.gnu.org/licenses/gpl.html). There is NO WARRANTY, to the extent permitted by law.