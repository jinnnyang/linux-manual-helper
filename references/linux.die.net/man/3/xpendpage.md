---
title: "xpendpage(3): Indicates end of print page - Linux man page"
source: "https://linux.die.net/man/3/xpendpage"
---

# xpendpage(3) - Linux man page

## Name

XpEndPage - Indicates the end of a print page.

## Synopsis

cc [ flag... ] file... -lXp [ library... ]

#include <X11/extensions/Print.h>

**void XpEndPage** ( *display* )  
Display * *display* ;

## Description

XpEndPage signals the end of a print page, and causes window to be unmapped. All resulting page data is assembled and combined with data previously sent by XpPutDocumentData. No generation of document data will occur for rendering operations to the corresponding windows after XpEndPage is called.

For clients selecting XPPrintMask (see XpSelectInput), the event XPPrintNotify is generated with its detail field set to XPEndPageNotify when the *X Print Server* has completed XpEndPage.

## Arguments

*display*

: Specifies a pointer to the Display structure; returned from XOpenDisplay.

## Diagnostics

XPBadSequence

The function was not called in the proper order with respect to the other X Print Service Extension calls; for example, XpStartPage was called before XpStartJob or was called for a type XPDocRaw document.

## See Also

**XpPutDocumentData.** (3Xp), **XpSelectInput** (3Xp), **XpStartPage** (3Xp)