---
title: "conman.conf(5): ConMan daemon config file - Linux man page"
source: "https://linux.die.net/man/5/conman.conf"
---

# conman.conf(5) - Linux man page

## Name

conman.conf - ConMan daemon configuration file

## Description

The **conman.conf** configuration file is used to specify the consoles being managed by **conmand** .

Comments are introduced by a hash sign (#), and continue until the end of the line. Blank lines and white-space are ignored. Directives are terminated by a newline, but may span multiple lines by escaping it (i.e., immediately preceding the newline with a backslash). Strings may be either single-quoted or double-quoted, but they may not contain newlines. Keywords are case-insensitive.

## Server Directives

These directives begin with the **SERVER** keyword followed by one of the following key/value pairs:

**coredump =** ( **on** | **off** )
: Specifies whether the daemon should generate a core dump file. This file will be created in the current working directory (or '/' when running in the background) unless you also set **coredumpdir** . The default is off.

**coredumpdir =** " *directory* "
: Specifies the directory where the daemon tries to write core dump files. The default is empty, meaning the current working directory (or '/' when running in the background) will be used.

**execpath =** " *dir1:dir2:dir3...* "
: Specifies a colon-separated list of directories in which to search for external process-based console executables that are not defined by an absolute or relative pathname. The default is empty.

**keepalive =** ( **on** | **off** )
: Specifies whether the daemon will use TCP keep-alives for detecting dead connections. The default is **on** .

**logdir =** " *directory* "
: Specifies a directory prefix for log files that are not defined via an absolute pathname. This affects the **server logfile** , **global log** , and **console log** directives.

**logfile =** " *file* [, *priority* ]"
: Specifies the file to which log messages are appended if the daemon is not running in the foreground. This string undergoes conversion specifier expansion (cf., **CONVERSION SPECIFICATIONS** ) each time the file is opened. If an absolute pathname is not given, the file's location is relative to either **logdir** (if defined) or the current working directory. Intermediate directories will be created as needed. The filename may optionally be followed by a comma and a minimum priority at which messages will be logged. Refer to *****[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5)*** for a list of priorities. The default priority is **info** . If this keyword is used in conjunction with the **syslog** keyword, messages will be sent to both locations.

**loopback =** ( **on** | **off** )
: Specifies whether the daemon will bind its socket to the loopback address, thereby only accepting local client connections directed to that address (127.0.0.1). The default is **off** .

**pidfile =** " *file* "
: Specifies the file to which the daemon's PID is written. Intermediate directories will be created as needed. The use of a pidfile is recommended if you want to use the daemon's ' **-k** ', ' **-q** ', or ' **-r** ' options.

**port =** *integer*
: Specifies the port on which the daemon will listen for client connections.

**resetcmd =** " *string* "
: Specifies a command string to be invoked by a subshell upon receipt of the client's "reset" escape. Multiple commands within a string may be separated with semicolons. This string undergoes conversion specifier expansion (cf., **CONVERSION SPECIFICATIONS** ) and will be invoked multiple times if the client is connected to multiple consoles.

**syslog =** " *facility* "
: Specifies that log messages are to be sent to the system logger ( **syslogd** ) at the given facility. Refer to *****[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5)*** for a list of facilities. If this keyword is used in conjunction with the **logfile** keyword, messages will be sent to both locations.

**tcpwrappers =** ( **on** | **off** )
: Specifies whether the daemon will use TCP-Wrappers when accepting client connections. Support for this feature must be enabled at compile-time (via configure's "--with-tcp-wrappers" option). Refer to *****[hosts_access](https://linux.die.net/man/5/hosts_access)** (5)*** and *****[hosts_options](https://linux.die.net/man/5/hosts_options)** (5)*** for more details. The default is **off** .

**timestamp =** *integer **(** m* | **h** | **d** )
: Specifies the interval between timestamps written to the individual console log files. The interval is an integer that may be followed by a single-character modifier; ' **m** ' for minutes (the default), ' **h** ' for hours, or ' **d** ' for days. The default is 0 (i.e., no timestamps).

## Global Directives

These directives begin with the **GLOBAL** keyword followed by one of the following key/value pairs:

**log =** " *file* "
: Specifies the default log file to use for each **console** directive. This string undergoes conversion specifier expansion (cf., **CONVERSION SPECIFICATIONS** ) each time the file is opened; it must contain either ' **%N** ' or ' **%D** '. If an absolute pathname is not given, the file's location is relative to either **logdir** (if defined) or the current working directory. Intermediate directories will be created as needed.

**logopts =** "( **sanitize** | **nosanitize** ),( **timestamp** | **notimestamp** )"
: 
  Specifies global options for the console log files. These options can be overridden on a per-console basis by specifying the **CONSOLE logopts** keyword. Note that options affecting the output of the console's logfile also affect the output of the console's log-replay escape. The valid **logopts** include the following:
  
  **sanitize** or **nosanitize** - sanitized log files convert non-printable characters into 7-bit printable characters.
  
  **timestamp** or **notimestamp** - timestamped logs prepend each line of console output with a timestamp in "YYYY-MM-DD HH:MM:SS" format. This timestamp is generated when the first character following the line break is output.
  
  The default is " **nosanitize** , **notimestamp** ".

**seropts =** " *bps* [, *databits* [ *parity* [ *stopbits* ]]]"
: 
  Specifies global options for local serial devices. These options can be overridden on a per-console basis by specifying the **CONSOLE seropts** keyword.
  
  *bps* is an integer specifying the baud rate in bits-per-second. If this exact value is not supported by the system, it will be rounded down to the next supported value.
  
  *databits* is an integer from 5-8.
  
  *parity* is a single case-insensitive character: ' **n** ' for none, ' **o** ' for odd, and ' **e** ' for even.
  
  *stopbits* is an integer from 1-2.
  
  The default is "9600,8n1" for 9600 bps, 8 data bits, no parity, and 1 stop bit.

**ipmiopts =** "[ *username* [, *password* [, *K_g* ]]]"
: 
  Specifies global options for IPMI Serial-Over-LAN devices. These options can be overridden on a per-console basis by specifying the **CONSOLE ipmiopts** keyword. This directive is only available if compiled with the "--with-freeipmi" option. The valid **ipmiopts** include the following:
  
  *username* is a string of at most 16 bytes that specifies the username with which to authenticate to the BMCs serving the remote consoles.
  
  *password* is a string of at most 20 bytes that specifies the password with which to authenticate to the BMCs serving the remote consoles.
  
  *K_g* is a string of at most 20 bytes that specifies the K_g key with which to authenticate to the BMCs serving the remote consoles.
  
  Both the *password* and *K_g* keys can be specified in either ASCII or hexadecimal; in the latter case, the string should begin with "0x" and contain at most 40 hexadecimal digits. A *K_g* key entered in hexadecimal may contain embedded NUL characters, but any characters following the first NUL in the *password* key will be ignored.

## Console Directives

This directive defines an individual console being managed by the daemon. The **CONSOLE** keyword is followed by one or more of the following key/value pairs:

**name =** " *string* "
: Specifies the name used by clients to refer to the console. This keyword is required.

**dev =** " *string* "
: 
  Specifies the type and location of the device. This keyword is required.
  
  A local serial port connection is defined by the pathname of the character device file.
  
  A remote terminal server connection using the telnet protocol is defined by the " *host* : *port* " format (where *host* is the remote hostname or IPv4 address, and *port* is the remote port number).
  
  An external process-based connection is defined by the " *path args* " format (where *path* is the pathname to an executable file/script, and any additional *args* are space-delimited); the */usr/lib/conman/exec* directory contains scripts for various console types.
  
  A local unix domain socket connection is defined by the "unix: *path* " format (where "unix:" is the literal character string prefix and *path* is the pathname of the local socket).
  
  An IPMI Serial-Over-LAN connection is defined by the "ipmi: *host* " format (where "ipmi" is the literal string and " *host* " is a hostname or IPv4 address).
  
  The '%N' character sequence will be replaced by the console name.

**log =** " *file* "
: Specifies the file where console output is logged. This string undergoes conversion specifier expansion (cf., **CONVERSION SPECIFICATIONS** ) each time the file is opened. If an absolute pathname is not given, the file's location is relative to either **logdir** (if defined) or the current working directory. Intermediate directories will be created as needed. An empty log string (i.e., **log** ="") disables logging, overriding the **global log** name.

**logopts =** " *string* "
: This keyword is optional (cf., **GLOBAL DIRECTIVES** ).

**seropts =** " *string* "
: This keyword is optional (cf., **GLOBAL DIRECTIVES** ).

**ipmiopts =** " *string* "
: This keyword is optional (cf., **GLOBAL DIRECTIVES** ).

## Conversion Specifications

A conversion specifier is a two-character sequence beginning with a ' **%** ' character. The second character in the sequence specifies the type of conversion to be applied. The following specifiers are supported:

**%N**
: The console name (from the **name** string).

**%D**
: The console device basename (from the **dev** string), with leading directory components removed.

**%P**
: The daemon's process identifier.

**%Y**
: The year as a 4-digit number with the century.

**%y**
: The year as a 2-digit number without the century.

**%m**
: The month as a 2-digit number (01-12).

**%d**
: The day of the month as a 2-digit number (01-31).

**%H**
: The hour as a 2-digit number using a 24-hour clock (00-23).

**%M**
: The minute as a 2-digit number (00-59).

**%S**
: The seconds as a 2-digit number (00-61).

**%s**
: The number of seconds since the Epoch.

**%%**
: A literal '%' character.

The console name ( **%N** ) and device ( **%D** ) specifiers are "sanitized" in that non-printable characters and the forward-slash (/) character are replaced with underscores.

## Files

*/etc/conman.conf*

## Author

Chris Dunlap <[cdunlap@llnl.gov](mailto:cdunlap@llnl.gov)>

## Copyright

Copyright © 2007-2009 Lawrence Livermore National Security, LLC.  
Copyright © 2001-2007 The Regents of the University of California.

ConMan is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

***[conman](https://linux.die.net/man/1/conman)** (1)* , ***[conmand](https://linux.die.net/man/8/conmand)** (8)* .

***[http://home.gna.org/conman/](http://home.gna.org/conman/)***