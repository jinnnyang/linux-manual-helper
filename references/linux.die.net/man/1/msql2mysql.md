---
title: msql2mysql(1) - Linux man page
source: "https://linux.die.net/man/1/msql2mysql"
---

# msql2mysql(1) - Linux man page

## Name

msql2mysql - convert mSQL programs for use with MySQL

## Synopsis

**msql2mysql** *C-source-file* **...**

## Description

Initially, the MySQL C API was developed to be very similar to that for the mSQL database system. Because of this, mSQL programs often can be converted relatively easily for use with MySQL by changing the names of the C API functions.

The **msql2mysql** utility performs the conversion of mSQL C API function calls to their MySQL equivalents. **msql2mysql** converts the input file in place, so make a copy of the original before converting it. For example, use **msql2mysql** like this:

: 
  ```
  shell>  cp client-prog.c client-prog.c.orig
   shell>  msql2mysql client-prog.c
   client-prog.c converted
  ```

Then examine client-prog.c and make any post-conversion revisions that may be necessary.

**msql2mysql** uses the **replace** utility to make the function name substitutions. See **[replace](https://linux.die.net/man/1/replace)** (1).

## Copyright

Copyright © 1997, 2012, Oracle and/or its affiliates. All rights reserved.

This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.

This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA or see [http://www.gnu.org/licenses/](http://www.gnu.org/licenses/).

## See Also

For more information, please refer to the MySQL Reference Manual, which may already be installed locally and which is also available online at [http://dev.mysql.com/doc/](http://dev.mysql.com/doc/).

## Author

Oracle Corporation ([http://dev.mysql.com/](http://dev.mysql.com/)).

## Referenced By

**[mysqld](https://linux.die.net/man/1/mysqld)** (1)