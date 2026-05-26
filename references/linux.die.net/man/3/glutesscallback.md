---
title: glutesscallback(3) - Linux man page
source: "https://linux.die.net/man/3/glutesscallback"
---

# glutesscallback(3) - Linux man page

## Name

**gluTessCallback** - define a callback for a tessellation object

## C Specification

void **gluTessCallback** ( GLUtesselator* *tess* ,

GLenum *which* ,

_GLUfuncptr *CallBackFunc* )

## Parameters

*tess*

Specifies the tessellation object (created with **gluNewTess** ).

*which*

Specifies the callback being defined. The following values are valid: **GLU_TESS_BEGIN** , **GLU_TESS_BEGIN_DATA** , **GLU_TESS_EDGE_FLAG** , **GLU_TESS_EDGE_FLAG_DATA** , **GLU_TESS_VERTEX** , **GLU_TESS_VERTEX_DATA** , **GLU_TESS_END** , **GLU_TESS_END_DATA** , **GLU_TESS_COMBINE** , **GLU_TESS_COMBINE_DATA** , **GLU_TESS_ERROR** , and **GLU_TESS_ERROR_DATA** .

*CallBackFunc*

Specifies the function to be called.

## Description

**gluTessCallback** is used to indicate a callback to be used by a tessellation object. If the specified callback is already defined, then it is replaced. If *CallBackFunc* is NULL, then the existing callback becomes undefined.

These callbacks are used by the tessellation object to describe how a polygon specified by the user is broken into triangles. Note that there are two versions of each callback: one with user-specified polygon data and one without. If both versions of a particular callback are specified, then the callback with user-specified polygon data will be used. Note that the *polygon_data* parameter used by some of the functions is a copy of the pointer that was specified when **gluTessBeginPolygon** was called. The legal callbacks are as follows:

**GLU_TESS_BEGIN**
: The begin callback is invoked like **glBegin** to indicate the start of a (triangle) primitive. The function takes a single argument of type GLenum. If the **GLU_TESS_BOUNDARY_ONLY** property is set to **GL_FALSE** , then the argument is set to either **GL_TRIANGLE_FAN** , **GL_TRIANGLE_STRIP** , or **GL_TRIANGLES** . If the **GLU_TESS_BOUNDARY_ONLY** property is set to **GL_TRUE** , then the argument will be set to **GL_LINE_LOOP** . The function prototype for this callback is:
: void begin ( GLenum type );

**GLU_TESS_BEGIN_DATA**
: The same as the **GLU_TESS_BEGIN** callback except that it takes an additional pointer argument. This pointer is identical to the opaque pointer provided when **gluTessBeginPolygon** was called. The function prototype for this callback is:
: void beginData ( GLenum type, void *polygon_data );

**GLU_TESS_EDGE_FLAG**
: The edge flag callback is similar to **glEdgeFlag** . The function takes a single boolean flag that indicates which edges lie on the polygon boundary. If the flag is **GL_TRUE** , then each vertex that follows begins an edge that lies on the polygon boundary, that is, an edge that separates an interior region from an exterior one. If the flag is **GL_FALSE** , then each vertex that follows begins an edge that lies in the polygon interior. The edge flag callback (if defined) is invoked before the first vertex callback.
: Since triangle fans and triangle strips do not support edge flags, the begin callback is not called with **GL_TRIANGLE_FAN** or **GL_TRIANGLE_STRIP** if a non-NULL edge flag callback is provided. (If the callback is initialized to NULL, there is no impact on performance). Instead, the fans and strips are converted to independent triangles. The function prototype for this callback is:  
  void edgeFlag ( GLboolean flag );

**GLU_TESS_EDGE_FLAG_DATA**
: The same as the **GLU_TESS_EDGE_FLAG** callback except that it takes an additional pointer argument. This pointer is identical to the opaque pointer provided when **gluTessBeginPolygon** was called. The function prototype for this callback is:
: void edgeFlagData ( GLboolean flag, void *polygon_data );

**GLU_TESS_VERTEX**
: The vertex callback is invoked between the begin and end callbacks. It is similar to **glVertex** , and it defines the vertices of the triangles created by the tessellation process. The function takes a pointer as its only argument. This pointer is identical to the opaque pointer provided by the user when the vertex was described (see **gluTessVertex** ). The function prototype for this callback is:
: void vertex ( void *vertex_data );

