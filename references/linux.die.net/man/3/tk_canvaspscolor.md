---
title: tk_canvaspscolor(3) - Linux man page
source: "https://linux.die.net/man/3/tk_canvaspscolor"
---

# tk_canvaspscolor(3) - Linux man page

## Name

Tk_CanvasPsY, Tk_CanvasPsBitmap, Tk_CanvasPsColor, Tk_CanvasPsFont, Tk_CanvasPsPath, Tk_CanvasPsStipple - utility procedures for generating Postscript for canvases

## Synopsis

```
#include <tk.h>

 double
 Tk_CanvasPsY ( canvas, canvasY )

int
 Tk_CanvasPsBitmap ( interp, canvas, bitmap, x, y, width, height )

int
 Tk_CanvasPsColor ( interp, canvas, colorPtr )

int
 Tk_CanvasPsFont ( interp, canvas, tkFont )

 Tk_CanvasPsPath ( interp, canvas, coordPtr, numPoints )

int
 Tk_CanvasPsStipple ( interp, canvas, bitmap )
```

## Arguments

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWs4OOGIJYOtc3uTw3hsXlv9g9ZHoLyf94ODq3CnyQtiCNuWAijtDXvvypeqKBYVtFeLUaoAjbg4u9kTI81hro1aKBenFgG41iqZ4t4uh9XHtMqPgrznTmCfvpYOSYTicW52aXWFVCLTaKhc_IaG6ipTC86ar2TbJNA-rk-ejjJVK6zUiB4ED87BbnjwDvQdd9oLSAJ-rUowo42kRu34gk4ItPOrnguq6q942MSqXFgwWqnNRWLCmHAFESKb7DKfeReoq9wSdncIhJfjxM2n_-vYag5sGL85ygovhWeosdqx_jKI6aPzI0yPT56bH0oEqgKfy6ErIR-H7cz4gxjmUwLwOnJr0pGI5Uz_vyj9B0nkEOMmvCCXgtTbazq8c0NvJVXlwMHdkQJbpbiZ4EJulsn_cE6IoYLd7rUWGn9xIhX3KvVeESflTdNFhBZwSYaBckKRiYTFZSdAJSbk7F3P149U9kmEdGYAIz8aDHAE71E8QJkS4jZHTNSxRbFC9mHSIG0sZhh8uH2rJLfRmUZmvDafc18xMfmnqtzSRd2fF2womzYtJKDFuxeRQpFXuciO5gvH2OipZCi-Dr7DBZiSXqnovPhuMcrb8jkvjMmkEbS7HYRdZ2NMKd2Ewel_pT2BZOO4dmejGZSLvqrQPoPYT9YWWCJ3kqgk9-QZkTQk8v73J8VKW-m1o2XYxex8_5D4JkCq0EIzR8j9viRQB9kSgmREU_aTackL7IyPpp4wjT7DB9-Vwh7__dTB4JzmsxPfSN8RxmlC-FoLT7J_Y_Mtp0um499I4arjElc1b5eNsZEbDJDqPbDp6Z18Y2liKxlooBzBiBFqB6CukVt-KQ7Yhy7PlIauUJ2Y6i2JKfeypJ5Ki86gt-btXDDMzZY0vqBbKlCbkTmTB7sYqE2jWRWFP_Qidbr6NhNg7K9NgX06pOgJF4_HTGU_pvwCeIC1Zqa1TIzUj_bETWqEwFEmNWtBeZgI6khGW6wM3o5yIzZT9SEZr-aDMH8TDnDxl8KoWCJD0mbfbQI8rvIgj5mgj3r0H1Dso0B47_MXVVAfnrMIt4o0Oa8GR5k9bcPX24ZBjp6RPdyWvCSfEsP8cdsD_LRBBhG8UIQCo3_gJyRBBGaV8Id7henX6ET-zBo86pHk5hr4uUDGtRpreS_HRQ6GK43GLC959d9rfMfmzRFy8iVx5Th8oCqAdSkH9y3gDioLOL6k9vu6PkNBuYzO-JTTQFvHPN7Hh3bd1tTwHaxIs_8Zol1Hvti4_DrkkVm3WArqqHNJ9-JplWxYd4S-TzpOZS6lHoVj_kBTlY7Y8vTajG5Iyra0B1t-lvYr_nSfCkKXPj_67QafYG6I8sqTj9vipL9m63hLXJqV9jjIS8jd8Tl8xDNfQaElGJ1RSN9a_BCVs1qXXna7mIA9oR5_HmRCTCDsSe96jZfi_iUsCWCeDeImgW_W2hBWLK6bkkboqKmcf__r3vczoJepIH96dNspjKHhHfRJK6OkNSZ6bgVleO83lKQLbH-3DExQFIVTShBYldK_zIZNLzA6CDKybVy5cVOUutpEvNSiEuLKPB9oLH8G-7HpYd-UsUuf2XJncDE6uBRGI-tPokVPRre1ukovyVIDZi8bS-veVhAKRutUyXa5zOjpl9GSjlXKgPxAr6jw9ThDwProIQKEtFW5tixXEp7hJPSvv41RTdVk3wwn0bxpTsym8Vt50-qRMJMmxIhEA_ZIAdxykiOtjBxU2K08VSG1pIAXONW__Sdd2vYq6FSIOOCt-cymBUF9rAcnqKzBm5x9-2FW0wtVY-9wNhQ5DWeMhKs5UJ1LYxr5TY4gzJFQAJExMGEE-BEiITjzo6F7h29Ad0eNIHAJo4NfxkL2Wttrjb9TtuUpcTp5UnLcEbMT41Qytv45R9ckQQ9_9e1QL8fl3vCt3XEJJhvKvFUh9NPXCl5WquXuC-iWm7WeYtSJEH2jNeS5xBo8FamdOgQm1hHGNoPKVfqDp8LbgtovVGYzXPaa-yUhp7YsWQt6NSIPlGzcww4nci07aH4aTsbp0fFKFHvjqV9n4r9zs418j5JxEATbSzSifNSx9ZO23G8cbp6AuKH2qDEH950JTATYbDBbSrXzQXFhRB9hU9_41Dyl0J7zoJ8EFiz2sb6LcYy2z6gmNr8LfNHUc5ndwjV924cKMzvdbV0TjjLtYKSAcgBmZeT8QOVrQV4RWiPHnsy3yIKRWJ9IrcaJIQzOfRd7etNmuVAUufmWpufe_WDWe4F96ypR0jNkw7TIrGki-7aHRR6QpA1AasUvNGr5ODQckvlKRGmSFBl_cil4GN3NYQr0_gNKBez4gIA2zrMIBCZ7gA0cBQgfwrVhSCcNLd2kOVYsbbyFMbg7jyoDYMexJD2UXwKU8bB9LbP7ITBkhmEIn29_AsO4oMJWK6MFoZf5tkkmzU1WaEvGZbtWY1rT8zMMnTAngIF4SKgNIA4dJRMFxMKtLUk-NXUVpaOibLWhpHjiNhVbjPupsZv-f2Yb7K9bqlqvfr-hBDb23M8Xg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR9v6EIyqzfTia2S7xRbCqqieeQFplhSinCi0dUefso02vsBipx56IqRmDoI6vIYSS2wgcY3P5jsw-3N0UadeJ-IC8D9w)

