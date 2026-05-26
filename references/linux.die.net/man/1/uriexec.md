---
title: uriexec(1) - Linux man page
source: "https://linux.die.net/man/1/uriexec"
---

# uriexec(1) - Linux man page

## Name

uriexec - Decode and execute the given URI-encoded command

## Synopsis

```
uriexec [--cd I<cd>] echo %24HOME
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://res.oa.opera.com/i/2026/4/24/15022475308864.png) ![](https://t-odx.op-mobile.opera.com/billing?a=a13457996252416&adomain=amazon.co.jp&b=linux.die.net&bf=1&bl=1&cc=JP&ch=GOOGLE&cid=a13457996252416&clket=L3&cm=2&crid=m15022477320704&crm=4b3c14244a4e&ct=&dbbf=0.900&dbid=000e0dc03005f7bd0701&dbt=1&dic=1&dm=GOOGLE&dpcid=axmjp-22&dpl=1&drid=000e0dc03005f7bd0701&dvt=DESKTOP&ep=ep8314440202304&ext=sCb7zPfYhzumkO7N_Kj6_lKeobRcqrZ2ekPK2vxQZg6Kcteqv1Hxlh-XRN1u3lY1-zpQn0RQIRka8iNxJmgBaqCMF3Y6RdzeCiEzVrZ-amRaU8px3cWRyvYWpZS6rIgYJ7UqrGXwtVBrNR8T7kL5OrnO5k2qd6ntC4Ao6zywr8me_wxG_BIbALpHdAkBuMheF6wurVPwhX43PlAss0Juac-L7i_f1DPereriyAREaMkjj6UFIxCPxooFh0p9crDYwgMCd82awQI4dH2NhzPkWhWn28AeREuRJ4VLYB-m_R4%3D&extchk=2fbd9fc8&iabCat=IAB22&impr_dl=1778536990554&iv=1&lang=en&m=m15022477320704&mbi=m20_f125&msz=336x280&od=1&ot=WINDOWS&ov=10&pic=1&pt=1&pubId=pub8314431288000&rb=Chrome&rbv=145.0.0.0&rf=1&rip=158.51.110.0&s=s9907021516928&sap=1&sc=3&schp=1-3&se=000e0dc03005f7bd0701&siid=1&spid=166ebbe8b26bc4&srid=4b8068a9-61c4-4196-81cb-5433f3ebbab1&ss=2&stid=624377385&tscid=c87cd0fa720c9cfe&u=5cb611bd0f2ab302&urf=1&va=a13257978211968&vm=m13257978212160&ac=USD&ap=0.010017159)![](https://tk.mosspf.net/adx/tracking?d=eyJkYXRlX3RpbWUiOiIyMDI2LTA1LTEyIDA1OjAzOjEwIiwidGltZSI6MTc3ODUzMzM5MCwicHVibGlzaGVyX2lkIjoyMDQyMiwiZm9ybWF0IjoyLCJwbF9pZF9pbnQiOjU1Mzg5NiwiYXBwX2lkX2ludCI6MTAzMzEyLCJwbF9pZCI6ImI2NmViYmZmNzY3ZjhiIiwiYXBwX2lkIjoiYTY2ZWJiZmQyN2IxYTYiLCJwbGF0Zm9ybSI6MSwicmVxdWVzdF9pZCI6ImJzVnZXWkRWb3ZwNlBvQTdQSDNWS3ciLCJvZmZlcl9maXJtX2lkIjo2NiwiYWR4X2FwaSI6MSwiYWR4X2FwaV9iaWRfZmxvb3IiOjAuMDA3NjQ5LCJ0cmFmZmljX3R5cGUiOjIsImNsaWVudF9pcCI6IjE1OC41MS4xMTAuMCIsImdlb19zaG9ydCI6IkpQIiwidWEiOiJNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0KSBBcHBsZVdlYktpdC81MzcuMzYgKEtIVE1MLCBsaWtlIEdlY2tvKSBDaHJvbWUvMTQ1LjAuMC4wIFNhZmFyaS81MzcuMzYiLCJydGJfYWRfdHlwZSI6IjIiLCJydGJfcG9zIjoxLCJydGJfYWRfdHlwZV9zIjoiMiIsInJ0Yl9pbXBfc2l6ZSI6MSwiaXNfY3R2IjoyLCJkZXZpY2V0eXBlIjoyLCJsYW5ndWFnZSI6ImVuIiwiaXNwIjo3LCJjdXN0b21fcmVxdWVzdF9pZCI6IjRiODA2OGE5LTYxYzQtNDE5Ni04MWNiLTU0MzNmM2ViYmFiMSIsInJ0Yl9yZXF1ZXN0X2lkIjoiYnNWdldaRFZvdnA2UG9BN1BIM1ZLdyIsIm1hc3Rlcl90eXBlIjoyLCJzY2hhaW5fY29tcGxldGUiOjEsInNjaGFpbl9hY3R1YWxfY291bnQiOjEsInNjaGFpbl9ub2RlMV9hc2kiOiJnb29nbGUuY29tIiwiZGlzcGxheW1hbmFnZXIiOiJHT09HTEUiLCJ0Y3IiOnsiZGVtYW5kX3BsX3J1bGVfaWQiOjYxOTd9LCJ2aWRlb190eXBlIjo5OSwiYmlkX3RzIjoxNzc4NTMzMzkwLCJzZXJ2ZXJfY2xvdWQiOiJsaW5vZGUiLCJzZXJ2ZXJfcmVnaW9uIjoic2ciLCJ0cmFmZmljX3R5cGVfc2l0ZSI6MiwiY29uc2VudF90eXBlIjoiMiIsImRzcF9pZCI6NTIsImJpZF9pZCI6IjAwMGUwZGMwMzAwNWY3YmQwNzAxIiwib2lkIjoiNTJfMl9jcl9tMTUwMjI0NzczMjA3MDQiLCJjX2lkIjoibTE1MDIyNDc3MzIwNzA0IiwidmVyIjoib3V0U2VhQXBpIiwiZHNwX2N1cnJlbmN5IjoiVVNEIiwiY3VycmVuY3lfcmF0ZSI6MSwicmV2ZW51ZV9jdXRfcmF0ZSI6MC4xNSwicGtnIjoiYW1hem9uLmNvLmpwIiwiYWRvbWFpbiI6ImFtYXpvbi5jby5qcCIsIm9yaWdpbmFsX3ByaWNlX3N0ciI6IjBrQUFvZ0RNRVZqOHhHOC1ldlhYWExiZUVYMHZLR1lHa2tMS3dqYWxmS2c9IiwiZGlzY291bnRfdXNkX3ByaWNlX3N0ciI6Ik5RQnMxZmt6OUhLT0xZa2l6SWdZQUp4cFJSSFBvU09ZOS1vOTZoT0dRVjQ9IiwiZHNwX3BsYWNlbWVudCI6IjYyNDM3NzM4NSIsInF1ZXJ5X3RpbWUiOjI3MCwidG1heCI6MzIwLCJibGFja19hZF90eXBlIjoiOSIsIlR5cGUiOiJhZHhJbXAiLCJleHBpcmUiOjE4MCwiY2FtcGFpZ25faWQiOiJhMTM0NTc5OTYyNTI0MTYiLCJiaWRmbG9vciI6MC4wMDg5OTg4MjM1Mjk0MTE3NjYsImRzcF9yZXFfd19oIjoiMzM2KjI4MCIsImRzcF9yZXNfd19oIjoiMzM2KjI4MCIsImZsb3dfd19oIjoiMzM2KjI4MCIsImh0dHBfc3RhdHVzX2NvZGUiOjIwMCwiZmxvd192YXJfd19oIjoiMCowIiwidXNkX2NueSI6Ni43OTQ4fQ==&auction_price=agJEDgADHlUCTNoFACcvItbEpDzUqLOGEZr00w&pixalate_mark=0&doubleverify_mark=0)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaShb8HOZBqz4Y51NOU8ckO--FXfzAFQiGNxrMAxez2E5Qa9nLQO21RVDOhdyUqK_dHqX9E354HuYIzW0wzVwmDmWOCbXQ)

Run the specified command (optionally from the specified directory). Each URL-encoded character (%xx) is translated prior to executing the command with *exec()* .

Uriexec solves the classic problem of having to figure out how to quote shell metacharacters to pass commands across multiple shells and ssh processes. Simply call "uriexec" on a string created with "URI::Escape::uri_escape", and it will end up executing on the final machine with proper quoting.

## Arguments

--cd *dir*

: Directory to cd to before the exec of the given command, URI-encoded.

--shell *shell*
: Name of the shell and additional parameters to prefix, URI-encoded. Defaults to "/bin/sh -c".

--show
: Instead of executing the command, print the decoding of the command to aid in user debug. This also supports decoding nested uriexec calls, however they are not always perfect so the output from this option is only for users, not scripts.

## Distribution

Copyright 2005-2009 by Jeff Dutton <[jdutton@cpan.org](mailto:jdutton@cpan.org)>. This program is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY ; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE . See the GNU General Public License for more details.

## Authors

Jeff Dutton <[jdutton@cpan.org](mailto:jdutton@cpan.org)>, Wilson Snyder <[wsnyder@wsnyder.org](mailto:wsnyder@wsnyder.org)>

## See Also

URI::Escape, IPC::Locker