---
title: x2sys_binlist(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/x2sys_binlist"
---

# x2sys_binlist(1) - Linux man page

## Name

x2sys_binlist - Create bin-index files from track data files

## Synopsis

**x2sys_binlist** ***track** (s)* **-T** *TAG* [ **-D** ] [ **-E** ] [ **-V** ]

## Description

**x2sys_binlist** reads one or more track data files and produces a multi-segment ASCII track bin-index file (tbf) with the track name in the header and one data record per bin crossed; these records contain *lon, lat, index, flags* [, *dist* ], where *lon, lat* are the coordinates of the center of the bin, the *index* is the 1-D number of the bin, and *flags* is a bitflag that describes which data fields were available in this bin. The optional *dist* requires **-D** . The input files can be of any format, which must be described and passed with the **-T** option. The bin-index listing is a crude representation of where the track goes and is used by the data archivist to build an x2sys track data base for miscellaneous track queries, such as when needing to determine which tracks should be compared in a crossover analysis. You must run **x2ys_init** to initialize the tag before you can run the indexing.

*tracks*
: Can be one or more ASCII, native binary, or COARDS netCDF 1-D data files. To supply the data files via a text file with a list of tracks (one per record), specify the name of the track list after a leading equal-sign (e.g., =tracks.lis). If the names are missing their file extension we will append the suffix specified for this *TAG* . Track files will be searched for first in the current directory and second in all directories listed in **$X2SYS_HOME** / *TAG* / *TAG* _paths.txt (if it exists). [If **$X2SYS_HOME** is not set it will default to **$GMT_SHAREDIR** /x2sys]. (Note: MGD77 files will also be looked for via **MGD77_HOME** /mgd77_paths.txt and *.gmt files will be searched for via **$GMT_SHAREDIR** /mgg/gmtfile_paths).

**-T**
: Specify the x2sys *TAG* which tracks the attributes of this data type.

## Options

No space between the option flag and the associated arguments.

**-D**
: Calculate the length of trackline segments per bin [Default skips this step]. The length fragments are given as the 5th output column (after the *flags* ). The length units are obtained via the TAB setting (see **x2sys_init** ).

**-E**
: Convert geographic data to a cylindrical equal-area projection prior to binning. Basically, we apply the projection **-JY** *lon0* /37:04:17.166076/360, where *lon0* is the mid-longitude of the region. Requires **-D** , geographical data, and a global region (e.g., **-Rg** or **-Rd** ). This option is useful for statistics related to trackline density but should not be used when preparing bin-index files for the x2sys track data bases.

**-V**
: Selects verbose mode, which will send progress reports to stderr [Default runs "silently"].

## Examples

To create a bin index file from the MGD77 file 01030061.mgd77 using the settings associated with the tag MGD77, do

**x2sys_binlist** 01030061.mgd77 **-T** MGD77 > 01030061.tbf

To create a track bin index file of all MGD77+ files residing in the current directory using the settings associated with the tag MGD77+ and calculate track distances, run

**x2sys_binlist** *.nc **-T** MGD77+ -D > all.tbf

## See Also

***[x2sys_cross](https://linux.die.net/man/1/x2sys_cross)** (1)* , ***[x2sys_datalist](https://linux.die.net/man/1/x2sys_datalist)** (1)* , ***[x2sys_get](https://linux.die.net/man/1/x2sys_get)** (1)* , ***[x2sys_init](https://linux.die.net/man/1/x2sys_init)** (1)* , ***[x2sys_put](https://linux.die.net/man/1/x2sys_put)** (1)* , ***[x2sys_report](https://linux.die.net/man/1/x2sys_report)** (1)* , ***[x2sys_solve](https://linux.die.net/man/1/x2sys_solve)** (1)*

## Referenced By

**[x2sys_list](https://linux.die.net/man/1/x2sys_list)** (1), **[x2sys_merge](https://linux.die.net/man/1/x2sys_merge)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEF9jpSecX2XN9i_Ev1B6KSM&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRY8GMUz9Z1vZfZ-z61XkzSiLPZ3ZH3xFwxFJY9GcFEV8BbqxOR1Ng5LSxifPnQkeeRCx0woEXSA0TVQ_lMcm_ExpEPaA)