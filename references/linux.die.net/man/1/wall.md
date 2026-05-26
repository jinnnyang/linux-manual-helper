---
title: "wall(1): send message to everybody's terminal - Linux man pagetemu"
source: "https://linux.die.net/man/1/wall"
---

# wall(1) - Linux man page

## Name

wall -- send a message to everybody's terminal.

## Synopsis

**wall** [ **-n** ] [ **message** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECBc9m2oWI6tfD8bEpVvogw&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ8qdnm4p3ugLXFwCa_AxGHqcyepXrFEKSWiCM2lf7f_vRZoamX2LslmEBq58lXI3DtTiDHRJZH70UHOpZXhpPTMtwGBw) **Wall** sends a message to everybody logged in with their ***[mesg](https://linux.die.net/man/1/mesg)** (1)* permission set to **yes** . The message can be given as an argument to *wall* , or it can be sent to *wall* 's standard input. When using the standard input from a terminal, the message should be terminated with the **EOF** key (usually Control-D).

The length of the message is limited to 20 lines. For every invocation of *wall* a notification will be written to syslog, with facility **LOG_USER** and level **LOG_INFO** .

## Options

**-n**
: Suppresses the normal banner printed by *wall* , changing it to "Remote broadcast message". This option is only available for root if *wall* is installed set-group-id, and is used by ***rpc.walld** (8)* .

## Environment

*Wall* ignores the **TZ** variable - the time printed in the banner is based on the system's local time.

## See Also

***[mesg](https://linux.die.net/man/1/mesg)** (1)* , ***rpc.rwalld** (8)* .

## Author

Miquel van Smoorenburg, [miquels@cistron.nl](mailto:miquels@cistron.nl)

## Referenced By

**[apccontrol](https://linux.die.net/man/8/apccontrol)** (8), **[apmd](https://linux.die.net/man/8/apmd)** (8), **[cowthink](https://linux.die.net/man/1/cowthink)** (1), **[dump](https://linux.die.net/man/8/dump)** (8), **[rsyslog.conf](https://linux.die.net/man/5/rsyslog.conf)** (5), **[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5), **[upsmon](https://linux.die.net/man/8/upsmon)** (8)