---
title: "radwho(1): online users - Linux man pagetemu"
source: "https://linux.die.net/man/1/radwho"
---

# radwho(1) - Linux man page

## Name

radwho - show online users

## Synopsis

**radwho** [ **-c** ] [ **-d** *raddb_directory* ] [ **-f** ] [ **-i** ] [ **-n** ] [ **-N** *nas_ip_address* ] [ **-p** ] [ **-P** *nas_port* ] [ **-r** ] [ **-R** ] [ **-s** ] [ **-S** ] [ **-u** *user* ] [ **-U** *user* ] [ **-Z** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL1MQ1rap1hXkwUzxBT0QE4&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTW2tCaQqIuS8eTfCOJVubYauy8xm3uGSh67U6iqkUolUpvI5wwx2CrMguEtOVSohabCdooUAiY7CeiAP8ScluUONWYBA)

The FreeRADIUS server can be configured to maintain an active session database in a file called *radutmp* . This utility shows the content of that session database.

## Options

-c

Shows caller ID (if available) instead of the full name.
-d *raddb_directory*
: The directory that contains the RADIUS configuration files. Defaults to */etc/raddb* .

-f

Behave as the 'fingerd' daemon - waits for one line of input, then prints the output with lines \r\n terminated.

-i

Shows the session ID instead of the full name.

-n

Normally radwho looks up the username in the systems password file, and shows the full username as well. The **-n** flags prevents this.
-N *nas_ip_address*
: Show only those entries which match the given NAS IP address.

-p

Adds an extra column for the port type - I for ISDN, A for Analog.
-P *nas_port*
: Show only those entries which match the given NAS port.

-r

Outputs all data in *raw* format - no headers, no formatting, fields are comma-separated.

-R

Output all data in RADIUS attribute format. All fields are printed.

-s

Show full name.

-S

Hide shell users. Doesn't show the entries for users that do not have a SLIP or PPP session.
-u *user*
: Show only those entries which match the given username (case insensitive).

-U *user*
: Show only those entries which match the given username (case sensitive).

-Z

When combined with *-R* , prints out the contents of an Accounting-Request packet which can be passed to *radclient* , in order to "zap" that users session from *radutmp* .
For example,
: 
  ```
  $ radwho -ZRN 10.0.0.1 | radclient -f - radius.example.net acct testing123
  ```

will result in all an Accounting-Request packet being sent to the RADIUS server, which tells the server that the NAS rebooted. i.e. It "zaps" all of the users on that NAS.

To "zap" one user, specifiy NAS, username, and NAS port:
: 
  ```
  $ radwho -ZRN 10.0.0.1 -u user -P 10 | radclient -f - radius.example.net acct testing123
  ```

Other combinations are also possible.

## See Also

**[radiusd](https://linux.die.net/man/8/radiusd)** (8), **[radclient](https://linux.die.net/man/1/radclient)** (1), **[radiusd.conf](https://linux.die.net/man/5/radiusd.conf)** (5).

## Author

Miquel van Smoorenburg, [miquels@cistron.nl](mailto:miquels@cistron.nl).

## Referenced By

**[radzap](https://linux.die.net/man/1/radzap)** (1)