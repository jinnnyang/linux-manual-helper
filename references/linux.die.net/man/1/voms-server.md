---
title: voms-server.pl(1) - Linux man page
source: "https://linux.die.net/man/1/voms-server.pl"
---

# voms-server.pl(1) - Linux man page

## Name

```
voms-server.pl
```

## Synopsis

```
A simple VOMS https server using the VOMS::Lite library.
```

## Description

```
This server porvides a minimal, non-forking example of a VOMS server interface for obtaining VOMS attribute certificates.

 It loosely follows the principles of REST where the client simply uses a  GET method to request Attributes they want:
 GET https://voms.server.fqdn:port/VO/Subgroup/.../Role=role/Capability=capability

This example server doesn't fork
It relies upon a pecularity of the Net::SSLeay verify callback implementation
  i.e. if Net::SSLeay has verified the incoming credentials to its satisfaction
  then the callback can be used to construct the certificate chain if not then it doesn't
Therefore it cannot be made to handle GSI proxy certificates without patching NetSSLeay.
```

## See Also

VOMS::Lite

If you want a well behaved server consider using Apache with mod_ssl and mod_perl. If you want proxy certificates to be able to acces a service like this consider using Apache with mod_gridsite and mod_perl

This script was originally designed for SHEBANGS , a JISC funded project at The University of Manchester. [http://www.mc.manchester.ac.uk/projects/shebangs/](http://www.mc.manchester.ac.uk/projects/shebangs/)

Mailing list, [shebangs@listserv.manchester.ac.uk](mailto:shebangs@listserv.manchester.ac.uk)

Mailing list, [voms-lite@listserv.manchester.ac.uk](mailto:voms-lite@listserv.manchester.ac.uk)

## Author

Mike Jones <[mike.jones@manchester.ac.uk](mailto:mike.jones@manchester.ac.uk)>

## Copyright And License

Copyright © 2006 by Mike Jones

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.