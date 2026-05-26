---
title: wmshell(3) - Linux man page
source: "https://linux.die.net/man/3/wmshell"
---

# wmshell(3) - Linux man page

## Name

WMShell - window-manager shell widget from the X toolkit

## Synopsis

**#include <X11/Shell.h>**

## Description

WMShell is a widget which is defined in the X Toolkit. We document its existence here for completeness. Please refer to the X Window System documentation for the real information regarding this widget.

## X Resources

|                  |                  |              |           |        |
|------------------|------------------|--------------|-----------|--------|
| Name             | Class            | Type         | Default   | Access |
|                  |                  |              |           |        |
| XtNtitle         | XtCTitle         | String       | (null)    | CSG    |
| XtNtitleEncoding | XtCTitleEncoding | Atom         | NULL      | CSG    |
| XtNwmTimeout     | XtCWmTimeout     | Int          | 5000      | CSG    |
| XtNwaitforwm     | XtCWaitforwm     | Boolean      | NULL      | CSG    |
| XtNtransient     | XtCTransient     | Boolean      | NULL      | CSG    |
| XtNbaseWidth     | XtCBaseWidth     | Int          | 135884268 | CSG    |
| XtNbaseHeight    | XtCBaseHeight    | Int          | 135884268 | CSG    |
| XtNwinGravity    | XtCWinGravity    | Gravity      | NULL      | CSG    |
| XtNminWidth      | XtCMinWidth      | Int          | 135884268 | CSG    |
| XtNminHeight     | XtCMinHeight     | Int          | 135884268 | CSG    |
| XtNmaxWidth      | XtCMaxWidth      | Int          | 135884268 | CSG    |
| XtNmaxHeight     | XtCMaxHeight     | Int          | 135884268 | CSG    |
| XtNwidthInc      | XtCWidthInc      | Int          | 135884268 | CSG    |
| XtNheightInc     | XtCHeightInc     | Int          | 135884268 | CSG    |
| XtNminAspectX    | XtCMinAspectX    | Int          | 135884268 | CSG    |
| XtNminAspectY    | XtCMinAspectY    | Int          | 135884268 | CSG    |
| XtNmaxAspectX    | XtCMaxAspectX    | Int          | 135884268 | CSG    |
| XtNmaxAspectY    | XtCMaxAspectY    | Int          | 135884268 | CSG    |
| XtNinput         | XtCInput         | Bool         | NULL      | CSG    |
| XtNinitialState  | XtCInitialState  | InitialState | NULL      | CSG    |
| XtNiconPixmap    | XtCIconPixmap    | Bitmap       | NULL      | CSG    |
| XtNiconWindow    | XtCIconWindow    | Window       | NULL      | CSG    |
| XtNiconX         | XtCIconX         | Int          | 135884268 | CSG    |
| XtNiconY         | XtCIconY         | Int          | 135884268 | CSG    |
| XtNiconMask      | XtCIconMask      | Bitmap       | NULL      | CSG    |
| XtNwindowGroup   | XtCWindowGroup   | Window       | NULL      | CSG    |
| XtNclientLeader  | XtCClientLeader  | Widget       | NULL      | CSG    |
| XtNwindowRole    | XtCWindowRole    | String       | (null)    | CSG    |
| XtNurgency       | XtCUrgency       | Boolean      | NULL      | CSG    |

**XtNtitle**

**XtNtitleEncoding**

**XtNwmTimeout**

**XtNwaitforwm**

**XtNtransient**

**XtNbaseWidth**

**XtNbaseHeight**

**XtNwinGravity**

**XtNminWidth**

**XtNminHeight**

**XtNmaxWidth**

**XtNmaxHeight**

**XtNwidthInc**

**XtNheightInc**

**XtNminAspectX**

**XtNminAspectY**

**XtNmaxAspectX**

**XtNmaxAspectY**

**XtNinput**

**XtNinitialState**

**XtNiconPixmap**

**XtNiconWindow**

**XtNiconX**

**XtNiconY**

**XtNiconMask**

**XtNwindowGroup**

**XtNclientLeader**

**XtNwindowRole**

**XtNurgency**

## Class Hierarchy

***[object](https://linux.die.net/man/3/object)** (3) **[rect](https://linux.die.net/man/3/rect)** (3) **[unnamedobj](https://linux.die.net/man/3/unnamedobj)** (3) **[core](https://linux.die.net/man/3/core)** (3) **[composite](https://linux.die.net/man/3/composite)** (3) **[shell](https://linux.die.net/man/3/shell)** (3) **WMShell** (3)*

## Callbacks

## Convenience Functions

## See Also

## Referenced By

**[applicationshell](https://linux.die.net/man/3/applicationshell)** (3), **[lesstif](https://linux.die.net/man/1/lesstif)** (1), **[toplevelshell](https://linux.die.net/man/3/toplevelshell)** (3), **[transientshell](https://linux.die.net/man/3/transientshell)** (3), **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), **[xmdialogshell](https://linux.die.net/man/3/xmdialogshell)** (3), **[xmdisplay](https://linux.die.net/man/3/xmdisplay)** (3), **[xmdragovershell](https://linux.die.net/man/3/xmdragovershell)** (3), **[xmgrabshell](https://linux.die.net/man/3/xmgrabshell)** (3)