**GLU_TESS_VERTEX_DATA**
: The same as the **GLU_TESS_VERTEX** callback except that it takes an additional pointer argument. This pointer is identical to the opaque pointer provided when **gluTessBeginPolygon** was called. The function prototype for this callback is:
: void vertexData ( void *vertex_data, void *polygon_data );

**GLU_TESS_END**
: The end callback serves the same purpose as **glEnd** . It indicates the end of a primitive and it takes no arguments. The function prototype for this callback is:
: void end ( void );

**GLU_TESS_END_DATA**
: The same as the **GLU_TESS_END** callback except that it takes an additional pointer argument. This pointer is identical to the opaque pointer provided when **gluTessBeginPolygon** was called. The function prototype for this callback is:
: void endData ( void *polygon_data);

**GLU_TESS_COMBINE**
: The combine callback is called to create a new vertex when the tessellation detects an intersection, or wishes to merge features. The function takes four arguments: an array of three elements each of type GLdouble, an array of four pointers, an array of four elements each of type GLfloat, and a pointer to a pointer. The prototype is:
: void combine( GLdouble coords[3], void *vertex_data[4], GLfloat weight[4], void **outData );
: 
  The vertex is defined as a linear combination of up to four existing vertices, stored in *vertex_data* . The coefficients of the linear combination are given by *weight* ; these weights always add up to 1. All vertex pointers are valid even when some of the weights are 0. *coords* gives the location of the new vertex.
  
  The user must allocate another vertex, interpolate parameters using *vertex_data* and *weight* , and return the new vertex pointer in *outData* . This handle is supplied during rendering callbacks. The user is responsible for freeing the memory some time after **gluTessEndPolygon** is called.
  
  For example, if the polygon lies in an arbitrary plane in 3-space, and a color is associated with each vertex, the **GLU_TESS_COMBINE** callback might look like this:  
  void myCombine( GLdouble coords[3], VERTEX *d[4], GLfloat w[4], VERTEX **dataOut ) { VERTEX *new = new_vertex();
  
  new->x = coords[0]; new->y = coords[1]; new->z = coords[2]; new->r = w[0]*d[0]->r + w[1]*d[1]->r + w[2]*d[2]->r + w[3]*d[3]->r; new->g = w[0]*d[0]->g + w[1]*d[1]->g + w[2]*d[2]->g + w[3]*d[3]->g; new->b = w[0]*d[0]->b + w[1]*d[1]->b + w[2]*d[2]->b + w[3]*d[3]->b; new->a = w[0]*d[0]->a + w[1]*d[1]->a + w[2]*d[2]->a + w[3]*d[3]->a; *dataOut = new; }
: If the tessellation detects an intersection, then the **GLU_TESS_COMBINE** or **GLU_TESS_COMBINE_DATA** callback (see below) must be defined, and it must write a non-NULL pointer into *dataOut* . Otherwise the **GLU_TESS_NEED_COMBINE_CALLBACK** error occurs, and no output is generated.

**GLU_TESS_COMBINE_DATA**
: The same as the **GLU_TESS_COMBINE** callback except that it takes an additional pointer argument. This pointer is identical to the opaque pointer provided when **gluTessBeginPolygon** was called. The function prototype for this callback is:
: void combineData ( GLdouble coords[3], void *vertex_data[4], GLfloat weight[4], void **outData, void *polygon_data );

