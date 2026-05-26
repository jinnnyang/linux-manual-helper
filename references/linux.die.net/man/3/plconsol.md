---
title: "plconsol(3): polylist consolidator - Linux man page"
source: "https://linux.die.net/man/3/plconsol"
---

# plconsol(3) - Linux man page

## Name

PLConsol() - polylist consolidator.

## Synopsis

Geom *PLConsol(Geom *g, float prec);

## Description

PLConsol() is a function which takes a geom, which must be a polylist, as its argument and returns a version of the polylist which has no repeated vertices. Two vertices are considered to be identical if they are within prec of one another. The comparison takes into account only the location of the points, not their normals or colors.

The vertices of the resultant polyline have been sorted, and so there order bears no resemblance to the order of the point in the original polylist.

## Linking

PLConsol() is part of the geomutil library; see ***[geomutil](https://linux.die.net/man/3/geomutil)** (3)* for information on how to link your program with this library.

## See Also

***[offconsol](https://linux.die.net/man/1/offconsol)** (1)* , ***[geomview](https://linux.die.net/man/1/geomview)** (1)* , ***[geomutil](https://linux.die.net/man/3/geomutil)** (3)*

## Author

```
Celeste Fowler
The Geometry Center
```

## Referenced By

**[bdy](https://linux.die.net/man/1/bdy)** (1), **[bdy](https://linux.die.net/man/3/bdy)** (3)