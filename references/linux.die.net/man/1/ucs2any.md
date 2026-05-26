---
title: ucs2any(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/ucs2any"
---

# ucs2any(1) - Linux man page

## Name

ucs2any - generate BDF fonts containing subsets of ISO 10646-1 codepoints

## Synopsis

**ucs2any** [ **+d** | **-d** ] *source-name* { *mapping-file registry-encoding* } ...

## Description

**ucs2any** allows one to generate from an ISO 10646-1 encoded BDF font other BDF fonts in any possible encoding. This way, one can derive from a single ISO 10646-1 master font a whole set of 8-bit fonts in all ISO 8859 and various other encodings.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHM7d1hhSu6sF138eO10LZ4&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSktliNoPSN5oL2woO282KQNT4v1neCyuMtPyUbvbRHguhTIBnBLLJooQOilt_FlqPuNd4GsIkCcfFAsIttRkP9WweWvg)

**+d**
: puts DEC VT100 graphics characters in the C0 range (default for upright, character-cell fonts).

**-d**
: omits DEC VT100 graphics characters from the C0 range (default for all font types except upright, character-cell fonts).

## Operands

*source-name*
: is the name of an ISO 10646-1 encoded BDF file.

*mapping-file*
: is the name of a character set table like those at **<[ftp://ftp.unicode.org/Public/MAPPINGS/](ftp://ftp.unicode.org/Public/MAPPINGS/)>** . These files can also typically be found installed in the */usr/share/X11/fonts/util* directory.

*registry-encoding*
: are the CHARSET_REGISTRY and CHARSET_ENCODING field values for the font name (XLFD) of the target font, separated by a hyphen.

Any number of *mapping-file* and *registry-encoding* operand pairs may be specified.

## Example

The command

> ucs2any 6x13.bdf 8859-1.TXT iso8859-1 8859-2.TXT iso8859-2

will generate the files *6x13-iso8859-1.bdf* and *6x13-iso8859-2.bdf* .

## Future Directions

Hopefully a future release will have a facility similar to **ucs2any** built into the server, and reencode ISO 10646-1 on the fly, because storing the same fonts in many different encodings is clearly a waste of storage capacity.

## See Also

***[bdftruncate](https://linux.die.net/man/1/bdftruncate)** (1)*

## Author

**ucs2any** was written by Markus Kuhn.

Branden Robinson wrote this manual page, originally for the Debian Project.