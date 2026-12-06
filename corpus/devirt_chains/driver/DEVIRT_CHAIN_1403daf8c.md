# Devirtualized pseudocode — chain driver_1403daf8c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403daf8c` |
| seed | `0x2c6162f1749bbb8f` |
| insns_emulated | `4000` |
| expected_insns | `1590` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1258` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1492 |
| raw mem_writes | 6016 |
| stmts after lifting | 2892 |
| constant-only writes before fold | 1614 |
| constant-only writes after fold  | 1614 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 1008 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x125a
```

## CSE common sub-expressions

```
    t1 = (v2959 & v2957)
    t2 = (v3068 >> 0x26)
    t3 = (v3035 & v2957)
    t4 = (v3098 >> 0x27)
    t5 = zext<?>(v3115)
    t6 = (v3037 & v2957)
    t7 = (v3139 << 0x27)
    t8 = (v3147 | v3124)
    t9 = (v4905 * v4907)
   t10 = (v4915 - v4917)
   t11 = (v4919 + v4909)
   t12 = (v4927 - v4939)
   t13 = (v4954 + v4946)
   t14 = (v4964 - v4966)
   t15 = (v4968 + v4939)
   t16 = (v4986 * v4907)
   t17 = (v4976 + v4988)
   t18 = (v5000 + v4992)
   t19 = (v5607 ^ v5605)
   t20 = (v5609 * v5605)
   t21 = (v5620 >> 0x3c)
   t22 = (v5629 >> 0x20)
   t23 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
   t24 = (v5638 ^ v5616)
   t25 = (v5655 * v5605)
   t26 = (v5668 ^ v5666)
   t27 = (v5670 * v5666)
   t28 = (v5681 >> 0x3c)
   t29 = (v5690 >> 0x20)
   t30 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t31 = (v5699 ^ v5677)
   t32 = (v5706 * v5666)
   t33 = (v5713 ^ v5662)
   t34 = (v5724 ^ v5717)
   t35 = (v5735 ^ v5733)
   t36 = (v5748 * v5733)
   t37 = (v5759 >> 0x3c)
   t38 = (v5768 >> 0x20)
   t39 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
   t40 = (v5777 ^ v5755)
   t41 = (v5784 * v5733)
   t42 = (v5791 ^ v5662)
   t43 = (v4988 ^ v5802)
   t44 = (v5804 * v5802)
   t45 = (v5815 >> 0x3c)
   t46 = (v5824 >> 0x20)
   t47 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
   t48 = (v5840 ^ v5795)
   t49 = (v5842 | v5726)
   t50 = (v5833 ^ v5811)
   t51 = (v5856 * v5802)
   t52 = (v5863 ^ v5662)
   t53 = (v5874 ^ v5867)
   t54 = concat(0x0, ((v5888 == 1) ? 0x1 : 0x0))
   t55 = (v5883 | v5849)
   t56 = concat(extract<63:8>(v5894), ((v5899 == 0) ? 0x1 : 0x0))
   t57 = zext<?>(v5915)
   t58 = (v5916 * v5647)
   t59 = (v5918 + v3460)
   t60 = (v5943 - v5945)
   t61 = (v5936 + v5947)
   t62 = (v5963 + v5955)
   t63 = concat(0x0, ((v6012 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v6016)
   t65 = (v6039 + v5947)
   t66 = (v6054 + v6046)
   t67 = (v6137 * v6130)
   t68 = (v6056 * v6130)
   t69 = (v6093 * v6130)
   t70 = (v6120 * v6130)
   t71 = (v6139 + v5992)
   t72 = (v6143 + v5992)
   t73 = (v6147 + v5992)
   t74 = (v6185 ^ v6181)
   t75 = (v6187 * v6181)
   t76 = (v6198 >> 0x3c)
   t77 = (v6207 >> 0x20)
   t78 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
   t79 = (v6155 + v5992)
   t80 = (v6216 ^ v6194)
   t81 = (v6233 * v6181)
   t82 = (v6246 ^ v6244)
   t83 = (v6248 * v6244)
   t84 = (v6259 >> 0x3c)
   t85 = (v6268 >> 0x20)
   t86 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
   t87 = (v6277 ^ v6255)
   t88 = (v6284 * v6244)
   t89 = (v6240 ^ v6291)
   t90 = (v6302 + v6295)
   t91 = (v6314 ^ v6312)
   t92 = (v6316 * v6312)
   t93 = (v6327 >> 0x3c)
   t94 = (v6336 >> 0x20)
   t95 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t96 = (v6345 ^ v6323)
   t97 = (v6352 * v6312)
   t98 = (v6359 ^ v6291)
   t99 = (v6372 ^ v6370)
  t100 = (v6374 * v6370)
  t101 = (v6385 >> 0x3c)
  t102 = (v6394 >> 0x20)
  t103 = (v6396 >> (zext<64>(extract<7:0>(v6387)) & 0x3f))
  t104 = (v6410 ^ v6363)
  t105 = (v6403 ^ v6381)
  t106 = (v6419 * v6370)
  t107 = (v6426 ^ v6291)
  t108 = (v6437 ^ v6430)
  t109 = (v6439 | v6412)
  t110 = concat(0x0, ((v6500 == 1) ? 0x1 : 0x0))
  t111 = (v6183 ^ v6504)
  t112 = (v6506 * v6504)
  t113 = (v6517 >> 0x3c)
  t114 = (v6526 >> 0x20)
  t115 = (v6528 >> (zext<64>(extract<7:0>(v6519)) & 0x3f))
  t116 = (v6535 ^ v6513)
  t117 = (v6542 * v6504)
  t118 = (v6549 ^ v6291)
  t119 = concat(0x0, ((v6575 == 1) ? 0x1 : 0x0))
  t120 = (v6592 ^ v6590)
  t121 = (v6594 * v6590)
  t122 = (v6605 >> 0x3c)
  t123 = (v6614 >> 0x20)
  t124 = (v6616 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t125 = zext<?>(v6630)
  t126 = (v6304 * v6631)
  t127 = (v6653 - v6649)
  t128 = (v6655 + v6663)
  t129 = (v6623 ^ v6601)
  t130 = (v6673 * v6590)
  t131 = (v6680 ^ v5662)
  t132 = (v6714 - v6706)
  t133 = (v6724 + v6716)
  t134 = (v7189 + v6684)
  t135 = (v7220 - v7193)
  t136 = (v7230 + v7222)
  t137 = (v7284 - v7193)
  t138 = (v7673 - v7193)
  t139 = (v7699 + v7691)
  t140 = (v8074 - v7193)
  t141 = (v8108 + v8100)
  t142 = (v7193 + v3240)
  t143 = (v8142 + v8150)
  t144 = (v8183 * v8185)
  t145 = (v8185 - v8191)
  t146 = (v8232 * v8193)
  t147 = (v8187 - v8191)
  t148 = (v8191 + v8239)
  t149 = (v8243 - v8239)
  t150 = (v8193 - v8239)
  t151 = concat(0x0, ((v5899 == 0) ? 0x1 : 0x0))
  t152 = concat(0x0, (((v5899 == 0) ? 0x1 : 0x0) | 0x1))
  t153 = concat(0x0, ((((v5899 == 0) ? 0x1 : 0x0) | 0x1) | 0x1))
  t154 = concat(extract<63:8>(v8299), 0x1)
  t155 = concat(extract<63:8>(v8299), (0x1 | ((((v5899 == 0) ? 0x1 : 0x0) | 0x1) | 0x1)))
  t156 = (v8360 + v8356)
  t157 = concat(0x0, (0x1 | ((((v5899 == 0) ? 0x1 : 0x0) | 0x1) | 0x1)))
  t158 = zext<?>(v8380)
  t159 = (v8394 * v8362)
  t160 = (v8418 + v8412)
  t161 = (v8426 - v8412)
  t162 = (v8540 * v8542)
  t163 = (v8575 - v8579)
  t164 = (v8589 + v8581)
  t165 = zext<?>(v8600)
  t166 = (v8627 - v8579)
  t167 = (v8647 + v8639)
  t168 = -(v8712)
  t169 = (v8714 * v8201)
  t170 = (v8722 + v8712)
  t171 = (v8738 ^ v8734)
  t172 = (v8740 * v8734)
  t173 = (v8751 >> 0x3c)
  t174 = (v8760 >> 0x20)
  t175 = (v8762 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
  t176 = zext<?>(v8782)
  t177 = zext<?>(v8790)
  t178 = (v8797 ^ v8795)
  t179 = (v8799 * v8795)
  t180 = (v8810 >> 0x3c)
  t181 = (v8819 >> 0x20)
  t182 = (v8821 >> (zext<64>(extract<7:0>(v8812)) & 0x3f))
  t183 = zext<?>(v8835)
  t184 = zext<?>(v8843)
  t185 = zext<?>(v8848)
  t186 = zext<?>(v8858)
  t187 = zext<?>(v8868)
  t188 = zext<?>(v8877)
  t189 = zext<?>(v8888)
  t190 = (v8778 - v8726)
  t191 = zext<?>(v8908)
  t192 = zext<?>(v8917)
  t193 = concat(extract<63:16>(v8918), ((extract<15:0>(v8917) + 0xc30) + zext<?>(v8927)))
  t194 = zext<?>(v8941)
  t195 = zext<?>(v8949)
  t196 = (v8957 * v8950)
  t197 = (v8963 * v8950)
  t198 = (v8969 * v8950)
  t199 = (v8959 - v8726)
  t200 = (v8965 - v8726)
  t201 = -(v8726)
  t202 = (v8971 - v8726)
  t203 = (v9369 * v9371)
  t204 = concat(extract<63:8>(v9473), (extract<7:0>(v8848) ^ 0xf6))
  t205 = concat(extract<63:8>(v9473), ((extract<7:0>(v8848) ^ 0xf6) + 0xea))
  t206 = concat(extract<63:8>(v8849), (extract<7:0>(v8848) ^ 0x28))
  t207 = concat(extract<63:8>(v8849), ((extract<7:0>(v8848) ^ 0x28) + 0x17))
  t208 = zext<?>(v9505)
  t209 = concat(extract<63:8>(v9506), 0x0)
  t210 = zext<?>(v9517)
  t211 = zext<?>(v9522)
  t212 = concat(extract<63:8>(v9523), extract<7:0>((v9518 + v9482)))
  t213 = concat(extract<63:8>(v9518), ((extract<7:0>(v8848) ^ 0x28) + 0x17))
  t214 = zext<?>(v9543)
  t215 = concat(extract<63:8>(v9518), (((extract<7:0>(v8848) ^ 0x28) + 0x17) | ((extract<7:0>(v8848) ^ 0xf6) + 0xea)))
  t216 = zext<?>(v9553)
  t217 = concat(extract<63:8>(v9523), (extract<7:0>((v9518 + v9482)) - (((extract<7:0>(v8848) ^ 0x28) + 0x17) | ((extract<7:0>(v8848) ^ 0xf6) + 0xea))))
  t218 = zext<?>(v9590)
  t219 = concat(extract<63:8>(v9591), (((extract<7:0>(v8848) ^ 0xf6) + 0xea) & 0x1f))
  t220 = concat(extract<63:8>(v9533), (((extract<7:0>(v8848) ^ 0x28) + 0x17) & 0x1f))
  t221 = concat(extract<63:8>(v9554), (extract<7:0>((v9518 + v9482)) & 0x1f))
  t222 = concat(extract<63:8>(v9544), (((extract<7:0>(v8848) ^ 0x28) + 0x17) & 0x1f))
  t223 = concat(extract<63:8>(v8849), (((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5))
  t224 = concat(extract<63:8>(v9473), (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5))
  t225 = concat(extract<63:8>(v9544), 0x0)
  t226 = concat(extract<63:8>(v8849), ((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)))
  t227 = zext<?>(v9730)
  t228 = concat(extract<63:8>(v9731), ((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)))
  t229 = concat(extract<63:8>(v9731), (((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) | (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)))
  t230 = concat(extract<63:8>(v8849), ((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) + (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9750)))
  t231 = concat(extract<63:8>(v9523), ((extract<7:0>((v9518 + v9482)) - (((extract<7:0>(v8848) ^ 0x28) + 0x17) | ((extract<7:0>(v8848) ^ 0xf6) + 0xea))) & 0x1f))
  t232 = concat(extract<63:8>(v8849), (((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) + (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9750)) - ((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) | (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9781))))
  t233 = concat(extract<63:8>(v8849), ((((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) + (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9750)) - ((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) | (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9781))) << 0x5))
  t234 = concat(extract<63:8>(v8849), (((((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) + (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9750)) - ((((((extract<7:0>(v8848) ^ 0x28) + 0x17) >> 0x5) + zext<?>(v9647)) | (((extract<7:0>(v8848) ^ 0xf6) + 0xea) >> 0x5)) + zext<?>(v9781))) << 0x5) | ((extract<7:0>((v9518 + v9482)) - (((extract<7:0>(v8848) ^ 0x28) + 0x17) | ((extract<7:0>(v8848) ^ 0xf6) + 0xea))) & 0x1f)))
  t235 = zext<?>(v9824)
  t236 = (v10158 * v10160)
  t237 = (v10166 * v10160)
  t238 = (v10172 * v10168)
  t239 = (v10174 + v10162)
  t240 = (v10186 * v10160)
  t241 = (v10168 * v10156)
  t242 = (v10188 + v10192)
  t243 = (v10264 & 0xffffffffffffff00)
  t244 = (v10273 | v10266)
  t245 = -(v10290)
  t246 = (v10290 * v10318)
  t247 = (v10332 * v10275)
  t248 = (v10338 * v10275)
  t249 = (v10381 + v10373)
  t250 = (v10334 + v10310)
  t251 = (v10492 + v10340)
  t252 = (v10756 - v10758)
  t253 = (v10758 + v10689)
  t254 = (v10778 + v10776)
  t255 = (v10919 + v8164)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2794)
  t341 = extract<55:48>(v2794)
  t342 = extract<47:40>(v2794)
  t343 = extract<39:32>(v2794)
  t344 = extract<31:24>(v2794)
  t345 = extract<23:16>(v2794)
  t346 = extract<15:8>(v2794)
  t347 = (v3091 - v2961)
  t348 = (extract<31:0>(v3100) + zext<?>(v3109))
  t349 = extract<63:56>(v3154)
  t350 = extract<55:48>(v3154)
  t351 = extract<47:40>(v3154)
  t352 = extract<39:32>(v3154)
  t353 = extract<31:24>(v3154)
  t354 = extract<23:16>(v3154)
  t355 = extract<15:8>(v3154)
  t356 = extract<63:56>(v3253)
  t357 = extract<55:48>(v3253)
  t358 = extract<47:40>(v3253)
  t359 = extract<39:32>(v3253)
  t360 = extract<31:24>(v3253)
  t361 = extract<23:16>(v3253)
  t362 = extract<15:8>(v3253)
  t363 = extract<63:56>(v3266)
  t364 = extract<55:48>(v3266)
  t365 = extract<47:40>(v3266)
  t366 = extract<39:32>(v3266)
  t367 = extract<31:24>(v3266)
  t368 = extract<23:16>(v3266)
  t369 = extract<15:8>(v3266)
  t370 = extract<63:56>(v3279)
  t371 = extract<55:48>(v3279)
  t372 = extract<47:40>(v3279)
  t373 = extract<39:32>(v3279)
  t374 = extract<31:24>(v3279)
  t375 = extract<23:16>(v3279)
  t376 = extract<15:8>(v3279)
  t377 = extract<63:56>(v3292)
  t378 = extract<55:48>(v3292)
  t379 = extract<47:40>(v3292)
  t380 = extract<39:32>(v3292)
  t381 = extract<31:24>(v3292)
  t382 = extract<23:16>(v3292)
  t383 = extract<15:8>(v3292)
  t384 = extract<63:56>(v3318)
  t385 = extract<55:48>(v3318)
  t386 = extract<47:40>(v3318)
  t387 = extract<39:32>(v3318)
  t388 = extract<31:24>(v3318)
  t389 = extract<23:16>(v3318)
  t390 = extract<15:8>(v3318)
  t391 = extract<63:56>(v3344)
  t392 = extract<55:48>(v3344)
  t393 = extract<47:40>(v3344)
  t394 = extract<39:32>(v3344)
  t395 = extract<31:24>(v3344)
  t396 = extract<23:16>(v3344)
  t397 = extract<15:8>(v3344)
  t398 = extract<63:56>(v3357)
  t399 = extract<55:48>(v3357)
  t400 = extract<47:40>(v3357)
  t401 = extract<39:32>(v3357)
  t402 = extract<31:24>(v3357)
  t403 = extract<23:16>(v3357)
  t404 = extract<15:8>(v3357)
  t405 = extract<63:56>(v3370)
  t406 = extract<55:48>(v3370)
  t407 = extract<47:40>(v3370)
  t408 = extract<39:32>(v3370)
  t409 = extract<31:24>(v3370)
  t410 = extract<23:16>(v3370)
  t411 = extract<15:8>(v3370)
  t412 = extract<63:56>(v4988)
  t413 = extract<55:48>(v4988)
  t414 = extract<47:40>(v4988)
  t415 = extract<39:32>(v4988)
  t416 = extract<31:24>(v4988)
  t417 = extract<23:16>(v4988)
  t418 = extract<15:8>(v4988)
  t419 = ((v5899 == 0) ? 0x1 : 0x0)
  t420 = zext<?>(v5914)
  t421 = (extract<31:0>(v5892) & extract<31:0>(v6014))
  t422 = extract<63:56>(v6017)
  t423 = extract<55:48>(v6017)
  t424 = extract<47:40>(v6017)
  t425 = extract<39:32>(v6017)
  t426 = extract<31:24>(v6016)
  t427 = extract<23:16>(v6016)
  t428 = extract<15:8>(v6016)
  t429 = (v6553 - v6560)
  t430 = (extract<31:0>(v6588) & extract<31:0>(v6502))
  t431 = extract<63:56>(v6631)
  t432 = extract<55:48>(v6631)
  t433 = extract<47:40>(v6631)
  t434 = extract<39:32>(v6631)
  t435 = extract<31:24>(v6630)
  t436 = extract<23:16>(v6630)
  t437 = extract<15:8>(v6630)
  t438 = extract<63:56>(v6684)
  t439 = extract<55:48>(v6684)
  t440 = extract<47:40>(v6684)
  t441 = extract<39:32>(v6684)
  t442 = extract<31:24>(v6684)
  t443 = extract<23:16>(v6684)
  t444 = extract<15:8>(v6684)
  t445 = extract<63:56>(v7201)
  t446 = extract<55:48>(v7201)
  t447 = extract<47:40>(v7201)
  t448 = extract<39:32>(v7201)
  t449 = extract<31:24>(v7201)
  t450 = extract<23:16>(v7201)
  t451 = extract<15:8>(v7201)
  t452 = extract<63:56>(v8164)
  t453 = extract<55:48>(v8164)
  t454 = extract<47:40>(v8164)
  t455 = extract<39:32>(v8164)
  t456 = extract<31:24>(v8164)
  t457 = extract<23:16>(v8164)
  t458 = extract<15:8>(v8164)
  t459 = extract<63:56>(v8299)
  t460 = extract<55:48>(v8299)
  t461 = extract<47:40>(v8299)
  t462 = extract<39:32>(v8299)
  t463 = extract<31:24>(v8299)
  t464 = extract<23:16>(v8299)
  t465 = extract<15:8>(v8299)
  t466 = (0x1 | ((((v5899 == 0) ? 0x1 : 0x0) | 0x1) | 0x1))
  t467 = zext<?>(v8379)
  t468 = extract<63:56>(v8381)
  t469 = extract<55:48>(v8381)
  t470 = extract<47:40>(v8381)
  t471 = extract<39:32>(v8381)
  t472 = extract<31:24>(v8380)
  t473 = extract<23:16>(v8380)
  t474 = extract<15:8>(v8380)
  t475 = extract<63:56>(v8454)
  t476 = extract<55:48>(v8454)
  t477 = extract<47:40>(v8454)
  t478 = extract<39:32>(v8454)
  t479 = extract<31:24>(v8454)
  t480 = extract<23:16>(v8454)
  t481 = extract<15:8>(v8454)
  t482 = extract<63:56>(v8552)
  t483 = extract<55:48>(v8552)
  t484 = extract<47:40>(v8552)
  t485 = extract<39:32>(v8552)
  t486 = extract<31:24>(v8552)
  t487 = extract<23:16>(v8552)
  t488 = extract<15:8>(v8552)
  t489 = zext<?>(v8599)
  t490 = extract<63:56>(v8689)
  t491 = extract<55:48>(v8689)
  t492 = extract<47:40>(v8689)
  t493 = extract<39:32>(v8689)
  t494 = extract<31:24>(v8689)
  t495 = extract<23:16>(v8689)
  t496 = extract<15:8>(v8689)
  t497 = (extract<31:0>(v8747) ^ extract<31:0>(v8769))
  t498 = (0xd233392f * v8782)
  t499 = (extract<31:0>(v8806) ^ extract<31:0>(v8828))
  t500 = (0x454d2999 * v8835)
  t501 = (v8843 ^ v8790)
  t502 = (v8848 ^ 0xebfad1fd)
  t503 = (0x61809b00 + v8858)
  t504 = (v8868 + 0x48101bc3)
  t505 = (v8877 & 0x7ffff)
  t506 = (v8858 + 0x48101bc3)
  t507 = (v8908 >> 0x13)
  t508 = (v8888 - 0x9b00)
  t509 = (extract<31:0>(v8933) << 0x13)
  t510 = (v8941 | v8888)
  t511 = extract<31:0>(v9497)
  t512 = extract<31:0>((v9518 + v9482))
  t513 = extract<31:0>(v9535)
  t514 = extract<31:0>(v9525)
  t515 = extract<31:0>(v9482)
  t516 = (((extract<7:0>(v8848) ^ 0x28) + 0x17) & 0x1f)
  t517 = extract<63:56>(v9655)
  t518 = extract<55:48>(v9655)
  t519 = extract<47:40>(v9655)
  t520 = extract<39:32>(v9655)
  t521 = extract<31:24>(v9655)
  t522 = extract<23:16>(v9655)
  t523 = extract<15:8>(v9655)
  t524 = extract<63:56>(v9668)
  t525 = extract<55:48>(v9668)
  t526 = extract<47:40>(v9668)
  t527 = extract<39:32>(v9668)
  t528 = extract<31:24>(v9668)
  t529 = extract<23:16>(v9668)
  t530 = extract<15:8>(v9668)
  t531 = extract<63:56>(v9681)
  t532 = extract<55:48>(v9681)
  t533 = extract<47:40>(v9681)
  t534 = extract<39:32>(v9681)
  t535 = extract<31:24>(v9681)
  t536 = extract<23:16>(v9681)
  t537 = extract<15:8>(v9681)
  t538 = extract<63:56>(v9694)
  t539 = extract<55:48>(v9694)
  t540 = extract<47:40>(v9694)
  t541 = extract<39:32>(v9694)
  t542 = extract<31:24>(v9694)
  t543 = extract<23:16>(v9694)
  t544 = extract<15:8>(v9694)
  t545 = extract<63:56>(v9715)
  t546 = extract<55:48>(v9715)
  t547 = extract<47:40>(v9715)
  t548 = extract<39:32>(v9715)
  t549 = extract<31:24>(v9715)
  t550 = extract<23:16>(v9715)
  t551 = extract<15:8>(v9715)
  t552 = extract<31:0>(v9707)
  t553 = ((extract<7:0>((v9518 + v9482)) & 0x1f) - (((extract<7:0>(v8848) ^ 0xf6) + 0xea) & 0x1f))
  t554 = ((extract<7:0>((v9518 + v9482)) & 0x1f) - ((extract<7:0>((v9518 + v9482)) - (((extract<7:0>(v8848) ^ 0x28) + 0x17) | ((extract<7:0>(v8848) ^ 0xf6) + 0xea))) & 0x1f))
  t555 = extract<63:56>(v9217)
  t556 = extract<55:48>(v9217)
  t557 = extract<47:40>(v9217)
  t558 = extract<39:32>(v9217)
  t559 = extract<31:24>(v9217)
  t560 = extract<23:16>(v9217)
  t561 = extract<15:8>(v9217)
  t562 = extract<31:0>(v9813)
  t563 = extract<63:56>(v9381)
  t564 = extract<55:48>(v9381)
  t565 = extract<47:40>(v9381)
  t566 = extract<39:32>(v9381)
  t567 = extract<31:24>(v9381)
  t568 = extract<23:16>(v9381)
  t569 = extract<15:8>(v9381)
  t570 = extract<63:56>(v10228)
  t571 = extract<55:48>(v10228)
  t572 = extract<47:40>(v10228)
  t573 = extract<39:32>(v10228)
  t574 = extract<31:24>(v10228)
  t575 = extract<23:16>(v10228)
  t576 = extract<15:8>(v10228)
  t577 = extract<63:56>(v10340)
  t578 = extract<55:48>(v10340)
  t579 = extract<47:40>(v10340)
  t580 = extract<39:32>(v10340)
  t581 = extract<31:24>(v10340)
  t582 = extract<23:16>(v10340)
  t583 = extract<15:8>(v10340)
  t584 = extract<63:56>(v10584)
  t585 = extract<55:48>(v10584)
  t586 = extract<47:40>(v10584)
  t587 = extract<39:32>(v10584)
  t588 = extract<31:24>(v10584)
  t589 = extract<23:16>(v10584)
  t590 = extract<15:8>(v10584)
  t591 = extract<63:56>(v10792)
  t592 = extract<55:48>(v10792)
  t593 = extract<47:40>(v10792)
  t594 = extract<39:32>(v10792)
  t595 = extract<31:24>(v10792)
  t596 = extract<23:16>(v10792)
  t597 = extract<15:8>(v10792)
  t598 = extract<7:0>(v10995)
  t599 = (0x2 * extract<7:0>(v10995))
  t600 = (0x3 * extract<7:0>(v10995))
  t601 = (0x4 * extract<7:0>(v10995))
  t602 = (0x5 * extract<7:0>(v10995))
  t603 = (0x6 * extract<7:0>(v10995))
  t604 = (0x7 * extract<7:0>(v10995))
  t605 = (0x8 * extract<7:0>(v10995))
  t606 = (0x9 * extract<7:0>(v10995))
  t607 = (0xa * extract<7:0>(v10995))
  t608 = (0xb * extract<7:0>(v10995))
  t609 = (0xc * extract<7:0>(v10995))
  t610 = (0xd * extract<7:0>(v10995))
  t611 = (0xe * extract<7:0>(v10995))
  t612 = (0xf * extract<7:0>(v10995))
  t613 = (0x10 * extract<7:0>(v10995))
  t614 = (0x11 * extract<7:0>(v10995))
  t615 = (0x12 * extract<7:0>(v10995))
  t616 = (0x13 * extract<7:0>(v10995))
  t617 = (0x14 * extract<7:0>(v10995))
  t618 = (0x15 * extract<7:0>(v10995))
  t619 = (0x16 * extract<7:0>(v10995))
  t620 = (0x17 * extract<7:0>(v10995))
  t621 = (0x18 * extract<7:0>(v10995))
  t622 = (0x19 * extract<7:0>(v10995))
  t623 = (0x1a * extract<7:0>(v10995))
  t624 = (0x1b * extract<7:0>(v10995))
  t625 = (0x1c * extract<7:0>(v10995))
  t626 = (0x1d * extract<7:0>(v10995))
  t627 = (0x1e * extract<7:0>(v10995))
  t628 = (0x1f * extract<7:0>(v10995))
  t629 = (0x20 * extract<7:0>(v10995))
  t630 = (0x21 * extract<7:0>(v10995))
  t631 = (0x22 * extract<7:0>(v10995))
  t632 = (0x23 * extract<7:0>(v10995))
  t633 = (0x24 * extract<7:0>(v10995))
  t634 = (0x25 * extract<7:0>(v10995))
  t635 = (0x26 * extract<7:0>(v10995))
  t636 = (0x27 * extract<7:0>(v10995))
  t637 = (0x28 * extract<7:0>(v10995))
  t638 = (0x29 * extract<7:0>(v10995))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413f7d71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424c4a4b: mov rbp, rsp
    rbp = v2770;

    // 0x1424c4a5a: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1424c4a62: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1424c4a6a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1424c4a72: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1424c4ac6: mov r13, rdi
    r13 = v2842;

    // 0x1424c4acc: add rcx, rsi
    rcx = v2878;

    // 0x1424c4ad9: mov rax, r8
    rax = v2798;

    // 0x1424c4ae2: mov rsi, r8
    rsi = v2798;

    // 0x1424c4af5: mov rbx, r8
    rbx = v2798;

    // 0x1424c4aff: add rsi, rdx
    rsi = v2932;

    // 0x1424c4b0c: mov r9, r15
    r9 = v2794;

    // 0x1424c4b0f: and r9, r8
    r9 = t1;

    // 0x1424c4b15: mov rdi, rsi
    rdi = v2949;

    // 0x1424c4b20: add rsi, rax
    rsi = v2968;

    // 0x1424c4b25: mov r10, rsi
    r10 = v2989;

    // 0x1424c4b2b: add r10, r10
    r10 = v3007;

    // 0x1424c4b2e: lea rax, [rsi + r15]
    rax = v2794;

    // 0x1424c4b39: mov rdx, rax
    rdx = v3022;

    // 0x1424c4b3c: sub rax, r10
    rax = v3022;

    // 0x1424c4b42: mov r10, rsi
    r10 = v2989;

    // 0x1424c4b4c: mov rdi, r15
    rdi = v2794;

    // 0x1424c4b4f: shr rdi, 0x26
    rdi = t2;

    // 0x1424c4b59: and rdx, r8
    rdx = t3;

    // 0x1424c4b5c: mov rdi, r15
    rdi = v2794;

    // 0x1424c4b5f: shr rdi, 0x27
    rdi = t4;

    // 0x1424c4b66: adc r10d, edi
    r10 = t5;

    // 0x1424c4b69: and rax, r8
    rax = t6;

    // 0x1424c4b6f: sbb r10d, esi
    r10 = t5;

    // 0x1424c4b72: shl r10, 0x27
    r10 = t7;

    // 0x1424c4b76: or r10, rax
    r10 = t8;

    // 0x1424c4b8a: mov rdi, r13
    rdi = v2876;

    // 0x1424c4ba9: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1424c4bb8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424c4bc3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424c4bcc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424c4bd8: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1424c4be7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1424c4c02: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1424c4c20: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1424c4c2f: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1424c4c3b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1424c4c5c: mov rcx, r14
    rcx = v2796;

    // 0x1424c4caa: mov rax, rcx
    rax = v3490;

    // 0x1424c4d17: mov r10, rcx
    r10 = v3638;

    // 0x1424c4d1a: mov r15, rcx
    r15 = v3638;

    // 0x1424c4d1d: xor r10, r8
    r10 = v3640;

    // 0x1424c4d24: mov rcx, r10
    rcx = v3653;

    // 0x1424c4d2b: mov rdx, r10
    rdx = v3653;

    // 0x1424c4d4b: mov r10, r15
    r10 = v3644;

    // 0x1424c4d4e: mov r12, r15
    r12 = v3644;

    // 0x1424c4d51: xor r10, r8
    r10 = v3707;

    // 0x1424c4d58: mov rcx, r10
    rcx = v3720;

    // 0x1424c4d5f: mov rax, r10
    rax = v3720;

    // 0x1424c4d81: xor r15, r8
    r15 = v3767;

    // 0x1424c4d88: mov rcx, r15
    rcx = v3787;

    // 0x1424c4d8f: mov r10, r15
    r10 = v3787;

    // 0x1424c4dca: mov r10, r12
    r10 = v3711;

    // 0x1424c4dcd: xor r10, r8
    r10 = v3859;

    // 0x1424c4dd4: mov rcx, r10
    rcx = v3870;

    // 0x1424c4ddb: mov r15, r10
    r15 = v3870;

    // 0x1424c4e2c: add r12, r13
    r12 = v3970;

    // 0x1424c4ee0: add rsi, rdx
    rsi = v4235;

    // 0x1424c4ef5: mov r9, rsi
    r9 = v4254;

    // 0x1424c5068: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3370;

    // 0x1424c506f: imul rax, rdi
    rax = t9;

    // 0x1424c507a: mov rcx, r10
    rcx = v4913;

    // 0x1424c507d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3292;

    // 0x1424c5081: sub rcx, r8
    rcx = t10;

    // 0x1424c5084: add rcx, rax
    rcx = t11;

    // 0x1424c5091: mov r15, qword ptr [rbp - 0x90]
    r15 = v2800;

    // 0x1424c509b: sub rcx, rax
    rcx = t12;

    // 0x1424c50a8: add rdx, rcx
    rdx = t13;

    // 0x1424c50ab: mov rcx, r8
    rcx = v4917;

    // 0x1424c50b2: sub rcx, r14
    rcx = t14;

    // 0x1424c50b5: add rcx, rax
    rcx = t15;

    // 0x1424c50c6: imul r13, rdi
    r13 = t16;

    // 0x1424c50ca: add rcx, r13
    rcx = t17;

    // 0x1424c50d7: add rax, rcx
    rax = t18;

    // 0x1424c50da: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3985;

    // 0x1424c50e2: add rax, rdx
    rax = v5002;

    // 0x1424c50e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3185;

    // 0x1424c50ed: mov r8, qword ptr [rbp - 0x38]
    r8 = v4012;

    // 0x1424c50f1: mov r9, qword ptr [rbp - 0x68]
    r9 = v3644;

    // 0x1424c5106: mov rdx, r8
    rdx = v5030;

    // 0x1424c5117: or rdx, rcx
    rdx = v5038;

    // 0x1424c511a: mov r9, r10
    r9 = v4913;

    // 0x1424c511d: sub r9, rdx
    r9 = v5084;

    // 0x1424c5120: mov r8, r14
    r8 = v4966;

    // 0x1424c512a: mov r14, rdi
    r14 = v5010;

    // 0x1424c512d: add r9, rdx
    r9 = v5096;

    // 0x1424c5134: mov r10, rbx
    r10 = v5024;

    // 0x1424c5158: mov r11, r8
    r11 = v5094;

    // 0x1424c51e8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3490;

    // 0x1424c51ec: mov rcx, rdi
    rcx = v5440;

    // 0x1424c5210: mov r12, r14
    r12 = v5108;

    // 0x1424c5217: add rbx, rdx
    rbx = v5472;

    // 0x1424c521a: mov r14, r10
    r14 = v5122;

    // 0x1424c5268: mov rdx, r13
    rdx = v4988;

    // 0x1424c526b: xor rdx, rax
    rdx = t19;

    // 0x1424c526e: imul rdx, rax
    rdx = t20;

    // 0x1424c5272: mov rcx, rdx
    rcx = v5616;

    // 0x1424c5275: shr rcx, 0x3c
    rcx = t21;

    // 0x1424c5279: mov r10, rdx
    r10 = v5616;

    // 0x1424c527c: shr r10, 0x20
    r10 = t22;

    // 0x1424c5280: shr r10, cl
    r10 = t23;

    // 0x1424c5290: xor r10, rdx
    r10 = t24;

    // 0x1424c5293: imul r10, rax
    r10 = t25;

    // 0x1424c52a1: mov rdx, r13
    rdx = v4988;

    // 0x1424c52a4: xor rdx, rax
    rdx = t26;

    // 0x1424c52a7: imul rdx, rax
    rdx = t27;

    // 0x1424c52ab: mov rcx, rdx
    rcx = v5677;

    // 0x1424c52ae: shr rcx, 0x3c
    rcx = t28;

    // 0x1424c52b2: mov rdi, rdx
    rdi = v5677;

    // 0x1424c52b5: shr rdi, 0x20
    rdi = t29;

    // 0x1424c52b9: shr rdi, cl
    rdi = t30;

    // 0x1424c52bc: xor rdi, rdx
    rdi = t31;

    // 0x1424c52bf: imul rdi, rax
    rdi = t32;

    // 0x1424c52c3: xor rdi, r10
    rdi = t33;

    // 0x1424c52d0: xor rax, rdi
    rax = t34;

    // 0x1424c52dd: mov r8, r13
    r8 = v4988;

    // 0x1424c52e7: xor r8, rdi
    r8 = t35;

    // 0x1424c52ea: imul r8, rdi
    r8 = t36;

    // 0x1424c52ee: mov rcx, r8
    rcx = v5755;

    // 0x1424c52f1: shr rcx, 0x3c
    rcx = t37;

    // 0x1424c52f5: mov rdx, r8
    rdx = v5755;

    // 0x1424c52f8: shr rdx, 0x20
    rdx = t38;

    // 0x1424c52fc: shr rdx, cl
    rdx = t39;

    // 0x1424c52ff: xor rdx, r8
    rdx = t40;

    // 0x1424c5302: imul rdx, rdi
    rdx = t41;

    // 0x1424c5306: xor rdx, r10
    rdx = t42;

    // 0x1424c5313: xor r13, rdi
    r13 = t43;

    // 0x1424c5316: imul r13, rdi
    r13 = t44;

    // 0x1424c531a: mov rcx, r13
    rcx = v5811;

    // 0x1424c531d: shr rcx, 0x3c
    rcx = t45;

    // 0x1424c5321: mov r9, r13
    r9 = v5811;

    // 0x1424c5324: shr r9, 0x20
    r9 = t46;

    // 0x1424c5328: shr r9, cl
    r9 = t47;

    // 0x1424c5335: xor rcx, rdx
    rcx = t48;

    // 0x1424c5338: or rcx, rax
    rcx = t49;

    // 0x1424c533b: xor r9, r13
    r9 = t50;

    // 0x1424c533e: imul r9, rdi
    r9 = t51;

    // 0x1424c5342: xor r9, r10
    r9 = t52;

    // 0x1424c5351: xor rax, r9
    rax = t53;

    // 0x1424c5354: sete dl
    rdx = t54;

    // 0x1424c5357: mov r13, rdx
    r13 = v5890;

    // 0x1424c535a: or rax, rcx
    rax = t55;

    // 0x1424c535d: setne al
    rax = t56;

    // 0x1424c5363: or al, r12b
    rax = t56;

    // 0x1424c5366: movzx eax, al
    rax = t57;

    // 0x1424c5369: imul rax, rsi
    rax = t58;

    // 0x1424c536d: add rax, qword ptr [rbp - 0x28]
    rax = t59;

    // 0x1424c5371: mov rdi, rax
    rdi = v5922;

    // 0x1424c537e: mov r8, r15
    r8 = v4937;

    // 0x1424c5384: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3292;

    // 0x1424c538f: sub rsi, rax
    rsi = t60;

    // 0x1424c5392: add rdx, rsi
    rdx = t61;

    // 0x1424c539f: add r15, rdx
    r15 = t62;

    // 0x1424c53aa: mov rdx, rax
    rdx = v5945;

    // 0x1424c53b9: sete dil
    rdi = t63;

    // 0x1424c53bd: and r13d, edi
    r13 = t64;

    // 0x1424c53c0: mov r9, r13
    r9 = v6017;

    // 0x1424c53d4: add rcx, rsi
    rcx = t65;

    // 0x1424c53e1: add r13, rcx
    r13 = t66;

    // 0x1424c53e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2796;

    // 0x1424c5425: mov rcx, r9
    rcx = v6024;

    // 0x1424c5428: or rcx, r12
    rcx = v6128;

    // 0x1424c542b: mov r9, r15
    r9 = v5965;

    // 0x1424c542e: imul r9, rcx
    r9 = t67;

    // 0x1424c5432: imul r13, rcx
    r13 = t68;

    // 0x1424c5436: imul r11, rcx
    r11 = t69;

    // 0x1424c543a: imul rax, rcx
    rax = t70;

    // 0x1424c543e: mov r15, rax
    r15 = v6151;

    // 0x1424c5441: add r9, rdx
    r9 = t71;

    // 0x1424c5444: add r13, rdx
    r13 = t72;

    // 0x1424c5447: add r11, rdx
    r11 = t73;

    // 0x1424c5454: mov rax, qword ptr [rbp - 0x48]
    rax = v3357;

    // 0x1424c5458: mov r14, rax
    r14 = v6183;

    // 0x1424c545b: xor r14, r8
    r14 = t74;

    // 0x1424c545e: imul r14, r8
    r14 = t75;

    // 0x1424c5462: mov rcx, r14
    rcx = v6194;

    // 0x1424c5465: shr rcx, 0x3c
    rcx = t76;

    // 0x1424c5469: mov rdi, r14
    rdi = v6194;

    // 0x1424c546c: shr rdi, 0x20
    rdi = t77;

    // 0x1424c5470: shr rdi, cl
    rdi = t78;

    // 0x1424c5473: add r15, rdx
    r15 = t79;

    // 0x1424c5476: mov rsi, r15
    rsi = v6223;

    // 0x1424c5479: xor rdi, r14
    rdi = t80;

    // 0x1424c547c: imul rdi, r8
    rdi = t81;

    // 0x1424c548a: mov r14, rax
    r14 = v6183;

    // 0x1424c548d: xor r14, rdx
    r14 = t82;

    // 0x1424c5490: imul r14, rdx
    r14 = t83;

    // 0x1424c5494: mov rcx, r14
    rcx = v6255;

    // 0x1424c5497: shr rcx, 0x3c
    rcx = t84;

    // 0x1424c549b: mov r8, r14
    r8 = v6255;

    // 0x1424c549e: shr r8, 0x20
    r8 = t85;

    // 0x1424c54a2: shr r8, cl
    r8 = t86;

    // 0x1424c54a5: xor r8, r14
    r8 = t87;

    // 0x1424c54a8: imul r8, rdx
    r8 = t88;

    // 0x1424c54ac: xor rdi, r8
    rdi = t89;

    // 0x1424c54b9: add rdx, rdi
    rdx = t90;

    // 0x1424c54c6: mov r15, rax
    r15 = v6183;

    // 0x1424c54c9: xor r15, r14
    r15 = t91;

    // 0x1424c54cc: imul r15, r14
    r15 = t92;

    // 0x1424c54d0: mov rcx, r15
    rcx = v6323;

    // 0x1424c54d3: shr rcx, 0x3c
    rcx = t93;

    // 0x1424c54d7: mov rdi, r15
    rdi = v6323;

    // 0x1424c54da: shr rdi, 0x20
    rdi = t94;

    // 0x1424c54de: shr rdi, cl
    rdi = t95;

    // 0x1424c54e1: xor rdi, r15
    rdi = t96;

    // 0x1424c54e4: imul rdi, r14
    rdi = t97;

    // 0x1424c54e8: xor rdi, r8
    rdi = t98;

    // 0x1424c54f5: mov r15, rax
    r15 = v6183;

    // 0x1424c54f8: xor r15, r14
    r15 = t99;

    // 0x1424c54fb: imul r15, r14
    r15 = t100;

    // 0x1424c54ff: mov rcx, r15
    rcx = v6381;

    // 0x1424c5502: shr rcx, 0x3c
    rcx = t101;

    // 0x1424c5506: mov r12, r15
    r12 = v6381;

    // 0x1424c5509: shr r12, 0x20
    r12 = t102;

    // 0x1424c550d: shr r12, cl
    r12 = t103;

    // 0x1424c551a: xor rcx, rdi
    rcx = t104;

    // 0x1424c551d: xor r12, r15
    r12 = t105;

    // 0x1424c5520: imul r12, r14
    r12 = t106;

    // 0x1424c5524: xor r12, r8
    r12 = t107;

    // 0x1424c5531: xor rdi, r12
    rdi = t108;

    // 0x1424c5534: mov r14, qword ptr [rbp - 0x20]
    r14 = v3185;

    // 0x1424c5550: mov rsi, r14
    rsi = v6446;

    // 0x1424c5556: or rdi, rcx
    rdi = t109;

    // 0x1424c5559: sete r14b
    r14 = t110;

    // 0x1424c5567: xor rax, rdi
    rax = t111;

    // 0x1424c556a: imul rax, rdi
    rax = t112;

    // 0x1424c556e: mov rcx, rax
    rcx = v6513;

    // 0x1424c5571: shr rcx, 0x3c
    rcx = t113;

    // 0x1424c5575: mov r15, rax
    r15 = v6513;

    // 0x1424c5578: shr r15, 0x20
    r15 = t114;

    // 0x1424c557c: shr r15, cl
    r15 = t115;

    // 0x1424c557f: xor r15, rax
    r15 = t116;

    // 0x1424c5582: imul r15, rdi
    r15 = t117;

    // 0x1424c5586: xor r15, r8
    r15 = t118;

    // 0x1424c5598: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5579;

    // 0x1424c55a4: sete al
    rax = t119;

    // 0x1424c55b1: mov r8, qword ptr [rbp - 0x88]
    r8 = v4988;

    // 0x1424c55b8: xor r8, rdi
    r8 = t120;

    // 0x1424c55bb: imul r8, rdi
    r8 = t121;

    // 0x1424c55bf: mov rcx, r8
    rcx = v6601;

    // 0x1424c55c2: shr rcx, 0x3c
    rcx = t122;

    // 0x1424c55c6: mov r15, r8
    r15 = v6601;

    // 0x1424c55c9: shr r15, 0x20
    r15 = t123;

    // 0x1424c55cd: shr r15, cl
    r15 = t124;

    // 0x1424c55d0: and eax, r14d
    rax = t125;

    // 0x1424c55da: imul rdx, rax
    rdx = t126;

    // 0x1424c55e8: sub rbx, rdx
    rbx = t127;

    // 0x1424c55f0: add rbx, rcx
    rbx = t128;

    // 0x1424c55f3: xor r15, r8
    r15 = t129;

    // 0x1424c55f6: imul r15, rdi
    r15 = t130;

    // 0x1424c55fa: xor r15, r10
    r15 = t131;

    // 0x1424c5606: add rbx, rdx
    rbx = v6649;

    // 0x1424c5609: mov rcx, r15
    rcx = v6684;

    // 0x1424c560c: sub rcx, rbx
    rcx = t132;

    // 0x1424c5619: add r14, rcx
    r14 = t133;

    // 0x1424c561c: mov rax, qword ptr [rbp - 0x28]
    rax = v5973;

    // 0x1424c562e: mov rdi, rax
    rdi = v6736;

    // 0x1424c5631: mov r9, rax
    r9 = v6736;

    // 0x1424c563b: mov rcx, rdi
    rcx = v6751;

    // 0x1424c5642: mov rax, rdi
    rax = v6751;

    // 0x1424c5656: mov r10, r9
    r10 = v6742;

    // 0x1424c5660: mov rcx, r10
    rcx = v6791;

    // 0x1424c5667: mov r15, r10
    r15 = v6791;

    // 0x1424c567f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6017;

    // 0x1424c56b0: mov r8, r9
    r8 = v6742;

    // 0x1424c56ba: mov rcx, r8
    rcx = v6907;

    // 0x1424c56c1: mov r10, r8
    r10 = v6907;

    // 0x1424c56c8: shr r10, cl
    r10 = v6922;

    // 0x1424c56f6: mov r10, r9
    r10 = v6742;

    // 0x1424c5707: mov rcx, r10
    rcx = v6999;

    // 0x1424c570e: mov r12, r10
    r12 = v6999;

    // 0x1424c5733: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6448;

    // 0x1424c5745: mov r13, r10
    r13 = v7056;

    // 0x1424c5756: mov r10, rcx
    r10 = v7078;

    // 0x1424c5763: mov rdi, r9
    rdi = v6742;

    // 0x1424c576d: mov rcx, rdi
    rcx = v7098;

    // 0x1424c5774: mov r11, rdi
    r11 = v7098;

    // 0x1424c577b: shr r11, cl
    r11 = v7113;

    // 0x1424c5792: mov rax, qword ptr [rbp - 0x90]
    rax = v2800;

    // 0x1424c57a7: add r14, rbx
    r14 = v6706;

    // 0x1424c57aa: add r11, qword ptr [rbp - 0x70]
    r11 = t134;

    // 0x1424c57b5: mov rax, r11
    rax = v7201;

    // 0x1424c57b8: sub rax, r14
    rax = t135;

    // 0x1424c57c5: add rdx, rax
    rdx = t136;

    // 0x1424c57d6: mov rdi, r8
    rdi = v7062;

    // 0x1424c57e0: mov rcx, rdi
    rcx = v7255;

    // 0x1424c57e7: mov r10, rdi
    r10 = v7255;

    // 0x1424c57fb: sub rax, r14
    rax = t137;

    // 0x1424c57fe: sub rax, rdx
    rax = v7286;

    // 0x1424c5812: mov r11, r8
    r11 = v7062;

    // 0x1424c581c: mov rcx, r11
    rcx = v7324;

    // 0x1424c5823: mov rsi, r11
    rsi = v7324;

    // 0x1424c5841: mov r11, r8
    r11 = v7062;

    // 0x1424c584b: mov rcx, r11
    rcx = v7382;

    // 0x1424c5852: mov rbx, r11
    rbx = v7382;

    // 0x1424c5880: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3985;

    // 0x1424c5886: mov r9, qword ptr [rbp - 0x20]
    r9 = v3185;

    // 0x1424c58af: mov r11, r8
    r11 = v7062;

    // 0x1424c58b9: mov rcx, r11
    rcx = v7508;

    // 0x1424c58c0: mov r12, r11
    r12 = v7508;

    // 0x1424c58ca: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6471;

    // 0x1424c590b: mov rcx, r8
    rcx = v7606;

    // 0x1424c5912: mov rdi, r8
    rdi = v7606;

    // 0x1424c5933: mov rcx, rdi
    rcx = v7655;

    // 0x1424c5936: sub rcx, r14
    rcx = t138;

    // 0x1424c5939: sub rcx, rdx
    rcx = v7675;

    // 0x1424c593c: sub rcx, rax
    rcx = v7683;

    // 0x1424c5949: add rsi, rcx
    rsi = t139;

    // 0x1424c5956: mov r15, qword ptr [rbp - 0x38]
    r15 = v4012;

    // 0x1424c595a: mov r8, r15
    r8 = v7711;

    // 0x1424c595d: xor r8, r11
    r8 = v7709;

    // 0x1424c5964: mov rcx, r8
    rcx = v7722;

    // 0x1424c596b: mov r9, r8
    r9 = v7722;

    // 0x1424c5982: mov r12, r15
    r12 = v7711;

    // 0x1424c5985: xor r12, rbx
    r12 = v7758;

    // 0x1424c598c: mov rcx, r12
    rcx = v7769;

    // 0x1424c5993: mov r8, r12
    r8 = v7769;

    // 0x1424c59c9: mov r11, r15
    r11 = v7711;

    // 0x1424c59cc: xor r11, r9
    r11 = v7836;

    // 0x1424c59d3: mov rcx, r11
    rcx = v7847;

    // 0x1424c59da: mov r12, r11
    r12 = v7847;

    // 0x1424c5a09: mov r12, r15
    r12 = v7711;

    // 0x1424c5a0c: xor r12, r11
    r12 = v7906;

    // 0x1424c5a13: mov rcx, r12
    rcx = v7917;

    // 0x1424c5a1a: mov r13, r12
    r13 = v7917;

    // 0x1424c5a45: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7460;

    // 0x1424c5a55: mov r12, r11
    r12 = v7996;

    // 0x1424c5a62: mov r11, r15
    r11 = v7711;

    // 0x1424c5a65: xor r11, r9
    r11 = v8005;

    // 0x1424c5a6c: mov rcx, r11
    rcx = v8016;

    // 0x1424c5a73: mov rbx, r11
    rbx = v8016;

    // 0x1424c5a8e: mov rcx, rbx
    rcx = v8056;

    // 0x1424c5a91: sub rcx, r14
    rcx = t140;

    // 0x1424c5a94: sub rcx, rdx
    rcx = v8076;

    // 0x1424c5a97: sub rcx, rax
    rcx = v8084;

    // 0x1424c5a9a: sub rcx, rsi
    rcx = v8092;

    // 0x1424c5aa7: add r8, rcx
    r8 = t141;

    // 0x1424c5aaa: add r14, qword ptr [rbp - 0x98]
    r14 = t142;

    // 0x1424c5ab1: add r14, rdx
    r14 = v8118;

    // 0x1424c5ab4: add r14, rax
    r14 = v8126;

    // 0x1424c5ab7: add r14, rsi
    r14 = v8134;

    // 0x1424c5ac4: add r14, rax
    r14 = t143;

    // 0x1424c5acb: add r14, r8
    r14 = v8152;

    // 0x1424c5adc: mov r8, qword ptr [rbp - 0x80]
    r8 = v3253;

    // 0x1424c5ae0: imul rax, r8
    rax = t144;

    // 0x1424c5ae4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3292;

    // 0x1424c5ae8: sub r8, rdx
    r8 = t145;

    // 0x1424c5aeb: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6631;

    // 0x1424c5af2: mov rcx, r13
    rcx = v8201;

    // 0x1424c5af5: or rcx, qword ptr [rbp - 0x30]
    rcx = v8203;

    // 0x1424c5af9: mov r11, qword ptr [rbp - 0x10]
    r11 = v6844;

    // 0x1424c5afd: or rcx, r11
    rcx = v8205;

    // 0x1424c5b00: mov r9, rdi
    r9 = v7978;

    // 0x1424c5b03: or rcx, rdi
    rcx = v8214;

    // 0x1424c5b06: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7134;

    // 0x1424c5b0a: or rcx, rdi
    rcx = v8223;

    // 0x1424c5b0d: imul rcx, r8
    rcx = t146;

    // 0x1424c5b11: sub rax, rdx
    rax = t147;

    // 0x1424c5b14: add rdx, rcx
    rdx = t148;

    // 0x1424c5b17: sub rax, rcx
    rax = t149;

    // 0x1424c5b1a: sub r8, rcx
    r8 = t150;

    // 0x1424c5b21: add rdx, rax
    rdx = v8251;

    // 0x1424c5b24: sub r8, rax
    r8 = v8267;

    // 0x1424c5b2b: add r8, rdx
    r8 = v8279;

    // 0x1424c5b35: mov al, byte ptr [rbp - 4]
    rax = t151;

    // 0x1424c5b38: or al, bl
    rax = t152;

    // 0x1424c5b3a: or al, byte ptr [rbp - 1]
    rax = t153;

    // 0x1424c5b3d: mov r8b, byte ptr [rbp - 2]
    r8 = t154;

    // 0x1424c5b41: or r8b, byte ptr [rbp - 3]
    r8 = t154;

    // 0x1424c5b45: or r8b, al
    r8 = t155;

    // 0x1424c5b52: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6742;

    // 0x1424c5b5d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3266;

    // 0x1424c5b64: add rdx, rax
    rdx = t156;

    // 0x1424c5b6a: or cl, r8b
    rcx = t157;

    // 0x1424c5b6d: movzx ecx, cl
    rcx = t158;

    // 0x1424c5b74: or rcx, r10
    rcx = v8381;

    // 0x1424c5b7b: imul rcx, rdx
    rcx = t159;

    // 0x1424c5b91: add r15, rax
    r15 = v8356;

    // 0x1424c5b94: add r14, rcx
    r14 = t160;

    // 0x1424c5b97: sub r15, rcx
    r15 = t161;

    // 0x1424c5b9e: add r15, r14
    r15 = v8434;

    // 0x1424c5ba5: mov rax, qword ptr [rbp - 0xd0]
    rax = v7577;

    // 0x1424c5bb8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3985;

    // 0x1424c5bcd: mov rdi, r12
    rdi = v8003;

    // 0x1424c5bde: mov rax, qword ptr [rbp - 0x128]
    rax = v2794;

    // 0x1424c5be5: imul rcx, rax
    rcx = t162;

    // 0x1424c5bed: add rcx, rax
    rcx = v8542;

    // 0x1424c5bfe: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2796;

    // 0x1424c5c06: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3279;

    // 0x1424c5c0d: sub rax, rdx
    rax = t163;

    // 0x1424c5c1a: add rcx, rax
    rcx = t164;

    // 0x1424c5c1d: movzx eax, r8b
    rax = t165;

    // 0x1424c5c24: mov r15, r11
    r15 = v8212;

    // 0x1424c5c27: or rax, r9
    rax = v8221;

    // 0x1424c5c2a: mov r12, r9
    r12 = v8221;

    // 0x1424c5c3f: sub rcx, rdx
    rcx = t166;

    // 0x1424c5c42: sub rcx, rax
    rcx = v8631;

    // 0x1424c5c4f: add rsi, rcx
    rsi = t167;

    // 0x1424c5c56: add rsi, rax
    rsi = v8621;

    // 0x1424c5c59: add rdx, rsi
    rdx = v8579;

    // 0x1424c5c63: add rsi, rdx
    rsi = v8669;

    // 0x1424c5c6a: mov r14, qword ptr [rbp - 0x118]
    r14 = v2798;

    // 0x1424c5c71: mov r10, r14
    r10 = v8708;

    // 0x1424c5c74: mov rax, qword ptr [rbp - 0x130]
    rax = v3154;

    // 0x1424c5c7b: sub r10, rax
    r10 = t168;

    // 0x1424c5c7e: imul r10, r13
    r10 = t169;

    // 0x1424c5c82: add r10, rax
    r10 = t170;

    // 0x1424c5c8f: mov r8, qword ptr [rbp - 0x88]
    r8 = v4988;

    // 0x1424c5c96: mov rdx, r8
    rdx = v8736;

    // 0x1424c5c99: xor rdx, rsi
    rdx = t171;

    // 0x1424c5c9c: imul rdx, rsi
    rdx = t172;

    // 0x1424c5ca0: mov rcx, rdx
    rcx = v8747;

    // 0x1424c5ca3: shr rcx, 0x3c
    rcx = t173;

    // 0x1424c5ca7: mov rdi, rdx
    rdi = v8747;

    // 0x1424c5caa: shr rdi, 0x20
    rdi = t174;

    // 0x1424c5cae: shr rdi, cl
    rdi = t175;

    // 0x1424c5cc0: xor edx, edi
    rdx = t176;

    // 0x1424c5cc2: imul esi, edx
    rsi = t177;

    // 0x1424c5ccf: mov rdi, r8
    rdi = v8736;

    // 0x1424c5cd2: xor rdi, r11
    rdi = t178;

    // 0x1424c5cd5: imul rdi, r11
    rdi = t179;

    // 0x1424c5cd9: mov rcx, rdi
    rcx = v8806;

    // 0x1424c5cdc: shr rcx, 0x3c
    rcx = t180;

    // 0x1424c5ce0: mov r8, rdi
    r8 = v8806;

    // 0x1424c5ce3: shr r8, 0x20
    r8 = t181;

    // 0x1424c5ce7: shr r8, cl
    r8 = t182;

    // 0x1424c5cea: xor edi, r8d
    rdi = t183;

    // 0x1424c5ced: imul r11d, edi
    r11 = t184;

    // 0x1424c5cf1: xor r11d, esi
    r11 = t185;

    // 0x1424c5cf4: mov edi, r11d
    rdi = t185;

    // 0x1424c5cf7: xor edi, 0xebfad1fd
    rdi = t186;

    // 0x1424c5cfd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5500;

    // 0x1424c5d04: add ecx, edi
    rcx = t187;

    // 0x1424c5d06: add ecx, 0x48101bc3
    rcx = t188;

    // 0x1424c5d11: and ecx, edx
    rcx = t189;

    // 0x1424c5d13: sub rax, r10
    rax = t190;

    // 0x1424c5d1b: add edi, 0x48101bc3
    rdi = t191;

    // 0x1424c5d21: shr edi, 0x13
    rdi = t192;

    // 0x1424c5d2a: adc di, word ptr [rbp - 0xa0]
    rdi = t193;

    // 0x1424c5d31: shl edi, 0x13
    rdi = t194;

    // 0x1424c5d34: or edi, ecx
    rdi = t195;

    // 0x1424c5d40: imul rsi, rdi
    rsi = t196;

    // 0x1424c5d4e: imul r8, rdi
    r8 = t197;

    // 0x1424c5d5c: imul rcx, rdi
    rcx = t198;

    // 0x1424c5d6a: mov rdx, r14
    rdx = v8708;

    // 0x1424c5d7f: sub rsi, r10
    rsi = t199;

    // 0x1424c5d82: sub r8, r10
    r8 = t200;

    // 0x1424c5d85: sub r9, r10
    r9 = t201;

    // 0x1424c5d88: sub rcx, r10
    rcx = t202;

    // 0x1424c5d8b: sub r14, r10
    r14 = t201;

    // 0x1424c5d8e: add r10, rax
    r10 = v8726;

    // 0x1424c5d91: sub rsi, rax
    rsi = v8989;

    // 0x1424c5d94: sub r8, rax
    r8 = v8997;

    // 0x1424c5d97: sub r9, rax
    r9 = v9005;

    // 0x1424c5d9a: sub rcx, rax
    rcx = v9013;

    // 0x1424c5d9d: sub r14, rax
    r14 = v9021;

    // 0x1424c5da0: mov rax, r15
    rax = v8610;

    // 0x1424c5da7: add r10, rsi
    r10 = v9029;

    // 0x1424c5daa: sub r8, rsi
    r8 = v9045;

    // 0x1424c5dad: sub r9, rsi
    r9 = v9053;

    // 0x1424c5db0: sub rcx, rsi
    rcx = v9061;

    // 0x1424c5db3: sub r14, rsi
    r14 = v9069;

    // 0x1424c5db6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7134;

    // 0x1424c5dbe: add r10, r8
    r10 = v9083;

    // 0x1424c5dc1: sub r9, r8
    r9 = v9099;

    // 0x1424c5dc4: sub rcx, r8
    rcx = v9107;

    // 0x1424c5dc7: sub r14, r8
    r14 = v9115;

    // 0x1424c5dce: add r10, r9
    r10 = v9129;

    // 0x1424c5dd1: sub rcx, r9
    rcx = v9145;

    // 0x1424c5dd4: sub r14, r9
    r14 = v9153;

    // 0x1424c5dd7: mov r15, qword ptr [rbp - 0x18]
    r15 = v7637;

    // 0x1424c5ddf: add r10, rcx
    r10 = v9165;

    // 0x1424c5de2: sub r14, rcx
    r14 = v9181;

    // 0x1424c5de5: mov r13, qword ptr [rbp - 0x20]
    r13 = v8003;

    // 0x1424c5ded: add r14, r10
    r14 = v9195;

    // 0x1424c5df0: mov rsi, rax
    rsi = v9077;

    // 0x1424c5df3: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3305;

    // 0x1424c5e1a: add rsi, rdx
    rsi = v9227;

    // 0x1424c5e2f: add rcx, rax
    rcx = v9235;

    // 0x1424c5e32: mov r9, rdi
    r9 = v9123;

    // 0x1424c5e39: sub rax, r9
    rax = v9235;

    // 0x1424c5e3c: add rdx, rax
    rdx = v9277;

    // 0x1424c5e43: sub rcx, r9
    rcx = v9263;

    // 0x1424c5e46: sub rcx, rdx
    rcx = v9297;

    // 0x1424c5e49: add r9, rsi
    r9 = v9245;

    // 0x1424c5e4c: sub rax, rdx
    rax = v9277;

    // 0x1424c5e4f: add r9, rdx
    r9 = v9293;

    // 0x1424c5e56: sub rcx, rax
    rcx = v9305;

    // 0x1424c5e59: add r9, rax
    r9 = v9337;

    // 0x1424c5e60: add r9, rcx
    r9 = v9357;

    // 0x1424c5e6d: mov rax, qword ptr [rbp - 0x158]
    rax = v3318;

    // 0x1424c5e74: imul r12, rax
    r12 = t203;

    // 0x1424c5e7c: add r12, rax
    r12 = v9371;

    // 0x1424c5e7f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4029;

    // 0x1424c5e86: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4077;

    // 0x1424c5e8d: add rax, rdx
    rax = v9391;

    // 0x1424c5e90: mov rcx, rax
    rcx = v9393;

    // 0x1424c5e93: sub rcx, qword ptr [rbp - 0x140]
    rcx = v9401;

    // 0x1424c5eba: or rcx, rsi
    rcx = v9444;

    // 0x1424c5ecb: mov eax, r11d
    rax = t185;

    // 0x1424c5ece: xor al, 0xf6
    rax = t204;

    // 0x1424c5ed0: add al, 0xea
    rax = t205;

    // 0x1424c5ed2: xor r11b, 0x28
    r11 = t206;

    // 0x1424c5ed6: add r11b, 0x17
    r11 = t207;

    // 0x1424c5eda: mov ebx, r11d
    rbx = t208;

    // 0x1424c5edd: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4055;

    // 0x1424c5ee4: and bl, cl
    rbx = t209;

    // 0x1424c5ee6: lea esi, [r11 + rcx]
    rsi = t210;

    // 0x1424c5eea: mov r13, rcx
    r13 = v9508;

    // 0x1424c5eed: lea ecx, [rsi + rax]
    rcx = t211;

    // 0x1424c5ef0: sub cl, bl
    rcx = t212;

    // 0x1424c5ef2: mov edx, esi
    rdx = t210;

    // 0x1424c5ef4: sub sil, bl
    rsi = t213;

    // 0x1424c5ef7: mov ebx, esi
    rbx = t214;

    // 0x1424c5ef9: or sil, al
    rsi = t215;

    // 0x1424c5efc: mov r8d, ecx
    r8 = t216;

    // 0x1424c5eff: sub cl, sil
    rcx = t217;

    // 0x1424c5f02: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3331;

    // 0x1424c5f09: sub r15, rsi
    r15 = v9469;

    // 0x1424c5f15: mov rsi, r10
    rsi = v9578;

    // 0x1424c5f1b: mov edi, eax
    rdi = t218;

    // 0x1424c5f1d: and dil, 0x1f
    rdi = t219;

    // 0x1424c5f21: and dl, 0x1f
    rdx = t220;

    // 0x1424c5f24: and r8b, 0x1f
    r8 = t221;

    // 0x1424c5f28: and bl, 0x1f
    rbx = t222;

    // 0x1424c5f2b: shr r11b, 5
    r11 = t223;

    // 0x1424c5f2f: shr al, 5
    rax = t224;

    // 0x1424c5f34: seta bl
    rbx = t225;

    // 0x1424c5f3a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1424c5f41: mov r13, qword ptr [rbp - 0x60]
    r13 = v8164;

    // 0x1424c5f48: mov r13, qword ptr [rbp - 0x80]
    r13 = v8299;

    // 0x1424c5f50: mov r13, qword ptr [rbp - 0x38]
    r13 = v8454;

    // 0x1424c5f58: mov r13, qword ptr [rbp - 0x58]
    r13 = v8552;

    // 0x1424c5f63: adc r11b, 0
    r11 = t226;

    // 0x1424c5f67: mov r13, qword ptr [rbp - 0x78]
    r13 = v8689;

    // 0x1424c5f72: mov r13, rdx
    r13 = v9653;

    // 0x1424c5f75: mov edx, r11d
    rdx = t227;

    // 0x1424c5f78: sub dl, bl
    rdx = t228;

    // 0x1424c5f7a: or dl, al
    rdx = t229;

    // 0x1424c5f7f: adc r11b, al
    r11 = t230;

    // 0x1424c5f82: sub r11b, bl
    r11 = t230;

    // 0x1424c5f85: and cl, 0x1f
    rcx = t231;

    // 0x1424c5f8b: sbb r11b, dl
    r11 = t232;

    // 0x1424c5f95: shl r11b, 5
    r11 = t233;

    // 0x1424c5f99: or r11b, cl
    r11 = t234;

    // 0x1424c5f9c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4029;

    // 0x1424c5fa5: mov ecx, r11d
    rcx = t235;

    // 0x1424c5fb5: add rdi, rdx
    rdi = v9827;

    // 0x1424c5fb8: add rcx, rcx
    rcx = v9847;

    // 0x1424c5fbb: mov rax, rdi
    rax = v9854;

    // 0x1424c5fbe: sub rax, rcx
    rax = v9870;

    // 0x1424c5fe7: or rax, rcx
    rax = v9933;

    // 0x1424c5ff8: sub rdx, r10
    rdx = v9949;

    // 0x1424c5ffb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6844;

    // 0x1424c6011: mov rcx, rsi
    rcx = v9582;

    // 0x1424c6014: sub rcx, rdx
    rcx = v9973;

    // 0x1424c6017: add rcx, rdi
    rcx = v9969;

    // 0x1424c601a: mov r12, qword ptr [rbp - 0x28]
    r12 = v7134;

    // 0x1424c6022: add rcx, rdx
    rcx = v9963;

    // 0x1424c6033: sub rsi, rcx
    rsi = v9582;

    // 0x1424c6036: add rsi, rdx
    rsi = v10007;

    // 0x1424c6043: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3331;

    // 0x1424c605c: add r10, rcx
    r10 = v9997;

    // 0x1424c605f: sub rax, rcx
    rax = v10031;

    // 0x1424c6062: sub rdx, rcx
    rdx = v10037;

    // 0x1424c6065: sub rax, r15
    rax = v10049;

    // 0x1424c6068: sub rdx, r15
    rdx = v10057;

    // 0x1424c6070: add r10, rax
    r10 = v10081;

    // 0x1424c6073: sub rsi, rax
    rsi = v10019;

    // 0x1424c6076: sub rdx, rax
    rdx = v10073;

    // 0x1424c6079: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7637;

    // 0x1424c6081: add r10, rsi
    r10 = v10111;

    // 0x1424c6084: sub rdx, rsi
    rdx = v10101;

    // 0x1424c6087: mov r8, qword ptr [rbp - 0x20]
    r8 = v8003;

    // 0x1424c608f: add rdx, r10
    rdx = v10115;

    // 0x1424c60a7: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3344;

    // 0x1424c60ae: imul rcx, rsi
    rcx = t236;

    // 0x1424c60b2: mov r9, qword ptr [rbp - 0x50]
    r9 = v8381;

    // 0x1424c60b6: imul r9, rsi
    r9 = t237;

    // 0x1424c60c4: imul rdx, r9
    rdx = t238;

    // 0x1424c60c8: add rdx, rcx
    rdx = t239;

    // 0x1424c60d5: imul rcx, rsi
    rcx = t240;

    // 0x1424c60d9: imul r9, rax
    r9 = t241;

    // 0x1424c60dd: add rcx, r9
    rcx = t242;

    // 0x1424c60e4: add rdx, rcx
    rdx = v10178;

    // 0x1424c60e7: sub r9, rcx
    r9 = v10192;

    // 0x1424c60ee: add r9, rdx
    r9 = v10208;

    // 0x1424c60f8: mov rax, qword ptr [rbp - 0x90]
    rax = v2800;

    // 0x1424c6103: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4988;

    // 0x1424c610a: and rcx, 0xffffffffffffff00
    rcx = t243;

    // 0x1424c6114: or rax, rcx
    rax = t244;

    // 0x1424c6121: mov r13, qword ptr [rbp - 0x30]
    r13 = v3187;

    // 0x1424c6129: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3370;

    // 0x1424c6130: add r9, r11
    r9 = v10290;

    // 0x1424c6133: mov r8, r9
    r8 = v10292;

    // 0x1424c6144: mov rsi, rdx
    rsi = v10304;

    // 0x1424c6147: sub rsi, r11
    rsi = t245;

    // 0x1424c6154: imul r11, rdi
    r11 = t246;

    // 0x1424c6158: add r11, rdx
    r11 = v10320;

    // 0x1424c6165: imul rdx, rax
    rdx = t247;

    // 0x1424c6173: imul rcx, rax
    rcx = t248;

    // 0x1424c618c: mov rdi, rbx
    rdi = v9961;

    // 0x1424c6193: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7201;

    // 0x1424c619a: sub rcx, rdi
    rcx = v10371;

    // 0x1424c61a7: add r15, rcx
    r15 = t249;

    // 0x1424c61b8: add rdx, rsi
    rdx = t250;

    // 0x1424c61c5: lea r10, [r14 + r13]
    r10 = v10405;

    // 0x1424c61d1: mov rax, r8
    rax = v10300;

    // 0x1424c61d4: add rax, rbx
    rax = v10417;

    // 0x1424c61d7: sub r11, rbx
    r11 = v10324;

    // 0x1424c61de: sub r13, r10
    r13 = v10393;

    // 0x1424c61ef: add r13, r8
    r13 = v10458;

    // 0x1424c61fa: add rbx, r12
    rbx = v10472;

    // 0x1424c61fd: sub rdx, rbx
    rdx = v10397;

    // 0x1424c6200: sub rsi, rbx
    rsi = v10310;

    // 0x1424c6203: add rsi, qword ptr [rbp - 0x38]
    rsi = t251;

    // 0x1424c6207: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7460;

    // 0x1424c620f: mov rbx, r11
    rbx = v10427;

    // 0x1424c6212: sub rbx, r12
    rbx = v10514;

    // 0x1424c6215: sub rbx, rdx
    rbx = v10516;

    // 0x1424c6218: add r12, rax
    r12 = v10419;

    // 0x1424c621b: sub rsi, rdx
    rsi = v10500;

    // 0x1424c621e: add r12, rdx
    r12 = v10532;

    // 0x1424c6221: mov r11, qword ptr [rbp - 0x18]
    r11 = v7637;

    // 0x1424c6229: sub rbx, rsi
    rbx = v10524;

    // 0x1424c622c: add r12, rsi
    r12 = v10548;

    // 0x1424c622f: mov r8, qword ptr [rbp - 0x20]
    r8 = v8003;

    // 0x1424c6237: add r12, rbx
    r12 = v10570;

    // 0x1424c623a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x1424c624c: sub r9, rax
    r9 = v10357;

    // 0x1424c6253: mov rbx, rcx
    rbx = v10508;

    // 0x1424c6256: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7655;

    // 0x1424c625d: sub rdx, rax
    rdx = v10621;

    // 0x1424c6260: sub rdx, r9
    rdx = v10623;

    // 0x1424c6270: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8056;

    // 0x1424c6277: sub rdx, rax
    rdx = v10649;

    // 0x1424c627e: sub rdx, r9
    rdx = v10651;

    // 0x1424c6281: sub rdx, rcx
    rdx = v10663;

    // 0x1424c6291: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3240;

    // 0x1424c6298: add rdi, rdx
    rdi = v10689;

    // 0x1424c629b: add rdi, r15
    rdi = v10691;

    // 0x1424c629e: add rdi, r9
    rdi = v10699;

    // 0x1424c62a1: add rdi, rcx
    rdi = v10707;

    // 0x1424c62b5: add rcx, rax
    rcx = v10725;

    // 0x1424c62c9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6684;

    // 0x1424c62cd: sub rax, rcx
    rax = t252;

    // 0x1424c62d0: add rcx, rdx
    rcx = t253;

    // 0x1424c62d3: mov rdx, rcx
    rdx = v10768;

    // 0x1424c62e0: add rcx, rdx
    rcx = t254;

    // 0x1424c62e7: add rcx, rax
    rcx = v10780;

    // 0x1424c62f1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10439;

    // 0x1424c62f5: sub rcx, r13
    rcx = v10811;

    // 0x1424c62f8: add r14, rcx
    r14 = v10405;

    // 0x1424c62ff: sub rcx, r14
    rcx = v10813;

    // 0x1424c630c: add rax, rcx
    rax = v10841;

    // 0x1424c6313: sub rcx, rax
    rcx = v10833;

    // 0x1424c6320: add rcx, rdx
    rcx = v10863;

    // 0x1424c6327: add r10, qword ptr [rbp - 0x168]
    r10 = v3221;

    // 0x1424c632e: add r10, r13
    r10 = v10877;

    // 0x1424c6331: add r10, r14
    r10 = v10885;

    // 0x1424c6334: add r10, rax
    r10 = v10893;

    // 0x1424c6337: add r10, rcx
    r10 = v10901;

    // 0x1424c6347: add rax, qword ptr [rbp - 0x60]
    rax = t255;

    // 0x1424c634b: mov r12, rsi
    r12 = v10592;

    // 0x1424c6355: pop rbp
    rbp = v2057;

    // 0x14040cedc: mov rsp, r12
    rsp = v10935;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9668;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9681;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9694;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9715;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9217;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9361;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9381;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10137;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10228;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10584;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040ceec: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dafa3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413f7d82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413f7d93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424c4a4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424c4a91: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb2f935a70f81827d;

    // 0x1424c4a94: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1424c4aa4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb2f935a70f81827e;

    // 0x1424c4af8: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2798;

    // 0x1424c4b32: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t340;
    *(uint8_t*)0x7fff001fed0e = t341;
    *(uint8_t*)0x7fff001fed0d = t342;
    *(uint8_t*)0x7fff001fed0c = t343;
    *(uint8_t*)0x7fff001fed0b = t344;
    *(uint8_t*)0x7fff001fed0a = t345;
    *(uint8_t*)0x7fff001fed09 = t346;
    *(uint64_t*)0x7fff001fed08 = v2794;

    // 0x1424c4b63: cmp rdx, r9
    *(bytes<0>*)<sym> = t347;

    // 0x1424c4b66: adc r10d, edi
    *(bytes<0>*)<sym> = t348;

    // 0x1424c4b6c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c4b79: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t349;
    *(uint8_t*)0x7fff001fed06 = t350;
    *(uint8_t*)0x7fff001fed05 = t351;
    *(uint8_t*)0x7fff001fed04 = t352;
    *(uint8_t*)0x7fff001fed03 = t353;
    *(uint8_t*)0x7fff001fed02 = t354;
    *(uint8_t*)0x7fff001fed01 = t355;
    *(uint64_t*)0x7fff001fed00 = v3154;

    // 0x1424c4b80: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x75;
    *(uint8_t*)0x7fff001feda6 = 0x16;
    *(uint8_t*)0x7fff001feda5 = 0xd4;
    *(uint8_t*)0x7fff001feda4 = 0x18;
    *(uint8_t*)0x7fff001feda3 = 0xb0;
    *(uint8_t*)0x7fff001feda2 = 0xa6;
    *(uint8_t*)0x7fff001feda1 = 0x43;
    *(uint64_t*)0x7fff001feda0 = v2800;

    // 0x1424c4b8f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3187;

    // 0x1424c4bb1: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v3221;

    // 0x1424c4bbc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0xf9;
    *(uint8_t*)0x7fff001fed9d = 0x8c;
    *(uint8_t*)0x7fff001fed9c = 0xc8;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0xf3;
    *(uint8_t*)0x7fff001fed99 = 0xb4;
    *(uint64_t*)0x7fff001fed98 = v3240;

    // 0x1424c4bc8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t356;
    *(uint8_t*)0x7fff001fedb6 = t357;
    *(uint8_t*)0x7fff001fedb5 = t358;
    *(uint8_t*)0x7fff001fedb4 = t359;
    *(uint8_t*)0x7fff001fedb3 = t360;
    *(uint8_t*)0x7fff001fedb2 = t361;
    *(uint8_t*)0x7fff001fedb1 = t362;
    *(uint64_t*)0x7fff001fedb0 = v3253;

    // 0x1424c4bd1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t363;
    *(uint8_t*)0x7fff001fed26 = t364;
    *(uint8_t*)0x7fff001fed25 = t365;
    *(uint8_t*)0x7fff001fed24 = t366;
    *(uint8_t*)0x7fff001fed23 = t367;
    *(uint8_t*)0x7fff001fed22 = t368;
    *(uint8_t*)0x7fff001fed21 = t369;
    *(uint64_t*)0x7fff001fed20 = v3266;

    // 0x1424c4be0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t370;
    *(uint8_t*)0x7fff001fed16 = t371;
    *(uint8_t*)0x7fff001fed15 = t372;
    *(uint8_t*)0x7fff001fed14 = t373;
    *(uint8_t*)0x7fff001fed13 = t374;
    *(uint8_t*)0x7fff001fed12 = t375;
    *(uint8_t*)0x7fff001fed11 = t376;
    *(uint64_t*)0x7fff001fed10 = v3279;

    // 0x1424c4bef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t377;
    *(uint8_t*)0x7fff001fede6 = t378;
    *(uint8_t*)0x7fff001fede5 = t379;
    *(uint8_t*)0x7fff001fede4 = t380;
    *(uint8_t*)0x7fff001fede3 = t381;
    *(uint8_t*)0x7fff001fede2 = t382;
    *(uint8_t*)0x7fff001fede1 = t383;
    *(uint64_t*)0x7fff001fede0 = v3292;

    // 0x1424c4bfb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3305;

    // 0x1424c4c0a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t384;
    *(uint8_t*)0x7fff001fecde = t385;
    *(uint8_t*)0x7fff001fecdd = t386;
    *(uint8_t*)0x7fff001fecdc = t387;
    *(uint8_t*)0x7fff001fecdb = t388;
    *(uint8_t*)0x7fff001fecda = t389;
    *(uint8_t*)0x7fff001fecd9 = t390;
    *(uint64_t*)0x7fff001fecd8 = v3318;

    // 0x1424c4c19: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3331;

    // 0x1424c4c28: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t391;
    *(uint8_t*)0x7fff001fecd6 = t392;
    *(uint8_t*)0x7fff001fecd5 = t393;
    *(uint8_t*)0x7fff001fecd4 = t394;
    *(uint8_t*)0x7fff001fecd3 = t395;
    *(uint8_t*)0x7fff001fecd2 = t396;
    *(uint8_t*)0x7fff001fecd1 = t397;
    *(uint64_t*)0x7fff001fecd0 = v3344;

    // 0x1424c4c37: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v3357;

    // 0x1424c4c43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t405;
    *(uint8_t*)0x7fff001fed8e = t406;
    *(uint8_t*)0x7fff001fed8d = t407;
    *(uint8_t*)0x7fff001fed8c = t408;
    *(uint8_t*)0x7fff001fed8b = t409;
    *(uint8_t*)0x7fff001fed8a = t410;
    *(uint8_t*)0x7fff001fed89 = t411;
    *(uint64_t*)0x7fff001fed88 = v3370;

    // 0x1424c4c54: mov qword ptr [rax + rcx], r10
    *(uint8_t*)0x7fff001ff00f = t349;
    *(uint8_t*)0x7fff001ff00e = t350;
    *(uint8_t*)0x7fff001ff00d = t351;
    *(uint8_t*)0x7fff001ff00c = t352;
    *(uint8_t*)0x7fff001ff00b = t353;
    *(uint8_t*)0x7fff001ff00a = t354;
    *(uint8_t*)0x7fff001ff009 = t355;
    *(uint64_t*)0x7fff001ff008 = v3154;

    // 0x1424c4c58: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x1424c4c66: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3411;

    // 0x1424c4c77: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3432;

    // 0x1424c4c8b: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3460;

    // 0x1424c4ca6: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3490;

    // 0x1424c4cc1: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3185;

    // 0x1424c4ce9: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c4d03: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1424c4d7d: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3644;

    // 0x1424c4e24: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3985;

    // 0x1424c4e37: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4012;

    // 0x1424c4e43: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4029;

    // 0x1424c4e58: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4055;

    // 0x1424c4e79: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4077;

    // 0x1424c4e87: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4117;

    // 0x1424c4ea5: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c4ead: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c4efc: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c4f7c: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x6006;

    // 0x1424c4f83: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x3897;

    // 0x1424c4fb9: cmp esi, edx
    *(bytes<0>*)<sym> = 0x1b;

    // 0x1424c4fc6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x1424c5014: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x2cac7;

    // 0x1424c5053: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c510d: cmp rcx, r9
    *(bytes<0>*)<sym> = v5038;

    // 0x1424c5142: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c514c: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1424c5189: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x1424c5193: cmp bl, dil
    *(bytes<0>*)<sym> = 0xc;

    // 0x1424c51c4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x9b00;

    // 0x1424c51cc: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c5225: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0x80;
    *(uint8_t*)0x7fff001fed29 = 0x9b;
    *(uint64_t*)0x7fff001fed28 = v5500;

    // 0x1424c5235: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x9b;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x9b00;

    // 0x1424c5245: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0xc;
    *(uint8_t*)0x7fff001fed90 = 0x30;
    *(uint32_t*)0x7fff001fed90 = 0xc30;

    // 0x1424c524b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1424c5256: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x61;
    *(uint8_t*)0x7fff001fedca = 0x80;
    *(uint8_t*)0x7fff001fedc9 = 0x9b;
    *(uint64_t*)0x7fff001fedc8 = v5579;

    // 0x1424c52e0: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t412;
    *(uint8_t*)0x7fff001fedae = t413;
    *(uint8_t*)0x7fff001fedad = t414;
    *(uint8_t*)0x7fff001fedac = t415;
    *(uint8_t*)0x7fff001fedab = t416;
    *(uint8_t*)0x7fff001fedaa = t417;
    *(uint8_t*)0x7fff001feda9 = t418;
    *(uint64_t*)0x7fff001feda8 = v4988;

    // 0x1424c5360: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = t419;
    *(uint8_t*)0x7fff001fee2c = t419;

    // 0x1424c5366: movzx eax, al
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x1424c53a6: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5973;

    // 0x1424c53b6: test rcx, rcx
    *(bytes<0>*)<sym> = v5849;

    // 0x1424c53bd: and r13d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x1424c53c3: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v6017;

    // 0x1424c553c: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6448;

    // 0x1424c554c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6471;

    // 0x1424c5595: cmp r15, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x1424c55a0: mov dword ptr [rbx + r9], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x61;
    *(uint8_t*)0x7fff001fedf2 = 0x80;
    *(uint8_t*)0x7fff001fedf1 = 0x9b;
    *(uint32_t*)0x7fff001fedf0 = 0x61809b01;

    // 0x1424c55d0: and eax, r14d
    *(bytes<0>*)<sym> = t430;

    // 0x1424c55d3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t431;
    *(uint8_t*)0x7fff001fed4e = t432;
    *(uint8_t*)0x7fff001fed4d = t433;
    *(uint8_t*)0x7fff001fed4c = t434;
    *(uint8_t*)0x7fff001fed4b = t435;
    *(uint8_t*)0x7fff001fed4a = t436;
    *(uint8_t*)0x7fff001fed49 = t437;
    *(uint64_t*)0x7fff001fed48 = v6631;

    // 0x1424c55fd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t438;
    *(uint8_t*)0x7fff001fedc6 = t439;
    *(uint8_t*)0x7fff001fedc5 = t440;
    *(uint8_t*)0x7fff001fedc4 = t441;
    *(uint8_t*)0x7fff001fedc3 = t442;
    *(uint8_t*)0x7fff001fedc2 = t443;
    *(uint8_t*)0x7fff001fedc1 = t444;
    *(uint64_t*)0x7fff001fedc0 = v6684;

    // 0x1424c5685: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6844;

    // 0x1424c569c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x63541118d8be0f92;

    // 0x1424c56a2: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1424c56e1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x84c295fd0027efb3;

    // 0x1424c56e8: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1424c56f9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x61;
    *(uint8_t*)0x7fff001fed52 = 0x80;
    *(uint8_t*)0x7fff001fed51 = 0x9b;
    *(uint64_t*)0x7fff001fed50 = v6742;

    // 0x1424c572c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd72f492934b4cea8;

    // 0x1424c5750: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1424c5784: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7134;

    // 0x1424c57ae: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t445;
    *(uint8_t*)0x7fff001fed36 = t446;
    *(uint8_t*)0x7fff001fed35 = t447;
    *(uint8_t*)0x7fff001fed34 = t448;
    *(uint8_t*)0x7fff001fed33 = t449;
    *(uint8_t*)0x7fff001fed32 = t450;
    *(uint8_t*)0x7fff001fed31 = t451;
    *(uint64_t*)0x7fff001fed30 = v7201;

    // 0x1424c5890: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7460;

    // 0x1424c589b: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xae;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xde;
    *(uint8_t*)0x7fff001fed5c = 0x6f;
    *(uint8_t*)0x7fff001fed5b = 0x65;
    *(uint8_t*)0x7fff001fed5a = 0xb0;
    *(uint8_t*)0x7fff001fed59 = 0xb0;
    *(uint64_t*)0x7fff001fed58 = v7477;

    // 0x1424c58ce: mov byte ptr [rcx + r13], r8b
    *(uint8_t*)0x7fff001fedf0 = 0x1;

    // 0x1424c58ef: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x8a;
    *(uint8_t*)0x7fff001fed66 = 0x45;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0x40;
    *(uint8_t*)0x7fff001fed63 = 0x47;
    *(uint8_t*)0x7fff001fed62 = 0x7a;
    *(uint8_t*)0x7fff001fed61 = 0xe0;
    *(uint64_t*)0x7fff001fed60 = v7577;

    // 0x1424c592c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x3e;
    *(uint8_t*)0x7fff001fed3e = 0xa7;
    *(uint8_t*)0x7fff001fed3d = 0xd5;
    *(uint8_t*)0x7fff001fed3c = 0x30;
    *(uint8_t*)0x7fff001fed3b = 0x95;
    *(uint8_t*)0x7fff001fed3a = 0xd1;
    *(uint8_t*)0x7fff001fed39 = 0xa6;
    *(uint64_t*)0x7fff001fed38 = v7655;

    // 0x1424c59b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c59f8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c5a38: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c5a87: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x91;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0x72;
    *(uint8_t*)0x7fff001fed44 = 0x6d;
    *(uint8_t*)0x7fff001fed43 = 0xf4;
    *(uint8_t*)0x7fff001fed42 = 0x32;
    *(uint8_t*)0x7fff001fed41 = 0x98;
    *(uint64_t*)0x7fff001fed40 = v8056;

    // 0x1424c5ace: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t452;
    *(uint8_t*)0x7fff001fedd6 = t453;
    *(uint8_t*)0x7fff001fedd5 = t454;
    *(uint8_t*)0x7fff001fedd4 = t455;
    *(uint8_t*)0x7fff001fedd3 = t456;
    *(uint8_t*)0x7fff001fedd2 = t457;
    *(uint8_t*)0x7fff001fedd1 = t458;
    *(uint64_t*)0x7fff001fedd0 = v8164;

    // 0x1424c5b2e: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v8299;

    // 0x1424c5b6d: movzx ecx, cl
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x1424c5b70: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t468;
    *(uint8_t*)0x7fff001fede6 = t469;
    *(uint8_t*)0x7fff001fede5 = t470;
    *(uint8_t*)0x7fff001fede4 = t471;
    *(uint8_t*)0x7fff001fede3 = t472;
    *(uint8_t*)0x7fff001fede2 = t473;
    *(uint8_t*)0x7fff001fede1 = t474;
    *(uint64_t*)0x7fff001fede0 = v8381;

    // 0x1424c5b77: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7637;

    // 0x1424c5ba1: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t475;
    *(uint8_t*)0x7fff001fedfe = t476;
    *(uint8_t*)0x7fff001fedfd = t477;
    *(uint8_t*)0x7fff001fedfc = t478;
    *(uint8_t*)0x7fff001fedfb = t479;
    *(uint8_t*)0x7fff001fedfa = t480;
    *(uint8_t*)0x7fff001fedf9 = t481;
    *(uint64_t*)0x7fff001fedf8 = v8454;

    // 0x1424c5bd0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8003;

    // 0x1424c5bf0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t482;
    *(uint8_t*)0x7fff001fedde = t483;
    *(uint8_t*)0x7fff001feddd = t484;
    *(uint8_t*)0x7fff001feddc = t485;
    *(uint8_t*)0x7fff001feddb = t486;
    *(uint8_t*)0x7fff001fedda = t487;
    *(uint8_t*)0x7fff001fedd9 = t488;
    *(uint64_t*)0x7fff001fedd8 = v8552;

    // 0x1424c5c1d: movzx eax, r8b
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t489;

    // 0x1424c5c66: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v8689;

    // 0x1424c5cc0: xor edx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1424c5cc2: imul esi, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1424c5cea: xor edi, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1424c5ced: imul r11d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x1424c5cf1: xor r11d, esi
    *(bytes<0>*)<sym> = t501;

    // 0x1424c5cf7: xor edi, 0xebfad1fd
    *(bytes<0>*)<sym> = t502;

    // 0x1424c5d04: add ecx, edi
    *(bytes<0>*)<sym> = t503;

    // 0x1424c5d06: add ecx, 0x48101bc3
    *(bytes<0>*)<sym> = t504;

    // 0x1424c5d11: and ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x1424c5d1b: add edi, 0x48101bc3
    *(bytes<0>*)<sym> = t506;

    // 0x1424c5d21: shr edi, 0x13
    *(bytes<0>*)<sym> = t507;

    // 0x1424c5d24: cmp ecx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t508;

    // 0x1424c5d31: shl edi, 0x13
    *(bytes<0>*)<sym> = t509;

    // 0x1424c5d34: or edi, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1424c5e9c: cmp rdx, rax
    *(bytes<0>*)<sym> = v9391;

    // 0x1424c5ea3: cmp rax, rcx
    *(bytes<0>*)<sym> = v9393;

    // 0x1424c5eda: mov ebx, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x1424c5ee6: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t511;

    // 0x1424c5eed: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t512;

    // 0x1424c5ef7: mov ebx, esi
    *(bytes<0>*)<sym> = t513;

    // 0x1424c5efc: mov r8d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1424c5f1b: mov edi, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1424c5f32: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c5f37: cmp dl, r13b
    *(bytes<0>*)<sym> = t516;

    // 0x1424c5f45: mov qword ptr [rdx], r13
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v9655;

    // 0x1424c5f4c: mov qword ptr [rdx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v9668;

    // 0x1424c5f54: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v9681;

    // 0x1424c5f5c: mov qword ptr [rdx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t538;
    *(uint8_t*)0x7fff001feece = t539;
    *(uint8_t*)0x7fff001feecd = t540;
    *(uint8_t*)0x7fff001feecc = t541;
    *(uint8_t*)0x7fff001feecb = t542;
    *(uint8_t*)0x7fff001feeca = t543;
    *(uint8_t*)0x7fff001feec9 = t544;
    *(uint64_t*)0x7fff001feec8 = v9694;

    // 0x1424c5f6b: mov qword ptr [rdx + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
    *(uint64_t*)0x7fff001fef28 = v9715;

    // 0x1424c5f75: mov edx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x1424c5f7c: cmp r8b, dil
    *(bytes<0>*)<sym> = t553;

    // 0x1424c5f88: cmp r8b, cl
    *(bytes<0>*)<sym> = t554;

    // 0x1424c5f8e: mov qword ptr [r13 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t555;
    *(uint8_t*)0x7fff001fef36 = t556;
    *(uint8_t*)0x7fff001fef35 = t557;
    *(uint8_t*)0x7fff001fef34 = t558;
    *(uint8_t*)0x7fff001fef33 = t559;
    *(uint8_t*)0x7fff001fef32 = t560;
    *(uint8_t*)0x7fff001fef31 = t561;
    *(uint64_t*)0x7fff001fef30 = v9217;

    // 0x1424c5fa5: mov ecx, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x1424c5faa: mov qword ptr [r13 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9361;

    // 0x1424c5fc3: cmp rdx, rdi
    *(bytes<0>*)<sym> = v9827;

    // 0x1424c5fc9: mov qword ptr [r13 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
    *(uint64_t*)0x7fff001fef60 = v9381;

    // 0x1424c5fd0: cmp rdi, rax
    *(bytes<0>*)<sym> = v9854;

    // 0x1424c6092: mov qword ptr [r13 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10137;

    // 0x1424c60f1: mov qword ptr [r13 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t570;
    *(uint8_t*)0x7fff001fef96 = t571;
    *(uint8_t*)0x7fff001fef95 = t572;
    *(uint8_t*)0x7fff001fef94 = t573;
    *(uint8_t*)0x7fff001fef93 = t574;
    *(uint8_t*)0x7fff001fef92 = t575;
    *(uint8_t*)0x7fff001fef91 = t576;
    *(uint64_t*)0x7fff001fef90 = v10228;

    // 0x1424c6177: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t577;
    *(uint8_t*)0x7fff001fedfe = t578;
    *(uint8_t*)0x7fff001fedfd = t579;
    *(uint8_t*)0x7fff001fedfc = t580;
    *(uint8_t*)0x7fff001fedfb = t581;
    *(uint8_t*)0x7fff001fedfa = t582;
    *(uint8_t*)0x7fff001fedf9 = t583;
    *(uint64_t*)0x7fff001fedf8 = v10340;

    // 0x1424c61e1: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10439;

    // 0x1424c6241: mov qword ptr [rsi + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t584;
    *(uint8_t*)0x7fff001fefb6 = t585;
    *(uint8_t*)0x7fff001fefb5 = t586;
    *(uint8_t*)0x7fff001fefb4 = t587;
    *(uint8_t*)0x7fff001fefb3 = t588;
    *(uint8_t*)0x7fff001fefb2 = t589;
    *(uint8_t*)0x7fff001fefb1 = t590;
    *(uint64_t*)0x7fff001fefb0 = v10584;

    // 0x1424c62b8: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfd;
    *(uint8_t*)0x7fff001fefde = 0xb9;
    *(uint8_t*)0x7fff001fefdd = 0xb0;
    *(uint8_t*)0x7fff001fefdc = 0x35;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0x30;
    *(uint8_t*)0x7fff001fefd9 = 0x91;
    *(uint64_t*)0x7fff001fefd8 = v10737;

    // 0x1424c62ea: mov qword ptr [rsi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v10792;

    // 0x14040cedf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x14040cee4;

    // 0x14040ceec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x14040cef0;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;
```
