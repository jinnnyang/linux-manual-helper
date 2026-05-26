---
title: gmt(1) - Linux man page
source: "https://linux.die.net/man/1/gmt"
---

# gmt(1) - Linux man page

## Name

GMT - The Generic Mapping Tools data processing and display software package

## Introduction

**GMT** is a collection of public-domain Unix tools that allows you to manipulate x,y and x,y,z data sets (filtering, trend fitting, gridding, projecting, etc.) and produce *PostScript* illustrations ranging from simple x-y plots, via contour maps, to artificially illuminated surfaces and 3-D perspective views in black/white or full color. Linear, log10, and power scaling is supported in addition to 25 common map projections. The processing and display routines within **GMT** are completely general and will handle any (x,y) or (x,y,z) data as input.

## Synopsis

**GMT** is also a wrapper script that can start any of the programs:

**GMT** module module-options

where module is the name of a **GMT** program and the options are those that pertain to that particular program.

## Gmt Overview

The following is a summary of all the programs supplied with **GMT** and a very short description of their purpose. Detailed information about each program can be found in the separate manual pages.

**blockmean** L2 (x,y,z) data filter/decimator  
**blockmedian** L1 (x,y,z) data filter/decimator  
**blockmode** Mode (x,y,z) data filter/decimator  
**filter1d** Filter 1-D data sets (time series)  
**fitcircle** Finds the best-fitting great circle to a set of points  
**gmt2rgb** Convert Sun rasterfile or grid to r, g, b grids  
**gmtconvert** Convert between ASCII and binary 1-D tables  
**gmtdefaults** List the current default settings  
**gmtmath** Mathematical operations on data tables  
**gmtset** Set individual default parameters  
**gmtselect** Extract data subsets based on spatial criteria  
**grdfilter** Filter 2-D data sets in the space domain  
**grd2cpt** Make a color palette table from grid files  
**grd2xyz** Conversion from 2-D grid file to table data  
**grdblend** Blend several partially over-lapping grid files onto one grid  
**grdclip** Limit the z-range in gridded data  
**grdcontour** Contouring of 2-D gridded data  
**grdcut** Cut a sub-region from a grid file  
**grdedit** Modify header information in a 2-D grid file  
**grdfft** Operate on grid files in the wavenumber (or frequency) domain  
**grdgradient** Compute directional gradient from grid files  
**grdhisteq** Histogram equalization for grid files  
**grdimage** Produce images from 2-D gridded data  
**grdinfo** Get information about grid files  
**grdlandmask** Create mask grid file from shoreline data base  
**grdmask** Reset nodes outside a clip path to a constant  
**grdmath** Mathematical operations on grid files  
**grdpaste** Paste together grid files along a common edge  
**grdproject** Project gridded data onto a new coordinate system  
**grdreformat** Converting between different grid file formats  
**grdsample** Resample a 2-D gridded data set onto a new grid  
**grdtrend** Fits polynomial trends to grid files  
**grdtrack** Sampling of 2-D data set along 1-D track  
**grdvector** Plot vector fields from grid files  
**grdview** 3-D perspective imaging of 2-D gridded data  
**grdvolume** Volume calculations from 2-D gridded data  
**greenspline** Interpolation using Green's functions for splines in 1-3 dimensions  
**makecpt** Make color palette tables  
**mapproject** Forward or inverse map projections of table data  
**minmax** Find extreme values in data tables  
**nearneighbor** Nearest-neighbor gridding scheme  
**project** Project data onto lines/great circles  
**ps2raster** Crop and convert *PostScript* files to raster images, EPS, and PDF  
**psbasemap** Create a basemap plot  
**psclip** Use polygon files to define clipping paths  
**pscoast** Plot coastlines and filled continents on maps  
**pscontour** Contour xyz-data by triangulation  
**pshistogram** Plot a histogram  
**psimage** Plot images (EPS or Sun raster files) on maps  
**pslegend** Plot legend on maps  
**psmask** Create overlay to mask out regions on maps  
**psrose** Plot sector or rose diagrams  
**psscale** Plot gray scale or color scale on maps  
**pstext** Plot text strings on maps  
**pswiggle** Draw time-series along track on maps  
**psxy** Plot symbols, polygons, and lines on maps  
**psxyz** Plot symbols, polygons, and lines in 3-D  
**sample1d** Resampling of 1-D table data sets  
**spectrum1d** Compute various spectral estimates from time-series  
**splitxyz** Split xyz-files into several segments  
**surface** A continuous curvature gridding algorithm  
**trend1d** Fits polynomial or Fourier trends to y = **f** (x) data  
**trend2d** Fits polynomial trends to z = f(x,y) data  
**triangulate** Perform optimal Delaunay triangulation and gridding  
**xyz2grd** Convert equidistant xyz data to a 2-D grid file

