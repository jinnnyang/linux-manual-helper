---
title: geoipupdate(1) - Linux man page
source: "https://linux.die.net/man/1/geoipupdate"
---

# geoipupdate(1) - Linux man page

## Name

geoipupdate - a program for updating the MaxMind GeoIP databases

## Synopsis

geoipupdate [-v] [-f licensefile]

## Description

geoipupdate automatically updates the GeoIP database for GeoIP subscribers. It connects to the MaxMind GeoIP Update server and checks for an updated database. If it finds an updated database, then it downloads it, uncompresses it, and installs it. If you are running a firewall, it requires that the DNS and HTTP (80) ports be open.

For example

*geoipupdate -v*

Performs the update in verbose mode.

## Options

-v

Verbose mode, prints out the steps that geoipupdate takes.

-d

Specify a custom directory target to install the GeoIP **datafile** (s). By default geoipupdate installs to /usr/share/GeoIP

-f

Specifies the configuration file that contains the license key. Defaults to /etc/GeoIP.conf

## Usage

Typically you'll want to write a weekly crontab that will run geoipupdate. Below is a sample crontab that runs geoipupdate on each Wednesday at noon:

: 
  # top of crontab
  
  MAILTO=[your@email.com](mailto:your@email.com)
  
  0 12 * * 3 BIN_DIR/geoipupdate
  
  # end of crontab

To use with a proxy server, set the http_proxy environment variable. E.g.
: export http_proxy="http://proxy-hostname:port"

## Return Codes

geoipupdate returns 0 on success, 1 on error.

## Files

*/etc/GeoIP.conf*

Configuration file for GeoIP, should contain license key.

## Author

Written by T.J. Mather

## Reporting Bugs

Report bugs to <[support@maxmind.com](mailto:support@maxmind.com)>

## Copyright

Copyright © 2011 MaxMind LLC

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

Visit <[http://www.maxmind.com/app/products](http://www.maxmind.com/app/products)> to sign up for a GeoIP subscription.

**[geoiplookup](https://linux.die.net/man/1/geoiplookup)** (1), **[crontab](https://linux.die.net/man/5/crontab)** (5)

## Referenced By

**[geoiplookup6](https://linux.die.net/man/1/geoiplookup6)** (1)