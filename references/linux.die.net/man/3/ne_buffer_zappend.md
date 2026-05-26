---
title: ne_buffer_zappend(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ne_buffer_zappend"
---

# ne_buffer_zappend(3) - Linux man page

## Name

ne_buffer_append, ne_buffer_zappend, ne_buffer_concat - append data to a string buffer

## Synopsis

```
#include <ne_string.h>
```

**void ne_buffer_append(ne_buffer *** *buf* **, const char *** *string* **, size_t** *len* **);**
**void ne_buffer_zappend(ne_buffer *** *buf* **, const char *** *string* **);**
**void ne_buffer_concat(ne_buffer *** *buf* **, const char *** *str* **, ...);**

## Description

The **ne_buffer_append** and **ne_buffer_zappend** functions append a string to the end of a buffer; extending the buffer as necessary. The *len* passed to **ne_buffer_append** specifies the length of the string to append; there must be no NUL terminator in the first *len* bytes of the string. **ne_buffer_zappend** must be passed a NUL-terminated string.

The **ne_buffer_concat** function takes a variable-length argument list following *str* ; each argument must be a **char *** pointer to a NUL-terminated string. A NULL pointer must be given as the last argument to mark the end of the list. The strings (including *str* ) are appended to the buffer in the order given. None of the strings passed to **ne_buffer_concat** are modified.

## Examples

The following code will output "Hello, world. And goodbye.".

: 
  ```
  ne_buffer *buf = ne_buffer_create();
  ne_buffer_zappend(buf, "Hello");
  ne_buffer_concat(buf, ", world. ", "And ", "goodbye.", NULL);
  puts(buf->data);
  ne_buffer_destroy(buf);
  ```

## See Also

ne_buffer, ne_buffer_create, ne_buffer_destroy

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDoQwXoGgvMp8G6nyotONUo&pixel=true) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQEaU7ZC3LMQZWSAdlY2M8YQPxRPlkitwb2CmSPM-xX3Ge9y7MCqxjsxMSm-DYkLSPTThGPLj0NxNTX5Nt3pN9hGNJZeA)