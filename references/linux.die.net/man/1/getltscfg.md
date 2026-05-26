---
title: "getltscfg(1): LTSP config variables - Linux man page"
source: "https://linux.die.net/man/1/getltscfg"
---

# getltscfg(1) - Linux man page

## Name

getltscfg - get LTSP configuration variables

## Synopsis

*getltscfg* [options] [keyword]

## Description

getltscfg gets the configuration values defined in /etc/lts.conf, and outputs those values in in a way meant to be evaluated in a shell script.

## Options

-a, --all
: output all keywords

-c, --configfile
: use an alternate configuration file. default is */etc/lts.conf*

-h, --help
: displays help

-n, --hostname
: look for configuratons specific to the given hostname

-v, --verbose
: increase the verbosity

## Resources

[http://ltsp.org](http://ltsp.org/)

## Copying

(c) 1999,2003,2006 by James A. McQuillan (McQuillan Systems, LLC), This software is distributed under the terms and conditions of the GNU General Public License.