---
title: htnotify(1) - Linux man page
source: "https://linux.die.net/man/1/htnotify"
---

# htnotify(1) - Linux man page

## Name

htnotify - sends email notifications about out-dated web pages discovered by htmerge

## Synopsis

**htnotify** *[options]*

## Description

*Htnotify* scans the document database created by *htmerge* and sends an email message for every page that is out of date. Please have a look at the ht://Dig notification manual for instructions on how to set up this service.

## Options

**-b *database***
: Specifies an alternative database than what is specified in the configuration file.

**-c *configfile***
: Use the specified *configfile* instead of the default. **-v** Verbose mode. This increases the verbosity of the program. Used once will display a log of what email messages were sent. Used more than once will display information about each document that has email notification set.

## Files

**/etc/htdig/htdig.conf**
: The default configuration file.

## See Also

Please refer to the HTML pages (in the htdig-doc package) **/usr/share/doc/htdig-doc/html/index.html** and the manual pages ***[htdig](https://linux.die.net/man/1/htdig)** (1)* and ***[htmerge](https://linux.die.net/man/1/htmerge)** (1)* for a detailed description of ht://Dig and its commands.

## Author

This manual page was written by Christian Schwarz, modified by Stijn de Bekker, based on the HTML documentation of ht://Dig.

## Referenced By

**[htfuzzy](https://linux.die.net/man/1/htfuzzy)** (1), **[rundig](https://linux.die.net/man/1/rundig)** (1)