---
title: rmiregistry-java-1.6.0-openjdk(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/rmiregistry-java-1.6.0-openjdk"
---

# rmiregistry-java-1.6.0-openjdk(1) - Linux man page

## Name

rmiregistry - The Java Remote Object Registry

The **rmiregistry** command starts a remote object registry on the specified port on the current host.

## Synopsis

```
rmiregistry [ port ]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL1BENTOgZuGVUQT8qlts7g&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/90135842-44da-11f1-9b9c-0a580aa916c2_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/90135842-44da-11f1-9b9c-0a580aa916c2_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQuvkYYL6f1blnyfpChi9ZqoHJA9jvwRhxPdz26XrDW_JagBKoSbl_VoS7w40APG2_9qXSrThR_6lvZc9t_6ICNjiaDaA)

The **rmiregistry** command creates and starts a remote object registry on the specified *port* on the current host. If *port* is omitted, the registry is started on port 1099. The **rmiregistry** command produces no output and is typically run in the background. For example:

*rmiregistry &*

A remote object registry is a bootstrap naming service that is used by RMI servers on the same host to bind remote objects to names. Clients on local and remote hosts can then look up remote objects and make remote method invocations.

The registry is typically used to locate the first remote object on which an application needs to invoke methods. That object in turn will provide application-specific support for finding other objects.

The methods of the *java.rmi.registry.LocateRegistry* class are used to get a registry operating on the local host or local host and port.

The URL-based methods of the *java.rmi.Naming* class operate on a registry and can be used to look up a remote object on any host, and on the local host: bind a simple (string) name to a remote object, rebind a new name to a remote object (overriding the old binding), unbind a remote object, and list the URLs bound in the registry.

## Options

-J

Used in conjunction with any *java* option, it passes the option following the *-J* (no spaces between the -J and the option) on to the *java* interpreter.

## See Also

java, *java.rmi.registry.LocateRegistry* @  
[http://java.sun.com/javase/6/docs/api/java/rmi/registry/locateregistry.html](http://java.sun.com/javase/6/docs/api/java/rmi/registry/locateregistry.html) and *java.rmi.Naming* @  
[http://java.sun.com/javase/6/docs/api/java/rmi/naming.html](http://java.sun.com/javase/6/docs/api/java/rmi/naming.html)