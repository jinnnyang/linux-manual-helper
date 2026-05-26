---
title: feh-cam(1) - Linux man page
source: "https://linux.die.net/man/1/feh-cam"
---

# feh-cam(1) - Linux man page

## Name

**feh-cam** - utility for viewing live webcam images

## Synopsis

**feh-cam** [ *options* ] *keys*

: 
  ## Version

This manual documents feh-cam, shipped with feh version 2.9

## Deprecation Warning

This tool will be removed from the feh distribution by 2013.

If you still use it, please contact me at <[derf@finalrewind.org](mailto:derf@finalrewind.org)>

## Description

**feh-cam** is a perl wrapper for feh which simplifies viewing webcams using keyed bookmarks. It helps manage viewing your favourite webcam sites with feh.

## Options

```
-a ,  --add   key url refresh
```

: 
  Add *url* as *key* to the bookmarks file; when viewing, reload it every *refresh* seconds
  
  **-l** , **--list**  
  List each url / key pair in the bookmarks file
  
  **-f** , **--full-screen**  
  Start feh in full-screen mode
  
  **-k** , **--keep-images**  
  Save each webcam image in the current directory
  
  **-g** , **--geometry** *width* x *height*  
  Use window geometry *width* x *height*
  
  **-v** , **--verbose**  
  Start feh in verbose mode
  
  ## Files

The bookmarks are stored in *~/.cam_bookmarks*

## See Also

**[feh](https://linux.die.net/man/1/feh)** (1)

BSD March 20, 2013 BSD

## Referenced By

**[gen-cam-menu](https://linux.die.net/man/1/gen-cam-menu)** (1)