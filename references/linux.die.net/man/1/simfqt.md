---
title: simfqt(1) - Linux man page
source: "https://linux.die.net/man/1/simfqt"
---

# simfqt(1) - Linux man page

## Name

simfqt - Command-line interpreter for the C++ Simulated Fare Quote System Library

## Synopsis

**simfqt** [--prefix] [-v|--version] [-h|--help] [-b|--builtin] [-i|--input <path-to-input>] [-l|--log <path-to-output-log-file>]

## Description

*simfqt* is a small program showing how to use the SimFQT library.

*simfqt* accepts the following options:

**--prefix**  
Show the SimFQT installation prefix.

**-v** , **--version**  
Print the currently installed version of SimFQT on the standard output.

**-h** , **--help**  
Produce that message and show usage.

**-b** , **--builtin**  
The sample BOM tree can be either built-in or parsed from an input file. That latter must then be given with the -f/--fare option

**-f** , **--fare** <path-to-fare-input-file>  
Path (absolute or relative) of the (CSV) input file specifying the fare rules.

**-l** , **--log** <path-to-output-log-file>  
Path (absolute or relative) of the output log file.

See the output of the 'simfqt --help' command for default options.

## See Also

**[simfqt-config](https://linux.die.net/man/1/simfqt-config)** (1), **simfqt-parseFareRules** (1), **[simfqt-library](https://linux.die.net/man/3/simfqt-library)** (3)

## Support

Please report any bugs to [https://sourceforge.net/apps/trac/simfqt/report](https://sourceforge.net/apps/trac/simfqt/report)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)

## Referenced By

**[simfqt_parsefarerules](https://linux.die.net/man/1/simfqt_parsefarerules)** (1)