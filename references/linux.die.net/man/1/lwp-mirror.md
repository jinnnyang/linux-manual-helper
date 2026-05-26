---
title: "lwp-mirror(1): Simple mirror utility - Linux man page"
source: "https://linux.die.net/man/1/lwp-mirror"
---

# lwp-mirror(1) - Linux man page

## Name

lwp-mirror - Simple mirror utility

## Synopsis

```
lwp-mirror [-v] [-t timeout] <url> <local file>
```

## Description

This program can be used to mirror a document from a WWW server. The document is only transfered if the remote copy is newer than the local copy. If the local copy is newer nothing happens.

Use the "-v" option to print the version number of this program.

The timeout value specified with the "-t" option. The timeout value is the time that the program will wait for response from the remote server before it fails. The default unit for the timeout value is seconds. You might append "m" or "h" to the timeout value to make it minutes or hours, respectively.

Because this program is implemented using the LWP library, it only supports the protocols that LWP supports.

## See Also

lwp-request, LWP

## Author

Gisle Aas <[gisle@aas.no](mailto:gisle@aas.no)>