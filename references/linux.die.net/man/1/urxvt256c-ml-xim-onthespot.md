---
title: urxvt256c-ml-xim-onthespot(1) - Linux man page
source: "https://linux.die.net/man/1/urxvt256c-ml-xim-onthespot"
---

# urxvt256c-ml-xim-onthespot(1) - Linux man page

## Name

xim-onthespot - implement XIM "on-the-spot" behaviour

## Description

This perl extension implements OnTheSpot editing. It does not work perfectly, and some input methods don't seem to work well with OnTheSpot editing in general, but it seems to work at least for SCIM and kinput2.

You enable it by specifying this extension and a preedit style of "OnTheSpot", i.e.:

```
urxvt -pt OnTheSpot -pe xim-onthespot
```