Tk_Canvas *canvas* (in)

A token that identifies a canvas widget for which Postscript is being generated.

double *canvasY* (in)

Y-coordinate in the space of the canvas.

Tcl_Interp **interp* (in/out)

A Tcl interpreter; Postscript is appended to its result, or the result may be replaced with an error message.

Pixmap *bitmap* (in)

Bitmap to use for generating Postscript.

int *x* (in)

X-coordinate within *bitmap* of left edge of region to output.

int *y* (in)

Y-coordinate within *bitmap* of top edge of region to output.

int *width* (in)

Width of region of bitmap to output, in pixels.

int *height* (in)

Height of region of bitmap to output, in pixels.

XColor **colorPtr* (in)

Information about color value to set in Postscript.

Tk_Font *tkFont* (in)

Font for which Postscript is to be generated.

double **coordPtr* (in)

Pointer to an array of coordinates for one or more points specified in canvas coordinates. The order of values in *coordPtr* is x1, y1, x2, y2, x3, y3, and so on.

int *numPoints* (in)

Number of points at *coordPtr* .

_________________________________________________________________

## Description

These procedures are called by canvas type managers to carry out common functions related to generating Postscript. Most of the procedures take a *canvas* argument, which refers to a canvas widget for which Postscript is being generated.

**Tk_CanvasPsY** takes as argument a y-coordinate in the space of a canvas and returns the value that should be used for that point in the Postscript currently being generated for *canvas* . Y coordinates require transformation because Postscript uses an origin at the lower-left corner whereas X uses an origin at the upper-left corner. Canvas x coordinates can be used directly in Postscript without transformation.

