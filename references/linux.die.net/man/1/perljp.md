---
title: "perljp(1): XXXXXXX Perl XXXXXXX - Linux man page"
source: "https://linux.die.net/man/1/perljp"
---

# perljp(1) - Linux man page

## Name

perljp - XXXXXXX Perl XXXXXXX

## Xxx

Perl XXXXXXXXXXXXXXXXXXXXXX !

Perl 5.8.0 XXXXXXXXXUnicodeXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXi XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX CJK ( XXXXXXXXXXXXXXXXXXXXXXXXXXXXX )XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXUnicodeXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXiXXXXXXXXXXXXXXXXXXXXiXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXiXXXu XXXXXXXXXXXXXXXXXXXXXOSXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX (PCXXXXXXXXXMacintosh)XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

Perl XXXXXXX Unicode XXXXXXXXXXXXXXXXXXPerl XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXi XXXXXXXXXXXX Unicode XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX Encode XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXUnicode XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

XXXXXXXXX Encode XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

```
7bit-jis      AdobeStandardEncoding AdobeSymbol       AdobeZdingbat
ascii             big5              big5-hkscs        cp1006
cp1026            cp1047            cp1250            cp1251
cp1252            cp1253            cp1254            cp1255
cp1256            cp1257            cp1258            cp37
cp424             cp437             cp500             cp737
cp775             cp850             cp852             cp855
cp856             cp857             cp860             cp861
cp862             cp863             cp864             cp865
cp866             cp869             cp874             cp875
cp932             cp936             cp949             cp950
dingbats          euc-cn            euc-jp            euc-kr
gb12345-raw       gb2312-raw        gsm0338           hp-roman8
hz                iso-2022-jp       iso-2022-jp-1     iso-8859-1
iso-8859-10       iso-8859-11       iso-8859-13       iso-8859-14
iso-8859-15       iso-8859-16       iso-8859-2        iso-8859-3
iso-8859-4        iso-8859-5        iso-8859-6        iso-8859-7
iso-8859-8        iso-8859-9        iso-ir-165        jis0201-raw
jis0208-raw       jis0212-raw       johab             koi8-f
koi8-r            koi8-u            ksc5601-raw       MacArabic
MacCentralEurRoman  MacChineseSimp    MacChineseTrad    MacCroatian
MacCyrillic       MacDingbats       MacFarsi          MacGreek
MacHebrew         MacIcelandic      MacJapanese       MacKorean
MacRoman          MacRomanian       MacRumanian       MacSami
MacSymbol         MacThai           MacTurkish        MacUkrainian
nextstep          posix-bc          shiftjis          symbol
UCS-2BE           UCS-2LE           UTF-16            UTF-16BE
UTF-16LE          UTF-32            UTF-32BE          UTF-32LE
utf8              viscii
```

( XXX114XXXX )

XXXXXXXXXXXXXXXXXXXXXXFOOXXXXXXXXXXXXXXUTF-8XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

```
perl -Mencoding=FOO,STDOUT,utf8 -pe1 < file.FOO > file.utf8
```

XXXXXXXXPerlXXXXXXXXXXXXXXXPerlXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXpiconvXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

```
piconv -f FOO -t utf8 < file.FOO > file.utf8
piconv -f utf8 -t FOO < file.utf8 > file.FOO
```

**About (jcode.pl|Jcode.pm|JPerl)**

