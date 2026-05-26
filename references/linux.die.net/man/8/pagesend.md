---
title: pagesend(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/pagesend"
---

# pagesend(8) - Linux man page

## Name

pagesend - *Hyla FAX* IXO/TAP and UCP transmit program

## Synopsis

**/usr/sbin/pagesend** [ **-B** ] [ **-l** ] [ **-p** ] [ **-c** *config* ] **-m** *device-ID qfile*

## Description

*pagesend* is the program that implements the IXO/TAP and the UCP transmission protocol for the *Hyla FAX* system. *pagesend* is invoked by the *faxq* scheduler process for each pager transmit attempt. *pagesend* assumes that its current working directory is the top of the spooling hierarchy and that a suitable modem device has been allocated for its use. In normal use *pagesend* will inherit a lockfile for the modem from the *faxq* process. The format of the job description file specified on the command line is described in **sendq** (5F).

*pagesend* initializes the modem before attempting to transmit the pager message using the information in the appropriate modem configuration file. If the modem does not respond to this initialization, *pagesend* will repeatedly try to initialize the modem. This behaviour is required for send-only environments in which a **faxgetty** (8C) process is not run (and the modem would be known to be in a properly initialized state). *pagesend* catches SIGINT and SIGTERM and cleans up any resources it controls; this is the mechanism used by *faxq* to abort a job while it is in progress.

Many aspects of *pagesend* operation are controlled through a configuration file. The configuration file is located in the spooler hierarchy in the **etc** subdirectory and is named **config.** *device-ID* **;** consult **hylafax-config** (5F) for detailed information on the contents of configuration files.

The protocol which must be used for a specific service provider is controlled from the **hylafax-info** (5F) file.

## Options

**-B**

Do not increment the various ''dials'' counters if a busy signal is encountered.

: **-c**

*config* Treat *config* as a configuration parameter specification that is interpreted after reading the per-device configuration file. For example, ''-c sessiontracing:0x4f'' would set the **SessionTracing** configuration parameter to ''0x4f'', overriding any setting in the configuration file.

**-m** *devID* The device to use in processing the job. Note that this is a *device identifier* and not the pathname of the tty special file. A device identifier is formed from a device filename by removing any leading ''/dev/'' and converting any ''/'' characters to ''_'' characters.

**-l** Do the UUCP lockfile protocol in *pagesend* . By default *pagesend* assumes that it is invoked with the device already locked and that it does not need to manage the lockfile.

**-p** Do not change the process priority when transmitting. Normally *pagesend* will raise its priority to reduce i/o latency. This option is useful for debugging.

## Notes

*pagesend* returns the new job status to *faxq* through the **[exit](https://linux.die.net/man/2/exit)** (2) return value of the process: *send_retry* (0), retry job; *send_failed* (1), job finished without success, *send_done* (2), job completed successfully, *send_reformat* (3), job should be retried after documents are reformatted.

## Files

/var/spool/hylafax/etc/config.devID

device-specific configuration file

Consult **hylafax-server** (5F) for a complete discussion of the structure and content of the spooling area.

## See Also

**faxq** (8C), **hylafax-server** (5F), **hylafax-config** (5F), **hylafax-info** (5F)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFnt1jNpPeSfVKeSDMvDTQ8&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTqnDg3Tc7Mkj4ejk7C9NpWf_rJgKLNcmPyqm361hnO5dtwpsrqtEBCSKqgW9CGchT-f0r16OzKLWsS3804ZRHNlRQKbQ)