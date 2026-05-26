---
title: wtoc(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/wtoc"
---

# wtoc(1) - Linux man page

## Name

wtoc - Convert a Wnn text-form dictionary (or dictionaries) into Canna text-form dictionaries

## Synopsis

**wtoc [-f *hinshidata* ] [ *wnnjisho* ] [ *cannajisho* ]**

## Description

wtoc converts a Wnn text-form dictionary file into Canna text-form dictionary file. If all dictionary files are omitted, the Wnn dictionary data is input through the standard input. In this case, the dictionary of the Japanes Input System is output from the standard output. If one dictionary file is specified, it will be regarded as a Wnn dictionary. At this time, Canna dictionary output to the standard output.

## Options

-f *hinshidata*
: 
  The user can add new information about word-type correspondence between Wnn and Canna. The following word-type correspondence information must be described in the *hinshidata* file. Within one line, describe the Wnn word type name and the Canna word type while delimiting by a **space** (s) or tab.
  
  ```
  Wnn word type       Canna word type
  
  Adverb              #F04
  ```

## Example

```
% wtoc -f tsuikahinshi kihon.u kihon.t
```

Inputs word-type correspondence information from tsuikahinshi, then converts Wnn text-form dictionary kihon.u into the Canna text-form dictionary before output.

```
% wtoc special.u | lpr
```

Converts Wnn text-form dictionary special.u into Canna text-form dictionary, then outputs the result to the line printer.

## See Also

***[ctow](https://linux.die.net/man/1/ctow)** (1)*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO8EGSXoKck3mWNwhSZ68Pc&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)