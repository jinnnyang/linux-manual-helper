---
title: "vfstest(1): tool for testing samba VFS modules - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/vfstest"
---

# vfstest(1) - Linux man page

## Name

vfstest - tool for testing samba VFS modules

## Synopsis

vfstest [-d debuglevel] [-c command] [-l logdir] [-h]

## Description

This tool is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

vfstest is a small command line utility that has the ability to test dso samba VFS modules. It gives the user the ability to call the various VFS functions manually and supports cascaded VFS modules.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGRQjbCUvrBqr9Gcp2q1e3A&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSqdix9eLmcmlFAGd4OIoeL3_VgMWg0wv5PcTGpSIYLUWV10AN0dTZexUjojmfffL40ProICPqIFT77adc4C9NdYNPXGg)

-c|--command=command

: Execute the specified (colon-separated) commands. See below for the commands that are available.

-?|--help
: Print a summary of command line options.

-l|--logfile=logbasename
: File name for log/debug files. The extension **'.client'** will be appended. The log file is never removed by the client.

-d|--debuglevel=level
: 
  *level* is an integer from 0 to 10. The default value if this parameter is not specified is 0.
  
  The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.
  
  Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.
  
  Note that specifying this parameter here will override the **smb.conf.5.html#** parameter in the smb.conf file.

-V|--version
: Prints the program version number.

-s|--configfile <configuration file>
: The file specified contains the configuration details required by the server. The information in this file includes server-specific information such as what printcap file to use, as well as descriptions of all the services that the server is to provide. See smb.conf for more information. The default configuration file name is determined at compile time.

-l|--log-basename=logdirectory
: Base directory name for log/debug files. The extension **".progname"** will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.

## Commands

*VFS COMMANDS*

: • load <module.so> - Load specified VFS module
: • populate <char> <size> - Populate a data buffer with the specified data
: • showdata [<offset> <len>] - Show data currently in data buffer
: • connect - VFS connect()
: • disconnect - VFS disconnect()
: • disk_free - VFS disk_free()
: • opendir - VFS opendir()
: • readdir - VFS readdir()
: • mkdir - VFS mkdir()
: • rmdir - VFS rmdir()
: • closedir - VFS closedir()
: • open - VFS open()
: • close - VFS close()
: • read - VFS read()
: • write - VFS write()
: • lseek - VFS lseek()
: • rename - VFS rename()
: • fsync - VFS fsync()
: • stat - VFS stat()
: • fstat - VFS fstat()
: • lstat - VFS lstat()
: • unlink - VFS unlink()
: • chmod - VFS chmod()
: • fchmod - VFS fchmod()
: • chown - VFS chown()
: • fchown - VFS fchown()
: • chdir - VFS chdir()
: • getwd - VFS getwd()
: • utime - VFS utime()
: • ftruncate - VFS ftruncate()
: • lock - VFS lock()
: • symlink - VFS symlink()
: • readlink - VFS readlink()
: • link - VFS link()
: • mknod - VFS mknod()
: • realpath - VFS realpath()

*GENERAL COMMANDS*
: • conf <smb.conf> - Load a different configuration file
: • help [<command>] - Get list of commands or info about specified command
: • debuglevel <level> - Set debug level
: • freemem - Free memory currently in use
: • exit - Exit vfstest

## Version

This man page is correct for version 3 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.

The vfstest man page was written by Jelmer Vernooij.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGRQjbCUvrBqr9Gcp2q1e3A&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSj51Vt4MlphDoWGX3_nJcBlsk-5kdyrbYn-n_-VJhUrkkL7E8et4SeKEwDOLEe7VxdpDLN-2EBjmN2G1B5gaZUE2E-gQ)