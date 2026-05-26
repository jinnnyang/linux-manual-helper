---
title: bucardo(3) - Linux man page
source: "https://linux.die.net/man/3/bucardo"
---

# bucardo(3) - Linux man page

## Name

Bucardo - Postgres multi-master replication system

## Version

This document describes version 4.4.7 of Bucardo

## Website

The latest news and documentation can always be found at:

[http://bucardo.org/](http://bucardo.org/)

## Description

Bucardo is a Perl module that replicates Postgres databases using a combination of Perl, a custom database schema, Pl/Perlu, and Pl/Pgsql.

Bucardo is unapologetically extremely verbose in its logging.

Full documentation can be found on the website, or in the files that came with this distribution. See also the documentation for the bucardo_ctl program.

## Dependencies

* DBI (1.51 or better) * DBD::Pg (2.0.0 or better) * Sys::Hostname * Sys::Syslog * DBIx::Safe ## Try 'yum install perl-DBIx-Safe' or visit bucardo.org

## Bugs

Bugs should be reported to [bucardo-general@bucardo.org](mailto:bucardo-general@bucardo.org). A list of bugs can be found at [http://bucardo.org/bugs.html](http://bucardo.org/bugs.html)

## Credits

Bucardo was originally developed and funded by Backcountry.com, who have been using versions of it in production since 2002. Jon Jensen <[jon@endpoint.com](mailto:jon@endpoint.com)> wrote the original version.

## Author

Greg Sabino Mullane <[greg@endpoint.com](mailto:greg@endpoint.com)>

## License And Copyright

Copyright © 2005-2010 Greg Sabino Mullane <[greg@endpoint.com](mailto:greg@endpoint.com)>.

This software is free to use: see the LICENSE file for details.