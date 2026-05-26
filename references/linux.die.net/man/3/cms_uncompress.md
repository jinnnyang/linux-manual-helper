---
title: cms_uncompress(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cms_uncompress"
---

# cms_uncompress(3) - Linux man page

## Name

```
CMS_uncompress - uncompress a CMS CompressedData structure
```

## Synopsis

```
#include <openssl/cms.h>

int CMS_uncompress(CMS_ContentInfo *cms, BIO *dcont, BIO *out, unsigned int flags);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEF7fae6iFrt4z4hLdhsWZ8s&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRNm_C7WuQ7MkyYFYvmh71s9TRhRfBnr6TtDq2nso6KP0aWFMQT-lMIfAu8ztApIPCZtgwTa-8EM2wx-aEkJUaJpTwvrw)

*CMS_uncompress()* extracts and uncompresses the content from a CMS CompressedData structure **cms** . **data** is a BIO to write the content to and **flags** is an optional set of flags.

The **dcont** parameter is used in the rare case where the compressed content is detached. It will normally be set to NULL .

## Notes

The only currently supported compression algorithm is zlib: if the structure indicates the use of any other algorithm an error is returned.

If zlib support is not compiled into OpenSSL then *CMS_uncompress()* will always return an error.

The following flags can be passed in the **flags** parameter.

If the **CMS_TEXT** flag is set MIME headers for type **text/plain** are deleted from the content. If the content is not of type **text/plain** then an error is returned.

## Return Values

*CMS_uncompress()* returns either 1 for success or 0 for failure. The error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## Bugs

The lack of single pass processing and the need to hold all data in memory as mentioned in *CMS_verify()* also applies to *CMS_decompress()* .

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_compress](https://linux.die.net/man/3/cms_compress)** (3)

## History

*CMS_uncompress()* was added to OpenSSL 0.9.8