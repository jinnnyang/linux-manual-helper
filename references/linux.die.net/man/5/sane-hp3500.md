---
title: sane-hp3500(5) - Linux man pagetemu
source: "https://linux.die.net/man/5/sane-hp3500"
---

# sane-hp3500(5) - Linux man page

## Name

sane-hp3500 - SANE backend for Hewlett-Packard ScanJet 3500 series scanners

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJokK1vYjMxTV4DJ_bwQkcI&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRSTgsjbBZQoYM0IYmHrY-68aTn1y6g6mQG8_yxKCBK6jjVMXlw8i-eNPJZ1XN8CzKvDzt440qsoi50rJVnTXt7z35yCw)

The **sane-hp3500** library implements a SANE (Scanner Access Now Easy) backend that provides access to the following Hewlett-Packard USB flatbed scanners:

: ScanJet 3500C  
  ScanJet 3530C  
  ScanJet 3570C

If you own a scanner other than the ones listed above that works with this backend, please let us know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from */proc/bus/usb/devices* , *sane-find-scanner* or syslog) to us. Even if the scanner's name is only slightly different from the models mentioned above, please let us know.

## Configuration

None required.

## Files

*/usr/lib64/sane/libsane-hp3500.a*

: The static library implementing this backend.

*/usr/lib64/sane/libsane-hp3500.so*
: The shared library implementing this backend (present on systems that support dynamic loading).

## Environment

**SANE_DEBUG_HP3500** If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.

Example: export SANE_DEBUG_HP3500=4

## See Also

**[sane](https://linux.die.net/man/7/sane)** (7), **[sane-usb](https://linux.die.net/man/5/sane-usb)** (5), *  
[http://projects.troy.rollo.name/rt-scanners/](http://projects.troy.rollo.name/rt-scanners/)*

## Author

Troy Rollo <[sane@troy.rollo.name](mailto:sane@troy.rollo.name)>