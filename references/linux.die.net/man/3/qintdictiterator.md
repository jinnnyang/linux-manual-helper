---
title: qintdictiterator(3) - Linux man page
source: "https://linux.die.net/man/3/qintdictiterator"
---

# qintdictiterator(3) - Linux man page

## Name

QIntDictIterator - Iterator for QIntDict collections

## Synopsis

#include <qintdict.h>

**Public Members**

**QIntDictIterator** ( const QIntDict<type> & dict )
**~QIntDictIterator** ()
**uint count** () const
**bool isEmpty** () const
**type * toFirst** ()
**operator type *** () const
**type * current** () const
**long currentKey** () const
**type * operator()** ()
**type * operator++** ()
**type * operator+=** ( uint jump )

## Description

The QIntDictIterator class provides an iterator for QIntDict collections.

QIntDictIterator is implemented as a template class. Define a template instance QIntDictIterator<X> to create a dictionary iterator that operates on QIntDict<X> (dictionary of X*).

Example:

```
QIntDict<QLineEdit> fields;
for ( int i = 0; i < 3; i++ )
    fields.insert( i, new QLineEdit( this ) );
fields[0]->setText( "Homer" );
fields[1]->setText( "Simpson" );
fields[2]->setText( "45" );
QIntDictIterator<QLineEdit> it( fields );
for ( ; it.current(); ++it )
    cout << it.currentKey() << ": " << it.current()->text() << endl;
// Output (random order):
//  0: Homer
//  1: Simpson
//  2: 45
```

Note that the traversal order is arbitrary; you are not guaranteed the order shown above.

Multiple iterators may independently traverse the same dictionary. A QIntDict knows about all the iterators that are operating on the dictionary. When an item is removed from the dictionary, QIntDict updates all iterators that refer the removed item to point to the next item in the traversal order.

See also QIntDict, Collection Classes, and Non-GUI Classes.

