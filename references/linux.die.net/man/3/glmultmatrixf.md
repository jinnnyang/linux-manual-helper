---
title: glmultmatrixf(3) - Linux man page
source: "https://linux.die.net/man/3/glmultmatrixf"
---

# glmultmatrixf(3) - Linux man page

## Name

**glMultMatrixd, glMultMatrixf** - multiply the current matrix with the specified matrix

## C Specification

void **glMultMatrixd** ( const GLdouble **m* )

void **glMultMatrixf** ( const GLfloat **m* )

## Parameters

*m*

Points to 16 consecutive values that are used as the elements of a $4 ~times~ 4$ column-major matrix.

## Description

**glMultMatrix** multiplies the current matrix with the one specified using *m* , and replaces the current matrix with the product.

The current matrix is determined by the current matrix mode (see **glMatrixMode** ). It is either the projection matrix, modelview matrix, or the texture matrix.

## Examples

If the current matrix is $C$, and the coordinates to be transformed are, $v ~=~ (v[0], v[1], v[2], v[3])$. Then the current transformation is $C ~times~ v$, or

Calling **glMultMatrix** with an argument of $"m" ~=~ m[0], m[1], ..., m[15]$ replaces the current transformation with $(C ~times~ M) ~times~ v$, or

Where '$times$' denotes matrix multiplication, and $v$ is represented as a $4 ~times~ 1$ matrix.

## Notes

While the elements of the matrix may be specified with single or double precision, the GL may store or operate on these values in less than single precision.

In many computer languages $4 ~times~ 4$ arrays are represented in row-major order. The transformations just described represent these matrices in column-major order. The order of the multiplication is important. For example, if the current transformation is a rotation, and **glMultMatrix** is called with a translation matrix, the translation is done directly on the coordinates to be transformed, while the rotation is done on the results of that translation.

## Errors

**GL_INVALID_OPERATION** is generated if **glMultMatrix** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGet** with argument **GL_MATRIX_MODE  
glGet** with argument **GL_COLOR_MATRIX  
glGet** with argument **GL_MODELVIEW_MATRIX  
glGet** with argument **GL_PROJECTION_MATRIX  
glGet** with argument **GL_TEXTURE_MATRIX**

## See Also

****glLoadIdentity** (3G)** , ****glLoadMatrix** (3G)** , ****glMatrixMode** (3G)** , ****glPushMatrix** (3G)**