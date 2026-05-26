---
title: zarafa-ical(1) - Linux man page
source: "https://linux.die.net/man/1/zarafa-ical"
---

# zarafa-ical(1) - Linux man page

## Name

zarafa-ical - Start the Zarafa ICal/CalDAV gateway.

## Synopsis

**zarafa-ical** [ *OPTION* ...]

## Description

The iCal/CalDAV gateway enables users to retrieve their calendar using iCalendar compliant clients. The iCal/CalDAV gateway can be configured to listen for HTTP and HTTPS requests.

The default settings of the gateway program are defined in **[zarafa-ical.cfg](https://linux.die.net/man/5/zarafa-ical.cfg)** (5).

## Options

Various options are possible. None of these options are required.

**--config** , **-c** *ical.cfg*

: 
  Specify the location of the ical.cfg file. If the ical.cfg file is not specified, the gateway will continue using its default settings.
  
  Default: */etc/zarafa/ical.cfg*

**--help** , **-h**
: Shows the help message of the iCal/CalDAV gateway.

**--foreground** , **-F**
: Run in the foreground. Normally the gateway will daemonize and run in the background.

## Signals

The following signals can be sent to the zarafa-ical process:

**HUP**

: 
  When the HUP signal is received, some options from the configuration file are reloaded. The reloadable options are listed in the **[zarafa-ical.cfg](https://linux.die.net/man/5/zarafa-ical.cfg)** (5) manual page.
  
  Also, when using *log_method = file* , the logfile will be closed and a new logfile will be opened. You can use this signal in your logrotate system.

**TERM**
: To gracefully let the service exit, the normal TERM signal is used.

## Usage

To start the iCal/CalDAV gateway:

**zarafa-ical**

The iCal/CalDAV gateway process will keep running. You may also use the init.d scripts:

**/etc/init.d/zarafa-ical** [ *start* | *stop* | *restart* ]

## Author

Written by Zarafa.

## See Also

**[zarafa-ical.cfg](https://linux.die.net/man/5/zarafa-ical.cfg)** (5) **[zarafa-server](https://linux.die.net/man/1/zarafa-server)** (1)

## Referenced By

**[zarafa](https://linux.die.net/man/1/zarafa)** (1)