---
title: "urxvt256c-ml-option-popup(1): option menu - Linux man pagetemu"
source: "https://linux.die.net/man/1/urxvt256c-ml-option-popup"
---

# urxvt256c-ml-option-popup(1) - Linux man page

## Name

option-popup - option menu (enabled by default)

## Description

Binds a popup menu to Ctrl-Button2 that lets you toggle (some) options at runtime.

Other extensions can extend this popup menu by pushing a code reference onto "@{ $term->{option_popup_hook} }", which gets called whenever the popup is being displayed.

Its sole argument is the popup menu, which can be modified. It should either return nothing or a string, the initial boolean value and a code reference. The string will be used as button text and the code reference will be called when the toggle changes, with the new boolean value as first argument.

The following will add an entry "myoption" that changes "$self->{myoption}":

```
push @{ $self->{term}{option_popup_hook} }, sub {
   ("my option" => $myoption, sub { $self->{myoption} = $_[0] })
};
```

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHcDCZaA1mMaFvxpAY8ceFw&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSo9HCujLmGvalggYRAb2FefVg4BUkhroCggf8Lfw5tAHX_hWaNzq1Ok5otuUNqMmFEWI1or44YI7DvbD_wtz7GCA0qfA)