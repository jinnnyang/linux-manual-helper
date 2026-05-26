---
title: "fail2ban-server(1): start server - Linux man page"
source: "https://linux.die.net/man/1/fail2ban-server"
---

# fail2ban-server(1) - Linux man page

## Name

fail2ban-server - start the server

## Synopsis

**fail2ban-server** [ *OPTIONS* ]

## Description

Fail2Ban v0.8.2 reads log file that contains password failure report and bans the corresponding IP addresses using firewall rules.

Only use this command for debugging purpose. Start the server with fail2ban-client instead. The default behaviour is to start the server in background.

## Options

**-b**
: start in background

**-f**
: start in foreground

**-s** <FILE>
: socket path

**-x**
: force execution of the server (remove socket file)

**-h** , **--help**
: display this help message

**-V** , **--version**
: print the version

## Author

Written by Cyril Jaquier <[cyril.jaquier@fail2ban.org](mailto:cyril.jaquier@fail2ban.org)>. Many contributions by Yaroslav O. Halchenko <[debian@onerussian.com](mailto:debian@onerussian.com)>.

## Reporting Bugs

Report bugs on [https://github.com/fail2ban/fail2ban/issues](https://github.com/fail2ban/fail2ban/issues)

## Copyright

Copyright © 2004-2008 Cyril Jaquier  
Copyright of modifications held by their respective authors. Licensed under the GNU General Public License v2 (GPL).

## See Also

***[fail2ban-client](https://linux.die.net/man/1/fail2ban-client)** (1)*

## Referenced By

**[fail2ban-regex](https://linux.die.net/man/1/fail2ban-regex)** (1)