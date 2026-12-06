# Devirtualized pseudocode — chain driver_14049ba45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049ba45` |
| seed | `0xd31bf9c434f5008b` |
| insns_emulated | `4000` |
| expected_insns | `1803` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceba0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1726 |
| raw mem_writes | 5829 |
| stmts after lifting | 3429 |
| constant-only writes before fold | 2141 |
| constant-only writes after fold  | 2141 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 1296 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceba2
```

## CSE common sub-expressions

```
    t1 = (v3528 * v3040)
    t2 = zext<?>(v3534)
    t3 = zext<?>(v3537)
    t4 = zext<?>(v3545)
    t5 = zext<?>(v3550)
    t6 = (v3567 >> 0x1c)
    t7 = zext<?>(v3587)
    t8 = zext<?>(v3590)
    t9 = concat(0x0, (((~(v3607) & ~(v3611)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3615)
   t11 = zext<?>(v3624)
   t12 = (v3625 << 0x1c)
   t13 = (v3551 | v3629)
   t14 = zext<?>(v3643)
   t15 = (v3658 >> 0x38)
   t16 = concat(0x0, extract<7:0>(v3660))
   t17 = concat(extract<63:8>(v3591), (((~(v3677) & ~(v3681)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v3616), ((v3690 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v3607) & ~(v3611)) == 1) ? 0x1 : 0x0) & ((v3690 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v3607) & ~(v3611)) == 1) ? 0x1 : 0x0) & ((v3690 == 1) ? 0x1 : 0x0)) | (((~(v3677) & ~(v3681)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v3607) & ~(v3611)) == 1) ? 0x1 : 0x0) & ((v3690 == 1) ? 0x1 : 0x0)) | (((~(v3677) & ~(v3681)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3660)))
   t22 = (v3636 & v3716)
   t23 = (v3727 + v3718)
   t24 = zext<?>(v3744)
   t25 = (v3745 << 0x38)
   t26 = (v3735 + v3747)
   t27 = zext<?>(v3926)
   t28 = zext<?>(v3929)
   t29 = concat(0x0, (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3972)
   t31 = zext<?>(v3989)
   t32 = (v3981 << 0x1c)
   t33 = (v3930 | v3997)
   t34 = concat(extract<63:8>(v3990), (((~(v4028) & ~(v4032)) == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v3973), ((v4041 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4041 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4041 == 1) ? 0x1 : 0x0)) | (((~(v4028) & ~(v4032)) == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, ((((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4041 == 1) ? 0x1 : 0x0)) | (((~(v4028) & ~(v4032)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3660)))
   t39 = (v4004 & v3716)
   t40 = (v4074 + v4067)
   t41 = zext<?>(v4091)
   t42 = (v4092 << 0x38)
   t43 = (v4082 + v4094)
   t44 = (v4790 * v3040)
   t45 = (v4803 ^ v4801)
   t46 = (v4805 * v4801)
   t47 = (v4816 >> 0x3c)
   t48 = (v4825 >> 0x20)
   t49 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t50 = (v4834 ^ v4812)
   t51 = (v4851 * v4801)
   t52 = (v4864 ^ v4862)
   t53 = (v4868 * v4862)
   t54 = (v4879 >> 0x3c)
   t55 = (v4888 >> 0x20)
   t56 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
   t57 = (v4897 ^ v4875)
   t58 = (v4904 * v4862)
   t59 = (v4911 ^ v4858)
   t60 = concat(0x0, ((v4949 == 1) ? 0x1 : 0x0))
   t61 = (v4962 ^ v4960)
   t62 = (v4977 * v4960)
   t63 = (v4988 >> 0x3c)
   t64 = (v4997 >> 0x20)
   t65 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t66 = (v5006 ^ v4984)
   t67 = (v5013 * v4960)
   t68 = (v5020 ^ v4858)
   t69 = concat(0x0, ((v5057 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5061)
   t71 = (v5073 ^ v5071)
   t72 = (v5075 * v5071)
   t73 = (v5086 >> 0x3c)
   t74 = (v5095 >> 0x20)
   t75 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t76 = (v5104 ^ v5082)
   t77 = (v5111 * v5071)
   t78 = zext<?>(v5124)
   t79 = (v5118 ^ v4858)
   t80 = concat(0x0, ((v5147 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5164)
   t82 = (v4843 * v5165)
   t83 = (v5172 + v4919)
   t84 = (v5289 * v5176)
   t85 = (v5308 + v4919)
   t86 = (v5384 * v5176)
   t87 = (v5398 - v5394)
   t88 = (v5446 - v5465)
   t89 = (v5467 + v5426)
   t90 = (v5506 - v5410)
   t91 = (v5530 - v5518)
   t92 = (v5518 + v5410)
   t93 = (v5558 + v5508)
   t94 = (v5573 + v5565)
   t95 = (v5589 - v5583)
   t96 = (v5583 + v5410)
   t97 = zext<?>(v6142)
   t98 = zext<?>(v6163)
   t99 = (v6107 - v3027)
  t100 = (v6190 + v6180)
  t101 = (v6539 - v6541)
  t102 = (v6190 + v6543)
  t103 = (v6551 - v6535)
  t104 = (v6173 + v6541)
  t105 = (v6567 + v6535)
  t106 = (v6180 + v6606)
  t107 = (v6606 + v6543)
  t108 = (v6597 + v3027)
  t109 = (v7002 - v7018)
  t110 = (v7010 + v7018)
  t111 = (v8311 * v5176)
  t112 = (v8340 + v8348)
  t113 = (v8435 - v8395)
  t114 = (v8437 - v8429)
  t115 = (v8447 - v8445)
  t116 = (v8463 + v8455)
  t117 = (v9237 ^ v9235)
  t118 = (v9239 * v9235)
  t119 = (v9250 >> 0x3c)
  t120 = (v9259 >> 0x20)
  t121 = (v9261 >> (zext<64>(extract<7:0>(v9252)) & 0x3f))
  t122 = (v9268 ^ v9246)
  t123 = (v9290 * v9235)
  t124 = (v9297 ^ v4858)
  t125 = (v9301 - v9282)
  t126 = (v9468 + v9418)
  t127 = (v10004 & v10006)
  t128 = (v10008 + v10008)
  t129 = (v10002 + v10006)
  t130 = (v10023 - v10015)
  t131 = (v10035 >> 0x29)
  t132 = (v10006 >> 0x29)
  t133 = zext<?>(v10053)
  t134 = (v10063 & v10061)
  t135 = (v10025 & v10061)
  t136 = (v10002 >> 0x2a)
  t137 = (v10044 >> 0x2a)
  t138 = zext<?>(v10101)
  t139 = (v10027 & v10061)
  t140 = zext<?>(v10125)
  t141 = (v10126 << 0x2a)
  t142 = (v10151 | v10110)
  t143 = -(v10158)
  t144 = (v10175 + v10158)
  t145 = (v10181 - v10179)
  t146 = (v10165 - v10199)
  t147 = (v10259 - v10179)
  t148 = (v10312 + v10304)
  t149 = (v10361 & 0xffffffffffffff00)
  t150 = (v10370 | v10363)
  t151 = (v10359 - v10372)
  t152 = (v10490 * v10492)
  t153 = (v10968 - v10158)
  t154 = (v10978 + v10158)
  t155 = (v11024 - v11028)
  t156 = (v11038 + v11030)
  t157 = (v11054 - v11028)
  t158 = (v11109 ^ v11105)
  t159 = (v11111 * v11105)
  t160 = (v11122 >> 0x3c)
  t161 = (v11131 >> 0x20)
  t162 = (v11133 >> (zext<64>(extract<7:0>(v11124)) & 0x3f))
  t163 = (v11140 ^ v11118)
  t164 = (v11147 * v11105)
  t165 = (v11160 ^ v11158)
  t166 = (v11162 * v11158)
  t167 = (v11173 >> 0x3c)
  t168 = (v11169 >> 0x20)
  t169 = (v11184 >> (zext<64>(extract<7:0>(v11177)) & 0x3f))
  t170 = (v11191 ^ v11175)
  t171 = (v11198 * v11158)
  t172 = (v11205 ^ v11154)
  t173 = (v11216 ^ v11209)
  t174 = (v11225 * v11227)
  t175 = (v11247 + v11239)
  t176 = (v11257 * v11218)
  t177 = (v11249 + v11259)
  t178 = (v11271 * v11227)
  t179 = (v11277 + v11218)
  t180 = (v11329 + v11321)
  t181 = zext<?>(v11415)
  t182 = zext<?>(v11427)
  t183 = (v11503 - v11227)
  t184 = (v11518 + v11510)
  t185 = (v11227 + v11536)
  t186 = (v11548 - v11540)
  t187 = (v11520 - v11578)
  t188 = -(v11628)
  t189 = (v11656 + v11648)
  t190 = (v11668 - v11594)
  t191 = (v11711 + v11703)
  t192 = (v11794 - v11786)
  t193 = (v11804 + v11796)
  t194 = (v12219 * v12217)
  t195 = (v12225 >> 0x20)
  t196 = (v12234 >> 0x3c)
  t197 = (v12227 >> (zext<64>(extract<7:0>(v12236)) & 0x3f))
  t198 = (v12243 ^ v12221)
  t199 = (v12250 * v12217)
  t200 = (v12257 ^ v12215)
  t201 = (v12268 * v12261)
  t202 = (v12274 ^ v12215)
  t203 = (v12276 ^ v12270)
  t204 = (v12290 * v12261)
  t205 = (v12296 ^ v12292)
  t206 = (v12305 * v12261)
  t207 = (v12311 - v12307)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2805)
  t293 = extract<55:48>(v2805)
  t294 = extract<47:40>(v2805)
  t295 = extract<39:32>(v2805)
  t296 = extract<31:24>(v2805)
  t297 = extract<23:16>(v2805)
  t298 = extract<15:8>(v2805)
  t299 = extract<63:56>(v2818)
  t300 = extract<55:48>(v2818)
  t301 = extract<47:40>(v2818)
  t302 = extract<39:32>(v2818)
  t303 = extract<31:24>(v2818)
  t304 = extract<23:16>(v2818)
  t305 = extract<15:8>(v2818)
  t306 = extract<63:56>(v2831)
  t307 = extract<55:48>(v2831)
  t308 = extract<47:40>(v2831)
  t309 = extract<39:32>(v2831)
  t310 = extract<31:24>(v2831)
  t311 = extract<23:16>(v2831)
  t312 = extract<15:8>(v2831)
  t313 = extract<63:56>(v2988)
  t314 = extract<55:48>(v2988)
  t315 = extract<47:40>(v2988)
  t316 = extract<39:32>(v2988)
  t317 = extract<31:24>(v2988)
  t318 = extract<23:16>(v2988)
  t319 = extract<15:8>(v2988)
  t320 = extract<63:56>(v3001)
  t321 = extract<55:48>(v3001)
  t322 = extract<47:40>(v3001)
  t323 = extract<39:32>(v3001)
  t324 = extract<31:24>(v3001)
  t325 = extract<23:16>(v3001)
  t326 = extract<15:8>(v3001)
  t327 = extract<63:56>(v3014)
  t328 = extract<55:48>(v3014)
  t329 = extract<47:40>(v3014)
  t330 = extract<39:32>(v3014)
  t331 = extract<31:24>(v3014)
  t332 = extract<23:16>(v3014)
  t333 = extract<15:8>(v3014)
  t334 = extract<63:56>(v3027)
  t335 = extract<55:48>(v3027)
  t336 = extract<47:40>(v3027)
  t337 = extract<39:32>(v3027)
  t338 = extract<31:24>(v3027)
  t339 = extract<23:16>(v3027)
  t340 = extract<15:8>(v3027)
  t341 = extract<63:56>(v3040)
  t342 = extract<55:48>(v3040)
  t343 = extract<47:40>(v3040)
  t344 = extract<39:32>(v3040)
  t345 = extract<31:24>(v3040)
  t346 = extract<23:16>(v3040)
  t347 = extract<15:8>(v3040)
  t348 = extract<63:56>(v3079)
  t349 = extract<55:48>(v3079)
  t350 = extract<47:40>(v3079)
  t351 = extract<39:32>(v3079)
  t352 = extract<31:24>(v3079)
  t353 = extract<23:16>(v3079)
  t354 = extract<15:8>(v3079)
  t355 = extract<31:0>(v3530)
  t356 = (v3534 & 0xffffffc)
  t357 = (v3545 & 0xfffffff)
  t358 = extract<31:0>(v3569)
  t359 = (v3587 & 0xfffffff)
  t360 = (v3537 - v3550)
  t361 = extract<31:0>(v3613)
  t362 = extract<31:0>((v3616 + v3569))
  t363 = (v3624 & 0xfffffff)
  t364 = (v3590 - v3643)
  t365 = (v3615 & 0xfffffff)
  t366 = ((((((~(v3607) & ~(v3611)) == 1) ? 0x1 : 0x0) & ((v3690 == 1) ? 0x1 : 0x0)) | (((~(v3677) & ~(v3681)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3660))
  t367 = zext<?>(v3743)
  t368 = (v3926 & 0xfffffff)
  t369 = -(v3929)
  t370 = (extract<31:0>(v3569) + extract<31:0>(v3970))
  t371 = (0xfffffff & v3972)
  t372 = -(v3989)
  t373 = (v3972 & 0xfffffff)
  t374 = ((((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4041 == 1) ? 0x1 : 0x0)) | (((~(v4028) & ~(v4032)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3660))
  t375 = zext<?>(v4090)
  t376 = (v4927 - v4934)
  t377 = ((v4949 == 1) ? 0x1 : 0x0)
  t378 = extract<31:0>(v4951)
  t379 = extract<63:56>(v4866)
  t380 = extract<55:48>(v4866)
  t381 = extract<47:40>(v4866)
  t382 = extract<39:32>(v4866)
  t383 = extract<31:24>(v4866)
  t384 = extract<23:16>(v4866)
  t385 = extract<15:8>(v4866)
  t386 = extract<63:56>(v4858)
  t387 = extract<55:48>(v4858)
  t388 = extract<47:40>(v4858)
  t389 = extract<39:32>(v4858)
  t390 = extract<31:24>(v4858)
  t391 = extract<23:16>(v4858)
  t392 = extract<15:8>(v4858)
  t393 = (v5024 - v5042)
  t394 = extract<31:0>(v5059)
  t395 = ((v5057 == 1) ? 0x1 : 0x0)
  t396 = (v5061 & extract<31:0>(v4951))
  t397 = (v5132 - v5139)
  t398 = (v5124 & extract<31:0>(v5151))
  t399 = extract<63:56>(v5176)
  t400 = extract<55:48>(v5176)
  t401 = extract<47:40>(v5176)
  t402 = extract<39:32>(v5176)
  t403 = extract<31:24>(v5164)
  t404 = extract<23:16>(v5164)
  t405 = extract<15:8>(v5164)
  t406 = extract<63:56>(v5487)
  t407 = extract<55:48>(v5487)
  t408 = extract<47:40>(v5487)
  t409 = extract<39:32>(v5487)
  t410 = extract<31:24>(v5487)
  t411 = extract<23:16>(v5487)
  t412 = extract<15:8>(v5487)
  t413 = (extract<31:0>(v6140) & 0xffffff00)
  t414 = (v6142 | 0x1)
  t415 = extract<31:24>(v6163)
  t416 = extract<23:16>(v6163)
  t417 = extract<15:8>(v6163)
  t418 = extract<7:0>(v6163)
  t419 = extract<63:56>(v9301)
  t420 = extract<55:48>(v9301)
  t421 = extract<47:40>(v9301)
  t422 = extract<39:32>(v9301)
  t423 = extract<31:24>(v9301)
  t424 = extract<23:16>(v9301)
  t425 = extract<15:8>(v9301)
  t426 = (extract<31:0>(v10037) & extract<31:0>(v10046))
  t427 = (v10072 - v10065)
  t428 = ((extract<31:0>(v10086) + extract<31:0>(v10079)) + zext<?>(v10095))
  t429 = (v10072 - v10110)
  t430 = (v10101 - (v10053 + zext<?>(v10119)))
  t431 = extract<63:56>(v10408)
  t432 = extract<55:48>(v10408)
  t433 = extract<47:40>(v10408)
  t434 = extract<39:32>(v10408)
  t435 = extract<31:24>(v10408)
  t436 = extract<23:16>(v10408)
  t437 = extract<15:8>(v10408)
  t438 = extract<63:56>(v10351)
  t439 = extract<55:48>(v10351)
  t440 = extract<47:40>(v10351)
  t441 = extract<39:32>(v10351)
  t442 = extract<31:24>(v10351)
  t443 = extract<23:16>(v10351)
  t444 = extract<15:8>(v10351)
  t445 = extract<63:56>(v10522)
  t446 = extract<55:48>(v10522)
  t447 = extract<47:40>(v10522)
  t448 = extract<39:32>(v10522)
  t449 = extract<31:24>(v10522)
  t450 = extract<23:16>(v10522)
  t451 = extract<15:8>(v10522)
  t452 = extract<63:56>(v10982)
  t453 = extract<55:48>(v10982)
  t454 = extract<47:40>(v10982)
  t455 = extract<39:32>(v10982)
  t456 = extract<31:24>(v10982)
  t457 = extract<23:16>(v10982)
  t458 = extract<15:8>(v10982)
  t459 = extract<63:56>(v11001)
  t460 = extract<55:48>(v11001)
  t461 = extract<47:40>(v11001)
  t462 = extract<39:32>(v11001)
  t463 = extract<31:24>(v11001)
  t464 = extract<23:16>(v11001)
  t465 = extract<15:8>(v11001)
  t466 = extract<63:56>(v11086)
  t467 = extract<55:48>(v11086)
  t468 = extract<47:40>(v11086)
  t469 = extract<39:32>(v11086)
  t470 = extract<31:24>(v11086)
  t471 = extract<23:16>(v11086)
  t472 = extract<15:8>(v11086)
  t473 = extract<63:56>(v11343)
  t474 = extract<55:48>(v11343)
  t475 = extract<47:40>(v11343)
  t476 = extract<39:32>(v11343)
  t477 = extract<31:24>(v11343)
  t478 = extract<23:16>(v11343)
  t479 = extract<15:8>(v11343)
  t480 = (extract<31:0>(v11425) & extract<31:0>(v4951))
  t481 = extract<63:56>(v11751)
  t482 = extract<55:48>(v11751)
  t483 = extract<47:40>(v11751)
  t484 = extract<39:32>(v11751)
  t485 = extract<31:24>(v11751)
  t486 = extract<23:16>(v11751)
  t487 = extract<15:8>(v11751)
  t488 = extract<63:56>(v12111)
  t489 = extract<55:48>(v12111)
  t490 = extract<47:40>(v12111)
  t491 = extract<39:32>(v12111)
  t492 = extract<31:24>(v12111)
  t493 = extract<23:16>(v12111)
  t494 = extract<15:8>(v12111)
  t495 = extract<63:56>(v12143)
  t496 = extract<55:48>(v12143)
  t497 = extract<47:40>(v12143)
  t498 = extract<39:32>(v12143)
  t499 = extract<31:24>(v12143)
  t500 = extract<23:16>(v12143)
  t501 = extract<15:8>(v12143)
  t502 = extract<63:56>(v12141)
  t503 = extract<55:48>(v12141)
  t504 = extract<47:40>(v12141)
  t505 = extract<39:32>(v12141)
  t506 = extract<31:24>(v12141)
  t507 = extract<23:16>(v12141)
  t508 = extract<15:8>(v12141)
  t509 = extract<7:0>(v12307)
  t510 = (0x2 * extract<7:0>(v12307))
  t511 = (0x3 * extract<7:0>(v12307))
  t512 = (0x4 * extract<7:0>(v12307))
  t513 = (0x5 * extract<7:0>(v12307))
  t514 = (0x6 * extract<7:0>(v12307))
  t515 = (0x7 * extract<7:0>(v12307))
  t516 = (0x8 * extract<7:0>(v12307))
  t517 = (0x9 * extract<7:0>(v12307))
  t518 = (0xa * extract<7:0>(v12307))
  t519 = (0xb * extract<7:0>(v12307))
  t520 = (0xc * extract<7:0>(v12307))
  t521 = (0xd * extract<7:0>(v12307))
  t522 = (0xe * extract<7:0>(v12307))
  t523 = (0xf * extract<7:0>(v12307))
  t524 = (0x10 * extract<7:0>(v12307))
  t525 = (0x11 * extract<7:0>(v12307))
  t526 = (0x12 * extract<7:0>(v12307))
  t527 = (0x13 * extract<7:0>(v12307))
  t528 = (0x14 * extract<7:0>(v12307))
  t529 = (0x15 * extract<7:0>(v12307))
  t530 = (0x16 * extract<7:0>(v12307))
  t531 = (0x17 * extract<7:0>(v12307))
  t532 = (0x18 * extract<7:0>(v12307))
  t533 = (0x19 * extract<7:0>(v12307))
  t534 = (0x1a * extract<7:0>(v12307))
  t535 = (0x1b * extract<7:0>(v12307))
  t536 = (0x1c * extract<7:0>(v12307))
  t537 = (0x1d * extract<7:0>(v12307))
  t538 = (0x1e * extract<7:0>(v12307))
  t539 = (0x1f * extract<7:0>(v12307))
  t540 = (0x20 * extract<7:0>(v12307))
  t541 = (0x21 * extract<7:0>(v12307))
  t542 = (0x22 * extract<7:0>(v12307))
  t543 = (0x23 * extract<7:0>(v12307))
  t544 = (0x24 * extract<7:0>(v12307))
  t545 = (0x25 * extract<7:0>(v12307))
  t546 = (0x26 * extract<7:0>(v12307))
  t547 = (0x27 * extract<7:0>(v12307))
  t548 = (0x28 * extract<7:0>(v12307))
  t549 = (0x29 * extract<7:0>(v12307))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140060643: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e65533: mov rbp, rsp
    rbp = v2770;

    // 0x141e6553d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e65548: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e65554: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e65560: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141e6556f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141e65577: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141e65583: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141e6559d: mov r9, rcx
    r9 = v2878;

    // 0x141e655c2: mov rdx, rax
    rdx = v2893;

    // 0x141e655d5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141e655e8: mov rax, rdi
    rax = v2844;

    // 0x141e655f2: add rcx, rsi
    rcx = v2959;

    // 0x141e655f5: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141e65604: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141e65613: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141e65622: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141e6562e: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x141e6565b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141e6567f: sub rcx, rdi
    rcx = v3096;

    // 0x141e65686: mov rdx, r8
    rdx = v2942;

    // 0x141e656ca: mov r9, rax
    r9 = v3178;

    // 0x141e656cd: xor r9, rsi
    r9 = v3180;

    // 0x141e656d4: mov rcx, r9
    rcx = v3191;

    // 0x141e656db: mov rdx, r9
    rdx = v3191;

    // 0x141e656f2: mov r10, rax
    r10 = v3178;

    // 0x141e656f5: mov r11, rax
    r11 = v3178;

    // 0x141e656f8: xor r10, r9
    r10 = v3227;

    // 0x141e656ff: mov rcx, r10
    rcx = v3240;

    // 0x141e65706: mov rax, r10
    rax = v3240;

    // 0x141e6572c: mov r9, r11
    r9 = v3231;

    // 0x141e6572f: xor r9, rsi
    r9 = v3291;

    // 0x141e65736: mov rcx, r9
    rcx = v3313;

    // 0x141e6573d: mov r10, r9
    r10 = v3313;

    // 0x141e65772: mov rdx, r15
    rdx = v3139;

    // 0x141e6577a: or r9, rcx
    r9 = v3344;

    // 0x141e65792: xor r11, r10
    r11 = v3426;

    // 0x141e65799: mov rcx, r11
    rcx = v3435;

    // 0x141e657a0: mov rbx, r11
    rbx = v3435;

    // 0x141e657d5: imul r8, r9
    r8 = v3170;

    // 0x141e657ea: imul r11, r14
    r11 = t1;

    // 0x141e657ee: mov r14d, r11d
    r14 = t2;

    // 0x141e657f1: and r14d, 0xffffffc
    r14 = t3;

    // 0x141e657f8: lea ecx, [rdi + r11]
    rcx = t4;

    // 0x141e65801: and ecx, ebx
    rcx = t5;

    // 0x141e65803: mov rsi, rdi
    rsi = v3094;

    // 0x141e6580a: mov r10, r11
    r10 = v3530;

    // 0x141e6580d: shr r10, 0x1c
    r10 = t6;

    // 0x141e65818: mov r12d, r10d
    r12 = t7;

    // 0x141e6581b: and r12d, ebx
    r12 = t8;

    // 0x141e65824: seta r15b
    r15 = t9;

    // 0x141e65828: add esi, r15d
    rsi = t10;

    // 0x141e6582b: lea r14d, [rsi + r10]
    r14 = t11;

    // 0x141e6582f: mov r13d, r14d
    r13 = t11;

    // 0x141e65832: shl r14, 0x1c
    r14 = t12;

    // 0x141e65836: or rcx, r14
    rcx = t13;

    // 0x141e65839: and r13d, ebx
    r13 = t14;

    // 0x141e65840: mov r14, r11
    r14 = v3530;

    // 0x141e65843: shr r14, 0x38
    r14 = t15;

    // 0x141e65847: add dil, r14b
    rdi = t16;

    // 0x141e6584d: seta r12b
    r12 = t17;

    // 0x141e65857: sete sil
    rsi = t18;

    // 0x141e6585b: and r15b, sil
    r15 = t19;

    // 0x141e6585e: or r15b, r12b
    r15 = t20;

    // 0x141e65861: add r15b, dil
    r15 = t21;

    // 0x141e6586e: and rcx, rdi
    rcx = t22;

    // 0x141e65871: mov rsi, rdx
    rsi = v3391;

    // 0x141e65877: add rsi, rcx
    rsi = t23;

    // 0x141e6587a: movzx ecx, r15b
    rcx = t24;

    // 0x141e6587e: shl rcx, 0x38
    rcx = t25;

    // 0x141e65882: add rsi, rcx
    rsi = t26;

    // 0x141e65890: mov r8, qword ptr [rbp - 0x20]
    r8 = v2880;

    // 0x141e658ac: mov r12, qword ptr [rbp - 0x10]
    r12 = v2859;

    // 0x141e658c7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2846;

    // 0x141e658ef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2844;

    // 0x141e65912: imul rcx, r9
    rcx = v3857;

    // 0x141e65920: lea r8d, [r15 + r11]
    r8 = t27;

    // 0x141e65924: and r8d, ebx
    r8 = t28;

    // 0x141e65927: mov r11, r15
    r11 = v3900;

    // 0x141e65939: seta sil
    rsi = t29;

    // 0x141e6593d: add r10d, esi
    r10 = t30;

    // 0x141e65940: add r11d, r10d
    r11 = t30;

    // 0x141e65943: and ebx, r11d
    rbx = t31;

    // 0x141e65946: shl r11, 0x1c
    r11 = t32;

    // 0x141e6594a: or r8, r11
    r8 = t33;

    // 0x141e65951: add r15b, r14b
    r15 = t16;

    // 0x141e65957: seta bl
    rbx = t34;

    // 0x141e65961: sete r10b
    r10 = t35;

    // 0x141e65965: and sil, r10b
    rsi = t36;

    // 0x141e65968: or sil, bl
    rsi = t37;

    // 0x141e6596b: add sil, r15b
    rsi = t38;

    // 0x141e6596e: and r8, rdi
    r8 = t39;

    // 0x141e65974: add rdx, r8
    rdx = t40;

    // 0x141e65977: movzx esi, sil
    rsi = t41;

    // 0x141e6597b: shl rsi, 0x38
    rsi = t42;

    // 0x141e6597f: add rdx, rsi
    rdx = t43;

    // 0x141e65994: mov rdi, rcx
    rdi = v4111;

    // 0x141e659c3: mov rsi, rcx
    rsi = v4111;

    // 0x141e659f2: mov rax, qword ptr [rbp - 0x10]
    rax = v2859;

    // 0x141e65a55: mov r9, qword ptr [rbp - 0x98]
    r9 = v3772;

    // 0x141e65a8f: mov r12, rcx
    r12 = v4111;

    // 0x141e65add: mov r15, qword ptr [rbp - 0x20]
    r15 = v2880;

    // 0x141e65b0d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3902;

    // 0x141e65b29: mov r14, qword ptr [rbp - 0x10]
    r14 = v2859;

    // 0x141e65b30: mov r13, qword ptr [rbp - 0x68]
    r13 = v3141;

    // 0x141e65b44: imul rax, qword ptr [rbp - 0xe8]
    rax = t44;

    // 0x141e65b56: mov r8, rax
    r8 = v4797;

    // 0x141e65b59: xor r8, rdi
    r8 = t45;

    // 0x141e65b5c: imul r8, rdi
    r8 = t46;

    // 0x141e65b60: mov rcx, r8
    rcx = v4812;

    // 0x141e65b63: shr rcx, 0x3c
    rcx = t47;

    // 0x141e65b67: mov r9, r8
    r9 = v4812;

    // 0x141e65b6a: shr r9, 0x20
    r9 = t48;

    // 0x141e65b6e: shr r9, cl
    r9 = t49;

    // 0x141e65b7e: xor r9, r8
    r9 = t50;

    // 0x141e65b81: imul r9, rdi
    r9 = t51;

    // 0x141e65b8f: mov rdi, rax
    rdi = v4797;

    // 0x141e65b92: mov r10, rax
    r10 = v4797;

    // 0x141e65b95: xor rdi, rsi
    rdi = t52;

    // 0x141e65b98: imul rdi, rsi
    rdi = t53;

    // 0x141e65b9c: mov rcx, rdi
    rcx = v4875;

    // 0x141e65b9f: shr rcx, 0x3c
    rcx = t54;

    // 0x141e65ba3: mov r8, rdi
    r8 = v4875;

    // 0x141e65ba6: shr r8, 0x20
    r8 = t55;

    // 0x141e65baa: shr r8, cl
    r8 = t56;

    // 0x141e65bad: xor r8, rdi
    r8 = t57;

    // 0x141e65bb0: imul r8, rsi
    r8 = t58;

    // 0x141e65bb4: mov rdi, r11
    rdi = v4736;

    // 0x141e65bc1: xor r8, r9
    r8 = t59;

    // 0x141e65bd3: sete al
    rax = t60;

    // 0x141e65be6: mov r8, r10
    r8 = v4866;

    // 0x141e65be9: mov r11, r10
    r11 = v4866;

    // 0x141e65bf3: xor r8, rsi
    r8 = t61;

    // 0x141e65bf6: imul r8, rsi
    r8 = t62;

    // 0x141e65bfa: mov rcx, r8
    rcx = v4984;

    // 0x141e65bfd: shr rcx, 0x3c
    rcx = t63;

    // 0x141e65c01: mov r10, r8
    r10 = v4984;

    // 0x141e65c04: shr r10, 0x20
    r10 = t64;

    // 0x141e65c08: shr r10, cl
    r10 = t65;

    // 0x141e65c0b: xor r10, r8
    r10 = t66;

    // 0x141e65c0e: imul r10, rsi
    r10 = t67;

    // 0x141e65c12: xor r10, r9
    r10 = t68;

    // 0x141e65c2b: sete sil
    rsi = t69;

    // 0x141e65c2f: mov ebx, esi
    rbx = t70;

    // 0x141e65c41: mov r8, r11
    r8 = v4964;

    // 0x141e65c44: xor r8, rsi
    r8 = t71;

    // 0x141e65c47: imul r8, rsi
    r8 = t72;

    // 0x141e65c4b: mov rcx, r8
    rcx = v5082;

    // 0x141e65c4e: shr rcx, 0x3c
    rcx = t73;

    // 0x141e65c52: mov r10, r8
    r10 = v5082;

    // 0x141e65c55: shr r10, 0x20
    r10 = t74;

    // 0x141e65c59: shr r10, cl
    r10 = t75;

    // 0x141e65c5c: xor r10, r8
    r10 = t76;

    // 0x141e65c5f: imul r10, rsi
    r10 = t77;

    // 0x141e65c63: mov esi, ebx
    rsi = t70;

    // 0x141e65c65: and esi, eax
    rsi = t78;

    // 0x141e65c67: xor r10, r9
    r10 = t79;

    // 0x141e65c7c: sete al
    rax = t80;

    // 0x141e65c86: and esi, eax
    rsi = t81;

    // 0x141e65c88: imul rdx, rsi
    rdx = t82;

    // 0x141e65c8c: mov r8, rsi
    r8 = v5165;

    // 0x141e65c8f: add rdx, rdi
    rdx = t83;

    // 0x141e65ca0: mov rbx, r14
    rbx = v4769;

    // 0x141e65cd8: mov r14, r12
    r14 = v4917;

    // 0x141e65d02: imul rdx, r8
    rdx = t84;

    // 0x141e65d06: add rdx, rdi
    rdx = t85;

    // 0x141e65d31: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2893;

    // 0x141e65d38: mov r12, r13
    r12 = v4778;

    // 0x141e65d48: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3506;

    // 0x141e65d4f: imul rcx, r10
    rcx = v5362;

    // 0x141e65d53: imul rdx, r8
    rdx = t86;

    // 0x141e65d57: sub rdx, rcx
    rdx = t87;

    // 0x141e65d91: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3040;

    // 0x141e65d98: sub rax, rsi
    rax = t88;

    // 0x141e65d9b: add rax, rdi
    rax = t89;

    // 0x141e65da2: add rax, rsi
    rax = v5465;

    // 0x141e65da9: mov rax, qword ptr [rbp - 8]
    rax = v3027;

    // 0x141e65dad: sub rax, r8
    rax = t90;

    // 0x141e65db0: mov rcx, r10
    rcx = v5392;

    // 0x141e65db3: imul rcx, rax
    rcx = v5508;

    // 0x141e65dba: mov rdx, r14
    rdx = v5522;

    // 0x141e65dbd: sub rdx, rcx
    rdx = t91;

    // 0x141e65dc0: add rcx, r8
    rcx = t92;

    // 0x141e65dc3: mov rsi, r15
    rsi = v4658;

    // 0x141e65ddc: add rcx, rax
    rcx = t93;

    // 0x141e65de9: add rax, rcx
    rax = t94;

    // 0x141e65dec: imul rax, r10
    rax = v5575;

    // 0x141e65df0: mov r15, r10
    r15 = v5392;

    // 0x141e65df3: mov rcx, r14
    rcx = v5522;

    // 0x141e65dfa: sub rcx, rax
    rcx = t95;

    // 0x141e65dfd: add rax, r8
    rax = t96;

    // 0x141e65e16: mov rax, qword ptr [rbp - 0xe0]
    rax = v2942;

    // 0x141e65e21: or rax, rcx
    rax = v5637;

    // 0x141e65e3b: mov rsi, rcx
    rsi = v5673;

    // 0x141e65e3e: mov r10, rcx
    r10 = v5673;

    // 0x141e65e45: xor rsi, rax
    rsi = v5680;

    // 0x141e65e4c: mov rcx, rsi
    rcx = v5704;

    // 0x141e65e53: mov rdx, rsi
    rdx = v5704;

    // 0x141e65e67: xor r10, r8
    r10 = v5733;

    // 0x141e65e6e: mov rcx, r10
    rcx = v5742;

    // 0x141e65e75: mov rdi, r10
    rdi = v5742;

    // 0x141e65eaa: mov r10, r13
    r10 = v5827;

    // 0x141e65ead: xor r10, r8
    r10 = v5834;

    // 0x141e65eb4: mov rcx, r10
    rcx = v5845;

    // 0x141e65ebb: mov rsi, r10
    rsi = v5845;

    // 0x141e65ee7: mov r10, r13
    r10 = v5827;

    // 0x141e65eea: xor r10, r8
    r10 = v5905;

    // 0x141e65ef1: mov rcx, r10
    rcx = v5916;

    // 0x141e65ef8: mov rdx, r10
    rdx = v5916;

    // 0x141e65f16: mov r10, r13
    r10 = v5827;

    // 0x141e65f19: xor r10, rdi
    r10 = v5963;

    // 0x141e65f20: mov rcx, r10
    rcx = v5974;

    // 0x141e65f27: mov r11, r10
    r11 = v5974;

    // 0x141e65f88: imul r10, r15
    r10 = v6085;

    // 0x141e65f8c: mov r15, r14
    r15 = v5522;

    // 0x141e65f9c: mov r9, qword ptr [rbp - 0x20]
    r9 = v2880;

    // 0x141e65fac: mov rax, qword ptr [rbp - 0xb0]
    rax = v2818;

    // 0x141e65fb3: and eax, 0xffffff00
    rax = t97;

    // 0x141e65fc2: or eax, ecx
    rax = t98;

    // 0x141e65fd1: sub r14, qword ptr [rbp - 8]
    r14 = t99;

    // 0x141e65ff6: xor r13, rsi
    r13 = v6214;

    // 0x141e65ffd: mov rcx, r13
    rcx = v6223;

    // 0x141e66004: mov rdi, r13
    rdi = v6223;

    // 0x141e66035: mov r8, rcx
    r8 = v6304;

    // 0x141e66042: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5673;

    // 0x141e66046: mov rdx, rdi
    rdx = v6310;

    // 0x141e66049: xor rdx, rax
    rdx = v6308;

    // 0x141e66050: mov rcx, rdx
    rcx = v6321;

    // 0x141e66057: mov rsi, rdx
    rsi = v6321;

    // 0x141e66064: mov r10, r8
    r10 = v6350;

    // 0x141e66072: mov r8, qword ptr [rbp - 0x70]
    r8 = v5789;

    // 0x141e6609c: mov rsi, rdi
    rsi = v6310;

    // 0x141e6609f: xor rsi, rax
    rsi = v6419;

    // 0x141e660a6: mov rcx, rsi
    rcx = v6430;

    // 0x141e660ad: mov rdi, rsi
    rdi = v6430;

    // 0x141e660eb: or rax, r10
    rax = v6513;

    // 0x141e660ee: lea rcx, [rbx + r14]
    rcx = t100;

    // 0x141e660f2: imul rax, rcx
    rax = v6533;

    // 0x141e660fd: mov rcx, qword ptr [rbp - 8]
    rcx = v3027;

    // 0x141e66101: sub r11, rcx
    r11 = t101;

    // 0x141e66104: add rbx, r11
    rbx = t102;

    // 0x141e66107: sub rbx, rax
    rbx = t103;

    // 0x141e6610a: add r12, rcx
    r12 = t104;

    // 0x141e6610d: add r12, rax
    r12 = t105;

    // 0x141e66114: add r12, rbx
    r12 = v6575;

    // 0x141e66132: add r14, r15
    r14 = t106;

    // 0x141e66137: mov rax, qword ptr [rbp - 0x88]
    rax = v3484;

    // 0x141e6613e: or rax, qword ptr [rbp - 0x90]
    rax = v3406;

    // 0x141e66157: mov r13, rcx
    r13 = v6642;

    // 0x141e66165: mov rax, qword ptr [rbp - 0x18]
    rax = v5637;

    // 0x141e6616d: or rax, r8
    rax = v6657;

    // 0x141e6617a: mov rsi, rax
    rsi = v6674;

    // 0x141e6617d: xor rsi, r9
    rsi = v6681;

    // 0x141e66184: mov rcx, rsi
    rcx = v6692;

    // 0x141e6618b: mov rdx, rsi
    rdx = v6692;

    // 0x141e661a2: mov r10, rax
    r10 = v6674;

    // 0x141e661a5: xor r10, rsi
    r10 = v6728;

    // 0x141e661ac: mov rcx, r10
    rcx = v6739;

    // 0x141e661b3: mov r12, r10
    r12 = v6739;

    // 0x141e661e8: mov r9, rax
    r9 = v6674;

    // 0x141e661eb: xor r9, rsi
    r9 = v6809;

    // 0x141e661f2: mov rcx, r9
    rcx = v6820;

    // 0x141e661f9: mov r12, r9
    r12 = v6820;

    // 0x141e6622b: xor rax, rsi
    rax = v6886;

    // 0x141e66232: mov rcx, rax
    rcx = v6895;

    // 0x141e66239: mov r12, rax
    r12 = v6895;

    // 0x141e6625f: or rcx, r9
    rcx = v6959;

    // 0x141e66262: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6350;

    // 0x141e66266: or rdx, r13
    rdx = v6644;

    // 0x141e66270: or rdi, rdx
    rdi = v6807;

    // 0x141e66273: or rdi, rcx
    rdi = v6988;

    // 0x141e66276: add r15, r11
    r15 = t107;

    // 0x141e66279: add rbx, qword ptr [rbp - 8]
    rbx = t108;

    // 0x141e6627d: imul r14, rdi
    r14 = v6614;

    // 0x141e66281: sub r15, r14
    r15 = t109;

    // 0x141e66284: add rbx, r14
    rbx = t110;

    // 0x141e66287: mov r14, qword ptr [rbp - 0x20]
    r14 = v2880;

    // 0x141e6628f: add rbx, r15
    rbx = v7030;

    // 0x141e662a8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2844;

    // 0x141e662b6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6063;

    // 0x141e662dd: mov rdx, rsi
    rdx = v7117;

    // 0x141e662ea: mov rsi, r9
    rsi = v7054;

    // 0x141e662ed: xor rsi, rax
    rsi = v7127;

    // 0x141e662f4: mov rcx, rsi
    rcx = v7138;

    // 0x141e662fb: mov r11, rsi
    r11 = v7138;

    // 0x141e66302: shr r11, cl
    r11 = v7153;

    // 0x141e66315: mov r10, rcx
    r10 = v7177;

    // 0x141e66329: mov rbx, r9
    rbx = v7054;

    // 0x141e6632c: xor rbx, rsi
    rbx = v7198;

    // 0x141e66333: mov rcx, rbx
    rcx = v7209;

    // 0x141e6633a: mov rax, rbx
    rax = v7209;

    // 0x141e66358: mov r12, r9
    r12 = v7054;

    // 0x141e6635b: xor r12, rbx
    r12 = v7256;

    // 0x141e66362: mov rcx, r12
    rcx = v7267;

    // 0x141e66369: mov rsi, r12
    rsi = v7267;

    // 0x141e66394: xor r9, r11
    r9 = v7323;

    // 0x141e6639b: mov rcx, r9
    rcx = v7332;

    // 0x141e663a2: mov rbx, r9
    rbx = v7332;

    // 0x141e663a9: shr rbx, cl
    rbx = v7347;

    // 0x141e663b9: or rcx, r13
    rcx = v7298;

    // 0x141e663d3: imul rdi, r15
    rdi = v7091;

    // 0x141e663d7: mov r13, rdx
    r13 = v7125;

    // 0x141e663da: mov rsi, rdx
    rsi = v7125;

    // 0x141e663f4: or rax, rcx
    rax = v7370;

    // 0x141e6640c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5637;

    // 0x141e66410: mov r9, rdi
    r9 = v7483;

    // 0x141e66413: xor r9, rsi
    r9 = v7481;

    // 0x141e6641a: mov rcx, r9
    rcx = v7494;

    // 0x141e66421: mov rax, r9
    rax = v7494;

    // 0x141e66438: mov rbx, rdi
    rbx = v7483;

    // 0x141e6643b: xor rbx, r11
    rbx = v7530;

    // 0x141e66442: mov rcx, rbx
    rcx = v7541;

    // 0x141e66449: mov r9, rbx
    r9 = v7541;

    // 0x141e6646b: mov rbx, rdi
    rbx = v7483;

    // 0x141e6646e: xor rbx, r11
    rbx = v7592;

    // 0x141e66475: mov rcx, rbx
    rcx = v7603;

    // 0x141e6647c: mov r12, rbx
    r12 = v7603;

    // 0x141e664aa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5622;

    // 0x141e664bd: mov rcx, r9
    rcx = v7661;

    // 0x141e664d0: xor rdi, r11
    rdi = v7706;

    // 0x141e664d7: mov rcx, rdi
    rcx = v7715;

    // 0x141e664de: mov r12, rdi
    r12 = v7715;

    // 0x141e66528: mov r9, r8
    r9 = v6657;

    // 0x141e6652b: xor r9, rsi
    r9 = v7814;

    // 0x141e66532: mov rcx, r9
    rcx = v7825;

    // 0x141e66539: mov rax, r9
    rax = v7825;

    // 0x141e66540: shr rax, cl
    rax = v7840;

    // 0x141e66554: mov r11, r8
    r11 = v6657;

    // 0x141e66557: xor r11, r9
    r11 = v7865;

    // 0x141e6655e: mov rcx, r11
    rcx = v7876;

    // 0x141e66565: mov rsi, r11
    rsi = v7876;

    // 0x141e66583: mov r11, r8
    r11 = v6657;

    // 0x141e66586: xor r11, r9
    r11 = v7923;

    // 0x141e6658d: mov rcx, r11
    rcx = v7934;

    // 0x141e66594: mov r14, r11
    r14 = v7934;

    // 0x141e665dc: xor r8, r9
    r8 = v8026;

    // 0x141e665e3: mov rcx, r8
    rcx = v8035;

    // 0x141e665ea: mov r11, r8
    r11 = v8035;

    // 0x141e66629: or r11, qword ptr [rbp - 0xb8]
    r11 = v6970;

    // 0x141e66634: sub r13, r11
    r13 = v7408;

    // 0x141e66637: add r11, r10
    r11 = v7185;

    // 0x141e66644: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2859;

    // 0x141e66669: mov r9, qword ptr [rbp - 0x68]
    r9 = v3141;

    // 0x141e6667d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3506;

    // 0x141e66684: imul rdi, rax
    rdi = v8189;

    // 0x141e66688: mov r10, qword ptr [rbp - 0x38]
    r10 = v5522;

    // 0x141e6668c: mov rsi, r10
    rsi = v8232;

    // 0x141e666a7: imul rcx, rax
    rcx = v8218;

    // 0x141e666ab: mov rdi, rax
    rdi = v8226;

    // 0x141e666bb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3798;

    // 0x141e666d2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7060;

    // 0x141e666e6: imul rcx, qword ptr [rbp - 0x28]
    rcx = t111;

    // 0x141e666eb: add rax, rcx
    rax = t112;

    // 0x141e666ee: mov r8, qword ptr [rbp - 0x20]
    r8 = v2880;

    // 0x141e666fd: add rdx, rax
    rdx = v8366;

    // 0x141e66731: imul rdx, rdi
    rdx = v8421;

    // 0x141e66735: mov r15, rdi
    r15 = v8280;

    // 0x141e66738: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2988;

    // 0x141e6673f: sub rcx, rax
    rcx = t113;

    // 0x141e66742: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2846;

    // 0x141e66746: sub rcx, rdx
    rcx = t114;

    // 0x141e66749: sub rcx, rdi
    rcx = t115;

    // 0x141e66756: add rsi, rcx
    rsi = t116;

    // 0x141e66770: add rcx, rsi
    rcx = v8491;

    // 0x141e66781: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3231;

    // 0x141e66785: xor rsi, rax
    rsi = v8522;

    // 0x141e6678c: mov rcx, rsi
    rcx = v8533;

    // 0x141e66793: mov rdx, rsi
    rdx = v8533;

    // 0x141e667c2: mov r8, qword ptr [rbp - 0x58]
    r8 = v5622;

    // 0x141e667c6: mov rsi, r8
    rsi = v8592;

    // 0x141e667c9: xor rsi, rax
    rsi = v8590;

    // 0x141e667d0: mov rcx, rsi
    rcx = v8603;

    // 0x141e667d7: mov rdx, rsi
    rdx = v8603;

    // 0x141e667eb: mov r9, r8
    r9 = v8592;

    // 0x141e667ee: xor r9, rdi
    r9 = v8632;

    // 0x141e667f5: mov rcx, r9
    rcx = v8643;

    // 0x141e667fc: mov r14, r9
    r14 = v8643;

    // 0x141e6682e: mov r14, r8
    r14 = v8592;

    // 0x141e66831: mov rdi, r8
    rdi = v8592;

    // 0x141e66834: xor rdi, rsi
    rdi = v8710;

    // 0x141e6683b: mov rcx, rdi
    rcx = v8723;

    // 0x141e66842: mov r9, rdi
    r9 = v8723;

    // 0x141e66849: shr r9, cl
    r9 = v8738;

    // 0x141e66863: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2880;

    // 0x141e66880: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8236;

    // 0x141e66894: mov r8, r15
    r8 = v8433;

    // 0x141e66897: mov r13, r15
    r13 = v8433;

    // 0x141e6689a: imul r8, r12
    r8 = v8582;

    // 0x141e668b1: mov rax, r14
    rax = v8712;

    // 0x141e668b4: mov r10, r14
    r10 = v8712;

    // 0x141e668b7: xor rax, rdi
    rax = v8869;

    // 0x141e668be: mov rcx, rax
    rcx = v8882;

    // 0x141e668c5: mov r14, rax
    r14 = v8882;

    // 0x141e668cf: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7468;

    // 0x141e668d6: mov r15, qword ptr [rbp - 0x88]
    r15 = v7670;

    // 0x141e668e0: mov r15, qword ptr [rbp - 8]
    r15 = v7435;

    // 0x141e668e4: mov rbx, qword ptr [rbp - 0x160]
    rbx = v7420;

    // 0x141e6690b: mov r15, rcx
    r15 = v8969;

    // 0x141e66918: mov rdi, r10
    rdi = v8873;

    // 0x141e6691b: xor rdi, rax
    rdi = v8973;

    // 0x141e66922: mov rcx, rdi
    rcx = v8984;

    // 0x141e66929: mov r14, rdi
    r14 = v8984;

    // 0x141e66948: mov rax, r14
    rax = v9042;

    // 0x141e66961: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6479;

    // 0x141e6696f: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6406;

    // 0x141e66989: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5673;

    // 0x141e6698d: xor rsi, rax
    rsi = v9122;

    // 0x141e66994: mov rcx, rsi
    rcx = v9133;

    // 0x141e6699b: mov rdi, rsi
    rdi = v9133;

    // 0x141e669b0: add rdx, r8
    rdx = v8849;

    // 0x141e669c9: mov rax, qword ptr [rbp - 0x148]
    rax = v8091;

    // 0x141e669eb: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4866;

    // 0x141e669f2: xor rdi, rax
    rdi = t117;

    // 0x141e669f5: imul rdi, rax
    rdi = t118;

    // 0x141e669f9: mov rcx, rdi
    rcx = v9246;

    // 0x141e669fc: shr rcx, 0x3c
    rcx = t119;

    // 0x141e66a00: mov r15, rdi
    r15 = v9246;

    // 0x141e66a03: shr r15, 0x20
    r15 = t120;

    // 0x141e66a07: shr r15, cl
    r15 = t121;

    // 0x141e66a0d: add r10, rdx
    r10 = v9180;

    // 0x141e66a10: xor r15, rdi
    r15 = t122;

    // 0x141e66a13: imul r15, rax
    r15 = t123;

    // 0x141e66a17: xor r15, qword ptr [rbp - 0x198]
    r15 = t124;

    // 0x141e66a29: mov r14, r12
    r14 = v8582;

    // 0x141e66a33: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2880;

    // 0x141e66a3c: lea rcx, [r10 + r14]
    rcx = v9282;

    // 0x141e66a5f: sub r15, r10
    r15 = t125;

    // 0x141e66a62: sub r15, r14
    r15 = v9402;

    // 0x141e66a65: sub r15, r13
    r15 = v9410;

    // 0x141e66a72: mov r12, qword ptr [rbp - 0x98]
    r12 = v3772;

    // 0x141e66a79: mov rax, r12
    rax = v9428;

    // 0x141e66a7c: xor rax, rdi
    rax = v9426;

    // 0x141e66a83: mov rcx, rax
    rcx = v9439;

    // 0x141e66a8a: mov rdx, rax
    rdx = v9439;

    // 0x141e66a9e: add rbx, r15
    rbx = t126;

    // 0x141e66ab2: mov r15, r12
    r15 = v9428;

    // 0x141e66ab5: xor r15, rdi
    r15 = v9489;

    // 0x141e66abc: mov rcx, r15
    rcx = v9500;

    // 0x141e66ac3: mov rax, r15
    rax = v9500;

    // 0x141e66ad4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5176;

    // 0x141e66b07: mov rdi, r12
    rdi = v9428;

    // 0x141e66b0a: xor rdi, r8
    rdi = v9599;

    // 0x141e66b11: mov rcx, rdi
    rcx = v9610;

    // 0x141e66b18: mov r15, rdi
    r15 = v9610;

    // 0x141e66b22: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8781;

    // 0x141e66b2a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8815;

    // 0x141e66b2e: mov r11, qword ptr [rbp - 0x158]
    r11 = v8257;

    // 0x141e66b68: mov r9, r12
    r9 = v9428;

    // 0x141e66b6b: xor r9, rdx
    r9 = v9714;

    // 0x141e66b72: mov rcx, r9
    rcx = v9725;

    // 0x141e66b79: mov r11, r9
    r11 = v9725;

    // 0x141e66b9a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8282;

    // 0x141e66ba1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8830;

    // 0x141e66bb8: mov rsi, rcx
    rsi = v9801;

    // 0x141e66bc5: mov r11, r12
    r11 = v9428;

    // 0x141e66bc8: xor r11, rdx
    r11 = v9810;

    // 0x141e66bcf: mov rcx, r11
    rcx = v9821;

    // 0x141e66bd6: mov r15, r11
    r15 = v9821;

    // 0x141e66bdd: shr r15, cl
    r15 = v9836;

    // 0x141e66bf0: mov rax, r15
    rax = v9868;

    // 0x141e66bf6: sub rax, r14
    rax = v9888;

    // 0x141e66bf9: sub rax, r13
    rax = v9896;

    // 0x141e66bfc: sub rax, rbx
    rax = v9904;

    // 0x141e66c0c: mov r14, qword ptr [rbp - 8]
    r14 = v9362;

    // 0x141e66c17: add r14, r13
    r14 = v9932;

    // 0x141e66c1a: add r14, rbx
    r14 = v9940;

    // 0x141e66c21: mov rbx, rsi
    rbx = v9850;

    // 0x141e66c35: add r14, rcx
    r14 = v9975;

    // 0x141e66c3c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2988;

    // 0x141e66c43: mov rdx, r10
    rdx = v10002;

    // 0x141e66c46: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v2831;

    // 0x141e66c4d: and rdx, rdi
    rdx = t127;

    // 0x141e66c50: add rdx, rdx
    rdx = t128;

    // 0x141e66c53: lea rax, [r10 + rdi]
    rax = t129;

    // 0x141e66c57: mov rcx, rax
    rcx = v10023;

    // 0x141e66c5a: sub rax, rdx
    rax = t130;

    // 0x141e66c5d: mov rsi, r10
    rsi = v10002;

    // 0x141e66c60: shr rsi, 0x29
    rsi = t131;

    // 0x141e66c64: mov r15, rdi
    r15 = v10006;

    // 0x141e66c67: shr rdi, 0x29
    rdi = t132;

    // 0x141e66c6b: and esi, edi
    rsi = t133;

    // 0x141e66c77: mov r8, r10
    r8 = v10002;

    // 0x141e66c7a: and r8, rdi
    r8 = t134;

    // 0x141e66c7d: and rcx, rdi
    rcx = t135;

    // 0x141e66c80: shr r10, 0x2a
    r10 = t136;

    // 0x141e66c84: shr r15, 0x2a
    r15 = t137;

    // 0x141e66c8b: adc r15d, r10d
    r15 = t138;

    // 0x141e66c8e: and rax, rdi
    rax = t139;

    // 0x141e66c94: sbb r15d, esi
    r15 = t140;

    // 0x141e66ca1: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8374;

    // 0x141e66ca8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8503;

    // 0x141e66cb0: shl r15, 0x2a
    r15 = t141;

    // 0x141e66cb4: or r15, rax
    r15 = t142;

    // 0x141e66cb7: sub r9, r15
    r9 = t143;

    // 0x141e66cba: mov rcx, r9
    rcx = v10165;

    // 0x141e66cbd: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v10173;

    // 0x141e66cc5: lea rax, [rcx + r15]
    rax = t144;

    // 0x141e66cc9: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v2805;

    // 0x141e66cd0: sub rdi, rax
    rdi = t145;

    // 0x141e66cd3: mov r8, qword ptr [rbp - 0x30]
    r8 = v9013;

    // 0x141e66cd7: mov rsi, r8
    rsi = v10191;

    // 0x141e66cde: add rcx, rsi
    rcx = v10175;

    // 0x141e66ce1: sub r9, rcx
    r9 = t146;

    // 0x141e66ce4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9319;

    // 0x141e66ce8: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9104;

    // 0x141e66cef: or rcx, r12
    rcx = v10217;

    // 0x141e66cfd: sub rdi, rsi
    rdi = v10183;

    // 0x141e66d00: sub rdi, r9
    rdi = v10241;

    // 0x141e66d11: sub rcx, rax
    rcx = t147;

    // 0x141e66d14: add rax, rsi
    rax = v10179;

    // 0x141e66d17: sub rcx, rsi
    rcx = v10266;

    // 0x141e66d1a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9385;

    // 0x141e66d25: sub rcx, rdi
    rcx = v10282;

    // 0x141e66d28: sub rcx, r9
    rcx = v10296;

    // 0x141e66d35: add rsi, rcx
    rsi = t148;

    // 0x141e66d38: add rax, r9
    rax = v10274;

    // 0x141e66d3b: add rax, rdi
    rax = v10322;

    // 0x141e66d3e: mov rcx, rbx
    rcx = v9960;

    // 0x141e66d41: or rcx, qword ptr [rbp - 0x28]
    rcx = v9542;

    // 0x141e66d49: add rax, rsi
    rax = v10330;

    // 0x141e66d4c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2818;

    // 0x141e66d53: mov rsi, rdi
    rsi = v10359;

    // 0x141e66d56: and rsi, 0xffffffffffffff00
    rsi = t149;

    // 0x141e66d5d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6150;

    // 0x141e66d64: or rdx, rsi
    rdx = t150;

    // 0x141e66d67: mov rsi, r8
    rsi = v10191;

    // 0x141e66d6a: mov r9, qword ptr [rbp - 0x170]
    r9 = v6642;

    // 0x141e66d71: or rsi, r9
    rsi = v10381;

    // 0x141e66d7c: mov r8, qword ptr [rbp - 0x180]
    r8 = v6286;

    // 0x141e66d8a: sub rdi, rdx
    rdi = t151;

    // 0x141e66d9d: mov r10, qword ptr [rbp - 0x120]
    r10 = v2673;

    // 0x141e66dab: mov rax, r10
    rax = v10441;

    // 0x141e66dc7: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v3001;

    // 0x141e66dce: imul r10, r13
    r10 = t152;

    // 0x141e66dd6: mov r14, rcx
    r14 = v10340;

    // 0x141e66dd9: or r14, r11
    r14 = v10290;

    // 0x141e66ddc: or rdi, r14
    rdi = v10504;

    // 0x141e66de7: add rdi, rdx
    rdi = v10372;

    // 0x141e66dee: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2942;

    // 0x141e66df5: mov r9, qword ptr [rbp - 0x58]
    r9 = v5622;

    // 0x141e66df9: sub rbx, r9
    rbx = v10541;

    // 0x141e66dfc: mov r8, qword ptr [rbp - 0x10]
    r8 = v2859;

    // 0x141e66e09: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4111;

    // 0x141e66e1a: add r9, rbx
    r9 = v10583;

    // 0x141e66e1d: mov rax, qword ptr [rbp - 0x88]
    rax = v7670;

    // 0x141e66e24: sub rax, r9
    rax = v10602;

    // 0x141e66e34: add rax, qword ptr [rbp - 0x90]
    rax = v7468;

    // 0x141e66e41: add rbx, rax
    rbx = v10653;

    // 0x141e66e44: mov rdx, rax
    rdx = v10653;

    // 0x141e66e7e: sub rcx, r9
    rcx = v10754;

    // 0x141e66e81: sub rcx, rax
    rcx = v10758;

    // 0x141e66e84: sub rcx, rbx
    rcx = v10766;

    // 0x141e66e9a: sub rsi, r9
    rsi = v10788;

    // 0x141e66e9d: sub rsi, rax
    rsi = v10792;

    // 0x141e66ea0: sub rsi, rbx
    rsi = v10800;

    // 0x141e66ea3: sub rsi, rcx
    rsi = v10808;

    // 0x141e66eb3: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5446;

    // 0x141e66eba: sub rax, r9
    rax = v10834;

    // 0x141e66ec8: sub rax, rdx
    rax = v10844;

    // 0x141e66ecb: add rsi, rbx
    rsi = v10701;

    // 0x141e66ece: sub rax, rbx
    rax = v10854;

    // 0x141e66ed1: add rsi, rcx
    rsi = v10782;

    // 0x141e66ed4: sub rax, rcx
    rax = v10870;

    // 0x141e66ed7: mov r8, qword ptr [rbp - 0x28]
    r8 = v9542;

    // 0x141e66edf: add rsi, rdi
    rsi = v10896;

    // 0x141e66ee2: sub rax, rdi
    rax = v10886;

    // 0x141e66ee5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9850;

    // 0x141e66eed: add rax, rsi
    rax = v10900;

    // 0x141e66ef0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2673;

    // 0x141e66efe: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3506;

    // 0x141e66f05: mov rcx, rbx
    rcx = v10943;

    // 0x141e66f08: or rcx, qword ptr [rbp - 0x30]
    rcx = v10945;

    // 0x141e66f0c: or rcx, r12
    rcx = v10947;

    // 0x141e66f0f: or rcx, r14
    rcx = v10954;

    // 0x141e66f12: mov rax, qword ptr [rbp - 0xf0]
    rax = v2988;

    // 0x141e66f19: sub rax, r15
    rax = t153;

    // 0x141e66f1c: imul rcx, rax
    rcx = v10970;

    // 0x141e66f20: add rcx, r15
    rcx = t154;

    // 0x141e66f2a: add r10, r13
    r10 = v10492;

    // 0x141e66f34: mov r12, rdx
    r12 = v10930;

    // 0x141e66f49: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3014;

    // 0x141e66f50: sub rax, rdx
    rax = t155;

    // 0x141e66f5d: add rcx, rax
    rcx = t156;

    // 0x141e66f64: mov r15, r8
    r15 = v10894;

    // 0x141e66f67: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3867;

    // 0x141e66f6e: sub rsi, rdx
    rsi = t157;

    // 0x141e66f71: sub rsi, rcx
    rsi = v11056;

    // 0x141e66f78: mov r8, rdi
    r8 = v10916;

    // 0x141e66f7b: add rsi, rcx
    rsi = v11048;

    // 0x141e66f7e: add rsi, rdx
    rsi = v11028;

    // 0x141e66f93: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4866;

    // 0x141e66f9a: mov rdx, rdi
    rdx = v11107;

    // 0x141e66f9d: xor rdx, rax
    rdx = t158;

    // 0x141e66fa0: imul rdx, rax
    rdx = t159;

    // 0x141e66fa4: mov rcx, rdx
    rcx = v11118;

    // 0x141e66fa7: shr rcx, 0x3c
    rcx = t160;

    // 0x141e66fab: mov rsi, rdx
    rsi = v11118;

    // 0x141e66fae: shr rsi, 0x20
    rsi = t161;

    // 0x141e66fb2: shr rsi, cl
    rsi = t162;

    // 0x141e66fb5: xor rsi, rdx
    rsi = t163;

    // 0x141e66fb8: imul rsi, rax
    rsi = t164;

    // 0x141e66fc6: mov rdx, rdi
    rdx = v11107;

    // 0x141e66fc9: xor rdx, rax
    rdx = t165;

    // 0x141e66fcc: imul rdx, rax
    rdx = t166;

    // 0x141e66fd0: mov rcx, rdx
    rcx = v11169;

    // 0x141e66fd3: mov rdi, rdx
    rdi = v11169;

    // 0x141e66fd6: shr rcx, 0x3c
    rcx = t167;

    // 0x141e66fda: shr rdx, 0x20
    rdx = t168;

    // 0x141e66fde: shr rdx, cl
    rdx = t169;

    // 0x141e66fe1: xor rdx, rdi
    rdx = t170;

    // 0x141e66fe4: imul rdx, rax
    rdx = t171;

    // 0x141e66fe8: xor rdx, rsi
    rdx = t172;

    // 0x141e66ff5: xor rax, rdx
    rax = t173;

    // 0x141e67002: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3040;

    // 0x141e67009: imul rcx, r14
    rcx = t174;

    // 0x141e6701b: add rcx, rdx
    rcx = v11229;

    // 0x141e67028: add rsi, rcx
    rsi = t175;

    // 0x141e67035: imul rcx, rax
    rcx = t176;

    // 0x141e67039: add rsi, rcx
    rsi = t177;

    // 0x141e67046: imul rcx, r14
    rcx = t178;

    // 0x141e6704a: add rcx, rdx
    rcx = v11273;

    // 0x141e6704d: add rcx, rax
    rcx = t179;

    // 0x141e67050: mov rdx, rcx
    rdx = v11285;

    // 0x141e67061: add rax, r14
    rax = v11227;

    // 0x141e67068: add rax, rsi
    rax = v11301;

    // 0x141e6706b: sub rdx, rsi
    rdx = v11293;

    // 0x141e67078: add rcx, rdx
    rcx = t180;

    // 0x141e6707f: add rcx, rax
    rcx = v11313;

    // 0x141e6708a: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3066;

    // 0x141e67091: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v5203;

    // 0x141e67098: sub r8, rcx
    r8 = v11364;

    // 0x141e6709b: mov rax, qword ptr [rbp - 0x208]
    rax = v3053;

    // 0x141e670a2: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5224;

    // 0x141e670a9: sbb rdi, rax
    rdi = v11376;

    // 0x141e670b2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2880;

    // 0x141e670c3: mov edx, dword ptr [rbp - 0xf8]
    rdx = t181;

    // 0x141e670cb: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v5151;

    // 0x141e670d2: and esi, dword ptr [rbp - 0xfc]
    rsi = t182;

    // 0x141e670e1: mov rdx, r8
    rdx = v11366;

    // 0x141e670e8: add rdx, rcx
    rdx = v11362;

    // 0x141e670eb: mov rcx, rdi
    rcx = v11449;

    // 0x141e6710b: mov r13, qword ptr [rbp - 0x10]
    r13 = v2859;

    // 0x141e67112: sub rcx, r14
    rcx = t183;

    // 0x141e6711f: add rax, rcx
    rax = t184;

    // 0x141e6712c: imul rcx, rbx
    rcx = v11528;

    // 0x141e67130: mov rsi, rbx
    rsi = v10943;

    // 0x141e67133: imul rsi, rax
    rsi = v11520;

    // 0x141e67137: add r14, rsi
    r14 = t185;

    // 0x141e6713a: mov r8, qword ptr [rbp - 0x210]
    r8 = v3079;

    // 0x141e67141: sub r8, r14
    r8 = t186;

    // 0x141e67151: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9013;

    // 0x141e6715d: add rsi, rdi
    rsi = v11536;

    // 0x141e67160: sub rax, rsi
    rax = t187;

    // 0x141e67163: add r14, rdi
    r14 = v11540;

    // 0x141e67166: mov r10, qword ptr [rbp - 0x98]
    r10 = v10219;

    // 0x141e67171: add rdi, rax
    rdi = v11604;

    // 0x141e67174: sub r8, rdi
    r8 = v11550;

    // 0x141e6717b: mov rsi, r14
    rsi = v11594;

    // 0x141e6717e: neg rsi
    rsi = t188;

    // 0x141e67181: sub rsi, r8
    rsi = v11630;

    // 0x141e67184: mov r9, r8
    r9 = v11624;

    // 0x141e67187: sub rsi, rax
    rsi = v11638;

    // 0x141e67194: add rdi, rsi
    rdi = t189;

    // 0x141e671a8: sub rsi, r14
    rsi = t190;

    // 0x141e671ab: sub rsi, r8
    rsi = v11679;

    // 0x141e671ae: sub rsi, rax
    rsi = v11687;

    // 0x141e671b1: sub rsi, rdi
    rsi = v11695;

    // 0x141e671be: add r8, rsi
    r8 = t191;

    // 0x141e671c1: add rax, r14
    rax = v11594;

    // 0x141e671c4: add rax, r9
    rax = v11721;

    // 0x141e671c7: add rax, rdi
    rax = v11729;

    // 0x141e671ca: mov r14, qword ptr [rbp - 0x38]
    r14 = v9850;

    // 0x141e671d2: add rax, r8
    rax = v11737;

    // 0x141e671e7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9042;

    // 0x141e671f2: add rax, rsi
    rax = v11772;

    // 0x141e671f5: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9301;

    // 0x141e671f9: sub rdi, rax
    rdi = t192;

    // 0x141e67206: add rsi, rdi
    rsi = t193;

    // 0x141e6720d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9868;

    // 0x141e67214: sub rdi, rsi
    rdi = v11820;

    // 0x141e67217: mov r8, rdi
    r8 = v11828;

    // 0x141e6722e: add rax, rsi
    rax = v11848;

    // 0x141e67242: add rsi, rdi
    rsi = v11866;

    // 0x141e67245: mov rax, rbx
    rax = v10943;

    // 0x141e6725a: imul rax, rsi
    rax = v11899;

    // 0x141e6725e: sub rcx, rdx
    rcx = v11530;

    // 0x141e67268: sub rcx, rsi
    rcx = v11905;

    // 0x141e67283: sub rcx, rdi
    rcx = v11925;

    // 0x141e67297: sub rcx, r8
    rcx = v11955;

    // 0x141e672af: add rax, rdx
    rax = v11999;

    // 0x141e672b2: add rax, rsi
    rax = v12007;

    // 0x141e672b5: add rax, rdi
    rax = v12015;

    // 0x141e672b8: add rax, r8
    rax = v12023;

    // 0x141e672c9: add rcx, r9
    rcx = v12047;

    // 0x141e672d6: pop rbp
    rbp = v2057;

    // 0x1403eeee1: mov rsp, r12
    rsp = v11020;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10351;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10522;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10922;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10982;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11001;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11086;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11343;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11751;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12147;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12091;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12091;

    // 0x1401b0898: imul rdx, rax
    rdx = t194;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12221;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t195;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12221;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t196;

    // 0x1401b08aa: shr rbx, cl
    rbx = t197;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t198;

    // 0x1401b08b0: imul rbx, rax
    rbx = t199;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t200;

    // 0x1401b08c1: imul rax, rbx
    rax = t201;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t202;

    // 0x1401b08d2: xor rcx, rax
    rcx = t203;

    // 0x1401b08df: imul rax, rbx
    rax = t204;

    // 0x1401b08ed: xor r8, rax
    r8 = t205;

    // 0x1401b08fa: imul rax, rbx
    rax = t206;

    // 0x1401b0905: sub r9, rax
    r9 = t207;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x14049ba5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140060654: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140060665: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e65532: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e65541: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x20;
    *(uint8_t*)0x7fff001fed0e = 0xc2;
    *(uint8_t*)0x7fff001fed0d = 0x48;
    *(uint8_t*)0x7fff001fed0c = 0xf4;
    *(uint8_t*)0x7fff001fed0b = 0x32;
    *(uint8_t*)0x7fff001fed0a = 0x53;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141e6554d: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t292;
    *(uint8_t*)0x7fff001fec56 = t293;
    *(uint8_t*)0x7fff001fec55 = t294;
    *(uint8_t*)0x7fff001fec54 = t295;
    *(uint8_t*)0x7fff001fec53 = t296;
    *(uint8_t*)0x7fff001fec52 = t297;
    *(uint8_t*)0x7fff001fec51 = t298;
    *(uint64_t*)0x7fff001fec50 = v2805;

    // 0x141e65559: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t299;
    *(uint8_t*)0x7fff001fed86 = t300;
    *(uint8_t*)0x7fff001fed85 = t301;
    *(uint8_t*)0x7fff001fed84 = t302;
    *(uint8_t*)0x7fff001fed83 = t303;
    *(uint8_t*)0x7fff001fed82 = t304;
    *(uint8_t*)0x7fff001fed81 = t305;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x141e65568: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t306;
    *(uint8_t*)0x7fff001fec5e = t307;
    *(uint8_t*)0x7fff001fec5d = t308;
    *(uint8_t*)0x7fff001fec5c = t309;
    *(uint8_t*)0x7fff001fec5b = t310;
    *(uint8_t*)0x7fff001fec5a = t311;
    *(uint8_t*)0x7fff001fec59 = t312;
    *(uint64_t*)0x7fff001fec58 = v2831;

    // 0x141e6557f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x141e65597: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9782e6497683c1fe;

    // 0x141e655ba: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2893;

    // 0x141e655be: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x33;
    *(uint8_t*)0x7fff001fee26 = 0x22;
    *(uint8_t*)0x7fff001fee25 = 0x75;
    *(uint8_t*)0x7fff001fee24 = 0x17;
    *(uint8_t*)0x7fff001fee23 = 0x7b;
    *(uint8_t*)0x7fff001fee22 = 0x74;
    *(uint8_t*)0x7fff001fee21 = 0x81;
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x141e655e1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x141e655eb: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x141e655fd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t313;
    *(uint8_t*)0x7fff001fed46 = t314;
    *(uint8_t*)0x7fff001fed45 = t315;
    *(uint8_t*)0x7fff001fed44 = t316;
    *(uint8_t*)0x7fff001fed43 = t317;
    *(uint8_t*)0x7fff001fed42 = t318;
    *(uint8_t*)0x7fff001fed41 = t319;
    *(uint64_t*)0x7fff001fed40 = v2988;

    // 0x141e6560c: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t320;
    *(uint8_t*)0x7fff001fec46 = t321;
    *(uint8_t*)0x7fff001fec45 = t322;
    *(uint8_t*)0x7fff001fec44 = t323;
    *(uint8_t*)0x7fff001fec43 = t324;
    *(uint8_t*)0x7fff001fec42 = t325;
    *(uint8_t*)0x7fff001fec41 = t326;
    *(uint64_t*)0x7fff001fec40 = v3001;

    // 0x141e6561b: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t327;
    *(uint8_t*)0x7fff001fec3e = t328;
    *(uint8_t*)0x7fff001fec3d = t329;
    *(uint8_t*)0x7fff001fec3c = t330;
    *(uint8_t*)0x7fff001fec3b = t331;
    *(uint8_t*)0x7fff001fec3a = t332;
    *(uint8_t*)0x7fff001fec39 = t333;
    *(uint64_t*)0x7fff001fec38 = v3014;

    // 0x141e6562a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t334;
    *(uint8_t*)0x7fff001fee2e = t335;
    *(uint8_t*)0x7fff001fee2d = t336;
    *(uint8_t*)0x7fff001fee2c = t337;
    *(uint8_t*)0x7fff001fee2b = t338;
    *(uint8_t*)0x7fff001fee2a = t339;
    *(uint8_t*)0x7fff001fee29 = t340;
    *(uint64_t*)0x7fff001fee28 = v3027;

    // 0x141e65636: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t341;
    *(uint8_t*)0x7fff001fed4e = t342;
    *(uint8_t*)0x7fff001fed4d = t343;
    *(uint8_t*)0x7fff001fed4c = t344;
    *(uint8_t*)0x7fff001fed4b = t345;
    *(uint8_t*)0x7fff001fed4a = t346;
    *(uint8_t*)0x7fff001fed49 = t347;
    *(uint64_t*)0x7fff001fed48 = v3040;

    // 0x141e65645: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3053;

    // 0x141e65654: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3066;

    // 0x141e65663: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t348;
    *(uint8_t*)0x7fff001fec26 = t349;
    *(uint8_t*)0x7fff001fec25 = t350;
    *(uint8_t*)0x7fff001fec24 = t351;
    *(uint8_t*)0x7fff001fec23 = t352;
    *(uint8_t*)0x7fff001fec22 = t353;
    *(uint8_t*)0x7fff001fec21 = t354;
    *(uint64_t*)0x7fff001fec20 = v3079;

    // 0x141e65689: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2942;

    // 0x141e65690: mov dword ptr [rcx + rdi], edx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x141e656aa: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3141;

    // 0x141e65728: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3231;

    // 0x141e6575b: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3280;

    // 0x141e6577d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3406;

    // 0x141e657c1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3484;

    // 0x141e657d9: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3506;

    // 0x141e657ee: mov r14d, r11d
    *(bytes<0>*)<sym> = t355;

    // 0x141e657f1: and r14d, 0xffffffc
    *(bytes<0>*)<sym> = t356;

    // 0x141e657f8: lea ecx, [rdi + r11]
    *(bytes<0>*)<sym> = t355;

    // 0x141e65801: and ecx, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x141e65811: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141e65818: mov r12d, r10d
    *(bytes<0>*)<sym> = t358;

    // 0x141e6581b: and r12d, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x141e65821: cmp r14d, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x141e65828: add esi, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x141e6582b: lea r14d, [rsi + r10]
    *(bytes<0>*)<sym> = t362;

    // 0x141e65839: and r13d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x141e6584a: cmp r12d, r13d
    *(bytes<0>*)<sym> = t364;

    // 0x141e65851: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t365;

    // 0x141e6587a: movzx ecx, r15b
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x141e6589b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3772;

    // 0x141e658c0: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3798;

    // 0x141e658ce: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3819;

    // 0x141e658f9: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x82;
    *(uint8_t*)0x7fff001fec4e = 0xa5;
    *(uint8_t*)0x7fff001fec4d = 0x33;
    *(uint8_t*)0x7fff001fec4c = 0xbe;
    *(uint8_t*)0x7fff001fec4b = 0x24;
    *(uint8_t*)0x7fff001fec4a = 0x9e;
    *(uint8_t*)0x7fff001fec49 = 0xdc;
    *(uint64_t*)0x7fff001fec48 = v3867;

    // 0x141e65916: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3902;

    // 0x141e65920: lea r8d, [r15 + r11]
    *(bytes<0>*)<sym> = t355;

    // 0x141e65924: and r8d, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x141e65936: cmp r12d, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x141e6593d: add r10d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x141e65943: and ebx, r11d
    *(bytes<0>*)<sym> = t371;

    // 0x141e65954: cmp r13d, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x141e6595a: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t373;

    // 0x141e65977: movzx esi, sil
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x141e65a92: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4111;

    // 0x141e65aeb: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e65af2: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e65b1b: mov dword ptr [rdx + rcx], r8d
    *(uint8_t*)0x14032b9d3 = 0x0;
    *(uint8_t*)0x14032b9d2 = 0x0;
    *(uint8_t*)0x14032b9d1 = 0x0;
    *(uint8_t*)0x14032b9d0 = 0x0;
    *(uint32_t*)0x14032b9d0 = 0x0;

    // 0x141e65bd0: cmp r8, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x141e65bd6: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint32_t*)0x7fff001fed34 = t378;

    // 0x141e65bec: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t379;
    *(uint8_t*)0x7fff001fed1e = t380;
    *(uint8_t*)0x7fff001fed1d = t381;
    *(uint8_t*)0x7fff001fed1c = t382;
    *(uint8_t*)0x7fff001fed1b = t383;
    *(uint8_t*)0x7fff001fed1a = t384;
    *(uint8_t*)0x7fff001fed19 = t385;
    *(uint64_t*)0x7fff001fed18 = v4866;

    // 0x141e65c15: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t386;
    *(uint8_t*)0x7fff001fec9e = t387;
    *(uint8_t*)0x7fff001fec9d = t388;
    *(uint8_t*)0x7fff001fec9c = t389;
    *(uint8_t*)0x7fff001fec9b = t390;
    *(uint8_t*)0x7fff001fec9a = t391;
    *(uint8_t*)0x7fff001fec99 = t392;
    *(uint64_t*)0x7fff001fec98 = v4858;

    // 0x141e65c28: cmp r10, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x141e65c2f: mov ebx, esi
    *(bytes<0>*)<sym> = t394;

    // 0x141e65c31: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = t395;
    *(uint32_t*)0x7fff001fed38 = t394;

    // 0x141e65c65: and esi, eax
    *(bytes<0>*)<sym> = t396;

    // 0x141e65c74: cmp r10, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x141e65c7f: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5151;

    // 0x141e65c86: and esi, eax
    *(bytes<0>*)<sym> = t398;

    // 0x141e65cb3: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x7d;
    *(uint8_t*)0x7fff001fec76 = 0xb3;
    *(uint8_t*)0x7fff001fec75 = 0x73;
    *(uint8_t*)0x7fff001fec74 = 0x3e;
    *(uint8_t*)0x7fff001fec73 = 0xe4;
    *(uint8_t*)0x7fff001fec72 = 0x7d;
    *(uint8_t*)0x7fff001fec71 = 0x19;
    *(uint64_t*)0x7fff001fec70 = v5203;

    // 0x141e65cc3: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5224;

    // 0x141e65cfe: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t399;
    *(uint8_t*)0x7fff001fee0e = t400;
    *(uint8_t*)0x7fff001fee0d = t401;
    *(uint8_t*)0x7fff001fee0c = t402;
    *(uint8_t*)0x7fff001fee0b = t403;
    *(uint8_t*)0x7fff001fee0a = t404;
    *(uint8_t*)0x7fff001fee09 = t405;
    *(uint64_t*)0x7fff001fee08 = v5176;

    // 0x141e65d0d: movdqu xmmword ptr [rdx + r12], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x7d;
    *(uint8_t*)0x7fff001fecf6 = 0xb3;
    *(uint8_t*)0x7fff001fecf5 = 0x73;
    *(uint8_t*)0x7fff001fecf4 = 0x3e;
    *(uint8_t*)0x7fff001fecf3 = 0xe4;
    *(uint8_t*)0x7fff001fecf2 = 0x7d;
    *(uint8_t*)0x7fff001fecf1 = 0x19;
    *(uint128_t*)0x7fff001fecf0 = 0x7db3733ee47d193e;

    // 0x141e65d75: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x78;
    *(uint8_t*)0x7fff001fec8e = 0xa1;
    *(uint8_t*)0x7fff001fec8d = 0x98;
    *(uint8_t*)0x7fff001fec8c = 0x86;
    *(uint8_t*)0x7fff001fec8b = 0x7c;
    *(uint8_t*)0x7fff001fec8a = 0x1c;
    *(uint8_t*)0x7fff001fec89 = 0x26;
    *(uint64_t*)0x7fff001fec88 = v5426;

    // 0x141e65d8a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x5;
    *(uint8_t*)0x7fff001fec86 = 0x82;
    *(uint8_t*)0x7fff001fec85 = 0xd3;
    *(uint8_t*)0x7fff001fec84 = 0xb9;
    *(uint8_t*)0x7fff001fec83 = 0xe7;
    *(uint8_t*)0x7fff001fec82 = 0x9a;
    *(uint8_t*)0x7fff001fec81 = 0xb2;
    *(uint64_t*)0x7fff001fec80 = v5446;

    // 0x141e65da5: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x14032b9cf = t406;
    *(uint8_t*)0x14032b9ce = t407;
    *(uint8_t*)0x14032b9cd = t408;
    *(uint8_t*)0x14032b9cc = t409;
    *(uint8_t*)0x14032b9cb = t410;
    *(uint8_t*)0x14032b9ca = t411;
    *(uint8_t*)0x14032b9c9 = t412;
    *(uint64_t*)0x14032b9c8 = v5487;

    // 0x141e65df6: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v5522;

    // 0x141e65e09: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5622;

    // 0x141e65e12: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5637;

    // 0x141e65e41: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5673;

    // 0x141e65e8d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x8c;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0xd0;
    *(uint8_t*)0x7fff001fedc4 = 0x79;
    *(uint64_t*)0x7fff001fedc0 = v5789;

    // 0x141e65e9a: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141e65ed2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5876;

    // 0x141e65f3e: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0xd2;
    *(uint8_t*)0x7fff001feca6 = 0xce;
    *(uint8_t*)0x7fff001feca5 = 0xd8;
    *(uint8_t*)0x7fff001feca4 = 0x8f;
    *(uint8_t*)0x7fff001feca3 = 0xd;
    *(uint8_t*)0x7fff001feca2 = 0xd6;
    *(uint8_t*)0x7fff001feca1 = 0x3c;
    *(uint64_t*)0x7fff001feca0 = v6005;

    // 0x141e65f5c: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x9;
    *(uint8_t*)0x7fff001fec96 = 0xde;
    *(uint8_t*)0x7fff001fec95 = 0x4d;
    *(uint8_t*)0x7fff001fec94 = 0x54;
    *(uint8_t*)0x7fff001fec93 = 0x69;
    *(uint8_t*)0x7fff001fec92 = 0x10;
    *(uint8_t*)0x7fff001fec91 = 0x77;
    *(uint64_t*)0x7fff001fec90 = v6043;

    // 0x141e65f70: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xd2;
    *(uint8_t*)0x7fff001fed76 = 0xa8;
    *(uint8_t*)0x7fff001fed75 = 0x81;
    *(uint8_t*)0x7fff001fed74 = 0x25;
    *(uint64_t*)0x7fff001fed70 = v6063;

    // 0x141e65fb3: and eax, 0xffffff00
    *(bytes<0>*)<sym> = t413;

    // 0x141e65fbb: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6150;

    // 0x141e65fc2: or eax, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x141e6600e: mov dword ptr [r15 + r10], eax
    *(uint8_t*)0x7fff001ff077 = t415;
    *(uint8_t*)0x7fff001ff076 = t416;
    *(uint8_t*)0x7fff001ff075 = t417;
    *(uint8_t*)0x7fff001ff074 = t418;
    *(uint32_t*)0x7fff001ff074 = v6163;

    // 0x141e6602b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xc0;
    *(uint8_t*)0x7fff001fecb6 = 0x51;
    *(uint8_t*)0x7fff001fecb5 = 0x41;
    *(uint8_t*)0x7fff001fecb4 = 0xbf;
    *(uint8_t*)0x7fff001fecb3 = 0x74;
    *(uint8_t*)0x7fff001fecb2 = 0x6e;
    *(uint8_t*)0x7fff001fecb1 = 0xfa;
    *(uint64_t*)0x7fff001fecb0 = v6286;

    // 0x141e66067: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6350;

    // 0x141e6608b: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6406;

    // 0x141e660ce: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x38;
    *(uint8_t*)0x7fff001fecce = 0xbf;
    *(uint8_t*)0x7fff001feccd = 0xea;
    *(uint8_t*)0x7fff001feccc = 0xda;
    *(uint8_t*)0x7fff001feccb = 0xb4;
    *(uint8_t*)0x7fff001fecca = 0x4d;
    *(uint8_t*)0x7fff001fecc9 = 0x10;
    *(uint64_t*)0x7fff001fecc8 = v6479;

    // 0x141e660e4: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6513;

    // 0x141e6615a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6642;

    // 0x141e661d7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7d23f30d49c643e0;

    // 0x141e6621a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xea79003811f8e7ad;

    // 0x141e66259: cmp r12, rax
    *(bytes<0>*)<sym> = 0x76412c7c233395d7;

    // 0x141e66269: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v6970;

    // 0x141e662b2: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7060;

    // 0x141e663e4: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7420;

    // 0x141e663ee: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7435;

    // 0x141e663fb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7468;

    // 0x141e664b4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7670;

    // 0x141e6650b: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x141e665c7: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xeb;
    *(uint8_t*)0x7fff001fece6 = 0xae;
    *(uint8_t*)0x7fff001fece5 = 0xf7;
    *(uint8_t*)0x7fff001fece4 = 0x1f;
    *(uint8_t*)0x7fff001fece3 = 0xd7;
    *(uint8_t*)0x7fff001fece2 = 0xf9;
    *(uint8_t*)0x7fff001fece1 = 0xfd;
    *(uint64_t*)0x7fff001fece0 = v8006;

    // 0x141e6660d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xf2;
    *(uint8_t*)0x7fff001fecee = 0x45;
    *(uint8_t*)0x7fff001feced = 0xa2;
    *(uint8_t*)0x7fff001fecec = 0x16;
    *(uint8_t*)0x7fff001feceb = 0x27;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xcc;
    *(uint64_t*)0x7fff001fece8 = v8091;

    // 0x141e6661c: mov dword ptr [rbp - 0xc0], r12d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x141e66692: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8236;

    // 0x141e666a0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x32;
    *(uint8_t*)0x7fff001fecd9 = 0xb9;
    *(uint64_t*)0x7fff001fecd8 = v8257;

    // 0x141e666b1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v8282;

    // 0x141e66700: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x1a;
    *(uint8_t*)0x7fff001fed6c = 0x34;
    *(uint8_t*)0x7fff001fed6b = 0x53;
    *(uint8_t*)0x7fff001fed6a = 0x61;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v8374;

    // 0x141e66773: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x1b;
    *(uint8_t*)0x7fff001fedf1 = 0x8;
    *(uint64_t*)0x7fff001fedf0 = v8503;

    // 0x141e6686b: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8781;

    // 0x141e66888: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8815;

    // 0x141e66890: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v8830;

    // 0x141e668eb: mov dword ptr [rbx + r15], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x1;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x141e66905: cmp r14, rax
    *(bytes<0>*)<sym> = 0xafbd9dadc783dfe7;

    // 0x141e66936: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9013;

    // 0x141e66944: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x78;
    *(uint8_t*)0x7fff001fedce = 0xbe;
    *(uint8_t*)0x7fff001fedcd = 0x12;
    *(uint8_t*)0x7fff001fedcc = 0x64;
    *(uint8_t*)0x7fff001fedcb = 0x1a;
    *(uint8_t*)0x7fff001fedca = 0xf4;
    *(uint8_t*)0x7fff001fedc9 = 0x73;
    *(uint64_t*)0x7fff001fedc8 = v9042;

    // 0x141e66978: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9104;

    // 0x141e66a1e: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t419;
    *(uint8_t*)0x7fff001fedb6 = t420;
    *(uint8_t*)0x7fff001fedb5 = t421;
    *(uint8_t*)0x7fff001fedb4 = t422;
    *(uint8_t*)0x7fff001fedb3 = t423;
    *(uint8_t*)0x7fff001fedb2 = t424;
    *(uint8_t*)0x7fff001fedb1 = t425;
    *(uint64_t*)0x7fff001fedb0 = v9301;

    // 0x141e66a25: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9319;

    // 0x141e66a40: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9362;

    // 0x141e66a54: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9385;

    // 0x141e66ada: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9542;

    // 0x141e66af1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5cc850bb9bac0c9a;

    // 0x141e66afa: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141e66b26: mov dword ptr [rcx + r11], r9d
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint32_t*)0x7fff001ff074 = 0x0;

    // 0x141e66b35: mov dword ptr [rcx + r11], r9d
    *(uint8_t*)0x14032b9c3 = 0x0;
    *(uint8_t*)0x14032b9c2 = 0x0;
    *(uint8_t*)0x14032b9c1 = 0x0;
    *(uint8_t*)0x14032b9c0 = 0x0;
    *(uint32_t*)0x14032b9c0 = 0x0;

    // 0x141e66b53: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9887eb802b045ad;

    // 0x141e66b5b: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141e66b97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfb6bbc89ecdf2618;

    // 0x141e66bb1: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141e66bec: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0xee;
    *(uint8_t*)0x7fff001fee1e = 0x68;
    *(uint8_t*)0x7fff001fee1d = 0x78;
    *(uint8_t*)0x7fff001fee1c = 0x50;
    *(uint8_t*)0x7fff001fee1b = 0x39;
    *(uint8_t*)0x7fff001fee1a = 0x87;
    *(uint8_t*)0x7fff001fee19 = 0x48;
    *(uint64_t*)0x7fff001fee18 = v9868;

    // 0x141e66c24: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9850;

    // 0x141e66c38: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0xd7;
    *(uint8_t*)0x7fff001fee2e = 0x89;
    *(uint8_t*)0x7fff001fee2d = 0xf3;
    *(uint8_t*)0x7fff001fee2c = 0x3e;
    *(uint8_t*)0x7fff001fee2b = 0x88;
    *(uint8_t*)0x7fff001fee2a = 0xf8;
    *(uint8_t*)0x7fff001fee29 = 0xc5;
    *(uint64_t*)0x7fff001fee28 = v9983;

    // 0x141e66c6b: and esi, edi
    *(bytes<0>*)<sym> = t426;

    // 0x141e66c88: cmp rcx, r8
    *(bytes<0>*)<sym> = t427;

    // 0x141e66c8b: adc r15d, r10d
    *(bytes<0>*)<sym> = t428;

    // 0x141e66c91: cmp rcx, rax
    *(bytes<0>*)<sym> = t429;

    // 0x141e66c94: sbb r15d, esi
    *(bytes<0>*)<sym> = t430;

    // 0x141e66cac: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v10138;

    // 0x141e66cf2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10219;

    // 0x141e66d8d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v10408;

    // 0x141e66da4: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = 0xd7;
    *(uint8_t*)0x7fff001fee46 = 0x89;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0x3e;
    *(uint8_t*)0x7fff001fee43 = 0x88;
    *(uint8_t*)0x7fff001fee42 = 0xf8;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v9983;

    // 0x141e66da7: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v10351;

    // 0x141e66dea: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v10522;

    // 0x141e66ef7: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10922;

    // 0x141e66f23: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t452;
    *(uint8_t*)0x7fff001fef3e = t453;
    *(uint8_t*)0x7fff001fef3d = t454;
    *(uint8_t*)0x7fff001fef3c = t455;
    *(uint8_t*)0x7fff001fef3b = t456;
    *(uint8_t*)0x7fff001fef3a = t457;
    *(uint8_t*)0x7fff001fef39 = t458;
    *(uint64_t*)0x7fff001fef38 = v10982;

    // 0x141e66f2d: mov qword ptr [rdx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t459;
    *(uint8_t*)0x7fff001fef46 = t460;
    *(uint8_t*)0x7fff001fef45 = t461;
    *(uint8_t*)0x7fff001fef44 = t462;
    *(uint8_t*)0x7fff001fef43 = t463;
    *(uint8_t*)0x7fff001fef42 = t464;
    *(uint8_t*)0x7fff001fef41 = t465;
    *(uint64_t*)0x7fff001fef40 = v11001;

    // 0x141e66f81: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t466;
    *(uint8_t*)0x7fff001fef66 = t467;
    *(uint8_t*)0x7fff001fef65 = t468;
    *(uint8_t*)0x7fff001fef64 = t469;
    *(uint8_t*)0x7fff001fef63 = t470;
    *(uint8_t*)0x7fff001fef62 = t471;
    *(uint8_t*)0x7fff001fef61 = t472;
    *(uint64_t*)0x7fff001fef60 = v11086;

    // 0x141e67082: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
    *(uint64_t*)0x7fff001fef98 = v11343;

    // 0x141e670c3: mov edx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t394;

    // 0x141e670d2: and esi, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t480;

    // 0x141e670f1: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11469;

    // 0x141e670f9: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11459;

    // 0x141e671d5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
    *(uint64_t*)0x7fff001fefb0 = v11751;

    // 0x141e67248: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0x27;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0xc4;
    *(uint8_t*)0x7fff001fefd9 = 0xa5;
    *(uint64_t*)0x7fff001fefd8 = v11878;

    // 0x1403eeee4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1403eeee9;

    // 0x1403eeef1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1403eeef5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t488;
    *(uint8_t*)0x7fff001feff6 = t489;
    *(uint8_t*)0x7fff001feff5 = t490;
    *(uint8_t*)0x7fff001feff4 = t491;
    *(uint8_t*)0x7fff001feff3 = t492;
    *(uint8_t*)0x7fff001feff2 = t493;
    *(uint8_t*)0x7fff001feff1 = t494;
    *(uint64_t*)0x7fff001feff0 = v12111;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t495;
    *(uint8_t*)0x7fff001fefee = t496;
    *(uint8_t*)0x7fff001fefed = t497;
    *(uint8_t*)0x7fff001fefec = t498;
    *(uint8_t*)0x7fff001fefeb = t499;
    *(uint8_t*)0x7fff001fefea = t500;
    *(uint8_t*)0x7fff001fefe9 = t501;
    *(uint64_t*)0x7fff001fefe8 = v12143;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t502;
    *(uint8_t*)0x7fff001fefe6 = t503;
    *(uint8_t*)0x7fff001fefe5 = t504;
    *(uint8_t*)0x7fff001fefe4 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v12141;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;
```
