---
title: airsched(1) - Linux man page
source: "https://linux.die.net/man/1/airsched"
---

# airsched(1) - Linux man page

## Name

airsched - Binary executable for the C++ Simulated Airline Schedule Manager Library

## Synopsis

**airsched** [--prefix] [-v|--version] [-h|--help] [-b|--builtin] [-i|--input <path-to-input>] [-l|--log <path-to-output-log-file>]

## Description

*airsched* is a small program showing how to use the Airsched library.

*airsched* accepts the following options:

**--prefix**  
Show the Airsched installation prefix.

**-v** , **--version**  
Print the currently installed version of Airsched on the standard output.

**-h** , **--help**  
Produce that message and show usage.

**-b** , **--builtin**  
The sample BOM tree can be either built-in or parsed from input files. In that latter case, the -i/--input option must be specified as well

**-i** , **--input** <path-to-input-file>  
Path (absolute or relative) of the (CSV) input file specifying the schedule (flight-period) entries.

**-l** , **--log** <path-to-output-log-file>  
Path (absolute or relative) of the output log file.

**-r** , **--read_booking_request**  
Indicates that a booking request is given as a command-line option. That latter must then be given with the -b/--bkg_req option.

**-q** , **--bkg_req** <booking-request>  
Booking request word list (e.g. 'NCE BKK NCE 2007-04-21 2007-04-21 10:00:00 C 1 DF RO 5 NONE 10:0:0 2000.0 20.0'), which should be located at the end of the command line (otherwise, the other options would be interpreted as part of that booking request word list).

See the output of the 'airsched --help' command for default options.

## See Also

**[airsched-config](https://linux.die.net/man/1/airsched-config)** (1), **[airsched-library](https://linux.die.net/man/3/airsched-library)** (3)

## Support

Please report any bugs to [https://sourceforge.net/apps/trac/air-sched/report](https://sourceforge.net/apps/trac/air-sched/report)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)