**Tk_CanvasPsBitmap** generates Postscript to describe a region of a bitmap. The Postscript is generated in proper image data format for Postscript, i.e., as data between angle brackets, one bit per pixel. The Postscript is appended to *interp->result* and **TCL_OK** is returned unless an error occurs, in which case **TCL_ERROR** is returned and *interp->result* is overwritten with an error message.

**Tk_CanvasPsColor** generates Postscript to set the current color to correspond to its *colorPtr* argument, taking into account any color map specified in the **postscript** command. It appends the Postscript to *interp->result* and returns **TCL_OK** unless an error occurs, in which case **TCL_ERROR** is returned and *interp->result* is overwritten with an error message.

**Tk_CanvasPsFont** generates Postscript that sets the current font to match *tkFont* as closely as possible. **Tk_CanvasPsFont** takes into account any font map specified in the **postscript** command, and it does the best it can at mapping X fonts to Postscript fonts. It appends the Postscript to *interp->result* and returns **TCL_OK** unless an error occurs, in which case **TCL_ERROR** is returned and *interp->result* is overwritten with an error message.

**Tk_CanvasPsPath** generates Postscript to set the current path to the set of points given by *coordPtr* and *numPoints* . It appends the resulting Postscript to *interp->result* .

**Tk_CanvasPsStipple** generates Postscript that will fill the current path in stippled fashion. It uses *bitmap* as the stipple pattern and the current Postscript color; ones in the stipple bitmap are drawn in the current color, and zeroes are not drawn at all. The Postscript is appended to *interp->result* and **TCL_OK** is returned, unless an error occurs, in which case **TCL_ERROR** is returned and *interp->result* is overwritten with an error message.

## Keywords

