---
title: anytooff(1) - Linux man page
source: "https://linux.die.net/man/1/anytooff"
---

# anytooff(1) - Linux man page

## Name

anytooff - filter to convert a (set of) geomview data **file** (s) containing any geomview primitives into a single polylist.

## Synopsis

anytooff [filename ...]

## Description

Anytooff reads OOGL geometry data (from the given files, if any, otherwise from standard input) and outputs the new polylist (in OFF format) to standard output. Offcombine is a synonym for anytooff.

## Bugs

In converting a list object, anytooff uses ***[plcombine](https://linux.die.net/man/3/plcombine)** (3)* to merge the members of the list. ***[plcombine](https://linux.die.net/man/3/plcombine)** (3)* has certain limitations with regard to the way in handles color and normal data; see its manual page for details.

When vector objects are switched into polylists, they are transformed into polygons with two vertices. The faces of the polygons are the same color as the given vectors, but the edges of the polygons, which are their only visible aspect, have no color.

## See Also

***[anytopl](https://linux.die.net/man/3/anytopl)** (3)* , ***[geomview](https://linux.die.net/man/1/geomview)** (1)*

## Author

```
Celeste Fowler
The Geometry Center
```

## Referenced By

**[bdy](https://linux.die.net/man/1/bdy)** (1), **[clip](https://linux.die.net/man/1/clip)** (1), **[geomutil](https://linux.die.net/man/3/geomutil)** (3), **[polymerge](https://linux.die.net/man/1/polymerge)** (1)