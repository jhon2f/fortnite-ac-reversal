# Devirtualized pseudocode — chain driver_140497d34

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497d34` |
| seed | `0x470f8a6d20afc23d` |
| insns_emulated | `4000` |
| expected_insns | `2100` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25424` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1978 |
| raw mem_writes | 5511 |
| stmts after lifting | 7489 |
| constant-only writes before fold | 5644 |
| constant-only writes after fold  | 5644 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 4947 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25426
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2820 - v2811)
    t3 = (v2847 + v2839)
    t4 = (v2811 + v2805)
    t5 = (v3734 ^ v3732)
    t6 = (v3736 * v3732)
    t7 = (v3747 >> 0x3c)
    t8 = (v3756 >> 0x20)
    t9 = (v3758 >> (zext<64>(extract<7:0>(v3749)) & 0x3f))
   t10 = (v3765 ^ v3743)
   t11 = (v3772 * v3732)
   t12 = (v3785 ^ v3783)
   t13 = (v3787 * v3783)
   t14 = (v3798 >> 0x3c)
   t15 = (v3807 >> 0x20)
   t16 = (v3809 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
   t17 = (v3816 ^ v3794)
   t18 = (v3823 * v3783)
   t19 = (v3830 ^ v3779)
   t20 = (v3841 ^ v3834)
   t21 = (v3852 ^ v3850)
   t22 = (v3854 * v3850)
   t23 = (v3865 >> 0x3c)
   t24 = (v3874 >> 0x20)
   t25 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
   t26 = (v3883 ^ v3861)
   t27 = (v3890 * v3850)
   t28 = (v3897 ^ v3779)
   t29 = (v3921 ^ v3919)
   t30 = (v3934 * v3919)
   t31 = (v3945 >> 0x3c)
   t32 = (v3954 >> 0x20)
   t33 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t34 = (v3970 ^ v3901)
   t35 = (v3972 | v3843)
   t36 = (v3963 ^ v3941)
   t37 = (v3986 * v3919)
   t38 = (v3993 ^ v3779)
   t39 = (v4004 ^ v3997)
   t40 = (v4006 | v3979)
   t41 = concat(0x0, ((v4056 == 1) ? 0x1 : 0x0))
   t42 = (v4319 - v2805)
   t43 = (v4311 + v4321)
   t44 = (v4438 * v3730)
   t45 = (v4457 & v4455)
   t46 = (0x540 + v4440)
   t47 = (v4466 & v4455)
   t48 = (v4440 >> 0x22)
   t49 = zext<?>(v4490)
   t50 = (v4491 << 0x22)
   t51 = (v4499 | v4468)
   t52 = (v4523 - v4506)
   t53 = (v4420 - v4506)
   t54 = (v4605 - v4573)
   t55 = (v4768 & v4521)
   t56 = (v4937 + v4283)
   t57 = (v4983 - v4964)
   t58 = (v4993 + v4985)
   t59 = (v5003 + v4985)
   t60 = (v4953 & v5005)
   t61 = (v5024 + v5024)
   t62 = (v4995 - v5031)
   t63 = (v5005 & v4770)
   t64 = (v5039 & v4770)
   t65 = (v5094 & v4770)
   t66 = zext<?>(v5103)
   t67 = zext<?>(v5106)
   t68 = zext<?>(v5114)
   t69 = zext<?>(v5123)
   t70 = (v5131 >> 0x19)
   t71 = (v5151 >> 0x27)
   t72 = zext<?>(v5167)
   t73 = zext<?>(v5281)
   t74 = concat(0x0, (((~(v5319) & ~(v5323)) == 1) ? 0x1 : 0x0))
   t75 = (v5315 >> 0x26)
   t76 = zext<?>(v5368)
   t77 = zext<?>(v5377)
   t78 = zext<?>(v5380)
   t79 = zext<?>(v5389)
   t80 = zext<?>(v5394)
   t81 = zext<?>(v5403)
   t82 = zext<?>(v5423)
   t83 = zext<?>(v5432)
   t84 = (v4573 + v4506)
   t85 = zext<?>(v5455)
   t86 = zext<?>(v5458)
   t87 = zext<?>(v5467)
   t88 = (v5468 << 0xe)
   t89 = (v5476 + v5133)
   t90 = (v5483 + v5491)
   t91 = zext<?>(v5501)
   t92 = (v5493 & v5509)
   t93 = zext<?>(v5526)
   t94 = (v5527 << 0x27)
   t95 = (v5535 | v5511)
   t96 = (v4945 + v5631)
   t97 = (v5763 + v5756)
   t98 = (v5771 - v4964)
   t99 = (v5779 + v5787)
  t100 = (v5804 & v5797)
  t101 = (v5806 + v5806)
  t102 = (v5789 - v5821)
  t103 = (v5823 & v5509)
  t104 = zext<?>(v5884)
  t105 = zext<?>(v5894)
  t106 = zext<?>(v5911)
  t107 = zext<?>(v5928)
  t108 = zext<?>(v5945)
  t109 = zext<?>(v5954)
  t110 = (v5825 & v5509)
  t111 = zext<?>(v5978)
  t112 = zext<?>(v5987)
  t113 = (v5988 << 0x27)
  t114 = (v5996 | v5963)
  t115 = (v6012 ^ v6010)
  t116 = (v6014 * v6010)
  t117 = (v6025 >> 0x3c)
  t118 = (v6034 >> 0x20)
  t119 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
  t120 = (v6043 ^ v6021)
  t121 = (v6050 * v6010)
  t122 = (v6063 ^ v6061)
  t123 = (v6065 * v6061)
  t124 = (v6076 >> 0x3c)
  t125 = (v6085 >> 0x20)
  t126 = (v6087 >> (zext<64>(extract<7:0>(v6078)) & 0x3f))
  t127 = (v6094 ^ v6072)
  t128 = (v6101 * v6061)
  t129 = (v6108 ^ v6057)
  t130 = (v6119 ^ v6112)
  t131 = (v6130 ^ v6128)
  t132 = (v6132 * v6128)
  t133 = (v6143 >> 0x3c)
  t134 = (v6152 >> 0x20)
  t135 = (v6154 >> (zext<64>(extract<7:0>(v6145)) & 0x3f))
  t136 = (v6161 ^ v6139)
  t137 = (v6168 * v6128)
  t138 = (v6175 ^ v6057)
  t139 = (v6186 ^ v6179)
  t140 = (v6188 | v6121)
  t141 = concat(0x0, ((v6207 == 1) ? 0x1 : 0x0))
  t142 = (v6003 ^ v6211)
  t143 = (v6213 * v6211)
  t144 = (v6224 >> 0x3c)
  t145 = (v6233 >> 0x20)
  t146 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t147 = (v6242 ^ v6220)
  t148 = (v6249 * v6211)
  t149 = (v6256 ^ v6057)
  t150 = concat(0x0, ((v6282 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6286)
  t152 = (v6296 - v5549)
  t153 = (v6322 + v6314)
  t154 = (v6324 * v6287)
  t155 = (v6349 + v5549)
  t156 = (v6357 + v6332)
  t157 = (v6924 - v6367)
  t158 = (v6367 + v4749)
  t159 = (v6952 + v6944)
  t160 = (v7558 ^ v7556)
  t161 = (v7560 * v7556)
  t162 = (v7571 >> 0x3c)
  t163 = (v7580 >> 0x20)
  t164 = (v7582 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t165 = (v7589 ^ v7567)
  t166 = (v7596 * v7556)
  t167 = (v7603 ^ v3779)
  t168 = (v7607 - v7490)
  t169 = (v7676 + v7668)
  t170 = zext<?>(v7739)
  t171 = zext<?>(v7742)
  t172 = (v7743 + v7743)
  t173 = (v7758 + v7737)
  t174 = (v7760 - v7750)
  t175 = (v7778 & v7780)
  t176 = (v7768 & v7780)
  t177 = (v7796 >> 0x22)
  t178 = (v7805 >> 0x21)
  t179 = zext<?>(v7814)
  t180 = zext<?>(v7830)
  t181 = (v7770 & v7780)
  t182 = zext<?>(v7854)
  t183 = zext<?>(v7863)
  t184 = (v7864 << 0x22)
  t185 = (v7872 | v7839)
  t186 = (v7907 - v7879)
  t187 = (v7943 - v7879)
  t188 = (v7945 - v7928)
  t189 = (v7928 + v7879)
  t190 = (v8016 - v8009)
  t191 = (v8030 + v7737)
  t192 = (v8032 - v8009)
  t193 = (v8040 - v8026)
  t194 = (v8009 + v8056)
  t195 = (v8058 + v8026)
  t196 = (v8074 + v8066)
  t197 = (v8107 * v3730)
  t198 = (v8115 + v4440)
  t199 = (v8138 + v5549)
  t200 = (v8148 * v8140)
  t201 = (v8150 + v8174)
  t202 = (v8192 - v8210)
  t203 = (v8200 - v8210)
  t204 = (v8210 + v8165)
  t205 = (v8260 + v8252)
  t206 = (v8339 - v8341)
  t207 = (v8360 + v8341)
  t208 = (v8383 - v7879)
  t209 = (v8393 + v7879)
  t210 = (v8483 - v8476)
  t211 = (v8497 - v8493)
  t212 = (v8517 + v8476)
  t213 = (v8839 - v8835)
  t214 = (v8849 - v8791)
  t215 = (v8859 + v8851)
  t216 = (v8791 + v8835)
  t217 = (v9210 - v8941)
  t218 = (v9212 + v9203)
  t219 = (v9231 - v9121)
  t220 = (v9255 + v9247)
  t221 = (v8841 - v9402)
  t222 = (v9417 + v9409)
  t223 = (v9402 + v8835)
  t224 = (v9563 + v8835)
  t225 = (v9639 + v9554)
  t226 = (v9875 >> 0x24)
  t227 = (v9886 * v9884)
  t228 = extract<127:64>((zext<?>(v9886) * 0x564b1d1000000000))
  t229 = zext<?>(v9895)
  t230 = zext<?>(v9900)
  t231 = (v9909 & v9873)
  t232 = (v9911 * v9918)
  t233 = extract<127:64>((sext<?>(v9911) * 0xffffffffffffffff80b8f00a5564b1d1))
  t234 = (v9920 + v9893)
  t235 = zext<?>(v9939)
  t236 = zext<?>(v9948)
  t237 = zext<?>(v9951)
  t238 = zext<?>(v9959)
  t239 = zext<?>(v9970)
  t240 = zext<?>(v9975)
  t241 = zext<?>(v9983)
  t242 = zext<?>(v9992)
  t243 = zext<?>(v9995)
  t244 = zext<?>(v10004)
  t245 = (v10012 >> 0x1e)
  t246 = (v10021 >> 0x1d)
  t247 = zext<?>(v10030)
  t248 = concat(0x0, ((v10047 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v10083)
  t251 = zext<?>(v10094)
  t252 = zext<?>(v10105)
  t253 = zext<?>(v10113)
  t254 = zext<?>(v10122)
  t255 = zext<?>(v10133)
  t256 = (v10123 << 0x1e)
  t257 = (v10141 | v10005)
  t258 = (v10155 >> 0x3c)
  t259 = zext<?>(v10164)
  t260 = zext<?>(v10172)
  t261 = (v9931 >> 0x3b)
  t262 = concat(extract<63:8>(v10180), (extract<7:0>(v10180) & 0x8))
  t263 = concat(0x1ddbaa, ((v10198 == 1) ? 0x1 : 0x0))
  t264 = concat(0x3fffff, ((v10211 == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, (((v10047 == 1) ? 0x1 : 0x0) & ((v10211 == 1) ? 0x1 : 0x0)))
  t266 = concat(0x0, ((((v10047 == 1) ? 0x1 : 0x0) & ((v10211 == 1) ? 0x1 : 0x0)) | ((v10198 == 1) ? 0x1 : 0x0)))
  t267 = zext<?>(v10229)
  t268 = zext<?>(v10238)
  t269 = concat(0x1ddbaa, ((v10252 == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0)))
  t271 = concat(0x1ddbaa, (((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0))
  t272 = concat(0x1ddbaa, ((((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0) | ((((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0))))
  t273 = concat(0x1ddbaa, (((((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0) | ((((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10180) & 0x8)))
  t274 = concat(0x0, (((((v10047 == 1) ? 0x1 : 0x0) & ((v10211 == 1) ? 0x1 : 0x0)) | ((v10198 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10172)))
  t275 = (v10295 & v10148)
  t276 = concat(0x0, ((((((v10047 == 1) ? 0x1 : 0x0) & ((v10211 == 1) ? 0x1 : 0x0)) | ((v10198 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10172)) - (((((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0) | ((((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10180) & 0x8))))
  t277 = concat(0x0, (((((((v10047 == 1) ? 0x1 : 0x0) & ((v10211 == 1) ? 0x1 : 0x0)) | ((v10198 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10172)) - (((((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0) | ((((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10180) & 0x8))) + 0xc))
  t278 = zext<?>(v10321)
  t279 = (v10322 << 0x3c)
  t280 = (v10297 | v10324)
  t281 = (v10365 - v10357)
  t282 = (v10375 + v10367)
  t283 = (v10787 ^ v10783)
  t284 = (v10789 * v10783)
  t285 = (v10800 >> 0x3c)
  t286 = (v10809 >> 0x20)
  t287 = (v10811 >> (zext<64>(extract<7:0>(v10802)) & 0x3f))
  t288 = (v10818 ^ v10796)
  t289 = (v10834 ^ v10832)
  t290 = (v10838 * v10832)
  t291 = (v10849 >> 0x3c)
  t292 = (v10858 >> 0x20)
  t293 = (v10860 >> (zext<64>(extract<7:0>(v10851)) & 0x3f))
  t294 = (v10825 * v10783)
  t295 = (v10867 ^ v10845)
  t296 = (v10878 * v10832)
  t297 = (v10885 ^ v10874)
  t298 = (v10898 ^ v10896)
  t299 = (v10900 * v10896)
  t300 = (v10911 >> 0x3c)
  t301 = (v10920 >> 0x20)
  t302 = (v10922 >> (zext<64>(extract<7:0>(v10913)) & 0x3f))
  t303 = (v10936 ^ v10889)
  t304 = (v10929 ^ v10907)
  t305 = (v10958 * v10896)
  t306 = (v10965 ^ v10874)
  t307 = (v10976 ^ v10969)
  t308 = (v11059 | v10985)
  t309 = concat(0xbca3e9, ((v11066 == 1) ? 0x1 : 0x0))
  t310 = (v11072 ^ v11070)
  t311 = (v11074 * v11070)
  t312 = (v11085 >> 0x3c)
  t313 = (v11094 >> 0x20)
  t314 = (v11096 >> (zext<64>(extract<7:0>(v11087)) & 0x3f))
  t315 = (v11103 ^ v11081)
  t316 = (v11110 * v11070)
  t317 = (v11117 ^ v10874)
  t318 = (v11137 ^ v11130)
  t319 = concat(0x0, ((v11151 == 1) ? 0x1 : 0x0))
  t320 = (v11172 ^ v11170)
  t321 = (v11174 * v11170)
  t322 = (v11185 >> 0x3c)
  t323 = (v11194 >> 0x20)
  t324 = (v11196 >> (zext<64>(extract<7:0>(v11187)) & 0x3f))
  t325 = (v11203 ^ v11181)
  t326 = (v11228 * v11170)
  t327 = (v11235 ^ v10874)
  t328 = (v11275 + v11267)
  t329 = (v11301 ^ v11297)
  t330 = (v11303 * v11297)
  t331 = (v11314 >> 0x3c)
  t332 = (v11323 >> 0x20)
  t333 = (v11325 >> (zext<64>(extract<7:0>(v11316)) & 0x3f))
  t334 = (v11332 ^ v11310)
  t335 = (v11348 ^ v11346)
  t336 = (v11350 * v11346)
  t337 = (v11361 >> 0x3c)
  t338 = (v11370 >> 0x20)
  t339 = (v11372 >> (zext<64>(extract<7:0>(v11363)) & 0x3f))
  t340 = (v11339 * v11297)
  t341 = (v11379 ^ v11357)
  t342 = (v11390 * v11346)
  t343 = (v11397 ^ v11386)
  t344 = (v11410 ^ v11408)
  t345 = (v11412 * v11408)
  t346 = (v11423 >> 0x3c)
  t347 = (v11432 >> 0x20)
  t348 = (v11434 >> (zext<64>(extract<7:0>(v11425)) & 0x3f))
  t349 = (v11448 ^ v11401)
  t350 = (v11441 ^ v11419)
  t351 = (v11457 * v11408)
  t352 = (v11464 ^ v11386)
  t353 = (v11475 ^ v11468)
  t354 = (v11477 | v11450)
  t355 = (v11493 ^ v11491)
  t356 = (v11497 * v11491)
  t357 = (v11508 >> 0x3c)
  t358 = (v11517 >> 0x20)
  t359 = (v11519 >> (zext<64>(extract<7:0>(v11510)) & 0x3f))
  t360 = (v11526 ^ v11504)
  t361 = (v11533 * v11491)
  t362 = (v11540 ^ v11386)
  t363 = (v11551 ^ v11544)
  t364 = (v11553 | v11484)
  t365 = concat(0x0, ((v11603 == 1) ? 0x1 : 0x0))
  t366 = (v11631 ^ v11629)
  t367 = (v11633 * v11629)
  t368 = (v11644 >> 0x3c)
  t369 = (v11653 >> 0x20)
  t370 = (v11655 >> (zext<64>(extract<7:0>(v11646)) & 0x3f))
  t371 = (v11662 ^ v11640)
  t372 = (v11669 * v11629)
  t373 = (v11676 ^ v11386)
  t374 = (v11707 ^ v11703)
  t375 = (v11709 * v11703)
  t376 = (v11720 >> 0x3c)
  t377 = (v11729 >> 0x20)
  t378 = (v11731 >> (zext<64>(extract<7:0>(v11722)) & 0x3f))
  t379 = (v11745 + v11695)
  t380 = (v11738 ^ v11716)
  t381 = (v11755 * v11703)
  t382 = (v11768 ^ v11766)
  t383 = (v11770 * v11766)
  t384 = (v11781 >> 0x3c)
  t385 = (v11790 >> 0x20)
  t386 = (v11792 >> (zext<64>(extract<7:0>(v11783)) & 0x3f))
  t387 = (v11799 ^ v11777)
  t388 = (v11806 * v11766)
  t389 = (v11762 ^ v11813)
  t390 = (v11826 ^ v11824)
  t391 = (v11828 * v11824)
  t392 = (v11839 >> 0x3c)
  t393 = (v11848 >> 0x20)
  t394 = (v11850 >> (zext<64>(extract<7:0>(v11841)) & 0x3f))
  t395 = (v11864 ^ v11817)
  t396 = (v11857 ^ v11835)
  t397 = (v11873 * v11824)
  t398 = (v11880 ^ v11813)
  t399 = (v11891 ^ v11884)
  t400 = (v11893 | v11866)
  t401 = (v11909 ^ v11907)
  t402 = (v11911 * v11907)
  t403 = (v11922 >> 0x3c)
  t404 = (v11931 >> 0x20)
  t405 = (v11933 >> (zext<64>(extract<7:0>(v11924)) & 0x3f))
  t406 = (v11940 ^ v11918)
  t407 = (v11947 * v11907)
  t408 = (v11954 ^ v11813)
  t409 = (v11965 ^ v11958)
  t410 = (v11967 | v11900)
  t411 = concat(0x0, ((v12040 == 1) ? 0x1 : 0x0))
  t412 = (v11705 ^ v12044)
  t413 = (v12046 * v12044)
  t414 = (v12057 >> 0x3c)
  t415 = (v12066 >> 0x20)
  t416 = (v12068 >> (zext<64>(extract<7:0>(v12059)) & 0x3f))
  t417 = (v12075 ^ v12053)
  t418 = (v12089 * v12044)
  t419 = (v12096 ^ v11813)
  t420 = (v12152 + v12144)
  t421 = (v12544 - v12194)
  t422 = (v12546 + v12554)
  t423 = (v12564 + v12558)
  t424 = (v12712 - v9589)
  t425 = (v12722 + v12714)
  t426 = (v12759 + v12465)
  t427 = (v12975 * v12977)
  t428 = (v13007 * v12977)
  t429 = (v13013 + v10331)
  t430 = (v12987 * v12977)
  t431 = (v13073 | v10938)
  t432 = zext<?>(v13082)
  t433 = (v13085 - v13083)
  t434 = concat(extract<63:8>(v12979), 0x1)
  t435 = (v13075 | v10978)
  t436 = concat(0x7fff001fee, ((v13118 == 0) ? 0x1 : 0x0))
  t437 = concat(0x7fff001fee, (((v13118 == 0) ? 0x1 : 0x0) | 0x1))
  t438 = concat(0x7fff001fee, ((((v13118 == 0) ? 0x1 : 0x0) | 0x1) & 0x55))
  t439 = zext<?>(v13267)
  t440 = (v13270 * v13087)
  t441 = (v13277 + v13083)
  t442 = zext<?>(v13510)
  t443 = (v13606 - v13604)
  t444 = (v13604 + v13616)
  t445 = (v13626 - v13618)
  t446 = (v13652 + v13650)
  t447 = (v13670 + v13662)
  t448 = extract<63:56>(v2048)
  t449 = extract<55:48>(v2048)
  t450 = extract<47:40>(v2048)
  t451 = extract<39:32>(v2048)
  t452 = extract<31:24>(v2048)
  t453 = extract<23:16>(v2048)
  t454 = extract<15:8>(v2048)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2058)
  t470 = extract<55:48>(v2058)
  t471 = extract<47:40>(v2058)
  t472 = extract<39:32>(v2058)
  t473 = extract<31:24>(v2058)
  t474 = extract<23:16>(v2058)
  t475 = extract<15:8>(v2058)
  t476 = extract<63:56>(v2056)
  t477 = extract<55:48>(v2056)
  t478 = extract<47:40>(v2056)
  t479 = extract<39:32>(v2056)
  t480 = extract<31:24>(v2056)
  t481 = extract<23:16>(v2056)
  t482 = extract<15:8>(v2056)
  t483 = extract<63:56>(v2051)
  t484 = extract<55:48>(v2051)
  t485 = extract<47:40>(v2051)
  t486 = extract<39:32>(v2051)
  t487 = extract<31:24>(v2051)
  t488 = extract<23:16>(v2051)
  t489 = extract<15:8>(v2051)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2055)
  t498 = extract<55:48>(v2055)
  t499 = extract<47:40>(v2055)
  t500 = extract<39:32>(v2055)
  t501 = extract<31:24>(v2055)
  t502 = extract<23:16>(v2055)
  t503 = extract<15:8>(v2055)
  t504 = extract<63:56>(v2057)
  t505 = extract<55:48>(v2057)
  t506 = extract<47:40>(v2057)
  t507 = extract<39:32>(v2057)
  t508 = extract<31:24>(v2057)
  t509 = extract<23:16>(v2057)
  t510 = extract<15:8>(v2057)
  t511 = extract<63:56>(v2403)
  t512 = extract<55:48>(v2403)
  t513 = extract<47:40>(v2403)
  t514 = extract<39:32>(v2403)
  t515 = extract<31:24>(v2403)
  t516 = extract<23:16>(v2403)
  t517 = extract<15:8>(v2403)
  t518 = extract<63:56>(v2059)
  t519 = extract<55:48>(v2059)
  t520 = extract<47:40>(v2059)
  t521 = extract<39:32>(v2059)
  t522 = extract<31:24>(v2059)
  t523 = extract<23:16>(v2059)
  t524 = extract<15:8>(v2059)
  t525 = extract<63:56>(v2049)
  t526 = extract<55:48>(v2049)
  t527 = extract<47:40>(v2049)
  t528 = extract<39:32>(v2049)
  t529 = extract<31:24>(v2049)
  t530 = extract<23:16>(v2049)
  t531 = extract<15:8>(v2049)
  t532 = extract<63:56>(v2805)
  t533 = extract<55:48>(v2805)
  t534 = extract<47:40>(v2805)
  t535 = extract<39:32>(v2805)
  t536 = extract<31:24>(v2805)
  t537 = extract<23:16>(v2805)
  t538 = extract<15:8>(v2805)
  t539 = extract<63:56>(v2961)
  t540 = extract<55:48>(v2961)
  t541 = extract<47:40>(v2961)
  t542 = extract<39:32>(v2961)
  t543 = extract<31:24>(v2961)
  t544 = extract<23:16>(v2961)
  t545 = extract<15:8>(v2961)
  t546 = extract<63:56>(v3779)
  t547 = extract<55:48>(v3779)
  t548 = extract<47:40>(v3779)
  t549 = extract<39:32>(v3779)
  t550 = extract<31:24>(v3779)
  t551 = extract<23:16>(v3779)
  t552 = extract<15:8>(v3779)
  t553 = extract<63:56>(v3730)
  t554 = extract<55:48>(v3730)
  t555 = extract<47:40>(v3730)
  t556 = extract<39:32>(v3730)
  t557 = extract<31:24>(v3730)
  t558 = extract<23:16>(v3730)
  t559 = extract<15:8>(v3730)
  t560 = extract<63:56>(v4216)
  t561 = extract<55:48>(v4216)
  t562 = extract<47:40>(v4216)
  t563 = extract<39:32>(v4216)
  t564 = extract<31:24>(v4216)
  t565 = extract<23:16>(v4216)
  t566 = extract<15:8>(v4216)
  t567 = extract<63:56>(v4244)
  t568 = extract<55:48>(v4244)
  t569 = extract<47:40>(v4244)
  t570 = extract<39:32>(v4244)
  t571 = extract<31:24>(v4244)
  t572 = extract<23:16>(v4244)
  t573 = extract<15:8>(v4244)
  t574 = extract<63:56>(v4270)
  t575 = extract<55:48>(v4270)
  t576 = extract<47:40>(v4270)
  t577 = extract<39:32>(v4270)
  t578 = extract<31:24>(v4270)
  t579 = extract<23:16>(v4270)
  t580 = extract<15:8>(v4270)
  t581 = extract<63:56>(v4285)
  t582 = extract<55:48>(v4285)
  t583 = extract<47:40>(v4285)
  t584 = extract<39:32>(v4285)
  t585 = extract<31:24>(v4285)
  t586 = extract<23:16>(v4285)
  t587 = extract<15:8>(v4285)
  t588 = extract<63:56>(v4321)
  t589 = extract<55:48>(v4321)
  t590 = extract<47:40>(v4321)
  t591 = extract<39:32>(v4321)
  t592 = extract<31:24>(v4321)
  t593 = extract<23:16>(v4321)
  t594 = extract<15:8>(v4321)
  t595 = extract<63:56>(v4340)
  t596 = extract<55:48>(v4340)
  t597 = extract<47:40>(v4340)
  t598 = extract<39:32>(v4340)
  t599 = extract<31:24>(v4340)
  t600 = extract<23:16>(v4340)
  t601 = extract<15:8>(v4340)
  t602 = extract<63:56>(v4440)
  t603 = extract<55:48>(v4440)
  t604 = extract<47:40>(v4440)
  t605 = extract<39:32>(v4440)
  t606 = extract<31:24>(v4440)
  t607 = extract<23:16>(v4440)
  t608 = extract<15:8>(v4440)
  t609 = (v4468 - v4459)
  t610 = (extract<31:0>(v4475) + zext<?>(v4484))
  t611 = extract<63:56>(v4772)
  t612 = extract<55:48>(v4772)
  t613 = extract<47:40>(v4772)
  t614 = extract<39:32>(v4772)
  t615 = extract<31:24>(v4772)
  t616 = extract<23:16>(v4772)
  t617 = extract<15:8>(v4772)
  t618 = extract<63:56>(v5005)
  t619 = extract<55:48>(v5005)
  t620 = extract<47:40>(v5005)
  t621 = extract<39:32>(v5005)
  t622 = extract<31:24>(v5005)
  t623 = extract<23:16>(v5005)
  t624 = extract<15:8>(v5005)
  t625 = extract<63:56>(v5058)
  t626 = extract<55:48>(v5058)
  t627 = extract<47:40>(v5058)
  t628 = extract<39:32>(v5058)
  t629 = extract<31:24>(v5058)
  t630 = extract<23:16>(v5058)
  t631 = extract<15:8>(v5058)
  t632 = extract<63:56>(v5076)
  t633 = extract<55:48>(v5076)
  t634 = extract<47:40>(v5076)
  t635 = extract<39:32>(v5076)
  t636 = extract<31:24>(v5076)
  t637 = extract<23:16>(v5076)
  t638 = extract<15:8>(v5076)
  t639 = extract<31:0>(v5041)
  t640 = (v5103 & 0x7ffff)
  t641 = (v5106 + v5106)
  t642 = (extract<31:0>(v5041) & 0xfff80000)
  t643 = extract<63:56>(v5133)
  t644 = extract<55:48>(v5133)
  t645 = extract<47:40>(v5133)
  t646 = extract<39:32>(v5133)
  t647 = extract<31:24>(v5133)
  t648 = extract<23:16>(v5133)
  t649 = extract<15:8>(v5133)
  t650 = (extract<31:0>(v5153) + 0x1f6af4a2)
  t651 = extract<63:56>(v5168)
  t652 = extract<55:48>(v5168)
  t653 = extract<47:40>(v5168)
  t654 = extract<39:32>(v5168)
  t655 = extract<31:24>(v5167)
  t656 = extract<23:16>(v5167)
  t657 = extract<15:8>(v5167)
  t658 = (v5167 + 0x1)
  t659 = (v4772 - v5315)
  t660 = (v5281 - 0x914000)
  t661 = extract<31:0>((v5369 + v5325))
  t662 = (v5377 - 0x1)
  t663 = extract<31:0>((v5361 + (v5381 * 0x2)))
  t664 = (v5389 + 0x1994220)
  t665 = (0x1994221 & v5394)
  t666 = (v5413 - v5411)
  t667 = ((v5368 + extract<31:0>(v5325)) + zext<?>(v5417))
  t668 = (v5423 - 0x1)
  t669 = (v5413 - v5096)
  t670 = extract<31:0>((v5115 + (v5124 * 0x2)))
  t671 = (v5432 - (v5403 + zext<?>(v5443)))
  t672 = (v5458 + 0x1994220)
  t673 = (v5455 >> 0x1)
  t674 = (v5511 - v5491)
  t675 = ((v5501 + 0x1cf13f0) + zext<?>(v5520))
  t676 = (0x5bfba52b & v5394)
  t677 = (v5167 + 0xadfdd295)
  t678 = (v5894 + 0x1)
  t679 = (v5911 - 0x914000)
  t680 = (v5840 - v5058)
  t681 = ((v5928 + extract<31:0>(v5325)) + zext<?>(v5939))
  t682 = (v5945 - 0x1)
  t683 = (v5840 - v5963)
  t684 = (v5954 - (v5884 + zext<?>(v5972)))
  t685 = (v5978 + 0x1cca110)
  t686 = (v6260 - v6267)
  t687 = (extract<31:0>(v6284) & extract<31:0>(v6209))
  t688 = extract<63:56>(v5549)
  t689 = extract<55:48>(v5549)
  t690 = extract<47:40>(v5549)
  t691 = extract<39:32>(v5549)
  t692 = extract<31:24>(v5549)
  t693 = extract<23:16>(v5549)
  t694 = extract<15:8>(v5549)
  t695 = extract<63:56>(v6332)
  t696 = extract<55:48>(v6332)
  t697 = extract<47:40>(v6332)
  t698 = extract<39:32>(v6332)
  t699 = extract<31:24>(v6332)
  t700 = extract<23:16>(v6332)
  t701 = extract<15:8>(v6332)
  t702 = extract<63:56>(v6962)
  t703 = extract<55:48>(v6962)
  t704 = extract<47:40>(v6962)
  t705 = extract<39:32>(v6962)
  t706 = extract<31:24>(v6962)
  t707 = extract<23:16>(v6962)
  t708 = extract<15:8>(v6962)
  t709 = extract<31:0>(v7737)
  t710 = (v7739 & 0xefeaa17c)
  t711 = (extract<31:0>(v7807) & 0x368a8b91)
  t712 = (v7789 - v7782)
  t713 = (extract<31:0>(v7798) + zext<?>(v7824))
  t714 = (v7789 - v7839)
  t715 = (v7830 - (v7814 + zext<?>(v7848)))
  t716 = (v7854 + 0x3b4545c8)
  t717 = extract<63:56>(v7975)
  t718 = extract<55:48>(v7975)
  t719 = extract<47:40>(v7975)
  t720 = extract<39:32>(v7975)
  t721 = extract<31:24>(v7975)
  t722 = extract<23:16>(v7975)
  t723 = extract<15:8>(v7975)
  t724 = extract<63:56>(v8088)
  t725 = extract<55:48>(v8088)
  t726 = extract<47:40>(v8088)
  t727 = extract<39:32>(v8088)
  t728 = extract<31:24>(v8088)
  t729 = extract<23:16>(v8088)
  t730 = extract<15:8>(v8088)
  t731 = extract<63:56>(v8119)
  t732 = extract<55:48>(v8119)
  t733 = extract<47:40>(v8119)
  t734 = extract<39:32>(v8119)
  t735 = extract<31:24>(v8119)
  t736 = extract<23:16>(v8119)
  t737 = extract<15:8>(v8119)
  t738 = extract<63:56>(v8276)
  t739 = extract<55:48>(v8276)
  t740 = extract<47:40>(v8276)
  t741 = extract<39:32>(v8276)
  t742 = extract<31:24>(v8276)
  t743 = extract<23:16>(v8276)
  t744 = extract<15:8>(v8276)
  t745 = extract<63:56>(v8295)
  t746 = extract<55:48>(v8295)
  t747 = extract<47:40>(v8295)
  t748 = extract<39:32>(v8295)
  t749 = extract<31:24>(v8295)
  t750 = extract<23:16>(v8295)
  t751 = extract<15:8>(v8295)
  t752 = extract<63:56>(v8364)
  t753 = extract<55:48>(v8364)
  t754 = extract<47:40>(v8364)
  t755 = extract<39:32>(v8364)
  t756 = extract<31:24>(v8364)
  t757 = extract<23:16>(v8364)
  t758 = extract<15:8>(v8364)
  t759 = extract<63:56>(v8397)
  t760 = extract<55:48>(v8397)
  t761 = extract<47:40>(v8397)
  t762 = extract<39:32>(v8397)
  t763 = extract<31:24>(v8397)
  t764 = extract<23:16>(v8397)
  t765 = extract<15:8>(v8397)
  t766 = extract<63:56>(v8525)
  t767 = extract<55:48>(v8525)
  t768 = extract<47:40>(v8525)
  t769 = extract<39:32>(v8525)
  t770 = extract<31:24>(v8525)
  t771 = extract<23:16>(v8525)
  t772 = extract<15:8>(v8525)
  t773 = extract<63:56>(v8721)
  t774 = extract<55:48>(v8721)
  t775 = extract<47:40>(v8721)
  t776 = extract<39:32>(v8721)
  t777 = extract<31:24>(v8721)
  t778 = extract<23:16>(v8721)
  t779 = extract<15:8>(v8721)
  t780 = extract<63:56>(v8761)
  t781 = extract<55:48>(v8761)
  t782 = extract<47:40>(v8761)
  t783 = extract<39:32>(v8761)
  t784 = extract<31:24>(v8761)
  t785 = extract<23:16>(v8761)
  t786 = extract<15:8>(v8761)
  t787 = extract<63:56>(v8774)
  t788 = extract<55:48>(v8774)
  t789 = extract<47:40>(v8774)
  t790 = extract<39:32>(v8774)
  t791 = extract<31:24>(v8774)
  t792 = extract<23:16>(v8774)
  t793 = extract<15:8>(v8774)
  t794 = extract<63:56>(v8902)
  t795 = extract<55:48>(v8902)
  t796 = extract<47:40>(v8902)
  t797 = extract<39:32>(v8902)
  t798 = extract<31:24>(v8902)
  t799 = extract<23:16>(v8902)
  t800 = extract<15:8>(v8902)
  t801 = extract<63:56>(v8915)
  t802 = extract<55:48>(v8915)
  t803 = extract<47:40>(v8915)
  t804 = extract<39:32>(v8915)
  t805 = extract<31:24>(v8915)
  t806 = extract<23:16>(v8915)
  t807 = extract<15:8>(v8915)
  t808 = extract<63:56>(v8943)
  t809 = extract<55:48>(v8943)
  t810 = extract<47:40>(v8943)
  t811 = extract<39:32>(v8943)
  t812 = extract<31:24>(v8943)
  t813 = extract<23:16>(v8943)
  t814 = extract<15:8>(v8943)
  t815 = extract<63:56>(v8956)
  t816 = extract<55:48>(v8956)
  t817 = extract<47:40>(v8956)
  t818 = extract<39:32>(v8956)
  t819 = extract<31:24>(v8956)
  t820 = extract<23:16>(v8956)
  t821 = extract<15:8>(v8956)
  t822 = extract<63:56>(v8969)
  t823 = extract<55:48>(v8969)
  t824 = extract<47:40>(v8969)
  t825 = extract<39:32>(v8969)
  t826 = extract<31:24>(v8969)
  t827 = extract<23:16>(v8969)
  t828 = extract<15:8>(v8969)
  t829 = extract<63:56>(v8982)
  t830 = extract<55:48>(v8982)
  t831 = extract<47:40>(v8982)
  t832 = extract<39:32>(v8982)
  t833 = extract<31:24>(v8982)
  t834 = extract<23:16>(v8982)
  t835 = extract<15:8>(v8982)
  t836 = extract<63:56>(v8995)
  t837 = extract<55:48>(v8995)
  t838 = extract<47:40>(v8995)
  t839 = extract<39:32>(v8995)
  t840 = extract<31:24>(v8995)
  t841 = extract<23:16>(v8995)
  t842 = extract<15:8>(v8995)
  t843 = extract<63:56>(v9008)
  t844 = extract<55:48>(v9008)
  t845 = extract<47:40>(v9008)
  t846 = extract<39:32>(v9008)
  t847 = extract<31:24>(v9008)
  t848 = extract<23:16>(v9008)
  t849 = extract<15:8>(v9008)
  t850 = extract<63:56>(v9021)
  t851 = extract<55:48>(v9021)
  t852 = extract<47:40>(v9021)
  t853 = extract<39:32>(v9021)
  t854 = extract<31:24>(v9021)
  t855 = extract<23:16>(v9021)
  t856 = extract<15:8>(v9021)
  t857 = extract<63:56>(v9670)
  t858 = extract<55:48>(v9670)
  t859 = extract<47:40>(v9670)
  t860 = extract<39:32>(v9670)
  t861 = extract<31:24>(v9670)
  t862 = extract<23:16>(v9670)
  t863 = extract<15:8>(v9670)
  t864 = (extract<31:0>(v9877) * 0xffffffa5)
  t865 = (v9895 + extract<95:64>((zext<?>(v9886) * 0x564b1d1000000000)))
  t866 = ((extract<95:64>((sext<?>(v9911) * 0xffffffffffffffff80b8f00a5564b1d1)) + v9900) + zext<?>(v9933))
  t867 = extract<31:0>(v9931)
  t868 = (v9948 & 0x13c5c34f)
  t869 = (v9951 + v9951)
  t870 = extract<31:0>((v9931 + v9968))
  t871 = (v9970 & 0x3fffffff)
  t872 = -(v9959)
  t873 = extract<31:0>((v9931 + v9984))
  t874 = (v9992 + 0x33c5c34f)
  t875 = (v9995 & 0x3fffffff)
  t876 = (extract<31:0>(v10023) & 0x3bb754a9)
  t877 = (v9975 - 0x33c5c34f)
  t878 = (v10004 - v9975)
  t879 = (extract<31:0>(v10014) + extract<31:0>(v10053))
  t880 = (0x1ddbaa54 + v10083)
  t881 = (v10094 & 0x3fffffff)
  t882 = (v10094 - v10030)
  t883 = (v10113 - extract<31:0>(v10081))
  t884 = (v10122 & 0x3fffffff)
  t885 = (v9939 << 0x4)
  t886 = (v10164 | extract<31:0>(v10157))
  t887 = (v10105 - 0x1ddbaa54)
  t888 = (v10083 & 0x3fffffff)
  t889 = (v10030 + extract<31:0>(v10081))
  t890 = -(v10229)
  t891 = (v10238 & 0x3fffffff)
  t892 = (v10133 - v10105)
  t893 = (((((((v10047 == 1) ? 0x1 : 0x0) & ((v10211 == 1) ? 0x1 : 0x0)) | ((v10198 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10172)) - (((((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0) | ((((~(v10075) & ~(v10079)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10180) & 0x8))) + 0xc)
  t894 = zext<?>(v10320)
  t895 = extract<63:56>(v10331)
  t896 = extract<55:48>(v10331)
  t897 = extract<47:40>(v10331)
  t898 = extract<39:32>(v10331)
  t899 = extract<31:24>(v10331)
  t900 = extract<23:16>(v10331)
  t901 = extract<15:8>(v10331)
  t902 = extract<63:56>(v10938)
  t903 = extract<55:48>(v10938)
  t904 = extract<47:40>(v10938)
  t905 = extract<39:32>(v10938)
  t906 = extract<31:24>(v10938)
  t907 = extract<23:16>(v10938)
  t908 = extract<15:8>(v10938)
  t909 = extract<63:56>(v10978)
  t910 = extract<55:48>(v10978)
  t911 = extract<47:40>(v10978)
  t912 = extract<39:32>(v10978)
  t913 = extract<31:24>(v10978)
  t914 = extract<23:16>(v10978)
  t915 = extract<15:8>(v10978)
  t916 = extract<63:56>(v11146)
  t917 = extract<55:48>(v11146)
  t918 = extract<47:40>(v11146)
  t919 = extract<39:32>(v11146)
  t920 = extract<31:24>(v11146)
  t921 = extract<23:16>(v11146)
  t922 = extract<15:8>(v11146)
  t923 = extract<63:56>(v11239)
  t924 = extract<55:48>(v11239)
  t925 = extract<47:40>(v11239)
  t926 = extract<39:32>(v11239)
  t927 = extract<31:24>(v11239)
  t928 = extract<23:16>(v11239)
  t929 = extract<15:8>(v11239)
  t930 = extract<63:56>(v12100)
  t931 = extract<55:48>(v12100)
  t932 = extract<47:40>(v12100)
  t933 = extract<39:32>(v12100)
  t934 = extract<31:24>(v12100)
  t935 = extract<23:16>(v12100)
  t936 = extract<15:8>(v12100)
  t937 = extract<63:56>(v12763)
  t938 = extract<55:48>(v12763)
  t939 = extract<47:40>(v12763)
  t940 = extract<39:32>(v12763)
  t941 = extract<31:24>(v12763)
  t942 = extract<23:16>(v12763)
  t943 = extract<15:8>(v12763)
  t944 = extract<31:0>(v12977)
  t945 = extract<63:56>(v13172)
  t946 = extract<55:48>(v13172)
  t947 = extract<47:40>(v13172)
  t948 = extract<39:32>(v13172)
  t949 = extract<31:24>(v13172)
  t950 = extract<23:16>(v13172)
  t951 = extract<15:8>(v13172)
  t952 = extract<63:56>(v13065)
  t953 = extract<55:48>(v13065)
  t954 = extract<47:40>(v13065)
  t955 = extract<39:32>(v13065)
  t956 = extract<31:24>(v13065)
  t957 = extract<23:16>(v13065)
  t958 = extract<15:8>(v13065)
  t959 = ((((v13118 == 0) ? 0x1 : 0x0) | 0x1) & 0x55)
  t960 = zext<?>(v13266)
  t961 = extract<63:56>(v13281)
  t962 = extract<55:48>(v13281)
  t963 = extract<47:40>(v13281)
  t964 = extract<39:32>(v13281)
  t965 = extract<31:24>(v13281)
  t966 = extract<23:16>(v13281)
  t967 = extract<15:8>(v13281)
  t968 = extract<63:56>(v13318)
  t969 = extract<55:48>(v13318)
  t970 = extract<47:40>(v13318)
  t971 = extract<39:32>(v13318)
  t972 = extract<31:24>(v13318)
  t973 = extract<23:16>(v13318)
  t974 = extract<15:8>(v13318)
  t975 = extract<31:0>(v13466)
  t976 = extract<63:56>(v13684)
  t977 = extract<55:48>(v13684)
  t978 = extract<47:40>(v13684)
  t979 = extract<39:32>(v13684)
  t980 = extract<31:24>(v13684)
  t981 = extract<23:16>(v13684)
  t982 = extract<15:8>(v13684)
  t983 = extract<63:56>(v13956)
  t984 = extract<55:48>(v13956)
  t985 = extract<47:40>(v13956)
  t986 = extract<39:32>(v13956)
  t987 = extract<31:24>(v13956)
  t988 = extract<23:16>(v13956)
  t989 = extract<15:8>(v13956)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d036cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140594c1f: mov rbp, rsp
    rbp = v2783;

    // 0x140594c29: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140594c31: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140594c4d: sub rdx, rsi
    rdx = t1;

    // 0x140594c57: sub rdx, rax
    rdx = t2;

    // 0x140594c64: add rcx, rdx
    rcx = t3;

    // 0x140594c8b: mov r10, rdi
    r10 = v2888;

    // 0x140594ca1: mov r14, rdi
    r14 = v2909;

    // 0x140594ca4: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140594cbf: mov rbx, r10
    rbx = v2890;

    // 0x140594ccd: add rax, rsi
    rax = t4;

    // 0x140594cd0: add rax, rcx
    rax = v2953;

    // 0x140594d06: mov rsi, r8
    rsi = v2913;

    // 0x140594d09: xor rsi, rdx
    rsi = v3019;

    // 0x140594d10: mov rcx, rsi
    rcx = v3030;

    // 0x140594d17: mov rdi, rsi
    rdi = v3030;

    // 0x140594d32: mov rsi, r8
    rsi = v2913;

    // 0x140594d35: xor rsi, rdx
    rsi = v3070;

    // 0x140594d3c: mov rcx, rsi
    rcx = v3081;

    // 0x140594d43: mov r9, rsi
    r9 = v3081;

    // 0x140594d4a: shr r9, cl
    r9 = v3096;

    // 0x140594d6e: mov r9, r8
    r9 = v2913;

    // 0x140594d75: xor r9, rsi
    r9 = v3137;

    // 0x140594d7c: mov rcx, r9
    rcx = v3159;

    // 0x140594d83: mov r10, r9
    r10 = v3159;

    // 0x140594dab: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140594dbd: mov r9, r11
    r9 = v2807;

    // 0x140594ddb: mov r10, r8
    r10 = v2913;

    // 0x140594dde: xor r10, rsi
    r10 = v3289;

    // 0x140594de5: mov rcx, r10
    rcx = v3300;

    // 0x140594dec: mov r11, r10
    r11 = v3300;

    // 0x140594e32: mov r10, rcx
    r10 = v3390;

    // 0x140594e35: mov rdi, rcx
    rdi = v3390;

    // 0x140594e3f: mov rcx, r10
    rcx = v3405;

    // 0x140594e46: mov rdx, r10
    rdx = v3405;

    // 0x140594e4d: shr rdx, cl
    rdx = v3420;

    // 0x140594e5d: mov r11, rdi
    r11 = v3396;

    // 0x140594e60: mov r8, rdi
    r8 = v3396;

    // 0x140594e6a: mov rcx, r11
    rcx = v3454;

    // 0x140594e71: mov rdi, r11
    rdi = v3454;

    // 0x140594e93: mov r10, r8
    r10 = v3445;

    // 0x140594ea4: mov rcx, r10
    rcx = v3527;

    // 0x140594eab: mov r11, r10
    r11 = v3527;

    // 0x140594eed: mov r10, r8
    r10 = v3445;

    // 0x140594ef7: mov rcx, r10
    rcx = v3621;

    // 0x140594efe: mov r11, r10
    r11 = v3621;

    // 0x140594f26: mov rax, rbx
    rax = v2934;

    // 0x140594f3c: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140594f4b: mov r10, r15
    r10 = v3730;

    // 0x140594f4e: xor r10, rsi
    r10 = t5;

    // 0x140594f51: imul r10, rsi
    r10 = t6;

    // 0x140594f55: mov rcx, r10
    rcx = v3743;

    // 0x140594f58: shr rcx, 0x3c
    rcx = t7;

    // 0x140594f5c: mov r8, r10
    r8 = v3743;

    // 0x140594f5f: shr r8, 0x20
    r8 = t8;

    // 0x140594f63: shr r8, cl
    r8 = t9;

    // 0x140594f66: xor r8, r10
    r8 = t10;

    // 0x140594f69: imul r8, rsi
    r8 = t11;

    // 0x140594f77: mov r10, r15
    r10 = v3730;

    // 0x140594f7a: xor r10, rsi
    r10 = t12;

    // 0x140594f7d: imul r10, rsi
    r10 = t13;

    // 0x140594f81: mov rcx, r10
    rcx = v3794;

    // 0x140594f84: shr rcx, 0x3c
    rcx = t14;

    // 0x140594f88: mov r11, r10
    r11 = v3794;

    // 0x140594f8b: shr r11, 0x20
    r11 = t15;

    // 0x140594f8f: shr r11, cl
    r11 = t16;

    // 0x140594f92: xor r11, r10
    r11 = t17;

    // 0x140594f95: imul r11, rsi
    r11 = t18;

    // 0x140594f99: xor r11, r8
    r11 = t19;

    // 0x140594fa6: xor rsi, r11
    rsi = t20;

    // 0x140594fb3: mov rbx, r15
    rbx = v3730;

    // 0x140594fb6: xor rbx, r11
    rbx = t21;

    // 0x140594fb9: imul rbx, r11
    rbx = t22;

    // 0x140594fbd: mov rcx, rbx
    rcx = v3861;

    // 0x140594fc0: shr rcx, 0x3c
    rcx = t23;

    // 0x140594fc4: mov r10, rbx
    r10 = v3861;

    // 0x140594fc7: shr r10, 0x20
    r10 = t24;

    // 0x140594fcb: shr r10, cl
    r10 = t25;

    // 0x140594fce: xor r10, rbx
    r10 = t26;

    // 0x140594fd1: imul r10, r11
    r10 = t27;

    // 0x140594fd5: xor r10, r8
    r10 = t28;

    // 0x140594fe9: mov rbx, r15
    rbx = v3730;

    // 0x140594ff0: xor rbx, r11
    rbx = t29;

    // 0x140594ff3: imul rbx, r11
    rbx = t30;

    // 0x140594ff7: mov rcx, rbx
    rcx = v3941;

    // 0x140594ffa: shr rcx, 0x3c
    rcx = t31;

    // 0x140594ffe: mov r14, rbx
    r14 = v3941;

    // 0x140595001: shr r14, 0x20
    r14 = t32;

    // 0x140595005: shr r14, cl
    r14 = t33;

    // 0x140595012: xor rcx, r10
    rcx = t34;

    // 0x140595015: or rcx, rsi
    rcx = t35;

    // 0x140595018: xor r14, rbx
    r14 = t36;

    // 0x14059501b: imul r14, r11
    r14 = t37;

    // 0x14059501f: xor r14, r8
    r14 = t38;

    // 0x14059502c: xor rsi, r14
    rsi = t39;

    // 0x140595042: or rsi, rcx
    rsi = t40;

    // 0x14059504a: sete cl
    rcx = t41;

    // 0x140595057: mov r9, qword ptr [rbp - 0x68]
    r9 = v3372;

    // 0x14059505b: or r9, qword ptr [rbp - 0x38]
    r9 = v3262;

    // 0x140595070: or r9, rdx
    r9 = v4082;

    // 0x140595081: or rdx, rcx
    rdx = v4062;

    // 0x14059508b: mov rsi, rdx
    rsi = v4144;

    // 0x14059508e: or rsi, rdi
    rsi = v4013;

    // 0x140595091: or rsi, r9
    rsi = v4113;

    // 0x1405950a5: imul rcx, rsi
    rcx = v4189;

    // 0x1405950bd: imul rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1405950cd: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1405950d8: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1405950e4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1405950f3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140595102: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14059510a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140595119: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140595128: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140595137: mov rax, qword ptr [rbp - 0x10]
    rax = v2961;

    // 0x140595149: sub rax, qword ptr [rbp - 0xb8]
    rax = t42;

    // 0x140595157: add rdx, rax
    rdx = t43;

    // 0x14059516b: mov rcx, r10
    rcx = v4317;

    // 0x14059517b: mov rax, r10
    rax = v4317;

    // 0x140595190: or r8, rdx
    r8 = v4372;

    // 0x14059519a: mov rdx, r13
    rdx = v4420;

    // 0x1405951a0: mov r9, r8
    r9 = v4413;

    // 0x1405951b2: imul r12, r15
    r12 = t44;

    // 0x1405951c7: mov r11, r12
    r11 = v4440;

    // 0x1405951ca: and r11, r8
    r11 = t45;

    // 0x1405951cd: lea rbx, [r12 + 0x540]
    rbx = t46;

    // 0x1405951d5: and rbx, r8
    rbx = t47;

    // 0x1405951d8: shr r12, 0x22
    r12 = t48;

    // 0x1405951df: adc r12d, 0
    r12 = t49;

    // 0x1405951e3: shl r12, 0x22
    r12 = t50;

    // 0x1405951e7: or r12, rbx
    r12 = t51;

    // 0x140595208: sub r10, r12
    r10 = t52;

    // 0x14059520b: add r10, rax
    r10 = v4553;

    // 0x140595212: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2911;

    // 0x140595216: imul r10, rcx
    r10 = v4561;

    // 0x140595224: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3228;

    // 0x140595231: sub r13, r12
    r13 = t53;

    // 0x140595234: sub r13, r10
    r13 = t54;

    // 0x140595237: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2934;

    // 0x140595243: imul r9, rcx
    r9 = v4589;

    // 0x140595258: mov r8, qword ptr [rbp - 0x58]
    r8 = v3249;

    // 0x14059525f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2982;

    // 0x140595269: sub rcx, rax
    rcx = v4675;

    // 0x14059527c: add r9, rax
    r9 = v4701;

    // 0x140595284: add r9, rdx
    r9 = v4709;

    // 0x14059529f: mov rax, rsi
    rax = v4283;

    // 0x1405952a2: mov rbx, r14
    rbx = v4521;

    // 0x1405952a5: and rax, r14
    rax = t55;

    // 0x1405952ac: mov rax, r11
    rax = v4569;

    // 0x1405952bd: add r11, rcx
    r11 = v4799;

    // 0x1405952c0: mov rdx, r11
    rdx = v4801;

    // 0x1405952ce: mov rcx, r11
    rcx = v4801;

    // 0x1405952fa: mov rcx, r15
    rcx = v4891;

    // 0x14059531b: add r11, rsi
    r11 = t56;

    // 0x140595328: mov r8, rdi
    r8 = v4935;

    // 0x140595335: mov rdx, r11
    rdx = v4945;

    // 0x140595338: sub rdx, r8
    rdx = t57;

    // 0x140595345: add r9, rdx
    r9 = t58;

    // 0x140595352: add r8, rdx
    r8 = t59;

    // 0x14059535c: and rcx, r8
    rcx = t60;

    // 0x14059535f: add rcx, rcx
    rcx = t61;

    // 0x140595362: mov r13, r9
    r13 = v4995;

    // 0x140595365: sub r9, rcx
    r9 = t62;

    // 0x140595368: mov rcx, rdi
    rcx = v4935;

    // 0x14059536e: and r8, rbx
    r8 = t63;

    // 0x140595375: and r13, rbx
    r13 = t64;

    // 0x14059537f: mov r13, r9
    r13 = v5041;

    // 0x140595382: and r13, rbx
    r13 = t65;

    // 0x140595385: mov ebx, r9d
    rbx = t66;

    // 0x140595388: and ebx, 0x7ffff
    rbx = t67;

    // 0x14059538e: add ebx, ebx
    rbx = t68;

    // 0x140595390: and r9d, 0xfff80000
    r9 = t69;

    // 0x140595397: mov rdx, r13
    rdx = v5096;

    // 0x14059539a: shr rdx, 0x19
    rdx = t70;

    // 0x1405953a5: mov r8, rsi
    r8 = v4283;

    // 0x1405953a8: shr r8, 0x27
    r8 = t71;

    // 0x1405953af: add r8d, r15d
    r8 = t72;

    // 0x1405953d5: mov rcx, rdi
    rcx = v5217;

    // 0x1405953fd: lea eax, [rdx + r8]
    rax = t72;

    // 0x140595401: add eax, esi
    rax = t73;

    // 0x140595415: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5058;

    // 0x14059541d: seta r15b
    r15 = t74;

    // 0x14059543c: shr rdx, 0x26
    rdx = t75;

    // 0x140595440: sub eax, r8d
    rax = t76;

    // 0x140595443: lea edi, [rax + r15]
    rdi = t77;

    // 0x140595447: sub edi, r14d
    rdi = t78;

    // 0x14059544a: lea edi, [rdx + rdi*2]
    rdi = t79;

    // 0x140595452: add edi, ecx
    rdi = t80;

    // 0x140595454: and esi, edi
    rsi = t81;

    // 0x140595460: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5076;

    // 0x14059546a: adc eax, r15d
    rax = t82;

    // 0x14059546d: sub eax, r14d
    rax = t83;

    // 0x140595473: lea r10, [r10 + r12]
    r10 = t84;

    // 0x140595477: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4623;

    // 0x14059547f: lea r8d, [rbx + r9*2]
    r8 = t85;

    // 0x140595483: sbb eax, esi
    rax = t86;

    // 0x140595485: add eax, ecx
    rax = t87;

    // 0x140595487: shl rax, 0xe
    rax = t88;

    // 0x14059548b: add rax, qword ptr [rbp - 0xc8]
    rax = t89;

    // 0x14059549c: add rax, rcx
    rax = t90;

    // 0x14059549f: shr r8d, 1
    r8 = t91;

    // 0x1405954ac: and rax, r12
    rax = t92;

    // 0x1405954b2: adc r8d, 0x1cf13f0
    r8 = t93;

    // 0x1405954b9: shl r8, 0x27
    r8 = t94;

    // 0x1405954bd: or r8, rax
    r8 = t95;

    // 0x1405954c0: mov rbx, r8
    rbx = v5542;

    // 0x1405954c7: mov rcx, r10
    rcx = v5453;

    // 0x1405954ce: mov r8, r10
    r8 = v5453;

    // 0x1405954de: add rdx, r10
    rdx = v5580;

    // 0x1405954e1: mov rax, rdx
    rax = v5582;

    // 0x140595506: mov r9, rdx
    r9 = v5582;

    // 0x140595546: mov r8, rax
    r8 = v5739;

    // 0x140595550: add r11, rcx
    r11 = t96;

    // 0x140595553: add r11, r8
    r11 = t97;

    // 0x140595556: sub r11, qword ptr [rbp - 0x10]
    r11 = t98;

    // 0x140595564: add r11, rdx
    r11 = t99;

    // 0x14059556a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5005;

    // 0x140595571: and rdx, r8
    rdx = t100;

    // 0x140595574: add rdx, rdx
    rdx = t101;

    // 0x140595577: mov rsi, rdx
    rsi = v5813;

    // 0x14059557a: mov rdx, r11
    rdx = v5789;

    // 0x14059557d: sub r11, rsi
    r11 = t102;

    // 0x140595583: and rdx, r12
    rdx = t103;

    // 0x140595586: mov r9, rax
    r9 = v5739;

    // 0x1405955a0: and eax, edi
    rax = t104;

    // 0x1405955a2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5168;

    // 0x1405955a9: add esi, r9d
    rsi = t105;

    // 0x1405955ac: add esi, dword ptr [rbp - 0xd8]
    rsi = t105;

    // 0x1405955b2: add esi, dword ptr [rbp - 0x70]
    rsi = t106;

    // 0x1405955b5: add esi, r10d
    rsi = t106;

    // 0x1405955b8: sub esi, dword ptr [rbp - 0x6c]
    rsi = t107;

    // 0x1405955bf: adc esi, r15d
    rsi = t108;

    // 0x1405955c2: sub esi, r14d
    rsi = t109;

    // 0x1405955c5: and r11, r12
    r11 = t110;

    // 0x1405955cb: sbb esi, eax
    rsi = t111;

    // 0x1405955cd: add esi, 0x1cca110
    rsi = t112;

    // 0x1405955d3: shl rsi, 0x27
    rsi = t113;

    // 0x1405955d7: or rsi, r11
    rsi = t114;

    // 0x1405955e4: mov rdi, rsi
    rdi = v6003;

    // 0x1405955e7: xor rdi, rdx
    rdi = t115;

    // 0x1405955ea: imul rdi, rdx
    rdi = t116;

    // 0x1405955ee: mov rcx, rdi
    rcx = v6021;

    // 0x1405955f1: shr rcx, 0x3c
    rcx = t117;

    // 0x1405955f5: mov rax, rdi
    rax = v6021;

    // 0x1405955f8: shr rax, 0x20
    rax = t118;

    // 0x1405955fc: shr rax, cl
    rax = t119;

    // 0x1405955ff: xor rax, rdi
    rax = t120;

    // 0x140595602: imul rax, rdx
    rax = t121;

    // 0x140595610: mov rdi, rsi
    rdi = v6003;

    // 0x140595613: xor rdi, rdx
    rdi = t122;

    // 0x140595616: imul rdi, rdx
    rdi = t123;

    // 0x14059561a: mov rcx, rdi
    rcx = v6072;

    // 0x14059561d: shr rcx, 0x3c
    rcx = t124;

    // 0x140595621: mov r8, rdi
    r8 = v6072;

    // 0x140595624: shr r8, 0x20
    r8 = t125;

    // 0x140595628: shr r8, cl
    r8 = t126;

    // 0x14059562b: xor r8, rdi
    r8 = t127;

    // 0x14059562e: imul r8, rdx
    r8 = t128;

    // 0x140595632: xor r8, rax
    r8 = t129;

    // 0x14059563f: xor rdi, r8
    rdi = t130;

    // 0x14059564c: mov r8, rsi
    r8 = v6003;

    // 0x14059564f: xor r8, rdx
    r8 = t131;

    // 0x140595652: imul r8, rdx
    r8 = t132;

    // 0x140595656: mov rcx, r8
    rcx = v6139;

    // 0x140595659: shr rcx, 0x3c
    rcx = t133;

    // 0x14059565d: mov r9, r8
    r9 = v6139;

    // 0x140595660: shr r9, 0x20
    r9 = t134;

    // 0x140595664: shr r9, cl
    r9 = t135;

    // 0x140595667: xor r9, r8
    r9 = t136;

    // 0x14059566a: imul r9, rdx
    r9 = t137;

    // 0x14059566e: xor r9, rax
    r9 = t138;

    // 0x14059567b: xor rcx, r9
    rcx = t139;

    // 0x140595680: or rcx, rdi
    rcx = t140;

    // 0x140595683: sete dl
    rdx = t141;

    // 0x140595690: xor rsi, rdi
    rsi = t142;

    // 0x140595693: imul rsi, rdi
    rsi = t143;

    // 0x140595697: mov rcx, rsi
    rcx = v6220;

    // 0x14059569a: shr rcx, 0x3c
    rcx = t144;

    // 0x14059569e: mov r8, rsi
    r8 = v6220;

    // 0x1405956a1: shr r8, 0x20
    r8 = t145;

    // 0x1405956a5: shr r8, cl
    r8 = t146;

    // 0x1405956a8: xor r8, rsi
    r8 = t147;

    // 0x1405956ab: imul r8, rdi
    r8 = t148;

    // 0x1405956af: xor r8, rax
    r8 = t149;

    // 0x1405956c1: sete cl
    rcx = t150;

    // 0x1405956c4: and ecx, edx
    rcx = t151;

    // 0x1405956d8: sub rax, rbx
    rax = t152;

    // 0x1405956e5: add rdx, rax
    rdx = t153;

    // 0x1405956e8: imul rdx, rcx
    rdx = t154;

    // 0x1405956fe: lea rsi, [rcx + rbx]
    rsi = t155;

    // 0x140595702: add rsi, rdx
    rsi = t156;

    // 0x140595705: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6359;

    // 0x14059570f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2913;

    // 0x140595713: mov r13, rbx
    r13 = v6373;

    // 0x140595719: mov r9, rbx
    r9 = v6373;

    // 0x14059572a: mov rdi, r14
    rdi = v6400;

    // 0x140595738: mov rax, r8
    rax = v6413;

    // 0x140595746: add rax, r15
    rax = v6426;

    // 0x140595749: mov r12, rax
    r12 = v6430;

    // 0x14059574c: add rax, rdi
    rax = v6406;

    // 0x14059575c: mov r11, rax
    r11 = v6440;

    // 0x1405957c3: mov rax, r11
    rax = v6459;

    // 0x14059587c: sub rcx, rsi
    rcx = t157;

    // 0x140595884: add rsi, qword ptr [rbp - 0x30]
    rsi = t158;

    // 0x140595892: add rdx, rsi
    rdx = t159;

    // 0x140595895: add rdx, rcx
    rdx = v6954;

    // 0x1405958a2: mov rax, qword ptr [rbp - 0x48]
    rax = v4721;

    // 0x1405958b4: mov rax, qword ptr [rbp - 0x18]
    rax = v5453;

    // 0x1405958b8: mov r9, rax
    r9 = v6987;

    // 0x1405958bb: xor r9, rdi
    r9 = v6985;

    // 0x1405958c2: mov rcx, r9
    rcx = v6998;

    // 0x1405958c9: mov r8, r9
    r8 = v6998;

    // 0x1405958dd: mov r10, rax
    r10 = v6987;

    // 0x1405958e0: xor r10, rsi
    r10 = v7027;

    // 0x1405958e7: mov rcx, r10
    rcx = v7038;

    // 0x1405958ee: mov rdx, r10
    rdx = v7038;

    // 0x140595920: mov r8, rax
    r8 = v6987;

    // 0x140595923: xor r8, rsi
    r8 = v7106;

    // 0x14059592a: mov rcx, r8
    rcx = v7117;

    // 0x140595931: mov r9, r8
    r9 = v7117;

    // 0x140595938: shr r9, cl
    r9 = v7132;

    // 0x14059595c: mov r9, rax
    r9 = v6987;

    // 0x14059595f: xor r9, r8
    r9 = v7173;

    // 0x140595966: mov rcx, r9
    rcx = v7184;

    // 0x14059596d: mov r10, r9
    r10 = v7184;

    // 0x1405959a0: mov r8, rax
    r8 = v6987;

    // 0x1405959a3: xor r8, rsi
    r8 = v7256;

    // 0x1405959aa: mov rcx, r8
    rcx = v7267;

    // 0x1405959b1: mov r10, r8
    r10 = v7267;

    // 0x1405959ea: mov r8, r13
    r8 = v7344;

    // 0x1405959ed: sub r8, r9
    r8 = v7346;

    // 0x1405959fa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2913;

    // 0x1405959fe: xor rdi, rsi
    rdi = v7356;

    // 0x140595a05: mov rcx, rdi
    rcx = v7367;

    // 0x140595a0c: mov r15, rdi
    r15 = v7367;

    // 0x140595a16: imul r8, qword ptr [rbp - 0x38]
    r8 = v7348;

    // 0x140595a29: add r8, r9
    r8 = v7396;

    // 0x140595a2c: mov rcx, r15
    rcx = v7411;

    // 0x140595a49: mov rax, qword ptr [rbp - 0x120]
    rax = v3445;

    // 0x140595a57: mov rcx, rax
    rcx = v7457;

    // 0x140595a5e: mov r10, rax
    r10 = v7457;

    // 0x140595a6d: add rdi, r8
    rdi = v7418;

    // 0x140595a96: sub r10, r8
    r10 = v7530;

    // 0x140595ab0: mov r10, qword ptr [rbp - 0x80]
    r10 = v3730;

    // 0x140595ab4: xor r10, rsi
    r10 = t160;

    // 0x140595ab7: imul r10, rsi
    r10 = t161;

    // 0x140595abb: mov rcx, r10
    rcx = v7567;

    // 0x140595abe: shr rcx, 0x3c
    rcx = t162;

    // 0x140595ac2: mov r11, r10
    r11 = v7567;

    // 0x140595ac5: shr r11, 0x20
    r11 = t163;

    // 0x140595ac9: shr r11, cl
    r11 = t164;

    // 0x140595acc: xor r11, r10
    r11 = t165;

    // 0x140595acf: imul r11, rsi
    r11 = t166;

    // 0x140595ad3: xor r11, qword ptr [rbp - 0xf8]
    r11 = t167;

    // 0x140595ada: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4013;

    // 0x140595ae9: add rsi, rdi
    rsi = v7490;

    // 0x140595aec: sub r11, rdi
    r11 = t168;

    // 0x140595aef: sub r11, r8
    r11 = v7630;

    // 0x140595af2: sub r11, r9
    r11 = v7638;

    // 0x140595b0a: sub r11, rcx
    r11 = v7646;

    // 0x140595b17: add rdi, r11
    rdi = t169;

    // 0x140595b21: add rsi, rcx
    rsi = v7686;

    // 0x140595b39: add rax, rdi
    rax = v7704;

    // 0x140595b3c: mov r11, rax
    r11 = v7716;

    // 0x140595b43: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4270;

    // 0x140595b4a: mov esi, edx
    rsi = t170;

    // 0x140595b4c: and esi, 0xefeaa17c
    rsi = t171;

    // 0x140595b52: add rsi, rsi
    rsi = t172;

    // 0x140595b5f: add rdi, rdx
    rdi = t173;

    // 0x140595b62: mov r9, rdi
    r9 = v7760;

    // 0x140595b65: sub rdi, rsi
    rdi = t174;

    // 0x140595b68: mov rsi, rdx
    rsi = v7737;

    // 0x140595b75: and rsi, rcx
    rsi = t175;

    // 0x140595b78: and r9, rcx
    r9 = t176;

    // 0x140595b7b: mov r8, rdx
    r8 = v7737;

    // 0x140595b7e: shr r8, 0x22
    r8 = t177;

    // 0x140595b82: mov r10, rdx
    r10 = v7737;

    // 0x140595b85: shr r10, 0x21
    r10 = t178;

    // 0x140595b89: and r10d, 0x368a8b91
    r10 = t179;

    // 0x140595b93: adc r8d, 0
    r8 = t180;

    // 0x140595b97: and rdi, rcx
    rdi = t181;

    // 0x140595b9d: sbb r8d, r10d
    r8 = t182;

    // 0x140595ba0: add r8d, 0x3b4545c8
    r8 = t183;

    // 0x140595ba7: shl r8, 0x22
    r8 = t184;

    // 0x140595bab: or r8, rdi
    r8 = t185;

    // 0x140595bb8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3249;

    // 0x140595bcc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4244;

    // 0x140595bd3: sub rcx, r8
    rcx = t186;

    // 0x140595bd6: mov rax, qword ptr [rbp - 0x60]
    rax = v4113;

    // 0x140595bda: mov r10, r12
    r10 = v7614;

    // 0x140595bdd: or rax, r12
    rax = v7917;

    // 0x140595be0: imul rcx, rax
    rcx = v7909;

    // 0x140595be8: mov rsi, rdi
    rsi = v7899;

    // 0x140595beb: sub rsi, r8
    rsi = t187;

    // 0x140595bee: sub rsi, rcx
    rsi = t188;

    // 0x140595bf1: add rcx, r8
    rcx = t189;

    // 0x140595bf4: mov r14, qword ptr [rbp - 0x90]
    r14 = v4144;

    // 0x140595bff: add rsi, rcx
    rsi = v7961;

    // 0x140595c02: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x140595c1f: mov r9, qword ptr [rbp - 0x110]
    r9 = v4340;

    // 0x140595c26: sub r9, rsi
    r9 = t190;

    // 0x140595c29: imul r9, rax
    r9 = v8018;

    // 0x140595c2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4321;

    // 0x140595c34: add rcx, rdx
    rcx = t191;

    // 0x140595c37: sub rcx, rsi
    rcx = t192;

    // 0x140595c3a: sub rcx, r9
    rcx = t193;

    // 0x140595c3d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2805;

    // 0x140595c44: add rsi, r11
    rsi = t194;

    // 0x140595c47: add rsi, r9
    rsi = t195;

    // 0x140595c54: add r9, rsi
    r9 = t196;

    // 0x140595c5b: add r9, rcx
    r9 = v8076;

    // 0x140595c6d: imul rsi, qword ptr [rbp - 0x80]
    rsi = t197;

    // 0x140595c72: mov r14, qword ptr [rbp - 0x130]
    r14 = v4171;

    // 0x140595c79: imul rsi, r14
    rsi = v8109;

    // 0x140595c7d: add rsi, qword ptr [rbp - 0x108]
    rsi = t198;

    // 0x140595c89: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6332;

    // 0x140595c8d: add rcx, qword ptr [rbp - 0x40]
    rcx = t199;

    // 0x140595c9b: imul r9, rcx
    r9 = t200;

    // 0x140595c9f: mov rcx, r10
    rcx = v7919;

    // 0x140595ca2: or rcx, qword ptr [rbp - 0x98]
    rcx = v4100;

    // 0x140595cc3: add r9, rsi
    r9 = t201;

    // 0x140595cc6: mov rax, qword ptr [rbp - 0x50]
    rax = v2913;

    // 0x140595cca: add rax, rsi
    rax = v8174;

    // 0x140595cd1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4082;

    // 0x140595cd8: imul r9, rdx
    r9 = v8182;

    // 0x140595cdc: sub rax, r9
    rax = t202;

    // 0x140595cdf: sub rsi, r9
    rsi = t203;

    // 0x140595ce2: add r9, r10
    r9 = t204;

    // 0x140595ce9: mov r10, rcx
    r10 = v8156;

    // 0x140595cec: sub rsi, rax
    rsi = v8222;

    // 0x140595cef: add r9, rax
    r9 = v8230;

    // 0x140595cfc: add rax, r9
    rax = t205;

    // 0x140595cff: mov r9, qword ptr [rbp - 0x90]
    r9 = v4144;

    // 0x140595d0a: add rax, rsi
    rax = v8262;

    // 0x140595d15: mov rax, qword ptr [rbp - 0x148]
    rax = v4216;

    // 0x140595d39: mov rsi, r11
    rsi = v8056;

    // 0x140595d3c: mov r11, qword ptr [rbp - 0x158]
    r11 = v4298;

    // 0x140595d43: sub rsi, r11
    rsi = t206;

    // 0x140595d49: or rax, r9
    rax = v8351;

    // 0x140595d4c: imul rax, rsi
    rax = v8343;

    // 0x140595d50: add rax, r11
    rax = t207;

    // 0x140595d5b: mov rax, qword ptr [rbp - 0x88]
    rax = v4270;

    // 0x140595d62: sub rax, r8
    rax = t208;

    // 0x140595d65: imul rax, r14
    rax = v8385;

    // 0x140595d69: add rax, r8
    rax = t209;

    // 0x140595d74: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5453;

    // 0x140595d78: mov rax, rcx
    rax = v8416;

    // 0x140595d92: add rsi, rcx
    rsi = v8429;

    // 0x140595dac: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4285;

    // 0x140595db3: sub rsi, rcx
    rsi = t210;

    // 0x140595db6: imul rsi, qword ptr [rbp - 0x60]
    rsi = v8485;

    // 0x140595dbe: sub rdi, rsi
    rdi = t211;

    // 0x140595dc5: add rdi, rsi
    rdi = v8493;

    // 0x140595dc8: add rdi, rcx
    rdi = t212;

    // 0x140595df6: add rsi, rax
    rsi = v8560;

    // 0x140595e0b: imul rax, rdx
    rax = v8587;

    // 0x140595e16: imul r13, rdx
    r13 = v8593;

    // 0x140595e2b: sub r13, rsi
    r13 = v8601;

    // 0x140595e43: sub r13, rdi
    r13 = v8619;

    // 0x140595e62: add rax, rsi
    rax = v8663;

    // 0x140595e65: add rax, rdi
    rax = v8671;

    // 0x140595e68: add rax, r8
    rax = v8679;

    // 0x140595e83: pop rbp
    rbp = v2057;

    // 0x141fafc72: mov rbp, rsp
    rbp = v8726;

    // 0x141fafc7c: mov rax, qword ptr [r12]
    rax = v7724;

    // 0x141fafc87: mov rax, qword ptr [r12 + 8]
    rax = v7975;

    // 0x141fafc90: mov rax, qword ptr [r12 + 0x30]
    rax = v8088;

    // 0x141fafc99: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8568;

    // 0x141fafcce: mov rax, rcx
    rax = v8787;

    // 0x141fafcd4: mov rbx, rdx
    rbx = v8831;

    // 0x141fafcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8364;

    // 0x141fafce6: mov rsi, r15
    rsi = v8837;

    // 0x141fafce9: sub rsi, rdx
    rsi = t213;

    // 0x141fafcec: mov rcx, rsi
    rcx = v8841;

    // 0x141fafcef: sub rcx, rdi
    rcx = t214;

    // 0x141fafcfc: add r8, rcx
    r8 = t215;

    // 0x141fafd0c: add rdi, rdx
    rdi = t216;

    // 0x141fafd0f: add rdi, r8
    rdi = v8886;

    // 0x141fafd12: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8119;

    // 0x141fafd1b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141fafd2a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141fafd36: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141fafd3e: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141fafd4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8276;

    // 0x141fafd59: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141fafd65: mov r8, qword ptr [r12 + 0x100]
    r8 = v8295;

    // 0x141fafd74: mov r8, qword ptr [r12 + 0x150]
    r8 = v8397;

    // 0x141fafd83: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141fafd92: mov r8, qword ptr [r12 + 0x170]
    r8 = v8525;

    // 0x141fafdc3: mov r8, r15
    r8 = v8837;

    // 0x141fafdc9: mov rdi, r8
    rdi = v9060;

    // 0x141fafde7: add r9, r10
    r9 = v9103;

    // 0x141fafe07: mov r11, r10
    r11 = v9138;

    // 0x141fafe46: mov rbx, rdx
    rbx = v8835;

    // 0x141fafe49: sub rbx, r14
    rbx = t217;

    // 0x141fafe53: add rbx, r8
    rbx = t218;

    // 0x141fafe56: sub rbx, rdi
    rbx = t219;

    // 0x141fafe59: sub rbx, r11
    rbx = v9239;

    // 0x141fafe66: add r8, rbx
    r8 = t220;

    // 0x141fafeab: sub r10, r11
    r10 = v9138;

    // 0x141fafeb1: add rdi, r11
    rdi = v9341;

    // 0x141fafeb4: sub r10, r8
    r10 = v9333;

    // 0x141fafeb7: add rdi, r8
    rdi = v9349;

    // 0x141fafebe: add rdi, r10
    rdi = v9365;

    // 0x141fafee3: sub rsi, rdi
    rsi = t221;

    // 0x141fafef0: add r8, rsi
    r8 = t222;

    // 0x141fafef3: mov rsi, r8
    rsi = v9419;

    // 0x141fafef6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8833;

    // 0x141faff0e: sub r9, rsi
    r9 = v9444;

    // 0x141faff1e: sub r8, rsi
    r8 = v9419;

    // 0x141faff21: add rdi, rdx
    rdi = t223;

    // 0x141faff24: add rdi, rsi
    rdi = v9478;

    // 0x141faff2f: sub r8, r10
    r8 = v9470;

    // 0x141faff32: add rdi, r10
    rdi = v9486;

    // 0x141faff39: add rdi, r8
    rdi = v9517;

    // 0x141faff6b: mov r14, qword ptr [rbp - 0x20]
    r14 = v8928;

    // 0x141faffa6: add rdi, rdx
    rdi = t224;

    // 0x141faffa9: add rdi, rsi
    rdi = t225;

    // 0x141faffb4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8969;

    // 0x141faffd6: mov rdi, rax
    rdi = v8829;

    // 0x141faffed: add r11, rdx
    r11 = v9685;

    // 0x141fb0017: sub rax, rdx
    rax = v9772;

    // 0x141fb002a: add r11, rdx
    r11 = v9798;

    // 0x141fb0031: add r11, rsi
    r11 = v9806;

    // 0x141fb0062: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8956;

    // 0x141fb0066: mov rcx, rdi
    rcx = v9873;

    // 0x141fb0069: shr rcx, 0x24
    rcx = t226;

    // 0x141fb0077: mov rax, rcx
    rax = v9877;

    // 0x141fb007a: mul rdx
    rax = t227;
    rdx = t228;

    // 0x141fb007d: mov rsi, rax
    rsi = v9888;

    // 0x141fb0080: imul ecx, ecx, -0x5b
    rcx = t229;

    // 0x141fb0083: add ecx, edx
    rcx = t230;

    // 0x141fb008f: and rax, rdi
    rax = t231;

    // 0x141fb009c: imul rdx
    rax = t232;
    rdx = t233;

    // 0x141fb009f: mov r8, rdx
    r8 = v9921;

    // 0x141fb00a6: add rax, rsi
    rax = t234;

    // 0x141fb00a9: adc r8d, ecx
    r8 = t235;

    // 0x141fb00ac: mov ecx, eax
    rcx = t236;

    // 0x141fb00ae: and ecx, 0x13c5c34f
    rcx = t237;

    // 0x141fb00b4: add ecx, ecx
    rcx = t238;

    // 0x141fb00bb: lea edi, [rax + rsi]
    rdi = t239;

    // 0x141fb00c3: and edi, ebx
    rdi = t240;

    // 0x141fb00c5: neg ecx
    rcx = t241;

    // 0x141fb00c7: lea edx, [rax + rcx]
    rdx = t242;

    // 0x141fb00ca: add edx, 0x33c5c34f
    rdx = t243;

    // 0x141fb00d0: and edx, ebx
    rdx = t244;

    // 0x141fb00d2: mov r15, rax
    r15 = v9931;

    // 0x141fb00d5: shr r15, 0x1e
    r15 = t245;

    // 0x141fb00d9: mov r9, rax
    r9 = v9931;

    // 0x141fb00dc: shr r9, 0x1d
    r9 = t246;

    // 0x141fb00e0: and r9d, 0x3bb754a9
    r9 = t247;

    // 0x141fb00eb: setb cl
    rcx = t248;

    // 0x141fb00fa: seta r12b
    r12 = t249;

    // 0x141fb00fe: add r15d, ecx
    r15 = t250;

    // 0x141fb0106: add esi, r15d
    rsi = t251;

    // 0x141fb0109: mov r14d, esi
    r14 = t251;

    // 0x141fb010c: and r14d, ebx
    r14 = t252;

    // 0x141fb010f: sub esi, r9d
    rsi = t253;

    // 0x141fb0112: sub esi, r12d
    rsi = t254;

    // 0x141fb0115: mov edi, esi
    rdi = t254;

    // 0x141fb0117: and edi, ebx
    rdi = t255;

    // 0x141fb0119: shl rsi, 0x1e
    rsi = t256;

    // 0x141fb011d: or rsi, rdx
    rsi = t257;

    // 0x141fb0120: mov rdx, rax
    rdx = v9931;

    // 0x141fb0123: shr rdx, 0x3c
    rdx = t258;

    // 0x141fb0127: shl r8d, 4
    r8 = t259;

    // 0x141fb012b: or r8d, edx
    r8 = t260;

    // 0x141fb012e: shr rax, 0x3b
    rax = t261;

    // 0x141fb0132: and al, 8
    rax = t262;

    // 0x141fb013c: setb dl
    rdx = t263;

    // 0x141fb0146: sete bl
    rbx = t264;

    // 0x141fb0149: and cl, bl
    rcx = t265;

    // 0x141fb014b: or cl, dl
    rcx = t266;

    // 0x141fb014d: add r9d, r12d
    r9 = t267;

    // 0x141fb0150: neg r9d
    r9 = t268;

    // 0x141fb015a: sete dl
    rdx = t269;

    // 0x141fb015d: and r12b, dl
    r12 = t270;

    // 0x141fb0163: seta dl
    rdx = t271;

    // 0x141fb0166: or dl, r12b
    rdx = t272;

    // 0x141fb0169: or dl, al
    rdx = t273;

    // 0x141fb016b: add cl, r8b
    rcx = t274;

    // 0x141fb0178: and rdi, rsi
    rdi = t275;

    // 0x141fb017b: sub cl, dl
    rcx = t276;

    // 0x141fb017d: add cl, 0xc
    rcx = t277;

    // 0x141fb0180: movzx eax, cl
    rax = t278;

    // 0x141fb0183: shl rax, 0x3c
    rax = t279;

    // 0x141fb0187: or rdi, rax
    rdi = t280;

    // 0x141fb0198: add r10, r13
    r10 = v10349;

    // 0x141fb019b: mov rax, rdi
    rax = v10331;

    // 0x141fb019e: sub rax, r10
    rax = t281;

    // 0x141fb01ab: add rcx, rax
    rcx = t282;

    // 0x141fb01bb: mov r14, qword ptr [rbp - 0x30]
    r14 = v9316;

    // 0x141fb01c3: add rax, rcx
    rax = v10387;

    // 0x141fb01d0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9320;

    // 0x141fb01d4: mov r8, rdx
    r8 = v10411;

    // 0x141fb01d7: xor r8, rsi
    r8 = v10409;

    // 0x141fb01de: mov rcx, r8
    rcx = v10422;

    // 0x141fb01e5: mov rdi, r8
    rdi = v10422;

    // 0x141fb01f9: mov r10, rdx
    r10 = v10411;

    // 0x141fb01fc: mov rbx, rdx
    rbx = v10411;

    // 0x141fb01ff: xor r10, r9
    r10 = v10451;

    // 0x141fb0206: mov rcx, r10
    rcx = v10464;

    // 0x141fb020d: mov rdx, r10
    rdx = v10464;

    // 0x141fb023f: mov r8, rbx
    r8 = v10455;

    // 0x141fb0242: xor r8, rdi
    r8 = v10532;

    // 0x141fb0249: mov rcx, r8
    rcx = v10543;

    // 0x141fb0250: mov r9, r8
    r9 = v10543;

    // 0x141fb027b: mov r9, rbx
    r9 = v10455;

    // 0x141fb027e: xor r9, rdi
    r9 = v10599;

    // 0x141fb0285: mov rcx, r9
    rcx = v10610;

    // 0x141fb028c: mov r10, r9
    r10 = v10610;

    // 0x141fb02c0: mov r9, rbx
    r9 = v10455;

    // 0x141fb02c3: xor r9, r8
    r9 = v10682;

    // 0x141fb02ca: mov rcx, r9
    rcx = v10693;

    // 0x141fb02d1: mov r10, r9
    r10 = v10693;

    // 0x141fb0315: mov r10, qword ptr [rbp - 0x48]
    r10 = v8956;

    // 0x141fb0319: mov rdi, r10
    rdi = v10785;

    // 0x141fb031c: xor rdi, rsi
    rdi = t283;

    // 0x141fb031f: imul rdi, rsi
    rdi = t284;

    // 0x141fb0323: mov rcx, rdi
    rcx = v10796;

    // 0x141fb0326: shr rcx, 0x3c
    rcx = t285;

    // 0x141fb032a: mov rdx, rdi
    rdx = v10796;

    // 0x141fb032d: shr rdx, 0x20
    rdx = t286;

    // 0x141fb0331: shr rdx, cl
    rdx = t287;

    // 0x141fb0334: xor rdx, rdi
    rdx = t288;

    // 0x141fb0341: mov r9, r10
    r9 = v10785;

    // 0x141fb0344: mov r11, r10
    r11 = v10785;

    // 0x141fb0347: xor r9, r8
    r9 = t289;

    // 0x141fb034a: imul r9, r8
    r9 = t290;

    // 0x141fb034e: mov rcx, r9
    rcx = v10845;

    // 0x141fb0351: shr rcx, 0x3c
    rcx = t291;

    // 0x141fb0355: mov rdi, r9
    rdi = v10845;

    // 0x141fb0358: shr rdi, 0x20
    rdi = t292;

    // 0x141fb035c: shr rdi, cl
    rdi = t293;

    // 0x141fb035f: imul rdx, rsi
    rdx = t294;

    // 0x141fb0363: xor rdi, r9
    rdi = t295;

    // 0x141fb0366: imul rdi, r8
    rdi = t296;

    // 0x141fb036a: xor rdi, rdx
    rdi = t297;

    // 0x141fb0377: mov r8, r10
    r8 = v10785;

    // 0x141fb037a: xor r8, rsi
    r8 = t298;

    // 0x141fb037d: imul r8, rsi
    r8 = t299;

    // 0x141fb0381: mov rcx, r8
    rcx = v10907;

    // 0x141fb0384: shr rcx, 0x3c
    rcx = t300;

    // 0x141fb0388: mov r9, r8
    r9 = v10907;

    // 0x141fb038b: shr r9, 0x20
    r9 = t301;

    // 0x141fb038f: shr r9, cl
    r9 = t302;

    // 0x141fb039c: xor rcx, rdi
    rcx = t303;

    // 0x141fb039f: mov r10, rcx
    r10 = v10938;

    // 0x141fb03a9: xor r9, r8
    r9 = t304;

    // 0x141fb03ac: imul r9, rsi
    r9 = t305;

    // 0x141fb03b0: xor r9, rdx
    r9 = t306;

    // 0x141fb03bd: xor rcx, r9
    rcx = t307;

    // 0x141fb03c0: mov r8, rcx
    r8 = v10978;

    // 0x141fb03ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9701;

    // 0x141fb03d8: mov r15, rcx
    r15 = v10998;

    // 0x141fb03db: mov r9, qword ptr [rbp - 0x10]
    r9 = v8833;

    // 0x141fb03f0: sub rsi, rax
    rsi = v11037;

    // 0x141fb03fe: mov rcx, r10
    rcx = v10945;

    // 0x141fb0401: or rcx, r8
    rcx = t308;

    // 0x141fb0404: sete bl
    rbx = t309;

    // 0x141fb0411: mov r8, r11
    r8 = v10836;

    // 0x141fb0414: xor r8, rdi
    r8 = t310;

    // 0x141fb0417: imul r8, rdi
    r8 = t311;

    // 0x141fb041b: mov rcx, r8
    rcx = v11081;

    // 0x141fb041e: shr rcx, 0x3c
    rcx = t312;

    // 0x141fb0422: mov r10, r8
    r10 = v11081;

    // 0x141fb0425: shr r10, 0x20
    r10 = t313;

    // 0x141fb0429: shr r10, cl
    r10 = t314;

    // 0x141fb042c: xor r10, r8
    r10 = t315;

    // 0x141fb042f: imul r10, rdi
    r10 = t316;

    // 0x141fb0433: mov r8, r9
    r8 = v11017;

    // 0x141fb0439: xor r10, rdx
    r10 = t317;

    // 0x141fb0448: xor rdi, r10
    rdi = t318;

    // 0x141fb0452: sete cl
    rcx = t319;

    // 0x141fb0455: mov rbx, rcx
    rbx = v11164;

    // 0x141fb0466: mov r10, r11
    r10 = v10836;

    // 0x141fb0469: xor r10, r8
    r10 = t320;

    // 0x141fb046c: imul r10, r8
    r10 = t321;

    // 0x141fb0470: mov rcx, r10
    rcx = v11181;

    // 0x141fb0473: shr rcx, 0x3c
    rcx = t322;

    // 0x141fb0477: mov r9, r10
    r9 = v11181;

    // 0x141fb047a: shr r9, 0x20
    r9 = t323;

    // 0x141fb047e: shr r9, cl
    r9 = t324;

    // 0x141fb048a: xor r9, r10
    r9 = t325;

    // 0x141fb048d: imul r9, r8
    r9 = t326;

    // 0x141fb0491: xor r9, rdx
    r9 = t327;

    // 0x141fb049b: add rsi, rax
    rsi = v10779;

    // 0x141fb049e: mov rax, r9
    rax = v11239;

    // 0x141fb04a1: sub rax, rsi
    rax = v11265;

    // 0x141fb04ae: add rdx, rax
    rdx = t328;

    // 0x141fb04b5: add rdx, rsi
    rdx = v11257;

    // 0x141fb04c2: mov r9, qword ptr [rbp - 0x28]
    r9 = v8902;

    // 0x141fb04c6: mov rdi, r9
    rdi = v11299;

    // 0x141fb04c9: xor rdi, rax
    rdi = t329;

    // 0x141fb04cc: imul rdi, rax
    rdi = t330;

    // 0x141fb04d0: mov rcx, rdi
    rcx = v11310;

    // 0x141fb04d3: shr rcx, 0x3c
    rcx = t331;

    // 0x141fb04d7: mov rsi, rdi
    rsi = v11310;

    // 0x141fb04da: shr rsi, 0x20
    rsi = t332;

    // 0x141fb04de: shr rsi, cl
    rsi = t333;

    // 0x141fb04e1: xor rsi, rdi
    rsi = t334;

    // 0x141fb04ee: mov r10, r9
    r10 = v11299;

    // 0x141fb04f1: xor r10, r8
    r10 = t335;

    // 0x141fb04f4: imul r10, r8
    r10 = t336;

    // 0x141fb04f8: mov rcx, r10
    rcx = v11357;

    // 0x141fb04fb: shr rcx, 0x3c
    rcx = t337;

    // 0x141fb04ff: mov rdi, r10
    rdi = v11357;

    // 0x141fb0502: shr rdi, 0x20
    rdi = t338;

    // 0x141fb0506: shr rdi, cl
    rdi = t339;

    // 0x141fb0509: imul rsi, rax
    rsi = t340;

    // 0x141fb050d: xor rdi, r10
    rdi = t341;

    // 0x141fb0510: imul rdi, r8
    rdi = t342;

    // 0x141fb0514: xor rdi, rsi
    rdi = t343;

    // 0x141fb0521: mov r8, r9
    r8 = v11299;

    // 0x141fb0524: xor r8, rax
    r8 = t344;

    // 0x141fb0527: imul r8, rax
    r8 = t345;

    // 0x141fb052b: mov rcx, r8
    rcx = v11419;

    // 0x141fb052e: shr rcx, 0x3c
    rcx = t346;

    // 0x141fb0532: mov r10, r8
    r10 = v11419;

    // 0x141fb0535: shr r10, 0x20
    r10 = t347;

    // 0x141fb0539: shr r10, cl
    r10 = t348;

    // 0x141fb0546: xor rcx, rdi
    rcx = t349;

    // 0x141fb0549: xor r10, r8
    r10 = t350;

    // 0x141fb054c: imul r10, rax
    r10 = t351;

    // 0x141fb0550: xor r10, rsi
    r10 = t352;

    // 0x141fb055d: xor rdi, r10
    rdi = t353;

    // 0x141fb0560: or rdi, rcx
    rdi = t354;

    // 0x141fb056d: mov r8, r9
    r8 = v11299;

    // 0x141fb0570: mov r11, r9
    r11 = v11299;

    // 0x141fb0573: xor r8, rax
    r8 = t355;

    // 0x141fb0576: imul r8, rax
    r8 = t356;

    // 0x141fb057a: mov rcx, r8
    rcx = v11504;

    // 0x141fb057d: shr rcx, 0x3c
    rcx = t357;

    // 0x141fb0581: mov r10, r8
    r10 = v11504;

    // 0x141fb0584: shr r10, 0x20
    r10 = t358;

    // 0x141fb0588: shr r10, cl
    r10 = t359;

    // 0x141fb058b: xor r10, r8
    r10 = t360;

    // 0x141fb058e: imul r10, rax
    r10 = t361;

    // 0x141fb0592: xor r10, rsi
    r10 = t362;

    // 0x141fb059f: xor rcx, r10
    rcx = t363;

    // 0x141fb05a2: mov r8, qword ptr [rbp - 0x18]
    r8 = v9199;

    // 0x141fb05b6: sub rax, rdx
    rax = v11571;

    // 0x141fb05c5: or rcx, rdi
    rcx = t364;

    // 0x141fb05cd: sete cl
    rcx = t365;

    // 0x141fb05d3: mov r13, rcx
    r13 = v11609;

    // 0x141fb05e4: mov r10, r11
    r10 = v11495;

    // 0x141fb05e7: xor r10, rdi
    r10 = t366;

    // 0x141fb05ea: imul r10, rdi
    r10 = t367;

    // 0x141fb05ee: mov rcx, r10
    rcx = v11640;

    // 0x141fb05f1: shr rcx, 0x3c
    rcx = t368;

    // 0x141fb05f5: mov r8, r10
    r8 = v11640;

    // 0x141fb05f8: shr r8, 0x20
    r8 = t369;

    // 0x141fb05fc: shr r8, cl
    r8 = t370;

    // 0x141fb05ff: xor r8, r10
    r8 = t371;

    // 0x141fb0602: imul r8, rdi
    r8 = t372;

    // 0x141fb0606: xor r8, rsi
    r8 = t373;

    // 0x141fb0609: sub r8, rdx
    r8 = v11680;

    // 0x141fb060c: sub r8, rax
    r8 = v11687;

    // 0x141fb0619: mov r12, qword ptr [rbp - 0x90]
    r12 = v8915;

    // 0x141fb0620: mov r11, r12
    r11 = v11705;

    // 0x141fb0623: xor r11, r10
    r11 = t374;

    // 0x141fb0626: imul r11, r10
    r11 = t375;

    // 0x141fb062a: mov rcx, r11
    rcx = v11716;

    // 0x141fb062d: shr rcx, 0x3c
    rcx = t376;

    // 0x141fb0631: mov rsi, r11
    rsi = v11716;

    // 0x141fb0634: shr rsi, 0x20
    rsi = t377;

    // 0x141fb0638: shr rsi, cl
    rsi = t378;

    // 0x141fb0645: add rdi, r8
    rdi = t379;

    // 0x141fb0648: xor rsi, r11
    rsi = t380;

    // 0x141fb064b: imul rsi, r10
    rsi = t381;

    // 0x141fb0659: mov r10, r12
    r10 = v11705;

    // 0x141fb065c: xor r10, r8
    r10 = t382;

    // 0x141fb065f: imul r10, r8
    r10 = t383;

    // 0x141fb0663: mov rcx, r10
    rcx = v11777;

    // 0x141fb0666: shr rcx, 0x3c
    rcx = t384;

    // 0x141fb066a: mov r11, r10
    r11 = v11777;

    // 0x141fb066d: shr r11, 0x20
    r11 = t385;

    // 0x141fb0671: shr r11, cl
    r11 = t386;

    // 0x141fb0674: xor r11, r10
    r11 = t387;

    // 0x141fb0677: imul r11, r8
    r11 = t388;

    // 0x141fb067b: xor rsi, r11
    rsi = t389;

    // 0x141fb0688: mov r10, r12
    r10 = v11705;

    // 0x141fb068b: xor r10, r8
    r10 = t390;

    // 0x141fb068e: imul r10, r8
    r10 = t391;

    // 0x141fb0692: mov rcx, r10
    rcx = v11835;

    // 0x141fb0695: shr rcx, 0x3c
    rcx = t392;

    // 0x141fb0699: mov rbx, r10
    rbx = v11835;

    // 0x141fb069c: shr rbx, 0x20
    rbx = t393;

    // 0x141fb06a0: shr rbx, cl
    rbx = t394;

    // 0x141fb06ad: xor rcx, rsi
    rcx = t395;

    // 0x141fb06b0: xor rbx, r10
    rbx = t396;

    // 0x141fb06b3: imul rbx, r8
    rbx = t397;

    // 0x141fb06b7: xor rbx, r11
    rbx = t398;

    // 0x141fb06c4: xor rsi, rbx
    rsi = t399;

    // 0x141fb06c7: or rsi, rcx
    rsi = t400;

    // 0x141fb06d4: mov r10, r12
    r10 = v11705;

    // 0x141fb06d7: xor r10, r8
    r10 = t401;

    // 0x141fb06da: imul r10, r8
    r10 = t402;

    // 0x141fb06de: mov rcx, r10
    rcx = v11918;

    // 0x141fb06e1: shr rcx, 0x3c
    rcx = t403;

    // 0x141fb06e5: mov rbx, r10
    rbx = v11918;

    // 0x141fb06e8: shr rbx, 0x20
    rbx = t404;

    // 0x141fb06ec: shr rbx, cl
    rbx = t405;

    // 0x141fb06ef: xor rbx, r10
    rbx = t406;

    // 0x141fb06f2: imul rbx, r8
    rbx = t407;

    // 0x141fb06f6: xor rbx, r11
    rbx = t408;

    // 0x141fb0703: xor rcx, rbx
    rcx = t409;

    // 0x141fb070a: mov r8, r14
    r8 = v10395;

    // 0x141fb0710: mov r10, r15
    r10 = v11015;

    // 0x141fb071a: add r13, rdx
    r13 = v11289;

    // 0x141fb0727: sub r15, r13
    r15 = v12001;

    // 0x141fb0739: or rcx, rsi
    rcx = t410;

    // 0x141fb073c: sete r9b
    r9 = t411;

    // 0x141fb074a: xor r12, rbx
    r12 = t412;

    // 0x141fb074d: imul r12, rbx
    r12 = t413;

    // 0x141fb0751: mov rcx, r12
    rcx = v12053;

    // 0x141fb0754: shr rcx, 0x3c
    rcx = t414;

    // 0x141fb0758: mov rsi, r12
    rsi = v12053;

    // 0x141fb075b: shr rsi, 0x20
    rsi = t415;

    // 0x141fb075f: shr rsi, cl
    rsi = t416;

    // 0x141fb0765: xor rsi, r12
    rsi = t417;

    // 0x141fb0768: imul rsi, rbx
    rsi = t418;

    // 0x141fb076c: xor rsi, r11
    rsi = t419;

    // 0x141fb0776: mov rcx, rsi
    rcx = v12100;

    // 0x141fb0779: sub rcx, rdx
    rcx = v12118;

    // 0x141fb077c: sub rcx, rax
    rcx = v12120;

    // 0x141fb077f: sub rcx, rdi
    rcx = v12128;

    // 0x141fb0782: sub rcx, r15
    rcx = v12136;

    // 0x141fb078f: add rax, rcx
    rax = t420;

    // 0x141fb0792: add r13, qword ptr [rbp - 0xa8]
    r13 = v8748;

    // 0x141fb0799: add r13, r15
    r13 = v12162;

    // 0x141fb07a9: mov rsi, rcx
    rsi = v12180;

    // 0x141fb07b6: mov rcx, r10
    rcx = v11982;

    // 0x141fb07bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9320;

    // 0x141fb07c6: mov rdi, r9
    rdi = v12082;

    // 0x141fb07cd: add rsi, rax
    rsi = v12188;

    // 0x141fb07d4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8869;

    // 0x141fb07d8: sub rsi, rdx
    rsi = v12242;

    // 0x141fb07db: mov r9, qword ptr [rbp - 0x20]
    r9 = v11019;

    // 0x141fb07e3: add rsi, rdx
    rsi = v12210;

    // 0x141fb07e6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8761;

    // 0x141fb07ea: sub rdx, rsi
    rdx = v12266;

    // 0x141fb07ed: mov r12, qword ptr [rbp - 0x80]
    r12 = v11609;

    // 0x141fb07f1: mov rax, r12
    rax = v12276;

    // 0x141fb07f4: mov r14, qword ptr [rbp - 0x10]
    r14 = v11581;

    // 0x141fb07f8: or rax, r14
    rax = v12280;

    // 0x141fb07fb: mov rcx, rax
    rcx = v12282;

    // 0x141fb07fe: mov r15, rax
    r15 = v12282;

    // 0x141fb0805: mov r10, qword ptr [rbp - 0x88]
    r10 = v11210;

    // 0x141fb080c: or rcx, r10
    rcx = v12304;

    // 0x141fb0813: mov rax, rdx
    rax = v12268;

    // 0x141fb081a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8969;

    // 0x141fb081e: sub rcx, rsi
    rcx = v12330;

    // 0x141fb0821: add rsi, rax
    rsi = v12326;

    // 0x141fb0824: sub rcx, rax
    rcx = v12332;

    // 0x141fb0827: sub rdx, rax
    rdx = v12268;

    // 0x141fb082a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v12011;

    // 0x141fb0832: add rsi, rcx
    rsi = v12366;

    // 0x141fb0835: sub rdx, rcx
    rdx = v12356;

    // 0x141fb0843: add rdx, rsi
    rdx = v12370;

    // 0x141fb084a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8774;

    // 0x141fb084e: mov r8, qword ptr [rbp - 0x98]
    r8 = v9539;

    // 0x141fb0855: sub rdx, r8
    rdx = v12420;

    // 0x141fb0858: or r10, r9
    r10 = v12252;

    // 0x141fb085b: mov rsi, r10
    rsi = v12432;

    // 0x141fb0862: or rsi, r15
    rsi = v12291;

    // 0x141fb0865: mov rax, rsi
    rax = v12452;

    // 0x141fb086c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v9609;

    // 0x141fb0873: mov rcx, r13
    rcx = v12465;

    // 0x141fb0876: sub rcx, r8
    rcx = v12467;

    // 0x141fb0879: sub rcx, rax
    rcx = v12469;

    // 0x141fb087c: sub rdx, rax
    rdx = v12424;

    // 0x141fb087f: add rax, r8
    rax = v12422;

    // 0x141fb0886: add rax, rcx
    rax = v12501;

    // 0x141fb0889: sub rdx, rcx
    rdx = v12485;

    // 0x141fb0890: add rdx, rax
    rdx = v12505;

    // 0x141fb0897: mov rax, qword ptr [rbp - 0x28]
    rax = v8902;

    // 0x141fb089b: sub rax, r11
    rax = t421;

    // 0x141fb08a8: lea r15, [rax + rcx]
    r15 = t422;

    // 0x141fb08ac: mov rdx, rax
    rdx = v12546;

    // 0x141fb08b3: sub rcx, r15
    rcx = v12554;

    // 0x141fb08b6: mov rax, rcx
    rax = v12564;

    // 0x141fb08b9: add rcx, rdx
    rcx = t423;

    // 0x141fb08bf: add r15, r11
    r15 = v12194;

    // 0x141fb08d0: add rdi, rax
    rdi = v12582;

    // 0x141fb08d7: add rax, r8
    rax = v12582;

    // 0x141fb08da: sub rax, rdi
    rax = v12616;

    // 0x141fb08dd: sub rcx, rdi
    rcx = v12574;

    // 0x141fb08e0: add r15, rdi
    r15 = v12590;

    // 0x141fb08e7: sub rcx, rax
    rcx = v12632;

    // 0x141fb08ea: add r15, rax
    r15 = v12640;

    // 0x141fb08fa: mov r15, qword ptr [rbp - 0xb0]
    r15 = v12217;

    // 0x141fb0901: mov rax, r15
    rax = v12678;

    // 0x141fb0904: or rax, rbx
    rax = v12364;

    // 0x141fb090f: add r9, rcx
    r9 = v12670;

    // 0x141fb0912: mov rax, qword ptr [rbp - 0x90]
    rax = v8915;

    // 0x141fb0919: sub rax, qword ptr [rbp - 0xf0]
    rax = t424;

    // 0x141fb092a: add r14, rax
    r14 = t425;

    // 0x141fb0938: mov rax, qword ptr [rbp - 0x58]
    rax = v9286;

    // 0x141fb093c: or rax, rbx
    rax = v12743;

    // 0x141fb093f: or rax, r15
    rax = v12745;

    // 0x141fb0942: imul rax, r14
    rax = v12724;

    // 0x141fb0946: add rax, r13
    rax = t426;

    // 0x141fb094d: mov r10, r13
    r10 = v12465;

    // 0x141fb0950: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9320;

    // 0x141fb0954: mov r14, rdi
    r14 = v12784;

    // 0x141fb0975: and rcx, r8
    rcx = v12808;

    // 0x141fb0992: or rax, rdi
    rax = v12842;

    // 0x141fb0995: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8943;

    // 0x141fb099c: sub rdx, rax
    rdx = v12887;

    // 0x141fb099f: mov rcx, rdx
    rcx = v12889;

    // 0x141fb09a6: mov rdi, r10
    rdi = v12782;

    // 0x141fb09a9: sub rdi, rax
    rdi = v12903;

    // 0x141fb09ac: add rax, rcx
    rax = v12899;

    // 0x141fb09af: sub rdi, rcx
    rdi = v12905;

    // 0x141fb09b2: sub rdx, rcx
    rdx = v12889;

    // 0x141fb09b5: mov r10, qword ptr [rbp - 0x78]
    r10 = v12011;

    // 0x141fb09bd: add rax, rdi
    rax = v12939;

    // 0x141fb09c0: sub rdx, rdi
    rdx = v12929;

    // 0x141fb09c7: add rdx, rax
    rdx = v12943;

    // 0x141fb09ca: mov rdi, rdx
    rdi = v12963;

    // 0x141fb09db: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8956;

    // 0x141fb09df: imul rcx, rdx
    rcx = t427;

    // 0x141fb09f1: mov r14, rsi
    r14 = v12983;

    // 0x141fb09f8: add r14, rcx
    r14 = v12979;

    // 0x141fb0a03: imul rax, rdx
    rax = t428;

    // 0x141fb0a07: add rax, rsi
    rax = v13009;

    // 0x141fb0a0a: add rax, qword ptr [rbp - 0xe0]
    rax = t429;

    // 0x141fb0a11: imul r13, rdx
    r13 = t430;

    // 0x141fb0a15: add r13, rsi
    r13 = v13029;

    // 0x141fb0a1c: add r14, rax
    r14 = v12995;

    // 0x141fb0a1f: sub r13, rax
    r13 = v13033;

    // 0x141fb0a26: add r13, r14
    r13 = v13045;

    // 0x141fb0a29: mov rax, qword ptr [rbp - 0xc0]
    rax = v11146;

    // 0x141fb0a30: or rax, qword ptr [rbp - 0xc8]
    rax = t431;

    // 0x141fb0a37: mov r14d, edx
    r14 = t432;

    // 0x141fb0a3a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8969;

    // 0x141fb0a3e: sub rsi, r14
    rsi = t433;

    // 0x141fb0a41: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11581;

    // 0x141fb0a45: or rdx, r10
    rdx = v12937;

    // 0x141fb0a48: mov cl, byte ptr [rbp - 2]
    rcx = t434;

    // 0x141fb0a4e: or rax, qword ptr [rbp - 0xd0]
    rax = t435;

    // 0x141fb0a55: mov rax, qword ptr [rbp - 0xf8]
    rax = v7983;

    // 0x141fb0a5c: mov r8, qword ptr [rbp - 0x18]
    r8 = v12223;

    // 0x141fb0a63: mov r8, qword ptr [rbp - 0x60]
    r8 = v12401;

    // 0x141fb0a6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v12525;

    // 0x141fb0a77: mov r8, qword ptr [rbp - 0x58]
    r8 = v12763;

    // 0x141fb0a90: mov r13, rax
    r13 = v13120;

    // 0x141fb0a93: setne al
    rax = t436;

    // 0x141fb0a96: or al, cl
    rax = t437;

    // 0x141fb0a98: and al, r11b
    rax = t438;

    // 0x141fb0a9b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9169;

    // 0x141fb0aa2: or rdi, rbx
    rdi = v13225;

    // 0x141fb0aa5: mov rcx, r15
    rcx = v12678;

    // 0x141fb0aa8: mov r9, qword ptr [rbp - 0x80]
    r9 = v11609;

    // 0x141fb0aac: or rcx, r9
    rcx = v13236;

    // 0x141fb0aaf: or rdi, r10
    rdi = v13227;

    // 0x141fb0ab2: or rdi, rcx
    rdi = v13245;

    // 0x141fb0ab5: or rcx, rdx
    rcx = v13097;

    // 0x141fb0ab8: movzx eax, al
    rax = t439;

    // 0x141fb0abb: or rcx, rax
    rcx = v13268;

    // 0x141fb0abe: imul rcx, rsi
    rcx = t440;

    // 0x141fb0ac2: add rcx, r14
    rcx = t441;

    // 0x141fb0ad6: imul rax, rdi
    rax = v13300;

    // 0x141fb0ae7: mov rdi, qword ptr [rbp - 0x118]
    rdi = v8982;

    // 0x141fb0aee: imul rcx, rdi
    rcx = v13316;

    // 0x141fb0af9: mov r8, qword ptr [rbp - 0x120]
    r8 = v8995;

    // 0x141fb0b00: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9539;

    // 0x141fb0b07: sub r8, rsi
    r8 = v13333;

    // 0x141fb0b0a: or rdx, r9
    rdx = v13236;

    // 0x141fb0b0d: mov rax, qword ptr [rbp - 0x30]
    rax = v12432;

    // 0x141fb0b11: or rdx, rax
    rdx = v13352;

    // 0x141fb0b18: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9387;

    // 0x141fb0b1f: sub rdi, rcx
    rdi = v13316;

    // 0x141fb0b22: mov r11, qword ptr [rbp - 0x20]
    r11 = v11019;

    // 0x141fb0b2a: add rdi, rcx
    rdi = v13365;

    // 0x141fb0b2d: sub rcx, rsi
    rcx = v13365;

    // 0x141fb0b30: sub rcx, rax
    rcx = v13389;

    // 0x141fb0b38: add rsi, rax
    rsi = v13361;

    // 0x141fb0b3b: sub r8, rax
    r8 = v13337;

    // 0x141fb0b3e: add rsi, rcx
    rsi = v13405;

    // 0x141fb0b41: sub r8, rcx
    r8 = v13417;

    // 0x141fb0b44: mov rax, r8
    rax = v13433;

    // 0x141fb0b4c: add rax, rsi
    rax = v13425;

    // 0x141fb0b56: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9008;

    // 0x141fb0b5d: mov rax, rcx
    rax = v13466;

    // 0x141fb0b60: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9036;

    // 0x141fb0b67: sub rax, rsi
    rax = v13468;

    // 0x141fb0b6a: or rdx, r15
    rdx = v12678;

    // 0x141fb0b71: add rdx, rsi
    rdx = v13470;

    // 0x141fb0b7b: mov eax, ecx
    rax = t442;

    // 0x141fb0b7d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9021;

    // 0x141fb0b84: sub rcx, rdi
    rcx = v13513;

    // 0x141fb0b87: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12306;

    // 0x141fb0b8f: sub rax, rdi
    rax = v13511;

    // 0x141fb0b92: add rdi, rdx
    rdi = v13525;

    // 0x141fb0b95: sub rax, rdx
    rax = v13529;

    // 0x141fb0b98: sub rcx, rdx
    rcx = v13515;

    // 0x141fb0b9f: add rdi, rax
    rdi = v13561;

    // 0x141fb0ba2: sub rcx, rax
    rcx = v13553;

    // 0x141fb0ba9: add rcx, rdi
    rcx = v13565;

    // 0x141fb0bb3: mov rax, qword ptr [rbp - 0xd8]
    rax = v11239;

    // 0x141fb0bba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12100;

    // 0x141fb0bc1: sub rdx, rax
    rdx = t443;

    // 0x141fb0bc4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8748;

    // 0x141fb0bcb: add rax, rsi
    rax = t444;

    // 0x141fb0bd8: sub rcx, rax
    rcx = t445;

    // 0x141fb0bdb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11581;

    // 0x141fb0be3: sub rdx, rcx
    rdx = v13608;

    // 0x141fb0be6: mov r8, rdx
    r8 = v13642;

    // 0x141fb0bf3: add rdx, r8
    rdx = t446;

    // 0x141fb0bf6: add rcx, rax
    rcx = v13618;

    // 0x141fb0c03: add rax, rcx
    rax = t447;

    // 0x141fb0c0a: add rax, rdx
    rax = v13672;

    // 0x141fb0c32: mov r8, r11
    r8 = v13375;

    // 0x141fb0c51: add rcx, r8
    rcx = v13738;

    // 0x141fb0c5c: sub r8, rcx
    r8 = v13734;

    // 0x141fb0c69: add rdx, r8
    rdx = v13760;

    // 0x141fb0c70: sub r8, rdx
    r8 = v13752;

    // 0x141fb0c7d: add rsi, r8
    rsi = v13782;

    // 0x141fb0c84: sub r8, rsi
    r8 = v13774;

    // 0x141fb0c91: add rdi, r8
    rdi = v13804;

    // 0x141fb0c98: sub r8, rdi
    r8 = v13796;

    // 0x141fb0c9b: mov r9, r8
    r9 = v13818;

    // 0x141fb0ca8: add r8, r9
    r8 = v13828;

    // 0x141fb0caf: add rax, qword ptr [rbp - 0xa0]
    rax = v8941;

    // 0x141fb0cb6: add rax, rcx
    rax = v13842;

    // 0x141fb0cb9: add rax, rdx
    rax = v13850;

    // 0x141fb0cbc: add rax, rsi
    rax = v13858;

    // 0x141fb0cbf: add rax, rdi
    rax = v13866;

    // 0x141fb0cc2: add rax, r8
    rax = v13874;

    // 0x141fb0cd6: mov r12, r13
    r12 = v13207;

    // 0x141fb0ce0: pop rbp
    rbp = v8721;

    // 0x1403eab02: mov rsp, r12
    rsp = v13908;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13135;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13148;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12704;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13172;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12971;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13065;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13281;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13318;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8364;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13447;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13491;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13585;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13942;

    // 0x14014ff7b: mov rax, rcx
    rax = v13936;

    // 0x14014ff88: mov r10, rsi
    r10 = v14070;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14078;

    // 0x14014ff96: mov rcx, r10
    rcx = v14078;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13992;

    // 0x14014ffa3: xor rbx, r10
    rbx = v14100;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v14116;

    // 0x14014ffb1: or rax, r9
    rax = v13966;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v14165;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v14167;

    // 0x140150003: sub r9, rdx
    r9 = v14187;

    // 0x140150006: mov rdx, rax
    rdx = v14134;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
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
    *(uint8_t*)0x7fff001fee77 = t455;
    *(uint8_t*)0x7fff001fee76 = t456;
    *(uint8_t*)0x7fff001fee75 = t457;
    *(uint8_t*)0x7fff001fee74 = t458;
    *(uint8_t*)0x7fff001fee73 = t459;
    *(uint8_t*)0x7fff001fee72 = t460;
    *(uint8_t*)0x7fff001fee71 = t461;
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
    *(uint8_t*)0x7fff001fee97 = t462;
    *(uint8_t*)0x7fff001fee96 = t463;
    *(uint8_t*)0x7fff001fee95 = t464;
    *(uint8_t*)0x7fff001fee94 = t465;
    *(uint8_t*)0x7fff001fee93 = t466;
    *(uint8_t*)0x7fff001fee92 = t467;
    *(uint8_t*)0x7fff001fee91 = t468;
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
    *(uint8_t*)0x7fff001feecf = t469;
    *(uint8_t*)0x7fff001feece = t470;
    *(uint8_t*)0x7fff001feecd = t471;
    *(uint8_t*)0x7fff001feecc = t472;
    *(uint8_t*)0x7fff001feecb = t473;
    *(uint8_t*)0x7fff001feeca = t474;
    *(uint8_t*)0x7fff001feec9 = t475;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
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
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t490;
    *(uint8_t*)0x7fff001fef3e = t491;
    *(uint8_t*)0x7fff001fef3d = t492;
    *(uint8_t*)0x7fff001fef3c = t493;
    *(uint8_t*)0x7fff001fef3b = t494;
    *(uint8_t*)0x7fff001fef3a = t495;
    *(uint8_t*)0x7fff001fef39 = t496;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t511;
    *(uint8_t*)0x7fff001fef96 = t512;
    *(uint8_t*)0x7fff001fef95 = t513;
    *(uint8_t*)0x7fff001fef94 = t514;
    *(uint8_t*)0x7fff001fef93 = t515;
    *(uint8_t*)0x7fff001fef92 = t516;
    *(uint8_t*)0x7fff001fef91 = t517;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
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

    // 0x140497d4b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d036dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d036ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d036ff: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140594c1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140594c50: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t532;
    *(uint8_t*)0x7fff001fed7e = t533;
    *(uint8_t*)0x7fff001fed7d = t534;
    *(uint8_t*)0x7fff001fed7c = t535;
    *(uint8_t*)0x7fff001fed7b = t536;
    *(uint8_t*)0x7fff001fed7a = t537;
    *(uint8_t*)0x7fff001fed79 = t538;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x140594c71: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc034553f39febba3;

    // 0x140594c84: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc034553f39febba4;

    // 0x140594c9a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x65f3a23601176da;

    // 0x140594cb6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x65f3a23601176d9;

    // 0x140594cc5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2936;

    // 0x140594cd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x140594ce4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x140594cf5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x89d55a7330d26b12;

    // 0x140594d71: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2913;

    // 0x140594d94: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v3066;

    // 0x140594db6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3228;

    // 0x140594dc0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x140594dc7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3262;

    // 0x140594e0f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xeaafed82a9e4799b;

    // 0x140594e1f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3372;

    // 0x140594e96: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v3445;

    // 0x140594ecc: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3494;

    // 0x140594f22: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3249;

    // 0x140594f29: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2934;

    // 0x140594fd8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t546;
    *(uint8_t*)0x7fff001fed3e = t547;
    *(uint8_t*)0x7fff001fed3d = t548;
    *(uint8_t*)0x7fff001fed3c = t549;
    *(uint8_t*)0x7fff001fed3b = t550;
    *(uint8_t*)0x7fff001fed3a = t551;
    *(uint8_t*)0x7fff001fed39 = t552;
    *(uint64_t*)0x7fff001fed38 = v3779;

    // 0x140594fec: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t553;
    *(uint8_t*)0x7fff001fedb6 = t554;
    *(uint8_t*)0x7fff001fedb5 = t555;
    *(uint8_t*)0x7fff001fedb4 = t556;
    *(uint8_t*)0x7fff001fedb3 = t557;
    *(uint8_t*)0x7fff001fedb2 = t558;
    *(uint8_t*)0x7fff001fedb1 = t559;
    *(uint64_t*)0x7fff001fedb0 = v3730;

    // 0x140595031: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4013;

    // 0x140595038: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3017;

    // 0x140595050: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4062;

    // 0x14059505f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4082;

    // 0x140595069: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4100;

    // 0x140595073: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4113;

    // 0x14059507a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4131;

    // 0x140595084: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4144;

    // 0x140595094: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4171;

    // 0x1405950b6: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1405950c6: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t560;
    *(uint8_t*)0x7fff001fecee = t561;
    *(uint8_t*)0x7fff001feced = t562;
    *(uint8_t*)0x7fff001fecec = t563;
    *(uint8_t*)0x7fff001feceb = t564;
    *(uint8_t*)0x7fff001fecea = t565;
    *(uint8_t*)0x7fff001fece9 = t566;
    *(uint64_t*)0x7fff001fece8 = v4216;

    // 0x1405950d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4231;

    // 0x1405950dd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t567;
    *(uint8_t*)0x7fff001fed36 = t568;
    *(uint8_t*)0x7fff001fed35 = t569;
    *(uint8_t*)0x7fff001fed34 = t570;
    *(uint8_t*)0x7fff001fed33 = t571;
    *(uint8_t*)0x7fff001fed32 = t572;
    *(uint8_t*)0x7fff001fed31 = t573;
    *(uint64_t*)0x7fff001fed30 = v4244;

    // 0x1405950ec: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v4257;

    // 0x1405950fb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t574;
    *(uint8_t*)0x7fff001fedae = t575;
    *(uint8_t*)0x7fff001fedad = t576;
    *(uint8_t*)0x7fff001fedac = t577;
    *(uint8_t*)0x7fff001fedab = t578;
    *(uint8_t*)0x7fff001fedaa = t579;
    *(uint8_t*)0x7fff001feda9 = t580;
    *(uint64_t*)0x7fff001feda8 = v4270;

    // 0x140595112: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t581;
    *(uint8_t*)0x7fff001fecd6 = t582;
    *(uint8_t*)0x7fff001fecd5 = t583;
    *(uint8_t*)0x7fff001fecd4 = t584;
    *(uint8_t*)0x7fff001fecd3 = t585;
    *(uint8_t*)0x7fff001fecd2 = t586;
    *(uint8_t*)0x7fff001fecd1 = t587;
    *(uint64_t*)0x7fff001fecd0 = v4285;

    // 0x140595121: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xa5;
    *(uint8_t*)0x7fff001fecde = 0x1b;
    *(uint8_t*)0x7fff001fecdd = 0xa7;
    *(uint8_t*)0x7fff001fecdc = 0xac;
    *(uint8_t*)0x7fff001fecdb = 0xde;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xd5;
    *(uint64_t*)0x7fff001fecd8 = v4298;

    // 0x140595150: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t588;
    *(uint8_t*)0x7fff001fed1e = t589;
    *(uint8_t*)0x7fff001fed1d = t590;
    *(uint8_t*)0x7fff001fed1c = t591;
    *(uint8_t*)0x7fff001fed1b = t592;
    *(uint8_t*)0x7fff001fed1a = t593;
    *(uint8_t*)0x7fff001fed19 = t594;
    *(uint64_t*)0x7fff001fed18 = v4321;

    // 0x14059515a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t595;
    *(uint8_t*)0x7fff001fed26 = t596;
    *(uint8_t*)0x7fff001fed25 = t597;
    *(uint8_t*)0x7fff001fed24 = t598;
    *(uint8_t*)0x7fff001fed23 = t599;
    *(uint8_t*)0x7fff001fed22 = t600;
    *(uint8_t*)0x7fff001fed21 = t601;
    *(uint64_t*)0x7fff001fed20 = v4340;

    // 0x140595182: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4372;

    // 0x1405951b6: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t602;
    *(uint8_t*)0x7fff001fed2e = t603;
    *(uint8_t*)0x7fff001fed2d = t604;
    *(uint8_t*)0x7fff001fed2c = t605;
    *(uint8_t*)0x7fff001fed2b = t606;
    *(uint8_t*)0x7fff001fed2a = t607;
    *(uint8_t*)0x7fff001fed29 = t608;
    *(uint64_t*)0x7fff001fed28 = v4440;

    // 0x1405951dc: cmp rbx, r11
    *(bytes<0>*)<sym> = t609;

    // 0x1405951df: adc r12d, 0
    *(bytes<0>*)<sym> = t610;

    // 0x1405951fe: cmp r10, rcx
    *(bytes<0>*)<sym> = v4523;

    // 0x14059523f: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4623;

    // 0x140595287: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4721;

    // 0x14059529b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4749;

    // 0x1405952a8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t611;
    *(uint8_t*)0x7fff001fee1e = t612;
    *(uint8_t*)0x7fff001fee1d = t613;
    *(uint8_t*)0x7fff001fee1c = t614;
    *(uint8_t*)0x7fff001fee1b = t615;
    *(uint8_t*)0x7fff001fee1a = t616;
    *(uint8_t*)0x7fff001fee19 = t617;
    *(uint64_t*)0x7fff001fee18 = v4772;

    // 0x1405952c6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595331: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4964;

    // 0x140595355: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t618;
    *(uint8_t*)0x7fff001fed56 = t619;
    *(uint8_t*)0x7fff001fed55 = t620;
    *(uint8_t*)0x7fff001fed54 = t621;
    *(uint8_t*)0x7fff001fed53 = t622;
    *(uint8_t*)0x7fff001fed52 = t623;
    *(uint8_t*)0x7fff001fed51 = t624;
    *(uint64_t*)0x7fff001fed50 = v5005;

    // 0x140595371: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t625;
    *(uint8_t*)0x7fff001fee16 = t626;
    *(uint8_t*)0x7fff001fee15 = t627;
    *(uint8_t*)0x7fff001fee14 = t628;
    *(uint8_t*)0x7fff001fee13 = t629;
    *(uint8_t*)0x7fff001fee12 = t630;
    *(uint8_t*)0x7fff001fee11 = t631;
    *(uint64_t*)0x7fff001fee10 = v5058;

    // 0x140595378: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t632;
    *(uint8_t*)0x7fff001fed76 = t633;
    *(uint8_t*)0x7fff001fed75 = t634;
    *(uint8_t*)0x7fff001fed74 = t635;
    *(uint8_t*)0x7fff001fed73 = t636;
    *(uint8_t*)0x7fff001fed72 = t637;
    *(uint8_t*)0x7fff001fed71 = t638;
    *(uint64_t*)0x7fff001fed70 = v5076;

    // 0x140595385: mov ebx, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x140595388: and ebx, 0x7ffff
    *(bytes<0>*)<sym> = t640;

    // 0x14059538e: add ebx, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x140595390: and r9d, 0xfff80000
    *(bytes<0>*)<sym> = t642;

    // 0x14059539e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t643;
    *(uint8_t*)0x7fff001fed6e = t644;
    *(uint8_t*)0x7fff001fed6d = t645;
    *(uint8_t*)0x7fff001fed6c = t646;
    *(uint8_t*)0x7fff001fed6b = t647;
    *(uint8_t*)0x7fff001fed6a = t648;
    *(uint8_t*)0x7fff001fed69 = t649;
    *(uint64_t*)0x7fff001fed68 = v5133;

    // 0x1405953af: add r8d, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x1405953b2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t651;
    *(uint8_t*)0x7fff001fed66 = t652;
    *(uint8_t*)0x7fff001fed65 = t653;
    *(uint8_t*)0x7fff001fed64 = t654;
    *(uint8_t*)0x7fff001fed63 = t655;
    *(uint8_t*)0x7fff001fed62 = t656;
    *(uint8_t*)0x7fff001fed61 = t657;
    *(uint64_t*)0x7fff001fed60 = v5168;

    // 0x1405953bb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffca1a000000;

    // 0x1405953c1: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5202;

    // 0x1405953e7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffffb5e630ec0f;

    // 0x1405953ef: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140595401: add eax, esi
    *(bytes<0>*)<sym> = t658;

    // 0x14059540e: mov dword ptr [rbp - 0x6c], r14d
    *(uint32_t*)0x7fff001fedc4 = 0x914000;

    // 0x140595419: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = t659;

    // 0x140595435: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x373bff77fe;

    // 0x140595440: sub eax, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x140595443: lea edi, [rax + r15]
    *(bytes<0>*)<sym> = t661;

    // 0x140595447: sub edi, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x14059544a: lea edi, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t663;

    // 0x140595452: add edi, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x140595454: and esi, edi
    *(bytes<0>*)<sym> = t665;

    // 0x140595467: cmp r8, rdx
    *(bytes<0>*)<sym> = t666;

    // 0x14059546a: adc eax, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x14059546d: sub eax, r14d
    *(bytes<0>*)<sym> = t668;

    // 0x140595470: cmp r8, r13
    *(bytes<0>*)<sym> = t669;

    // 0x14059547f: lea r8d, [rbx + r9*2]
    *(bytes<0>*)<sym> = t670;

    // 0x140595483: sbb eax, esi
    *(bytes<0>*)<sym> = t671;

    // 0x140595485: add eax, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x14059549f: shr r8d, 1
    *(bytes<0>*)<sym> = t673;

    // 0x1405954af: cmp rax, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x1405954b2: adc r8d, 0x1cf13f0
    *(bytes<0>*)<sym> = t675;

    // 0x1405954c3: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5453;

    // 0x1405954e7: cmp rax, r8
    *(bytes<0>*)<sym> = v5592;

    // 0x140595531: cmp r10, r9
    *(bytes<0>*)<sym> = 0x1000000000;

    // 0x14059558f: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffffaa8e560000;

    // 0x1405955a0: and eax, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1405955a9: add esi, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x1405955b2: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t678;

    // 0x1405955b8: sub esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t679;

    // 0x1405955bb: cmp rdx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t680;

    // 0x1405955bf: adc esi, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x1405955c2: sub esi, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x1405955c8: cmp rdx, r11
    *(bytes<0>*)<sym> = t683;

    // 0x1405955cb: sbb esi, eax
    *(bytes<0>*)<sym> = t684;

    // 0x1405955cd: add esi, 0x1cca110
    *(bytes<0>*)<sym> = t685;

    // 0x1405956be: cmp r8, rax
    *(bytes<0>*)<sym> = t686;

    // 0x1405956c4: and ecx, edx
    *(bytes<0>*)<sym> = t687;

    // 0x1405956d4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t688;
    *(uint8_t*)0x7fff001fedf6 = t689;
    *(uint8_t*)0x7fff001fedf5 = t690;
    *(uint8_t*)0x7fff001fedf4 = t691;
    *(uint8_t*)0x7fff001fedf3 = t692;
    *(uint8_t*)0x7fff001fedf2 = t693;
    *(uint8_t*)0x7fff001fedf1 = t694;
    *(uint64_t*)0x7fff001fedf0 = v5549;

    // 0x1405956ec: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t695;
    *(uint8_t*)0x7fff001fee26 = t696;
    *(uint8_t*)0x7fff001fee25 = t697;
    *(uint8_t*)0x7fff001fee24 = t698;
    *(uint8_t*)0x7fff001fee23 = t699;
    *(uint8_t*)0x7fff001fee22 = t700;
    *(uint8_t*)0x7fff001fee21 = t701;
    *(uint64_t*)0x7fff001fee20 = v6332;

    // 0x140595788: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595790: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405957cd: cmp r15, r12
    *(bytes<0>*)<sym> = v6426;

    // 0x1405957d4: cmp r11, r12
    *(bytes<0>*)<sym> = v6459;

    // 0x14059582d: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595833: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595843: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059584b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595875: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6906;

    // 0x1405958a6: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x52f = t702;
    *(uint8_t*)0x52e = t703;
    *(uint8_t*)0x52d = t704;
    *(uint8_t*)0x52c = t705;
    *(uint8_t*)0x52b = t706;
    *(uint8_t*)0x52a = t707;
    *(uint8_t*)0x529 = t708;
    *(uint64_t*)0x528 = v6962;

    // 0x1405959d2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x268616ef2ff558c4;

    // 0x140595b3f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7716;

    // 0x140595b4a: mov esi, edx
    *(bytes<0>*)<sym> = t709;

    // 0x140595b4c: and esi, 0xefeaa17c
    *(bytes<0>*)<sym> = t710;

    // 0x140595b89: and r10d, 0x368a8b91
    *(bytes<0>*)<sym> = t711;

    // 0x140595b90: cmp r9, rsi
    *(bytes<0>*)<sym> = t712;

    // 0x140595b93: adc r8d, 0
    *(bytes<0>*)<sym> = t713;

    // 0x140595b9a: cmp r9, rdi
    *(bytes<0>*)<sym> = t714;

    // 0x140595b9d: sbb r8d, r10d
    *(bytes<0>*)<sym> = t715;

    // 0x140595ba0: add r8d, 0x3b4545c8
    *(bytes<0>*)<sym> = t716;

    // 0x140595be4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7921;

    // 0x140595c09: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v7724;

    // 0x140595c0d: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t717;
    *(uint8_t*)0x7fff001fee4e = t718;
    *(uint8_t*)0x7fff001fee4d = t719;
    *(uint8_t*)0x7fff001fee4c = t720;
    *(uint8_t*)0x7fff001fee4b = t721;
    *(uint8_t*)0x7fff001fee4a = t722;
    *(uint8_t*)0x7fff001fee49 = t723;
    *(uint64_t*)0x7fff001fee48 = v7975;

    // 0x140595c5e: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t724;
    *(uint8_t*)0x7fff001fee76 = t725;
    *(uint8_t*)0x7fff001fee75 = t726;
    *(uint8_t*)0x7fff001fee74 = t727;
    *(uint8_t*)0x7fff001fee73 = t728;
    *(uint8_t*)0x7fff001fee72 = t729;
    *(uint8_t*)0x7fff001fee71 = t730;
    *(uint64_t*)0x7fff001fee70 = v8088;

    // 0x140595c84: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t731;
    *(uint8_t*)0x7fff001fee96 = t732;
    *(uint8_t*)0x7fff001fee95 = t733;
    *(uint8_t*)0x7fff001fee94 = t734;
    *(uint8_t*)0x7fff001fee93 = t735;
    *(uint8_t*)0x7fff001fee92 = t736;
    *(uint8_t*)0x7fff001fee91 = t737;
    *(uint64_t*)0x7fff001fee90 = v8119;

    // 0x140595d0d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t738;
    *(uint8_t*)0x7fff001fef36 = t739;
    *(uint8_t*)0x7fff001fef35 = t740;
    *(uint8_t*)0x7fff001fef34 = t741;
    *(uint8_t*)0x7fff001fef33 = t742;
    *(uint8_t*)0x7fff001fef32 = t743;
    *(uint8_t*)0x7fff001fef31 = t744;
    *(uint64_t*)0x7fff001fef30 = v8276;

    // 0x140595d1c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t745;
    *(uint8_t*)0x7fff001fef46 = t746;
    *(uint8_t*)0x7fff001fef45 = t747;
    *(uint8_t*)0x7fff001fef44 = t748;
    *(uint8_t*)0x7fff001fef43 = t749;
    *(uint8_t*)0x7fff001fef42 = t750;
    *(uint8_t*)0x7fff001fef41 = t751;
    *(uint64_t*)0x7fff001fef40 = v8295;

    // 0x140595d53: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t752;
    *(uint8_t*)0x7fff001fef66 = t753;
    *(uint8_t*)0x7fff001fef65 = t754;
    *(uint8_t*)0x7fff001fef64 = t755;
    *(uint8_t*)0x7fff001fef63 = t756;
    *(uint8_t*)0x7fff001fef62 = t757;
    *(uint8_t*)0x7fff001fef61 = t758;
    *(uint64_t*)0x7fff001fef60 = v8364;

    // 0x140595d6c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t759;
    *(uint8_t*)0x7fff001fef96 = t760;
    *(uint8_t*)0x7fff001fef95 = t761;
    *(uint8_t*)0x7fff001fef94 = t762;
    *(uint8_t*)0x7fff001fef93 = t763;
    *(uint8_t*)0x7fff001fef92 = t764;
    *(uint8_t*)0x7fff001fef91 = t765;
    *(uint64_t*)0x7fff001fef90 = v8397;

    // 0x140595d9c: cmp rsi, rax
    *(bytes<0>*)<sym> = v8439;

    // 0x140595dcb: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t766;
    *(uint8_t*)0x7fff001fefb6 = t767;
    *(uint8_t*)0x7fff001fefb5 = t768;
    *(uint8_t*)0x7fff001fefb4 = t769;
    *(uint8_t*)0x7fff001fefb3 = t770;
    *(uint8_t*)0x7fff001fefb2 = t771;
    *(uint8_t*)0x7fff001fefb1 = t772;
    *(uint64_t*)0x7fff001fefb0 = v8525;

    // 0x140595df9: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8568;

    // 0x141fafc71: push rbp
    *(uint8_t*)0x7fff001fee37 = t773;
    *(uint8_t*)0x7fff001fee36 = t774;
    *(uint8_t*)0x7fff001fee35 = t775;
    *(uint8_t*)0x7fff001fee34 = t776;
    *(uint8_t*)0x7fff001fee33 = t777;
    *(uint8_t*)0x7fff001fee32 = t778;
    *(uint8_t*)0x7fff001fee31 = t779;
    *(uint64_t*)0x7fff001fee30 = v8721;

    // 0x141fafc80: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x96;
    *(uint8_t*)0x7fff001fed8d = 0xaa;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0x6;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v8748;

    // 0x141fafc8c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t780;
    *(uint8_t*)0x7fff001fedd6 = t781;
    *(uint8_t*)0x7fff001fedd5 = t782;
    *(uint8_t*)0x7fff001fedd4 = t783;
    *(uint8_t*)0x7fff001fedd3 = t784;
    *(uint8_t*)0x7fff001fedd2 = t785;
    *(uint8_t*)0x7fff001fedd1 = t786;
    *(uint64_t*)0x7fff001fedd0 = v8761;

    // 0x141fafc95: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t787;
    *(uint8_t*)0x7fff001fedc6 = t788;
    *(uint8_t*)0x7fff001fedc5 = t789;
    *(uint8_t*)0x7fff001fedc4 = t790;
    *(uint8_t*)0x7fff001fedc3 = t791;
    *(uint8_t*)0x7fff001fedc2 = t792;
    *(uint8_t*)0x7fff001fedc1 = t793;
    *(uint64_t*)0x7fff001fedc0 = v8774;

    // 0x141fafcb8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfb6d0249742a629d;

    // 0x141fafcbb: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141fafccb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfb6d0249742a629e;

    // 0x141fafd04: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8869;

    // 0x141fafd17: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t794;
    *(uint8_t*)0x7fff001fee0e = t795;
    *(uint8_t*)0x7fff001fee0d = t796;
    *(uint8_t*)0x7fff001fee0c = t797;
    *(uint8_t*)0x7fff001fee0b = t798;
    *(uint8_t*)0x7fff001fee0a = t799;
    *(uint8_t*)0x7fff001fee09 = t800;
    *(uint64_t*)0x7fff001fee08 = v8902;

    // 0x141fafd23: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t801;
    *(uint8_t*)0x7fff001feda6 = t802;
    *(uint8_t*)0x7fff001feda5 = t803;
    *(uint8_t*)0x7fff001feda4 = t804;
    *(uint8_t*)0x7fff001feda3 = t805;
    *(uint8_t*)0x7fff001feda2 = t806;
    *(uint8_t*)0x7fff001feda1 = t807;
    *(uint64_t*)0x7fff001feda0 = v8915;

    // 0x141fafd32: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8928;

    // 0x141fafd46: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t808;
    *(uint8_t*)0x7fff001fed36 = t809;
    *(uint8_t*)0x7fff001fed35 = t810;
    *(uint8_t*)0x7fff001fed34 = t811;
    *(uint8_t*)0x7fff001fed33 = t812;
    *(uint8_t*)0x7fff001fed32 = t813;
    *(uint8_t*)0x7fff001fed31 = t814;
    *(uint64_t*)0x7fff001fed30 = v8943;

    // 0x141fafd55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t815;
    *(uint8_t*)0x7fff001fedee = t816;
    *(uint8_t*)0x7fff001feded = t817;
    *(uint8_t*)0x7fff001fedec = t818;
    *(uint8_t*)0x7fff001fedeb = t819;
    *(uint8_t*)0x7fff001fedea = t820;
    *(uint8_t*)0x7fff001fede9 = t821;
    *(uint64_t*)0x7fff001fede8 = v8956;

    // 0x141fafd61: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t822;
    *(uint8_t*)0x7fff001fedce = t823;
    *(uint8_t*)0x7fff001fedcd = t824;
    *(uint8_t*)0x7fff001fedcc = t825;
    *(uint8_t*)0x7fff001fedcb = t826;
    *(uint8_t*)0x7fff001fedca = t827;
    *(uint8_t*)0x7fff001fedc9 = t828;
    *(uint64_t*)0x7fff001fedc8 = v8969;

    // 0x141fafd6d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t829;
    *(uint8_t*)0x7fff001fed1e = t830;
    *(uint8_t*)0x7fff001fed1d = t831;
    *(uint8_t*)0x7fff001fed1c = t832;
    *(uint8_t*)0x7fff001fed1b = t833;
    *(uint8_t*)0x7fff001fed1a = t834;
    *(uint8_t*)0x7fff001fed19 = t835;
    *(uint64_t*)0x7fff001fed18 = v8982;

    // 0x141fafd7c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t836;
    *(uint8_t*)0x7fff001fed16 = t837;
    *(uint8_t*)0x7fff001fed15 = t838;
    *(uint8_t*)0x7fff001fed14 = t839;
    *(uint8_t*)0x7fff001fed13 = t840;
    *(uint8_t*)0x7fff001fed12 = t841;
    *(uint8_t*)0x7fff001fed11 = t842;
    *(uint64_t*)0x7fff001fed10 = v8995;

    // 0x141fafd8b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t843;
    *(uint8_t*)0x7fff001fed06 = t844;
    *(uint8_t*)0x7fff001fed05 = t845;
    *(uint8_t*)0x7fff001fed04 = t846;
    *(uint8_t*)0x7fff001fed03 = t847;
    *(uint8_t*)0x7fff001fed02 = t848;
    *(uint8_t*)0x7fff001fed01 = t849;
    *(uint64_t*)0x7fff001fed00 = v9008;

    // 0x141fafd9a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t850;
    *(uint8_t*)0x7fff001fecfe = t851;
    *(uint8_t*)0x7fff001fecfd = t852;
    *(uint8_t*)0x7fff001fecfc = t853;
    *(uint8_t*)0x7fff001fecfb = t854;
    *(uint8_t*)0x7fff001fecfa = t855;
    *(uint8_t*)0x7fff001fecf9 = t856;
    *(uint64_t*)0x7fff001fecf8 = v9021;

    // 0x141fafdaf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9036;

    // 0x141fafddc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8833;

    // 0x141fafe1a: cmp rax, r8
    *(bytes<0>*)<sym> = 0xe38f31442671a2d3;

    // 0x141fafe20: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9169;

    // 0x141fafe33: cmp rax, r8
    *(bytes<0>*)<sym> = 0xe38f31442671a2d4;

    // 0x141fafe4c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v8941;

    // 0x141fafe7a: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x9e00da0d8b56ae21;

    // 0x141fafe81: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v9286;

    // 0x141fafe92: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x9e00da0d8b56ae22;

    // 0x141fafea7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9320;

    // 0x141fafecf: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9387;

    // 0x141faff27: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9199;

    // 0x141faff4a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9539;

    // 0x141faff87: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x29;
    *(uint8_t*)0x7fff001fed46 = 0x77;
    *(uint8_t*)0x7fff001fed45 = 0x18;
    *(uint8_t*)0x7fff001fed44 = 0xa6;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0xe6;
    *(uint64_t*)0x7fff001fed40 = v9589;

    // 0x141faff9b: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x85;
    *(uint8_t*)0x7fff001fed4e = 0xcf;
    *(uint8_t*)0x7fff001fed4d = 0xf6;
    *(uint8_t*)0x7fff001fed4c = 0x31;
    *(uint8_t*)0x7fff001fed4b = 0xeb;
    *(uint8_t*)0x7fff001fed4a = 0x63;
    *(uint8_t*)0x7fff001fed49 = 0xfb;
    *(uint64_t*)0x7fff001fed48 = v9609;

    // 0x141faffa2: mov qword ptr [r8 + r15], r9
    *(uint64_t*)0x7fff001fecf0 = v9609;

    // 0x141faffb0: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v9316;

    // 0x141faffb8: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fecf7 = t857;
    *(uint8_t*)0x7fff001fecf6 = t858;
    *(uint8_t*)0x7fff001fecf5 = t859;
    *(uint8_t*)0x7fff001fecf4 = t860;
    *(uint8_t*)0x7fff001fecf3 = t861;
    *(uint8_t*)0x7fff001fecf2 = t862;
    *(uint8_t*)0x7fff001fecf1 = t863;
    *(uint64_t*)0x7fff001fecf0 = v9670;

    // 0x141fb003e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9701;

    // 0x141fb0080: imul ecx, ecx, -0x5b
    *(bytes<0>*)<sym> = t864;

    // 0x141fb0083: add ecx, edx
    *(bytes<0>*)<sym> = t865;

    // 0x141fb00a9: adc r8d, ecx
    *(bytes<0>*)<sym> = t866;

    // 0x141fb00ac: mov ecx, eax
    *(bytes<0>*)<sym> = t867;

    // 0x141fb00ae: and ecx, 0x13c5c34f
    *(bytes<0>*)<sym> = t868;

    // 0x141fb00b4: add ecx, ecx
    *(bytes<0>*)<sym> = t869;

    // 0x141fb00bb: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t870;

    // 0x141fb00c3: and edi, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x141fb00c5: neg ecx
    *(bytes<0>*)<sym> = t872;

    // 0x141fb00c7: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t873;

    // 0x141fb00ca: add edx, 0x33c5c34f
    *(bytes<0>*)<sym> = t874;

    // 0x141fb00d0: and edx, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x141fb00e0: and r9d, 0x3bb754a9
    *(bytes<0>*)<sym> = t876;

    // 0x141fb00e9: cmp edi, esi
    *(bytes<0>*)<sym> = t877;

    // 0x141fb00ee: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v7983;

    // 0x141fb00f8: cmp edx, edi
    *(bytes<0>*)<sym> = t878;

    // 0x141fb00fe: add r15d, ecx
    *(bytes<0>*)<sym> = t879;

    // 0x141fb0106: add esi, r15d
    *(bytes<0>*)<sym> = t880;

    // 0x141fb010c: and r14d, ebx
    *(bytes<0>*)<sym> = t881;

    // 0x141fb010f: sub esi, r9d
    *(bytes<0>*)<sym> = t882;

    // 0x141fb0112: sub esi, r12d
    *(bytes<0>*)<sym> = t883;

    // 0x141fb0117: and edi, ebx
    *(bytes<0>*)<sym> = t884;

    // 0x141fb0127: shl r8d, 4
    *(bytes<0>*)<sym> = t885;

    // 0x141fb012b: or r8d, edx
    *(bytes<0>*)<sym> = t886;

    // 0x141fb0139: cmp r14d, edx
    *(bytes<0>*)<sym> = t887;

    // 0x141fb013f: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t888;

    // 0x141fb014d: add r9d, r12d
    *(bytes<0>*)<sym> = t889;

    // 0x141fb0150: neg r9d
    *(bytes<0>*)<sym> = t890;

    // 0x141fb0153: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t891;

    // 0x141fb0160: cmp edi, r14d
    *(bytes<0>*)<sym> = t892;

    // 0x141fb0180: movzx eax, cl
    *(bytes<0>*)<sym> = t893;
    *(bytes<0>*)<sym> = t894;

    // 0x141fb018a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t895;
    *(uint8_t*)0x7fff001fed56 = t896;
    *(uint8_t*)0x7fff001fed55 = t897;
    *(uint8_t*)0x7fff001fed54 = t898;
    *(uint8_t*)0x7fff001fed53 = t899;
    *(uint8_t*)0x7fff001fed52 = t900;
    *(uint8_t*)0x7fff001fed51 = t901;
    *(uint64_t*)0x7fff001fed50 = v10331;

    // 0x141fb02e5: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10401;

    // 0x141fb02ff: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x923c40634f59fb8e;

    // 0x141fb03a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t902;
    *(uint8_t*)0x7fff001fed6e = t903;
    *(uint8_t*)0x7fff001fed6d = t904;
    *(uint8_t*)0x7fff001fed6c = t905;
    *(uint8_t*)0x7fff001fed6b = t906;
    *(uint8_t*)0x7fff001fed6a = t907;
    *(uint8_t*)0x7fff001fed69 = t908;
    *(uint64_t*)0x7fff001fed68 = v10938;

    // 0x141fb03c3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t909;
    *(uint8_t*)0x7fff001fed66 = t910;
    *(uint8_t*)0x7fff001fed65 = t911;
    *(uint8_t*)0x7fff001fed64 = t912;
    *(uint8_t*)0x7fff001fed63 = t913;
    *(uint8_t*)0x7fff001fed62 = t914;
    *(uint8_t*)0x7fff001fed61 = t915;
    *(uint64_t*)0x7fff001fed60 = v10978;

    // 0x141fb03d3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x54;

    // 0x141fb03e2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11019;

    // 0x141fb044b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t916;
    *(uint8_t*)0x7fff001fed76 = t917;
    *(uint8_t*)0x7fff001fed75 = t918;
    *(uint8_t*)0x7fff001fed74 = t919;
    *(uint8_t*)0x7fff001fed73 = t920;
    *(uint8_t*)0x7fff001fed72 = t921;
    *(uint8_t*)0x7fff001fed71 = t922;
    *(uint64_t*)0x7fff001fed70 = v11146;

    // 0x141fb0483: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11210;

    // 0x141fb0494: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t923;
    *(uint8_t*)0x7fff001fed5e = t924;
    *(uint8_t*)0x7fff001fed5d = t925;
    *(uint8_t*)0x7fff001fed5c = t926;
    *(uint8_t*)0x7fff001fed5b = t927;
    *(uint8_t*)0x7fff001fed5a = t928;
    *(uint8_t*)0x7fff001fed59 = t929;
    *(uint64_t*)0x7fff001fed58 = v11239;

    // 0x141fb05bd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11581;

    // 0x141fb05d6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11609;

    // 0x141fb072e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12011;

    // 0x141fb076f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t930;
    *(uint8_t*)0x7fff001fed7e = t931;
    *(uint8_t*)0x7fff001fed7d = t932;
    *(uint8_t*)0x7fff001fed7c = t933;
    *(uint8_t*)0x7fff001fed7b = t934;
    *(uint8_t*)0x7fff001fed7a = t935;
    *(uint8_t*)0x7fff001fed79 = t936;
    *(uint64_t*)0x7fff001fed78 = v12100;

    // 0x141fb07d0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x99;
    *(uint8_t*)0x7fff001fee1e = 0xc0;
    *(uint8_t*)0x7fff001fee1d = 0xf3;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0x67;
    *(uint8_t*)0x7fff001fee1a = 0x16;
    *(uint8_t*)0x7fff001fee19 = 0xf6;
    *(uint64_t*)0x7fff001fee18 = v12223;

    // 0x141fb0801: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12282;

    // 0x141fb080f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12306;

    // 0x141fb083c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12217;

    // 0x141fb0846: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12401;

    // 0x141fb085e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12432;

    // 0x141fb0893: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12525;

    // 0x141fb0907: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12682;

    // 0x141fb0949: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t937;
    *(uint8_t*)0x7fff001fedde = t938;
    *(uint8_t*)0x7fff001feddd = t939;
    *(uint8_t*)0x7fff001feddc = t940;
    *(uint8_t*)0x7fff001feddb = t941;
    *(uint8_t*)0x7fff001fedda = t942;
    *(uint8_t*)0x7fff001fedd9 = t943;
    *(uint64_t*)0x7fff001fedd8 = v12763;

    // 0x141fb097a: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0986: cmp rcx, rdi
    *(bytes<0>*)<sym> = v12810;

    // 0x141fb0a37: mov r14d, edx
    *(bytes<0>*)<sym> = t944;

    // 0x141fb0a60: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = 0x99;
    *(uint8_t*)0x7fff001fee46 = 0xc0;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0xc2;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0x16;
    *(uint8_t*)0x7fff001fee41 = 0xf6;
    *(uint64_t*)0x7fff001fee40 = v13122;

    // 0x141fb0a67: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13135;

    // 0x141fb0a6f: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v13148;

    // 0x141fb0a73: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0xff;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0xff;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xff;
    *(uint64_t*)0x7fff001fee90 = v12704;

    // 0x141fb0a7b: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t945;
    *(uint8_t*)0x7fff001feece = t946;
    *(uint8_t*)0x7fff001feecd = t947;
    *(uint8_t*)0x7fff001feecc = t948;
    *(uint8_t*)0x7fff001feecb = t949;
    *(uint8_t*)0x7fff001feeca = t950;
    *(uint8_t*)0x7fff001feec9 = t951;
    *(uint64_t*)0x7fff001feec8 = v13172;

    // 0x141fb0a82: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12971;

    // 0x141fb0a89: mov qword ptr [rax + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t952;
    *(uint8_t*)0x7fff001fef36 = t953;
    *(uint8_t*)0x7fff001fef35 = t954;
    *(uint8_t*)0x7fff001fef34 = t955;
    *(uint8_t*)0x7fff001fef33 = t956;
    *(uint8_t*)0x7fff001fef32 = t957;
    *(uint8_t*)0x7fff001fef31 = t958;
    *(uint64_t*)0x7fff001fef30 = v13065;

    // 0x141fb0ab8: movzx eax, al
    *(bytes<0>*)<sym> = t959;
    *(bytes<0>*)<sym> = t960;

    // 0x141fb0ac5: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t961;
    *(uint8_t*)0x7fff001fef3e = t962;
    *(uint8_t*)0x7fff001fef3d = t963;
    *(uint8_t*)0x7fff001fef3c = t964;
    *(uint8_t*)0x7fff001fef3b = t965;
    *(uint8_t*)0x7fff001fef3a = t966;
    *(uint8_t*)0x7fff001fef39 = t967;
    *(uint64_t*)0x7fff001fef38 = v13281;

    // 0x141fb0af2: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t968;
    *(uint8_t*)0x7fff001fef46 = t969;
    *(uint8_t*)0x7fff001fef45 = t970;
    *(uint8_t*)0x7fff001fef44 = t971;
    *(uint8_t*)0x7fff001fef43 = t972;
    *(uint8_t*)0x7fff001fef42 = t973;
    *(uint8_t*)0x7fff001fef41 = t974;
    *(uint64_t*)0x7fff001fef40 = v13318;

    // 0x141fb0b4f: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v13447;

    // 0x141fb0b74: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13491;

    // 0x141fb0b7b: mov eax, ecx
    *(bytes<0>*)<sym> = t975;

    // 0x141fb0bac: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13585;

    // 0x141fb0c0d: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t976;
    *(uint8_t*)0x7fff001fefde = t977;
    *(uint8_t*)0x7fff001fefdd = t978;
    *(uint8_t*)0x7fff001fefdc = t979;
    *(uint8_t*)0x7fff001fefdb = t980;
    *(uint8_t*)0x7fff001fefda = t981;
    *(uint8_t*)0x7fff001fefd9 = t982;
    *(uint64_t*)0x7fff001fefd8 = v13684;

    // 0x141fb0c21: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13705;

    // 0x1403eab05: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403eab0a;

    // 0x1403eab12: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403eab16;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0xff;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0xff;
    *(uint8_t*)0x7fff001feff2 = 0xff;
    *(uint8_t*)0x7fff001feff1 = 0xff;
    *(uint64_t*)0x7fff001feff0 = v13948;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t983;
    *(uint8_t*)0x7fff001fefee = t984;
    *(uint8_t*)0x7fff001fefed = t985;
    *(uint8_t*)0x7fff001fefec = t986;
    *(uint8_t*)0x7fff001fefeb = t987;
    *(uint8_t*)0x7fff001fefea = t988;
    *(uint8_t*)0x7fff001fefe9 = t989;
    *(uint64_t*)0x7fff001fefe8 = v13956;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v13988;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13986;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25424: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
