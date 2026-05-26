---
title: rolllog(1) - Linux man page
source: "https://linux.die.net/man/1/rolllog"
---

# rolllog(1) - Linux man page

## Name

rolllog - DNSSEC-Tools utility to write messages to the DNSSEC rollover log file

## Synopsis

```
rolllog -loglevel <level> <log_message>
```

## Description

The **rolllog** program writes log messages to the DNSSEC rollover log file. **rolllog** does not actually write the messages itself; rather, it sends them to the **rollerd** rollover daemon to write the messages. **rollerd** keeps track of a logging level, and only messages of that level or higher are written to the log file.

## Options

The following options are recognized:

**-loglevel level**
: Logging level of this message. The valid levels are defined in **rollmgr.pm** (3). This option is required.

**-help**
: Display a usage message.

**-Version**
: Displays the version information for **rolllog** and the DNSSEC-Tools package.

## Copyright

Copyright 2006-2012 SPARTA , Inc. All rights reserved. See the COPYING file included with the DNSSEC-Tools package for details.

## Author

Wayne Morrison, [tewok@tislabs.com](mailto:tewok@tislabs.com)

## See Also

****rollctl** (8)** , ****rollerd** (8)**

***Net::DNS::SEC::Tools::rollmgr.pm* (3)**