bitmap, canvas, color, font, path, Postscript, stipple

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWzyFD19wdK3tjGdkHvwXjBOk8Uks9urC6agMXEovmO-2Ebu_PHi3trsbzPZtBXIH5QUifc3puhCLM0j_5mjC2ljhvV2uqJdeU0amrBInI-HFqbV3TZZnQdgQwTk7eIMdG6yYjKW43gmnNeAZk6F8G7UDSzxqgUClfglqlbTGyt4FzkyeTjPkuPXXa5OaAeiAUVRar015ODj4rd0XDjNt_P6ZwYSTnMmNgJ3o1IDPlz77-GAgnbFLssuwcp_rwEQjrrFMbIXGMqB_2mRWu_fggz66daqtgBxuiTfJpkSxrf2g4uNUaryN1jMoG8VK-ffL0yrAwQdj3CqHU71MeVcQe11WMFPveRrne5t08_4LHMh2W2MysC_t3fFSZLprfpGYD5hK50J26cWbvsQXCM1hOE5sRaY7329YYHkd7f7aO6AU6CMbCnFuBVTuC046LWmxVJrG4xzSS_RnhjV8lRYw-GokiTF3Hk1UIfQ6mk8m49TCi9n7CV52NZ6hjuPtfkFlvUuhpIeDXg1g9sxONTE4CL4dGrtCjs_MeU92--CA2jBpVe6ytAfp8WyTzQGikIdXC_-lOMjmUQED2INPlbE5cyu4e4-dt8rmY02P0D747BiPmoic-7PojCFFpMOw9D33zvf9vyP6CWKlhEFZJslFh2aqY0pMsNWRubqkXq_rpMMlWW9gAQ2-CqUGRCyAR7p8E5-sUsxcMvv9IwcJPIWCoR8jTUWLJtKHKOq1GE1MoDMTtJHgvNMfCsyXpWgFtwYZb1ewz80fBODUYI5RwXvFZR1B5Mg0whXZXNANO3QxnRYkBMMv5jQ8v6Gl10v2wMJhrol5nAb7sfczv1GTsvCaxyfKSsZbHNhcK5YT-_vX8YZnChMlzocQX8XmAd5crvf56G9QqY5L1dV4Jq1U7n3RAS__y2OE86ZbhKYA9yAX9vpOpKKva2ATV9EQhhIdAXM6SStJ1-a6_fsv4h7NOCEM7M2GaLh25_cLZEWKvey_TH77iFGJ4-L2J7i4pBHtTL8sxf_jtLA07B2FiGfdWBehllifV56xrtlsV8S5JXFXzhygATWyssak-IpConbQz4IbRcV_P7fL1654Tx42fFS8hQG9aq-2dgb0UoRE9fc5mYvW8S3MOSqiA8rvt2rRDFCYgXQT7Xdr1Auviz8Axbo5BFZC4ls_pRjk6xlNKdXDXf_W4tp2SYtzfRpGmLpKKOAdWp07lKt9JnnsgUzKlJc0GPEMUpj5S2aTwsB-B8KqaE5z-Ef0pLslU2FeoprYaZvST82yQhBuTMN8KUcSX5jNa3C9wX_kVbwESc2UjoVHvfa9IOh-HMP9DCYuap52VSj-52vnghtx_U56DSbS7c4teySX1H_fK4nzP-JlPDd3kd_8hADC_97o1pd-CJ4YyST4v8-h7A8Ysrc1j3K0ML2q9Gis654vPgbiI-NfnONP-a9yXssEwgOjEeEATQNEG9ROr1STU-xkUGgjSGmWquiqyiz1MlDMgHv1boYfN3rpjBry16LnQqJSFb8v0ciGPxpsSWC-3ihM-eQzU6524RCaA7nD1583A3W93swQHCSldHlQtIMRQ6cUOP3yTx5S_aUO84oMZl6uBZyj_ROLTOKINnaelKHqrlqeToRU1FyxPMQNitknSdCW9o0TFCtgYVu3EyOU6qoYI1H_7OE0AnuVKhLFF8DLztaEVXiNKhfaXHUWK9AFZl0b_7PtcWQ19zOrTkUI29bNqEWYN5Zhy9SAxAZQzelAHD6T-esfxOl9AVpp9FHgyFoa2VKqxoTU8qKL0m_k86ZWiImDLlLIrwjpyxHgvkd6-XkEFcCvT6scuFgGxFaIQ6GIgO_X9hd-BTl0_q_cPlnufQK9RgqCu3JRa5o_auW4LARmvLjVicOAclRD5FHcTMNon8eAacfw6LFlflOu8QueR21Z0gApZSypJzweiJRWAHJaWPVcCryF_sYdI3kvSCQozFP2ByJ9YF-_d14sxfcVZuZINjgRQJzFniukf5hgCkH-lZlYvgt2iQbNMjuyVMblPBqq2wloSKrCE5z4JCYWKRKn7lFfl9E2pGNlYC3MMeX_nEk77ljs932GzSZL3pZ0REC8i5IaigU-T_2V_6EJkOZ-YodPN0VM3gj1ZxC46b5akQgZLTl1Z6YUeJLHY0q1mzmYsEC8JM3YoZ8LqB3Z2qqmEuiea68UrRRcCyWbH8ut_N4RQwIQfBF4RBgNBaq1hWjX45BcWNE7daKonh8hu73hiEFq_cOwJvdKmwpsyx0CJzM3sn8F1dGt2dg55-9NRl92bj_nqE8aomyIkJTa9cm9THNDWV3ESsC4fYfZGNLxcTAJVDG-vPx8jodBbzVZNHJ5EWFDYB0QZaC4lxKtaWDH3v7EdjLG4BlUF7EinEYQz22nYuVmueWPy0mVSrF9FvZ_bWu5J1b_Wgxv7Usm3vtSiM7zod2f0wHGC7cDoDmdaqCBWv16n16KZDGhFdTX_NZg1DzoFpKYKGCRIP8EeuCFVNexCgaXe__HfSKJzzDcDb9yKL4BTU&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT0lbQUSlIZaQIXCkEgkbO9lJsSQnjAjoXvaGHK5yR7sfWuz-28oyv9i_GnCsHFZ99h-4uC-WuKEOBHje_PcGaGM_FQzw)