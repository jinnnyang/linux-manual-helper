---
title: "xmlpretty(1): XML pretty printer - Linux man pagetemu"
source: "https://linux.die.net/man/1/xmlpretty"
---

# xmlpretty(1) - Linux man page

## Name

xmlpretty - XML pretty printer

## Synopsis

```
xmlpretty [--options] [filename]
```

## Description

**xmlpretty** is the commandline interface to XML::Handler::YAWriter, acting as a tool to add and remove pretty printing to XML files.

**xmlpretty** has several methods to add human readablitiy.

If you want to add readablity without adding so-called *ignorable whitespace* , use it in the following way :

```
$ xmlpretty --AddHiddenNewline \
            --AddHiddenAttrTab \
        --CatchEmptyElement \
        uglyfile.xml > prettyfile.xml
```

If you do **not** want to process the file further, but only want it human readable, add visible whitespace to the file as follows :

```
$ xmlpretty --PrettyWhiteNewline \
            --PrettyWhiteIndent \
        --CatchEmptyElement \
        uglyfile.xml > prettyfile.xml
```

You may use YAWriter to clean whitespace from XML documents. This may work in 99% of the cases where you want to get rid of ignorable whitespace caused by the various forms of pretty printing.

```
$ xmlpretty --NoWhiteSpace \
            --NoComments \
            --AddHiddenNewline \
        --AddHiddenAttrTab \
        --CatchEmptyElement \
        prettyfile.xml > cleanfile.xml
```

**Options**

Options are given in a gnu like --option idiom.
AddHiddenNewline boolean
: Add hidden newline before ">"

AddHiddenAttrTab boolean
: Add hidden tabulation for attributes

CatchEmptyElement boolean
: Catch empty Elements, apply "/>" compression

CatchWhiteSpace boolean
: Catch whitespace with comments

IsSGML boolean
: This option will cause start_document, processing_instruction and doctype_decl to appear as SGML . The SGML is still well-formed of course, if your SAX events are well-formed.

NoComments boolean
: Supress Comments

NoDTD boolean
: Supress DTD

NoPI boolean
: Supress Processing Instructions

NoProlog boolean
: Supress <?xml ... ?> Prolog

NoWhiteSpace boolean
: Supress WhiteSpace to clean documents from prior pretty printing.

PrettyWhiteIndent boolean
: Add visible indent before any eventstring

PrettyWhiteNewline boolean
: Add visible newlines before any eventstring

SAX1 boolean (not yet implemented)
: Output only SAX1 compilant eventstrings

**Bugs:**

Automatic recoding between 8bit and 16bit does not yet work correctly !

I have Perl-5.6 at home and here I can specify "use utf8;" in the right places to make recoding work. But I dislike saying "use 5.00555;" because many systems run 5.00503.

## Author

Michael Koehne, [Kraehe@Copyleft.De](mailto:Kraehe@copyleft.de)

## Thanks

"Derksen, Eduard (Enno), CSCIO " <[enno@att.com](mailto:enno@att.com)> helped me with the Escape hash and gave quite a lot of usefull comments.

## See Also

perl and XML::Parser::PerlSAX

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI2N2eQknpz4ebkR5xiQLLE&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTIQrplUBx5lX8-fUcbdtyYLK0TQ-fnqHH5kL6Tw7-7jKThKGkCMJ_PaC0XoX-gvqvj81kMi2Kj5uJ33kDdK5EETm5YiA)