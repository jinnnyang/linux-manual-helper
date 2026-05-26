---
title: reporter-kerneloops(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/reporter-kerneloops"
---

# reporter-kerneloops(1) - Linux man page

## Name

reporter-kerneloops - Reports kernel oops to kerneloops.org (or similar) site.

## Synopsis

*reporter-kerneloops* [-v] [-c CONFFILE]... [ -d DIR ]

## Description

The tool is used to report the crash to the Kerneloops tracker.

**Configuration file**

Configuration file contains entries in a format "Option = Value".

The options are:

*SubmitURL*
: The URL of the kerneloops tracker, the default is "[http://submit.kerneloops.org/submitoops.php](http://submit.kerneloops.org/submitoops.php)".

**Integration with ABRT events**

*reporter-kerneloops* can be used as a reporter, to allow users to report problems to the Kerneloops tracker. This usage is pre-configured in /etc/libreport/events.d/koops_event.conf:
: 
  ```
  EVENT=report_Kerneloops analyzer=Kerneloops reporter-kerneloops
  ```

It can be also used automatically and immediately without user interaction. When this is desired, modify the event configuration file to run the tool on the *post-create* event:
: 
  ```
  EVENT=post-create analyzer=Kerneloops  reporter-kerneloops
  ```

## Options

-v

: Be more verbose. Can be given multiple times.

-d DIR
: Path to problem directory.

-c CONFFILE
: Path to configration file. When used in ABRT event system, the file contains site-wide configuration. Users can change the values via environment variables.

## Environment Variables

Environment variables take precedence over values provided in the configuration file.

*KerneloopsReporter_SubmitURL*

: The URL of the kerneloops tracker.

## Authors

• ABRT team

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEID7NCVcTBflohsf5whfFp8&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSRXK5yV1WzK4DGUGCGJd6B2qJ1QcnIbLGv4N-4fXzBZBFqV7N4X48tHTYprM25DNqui93aH3CInZl1m3EAgx4OqoveZw)