---
title: urxvt256c-selection-popup(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/urxvt256c-selection-popup"
---

# urxvt256c-selection-popup(1) - Linux man page

## Name

selection-popup (enabled by default)

## Description

Binds a popup menu to Ctrl-Button3 that lets you convert the selection text into various other formats/action (such as uri unescaping, perl evaluation, web-browser starting etc.), depending on content.

Other extensions can extend this popup menu by pushing a code reference onto "@{ $term->{selection_popup_hook} }", which gets called whenever the popup is being displayed.

Its sole argument is the popup menu, which can be modified. The selection is in $_, which can be used to decide whether to add something or not. It should either return nothing or a string and a code reference. The string will be used as button text and the code reference will be called when the button gets activated and should transform $_.

The following will add an entry "a to b" that transforms all "a"s in the selection to "b"s, but only if the selection currently contains any "a"s:

```
push @{ $self->{term}{selection_popup_hook} }, sub {
   /a/ ? ("a to b" => sub { s/a/b/g }
       : ()
};
```

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMMGbs63kmv9EkWU4Ptjv0E&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/c2c59204-44a9-11f1-8fd6-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/c2c59204-44a9-11f1-8fd6-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRr9Ls3dvo6YjST-oUvROPpblfql1tCzUY0p8e8t7lvS5RpdMeGNxe1TOnf3GNfo5Mvy71lYBZgUSCC5MYU3B4cBp-pkA)