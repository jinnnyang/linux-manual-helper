---
title: "ncl_curvpi(3): integrate periodic spline curve - Linux man page"
source: "https://linux.die.net/man/3/ncl_curvpi"
---

# ncl_curvpi(3) - Linux man page

## Name

CURVPI - integrate a periodic spline curve

## Synopsis

FUNCTION CURVPI (XL, XU, N, X, Y, P, YP, SIGMA)

This function calculates an integral between two specified limits. CURVP1 must be called prior to calling CURVPI, and the values thus obtained used as input to CURVPI. The value of the integral is returned.

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVSRljpeAeP4jFVeuuARzp07xxD7zGI6zIhBxDOqoSLe5a7W7a1jm5rIuE4M4oza21B3SoDXoc3x4KADU78svWcTYOMNXkwTP9olt1kDC5-wB_GZiWJ_mR1XdhLtKm2tBYKFNCBaIUYXMYoNROWijm7i-1J3upRJd3O1Tih_60HIFwVUwVyzIHvDeOCO6HwRx1scg-rdTPnkZFPK4i7ACYnmZfRMLU5HvtgAV-K4g7tOaf7-Dha6OxxBFcglpt7h_Edd7LhrLPD_zsA48rYKL2D5sP3llUE0QbCsiJ0ktI6k3CHcjAEBjrwpBpjiAbYRadotYOX6ZJmWAn_mFJbC1C1-tLjB-ZB-fko_QzTZzJmkxFDIPxhVBkK9fKEzg9s9FfgzX1NSw7knGtbWd_FgCGyTAirfpA8fdj-e95b4ltEBTwZfKtv2eODsF-TvqFz32w4sz3s4xGQE0pq55QRjmWHz2YNoOQzTUMuzmpjOQgF3M9ihFbKecvF9R4aUughhehCcnp3vRL68Z8RIL2yPzCgpPAUBr1warZQS8uAH5Pn9RZxKhbVeWagw4nwtosMcJS7CDveP5AQCCwTrRMlPxyXXyzCxXeXIxzYFEIhaCAIWeFlYZrIayI7wHBVK3Q7qtbZAfTSVWZuvMcG8gax5-kcU7vdbN9q_r4Rmy1zSBFAWlMIqCudySmy-M_bdsPaZisQQhQz2ggupM2UVOzp8gsmsmctSxLuEONMMdPMOEEblG5i7tZmsoGbLacK9a5Nblai_t8c3wLNHtqQb1Kjnim6dNnkliy7xgfnfUDdOsrcecSgNBZGx1fzV4aJYHdcO658rchcLjwCxQK4K32k4MZWErcnvIM2VCf5DrHRPJYpY8NU9MCGEEgrXxr0ejkPYGIWErB_l1meJTO_6dD8aqm0iIyQKkBdBPcxeI5s6OGpmNGUox4Swqh6rgPZ6gYEp3evPRAKdJ8as2oq18lTfWKdq_HFieEvphB5K0X0uYCNuLUK13QDv3zWZMeTxS1jN2EO4hXJWjK_ivhu80RSgp2IOEtituHSuNxbXpaJ5OBjgUtsMnzjJjkk7cT298dUaTbdvM26r20w_df2s4yIM2-tQwJm6K-LymddrvR-ipMhUXHzKl-1OokqnF3n9PUDe7KZYCzK7c1MgbXKLU_XNWkW-pyHkQoam4Jv9ggst7zNGLJbOVhNY9ZLgN4bHqz4ai5skFwADAUYj-O4BcQymrsXMiif_iYl97Lph_eE8yiEG8WTGEbugLgMbejXyEQZNx-C4317_pEz05EjDKbvT16ZSgY0WnJMPZjzqSJAcmzBSyH12F5ClcDHzEPKHPTfzLiOxN_sCvjZP3_koeoVja52lOadMqeOvVixnv2C-JA679pPRK3caZo0qf8k4pV0YaPBdt1hu_P3s2EfWHCxzCQ4fgko3VIyvGQRIwwxLevmTGznUhNbAzXSrynNFztiyh_DwfUCjX5I-SwLOzyIqLqsjjWN7SKKFSYP6DuVoFrFGvlHfggRdizwZ7hSEz2R3Y3WaVq_UyBUvuBnD81KpTRI_WHaECqwvU4w_qm-aZhZ6isMpIfO2SDEJ1lKGn4BMD5CT6MGezsVQ0m3ISGMrjeiI75K2F5_pJxLuZuTDd3FOmgLWIzyUQij6MuVR112m4vsdZQZ3UJyUKb8mEwCgeQEtvCW-1G4cAGJJnMVXYNT5nHYbP6dHSHAdT4bAD-1HVI4YuOUh6-2UHfKDuVHpUYl3UNgB9CxKVamcPA9BOFsPrblGDM89jg_0AQnLE5B1yH0NZyjVjQq-rgM3bfly4uOSRUvpCyWylcI84rGXe_Yxh-dh1v_fTkDZaLRCtYw19dj5rZ1VpPtUF3h9yCdNfj1OYK3Y2wa5jreJy8AwOPqrzVoPh1tgh7J5AsX0fMaAq8GT38dQitN3Cj9-Mn3NWHmf6HvZ3AfRRRPTlWJFnGMGMw7-D5ffY2pS55myiVAZp7rL92bl9Lac-C_4-J8xZLawBNaz2S4p2JsRW79HwoEa6KX7N79W7yCxZbweW1jSuN1qLv_S1oi_usuQ687qffgZ7ZhETo3botFg9qF6MyJakDCpMlmvWuBuvQ9eF-SRMszBR8nmLSWGuyCHk5aYxJhJ1gwZHd2tNe7QUCV7G2WYXcJSLc5isjPPxsplJBIDqqHlCBlzu3rrq4gaslFfei3KfVNzVku6UeQuxKJoIlEhHSVuz1WedkLqZMvDVguky4FPBb7V-QDpnx_jThWcW4hHCluRA_-VsZW22NGGxTd93XtBTDZlrPgeGKnaJvPY35bKquuKYbLpnC-uP4XsV-WzieHMk_CUcD5KQkU3oK20aF11lwIMwjMYtpBPQWnYl6Xq2D_YHVstN6ySWySCjTlM7-nnUaNsyjG-XEto-dhE80A7qkDy4JiHOeEXssGfBM-dcM_6NCUbvWNcOBWO7VR4twQiN7OzpoxyJY8CMLD5eZ2ES_us80NrT7qTf9J8xdtcaXml5KASVuwhqACa34mRw&opi=122715837)Learn moreReplayLearn more

XL
: (real, input) The lower limit of the integration.

XR
: (real, input) The upper limit of the integration.

N
: (real, input) The number of input data values. (N > 1)

X
: (real, input) An array containing the abscissae for the input function.

Y
: (real, input) An array containing the functional values of the input function -- **Y** (K) is the (real, input) functional value at **X** (K) for K=1,N.

P
: (real, input) The period of the function.

YP
: (real, input) Contains values for the second derivative (as calculated by CURV1).

SIGMA
: (real, input) Tension factor. Values near zero result in a cubic spline; large values (e.g. 50) result in nearly a polygonal line. A typical value is 1.

## Return Value

CURVPI returns the integral of the interpolated curve between the specified limits.

## Access

To use CURVPI, load the NCAR Graphics library ngmath.

## See Also

curv1, fitgrid_params.

Complete documentation for Fitgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.