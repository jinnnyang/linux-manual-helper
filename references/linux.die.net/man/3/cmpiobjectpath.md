---
title: cmpiobjectpath(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cmpiobjectpath"
---

# cmpiobjectpath(3) - Linux man page

## Name

CMPIObjectPath - CMPIObjectPath class implementation

## Synopsis

**Public Attributes**

int **void * hdl**
: Opaque pointer to class instance data.

**CMPIObjectPathFT** * **ft**
: *Pointer to the Args Function Table.*

## Methods

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELxGkTHRM2v82yIFRR5ZJTI&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ_azuXkngZep1FDXRrQ0dYJDrXPg1sWhlSmWfPzn9FQuijjEQyERAFywBwieEjSsLbXE5p1SdY81i_R3TuCTlRRkthbw)

**CMPIStatus** (* **release** )( **CMPIObjectPath** *op)

*The ObjectPath object will not be used any further and may be freed by CMPI run time system.*

**CMPIObjectPath** *(* **clone** )( **CMPIObjectPath** *op, **CMPIStatus** *rc)

*Create an independent copy of this ObjectPath object.*

**CMPIStatus** (* **setNameSpace** )( **CMPIObjectPath** *op, const char *ns)

*Set/replace the namespace component.*

**CMPIString** *(* **getNameSpace** )( **CMPIObjectPath** *op, **CMPIStatus** *rc)

*Get the namespace component.*

**CMPIStatus** (* **setHostname** )( **CMPIObjectPath** *op, const char *hn)

*Set/replace the hostname component.*

**CMPIString** *(* **getHostname** )( **CMPIObjectPath** *op, **CMPIStatus** *rc)

*Get the hostname component.*

**CMPIStatus** (* **setClassName** )( **CMPIObjectPath** *op, const char *cn)

*Set/replace the classname component.*

**CMPIString** *(* **getClassName** )( **CMPIObjectPath** *op, **CMPIStatus** *rc)

*Get the classname component.*

**CMPIStatus** (* **addKey** )( **CMPIObjectPath** *op, const char *name, **CMPIValue** *value, **CMPIType** type)

*Adds/replaces a named key property.*

**CMPIData** (* **getKey** )( **CMPIObjectPath** *op, const char *name, **CMPIStatus** *rc)

*Gets a named key property value.*

**CMPIData** (* **getKeyAt** )( **CMPIObjectPath** *op, unsigned int index, **CMPIString** **name, **CMPIStatus** *rc)

*Gets a key property value defined by its index.*

unsigned int(* **getKeyCount** )( **CMPIObjectPath** *op, **CMPIStatus** *rc)

*Gets the number of key properties contained in this ObjectPath.*

**CMPIStatus** (* **setNameSpaceFromObjectPath** )( **CMPIObjectPath** *op, **CMPIObjectPath** *src)

*Set/replace namespace and classname components from <src>.*

**CMPIStatus** (* **setHostAndNameSpaceFromObjectPath** )( **CMPIObjectPath** *op, **CMPIObjectPath** *src)

*Set/replace hostname, namespace and classname components from <src>.*

**CMPIData** (* **getClassQualifier** )( **CMPIObjectPath** *op, const char *qName, **CMPIStatus** *rc)

*Get class qualifier value.*

**CMPIData** (* **getPropertyQualifier** )( **CMPIObjectPath** *op, const char *pName, const char *qName, **CMPIStatus** *rc)

*Get property qualifier value.*

**CMPIData** (* **getMethodQualifier** )( **CMPIObjectPath** *op, const char *methodName, const char *qName, **CMPIStatus** *rc)

*Get method qualifier value.*

**CMPIData** (* **getParameterQualifier** )( **CMPIObjectPath** *op, const char *mName, const char *pName, const char *qName, **CMPIStatus** *rc)

*Get method parameter quailifier value.*

**CMPIString** *(* **toString** )( **CMPIObjectPath** *op, **CMPIStatus** *rc)

*Generates a well formed string representation of this ObjectPath.*

## Description

Native CMPIObjectPath implementation.

This is the native CMPIObjectPath implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIObjectPath, however, it works independently from the management broker.

It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.

## Examples

**CMPIString * namespace = objpath->ft->getNameSpace(objectpath, NULL);  
CMPIString * classname = objpath->ft->getClassName(objectpath, NULL);  
int numkeys = objectpath->ft->getKeyCount(objectpath, NULL);**

## See Also

Common Manageability Programming Interface (CMPI) - OpenGroup

## Referenced By

**[cmciclientft.associatornames](https://linux.die.net/man/3/cmciclientft.associatornames)** (3), **[cmciclientft.associators](https://linux.die.net/man/3/cmciclientft.associators)** (3), **[cmciclientft.createinstance](https://linux.die.net/man/3/cmciclientft.createinstance)** (3), **[cmciclientft.deleteinstance](https://linux.die.net/man/3/cmciclientft.deleteinstance)** (3), **[cmciclientft.enumclasses](https://linux.die.net/man/3/cmciclientft.enumclasses)** (3), **[cmciclientft.enumclassnames](https://linux.die.net/man/3/cmciclientft.enumclassnames)** (3), **[cmciclientft.enuminstancenames](https://linux.die.net/man/3/cmciclientft.enuminstancenames)** (3), **[cmciclientft.enuminstances](https://linux.die.net/man/3/cmciclientft.enuminstances)** (3), **[cmciclientft.execquery](https://linux.die.net/man/3/cmciclientft.execquery)** (3), **[cmciclientft.getclass](https://linux.die.net/man/3/cmciclientft.getclass)** (3), **[cmciclientft.getinstance](https://linux.die.net/man/3/cmciclientft.getinstance)** (3), **[cmciclientft.getproperty](https://linux.die.net/man/3/cmciclientft.getproperty)** (3), **[cmciclientft.invokemethod](https://linux.die.net/man/3/cmciclientft.invokemethod)** (3), **[cmciclientft.referencenames](https://linux.die.net/man/3/cmciclientft.referencenames)** (3), **[cmciclientft.references](https://linux.die.net/man/3/cmciclientft.references)** (3), **[cmciclientft.setinstance](https://linux.die.net/man/3/cmciclientft.setinstance)** (3), **[cmciclientft.setproperty](https://linux.die.net/man/3/cmciclientft.setproperty)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELxGkTHRM2v82yIFRR5ZJTI&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/c2c59204-44a9-11f1-8fd6-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/c2c59204-44a9-11f1-8fd6-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQsK5GmGFYXhnBdi39yqgb26GLRPIQJZk70UOefTZZLiIri6XjpX5qTYAdnZ9XGakB78ttRp3P82N8iuuGhNkEK_75kyQ)