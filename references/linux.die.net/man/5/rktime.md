---
title: "rktime.conf(5): config file for rktime - Linux man pagetemu"
source: "https://linux.die.net/man/5/rktime.conf"
---

# rktime.conf(5) - Linux man page

## Name

rktime.conf - configuration file for rktime (1)

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENk8o_gqr2ILJedgxLnlAWg&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQHO74u_xLr3uMJh6SRi6IPGlBw4Y2LEhv8oQttwr6q-WEIJVaLnJe4tf9OM_KNOADLkPi1JfUDSGg753T69c8Ml5V2wg)

The file *rktime.conf* contains variables to override default settings of the rktime utility. The file rktime.conf is optional. Typically this would be used to change the default set of timezones displayed.

*rktime.conf* is located in the /etc directory.

The file must only be owned by root or bin, must only be associated with group root or group bin. It should not have others write or others execute permission set.

To set a new set of timezones to display, a line like the following should be set

ZONES="US/Pacific US/Eastern UTC Europe/London"

*rktime* also provides for users to have a file named *.rktime.conf* in their home directories. A user's individual settings override the global settings. The format of *.rktime.conf* is the same as *rktime.conf.*

The following three variables can be set to change the default colors used.

WEEKDAY_COLOR=$GREEN

AFTERHOURS_COLOR=$BLUE

WEEKEND_COLOR=$WHITE

Valid color settings are BLACK, RED, GREEN, YELLOW, BLUE, PURPLE, CYAN, and WHITE.

By default, offsets from UTC are not shown. To show these, time offsets, set:

TIMEOFFSET=on

By default, color is used. To change the default to off, set:

COLOR=off

By default, the time format used is 24 hour time. To change this to 12 hour time, set:

TIMEFORMAT=12h

## See Also

rktime (1)

## Author

G. Richard Keech ([rkeech@rehdat.com](mailto:rkeech@rehdat.com))