---
title: wordview(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/wordview"
---

# wordview(1) - Linux man page

## Name

wordview - displays text contained in MS-Word file in X window

## Synopsis

**wordview** [ *filename* ]

## Description

**wordview** is simple GUI wrapper around ***[catdoc](https://linux.die.net/man/1/catdoc)** (1)* which allows to browse through word file interactively. It doesn't allow to edit file, but allows to save plain text representation (or version with some TeX commands) into the file.

If for some reason **catdoc** doesn't recognize file encoding properly, **wordview** allows to specify encoding interactively.

## Options

**wordview** supports standard X options, supported by ***[wish](https://linux.die.net/man/1/wish)** (1)*

## X Resources

Following X resources can be used to customize **wordview** look:

**Wordview.Text.Background**
: background color for main window

**Wordview.Text.Foreground**
: Foreground color for main window

**Wordview.Text.selectBackground**
: Background color of selected text

**Wordview.Text.selectForeground**
: Foreground color of selected text

**Wordview.Text.Font**
: Font to display text. We recommend to use fixed-width font, such as Courier, becouse ***[catdoc](https://linux.die.net/man/1/catdoc)** (1)* is intended to convert Word into text. Either XLFD font names or Tk-style font specifications like **{Courier 12pt}** can be used for specifying font. If you use XLFD font names, usage of unicode (iso10646-1) fonts is recommended.

**Wordview.Text.findMode**
: How to search text. This option can have value either **exact** or **regexp** and specifis whether text is searched for exact match or for regular expression by default. This behavoir can be toggled interactively via checkbox in the search dialog.

**Wordview.Text.findCase**
: This boolean option controls whether search is case-sensitive. Default is no.

**Wordview.Menu.highlightBackground**
: Background color for highlighted menu item

**Wordview.Menu.highlightThickness**
**Wordview.Menu.activeBackground**
: Background color of active menu item.

**Wordview.Menu.activeBorderWidth**
: Width (in pixels) of border around highlighted menu item. Default is 0, which differs from Tk global default. See ***options** (n)* for more details.

A lot of other resource options which affect behavoir of standard Tk widgets can affect wordview. See Tcl/Tk manual pages for more information.

## See Also

***[catdoc](https://linux.die.net/man/1/catdoc)** (1)* , ***[wish](https://linux.die.net/man/1/wish)** (1)* , ***options** (n)*

## Author

Victor Wagner <[vitus@45.free.net](mailto:vitus@45.free.net)>. '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEY_x4UjsFrXmj5Rxi01iGo&pixel=true) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2079f61f2c/cd2f47fa-3813-4ec4-91be-85b03a6aa23b_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2079f61f2c/cd2f47fa-3813-4ec4-91be-85b03a6aa23b_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRsbkMC9TcPT0uYj2R-6ft20bFGvUURD_pa4AuojUfyGNwVCLqZGDogFwExJBwPzQUqVJdIWr9-35fe5IWz0N5CqW82Qw)