## See Also

Look up the individual man pages for more details and full syntax. Run **GMT** without options to list all GMT programs and to show all installation directories. Information is also available on the **GMT** home page gmt.soest.hawaii.edu

## References

Wessel, P., and W. H. F. Smith, 2013, The Generic Mapping Tools (GMT) version 4.5.9 Technical Reference & Cookbook, SOEST/NOAA.  
Wessel, P., and W. H. F. Smith, 1998, New, Improved Version of Generic Mapping Tools Released, EOS Trans., AGU, 79 (47), p. 579.  
Wessel, P., and W. H. F. Smith, 1995, New Version of the Generic Mapping Tools Released, EOS Trans., AGU, 76 (33), p. 329.  
Wessel, P., and W. H. F. Smith, 1995, New Version of the Generic Mapping Tools Released, [http://www.agu.org/eos_elec/95154e.html](http://www.agu.org/eos_elec/95154e.html), Copyright 1995 by the American Geophysical Union.  
Wessel, P., and W. H. F. Smith, 1991, Free Software Helps Map and Display Data, EOS Trans., AGU, 72 (41), p. 441.

## Referenced By

**[backtracker](https://linux.die.net/man/1/backtracker)** (1), **[binlegs](https://linux.die.net/man/1/binlegs)** (1), **[blockmean](https://linux.die.net/man/1/blockmean)** (1), **[blockmedian](https://linux.die.net/man/1/blockmedian)** (1), **[blockmode](https://linux.die.net/man/1/blockmode)** (1), **[dat2gmt](https://linux.die.net/man/1/dat2gmt)** (1), **[dimfilter](https://linux.die.net/man/1/dimfilter)** (1), **[filter1d](https://linux.die.net/man/1/filter1d)** (1), **[fitcircle](https://linux.die.net/man/1/fitcircle)** (1), **[gmt2bin](https://linux.die.net/man/1/gmt2bin)** (1), **[gmt2dat](https://linux.die.net/man/1/gmt2dat)** (1), **[gmt2kml](https://linux.die.net/man/1/gmt2kml)** (1), **[gmt2rgb](https://linux.die.net/man/1/gmt2rgb)** (1), **[gmt_shell_functions](https://linux.die.net/man/1/gmt_shell_functions)** (1), **[gmtconvert](https://linux.die.net/man/1/gmtconvert)** (1), **[gmtdefaults](https://linux.die.net/man/1/gmtdefaults)** (1), **[gmtdp](https://linux.die.net/man/1/gmtdp)** (1), **[gmtget](https://linux.die.net/man/1/gmtget)** (1), **[gmtinfo](https://linux.die.net/man/1/gmtinfo)** (1), **[gmtlegs](https://linux.die.net/man/1/gmtlegs)** (1), **[gmtlist](https://linux.die.net/man/1/gmtlist)** (1), **[gmtlogo](https://linux.die.net/man/1/gmtlogo)** (1), **[gmtmath](https://linux.die.net/man/1/gmtmath)** (1), **[gmtpath](https://linux.die.net/man/1/gmtpath)** (1), **[gmtselect](https://linux.die.net/man/1/gmtselect)** (1), **[gmtset](https://linux.die.net/man/1/gmtset)** (1), **[gmtstitch](https://linux.die.net/man/1/gmtstitch)** (1), **[gmttrack](https://linux.die.net/man/1/gmttrack)** (1), **[grd2cpt](https://linux.die.net/man/1/grd2cpt)** (1), **[grd2xyz](https://linux.die.net/man/1/grd2xyz)** (1), **[grdblend](https://linux.die.net/man/1/grdblend)** (1), **[grdclip](https://linux.die.net/man/1/grdclip)** (1), **[grdcontour](https://linux.die.net/man/1/grdcontour)** (1), **[grdcut](https://linux.die.net/man/1/grdcut)** (1), **[grdedit](https://linux.die.net/man/1/grdedit)** (1), **[grdfft](https://linux.die.net/man/1/grdfft)** (1), **[grdfilter](https://linux.die.net/man/1/grdfilter)** (1), **[grdgradient](https://linux.die.net/man/1/grdgradient)** (1), **[grdhisteq](https://linux.die.net/man/1/grdhisteq)** (1), **[grdimage](https://linux.die.net/man/1/grdimage)** (1), **[grdinfo](https://linux.die.net/man/1/grdinfo)** (1), **[grdlandmask](https://linux.die.net/man/1/grdlandmask)** (1), **[grdmask](https://linux.die.net/man/1/grdmask)** (1), **[grdmath](https://linux.die.net/man/1/grdmath)** (1), **[grdpaste](https://linux.die.net/man/1/grdpaste)** (1), **[grdproject](https://linux.die.net/man/1/grdproject)** (1), **[grdraster](https://linux.die.net/man/1/grdraster)** (1), **[grdreformat](https://linux.die.net/man/1/grdreformat)** (1), **[grdsample](https://linux.die.net/man/1/grdsample)** (1), **[grdspotter](https://linux.die.net/man/1/grdspotter)** (1), **[grdtrack](https://linux.die.net/man/1/grdtrack)** (1), **[grdtrend](https://linux.die.net/man/1/grdtrend)** (1), **[grdvector](https://linux.die.net/man/1/grdvector)** (1), **[grdview](https://linux.die.net/man/1/grdview)** (1), **[grdvolume](https://linux.die.net/man/1/grdvolume)** (1), **[greenspline](https://linux.die.net/man/1/greenspline)** (1), **[gshhg](https://linux.die.net/man/1/gshhg)** (1), **[gshhg_dp](https://linux.die.net/man/1/gshhg_dp)** (1), **[gshhgtograss](https://linux.die.net/man/1/gshhgtograss)** (1), **[gshhs](https://linux.die.net/man/1/gshhs)** (1), **[gshhs_dp](https://linux.die.net/man/1/gshhs_dp)** (1), **[gshhstograss](https://linux.die.net/man/1/gshhstograss)** (1), **[hotspotter](https://linux.die.net/man/1/hotspotter)** (1), **[img2google](https://linux.die.net/man/1/img2google)** (1), **[img2grd](https://linux.die.net/man/1/img2grd)** (1), **[img2mercgrd](https://linux.die.net/man/1/img2mercgrd)** (1), **[isogmt](https://linux.die.net/man/1/isogmt)** (1), **[kml2gmt](https://linux.die.net/man/1/kml2gmt)** (1), **[makecpt](https://linux.die.net/man/1/makecpt)** (1), **[makepattern](https://linux.die.net/man/1/makepattern)** (1), **[mapproject](https://linux.die.net/man/1/mapproject)** (1), **[mgd77magref](https://linux.die.net/man/1/mgd77magref)** (1), **[mgd77path](https://linux.die.net/man/1/mgd77path)** (1), **[mgd77togmt](https://linux.die.net/man/1/mgd77togmt)** (1), **[minmax](https://linux.die.net/man/1/minmax)** (1), **[nc2xy](https://linux.die.net/man/1/nc2xy)** (1), **[nearneighbor](https://linux.die.net/man/1/nearneighbor)** (1), **[originator](https://linux.die.net/man/1/originator)** (1), **[project](https://linux.die.net/man/1/project)** (1), **[ps2raster](https://linux.die.net/man/1/ps2raster)** (1), **[psbasemap](https://linux.die.net/man/1/psbasemap)** (1), **[psbbox](https://linux.die.net/man/1/psbbox)** (1), **[psclip](https://linux.die.net/man/1/psclip)** (1), **[pscoast](https://linux.die.net/man/1/pscoast)** (1), **[pscontour](https://linux.die.net/man/1/pscontour)** (1), **[pscoupe](https://linux.die.net/man/1/pscoupe)** (1), **[pshistogram](https://linux.die.net/man/1/pshistogram)** (1), **[psimage](https://linux.die.net/man/1/psimage)** (1), **[pslegend](https://linux.die.net/man/1/pslegend)** (1), **[psmask](https://linux.die.net/man/1/psmask)** (1), **[psmeca](https://linux.die.net/man/1/psmeca)** (1), **[psmegaplot](https://linux.die.net/man/1/psmegaplot)** (1), **[pspolar](https://linux.die.net/man/1/pspolar)** (1), **[psrose](https://linux.die.net/man/1/psrose)** (1), **[psscale](https://linux.die.net/man/1/psscale)** (1), **[pssegy](https://linux.die.net/man/1/pssegy)** (1), **[pssegyz](https://linux.die.net/man/1/pssegyz)** (1), **[pstext](https://linux.die.net/man/1/pstext)** (1), **[psvelo](https://linux.die.net/man/1/psvelo)** (1), **[pswiggle](https://linux.die.net/man/1/pswiggle)** (1), **[psxy](https://linux.die.net/man/1/psxy)** (1), **[psxyz](https://linux.die.net/man/1/psxyz)** (1), **[sample1d](https://linux.die.net/man/1/sample1d)** (1), **[segy2grd](https://linux.die.net/man/1/segy2grd)** (1), **[spectrum1d](https://linux.die.net/man/1/spectrum1d)** (1), **[sphdistance](https://linux.die.net/man/1/sphdistance)** (1), **[sphinterpolate](https://linux.die.net/man/1/sphinterpolate)** (1), **[sphtriangulate](https://linux.die.net/man/1/sphtriangulate)** (1), **[splitxyz](https://linux.die.net/man/1/splitxyz)** (1), **[surface](https://linux.die.net/man/1/surface)** (1), **[trend1d](https://linux.die.net/man/1/trend1d)** (1), **[trend2d](https://linux.die.net/man/1/trend2d)** (1), **[triangulate](https://linux.die.net/man/1/triangulate)** (1), **[x2sys_cross](https://linux.die.net/man/1/x2sys_cross)** (1), **[x2sys_datalist](https://linux.die.net/man/1/x2sys_datalist)** (1), **[x_edit](https://linux.die.net/man/1/x_edit)** (1), **[x_init](https://linux.die.net/man/1/x_init)** (1), **[x_list](https://linux.die.net/man/1/x_list)** (1), **[x_over](https://linux.die.net/man/1/x_over)** (1), **[x_remove](https://linux.die.net/man/1/x_remove)** (1), **[x_report](https://linux.die.net/man/1/x_report)** (1), **[x_setup](https://linux.die.net/man/1/x_setup)** (1), **[x_solve_dc_drift](https://linux.die.net/man/1/x_solve_dc_drift)** (1), **[x_system](https://linux.die.net/man/1/x_system)** (1), **[x_update](https://linux.die.net/man/1/x_update)** (1), **[xyz2grd](https://linux.die.net/man/1/xyz2grd)** (1)