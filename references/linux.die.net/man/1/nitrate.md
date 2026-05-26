---
title: "nitrate(1): interpreter for Nitrate Python API - Linux man page"
source: "https://linux.die.net/man/1/nitrate"
---

# nitrate(1) - Linux man page

## Name

nitrate - Command line interpreter for the Nitrate Python API

## Synopsis

nitrate

## Description

python-nitrate provides a high-level Python interface to the Nitrate test case management system. The package also provides standalone script 'nitrate' which allows easy experimenting with the interface directly from the Python interpreter by importing all available objects and enabling the readline support.

In short, after setting your configuration you can easily manipulate all Nitrate objects from the command line, for example:

```
$ nitrate
>>> for case in  TestRun (123):
...     print case
```

## Configuration

To be able to contact the Nitrate server a minimal user config file ~/.nitrate has to be provided in the user home directory:

```
[nitrate]
url = https://nitrate.server/xmlrpc/
```

## See Also

python-nitrate

## Author

Petr Šplíchal < *[psplicha@redhat.com](mailto:psplicha@redhat.com)* >