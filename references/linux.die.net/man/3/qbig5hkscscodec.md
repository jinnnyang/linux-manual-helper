---
title: qbig5hkscscodec(3) - Linux man page
source: "https://linux.die.net/man/3/qbig5hkscscodec"
---

# qbig5hkscscodec(3) - Linux man page

## Name

QBig5hkscsCodec - Conversion to and from the Big5-HKSCS encoding

## Synopsis

#include <qbig5codec.h>

Inherits QTextCodec.

## Description

The QBig5hkscsCodec class provides conversion to and from the Big5-HKSCS encoding.

QBig5hkscsCodec grew out of the QBig5Codec originally contributed by Ming-Che Chuang <[mingche@cobra.ee.ntu.edu.tw](mailto:mingche@cobra.ee.ntu.edu.tw)>. James Su <[suzhe@turbolinux.com.cn](mailto:suzhe@turbolinux.com.cn)> <[suzhe@gnuchina.org](mailto:suzhe@gnuchina.org)> and Anthony Fok <[anthony@thizlinux.com](mailto:anthony@thizlinux.com)> <[foka@debian.org](mailto:foka@debian.org)> implemented HKSCS-1999 QBig5hkscsCodec for Qt-2.3.x, but it was too late in Qt development schedule to be officially included in the Qt-2.3.x series.

Wu Yi <[wuyi@hancom.com](mailto:wuyi@hancom.com)> ported the HKSCS-1999 QBig5hkscsCodec to Qt-3.0.1 in March 2002.

With the advent of the new HKSCS-2001 standard, James Su <[suzhe@turbolinux.com.cn](mailto:suzhe@turbolinux.com.cn)> <[suzhe@gnuchina.org](mailto:suzhe@gnuchina.org)> generated the Big5-HKSCS<->Unicode tables with a very space-efficient algorithm. He generously donated his code to glibc in May 2002. Subsequently, James has generously allowed Anthony Fok to adapt the code for Qt-3.0.5.

Currently, the Big5-HKSCS tables are generated from the following sources, and with the Euro character added: <ol type=1>

1

[http://www.microsoft.com/typography/unicode/950.txt](http://www.microsoft.com/typography/unicode/950.txt)

2

[http://www.info.gov.hk/digital21/chi/hkscs/download/big5-iso.txt](http://www.info.gov.hk/digital21/chi/hkscs/download/big5-iso.txt)

3

[http://www.info.gov.hk/digital21/chi/hkscs/download/big5cmp.txt](http://www.info.gov.hk/digital21/chi/hkscs/download/big5cmp.txt)
There may be more fine-tuning to the QBig5hkscsCodec to maximize its compatibility with the standard Big5 (2002) mapping as determined by Li18nux Big5 Standard Subgroup. See http://www.autrijus.org/xml/ for the various Big5 CharMapML tables.

Copyright © 2000 Ming-Che Chuang Copyright © 2001, 2002 James Su, Turbolinux Inc. Copyright © 2002 WU Yi, HancomLinux Inc. Copyright © 2001, 2002 Anthony Fok, ThizLinux Laboratory Ltd.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met: <ol type=1>
4

Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

5

Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## See Also

**[http://doc.trolltech.com/qbig5hkscscodec.html](http://doc.trolltech.com/qbig5hkscscodec.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qbig5hkscscodec.3qt) and the Qt version (3.3.8).