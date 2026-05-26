---
title: "shasum(1): Print/Check SHA Checksums - Linux man pagetemu"
source: "https://linux.die.net/man/1/shasum"
---

# shasum(1) - Linux man page

## Name

shasum - Print or Check SHA Checksums

## Synopsis

```
Usage: shasum [OPTION] [FILE]...
   or: shasum [OPTION] --check [FILE]
Print or check SHA checksums.
With no FILE, or when FILE is -, read standard input.

 -a, --algorithm    1 (default), 224, 256, 384, 512
 -b, --binary       read files in binary mode (default on DOS/Windows)
 -c, --check        check SHA sums against given list
 -p, --portable     read files in portable mode
                        produces same digest on Windows/Unix/Mac
 -t, --text         read files in text mode (default)

The following two options are useful only when verifying checksums:

 -s, --status       don't output anything, status code shows success
 -w, --warn         warn about improperly formatted SHA checksum lines

 -h, --help         display this help and exit
 -v, --version      output version information and exit

The sums are computed as described in FIPS PUB 180-2.  When checking,
the input should be a former output of this program.  The default mode
is to print a line with checksum, a character indicating type (`*'
for binary, `?' for portable, ` ' for text), and name for each FILE.
```

## Description

The *shasum* script provides the easiest and most convenient way to compute SHA message digests. Rather than writing a program, the user simply feeds data to the script via the command line, and waits for the results to be printed on standard output. Data can be fed to *shasum* through files, standard input, or both.

The following command shows how easy it is to compute digests for typical inputs such as the NIST test vector "abc":

```
perl -e "print qw(abc)" | shasum
```

Or, if you want to use SHA-256 instead of the default SHA-1 , simply say:

```
perl -e "print qw(abc)" | shasum -a 256
```

Since *shasum* uses the same interface employed by the familiar *sha1sum* program (and its somewhat outmoded anscestor *md5sum* ), you can install this script as a convenient drop-in replacement.

## Author

Copyright © 2003-2008 Mark Shelor <[mshelor@cpan.org](mailto:mshelor@cpan.org)>.

## See Also

shasum is implemented using the Perl module Digest::SHA or Digest::SHA::PurePerl.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI9UkRsH_vwnLHgrYX60J2E&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRTuf8tdb56ilWpiVObU4Oz1_oQi-ruyLXqqmfiwMy_WAvY8Q3M2V6fYoW-bxH0EtPlCvBM33NYyOH0YEey8ZOkaQUAGA)