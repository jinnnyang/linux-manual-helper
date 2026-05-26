---
title: wsimport-java-1.7.0-openjdk(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/wsimport-java-1.7.0-openjdk"
---

# wsimport-java-1.7.0-openjdk(1) - Linux man page

## Name

wsimport - Java(TM) API for XML Web Services (JAX-WS) 2.0

**Specification Version:** 2.1 **  
Implementation Version:** 2.1.1

## Overview

The *wsimport* tool generates JAX-WS portable artifacts, such as:

: 
  o
  
  Service Endpoint Interface (SEI)
  
  o
  
  Service
  
  o
  
  Exception class mapped from wsdl:fault (if any)
  
  o
  
  Async Reponse Bean derived from response wsdl:message (if any)
  
  o
  
  JAXB generated value types (mapped java classes from schema types)

These artifacts can be packaged in a WAR file with the WSDL and schema documents along with the endpoint implementation to be deployed. also provides wsimport ant task, see *Wsimport ant task* @  
[https://jax-ws.dev.java.net/nonav/2.1.1/docs/wsimportant.html](https://jax-ws.dev.java.net/nonav/2.1.1/docs/wsimportant.html).

## Launching wsimport

: 
  o
  
  **Solaris/Linux**
  
  *
  
  */bin/wsimport.sh -help*
  
  o
  
  **Windows**
  
  *
  
  *\bin\wsimport.bat -help*

## Syntax

```
wsimport [options] <wsdl>
```

The following table lists the *wsimport* options.

Multiple JAX-WS and JAXB binding files can be specified using *-b* option and they can be used to customize various things like package names, bean names, etc. More information on JAX-WS and JAXB binding files can be found in the *customization documentation* @  
[https://jax-ws.dev.java.net/nonav/2.1.1/docs/customizations.html](https://jax-ws.dev.java.net/nonav/2.1.1/docs/customizations.html).

The following table lists *wsimport* non-standard options:

## Example

```
wsimport -p stockquote http://stockquote.example.com/quote?wsdl
```

This will generate the Java artifacts and compile them by importing the http://stockquote.example.com/quote?wsdl. '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO8EGSXoKck3mWNwhSZ68Pc&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSp7D9C7kf8OefPZNRfiC6c4vuRM5e4YVR6xle-scPTeoinxqz3A3kDAQuIJEu1KnkrdDYDP1lUH5w_zx8kkenX4Y_RPA)