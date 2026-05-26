---
title: get_vector_rotation_quat(3) - Linux man page
source: "https://linux.die.net/man/3/get_vector_rotation_quat"
---

# get_vector_rotation_quat(3) - Linux man page

## Name

get_vector_rotation_quat - Constructs a quaternion to rotate points around a vector. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void get_vector_rotation_quat(QUAT *q, float x, y, z, float a);**

## Description

Constructs a quaternion that will rotate points around the specified x,y,z vector by the specified angle (given in binary, 256 degrees to a circle format).