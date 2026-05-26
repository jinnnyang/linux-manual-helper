---
title: cert-req.pl(1) - Linux man page
source: "https://linux.die.net/man/1/cert-req.pl"
---

# cert-req.pl(1) - Linux man page

## Name

```
proxy-init.pl
```

## Synopsis

```
proxy-init [ -cert /path/to/cert.pem ] \
           [ -key /path/to/cert's/key.pem ] \
           [ -out /path/to/save/proxy ] \
           [ -vomsAC /path/to/VOMS/AC ] \.
           [ -lifetime N (hours, default 12 hours) ] \
           [ -pl N  ] \
           [ -(old|new|rfc|limited)]
```

## Description

Creates a 512 bit proxy certificate optionally including a VOMS attribute certificate.

## See Also

This module was originally designed for SHEBANGS , a JISC funded project at The University of Manchester. [http://www.mc.manchester.ac.uk/projects/shebangs/](http://www.mc.manchester.ac.uk/projects/shebangs/)

Mailing list, [shebangs@listserv.manchester.ac.uk](mailto:shebangs@listserv.manchester.ac.uk)

Mailing list, [voms-lite@listserv.manchester.ac.uk](mailto:voms-lite@listserv.manchester.ac.uk)

## Author

Mike Jones <[mike.jones@manchester.ac.uk](mailto:mike.jones@manchester.ac.uk)>

## Copyright And License

Copyright © 2006 by Mike Jones

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.