**GLU_TESS_ERROR**
: The error callback is called when an error is encountered. The one argument is of type GLenum; it indicates the specific error that occurred and will be set to one of **GLU_TESS_MISSING_BEGIN_POLYGON** , **GLU_TESS_MISSING_END_POLYGON** , **GLU_TESS_MISSING_BEGIN_CONTOUR** , **GLU_TESS_MISSING_END_CONTOUR** , **GLU_TESS_COORD_TOO_LARGE** , **GLU_TESS_NEED_COMBINE_CALLBACK** or **GLU_OUT_OF_MEMORY** . Character strings describing these errors can be retrieved with the **gluErrorString** call. The function prototype for this callback is:
: void error ( GLenum errno );
: The GLU library will recover from the first four errors by inserting the missing **call** (s). **GLU_TESS_COORD_TOO_LARGE** indicates that some vertex coordinate exceeded the predefined constant **GLU_TESS_MAX_COORD** in absolute value, and that the value has been clamped. (Coordinate values must be small enough so that two can be multiplied together without overflow.) **GLU_TESS_NEED_COMBINE_CALLBACK** indicates that the tessellation detected an intersection between two edges in the input data, and the **GLU_TESS_COMBINE** or **GLU_TESS_COMBINE_DATA** callback was not provided. No output is generated. **GLU_OUT_OF_MEMORY** indicates that there is not enough memory so no output is generated.

**GLU_TESS_ERROR_DATA**
: The same as the **GLU_TESS_ERROR** callback except that it takes an additional pointer argument. This pointer is identical to the opaque pointer provided when **gluTessBeginPolygon** was called. The function prototype for this callback is:
: void errorData ( GLenum errno, void *polygon_data );

## Example

Polygons tessellated can be rendered directly like this:

gluTessCallback(tobj, GLU_TESS_BEGIN, glBegin); gluTessCallback(tobj, GLU_TESS_VERTEX, glVertex3dv); gluTessCallback(tobj, GLU_TESS_END, glEnd); gluTessCallback(tobj, GLU_TESS_COMBINE, myCombine); gluTessBeginPolygon(tobj, NULL); gluTessBeginContour(tobj); gluTessVertex(tobj, v, v); ... gluTessEndContour(tobj); gluTessEndPolygon(tobj);

Typically, the tessellated polygon should be stored in a display list so that it does not need to be retessellated every time it is rendered.

## See Also

