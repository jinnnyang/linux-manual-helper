---
title: dircproxy-crypt(1) - Linux man page
source: "https://linux.die.net/man/1/dircproxy-crypt"
---

# dircproxy-crypt(1) - Linux man page

## Name

**dircproxy-crypt** - Generate encrypted password for **dircproxy**

## Synopsis

**dircproxy-crypt** [ **-hv** ] [ **password** ]...

## Description

**dircproxy-crypt** generates encrypted passwords for the **[dircproxy](https://linux.die.net/man/1/dircproxy)** (1) configuration file. These passwords are used in the ' **password** ' configuration option of a connection class, and are compared to the password you configure your IRC client to use.

If you do not supply any plain text passwords to encrypt on the command line then **dircproxy-crypt** , when run, will ask you for one on standard input. It will display the encrypted version of each password, created using your system's **[crypt](https://linux.die.net/man/3/crypt)** (3) function and a random salt, on standard output.

## Options

**-h**

Displays a brief help message detailing the command-line arguments, then exits.

**-m**

Create a MD5 password hash

**-v**

Displays the **dircproxy** version number that this version of **dircproxy-crypt** comes with, then exits.

## See Also

**[dircproxy](https://linux.die.net/man/1/dircproxy)** (1) **[crypt](https://linux.die.net/man/3/crypt)** (3)

## Bugs

Please submit and review bug reports at:

[http://code.google.com/p/dircproxy/issues/list](http://code.google.com/p/dircproxy/issues/list)

## Author

Written by Scott James Remnant <[scott@netsplit.com](mailto:scott@netsplit.com)>.

Current maintainership by Noel Shrum and Francois Harvey

## Copyright

Copyright © 2000-2003 Scott James Remnant <scott at netsplit dot com>

Copyright © 2004-2008 Francois Harvey <contact at francoisharvey dot ca>

Copyright © 2008-2009 Noel Shrum <noel dot w8tvi at gmail dot com>

Francois Harvey <contact at francoisharvey dot ca>
**dircproxy** is distributed under the *GNU General Public License* .