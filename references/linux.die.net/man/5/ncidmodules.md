---
title: "ncidmodules.conf(5): ncid module config file - Linux man page"
source: "https://linux.die.net/man/5/ncidmodules.conf"
---

# ncidmodules.conf(5) - Linux man page

## Name

**ncidmodules.conf** - ncid module configuration file

## Description

The *ncidmodules.conf* file contains the configuration information for a *ncid* , output module and its init or rc file. Use *ncidmodules.conf* to to configure ncid for a particular output module, but use *ncid.conf* to configure ncid everytime it is started. For example, use *ncid.conf* to configure ncid for the server address, but use *ncidmodules.conf* to configure ncid to for ncid-page.

The *ncidmodules.conf* file is used to set options for:

> *ncid-hangup*  
> *ncid-initmodem*  
> *ncid-kpopup*  
> *ncid-mythtv*  
> *ncid-page*  
> *ncid-samba*  
> *ncid-speak*  
> *ncid-tivo*  
> *ncid-yac*

The *ncidmodules.conf* file understands 3 types of lines:

**blank line**
: skip it

**comment line, beginning with '#'**
: skip it

**shell variable set lines.**

The *ncidmodules.conf* file has a separate section for each module and describes each shell variable that can be configured. Some modules, like ncid-page and ncid-samba must be configured before use. Other modules may need to be configured or not require any configuration.

## Examples

Configure the email address for ncid-page in ncidmodules.conf.

> PageTo=<cellphone_number@carrier_Internet_address>

## Files

/etc/ncid/ncidmodules.conf  
[http://en.wikipedia.org/wiki/List_of_carriers_providing_SMS_transit](http://en.wikipedia.org/wiki/List_of_carriers_providing_SMS_transit)

## See Also

ncid.1, ncidtools.1, lcdncid.1, out2osd.1, ncidd.8 ncidmodules.1