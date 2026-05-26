---
title: htpasswd.thttpd(1) - Linux man page
source: "https://linux.die.net/man/1/htpasswd.thttpd"
---

# htpasswd.thttpd(1) - Linux man page

## Name

htpasswd - manipulate HTTP-server password files

## Synopsis

**htpasswd** [ **-c** ] *passwordfile username*

## Description

Sets a user's password in an *httpd-style* password file. The -c flag creates a new file.

## Author

Rob McCool. Modified 29aug97 by Jef Poskanzer to accept new password on stdin, if stdin is a pipe or file. This is necessary for use from CGI.