## Member Function Documentation

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV1H-HTPX75idO0pbMj55Zr5OTGZLRpc-xEFy_u-hm89SOaEyjwYR6UOkrEIOEYy-37Eaok9vr-dS9RW-Wjwf4aeVz6F90EIWFXFYP8xLCv1_3gBOobLOQvVGQsyuAxOmEGcqaqXXfW4E67DFgh7oe-vHN5lOmoKobCvk0eXEVck2oaUWgjW60pfhD8uwpKmD1C6saqk92VugT-0SaytE2Ne39sUAgYXhWtWqS5b5EZXeym-psaVatOO8yVHlKMEXfRMJnuOQnzTIa1ALFvf1FjmplQoJu5sIgOSym7Xh9DGG3CypT_u2KBdgnrEk65TTPkL9lgMZWNlIpVwlUsWhj7Tv5NQDCrmd8CnPQgnV-DswhgVz7KzbNJFEdZe1ChQkywuZgW0PnGo_H3ezr00Rtk0nfx1iCR4zETmpPbQSd6Q2PJWyElhWFH-yrNNzixZHQ9nJ5WlktoUm-H_ceMVVmmyiAGHPoI6d5ipfIbERUW2nGcNCtmjjs3sIB6W3awadaL9CBl_Tc57O1cBFfRSkk4bVYpOHHfxT1lS9uojP64iGGhrSa9lmkEu-Wrc7rnl_0qYcvExgrMIqecXgL3SwpLGUCYwYP7DEnKpsPcGP_DSmnTP-ZccIkDVwJ2yCByz_GaNL7DDixOMHFstPF07gJPgdqaXtek87xxCGmCVqM2nCTe98DOP1pn6rYbg1XDGev4KOHQ3DJTnXNR71vyOj2H_di5TMYm9OXjf_edR2wlXIEo5_pybJ9tsb4-2OclnhBWKeUUlb6Ch4J7X7R-AaEbV74gGvOKX3ydRLYL7Bkn5ZTHRB9u_Tz4ZK80LTZq_CQQ0Kt7XxAkJRexmRKi6vLrZUQi9QbYUdZMTl8ALMjx4Cj0voqKzXuWCVIru5ZWxaE7iDFLJdysIjUFQf8Te-Z1k6jXymu4W3dLEbZBbyVdATGXyNCz8-rV9Hfo3ps4sHJgn0lhjLkGVl5N6ynXVpNdVLyvZTrEYmS0y7f7sw3w9cTMNMVTOlchshGn177n0T0O3rCXP7zmSC5W2KpO1-IofVGH5pwuNPjQL3eokmcoq9igeTCdSuiMxBNdb_hRqU9Hk_ixe-wRG2LUtUWpCr9j6wPcqgyfk4w-UBUI9SSHbWdnbmu7ZhOqvNjcjemQk6BKXGpmpAPzzOESTEM43FJmt5E9JkVmOquqiJ94uaVqf7dPuXBLmwP0_Ai6NPtH1kcvg83_PLVlHIZMZGFHghTraTELPEEvsGdE5zwoJlb9AY45XJaeZoWic-7dpbUNKZoAgemLnEnAC4pxVdgBqA3FIz4sexd5hHEsC5Sh5PxTqj9J6Mlg7n4WYVRkIPnQyYi-llKq4_dt1LARuuo16IcLoJFuolM1e3U4uqGsekJom54qHdtQBp4A8TyXvoOPjUviJ8K4gjbFz99bIAaDmIMkz8yPE8yqt2YI565PPcuQ9syrzp-uxZ9qjk-g4QcoM5Hoc75dCp6n4Kd2pZms5UW4OSk_MsSddlqA8aG2wkgaWY9Ca_xB_gjr3jryy9-gMrMS32U53JTn8yuwqzWIntnm_lu_ndUvpehvIbaZlmQq4k9cQFLudKuD4dSDDv3xD_VR3Iyx2IroRiR-JfAhJlAlmuvRcLDyFW2FIJHYsTKKLJh1H_kpn8ju_9hxlKq8UZFjooV0EAJ6k9_LIAJo-CbMrmEykiGZz_tnKqx71Ial8t52sazNMWO0UCRwql6i4BA_oFDsOuJ8pOSgrB4FgN5KbDJT5MHxai-EmTuZ_CQcIMpA6SqpLFAnLjBWvAmuwbpSxDQap9QhPK9ewFqFyrrOOQvPM7IVOOI_3YbY_Bvz9anmS7ypLv5vLGAXrZ7qkhRk8Zq0TYBKUIDMJog7VqvYwSR7XLkyebSKzT36BnqxDRZxfmFJ_x84O1rocsQ4TBsLlfBS6ZXCPxpVv5sL-J5t39_i1u5jnbhujYvJf9p781uYi3CfqiKGXpCo3BB4Lf9uJ6xaJU5aAIxUdhxzOVQyEoA2_tNynL5qUXBLDTm9HAxqemAH8RIOSSxIahXPQDcQyMC9kvJPLa-RG4_ibYozOfp6eQRDC4aFB7RXdbPfbvqnnt5FxPMcoo-nQ0QjVxiTEHiHdFxHti4awWB_PuVP6c1k4wi3LhH4ZIZpWBsgdaPJegDELT_eX8TE5-2PTWtkjxa6CuFIz3FtK6Y1oCuUcwL1eU2dbTVPYJLt_FkKtXNOpuqntjxDMdg14PQFAAf2xXKj1uAbQG-HM_WbBhRiQf3DlLAcG-B7wTnBDlnmQnOCaxA1DCui7U4EIuMtCNuwZT6G8QFFtPL_9JovpoNvJ9F3XA_NLZcVdyjFbN7AeZ0TsvdmfG68wtm7u8eS6vHC0ZKfHEjCLXEgHbbrooXWjJK9XbLAbOs6B47TcN71t9a3beYDHkmI1fdS35tJ1g74a7OBpFSPdDc8L-snFQlO16AYbNv1g1X4cqrxgzjsor7KGyu2dq8S0i7vH_oztGPH5hPXvKaoND0aJtuv78wx&opi=122715837)Learn moreReplayLearn more