****glBegin** (3G)** , ****glEdgeFlag** (3G)** , ****glVertex** (3G)** , ****gluNewTess** (3G)** , ****gluErrorString** (3G)** , ****gluTessVertex** (3G)** , ****gluTessBeginPolygon** (3G)** , ****gluTessBeginContour** (3G)** , ****gluTessProperty** (3G)** , ****gluTessNormal** (3G)**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWFLdfzpe5ItkQ-hqky50QUUqyQzybaDTrbD30Vm8hSYDgQPPwrls2KjKMtCk41-hD7dr86Vl_xRtvifzBjEZ9GAnSi_edMLtRgn5riX_4xZ_A2TOMD2qL-M9IpEB8LGI-OVWAOcvJyeTaDAexj0vXzgTEpssiShQ6JMvOyhRLJ7Sf8Nvt27TG9Qlh54FMhdTSpwxYXaCIPYdsJ8iwgvOh9ckC6x5iL0uYRjwFi0etl_uPFQRA-XJwO5ebg-4cKis-EJ2IfRYZwWlC-SJpa6BrDOaCH6F52bxNB0_G1PZKeF1RqGM506w3NBG-59VnqDyQ5cRrmMm8blDYSWAJJrQFJ0bMeMe1qp17qDg9QQmNqWa4JcFy2P0v1GSVdoyYWgShA921_3yBzSKbFxSj504G1EBJ9rlrBvNLSFsvULMF9EDJfFfrpT7Bn1cfkUOzSAXQUBqouFVFFv908pf7MdnFDunqtrlp_JLrlLsGewarVHMtJFDgokNgimCPi672-QryzY6UGIiGMm2aKpnorC3OORomuYveFMvWgmhqFfGIspSBGvSE4gwkWXcObjzz3fG5T8dDCC74BAoBZPjqNUPQ6H9Pld0K3itTH7MwFarRr6_hzUW3CpJgKhas35fP3mFeCUg6EYInILUNRa9Z2eDFMQf2P_G971D4Z5CtXelCbw7Z4-IASfP3YzyBOsNTA_4i_WFkVTkoIP_gijdz3oWRXdVyFsvAbU0jQ0UYh2H0dQrYGbYuwM4bXMVynQwrFHnx00rmNBW9ZlphROrsyRW5At3aWV4D97b03Px42s871w4Xq6ibXNJ80xnXVqmiLNevtEKgQo9DBBc22Cq2hFHZnFfQyjBV4s2odc-eusJq-hNq5_IgWIGt6nFSnpmlkb9hVUMbAbvQrzljHwhlhP_c-h_rqyND9YZVYuMWm5ga03fP_20LKrkXHe7nv6LAT2Cypkp7r7qum8lklsiQYp7Vu-nT74jA7fsGvL9abOVqYiOEnZmmAdusBA02F3_DzdAppis_MLiKDfgm6yOALGl7f_OfbupZiCU3yQzEEp7GZ8YAZjxQAQMmYhKscF0Kl5LyUCBgryvghRXC1rV2k1CrL_EyEEAc7fDfJIXcSGpHaf5m7W9uduO0kZrrAp7B9udhn5D_6O1yjH-pQDzONmh1U0WbcWMtMZlQy52-HvnJOkcE2FitczgqrR7zhgKCA8JUpgwL_3h0fhg_116hquhXoGizA32hLCGTTlNZ98lHzA1gnOIQavaLasaHAX9pmTfxJpNVacwJEythkvQqjVM-puqyelIx5QhEz6PtQM3tIFPjDoDZV2cKAYkxVn4qWMSRMxY21vxPmP-NAj0qkjzJidFDu0aECWWKq3SewKoDlm0Ozgg554JNuh5ytOeUKEm92FILVPjQuN7RPJ3L9oAvGdvYijS5Qp3H1iS5toNwNhuNV9tiBhWeRQHbxbl-ap0KbHLCuXpjnhtZMu-t6jg8TXDaqGYTVngi5YaNXRitxxzDB5mP6W4o69wPIW8nbrLbcEgomovWMxtQSAT3YsDkydHt9fvrop8DfFDQ4S1l_QDdkKuGKxGpdsAxsKBNqazWUe7F5zjwOTi0nfJfbyHfqYt8Mb3DW8cCgsJTq-X9kVccSf_FfRZsCdYhn4PVRRFQab_U6Q1-WygEPGWNrK5HpqtggubounQO2W80MvyBZx_ZJHT6Qp2T7wpSXk0y5tspPKLyPa8KC04g4f8xUTkgTSKAAS9dNSxjFtnMhhb9HzY2SZhvgfJsGn-_vxFj6oAuc-TuTZeRWNgeGKcT_tmNgvcyGTto-yCZUjtidnxD5TveYd3xNCgDHz2ea8_s4q6wf3mzAG_xEZeiaKUO6neI03pr5eRn8FcTHPXjIIOElPD8C3CoWK1Nw47XYXego9cQWytC-xZdK99UBhrf2mBiMfQn1LC_0RmIuIvHAF-nIlvF6fIzNpngQbhz2Gqby4j0ZWCVpnv-EY6pHpSs7Asj-nHsspwm1MbIFKphA-3P5yJgPR69FP7THsjXPt9M9EJl5xH0DRyhOPzoFebMTceJdNqBiPXsqd6aHmPcniqe86b4gYAF3CKaFzUMN8HnPec2YwbcbzdxG2HSt0UOPqai4B1v96jLe_V1jmlvh-_e_wVqKaiPe8noyLwuVrKGaZpzdpHKdt_m7jQMMhgT3Y2RSkdBRHDKER6-qTP1oeuxzuprpXM2IpVo29myvgTh6q9na8rXVWAcD_Hro4s5V2ykDHBygbKTBsZx57MSFIhBucWPHCyG35a8tYs6GZoJCftaPUnEj5s7xFvG_4xoXFsBWr-79MYUp3EafbzhsBWpfUqZspuhaayKNzMTyXR7PBC3oj2SN_DO70IJVkrJn8FbGo3xi7KMLjsc6eFcMbFfpvQ0PEkrn0pNOhYoVS1tFoOTv2yjW6S5vDWafVBTRTXho2qs9Fl8654kMjA1c27dkc6tc-Gg6ROBREIwDwz4z2F6JPZBS5OnrJoPOxr3brcDQap-FS3rRW3ek6RKu0CbJt6cHhDdBkWOpyXHtq568OVTkVEYs2WRjeaghcPNofg&opi=122715837)Learn moreReplayLearn more