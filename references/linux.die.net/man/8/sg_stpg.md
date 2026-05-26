---
title: sg_stpg(8) - Linux man pagetemutemu
source: "https://linux.die.net/man/8/sg_stpg"
---

# sg_stpg(8) - Linux man page

## Name

sg_stpg - sends a SCSI SET TARGET PORT GROUPS command

## Synopsis

**sg_stpg** [ *--active* ] [ *--help* ] [ *--hex* ] [ *--offline* ] [ *--optimized* ] [ *--raw* ] [ *--standby* ] [ *--state=S,S...* ] [ *--tp=P,P...* ] [ *--unavailable* ] [ *--verbose* ] [ *--version* ] *DEVICE*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJBs3u10SRm2agb30-ft23Y&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRvpkKbmtQYQo4MfYa4UfuV1jcnCEe5WgAnNzq-KZhPgKKrPt6Ih3Y1QQchXjsP9bHLnQbQEEUT3YMr_A35S3xKKw8XUQ)

Send a SCSI SET TARGET PORT GROUPS command to *DEVICE* . This utility has different modes depending on whether the *--tp=* option is given.

If *--tp=* is given then the SET TARGET PORT GROUPS command parameter block is built with a descriptor for each element in the list given to *--tp=* . The corresponding asymmetric access state value is either taken from the *--state=* list or, if that is not given, from one of the explicit state options (e.g. *--unavailable* ), used repeatedly if required.

If *--tp=* is not given then a sequence of SCSI commands are sent to the *DEVICE* leading up to the SET TARGET PORT GROUPS command. First an INQUIRY is sent to fetch the device identification VPD page to find the (primary) target port group associated with *DEVICE* . Then a REPORT TARGET PORT GROUPS command is issued to find the current state and whether a transition to the requested state is supported. If so the SET TARGET PORT GROUPS command is sent.

Target port group access is described in SPC-4 found at www.t10.org in section 5.8 (in rev 11 dated 2007/5/14). The SET TARGET PORT GROUPS command is also described in that document.

## Options

Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.

**-a** , **--active**
: set active/non-optimized state.

**-h** , **--help**
: output the usage message then exit.

**-H** , **--hex**
: output response to the REPORT TARGET PORT GROUPS command in hex then exit.

**-O** , **-l** , **--offline**
: set offline state. This is the appropriate state to set a target port to prior to removing the device. Note that a relative target port identifier should be given with this state (rather than a target port group identifier that all other states take).

**-o** , **--optimized**
: set active/optimized state. If no other state options or *--tp=* option are given then active/optimized is the default state.

**-r** , **--raw**
: output response to the REPORT TARGET PORT GROUPS command in binary to stdout then exit.

**-s** , **--standby**
: set standby state. Port group shall accept those commands listed for "unavailable" state plus LOG SELECT/SENSE, MODE SELECT/SENSE, RECEIVE DIAGNOSTIC RESULTS, SEND DIAGNOSTIC, PERSISTENT RESERVE IN/OUT commands.

**-S** , **--state** = *S,S...*
: specifies a comma separated list (one element of more) of states. Either a number or an abbreviation can be given. A number is assumed to be a decimal number unless it is prefixed by "0x" or has a trailing "h" in which case a hexadecimal value is assumed. Only the values 0, 1, 2, 3 or 14 are accepted. The accepted abbreviations are "an", "ao", "o", "s" or "u"; which represent active/ ***non-optimized** (1)* , active/ **optimized** (0), **offline** (14), ***standby** (2)* or ***unavailable** (3)* respectively.

**-t** , **--tp** = *P,P...*
: specifies a comma separated list (one element of more). Each elements is either a target port group identifier (when the corresponding state is other than "offline") or a relative target port identifier (when the corresponding state is "offline"). Each element is assumed to be a decimal number unless it is prefixed by "0x" or has a trailing "h" in which case a hexadecimal value is assumed.

**-u** , **--unavailable**
: set unavailable state. Port group shall only accept INQUIRY, REPORT LUNS, REPORT/SET TARGET PORT GROUPS, REQUEST SENSE and READ/WRITE BUFFER commands.

**-v** , **--verbose**
: increase the level of verbosity, (i.e. debug output).

**-V** , **--version**
: print the version string and then exit.

## Notes

The SET TARGET PORT GROUPS command should be supported whenever the TPGS value in a standard INQUIRY response is 2 or 3. [View with sg_inq utility.]

Notice that the offline state is termed as a "secondary target port asymmetric access state" and takes a relative target port identifier (i.e. acts on a single target port). All the other states are termed as "primary target port asymmetric access states" and each takes a target port group identifier (i.e. acts on one or more target ports).

When *--tp=* is given then the same number of elements should be given to the *--state=* option. If more than one list element is given to *--tp=* and an equal number of elements is _not_ given to the the *--state=* option, then if only one state is specified then it is repeated.

## Exit Status

The exit status of sg_stpg is 0 when it is successful. Otherwise see the ***[sg3_utils](https://linux.die.net/man/8/sg3_utils)** (8)* man page.

## Authors

Written by Douglas Gilbert.

## Reporting Bugs

Report bugs to <dgilbert at interlog dot com>.

## Copyright

Copyright © 2007 Hannes Reinecke, Christophe Varoqui and Douglas Gilbert  
This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**sg_inq, sg_rtpg (sg3_utils)** '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJBs3u10SRm2agb30-ft23Y&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTeGWxV4PuFuOE995oBHB0paeK8vUylEqmZ8zmEm5l-MrEVNKelhn3dxByE8ILMBw5G55Tt487ymUfe7GiJ3lOJ4k_sSA)