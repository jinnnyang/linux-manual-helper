---
title: reporter-rhtsupport(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/reporter-rhtsupport"
---

# reporter-rhtsupport(1) - Linux man page

## Name

reporter-rhtsupport - Reports problem to RHTSupport.

## Synopsis

*reporter-rhtsupport* [-v] [-c CONFFILE] -d DIR

Or:

*reporter-rhtsupport* [-v] [-c CONFFILE] [-d DIR] -t[ID] FILE...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEID7NCVcTBflohsf5whfFp8&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/674dcf1a-f80a-49e5-a90d-8aa50b1e22fb.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/34e88928-f01b-42da-b886-e614a916c0bb.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQUr4vbxG1yAWaGsjQKd7zFdEe9uHXYc5Tvh72KyfJk_FuEODhdpae-qWBkltwxUKtFffFrwYvRtrq02_VyWGz0JVLJVQ)

The tool reads problem directory DIR. Then it logs in to RHTSupport and creates a new case.

The URL to new case is printed to stdout and recorded in *reported_to* element in DIR.

If not specified, CONFFILE defaults to /etc/libreport/plugins/rhtsupport.conf.

Option -t uploads FILEs to the already created case on RHTSupport site. The case ID is retrieved from directory specified by -d DIR. If problem data in DIR was never reported to RHTSupport, upload will fail.

Option -tCASE uploads FILEs to the case CASE on RHTSupport site. -d DIR is ignored.

**Configuration file**

Configuration file lines should have *PARAM = VALUE* format. The parameters are:

*Login*
: Login to RHTSupport account.

*Password*
: Password to RHTSupport account.

*URL*
: **HTTP** (S) address. (default: **[https://api.access.redhat.com/rs](https://api.access.redhat.com/rs)** )

*SSLVerify*
: Use yes/true/on/1 to verify server's SSL certificate. (default: yes)

Parameters can be overridden via $RHTSupport_PARAM environment variables.

**Integration with ABRT events**

*reporter-rhtsupport* can be used as an ABRT reporter. Example fragment for /etc/libreport/report_event.conf:
: 
  ```
  # Report Python crashes
  EVENT=report_RHTSupport analyzer=Python
        reporter-rhtsupport -d . -c /etc/libreport/plugins/rhtsupport.conf
  ```

## Options

-d DIR

: Path to problem directory.

-c CONFFILE
: Path to configuration file.

-t[ID]
: Upload FILEs to the already created case on RHTSupport site.

## See Also

abrt_event.conf

## Referenced By

**[report](https://linux.die.net/man/1/report)** (1)