---
title: "system-config-httpd(1): HTTPD config utility - Linux man page"
source: "https://linux.die.net/man/1/system-config-httpd"
---

# system-config-httpd(1) - Linux man page

## Name

system-config- *httpd* - HTTPD configuration utility

## Syntax

system-config- *httpd*

## Description

This is a new graphical tool to configure the common web server Apache in an easy and simple way. It supports the basic configuration options and even allows to set up multiple virtual hosts.

## Options

None

## Files

*/usr/bin/system-config-* httpd  
*/usr/share/system-config-* httpd/*  
*/etc/alchemist/switchboard/system-config-* httpd.switchboard.adl  
*/etc/alchemist/namespace/system-config-* httpd/local.adl  
*/etc/alchemist/namespace/system-config-* httpd/rpm.adl  
*/var/cache/alchemist/system-config-* httpd/*

## Examples

To run this program simply type:

system-config- *httpd*

## See Also

***[httpd](https://linux.die.net/man/8/httpd)** (8)*

## Bugs

Not all possible checks for correct values are done yet.

The current /etc/ *httpd/conf/httpd.conf* file is **NOT** parsed, so changing the configuration with system-config- *httpd* will overwrite any manual changes to the httpd.conf file or the changes done with system-config-httpd are discarded. In case of overwriting the manually editied file a backup file will be generated.

## Authors

Philipp Knirsch <[pknirsch@redhat.com](mailto:pknirsch@redhat.com)>  
Jonathan Blandford <[jrb@redhat.com](mailto:jrb@redhat.com)>