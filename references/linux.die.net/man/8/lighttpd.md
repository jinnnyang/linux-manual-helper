---
title: lighttpd(8) - Linux man page
source: "https://linux.die.net/man/8/lighttpd"
---

# lighttpd(8) - Linux man page

## Name

lig *httpd* - a fast, secure and flexible web server

## Synopsis

**lig *httpd*** [ **-ptDvVh** ] **-f** *configfile* [ **-m** *moduledir* ]

## Description

**lighttpd** (pronounced 'lighty') is an advanced HTTP daemon that aims to be secure, fast, compliant and very flexible. It has been optimized for high performance. Its feature set includes, but is not limited to, FastCGI, CGI, basic and digest HTTP authentication, output compression, URL rewriting.

This manual page only lists the command line arguments. For details on how to configure **lig *httpd*** and its modules see the files in the doc-directory.

## Options

The following options are supported:

**-f** *configfile*
: Load configuration file *configfile* .

**-m** *moduledir*
: Use *moduledir* as the directory that contains modules, instead of the default.

**-p**
: Print the parsed configuration file in its internal form and exit.

**-t**
: Test the configuration file for syntax errors and exit.

**-D**
: Do not daemonize (go into background). The default is to daemonize.

**-v**
: Show version and exit.

**-V**
: Show compile-time features and exit.

**-h**
: Show a brief help message and exit.

## Files

/etc/lig *httpd/lighttpd.conf*
: The standard location for the configuration file.

/var/run/lig *httpd.pid*
: The standard location for the PID of the running **lig *httpd*** process.

## See Also

Online Documentation: [http://wiki.lighttpd.net/](http://wiki.lighttpd.net/)

***[spawn-fcgi](https://linux.die.net/man/1/spawn-fcgi)** (1)*

*Hypertext Transfer Protocol -- HTTP/1.1* , RFC 2616.

*HTTP Authentication: Basic and Digest Access Authentication* , RFC 2617.

*The Common Gateway Interface Version 1.1* , RFC 3875.

*The FastCGI specification* .

## Author

Jan Kneschke <[jan@kneschke.de](mailto:jan@kneschke.de)>