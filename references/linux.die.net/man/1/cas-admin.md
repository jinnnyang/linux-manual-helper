---
title: cas-admin(1) - Linux man page
source: "https://linux.die.net/man/1/cas-admin"
---

# cas-admin(1) - Linux man page

## Name

cas-admin - Administrator tools for building rpm/server database.

## Description

*cas-admin* is a tool used to build necessary data for use with cas.

## Options

**-s**
: Populate server database for automatic processing of core files.

**-b**
: Populate a database with debug kernel information.

**-p**
: Purge data based on set days (see purge options)

## Purge Options

**-d**
: Define how many days back you wish to purge data, default is 90 days.

## Resources

A configuration file is maintained in /etc/cas.conf.

## Author

Written by Adam Stokes

## Reporting Bugs

Report bugs to <[astokes@redhat.com](mailto:astokes@redhat.com)>.

## Copyright

Copyright © 2007-2009 Adam Stokes  
This is free software. You may redistribute copies of it under the terms of the GNU General Public License <[http://www.gnu.org/licenses/gpl.html](http://www.gnu.org/licenses/gpl.html)>. There is NO WARRANTY, to the extent permitted by law.

## See Also

Full documentation should be found in /usr/share/doc/cas-<version>.