5.8XXXXXXXXXXXXXXXXXXXXXXXXEUC-JPXXXXXXXXXXXXXXXXXiXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXJcode.pmXXX( [http://openlab.jp/Jcode/](http://openlab.jp/Jcode/) )XXXperl4XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXjcode.pl( [http://srekcah.org/jcode/](http://srekcah.org/jcode/) )XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXCGIXXXXXXXXXXn~XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

5.005XXXXXXXPerlXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXiXXXXXXXXXJperlXXXXXXXXXXXXXXXXXXX( [http://homepage2.nifty.com/kipp/perl/jperl/index.html](http://homepage2.nifty.com/kipp/perl/jperl/index.html) )XXXXXXXXXXXMac OS 9.x/ClassicXXXXXXPerlXXXMacPerlXXXXXXXXXXXXXXXMacJPerlXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX( [http://world.std.com/~habilis/macjperl/](http://world.std.com/~habilis/macjperl/) ).XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXEUC-JPXXXXXXXXXShift_JISXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

Perl5.8XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXPerlXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX114XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXCPANXXXXi XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
• XXXXXXX
XXXXXXXXXXXXXXXXXXXXXXShift_JISXXXXXXXXXXEUC-JPXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
: 
  ```
  # jcode.pl
  require "jcode.pl";
  while(<>){
    jcode::convert(*_, 'euc', 'sjis');
    print;
  }
  # Jcode.pm
  use Jcode;
  while(<>){
        print Jcode->new($_, 'sjis')->euc;
  }
  # Perl 5.8
  use Encode;
  while(<>){
    from_to($_, 'shiftjis', 'euc-jp');
    print;
  }
  # Perl 5.8 - encoding XXXXXn~XXXXXXX
  use encoding 'euc-jp', STDIN => 'shiftjis';
  while(<>){
        print;
  }
  ```

• Jperl XXXXXXXXXXXXXXXXX
: 
  ```
  XXXXXXXXXXXX"shebang"XXXXXXXXXXXXXXXXXXXXXXXXJperlXXXXXXscriptXXXXXXXXXXXXiXXXXXXXXXXXXXXXXn~XXXXXXXXXXXXXXXXXXXXXXXXXXXX
  
    #!/path/to/jperl
    XXX
    #!/path/to/perl -Mencoding=euc-jp
  
  XXXXXXXXXX perldoc encoding XXXXXXXXXXXXXXXXXXXXXXXXXXXX
  ```

**XXXXXXXXXXXXXXX**

PerlXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXPerlXXXXXXXXXXXXUnicodeXXXXXXXXXXXXXXXXXXXXXXEncodeXXXXXXXXXXXXXXXXXXXXXXXiXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXo XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

```
perldoc perlunicode # PerlXXXUnicodeXXXXXXXXXXXXXX
perldoc Encode      # EncodeXXXXXXXXXXXXXXXXXXX
perldoc Encode::JP  # XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

**PerlXXXXXXXXXXXXXX URL**

<[http://www.perl.com/](http://www.perl.com/)>
: Perl XXXXXXXXXXXXXXXX (O'Reilly and Associates)

<[http://www.cpan.org/](http://www.cpan.org/)>
: CPAN (Comprehensive Perl Archive Network)

<[http://lists.perl.org/](http://lists.perl.org/)>
: Perl XXXXXXXXXXXXXXXXXXXX

**PerlXXXXXXXXXXXXXXXX URL**

<[http://www.oreilly.com.tw/chinese/](http://www.oreilly.com.tw/chinese/)>
: O'Reilly XXXXPerlXXXXXXXXX( XXXXXXXXXXXX )

<[http://www.oreilly.com.cn/chinese/](http://www.oreilly.com.cn/chinese/)>
: O'Reilly XXXXPerlXXXXXXXXX( XXXXXXXXXXXX )

<[http://www.oreilly.co.jp/catalog.htm](http://www.oreilly.co.jp/catalog.htm)>
: XXXXiXXXXXXXXXXPerlXXXXXXXXX( XXXXXXX )

**Perl XXXXXXXXXXXXXXXXX**

<[http://www.pm.org/groups/asia.html](http://www.pm.org/groups/asia.html)>
: XXXXXXXXXXXXXXXXXXXXXX

<[http://www.pm.org/groups/asia.shtml#Japan](http://www.pm.org/groups/asia.shtml#Japan)>
: XXXX

<[http://www.pm.org/groups/asia.shtml#Korea%20](http://www.pm.org/groups/asia.shtml#Korea%20)(Republic%20of)>
: XXXXXXXXXXXXXXXXXXX

<[http://www.pm.org/groups/asia.shtml#Taiwan](http://www.pm.org/groups/asia.shtml#Taiwan)>
: XXXXXXXXXXXXXXX

**UnicodeXXXXXXXURL**

<[http://www.unicode.org/](http://www.unicode.org/)>
: Unicode XXXXXXXXXXXXXXX (UnicodeXXXXXXXXXXXXXXXX)

<[http://www.cl.cam.ac.uk/%7Emgk25/unicode.html](http://www.cl.cam.ac.uk/%7Emgk25/unicode.html)>
: UTF-8 and Unicode FAQ for Unix/Linux

<[http://kldp.org/Translations/html/UTF8-Unicode-KLDP/UTF8-Unicode-KLDP.html](http://kldp.org/Translations/html/UTF8-Unicode-KLDP/UTF8-Unicode-KLDP.html)>
: UTF-8 and Unicode FAQ for Unix/Linux ( XXXXXXXXXXX )

## Authors

Jarkko Hietaniemi <[jhi@iki.fi](mailto:jhi@iki.fi)> Dan Kogai ( XXXXXXX ) <[dankogai@dan.co.jp](mailto:dankogai@dan.co.jp)>