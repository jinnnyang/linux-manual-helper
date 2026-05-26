---
title: siege.config(1) - Linux man page
source: "https://linux.die.net/man/1/siege.config"
---

# siege.config(1) - Linux man page

## Name

**siege.config** - builds a .siegerc template in the user's home directory.

## Introduction

With the release of version 2.00, siege supports a settings configuration file to permanently store runtime variables. The settings in this file are the default values for every siege invocation. They are superceded by command line options, so if the configuration file has a default "times = 10" and the user invokes siege with -t1000, then siege will run 1000 times and not 10.

When siege is installed on a system, a .siegerc file is installed in the installing user's home directory. This means that only the user who installed siege has a configuration file. The siege.config utility was designed to install a .siegerc file in the home directory of the user who invoked it. This makes it possible to have customized siege configuration on a per user basis.

## Invocation

The format for invoking siege.config is this:  
siege.config [no arguments]

## Author

Jeffrey Fulmer, et al. <[jeff@joedog.org](mailto:jeff@joedog.org)>

## Bugs

Report bugs to [jeff@joedog.org](mailto:jeff@joedog.org). Give a detailed description of the problem and report the version of siege that you are using.

## Copyright

Copyright © 2000 2001 2004 Jeffrey Fulmer, et al.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.

## Availability

The most recent released version of siege is available by anonymous FTP from sid.joedog.org in the directory pub/siege.

## See Also

***[siege](https://linux.die.net/man/1/siege)** (1) **layingsiege** (1)*

## Referenced By

**[layingsiege](https://linux.die.net/man/7/layingsiege)** (7), **[urls_txt](https://linux.die.net/man/5/urls_txt)** (5)