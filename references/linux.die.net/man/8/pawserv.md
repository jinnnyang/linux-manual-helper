---
title: pawserv(8) - Linux man page
source: "https://linux.die.net/man/8/pawserv"
---

# pawserv(8) - Linux man page

## Name

pawserv - CERNLIB program for serving PAW histograms remotely

## Description

**pawserv** is the server for distributed PAW. It listens for connections on port 345. **pawserv** is not in general run from the command line, but only via ***inetd** (8)* . From the PAW client side, a remote PAW session is invoked with the RLOGIN *hostname* command. Distributed PAW is documented fully in chapter 8 of the PAW user's guide, available in PostScript format at this URL:

[http://wwwinfo.cern.ch/asdoc/psdir/paw.ps.gz](http://wwwinfo.cern.ch/asdoc/psdir/paw.ps.gz)

Please note that **pawserv** receives unencrypted passwords over the network. It should therefore be used only within a trusted LAN.

## Files

[bu] */etc/inetd.conf* - specifies how inetd should call pawserv

## See Also

[bu] ***[paw](https://linux.die.net/man/1/paw)** (1)*  
[bu] ***inetd** (8)*  
[bu] ***inetd.conf** (5)*

**pawserv** is part of the CERNLIB CSPACK package, which is documented at [http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz](http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz) (PostScript) or [http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html](http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html) (HTML).

## Author

This manual page was written by Kevin McCarty <[kmccarty@debian.org](mailto:kmccarty@debian.org)> for the Debian GNU/Linux system (but may be used by others).

## Name

pawserv - CERNLIB program for serving PAW histograms remotely

## Description

**pawserv** is the server for distributed PAW. It listens for connections on port 345. **pawserv** is not in general run from the command line, but only via ***inetd** (8)* . From the PAW client side, a remote PAW session is invoked with the RLOGIN *hostname* command. Distributed PAW is documented fully in chapter 8 of the PAW user's guide, available in PostScript format at this URL:

[http://wwwinfo.cern.ch/asdoc/psdir/paw.ps.gz](http://wwwinfo.cern.ch/asdoc/psdir/paw.ps.gz)

Please note that **pawserv** receives unencrypted passwords over the network. It should therefore be used only within a trusted LAN.

## Files

[bu] */etc/inetd.conf* - specifies how inetd should call pawserv

## See Also

[bu] ***[paw](https://linux.die.net/man/1/paw)** (1)*  
[bu] ***inetd** (8)*  
[bu] ***inetd.conf** (5)*

**pawserv** is part of the CERNLIB CSPACK package, which is documented at [http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz](http://wwwinfo.cern.ch/asdoc/psdir/cspack.ps.gz) (PostScript) or [http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html](http://wwwinfo.cern.ch/asdoc/WWW/cspack/cspmain/cspmain.html) (HTML).

## Author

This manual page was written by Kevin McCarty <[kmccarty@debian.org](mailto:kmccarty@debian.org)> for the Debian GNU/Linux system (but may be used by others).