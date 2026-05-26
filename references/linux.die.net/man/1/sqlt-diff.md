---
title: "sqlt-diff(1): find diff b/w two schemas - Linux man pagetemu"
source: "https://linux.die.net/man/1/sqlt-diff"
---

# sqlt-diff(1) - Linux man page

## Name

sqlt-diff - find the differences b/w two schemas

## Synopsis

For help:

```
sqlt-diff -h|--help
```

For a list of all valid parsers:

```
sqlt -l|--list
```

To diff two schemas:

```
sqlt-diff [options] file_name1=parser1 file_name2=parser2
```

Options:

```
-d|--debug   Show debugging info
-t|--trace   Turn on tracing for Parse::RecDescent
-c|--case-insensitive   Compare tables/columns case-insensitively
--ignore-index-names    Ignore index name differences
--ignore-constraint-names   Ignore constraint name differences
--mysql_parser_version=<#####> Specify a target MySQL parser version
                               for dealing with /*! comments
--output-db=<Producer>  This Producer will be used instead of one
                        corresponding to parser1 to format output
                        for new tables
--ignore-view-sql    Ignore view SQL differences
--ignore-proc-sql    Ignore procedure SQL differences
--no-batch-alters    Do not clump multile alters to the same table into a
                     single ALTER TABLE statement where possible.
```

## Description

sqlt-diff is a utility for creating a file of SQL commands necessary to transform the first schema provided to the second. While not yet exhaustive in its ability to mutate the entire schema, it will report the following

• New tables
Using the Producer class of the target (second) schema, any tables missing in the first schema will be generated in their entirety (fields, constraints, indices).
• Missing/altered fields
Any fields missing or altered between the two schemas will be reported as:
: 
  ```
  ALTER TABLE <table_name>
    [DROP <field_name>]
    [CHANGE <field_name> <datatype> (<size>)] ;
  ```

• Missing/altered indices
Any indices missing or of a different type or on different fields will be indicated. Indices that should be dropped will be reported as such:
: 
  ```
  DROP INDEX <index_name> ON <table_name> ;
  ```
  
  An index of a different type or on different fields will be reported as a new index as such:
  
  ```
  CREATE [<index_type>] INDEX [<index_name>] ON <table_name>
    ( <field_name>[,<field_name>] ) ;
  ```

ALTER , CREATE , DROP statements are created by SQL::Translator::Producer::*, see there for support/problems.

Currently (v0.0900), only MySQL is supported by this code.

## Author

Ken Youens-Clark <[kclark@cpan.org](mailto:kclark@cpan.org)>.

## See Also

SQL::Translator, <[http://sqlfairy.sourceforge.net](http://sqlfairy.sourceforge.net)>.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGKIqq2G9bZQ2Hu6d-bUsfc&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSUDM7SH14DCb-ImCwcI62qyNzUS4gf9IP9QlrtLdsp8os2qjGOhLOXIhtklJze76w4Mb81gDcfsbPuX7idsPful1gBbQ)