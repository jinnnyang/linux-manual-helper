---
title: "cas(1): configure core analysis environment - Linux man page"
source: "https://linux.die.net/man/1/cas"
---

# cas(1) - Linux man page

## Name

cas - Tool to configure core analysis environment.

## Description

*cas* is a tool used to automatically configure an environment for
: viewing coredumps.

## Options

**-i** *identifier*
: Specify an id to associate with current cas job, normally a support ticket of some sort.

**-f** *file*
: Define a core file to be processed.

**-e** *email*
: Provide an email address for result notification

**-m**
: Extract current loaded modules from debug kernels.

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

## Referenced By

**[alcc](https://linux.die.net/man/1/alcc)** (1), **[amule](https://linux.die.net/man/1/amule)** (1), **[amuled](https://linux.die.net/man/1/amuled)** (1), **[wxcas](https://linux.die.net/man/1/wxcas)** (1)