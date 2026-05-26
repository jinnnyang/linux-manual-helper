---
title: "proxymngr(1): proxy manager service - Linux man pagetemu"
source: "https://linux.die.net/man/1/proxymngr"
---

# proxymngr(1) - Linux man page

## Name

proxymngr - proxy manager service

## Synopsis

**proxymngr** [ **-config** *filename* ] [ **-timeout** *seconds* ] [ **-retries** *#* ] [ **-verbose** ]

## Description

The proxy manager (proxymngr) is responsible for resolving requests from xfindproxy (and other similar clients), starting new proxies when appropriate, and keeping track of all of the available proxy services. The proxy manager strives to reuse existing proxies whenever possible.

There are two types of proxies that the proxy manager deals with, *managed* and *unmanaged* proxies.

A *managed* proxy is a proxy that is started ''on demand'' by the proxy manager.

An *unmanaged* proxy, on the other hand, is started either at system boot time, or manually by a system administrator. The proxy manager is made aware of its existence, but no attempt is made by the proxy manager to start unmanaged proxies.

The command line options that can be specified to **proxymngr** are:

**-config**
: Used to override the default proxymngr config file. See below for more details about the config file.

**-timeout**
: Sets the number of seconds between attempts made by the proxy manager to find an unmanaged proxy. The default is 10.

**-retries**
: Sets the maximum number of retries made by the proxy manager to find an an unmanaged proxy. The default is 3.

**-verbose**
: Causes various debugging and tracing records to be displayed as requests are received and proxies are started.

## Proxy Manager Config File

The proxy manager maintains a local configuration file describing the proxy services available. This configuration file is installed in */usr/lib/X11/proxymngr/pmconfig* during the installation of proxymngr. The location of the configuration file can be overwritten using the **-config** command line option.

Aside from lines starting with an exclamation point for comments, each line of the configuration file describes either an unmanaged or managed proxy service.

For unmanaged proxies, the format is:

<service-name> unmanaged <proxy-address>

service-name is the name of the unmanaged proxy service, and must not contain any spaces, for example ''XFWP''. service-name is case insensitive.

proxy-address is the network address of the unmanaged proxy. The format of the address is specific to the service-name. For example, for the ''XFWP'' service, the proxy-address might be ''firewall.x.org:100''.

If there is more than one entry in the config file with the same unmanaged service-name, the proxy manager will try to use the proxies in the order presented in the config file.

For managed proxies, the format is:

<service-name> managed <command-to-start-proxy>

service-name is the name of the managed proxy service, and must not contain any spaces, for example ''LBX''. service-name is case insensitive.

command-to-start-proxy is the command executed by the proxy manager to start a new instance of the proxy. If command-to-start-proxy contains spaces, the complete command should be surrounded by single quotes. If desired, command-to-start-proxy can be used to start a proxy on a remote machine. The specifics of the remote execution method used to do this is not specified here.

## Example

Here is a sample configuration file:

```
! proxy manager config file
!
! Each line has the format:
!    <serviceName> managed <startCommand>
!        or
!    <serviceName> unmanaged <proxyAddress>
!
lbx managed /usr/bin/lbxproxy
!
! substitute site-specific info
xfwp unmanaged firewall:4444
```

## Proxy Manager Details

When the proxy manager gets a request from xfindproxy (or another similar client), its course of action will depend on the service-name in question.

For a managed proxy service, the proxy manager will find out if any of the already running proxies for this service can handle a new request. If not, the proxy manager will attempt to start up a new instance of the proxy (using the command-to-start-proxy found in the config file). If that fails, an error will be returned to the caller.

For an unmanaged proxy service, the proxy manager will look in the config file to find all unmanaged proxies for this service. If there is more than one entry in the config file with the same unmanaged service-name, the proxy manager will try to use the proxies in the order presented in the config file. If none of the unmanaged proxies can satisfy the request, the proxy manager will timeout for a configurable amount of time (specified by **-timeout** or default of 10) and reattempt to find an unmanaged proxy willing to satisfy the request. The number of retries can be specified by the **-retries** argument, or a default of 3 will be used. If the retries fail, the proxy manager has no choice but to return an error to the caller (since the proxy manager can not start unmanaged proxy services).

## Bugs

proxy manager listen port should be configurable.

**-timeout** and **-retries** is not implemented in proxymngr.

proxymngr does not utilize the ''options'' and ''host'' fields in the proxy management protocol GetProxyAddr request.

## See Also

*xfindproxy (1)* , *xfwp (1)* , Proxy Management Protocol spec V1.0

## Author

Ralph Mor, X Consortium

## Referenced By

**[x](https://linux.die.net/man/7/x)** (7), **[xfwp](https://linux.die.net/man/1/xfwp)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMEoPN_oYJTNeFFctprz0M8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRB3SF5G7d8yNo5ofvt258JkiIQIfZ3ePVSgPrT-vVa8i2q6Kd8Og-7TU1KIvgh3b_DaaRtnTyAIbIX5MLERSS5BeYq-Q)