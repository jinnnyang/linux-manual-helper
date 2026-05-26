---
title: reporter-bugzilla(1) - Linux man pageTemutemu
source: "https://linux.die.net/man/1/reporter-bugzilla"
---

# reporter-bugzilla(1) - Linux man page

## Name

reporter-bugzilla - Reports problem to Bugzilla.

## Synopsis

*reporter-bugzilla* [-vbf] [-c CONFFILE] -d DIR

Or:

*reporter-bugzilla* [-v] [-c CONFFILE] [-d DIR] -t[ID] FILE...

Or:

*reporter-bugzilla* -h DUPHASH

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEID7NCVcTBflohsf5whfFp8&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/674dcf1a-f80a-49e5-a90d-8aa50b1e22fb.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSZeaOkButCV6B_rq4QIfSF8GimiBemHnLAKaHjDMKUWU3kNjkUfO9KfDoQdlDM4IeikET1n9nVWevnuX9kYB1ZylXWnQ)

The tool reads problem directory DIR. Then it logs in to Bugzilla and tries to find a bug with the same abrt_hash:HEXSTRING in *Whiteboard* .

If such bug is not found, then a new bug is created. Elements of DIR are stored in the bug as part of bug description or as attachments, depending on their type and size.

Otherwise, if such bug is found and it is marked as CLOSED DUPLICATE, the tool follows the chain of duplicates until it finds a non-DUPLICATE bug. The tool adds a new comment to found bug.

The URL to new or modified bug is printed to stdout and recorded in *reported_to* element in DIR.

**Configuration file**

Configuration file lines should have *PARAM = VALUE* format. The parameters are:

*Login*
: Login to Bugzilla account.

*Password*
: Password to Bugzilla account.

*BugzillaURL*
: Bugzilla **HTTP** (S) address. (default: **[https://bugzilla.redhat.com](https://bugzilla.redhat.com/)** )

*SSLVerify*
: Use yes/true/on/1 to verify server's SSL certificate. (default: yes)

*OSRelease*
: OS release string. Useful if your /etc/system-release is non-standard.

Parameters can be overridden via $Bugzilla_PARAM environment variables.

**Integration with ABRT events**

*reporter-bugzilla* can be used as an ABRT reporter. Example fragment for /etc/libreport/report_event.conf:
: 
  ```
  # Report Python crashes
  EVENT=report_Bugzilla analyzer=Python
        reporter-bugzilla -d . -c /etc/libreport/plugins/bugzilla.conf
  ```

## Options

-d DIR

: Path to problem directory.

-c CONFFILE
: Path to configuration file.

-b
: When creating bug, attach binary files too.

-f
: Force reporting even if this problem is already reported.

-t[ID]
: Upload FILEs to the already created bug on Bugzilla site.

-h, --duphash
: Search in bugzilla by abrt's DUPHASH and return BUG-ID

## See Also

abrt_event.conf

## Authors

• ABRT team

## Referenced By

**[report](https://linux.die.net/man/1/report)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEExxkvonQuhTWaWPv5FYFc4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRn0ujMzoRHuPc1aGZf9QghwXpCT6g8E7qLveoZnpcy6VQ0VoDb9K7rvKnZXtcLrsbMfXFDXnyaGKji4-_eQtYiCiBS0g)