---
title: zserv(8) - Linux man page
source: "https://linux.die.net/man/8/zserv"
---

# zserv(8) - Linux man page

## Name

zserv - CERNLIB server program for transferring ZEBRA formatted files

## Description

**zserv** is the server for the ZFTP file transfer program. It listens for connections on port 346. **zserv** is not in general run from the command line, but only via ***inetd** (8)* .

Please note that, like many other FTP servers, **zserv** receives unencrypted passwords over the network. It should therefore be used only within a trusted LAN.

## Files

[bu] */etc/inetd.conf* - specifies how inetd should call zserv

## See Also

[bu] ***[zftp](https://linux.die.net/man/1/zftp)** (1)*  
[bu] ***inetd** (8)*  
[bu] ***inetd.conf** (5)*

**zserv** is part of the CERNLIB CSPACK package, documented fully at [http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz](http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz) (PostScript) or [http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html](http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html) (HTML).

## Author

This manual page was written by Kevin McCarty <[kmccarty@debian.org](mailto:kmccarty@debian.org)> for the Debian GNU/Linux system (but may be used by others).

## Name

zserv - CERNLIB server program for transferring ZEBRA formatted files

## Description

**zserv** is the server for the ZFTP file transfer program. It listens for connections on port 346. **zserv** is not in general run from the command line, but only via ***inetd** (8)* .

Please note that, like many other FTP servers, **zserv** receives unencrypted passwords over the network. It should therefore be used only within a trusted LAN.

## Files

[bu] */etc/inetd.conf* - specifies how inetd should call zserv

## See Also

[bu] ***[zftp](https://linux.die.net/man/1/zftp)** (1)*  
[bu] ***inetd** (8)*  
[bu] ***inetd.conf** (5)*

**zserv** is part of the CERNLIB CSPACK package, documented fully at [http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz](http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz) (PostScript) or [http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html](http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html) (HTML).

## Author

This manual page was written by Kevin McCarty <[kmccarty@debian.org](mailto:kmccarty@debian.org)> for the Debian GNU/Linux system (but may be used by others).