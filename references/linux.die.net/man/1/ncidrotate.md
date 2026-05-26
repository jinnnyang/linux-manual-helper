---
title: ncidrotate(1) - Linux man page
source: "https://linux.die.net/man/1/ncidrotate"
---

# ncidrotate(1) - Linux man page

## Name

**ncidrotate** - keep lines in cidcall.log after it is rotated

## Synopsis

**ncidrotate** {prerotate|postrotate}

## Description

The NCID log rotation module is normally found in **/usr/share/ncid** directory.

**Ncidrotate** is called by */etc/logrotate.d/ncid* and will keep a number of lines in cidcall.log after rotation. The default is 0 lines kept. The configuration file for logrotate is */etc/ncid/ncidrotate.conf*

## Files

/etc/ncid/ncidrotate.conf

## See Also

ncidrotate.conf.5, ncidd.8, sip2ncid.8