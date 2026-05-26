---
title: xkbgetupdatedmap(3) - Linux man page
source: "https://linux.die.net/man/3/xkbgetupdatedmap"
---

# xkbgetupdatedmap(3) - Linux man page

## Name

XkbGetUpdatedMap - Update the client or server map information in an existing keyboard description

## Synopsis

**Status XkbGetUpdatedMap (Display *** *display* **, unsigned int** *which* **, XkbDescPtr** *xkb* **);**

## Arguments

*- display*

: connection to X server

*- which*
: mask selecting subcomponents to populate

*- xkb*

keyboard description to be updated

## Description

The *which* parameter is a bitwise inclusive OR of the masks in Table 1. If the needed components of the *xkb* structure are not already allocated, *XkbGetUpdatedMap* allocates them. *XkbGetUpdatedMap* fetches the requested information for the device specified in the XkbDescRec passed in the *xkb* parameter.

: 
  *XkbGetUpdatedMap* is synchronous; it queries the server for the desired information, waits for a reply, and then returns. If successful, *XkbGetUpdatedMap* returns Success. If unsuccessful, *XkbGetUpdatedMap* returns one of the following: BadAlloc (unable to allocate a component in the XkbDescRec structure), BadValue (some mask bits in *which* are undefined), BadImplementation (a compatible version of the Xkb extension is not available in the server or the reply from the server was invalid).
  
  ## Return Values
  
  Success
  
  The *XkbGetUpdatedMap* function returns Success if a reply is received to the server query for the desired information.
  
  ## Structures
  
  The complete description of an Xkb keyboard is given by an XkbDescRec. The component structures in the XkbDescRec represent the major Xkb components.
  
  ```
  typedef struct {
     struct _XDisplay * display;      /∗ connection to X server */
     unsigned short     flags;        /∗ private to Xkb, do not modify */
     unsigned short     device_spec;  /∗ device of interest */
     KeyCode            min_key_code; /∗ minimum keycode for device */
     KeyCode            max_key_code; /∗ maximum keycode for device */
     XkbControlsPtr     ctrls;        /∗ controls */
     XkbServerMapPtr    server;       /∗ server keymap */
     XkbClientMapPtr    map;          /∗ client keymap */
     XkbIndicatorPtr    indicators;   /∗ indicator map */
     XkbNamesPtr        names;        /∗ names for all components */
     XkbCompatMapPtr    compat;       /∗ compatibility map */
     XkbGeometryPtr     geom;         /∗ physical geometry of keyboard */
  } XkbDescRec, *XkbDescPtr;
  ```
  
  The *display* field points to an X display structure. The *flags* field is private to the library: modifying *flags* may yield unpredictable results. The *device_spec* field specifies the device identifier of the keyboard input device, or XkbUseCoreKeyboard, which specifies the core keyboard device. The *min_key_code* and *max_key_code* fields specify the least and greatest keycode that can be returned by the keyboard.
  
  Each structure component has a corresponding mask bit that is used in function calls to indicate that the structure should be manipulated in some manner, such as allocating it or freeing it. These masks and their relationships to the fields in the XkbDescRec are shown in Table 2.

## Diagnostics

**BadAlloc**

Unable to allocate storage
**BadImplementation**

Invalid reply from server

**BadValue**

An argument is out of range

## See Also

**[xkbchangetypesofkey](https://linux.die.net/man/3/xkbchangetypesofkey)** (3), **[xkbcopykeytype](https://linux.die.net/man/3/xkbcopykeytype)** (3), **[xkbcopykeytypes](https://linux.die.net/man/3/xkbcopykeytypes)** (3), **[xkbgetkeyactions](https://linux.die.net/man/3/xkbgetkeyactions)** (3), **[xkbgetkeybehaviors](https://linux.die.net/man/3/xkbgetkeybehaviors)** (3), **[xkbgetkeyexplicitcomponents](https://linux.die.net/man/3/xkbgetkeyexplicitcomponents)** (3), **[xkbgetkeymodifiermap](https://linux.die.net/man/3/xkbgetkeymodifiermap)** (3), **[xkbgetkeysyms](https://linux.die.net/man/3/xkbgetkeysyms)** (3), **[xkbgetkeytypes](https://linux.die.net/man/3/xkbgetkeytypes)** (3), **[xkbresizekeyactions](https://linux.die.net/man/3/xkbresizekeyactions)** (3), **[xkbresizekeysyms](https://linux.die.net/man/3/xkbresizekeysyms)** (3), **[xkbresizekeytype](https://linux.die.net/man/3/xkbresizekeytype)** (3), **XkbGetVirtualModMap** (3), **[xkbgetvirtualmods](https://linux.die.net/man/3/xkbgetvirtualmods)** (3)

## Referenced By

**[xkbgetmap](https://linux.die.net/man/3/xkbgetmap)** (3)