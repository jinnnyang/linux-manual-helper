---
title: "statserial(1): serial port modem status lines - Linux man page"
source: "https://linux.die.net/man/1/statserial"
---

# statserial(1) - Linux man page

## Name

statserial - display serial port modem status lines

## Synopsis

statserial [-n | -d | -x] <device-name>

## Description

**Statserial** displays a table of the signals on a standard 9-pin or 25-pin serial port, and indicates the status of the handshaking lines. It can be useful for debugging problems with serial ports or modems.

The optional **device-name** parameter is the full name of the device file for the serial port in question. If not specified, the default is taken from the environment variable MODEM if set, otherwise /dev/cua1.

## Command-line Options

Each of the command line options is mutually exclusive.

**-n**
: Normally **statserial** will loop continuously, updating the status at one second intervals; you can exit using Control-C. The -n option disables looping.

**-d**
: 
  With this option the status of the modem is printed as a decimal number. The bits are encoded as follows (XXX indicates unused bits):
  
  +---+---+---+---+---+---+---+---+---+  
  | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |  
  +---+---+---+---+---+---+---+---+---+  
  |DSR|RI |DCD|CTS|XXX|XXX|RTS|DTR|XXX|  
  +---+---+---+---+---+---+---+---+---+

**-x**
: This option is the same as -d, except that the output is in hexadecimal.

## Bugs/Limitations

**Statserial** only works with devices that support the TIOCMGET ioctl.

You need permission to read the device file.

The device file may be locked if other applications are using it.

## Author

**Statserial** was written by Jeff Tranter ([Jeff_Tranter@Mitel.COM](mailto:Jeff_Tranter@mitel.com)), later updated by Frank Baumgart ([godot@uni-paderborn.de](mailto:godot@uni-paderborn.de)) and is released under the conditions of the GNU General Public License. See the file COPYING and notes in the source code for details.

## See Also

***[setserial](https://linux.die.net/man/8/setserial)** (8) **[stty](https://linux.die.net/man/1/stty)** (1)*  
/usr/src/linux/drivers/char/serial.c [/usr/include/linux/termios.h](https://linux.die.net/include/linux/termios.h)