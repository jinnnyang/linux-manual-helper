---
title: "varnishadm(1): Control running varnish instance - Linux man page"
source: "https://linux.die.net/man/1/varnishadm"
---

# varnishadm(1) - Linux man page

## Name

varnishadm - Control a running varnish instance

## Synopsis

varnishadm [-t timeout] [-S secret_file] -T address:port [command [...]]

## Description

The varnishadm utility establishes a CLI connection using the -T and -S arguments.

If a command is given, the command and arguments are sent over the CLI connection and the result returned on stdout.

If no command argument is given varnishadm will pass commands and replies between the CLI socket and stdin/stdout.

## Options

**-t** *timeout*

: Wait no longer than this many seconds for an operation to finish.

**-S** *secret_file*
: Specify the authentication secret file. This should be the same -S argument as was given to varnishd. Only processes which can read the contents of this file, will be able to authenticate the CLI connection.

**-T address:port**
: Connect to the management interface at the specified address and port.

Available commands and parameters are documented in the **[varnishd](https://linux.die.net/man/1/varnishd)** (1) manual page. Additionally, a summary of commands can be obtained by issuing the *help* command, and a summary of parameters can be obtained by issuing the *param.show* command.

## Exit Status

If a command is given, the exit status of the varnishadm utility is zero if the command succeeded, and non-zero otherwise.

## Examples

Some ways you can use varnishadm::

```
varnishadm -T localhost:999 -S /var/db/secret vcl.use foo
echo vcl.use foo | varnishadm -T localhost:999 -S /var/db/secret
echo vcl.use foo | ssh vhost varnishadm -T localhost:999 -S /var/db/secret
```

## See Also

• **[varnishd](https://linux.die.net/man/1/varnishd)** (1)

## History

The varnishadm utility and this manual page were written by Cecilie Fritzvold. Converted to reStructured and updated in 2010 by Per Buer.

## Copyright

This document is licensed under the same licence as Varnish itself. See LICENCE for details.

• Copyright © 2007-2008 Linpro AS

• Copyright © 2008-2010 Redpill Linpro AS

• Copyright © 2010 Varnish Software AS

## Author

Cecilie Fritzvold, Per Buer