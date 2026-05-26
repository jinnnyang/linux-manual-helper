---
title: "qfaxreader(1): multipage TIFF/FAX viewer - Linux man page"
source: "https://linux.die.net/man/1/qfaxreader"
---

# qfaxreader(1) - Linux man page

## Name

qfaxreader - A multipage TIFF/FAX viewer

## Synopsis

qfaxreader [ *tiff-file* ]

## Description

*QFaxReader* is a color/monochrome multipage tiff files visualisation utility. Is designed for the users who receive faxes using computers.

## Features

* Handle multi page tiff/fax files (even color)  
* Correctly display fax images in any resolution  
* Fullscreen mode  
* Printing fax files (multiple pages per sheet)  
* Image transformation (rotate left, rotate right, vertical flip)  
* Arbitrary zoom fax images  
* Sidebar with easy navigation through directories  
* AutoRefresh + notification for new facsimiles  
* Aliases database for replacing faxes id's with real name  
If you don't have gdbm or db library installed, this feature is disabled.

* Export in all format which your QT have support  
* Experimental internationalization support  
* CID support

## Warning

Export feature overwrite files without any notification.

## Options

* Configure path by right clicking "Home" tool button  
* Configure autorefresh parameter by right clicking "Refresh" tool button  
* To delete unwanted files, right click item and chose "Delete"  
* To rename a fax file, right click item and chose "Rename"  
* To replace id with real name, right click item and chose "Alias"

## Author

Copyright © 2002-2006 by Serghei Amelian <[serghei.amelian@gmail.com](mailto:serghei.amelian@gmail.com)>

## Contributions

* Hans-Peter Jansen <[hpj@urpla.net](mailto:hpj@urpla.net)> some bugfixes and improvements in earlier versions of QFaxReader

* Aidan Van Dyk <[aidan@highrise.ca](mailto:aidan@highrise.ca)> initial patch for CID support

* Grant Parnell <[grant@everythinglinux.com.au](mailto:grant@everythinglinux.com.au)> donate to me a hdd with many Linux distributions

* Ion-Mihai Tetcu <[itetcu@people.tecnik93.com](mailto:itetcu@people.tecnik93.com)> FreeBSD port maintainer

* Stan Vasilyev <[stan.vasilyev@csun.edu](mailto:stan.vasilyev@csun.edu)> Debian package maintainer

## Thanks to

* Romanian Linux User Group ([http://www.lug.ro/](http://www.lug.ro/)) for support me over years in various problems  
* QFaxReader users for support and suggestions

## Url

[http://qfaxreader.sourceforge.net/](http://qfaxreader.sourceforge.net/)