## QIntDictIterator::QIntDictIterator ( const QIntDict<type> & dict )

Constructs an iterator for *dict* . The current iterator item is set to point to the 'first' item in the *dict* . The first item refers to the first item in the dictionary's arbitrary internal ordering.

## QIntDictIterator::~QIntDictIterator ()

Destroys the iterator.

## uint QIntDictIterator::count () const

Returns the number of items in the dictionary this iterator operates over.

See also isEmpty().

## type * QIntDictIterator::current () const

Returns a pointer to the current iterator item.

## long QIntDictIterator::currentKey () const

Returns the key for the current iterator item.

## bool QIntDictIterator::isEmpty () const

Returns TRUE if the dictionary is empty; otherwise eturns FALSE.

See also count().

## QIntDictIterator::operator type * () const

Cast operator. Returns a pointer to the current iterator item. Same as current().

## type * QIntDictIterator::operator() ()

Makes the succeeding item current and returns the original current item.

If the current iterator item was the last item in the dictionary or if it was 0, 0 is returned.

## type * QIntDictIterator::operator++ ()

Prefix ++ makes the succeeding item current and returns the new current item.

If the current iterator item was the last item in the dictionary or if it was 0, 0 is returned.

## type * QIntDictIterator::operator+= ( uint jump )

Sets the current item to the item *jump* positions after the current item, and returns a pointer to that item.

If that item is beyond the last item or if the dictionary is empty, it sets the current item to 0 and returns 0.

## type * QIntDictIterator::toFirst ()

Sets the current iterator item to point to the first item in the dictionary and returns a pointer to the item. The first item refers to the first item in the dictionary's arbitrary internal ordering. If the dictionary is empty it sets the current item to 0 and returns 0.

## See Also

