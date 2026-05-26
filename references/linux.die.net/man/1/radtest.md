---
title: radtest(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/radtest"
---

# radtest(1) - Linux man page

## Name

radtest - send packets to a RADIUS server, show reply

## Synopsis

**radtest** [ **-d** *raddb_directory* ] [ **-t** *pap/chap/mschap* ] [ **-x** *]* [ **-4** *]* [ **-6** *] user* password radius-server nas-port-number secret [ **ppphint** ] [ **nasname** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL1MQ1rap1hXkwUzxBT0QE4&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRonrJNswo5tABgSAWTfUM6MRE-_Grb3zVisHvYP23FKroOnYKvuS4nLEKekrY-dva0YBNdyC07FfggJ5Euft-R-gtpDw) **radtest** is a frontend to ***[radclient](https://linux.die.net/man/1/radclient)** (1)* . It generates a list of attribute/value pairs based on the command line arguments, and feeds these into **radclient** . It's a fast and convenient way to test a radius server.

## Options

-d *raddb_directory*
: The directory that contains the RADIUS dictionary files. Defaults to */etc/raddb* .

-t *pap/chap/mschap/eap-md5*
: Choose the authentiction method to use. e.g. "-t pap", "-t chap", "-t mschap", or "-t eap-md5",. Defaults to "pap". Using EAP-MD5 requires that the "radeapclient" program is installed.

-x
: Enables debugging output for the RADIUS client.

-4
: Use NAS-IP-Address for the NAS address (default)

-6
: Use NAS-IPv6-Address for the NAS address (default)

user
: Username to send.

password
: Password of the user.

radius-server
: 
  Hostname or IP address of the radius server. Optionally,
  
  you may specify a port by appending :port

nas-port-number
: The value of the NAS-Port attribute. Is an integer between 0 and 2^31, and it really doesn't matter what you put here. *10* will do fine.

secret
: The shared secret for this client.

ppphint
: If you put an integer > 0 here, radtest (or actually radclient) will add the attribute *Framed-Protocol = PPP* to the request packet.

nasname
: If present, this will be resolved to an IP address and added to the request packet as the *NAS-IP-Address* attribute. If you don't specify it, the local hostname of the system will be used.

## See Also

***[radiusd](https://linux.die.net/man/8/radiusd)** (8)* , ***[radclient](https://linux.die.net/man/1/radclient)** (1)* .

## Author

Miquel van Smoorenburg, [miquels@cistron.nl](mailto:miquels@cistron.nl).