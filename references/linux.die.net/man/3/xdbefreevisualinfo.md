---
title: xdbefreevisualinfo(3) - Linux man page
source: "https://linux.die.net/man/3/xdbefreevisualinfo"
---

# xdbefreevisualinfo(3) - Linux man page

## Name

XdbeFreeVisualInfo - frees information returned by **XdbeGetVisualInfo().**

## Synopsis

#include <X11/extensions/Xdbe.h>

void XdbeFreeVisualInfo( XdbeScreenVisualInfo *visual_info)

## Description

This function frees the list of XdbeScreenVisualInfo returned by the function **XdbeGetVisualInfo().**

## See Also

DBE, *XdbeAllocateBackBufferName(), XdbeBeginIdiom(), XdbeDeallocateBackBufferName(), XdbeEndIdiom(), XdbeGetBackBufferAttributes(), XdbeGetVisualInfo(), XdbeQueryExtension(), XdbeSwapBuffers().*