**[http://doc.trolltech.com/qintdictiterator.html](http://doc.trolltech.com/qintdictiterator.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qintdictiterator.3qt) and the Qt version (3.3.8).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVtdaeLWqwkqslRtVM3AEOIIoyyEfsY9VS4uWl6BChgdbiQwv1014ON_qcz1eYuv2tOJLxfG8jA6EbiuSRUmlPtHniDUhj7Cnn4QvVAZytjsG0c6wYk3QZ_dTjUYCsUSSyem208pPlkjReK9nZPxjZ723elzeJhwe6fN-TgcHw92LuWrcqD8PbdqGIOAnvRdknk0I3Hc2iUNhw4JvM-5wQ9dAvJ1zybIkEH8GwJsL8dhmxFkDozSd3GGWbEFt1diqiBtCXeaRAcrYd2uzeU-gyc26NZ5Xi28V-UVE1fiJznACthFbzCj6U9bASstc8wr7me_zfsMRsZzy58vEnOGIoiUUw0X_XLAJQHW4IeBB06eFg20A19Hcn46l2pkA5aOtmZDPli3ZxvySDPIkRwQjfmELUAmDSSmTA76pq0mxIlpXWG2wPKNoU7phBaQbiHkROurQDhVYV3NfVMjsUHG4wtYSy-mxJUcx5wUL8G2fmUUl0LLYKMu8Y_EiPcXfjy7co-MjLq9XpdR-x8hKQMMq2KNGhwPVwSbN_Cat7MPcQJOkB7S1cfPBNj2BUual5cfr0MiWmDAMsofEoBqlxdGd_IZASoNR9BVs8erhtdOXeHYm4fzPaJAOnl0aRiesbNmliFqH9wnzvxd1n4TMMk1inzTrMBiYv1nN3edDUO8B4YSC7OocQtfnce3fykZMc1vOJL8BNKUQtC2WURu-dZ8a87Y8YPKFc4Iy-kWlmcPj4tbLu2mU9QdOp_HQPKgGNY_VZE0gaP72njC8niZMy3QWX7k8ospBYIj5cWXDcmwNS0fkOYJkZP4Bh0GmVuAjMRtg9ZgsHOdieFaLrSJ66gJ6oTWBVwQHNT3-o6Li1SY-9yq1oX0VkMt6dRToM6BvbheVT4xC_9rcttPb2JV8na6XWAeLayKYO7RLlrNUIoVVfK5mut0YpTGXeW0RUN_VKK3JPvD8ZmTA_6fHs5luWZC0m8_zrw83nKnUm0HMj9JO5ZH_Hg9buqCthUo8w6pQ-nW_ImXJb14epkXRO3tdyYEe5kOu7FqPZc74IjtiHTWKWyiwrRaM2SM-_obePHZcWY7Fn6zIHVc_qhJ-976Pv9SWKTFJrlqW11uIHHOEPXxaf9vqdwHgf0IM3ehFo9PeW0kueLWP2LUr6PYjTJB8WjTMdQUTWSFpQwbzHySRKwY2MRql8LdSyNtShn7oW-X6e5qJYjMvtZRNlJf3u8BsOs-HCJgEI-2aHPpCED7aYltvZXCy_a_NIfjbrgbGdgSdPVuhmHjiE-oPqH99C4ifVl5nxVtYVJQWnFMaXVqUxAhpQfCnLnIE8cSbyG_YwLni4Fz7TNfpip4Z7Qkz6dbISwjHH6vf9_AvpKc4cXOvlzp5uGvzwmZM9wZ9ikv_Y3uhTLaC8gWuJ_Yn6nzxlzLKo6IcjrnOO6WDVnfcQLEXIVBs4F7dgMf59DFkh_CRqTE3VPqu_paw9zGZTRVbUWOER1ZU64lcjYdAGqCDj3FYs2m-Axsg3l1o_g_Gj8rJj2mbZ7s-DoMT29phfPToQecFfBEDfocStl5AHf19_xjX_fz9ku0EfvpbtKYgFqsnAFh7VBIZ-zEN5lU59UnNyAZv0YTBZE3AuHkX3CXotyLh6WP_XrDA0YCO5E47lDKnOsTvd1tYPMCF-3ERh_hIh5zMsdrrkFlrCtyyrNdV1Gm-JtoX5a9SChtGTNKEnJ5_b6d3eALP0jcJ1Rc8iLpQYgdMBSLuSdu9WxN2xbYzhTV_tcQai3ONx9zMVAzSMcdrYLQNlvFyiNFb8tle8rEf9PcZlq7iRuYO0QSMZz4QqtkybVeLr8lLGReaJRsZu80CnWkMUw6iPQ53q-nhPATKWl_SkWe3rUPKV_FMUN2m62h4ONI1lCE36YzwlZfeDn8-Os-FEiYKaK2raiNa4uvRyeQ3O5NIdJugK1PWdxEvyuXc2n-7HWLI6qC6aOXSXmDp_v5uRCzN-9xDWAiHDwE3LiZzdNUF6qL82Pk2PY7n__FRTzSU6hGvAFJq5n3JQ7KPcHc8B9lqUA6o1pii5eJc2_atQAAA1NQ2hq6a3AqUyXkKwEkvyFKv3tQuaTFIkCaISci1pNecIdK7u5QBWChtV8s1Zj3zpH4hH0UjbF7yvO1rh_HT9L4JHjhWP1l8yPiq7wih04XNwPNtqwHMvpdS6tfWWLK1IQWCSR7ySR-kQguCwBMpMs96pbEXiB7UHx2xEpbLx2VE03FLARbQSBvx6K-_tJwL6JjyQ11IP4_8VTA79TGWI-j7M_-FhDCEJPwpSKnrAsKrRMhwATSuFz1Op550DKM0kethFPIDJ_VAyR0dWX_497upG2kId_iZry03cPmLvDgX_qVwlSIxBM7hBCHWr3RNwGA9zMpM8QNQX6XuD9Ix0eBdJ63kuX6H04OWrnq2Vyi-osdsyvJ3q-jlAoHSoL6pKjYmWUBdi27ke50kP5onQK-onqKRZ5fU8IRBeXCgjPkDWJbDoGuZHLMuvyg-xam8Y95g&opi=122715837)Learn moreReplayLearn more