---
title: "mailstat.pl(1): shows mail-arrival statistics - Linux man page"
source: "https://linux.die.net/man/1/mailstat.pl"
---

# mailstat.pl(1) - Linux man page

## Name

mailstat.pl - shows mail-arrival statistics

## Synopsis

mailstat [-klmots] [logfile]

## Description

**mailstat.pl** example program using Log::Procmail to mimic **[mailstat](https://linux.die.net/man/1/mailstat)** (1)

mailstat parses a procmail-generated $LOGFILE and displays a summary about the messages delivered to all folders (total size, average size, nr of messages). The $LOGFILE is truncated to zero length, unless the *-k* option is used. Exit code 0 if mail arrived, 1 if no mail arrived.

## Options

*-k*

keep logfile intact

*-l*

long display format

*-m*

merge any errors into one line

*-o*

use the old logfile

*-t*

terse display format

*-s*

silent in case of no mail

## Notes

Customise to your heart's content, this program is only provided as a guideline.

## Author

This program was written by Philippe 'BooK' Bruhat as an example of use for Log::Procmail. It mimics **[mailstat](https://linux.die.net/man/1/mailstat)** (1) as much as possible.

The original **[mailstat](https://linux.die.net/man/1/mailstat)** (1) was created by S.R. van den Berg, The Netherlands.

The original manual page was written by Santiago Vila <[sanvila@debian.org](mailto:sanvila@debian.org)> for the Debian GNU/Linux distribution (but may be used by others).

## Copyright

Copyright © 2002-2005, Philippe Bruhat. All Rights Reserved.

## License

This script is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License (see [http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html))

## See Also

perl, Log::Procmail.