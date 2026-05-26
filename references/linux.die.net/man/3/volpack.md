---
title: volpack(3) - Linux man page
source: "https://linux.die.net/man/3/volpack"
---

# volpack(3) - Linux man page

## Name

VolPack - introduction to VolPack, a library for volume rendering

## Synopsis

#include <volpack.h>

cc file.c -lvolpack -lm

## Description

VolPack is a portable software library for volume rendering. It is based on a new family of fast volume rendering algorithms (see Philippe Lacroute and Marc Levoy, Fast Volume Rendering Using a Shear-Warp Factorization of the Viewing Transformation, Proc. SIGGRAPH '94, in *Computer Graphics* , Annual Conference Series, 1994, pp. 451-458). For a tutorial introduction to the library see the *VolPack User's Guide.*

The following list includes all of the functions in the library grouped by general function, along with the corresponding man pages.

###

Rendering Contexts vpCreateContext ***[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3)*  
vpDestroyContext ***[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3)*

### Volumes

vpSetVolumeSize ***[vpsetvolumesize](https://linux.die.net/man/3/vpsetvolumesize)** (3)*  
vpSetVoxelSize ***[vpsetvoxelsize](https://linux.die.net/man/3/vpsetvoxelsize)** (3)*  
vpSetVoxelField ***[vpsetvoxelfield](https://linux.die.net/man/3/vpsetvoxelfield)** (3)*  
vpFieldOffset ***[vpsetvoxelfield](https://linux.die.net/man/3/vpsetvoxelfield)** (3)*  
vpSetRawVoxels ***[vpsetrawvoxels](https://linux.die.net/man/3/vpsetrawvoxels)** (3)*  
vpVolumeNormals ***[vpvolumenormals](https://linux.die.net/man/3/vpvolumenormals)** (3)*  
vpScanlineNormals ***[vpscanlinenormals](https://linux.die.net/man/3/vpscanlinenormals)** (3)*  
vpNormalIndex ***[vpnormalindex](https://linux.die.net/man/3/vpnormalindex)** (3)*  
vpNormal ***[vpnormalindex](https://linux.die.net/man/3/vpnormalindex)** (3)*

### Classified Volumes

vpSetClassifierTable ***[vpsetclassifiertable](https://linux.die.net/man/3/vpsetclassifiertable)** (3)*  
vpClassifyVolume ***[vpclassifyvolume](https://linux.die.net/man/3/vpclassifyvolume)** (3)*  
vpDestroyClassifiedVolume ***[vpclassifyvolume](https://linux.die.net/man/3/vpclassifyvolume)** (3)*  
vpClassifyScalars ***[vpclassifyscalars](https://linux.die.net/man/3/vpclassifyscalars)** (3)*  
vpClassifyScanline ***[vpclassifyscanline](https://linux.die.net/man/3/vpclassifyscanline)** (3)*

### Min-Max Octrees

vpCreateMinMaxOctree ***[vpcreateminmaxoctree](https://linux.die.net/man/3/vpcreateminmaxoctree)** (3)*  
vpMinMaxOctreeThreshold ***[vpcreateminmaxoctree](https://linux.die.net/man/3/vpcreateminmaxoctree)** (3)*  
vpDestroyMinMaxOctree ***[vpcreateminmaxoctree](https://linux.die.net/man/3/vpcreateminmaxoctree)** (3)*  
vpOctreeMask ***[vpoctreemask](https://linux.die.net/man/3/vpoctreemask)** (3)*

### View Transformations

vpCurrentMatrix ***[vpcurrentmatrix](https://linux.die.net/man/3/vpcurrentmatrix)** (3)*  
vpIdentityMatrix ***[vpidentitymatrix](https://linux.die.net/man/3/vpidentitymatrix)** (3)*  
vpTranslate ***[vptranslate](https://linux.die.net/man/3/vptranslate)** (3)*  
vpRotate ***[vprotate](https://linux.die.net/man/3/vprotate)** (3)*  
vpScale ***[vpscale](https://linux.die.net/man/3/vpscale)** (3)*  
vpMultMatrix ***[vpmultmatrix](https://linux.die.net/man/3/vpmultmatrix)** (3)*  
vpSetMatrix ***[vpsetmatrix](https://linux.die.net/man/3/vpsetmatrix)** (3)*  
vpWindow ***[vpwindow](https://linux.die.net/man/3/vpwindow)** (3)*  
vpWindowPHIGS ***[vpwindowphigs](https://linux.die.net/man/3/vpwindowphigs)** (3)*

### Shading and Lighting

vpSetLookupShader ***[vpsetlookupshader](https://linux.die.net/man/3/vpsetlookupshader)** (3)*  
vpSetShadowLookupShader ***[vpsetshadowlookupshader](https://linux.die.net/man/3/vpsetshadowlookupshader)** (3)*  
vpSetLight ***[vpsetlight](https://linux.die.net/man/3/vpsetlight)** (3)*  
vpSetMaterial ***[vpsetmaterial](https://linux.die.net/man/3/vpsetmaterial)** (3)*  
vpShadeTable ***[vpshadetable](https://linux.die.net/man/3/vpshadetable)** (3)*  
vpSetDepthCueing ***[vpsetdepthcueing](https://linux.die.net/man/3/vpsetdepthcueing)** (3)*

### Rendering

vpSetImage ***[vpsetimage](https://linux.die.net/man/3/vpsetimage)** (3)*  
vpRenderClassifiedVolume ***[vprenderrawvolume](https://linux.die.net/man/3/vprenderrawvolume)** (3)*  
vpRenderRawVolume ***[vprenderrawvolume](https://linux.die.net/man/3/vprenderrawvolume)** (3)*

### State Variables

vpEnable ***[vpenable](https://linux.die.net/man/3/vpenable)** (3)*  
vpSeti ***[vpseti](https://linux.die.net/man/3/vpseti)** (3)*  
vpSetd ***[vpseti](https://linux.die.net/man/3/vpseti)** (3)*  
vpGeti ***[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)*  
vpGetd ***[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)*  
vpGetp ***[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)*  
vpGetMatrix ***[vpgetmatrix](https://linux.die.net/man/3/vpgetmatrix)** (3)*  
vpGetMaterial ***vpGetvpSetMaterial** (3)*  
vpGetLight ***vpGetvpSetLight** (3)*  
vpSetCallback ***[vpsetcallback](https://linux.die.net/man/3/vpsetcallback)** (3)*  
vpSetClientData ***[vpsetclientdata](https://linux.die.net/man/3/vpsetclientdata)** (3)*

### File I/O

vpLoadClassifiedVolume ***[vploadrawvolume](https://linux.die.net/man/3/vploadrawvolume)** (3)*  
vpLoadMinMaxOctree ***[vploadrawvolume](https://linux.die.net/man/3/vploadrawvolume)** (3)*  
vpLoadRawVolume ***[vploadrawvolume](https://linux.die.net/man/3/vploadrawvolume)** (3)*  
vpLoadContext ***[vploadrawvolume](https://linux.die.net/man/3/vploadrawvolume)** (3)*  
vpStoreClassifiedVolume ***[vpstorerawvolume](https://linux.die.net/man/3/vpstorerawvolume)** (3)*  
vpStoreMinMaxOctree ***[vpstorerawvolume](https://linux.die.net/man/3/vpstorerawvolume)** (3)*  
vpStoreRawVolume ***[vpstorerawvolume](https://linux.die.net/man/3/vpstorerawvolume)** (3)*  
vpStoreContext ***[vpstorerawvolume](https://linux.die.net/man/3/vpstorerawvolume)** (3)*

### Utility Functions

vpRamp ***[vpramp](https://linux.die.net/man/3/vpramp)** (3)*  
vpExtract ***[vpextract](https://linux.die.net/man/3/vpextract)** (3)*  
vpTranspose ***[vptranspose](https://linux.die.net/man/3/vptranspose)** (3)*  
vpResample ***[vpresample](https://linux.die.net/man/3/vpresample)** (3)*  
vpSetFilter ***[vpsetfilter](https://linux.die.net/man/3/vpsetfilter)** (3)*  
vpBoxFilter ***[vpboxfilter](https://linux.die.net/man/3/vpboxfilter)** (3)*  
vpLinearFilter ***[vpboxfilter](https://linux.die.net/man/3/vpboxfilter)** (3)*  
vpBicubicFilter ***[vpboxfilter](https://linux.die.net/man/3/vpboxfilter)** (3)*  
vpGaussianFilter ***[vpboxfilter](https://linux.die.net/man/3/vpboxfilter)** (3)*  
vpIdentity3 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpIdentity4 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpSetVector3 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpSetVector4 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpNormalize3 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpMatrixVectorMult4 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpMatrixMult4 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpCrossProduct ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*  
vpSolveSystem4 ***[linearalgebra](https://linux.die.net/man/3/linearalgebra)** (3)*

### Error Handling

vpGetError ***[vpgeterror](https://linux.die.net/man/3/vpgeterror)** (3)*  
vpGetErrorString ***[vpgeterror](https://linux.die.net/man/3/vpgeterror)** (3)*

### Debugging

vpSetDebug ***[vpsetdebug](https://linux.die.net/man/3/vpsetdebug)** (3)*  
vpTracePixel ***[vptracepixel](https://linux.die.net/man/3/vptracepixel)** (3)*  
vpGetImage ***vpGetvpSetImage** (3)*  
vpBruteForceRender ***[vpbruteforcerender](https://linux.die.net/man/3/vpbruteforcerender)** (3)*

## Data Types

The following data types are declared in the VolPack header file (volpack.h):

vpContext
: An opaque handle for a rendering context. A context contains all of the information required to render a volume, including classification and shading parameters, the view transformation, a description of the format of the volume data, and private data structures used by the rendering routines.

vpResult
: A result code. Most of the library routines return the code VP_OK upon successful completion, or an error code if the library call fails.

vpVector3
: A three-element linear array of double-precision elements (double[3]).

vpVector4
: A four-element linear array of double-precisions elements (double[4]).

vpMatrix3
: A three-by-three array of double-precision elements (double[3][3]).

vpMatrix4
: A four-by-four array of double-precision elements (double[4][4]).

## Availability

Source code and documentation for VolPack are available free via the World Wide Web ([http://www-graphics.stanford.edu/software/volpack](http://www-graphics.stanford.edu/software/volpack)) or by anonymous ftp ([ftp://graphics.stanford.edu/pub/volpack](ftp://graphics.stanford.edu/pub/volpack)).

## See Also

*VolPack User's Guide*

## Referenced By

**[vpgetimage](https://linux.die.net/man/3/vpgetimage)** (3), **[vpgetlight](https://linux.die.net/man/3/vpgetlight)** (3), **[vpgetmaterial](https://linux.die.net/man/3/vpgetmaterial)** (3), **[vpgettimer](https://linux.die.net/man/3/vpgettimer)** (3)