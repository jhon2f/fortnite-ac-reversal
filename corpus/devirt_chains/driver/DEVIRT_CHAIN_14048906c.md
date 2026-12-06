# Devirtualized pseudocode — chain driver_14048906c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048906c` |
| seed | `0xe61e963166696341` |
| insns_emulated | `3588` |
| expected_insns | `918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1460` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 869 |
| raw mem_writes | 6317 |
| stmts after lifting | 2054 |
| constant-only writes before fold | 1153 |
| constant-only writes after fold  | 1153 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 617 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1462
```

## CSE common sub-expressions

```
    t1 = (v2909 * v2885)
    t2 = (v2932 * v2917)
    t3 = (v2934 + v2057)
    t4 = (v3405 >> 0x27)
    t5 = (v3428 & v3426)
    t6 = zext<?>(v3498)
    t7 = (v3511 >> 0x15)
    t8 = zext<?>(v3547)
    t9 = zext<?>(v3555)
   t10 = (v3563 >> 0x16)
   t11 = zext<?>(v3590)
   t12 = concat(0x0, (((~(v3619) & ~(v3623)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3644)
   t14 = zext<?>(v3655)
   t15 = zext<?>(v3681)
   t16 = (v3671 << 0x16)
   t17 = (v3689 | v3556)
   t18 = (v3726 >> 0x2b)
   t19 = (v3749 >> 0x2c)
   t20 = concat(0x0, (((~(v3767) & ~(v3771)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3775)
   t22 = concat(0x0, ((v3790 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3794)
   t24 = zext<?>(v3802)
   t25 = zext<?>(v3881)
   t26 = zext<?>(v3890)
   t27 = (v3907 & v3696)
   t28 = (v3899 << 0x2c)
   t29 = (v3909 | v3916)
   t30 = (v3954 - v3071)
   t31 = (v3956 + v3947)
   t32 = (v3972 - v3071)
   t33 = (v3964 - v3993)
   t34 = (v4005 + v3997)
   t35 = (v3993 + v3071)
   t36 = (v5865 - v5867)
   t37 = -(v5867)
   t38 = (v5894 - v5888)
   t39 = (v5867 + v5914)
   t40 = -(v5914)
   t41 = zext<?>(v5963)
   t42 = zext<?>(v5966)
   t43 = zext<?>(v5974)
   t44 = zext<?>(v5985)
   t45 = zext<?>(v5990)
   t46 = zext<?>(v5998)
   t47 = zext<?>(v6007)
   t48 = zext<?>(v6010)
   t49 = zext<?>(v6019)
   t50 = (v6027 >> 0x17)
   t51 = zext<?>(v6038)
   t52 = concat(0x0, ((v6055 == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, (((~(v6072) & ~(v6076)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v6080)
   t55 = zext<?>(v6091)
   t56 = zext<?>(v6096)
   t57 = zext<?>(v6104)
   t58 = zext<?>(v6113)
   t59 = zext<?>(v6122)
   t60 = (v6114 << 0x17)
   t61 = (v6020 | v6130)
   t62 = (v6144 >> 0x2e)
   t63 = (v6153 >> 0x2d)
   t64 = zext<?>(v6162)
   t65 = concat(0x0, ((v6179 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v6199 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v6203)
   t68 = zext<?>(v6211)
   t69 = concat(0x0, (((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v6238)
   t71 = zext<?>(v6247)
   t72 = concat(0x0, ((v6270 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v6274)
   t74 = zext<?>(v6282)
   t75 = zext<?>(v6290)
   t76 = zext<?>(v6299)
   t77 = zext<?>(v6308)
   t78 = (v6317 & v6137)
   t79 = zext<?>(v6326)
   t80 = (v6327 << 0x2e)
   t81 = (v6319 | v6335)
   t82 = (v6349 * v6342)
   t83 = (v6355 * v6342)
   t84 = (v6357 + v3058)
   t85 = (v6436 + v6351)
   t86 = (v5961 - v6452)
   t87 = (v6467 + v6459)
   t88 = (v6479 + v6487)
   t89 = concat(extract<63:8>(v6491), 0x0)
   t90 = zext<?>(v6521)
   t91 = concat(extract<63:8>(v6522), 0xae)
   t92 = -(v6565)
   t93 = (v6607 - v6600)
   t94 = (v6617 + v6609)
   t95 = (v6629 + v6637)
   t96 = (v6649 * v2917)
   t97 = (v6657 + v6651)
   t98 = (v6682 - v6671)
   t99 = (v6684 + v6692)
  t100 = (v6680 & 0xffffffffffffff00)
  t101 = (v6729 - v6725)
  t102 = (v6744 - v6671)
  t103 = (v6752 + v6692)
  t104 = (v6725 + v6671)
  t105 = (v6804 + v6796)
  t106 = (v6837 - v6830)
  t107 = (v6847 + v6839)
  t108 = (v6863 + v6857)
  t109 = (v6883 & v6879)
  t110 = (v6885 + v6885)
  t111 = (v6879 + v6881)
  t112 = (v6900 - v6892)
  t113 = (v6920 & v6922)
  t114 = (v6908 & v6922)
  t115 = (v6910 & v6922)
  t116 = (v6945 >> 0x27)
  t117 = (v6881 >> 0x26)
  t118 = zext<?>(v6961)
  t119 = concat(0x0, (((~(v6980) & ~(v6984)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6988)
  t121 = zext<?>(v7111)
  t122 = zext<?>(v7120)
  t123 = zext<?>(v7129)
  t124 = (v7130 << 0x27)
  t125 = (v7138 | v6938)
  t126 = concat(extract<63:8>(v6938), 0xae)
  t127 = concat(extract<63:8>(v6938), 0xaf)
  t128 = (v7177 - v7145)
  t129 = (v7187 + v7145)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2050)
  t138 = extract<55:48>(v2050)
  t139 = extract<47:40>(v2050)
  t140 = extract<39:32>(v2050)
  t141 = extract<31:24>(v2050)
  t142 = extract<23:16>(v2050)
  t143 = extract<15:8>(v2050)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v2403)
  t194 = extract<55:48>(v2403)
  t195 = extract<47:40>(v2403)
  t196 = extract<39:32>(v2403)
  t197 = extract<31:24>(v2403)
  t198 = extract<23:16>(v2403)
  t199 = extract<15:8>(v2403)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2885)
  t215 = extract<55:48>(v2885)
  t216 = extract<47:40>(v2885)
  t217 = extract<39:32>(v2885)
  t218 = extract<31:24>(v2885)
  t219 = extract<23:16>(v2885)
  t220 = extract<15:8>(v2885)
  t221 = extract<63:56>(v2917)
  t222 = extract<55:48>(v2917)
  t223 = extract<47:40>(v2917)
  t224 = extract<39:32>(v2917)
  t225 = extract<31:24>(v2917)
  t226 = extract<23:16>(v2917)
  t227 = extract<15:8>(v2917)
  t228 = extract<63:56>(v2938)
  t229 = extract<55:48>(v2938)
  t230 = extract<47:40>(v2938)
  t231 = extract<39:32>(v2938)
  t232 = extract<31:24>(v2938)
  t233 = extract<23:16>(v2938)
  t234 = extract<15:8>(v2938)
  t235 = extract<63:56>(v3045)
  t236 = extract<55:48>(v3045)
  t237 = extract<47:40>(v3045)
  t238 = extract<39:32>(v3045)
  t239 = extract<31:24>(v3045)
  t240 = extract<23:16>(v3045)
  t241 = extract<15:8>(v3045)
  t242 = extract<63:56>(v3075)
  t243 = extract<55:48>(v3075)
  t244 = extract<47:40>(v3075)
  t245 = extract<39:32>(v3075)
  t246 = extract<31:24>(v3075)
  t247 = extract<23:16>(v3075)
  t248 = extract<15:8>(v3075)
  t249 = extract<63:56>(v3088)
  t250 = extract<55:48>(v3088)
  t251 = extract<47:40>(v3088)
  t252 = extract<39:32>(v3088)
  t253 = extract<31:24>(v3088)
  t254 = extract<23:16>(v3088)
  t255 = extract<15:8>(v3088)
  t256 = extract<63:56>(v3114)
  t257 = extract<55:48>(v3114)
  t258 = extract<47:40>(v3114)
  t259 = extract<39:32>(v3114)
  t260 = extract<31:24>(v3114)
  t261 = extract<23:16>(v3114)
  t262 = extract<15:8>(v3114)
  t263 = extract<63:56>(v3101)
  t264 = extract<55:48>(v3101)
  t265 = extract<47:40>(v3101)
  t266 = extract<39:32>(v3101)
  t267 = extract<31:24>(v3101)
  t268 = extract<23:16>(v3101)
  t269 = extract<15:8>(v3101)
  t270 = extract<31:0>(v3071)
  t271 = (v3498 & 0x3fffff)
  t272 = extract<31:0>(v3565)
  t273 = extract<63:56>(v3565)
  t274 = extract<55:48>(v3565)
  t275 = extract<47:40>(v3565)
  t276 = extract<39:32>(v3565)
  t277 = extract<31:24>(v3565)
  t278 = extract<23:16>(v3565)
  t279 = extract<15:8>(v3565)
  t280 = -(v3547)
  t281 = (v3590 + extract<31:0>(v3625))
  t282 = (v3644 & 0x3fffff)
  t283 = -(v3655)
  t284 = extract<31:0>((v3625 + v3565))
  t285 = (v3775 & 0x3fffff)
  t286 = (extract<31:0>(v3792) & extract<31:0>(v3625))
  t287 = (v3794 | extract<31:0>(v3773))
  t288 = extract<31:0>(v3751)
  t289 = (v3881 + v3802)
  t290 = extract<63:56>(v3923)
  t291 = extract<55:48>(v3923)
  t292 = extract<47:40>(v3923)
  t293 = extract<39:32>(v3923)
  t294 = extract<31:24>(v3923)
  t295 = extract<23:16>(v3923)
  t296 = extract<15:8>(v3923)
  t297 = extract<63:56>(v3071)
  t298 = extract<55:48>(v3071)
  t299 = extract<47:40>(v3071)
  t300 = extract<39:32>(v3071)
  t301 = extract<31:24>(v3071)
  t302 = extract<23:16>(v3071)
  t303 = extract<15:8>(v3071)
  t304 = extract<63:56>(v4027)
  t305 = extract<55:48>(v4027)
  t306 = extract<47:40>(v4027)
  t307 = extract<39:32>(v4027)
  t308 = extract<31:24>(v4027)
  t309 = extract<23:16>(v4027)
  t310 = extract<15:8>(v4027)
  t311 = extract<63:56>(v5942)
  t312 = extract<55:48>(v5942)
  t313 = extract<47:40>(v5942)
  t314 = extract<39:32>(v5942)
  t315 = extract<31:24>(v5942)
  t316 = extract<23:16>(v5942)
  t317 = extract<15:8>(v5942)
  t318 = extract<31:0>(v5961)
  t319 = (v5963 & 0x90e8)
  t320 = (v5966 + v5966)
  t321 = extract<31:0>((v5983 + v5961))
  t322 = (v5985 & 0x7fffff)
  t323 = -(v5974)
  t324 = extract<31:0>((v5999 + v5961))
  t325 = (v6007 + 0x4090e8)
  t326 = (v6010 & 0x7fffff)
  t327 = (extract<31:0>(v6036) & 0x36e61d)
  t328 = (v5990 - 0x4090e8)
  t329 = (v6019 - v5990)
  t330 = (extract<31:0>(v6029) + extract<31:0>(v6061))
  t331 = extract<31:0>((v6081 + v6089))
  t332 = (v6091 & 0x7fffff)
  t333 = (v6091 - v6038)
  t334 = (v6104 - extract<31:0>(v6078))
  t335 = (0x7fffff & v6113)
  t336 = (extract<31:0>(v6155) & 0x23471)
  t337 = (v6096 - 0x5b730e)
  t338 = (v6080 & 0x7fffff)
  t339 = (extract<31:0>(v6201) & extract<31:0>(v6061))
  t340 = (v6203 | extract<31:0>(v6185))
  t341 = (v6122 - v6096)
  t342 = (v6038 + extract<31:0>(v6078))
  t343 = -(v6238)
  t344 = (v6247 & 0x7fffff)
  t345 = (extract<31:0>(v6272) & extract<31:0>(v6078))
  t346 = (v6274 | extract<31:0>(v6234))
  t347 = (v6282 + v6162)
  t348 = (v6211 + extract<31:0>(v6146))
  t349 = (v6299 - v6290)
  t350 = (v6308 + 0x11a38)
  t351 = extract<63:56>(v6491)
  t352 = extract<55:48>(v6491)
  t353 = extract<47:40>(v6491)
  t354 = extract<39:32>(v6491)
  t355 = extract<31:24>(v6491)
  t356 = extract<23:16>(v6491)
  t357 = extract<15:8>(v6491)
  t358 = extract<31:0>(v6519)
  t359 = extract<63:56>(v6579)
  t360 = extract<55:48>(v6579)
  t361 = extract<47:40>(v6579)
  t362 = extract<39:32>(v6579)
  t363 = extract<31:24>(v6579)
  t364 = extract<23:16>(v6579)
  t365 = extract<15:8>(v6579)
  t366 = (extract<31:0>(v6954) & 0xe9a9e2)
  t367 = (v6938 - v6931)
  t368 = (extract<31:0>(v6986) | v6961)
  t369 = (v6931 - v6924)
  t370 = extract<63:56>(v7017)
  t371 = extract<55:48>(v7017)
  t372 = extract<47:40>(v7017)
  t373 = extract<39:32>(v7017)
  t374 = extract<31:24>(v7017)
  t375 = extract<23:16>(v7017)
  t376 = extract<15:8>(v7017)
  t377 = extract<63:56>(v6440)
  t378 = extract<55:48>(v6440)
  t379 = extract<47:40>(v6440)
  t380 = extract<39:32>(v6440)
  t381 = extract<31:24>(v6440)
  t382 = extract<23:16>(v6440)
  t383 = extract<15:8>(v6440)
  t384 = extract<63:56>(v7041)
  t385 = extract<55:48>(v7041)
  t386 = extract<47:40>(v7041)
  t387 = extract<39:32>(v7041)
  t388 = extract<31:24>(v7041)
  t389 = extract<23:16>(v7041)
  t390 = extract<15:8>(v7041)
  t391 = extract<63:56>(v7054)
  t392 = extract<55:48>(v7054)
  t393 = extract<47:40>(v7054)
  t394 = extract<39:32>(v7054)
  t395 = extract<31:24>(v7054)
  t396 = extract<23:16>(v7054)
  t397 = extract<15:8>(v7054)
  t398 = extract<63:56>(v6641)
  t399 = extract<55:48>(v6641)
  t400 = extract<47:40>(v6641)
  t401 = extract<39:32>(v6641)
  t402 = extract<31:24>(v6641)
  t403 = extract<23:16>(v6641)
  t404 = extract<15:8>(v6641)
  t405 = extract<63:56>(v6661)
  t406 = extract<55:48>(v6661)
  t407 = extract<47:40>(v6661)
  t408 = extract<39:32>(v6661)
  t409 = extract<31:24>(v6661)
  t410 = extract<23:16>(v6661)
  t411 = extract<15:8>(v6661)
  t412 = extract<63:56>(v6820)
  t413 = extract<55:48>(v6820)
  t414 = extract<47:40>(v6820)
  t415 = extract<39:32>(v6820)
  t416 = extract<31:24>(v6820)
  t417 = extract<23:16>(v6820)
  t418 = extract<15:8>(v6820)
  t419 = extract<63:56>(v6871)
  t420 = extract<55:48>(v6871)
  t421 = extract<47:40>(v6871)
  t422 = extract<39:32>(v6871)
  t423 = extract<31:24>(v6871)
  t424 = extract<23:16>(v6871)
  t425 = extract<15:8>(v6871)
  t426 = (extract<31:0>(v6947) + zext<?>(v6998))
  t427 = (v7111 - v6988)
  t428 = (v7120 + 0x174d4f1)
  t429 = extract<63:56>(v7191)
  t430 = extract<55:48>(v7191)
  t431 = extract<47:40>(v7191)
  t432 = extract<39:32>(v7191)
  t433 = extract<31:24>(v7191)
  t434 = extract<23:16>(v7191)
  t435 = extract<15:8>(v7191)
  t436 = extract<7:0>(v7493)
  t437 = (0x2 * extract<7:0>(v7493))
  t438 = (0x3 * extract<7:0>(v7493))
  t439 = (0x4 * extract<7:0>(v7493))
  t440 = (0x5 * extract<7:0>(v7493))
  t441 = (0x6 * extract<7:0>(v7493))
  t442 = (0x7 * extract<7:0>(v7493))
  t443 = (0x8 * extract<7:0>(v7493))
  t444 = (0x9 * extract<7:0>(v7493))
  t445 = (0xa * extract<7:0>(v7493))
  t446 = (0xb * extract<7:0>(v7493))
  t447 = (0xc * extract<7:0>(v7493))
  t448 = (0xd * extract<7:0>(v7493))
  t449 = (0xe * extract<7:0>(v7493))
  t450 = (0xf * extract<7:0>(v7493))
  t451 = (0x10 * extract<7:0>(v7493))
  t452 = (0x11 * extract<7:0>(v7493))
  t453 = (0x12 * extract<7:0>(v7493))
  t454 = (0x13 * extract<7:0>(v7493))
  t455 = (0x14 * extract<7:0>(v7493))
  t456 = (0x15 * extract<7:0>(v7493))
  t457 = (0x16 * extract<7:0>(v7493))
  t458 = (0x17 * extract<7:0>(v7493))
  t459 = (0x18 * extract<7:0>(v7493))
  t460 = (0x19 * extract<7:0>(v7493))
  t461 = (0x1a * extract<7:0>(v7493))
  t462 = (0x1b * extract<7:0>(v7493))
  t463 = (0x1c * extract<7:0>(v7493))
  t464 = (0x1d * extract<7:0>(v7493))
  t465 = (0x1e * extract<7:0>(v7493))
  t466 = (0x1f * extract<7:0>(v7493))
  t467 = (0x20 * extract<7:0>(v7493))
  t468 = (0x21 * extract<7:0>(v7493))
  t469 = (0x22 * extract<7:0>(v7493))
  t470 = (0x23 * extract<7:0>(v7493))
  t471 = (0x24 * extract<7:0>(v7493))
  t472 = (0x25 * extract<7:0>(v7493))
  t473 = (0x26 * extract<7:0>(v7493))
  t474 = (0x27 * extract<7:0>(v7493))
  t475 = (0x28 * extract<7:0>(v7493))
  t476 = (0x29 * extract<7:0>(v7493))
  t477 = (0x2a * extract<7:0>(v7493))
  t478 = (0x2b * extract<7:0>(v7493))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14233f6dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143dedb: mov rbp, rsp
    rbp = v2770;

    // 0x14143dee5: mov r9, r12
    r9 = v2673;

    // 0x14143dee8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14143def0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14143deff: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14143df2a: mov r11, rdx
    r11 = v2842;

    // 0x14143df41: mov rsi, rax
    rsi = v2794;

    // 0x14143df57: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x14143df7d: imul r8, r10
    r8 = t1;

    // 0x14143df92: imul rsi, r8
    rsi = t2;

    // 0x14143df96: add rsi, qword ptr [r12 + 0x120]
    rsi = t3;

    // 0x14143dfcd: mov rbx, r11
    rbx = v2844;

    // 0x14143dfee: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x14143dff6: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14143e00b: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x14143e013: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2406;

    // 0x14143e01a: mov r8, qword ptr [r9 + 0x100]
    r8 = v2055;

    // 0x14143e028: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x14143e036: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x14143e044: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x14143e084: imul rsi, rdx
    rsi = v3186;

    // 0x14143e0af: mov r8, rdx
    r8 = v3240;

    // 0x14143e0d6: imul rdx, r8
    rdx = v3282;

    // 0x14143e104: add rsi, rdi
    rsi = v3337;

    // 0x14143e10b: mov rdx, r11
    rdx = v3073;

    // 0x14143e112: mov rax, r11
    rax = v3073;

    // 0x14143e124: mov rcx, r10
    rcx = v3101;

    // 0x14143e127: shr rcx, 0x27
    rcx = t4;

    // 0x14143e12f: add rcx, rax
    rcx = v3401;

    // 0x14143e13c: mov rax, r10
    rax = v3101;

    // 0x14143e13f: and rax, rsi
    rax = t5;

    // 0x14143e148: mov rdi, rcx
    rdi = v3418;

    // 0x14143e153: add rcx, rax
    rcx = v3444;

    // 0x14143e15f: lea r9d, [rcx + r12]
    r9 = t6;

    // 0x14143e163: mov r11d, r9d
    r11 = t6;

    // 0x14143e166: sub r9d, eax
    r9 = t6;

    // 0x14143e169: mov rax, r12
    rax = v3071;

    // 0x14143e16c: shr rax, 0x15
    rax = t7;

    // 0x14143e170: mov rsi, rcx
    rsi = v3465;

    // 0x14143e185: and r11d, r15d
    r11 = t8;

    // 0x14143e188: and r9d, r15d
    r9 = t9;

    // 0x14143e18b: mov rbx, r12
    rbx = v3071;

    // 0x14143e18e: shr rbx, 0x16
    rbx = t10;

    // 0x14143e192: mov rax, rcx
    rax = v3465;

    // 0x14143e19f: add eax, ebx
    rax = t11;

    // 0x14143e1ae: seta r10b
    r10 = t12;

    // 0x14143e1bc: add eax, r10d
    rax = t13;

    // 0x14143e1bf: mov r11d, eax
    r11 = t13;

    // 0x14143e1c2: and r11d, r15d
    r11 = t14;

    // 0x14143e1c5: sub eax, esi
    rax = t13;

    // 0x14143e1c7: sub eax, r8d
    rax = t13;

    // 0x14143e1ca: mov r14d, eax
    r14 = t13;

    // 0x14143e1cd: and r14d, r15d
    r14 = t15;

    // 0x14143e1d0: shl rax, 0x16
    rax = t16;

    // 0x14143e1d4: or rax, r9
    rax = t17;

    // 0x14143e1da: mov r9, rcx
    r9 = v3465;

    // 0x14143e1e4: mov rdi, r12
    rdi = v3071;

    // 0x14143e1e7: shr rdi, 0x2b
    rdi = t18;

    // 0x14143e1f1: mov rdi, r12
    rdi = v3071;

    // 0x14143e1f4: shr rdi, 0x2c
    rdi = t19;

    // 0x14143e1fd: seta dl
    rdx = t20;

    // 0x14143e200: lea r13d, [r10 + rbx]
    r13 = t21;

    // 0x14143e20e: sete r15b
    r15 = t22;

    // 0x14143e212: and r15d, r10d
    r15 = t23;

    // 0x14143e215: or r15d, edx
    r15 = t24;

    // 0x14143e23b: add r9d, edi
    r9 = t25;

    // 0x14143e23e: add r9d, r15d
    r9 = t26;

    // 0x14143e241: sub r9d, r10d
    r9 = t26;

    // 0x14143e24e: and rcx, rax
    rcx = t27;

    // 0x14143e251: shl r9, 0x2c
    r9 = t28;

    // 0x14143e255: or rcx, r9
    rcx = t29;

    // 0x14143e258: mov rdx, rcx
    rdx = v3923;

    // 0x14143e26c: mov r13, qword ptr [rbp - 0x58]
    r13 = v2809;

    // 0x14143e273: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2796;

    // 0x14143e27a: sub rcx, r12
    rcx = t30;

    // 0x14143e27d: add rcx, rax
    rcx = t31;

    // 0x14143e280: mov rax, rdx
    rax = v3930;

    // 0x14143e283: sub rax, r12
    rax = t32;

    // 0x14143e28a: imul rax, qword ptr [rbp - 0x10]
    rax = v3974;

    // 0x14143e28f: sub rcx, rax
    rcx = t33;

    // 0x14143e29c: add r8, rcx
    r8 = t34;

    // 0x14143e29f: add rax, r12
    rax = t35;

    // 0x14143e2a7: add r8, rax
    r8 = v4015;

    // 0x14143e2b4: mov r10, qword ptr [rbp - 0x38]
    r10 = v3073;

    // 0x14143e2b8: mov rdi, r10
    rdi = v4037;

    // 0x14143e2bb: xor rdi, rax
    rdi = v4035;

    // 0x14143e2c2: mov rcx, rdi
    rcx = v4048;

    // 0x14143e2c9: mov rdx, rdi
    rdx = v4048;

    // 0x14143e2dd: mov r9, r10
    r9 = v4037;

    // 0x14143e2e0: mov r15, r10
    r15 = v4037;

    // 0x14143e2e3: xor r9, rsi
    r9 = v4077;

    // 0x14143e2ea: mov rcx, r9
    rcx = v4090;

    // 0x14143e2f1: mov r10, r9
    r10 = v4090;

    // 0x14143e313: mov rdi, r15
    rdi = v4081;

    // 0x14143e316: xor rdi, rsi
    rdi = v4141;

    // 0x14143e31d: mov rcx, rdi
    rcx = v4152;

    // 0x14143e324: mov rax, rdi
    rax = v4152;

    // 0x14143e342: mov rdi, r15
    rdi = v4081;

    // 0x14143e345: xor rdi, rsi
    rdi = v4199;

    // 0x14143e34c: mov rcx, rdi
    rcx = v4210;

    // 0x14143e353: mov r9, rdi
    r9 = v4210;

    // 0x14143e3ab: mov r9, r15
    r9 = v4081;

    // 0x14143e3ae: xor r9, rsi
    r9 = v4319;

    // 0x14143e3b5: mov rcx, r9
    rcx = v4330;

    // 0x14143e3bc: mov r10, r9
    r10 = v4330;

    // 0x14143e3e2: mov r11, rdx
    r11 = v4394;

    // 0x14143e3ef: mov r10, qword ptr [rbp - 0x20]
    r10 = v3058;

    // 0x14143e3f3: mov rsi, r10
    rsi = v4400;

    // 0x14143e3fd: mov rcx, rsi
    rcx = v4411;

    // 0x14143e404: mov r9, rsi
    r9 = v4411;

    // 0x14143e40b: shr r9, cl
    r9 = v4426;

    // 0x14143e411: mov r14, r11
    r14 = v4440;

    // 0x14143e429: mov rdi, r10
    rdi = v4400;

    // 0x14143e42c: mov r11, r10
    r11 = v4400;

    // 0x14143e436: mov rcx, rdi
    rcx = v4484;

    // 0x14143e43d: mov rdx, rdi
    rdx = v4484;

    // 0x14143e46f: mov rcx, r10
    rcx = v4549;

    // 0x14143e476: mov r9, r10
    r9 = v4549;

    // 0x14143e494: mov r10, r11
    r10 = v4475;

    // 0x14143e497: mov rbx, r11
    rbx = v4475;

    // 0x14143e4a1: mov rcx, r10
    rcx = v4609;

    // 0x14143e4a8: mov r11, r10
    r11 = v4609;

    // 0x14143e4eb: mov r12, r13
    r12 = v3945;

    // 0x14143e4ee: mov r10, qword ptr [rbp - 0x30]
    r10 = v3155;

    // 0x14143e503: sub rdi, rax
    rdi = v4722;

    // 0x14143e506: imul rdi, r9
    rdi = v4724;

    // 0x14143e518: mov r10, rcx
    r10 = v4747;

    // 0x14143e529: mov r9, rbx
    r9 = v4600;

    // 0x14143e533: mov rcx, r9
    rcx = v4778;

    // 0x14143e53a: mov r11, r9
    r11 = v4778;

    // 0x14143e555: add rdi, rax
    rdi = v4732;

    // 0x14143e558: mov rcx, r11
    rcx = v4818;

    // 0x14143e575: mov rsi, r15
    rsi = v4081;

    // 0x14143e578: xor rsi, rdx
    rsi = v4864;

    // 0x14143e57f: mov rcx, rsi
    rcx = v4875;

    // 0x14143e586: mov r9, rsi
    r9 = v4875;

    // 0x14143e594: add rbx, rdi
    rbx = v4836;

    // 0x14143e5a8: mov rdi, r15
    rdi = v4081;

    // 0x14143e5ab: xor rdi, rsi
    rdi = v4927;

    // 0x14143e5b2: mov rcx, rdi
    rcx = v4938;

    // 0x14143e5b9: mov rdx, rdi
    rdx = v4938;

    // 0x14143e5d7: mov rdi, r15
    rdi = v4081;

    // 0x14143e5da: mov r14, r15
    r14 = v4081;

    // 0x14143e5dd: xor rdi, rsi
    rdi = v4985;

    // 0x14143e5e4: mov rcx, rdi
    rcx = v4998;

    // 0x14143e5eb: mov r11, rdi
    r11 = v4998;

    // 0x14143e602: mov r13, rcx
    r13 = v5029;

    // 0x14143e62d: mov r15, r12
    r15 = v4700;

    // 0x14143e630: mov r10, qword ptr [rbp - 0x10]
    r10 = v3240;

    // 0x14143e64b: imul rdx, rax
    rdx = v5102;

    // 0x14143e64f: mov rcx, r13
    rcx = v5036;

    // 0x14143e663: mov r11, r14
    r11 = v4989;

    // 0x14143e666: mov r13, r14
    r13 = v4989;

    // 0x14143e669: xor r11, rsi
    r11 = v5138;

    // 0x14143e670: mov rcx, r11
    rcx = v5151;

    // 0x14143e677: mov r14, r11
    r14 = v5151;

    // 0x14143e68b: mov r12, qword ptr [rbp - 0x28]
    r12 = v3349;

    // 0x14143e6c3: mov r10, rsi
    r10 = v5246;

    // 0x14143e6d0: mov r8, r13
    r8 = v5142;

    // 0x14143e6d3: xor r8, rsi
    r8 = v5255;

    // 0x14143e6da: mov rcx, r8
    rcx = v5266;

    // 0x14143e6e1: mov rdi, r8
    rdi = v5266;

    // 0x14143e6f5: mov r12, rbx
    r12 = v4908;

    // 0x14143e70c: mov rax, qword ptr [rbp - 0x20]
    rax = v3058;

    // 0x14143e710: mov r9, rax
    r9 = v5344;

    // 0x14143e71a: mov rcx, r9
    rcx = v5355;

    // 0x14143e721: mov r13, r9
    r13 = v5355;

    // 0x14143e749: mov r9, rax
    r9 = v5344;

    // 0x14143e753: mov rcx, r9
    rcx = v5416;

    // 0x14143e75a: mov rdi, r9
    rdi = v5416;

    // 0x14143e778: mov r9, rax
    r9 = v5344;

    // 0x14143e782: mov rcx, r9
    rcx = v5474;

    // 0x14143e789: mov r11, r9
    r11 = v5474;

    // 0x14143e7c4: mov r8, rax
    r8 = v5344;

    // 0x14143e7ce: mov rcx, r8
    rcx = v5557;

    // 0x14143e7d5: mov r9, r8
    r9 = v5557;

    // 0x14143e7f6: mov r11, r10
    r11 = v5253;

    // 0x14143e801: mov r10, qword ptr [rbp - 0x18]
    r10 = v2844;

    // 0x14143e80b: lea rdi, [rdx + rsi]
    rdi = v5123;

    // 0x14143e812: mov rdx, r12
    rdx = v5313;

    // 0x14143e82a: mov r15, r8
    r15 = v5663;

    // 0x14143e83b: mov r12, r8
    r12 = v5696;

    // 0x14143e84f: mov rcx, rax
    rcx = v5709;

    // 0x14143e856: mov r14, rax
    r14 = v5709;

    // 0x14143e874: sub r14, rsi
    r14 = v5771;

    // 0x14143e877: sub r14, r9
    r14 = v5779;

    // 0x14143e88b: add rdi, r9
    rdi = v5805;

    // 0x14143e8a3: add rcx, rax
    rcx = v5823;

    // 0x14143e8aa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2885;

    // 0x14143e8ae: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3045;

    // 0x14143e8b5: sub rcx, rdx
    rcx = t36;

    // 0x14143e8b8: mov rax, r11
    rax = v5613;

    // 0x14143e8bb: mov r11, qword ptr [rbp - 0x60]
    r11 = v5110;

    // 0x14143e8bf: or rax, r11
    rax = v5879;

    // 0x14143e8c2: imul rax, rcx
    rax = v5869;

    // 0x14143e8c6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3140;

    // 0x14143e8ca: sub rcx, rdx
    rcx = t37;

    // 0x14143e8cd: sub rcx, rax
    rcx = t38;

    // 0x14143e8d4: add rcx, rax
    rcx = v5888;

    // 0x14143e8d7: add rdx, rcx
    rdx = t39;

    // 0x14143e8da: neg rcx
    rcx = t40;

    // 0x14143e8e1: add rcx, rdx
    rcx = v5922;

    // 0x14143e8e8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3071;

    // 0x14143e8ec: mov eax, r13d
    rax = t41;

    // 0x14143e8ef: and eax, 0x90e8
    rax = t42;

    // 0x14143e8f4: add eax, eax
    rax = t43;

    // 0x14143e8fb: lea ebx, [rdx + r13]
    rbx = t44;

    // 0x14143e904: and ebx, ecx
    rbx = t45;

    // 0x14143e906: neg eax
    rax = t46;

    // 0x14143e908: lea r8d, [rax + r13]
    r8 = t47;

    // 0x14143e90c: add r8d, 0x4090e8
    r8 = t48;

    // 0x14143e913: and r8d, ecx
    r8 = t49;

    // 0x14143e916: mov rdi, r13
    rdi = v5961;

    // 0x14143e919: shr rdi, 0x17
    rdi = t50;

    // 0x14143e91d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3565;

    // 0x14143e924: and r10d, 0x36e61d
    r10 = t51;

    // 0x14143e92f: setb sil
    rsi = t52;

    // 0x14143e938: seta dl
    rdx = t53;

    // 0x14143e93b: add edi, esi
    rdi = t54;

    // 0x14143e943: lea ebx, [rdi + r9]
    rbx = t55;

    // 0x14143e947: mov eax, ebx
    rax = t55;

    // 0x14143e949: and eax, ecx
    rax = t56;

    // 0x14143e94b: sub ebx, r10d
    rbx = t57;

    // 0x14143e94e: sub ebx, edx
    rbx = t58;

    // 0x14143e950: and ecx, ebx
    rcx = t59;

    // 0x14143e952: shl rbx, 0x17
    rbx = t60;

    // 0x14143e956: or r8, rbx
    r8 = t61;

    // 0x14143e959: mov r14, r13
    r14 = v5961;

    // 0x14143e95c: shr r14, 0x2e
    r14 = t62;

    // 0x14143e960: mov r15, r13
    r15 = v5961;

    // 0x14143e963: shr r15, 0x2d
    r15 = t63;

    // 0x14143e967: and r15d, 0x23471
    r15 = t64;

    // 0x14143e973: setb bl
    rbx = t65;

    // 0x14143e97f: sete r9b
    r9 = t66;

    // 0x14143e983: and r9d, esi
    r9 = t67;

    // 0x14143e986: or r9d, ebx
    r9 = t68;

    // 0x14143e98d: seta sil
    rsi = t69;

    // 0x14143e991: mov rax, r10
    rax = v6039;

    // 0x14143e994: add eax, edx
    rax = t70;

    // 0x14143e996: neg eax
    rax = t71;

    // 0x14143e998: mov rcx, rax
    rcx = v6248;

    // 0x14143e9a3: sete al
    rax = t72;

    // 0x14143e9a6: and eax, edx
    rax = t73;

    // 0x14143e9a8: or eax, esi
    rax = t74;

    // 0x14143e9aa: add eax, r15d
    rax = t75;

    // 0x14143e9ad: add r9d, r14d
    r9 = t76;

    // 0x14143e9b0: sub r9d, eax
    r9 = t77;

    // 0x14143e9bd: and rax, r8
    rax = t78;

    // 0x14143e9c0: add r9d, 0x11a38
    r9 = t79;

    // 0x14143e9c7: shl r9, 0x2e
    r9 = t80;

    // 0x14143e9cb: or rax, r9
    rax = t81;

    // 0x14143e9d8: imul rdx, rax
    rdx = t82;

    // 0x14143e9e6: imul r9, rax
    r9 = t83;

    // 0x14143e9ea: add r9, qword ptr [rbp - 0x20]
    r9 = t84;

    // 0x14143e9ee: mov rax, qword ptr [rbp - 0x78]
    rax = v4704;

    // 0x14143e9f2: or rax, r11
    rax = v6369;

    // 0x14143e9f5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5738;

    // 0x14143e9f9: or rsi, qword ptr [rbp - 0x10]
    rsi = v5663;

    // 0x14143e9fd: mov rcx, rax
    rcx = v6371;

    // 0x14143ea00: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4440;

    // 0x14143ea04: or rcx, rbx
    rcx = v6387;

    // 0x14143ea07: mov r12, qword ptr [rbp - 0x28]
    r12 = v5253;

    // 0x14143ea0b: or rcx, r12
    rcx = v6391;

    // 0x14143ea0e: or rcx, rsi
    rcx = v6400;

    // 0x14143ea11: mov r11, rsi
    r11 = v6380;

    // 0x14143ea18: mov r15, qword ptr [rbp - 0x30]
    r15 = v4747;

    // 0x14143ea1c: or rcx, r15
    rcx = v6407;

    // 0x14143ea1f: imul r9, rcx
    r9 = v6361;

    // 0x14143ea23: add r9, rdx
    r9 = t85;

    // 0x14143ea30: mov r10, qword ptr [rbp - 0x58]
    r10 = v2809;

    // 0x14143ea37: sub r13, rdx
    r13 = t86;

    // 0x14143ea44: add r8, r13
    r8 = t87;

    // 0x14143ea54: imul r8, rcx
    r8 = v6469;

    // 0x14143ea58: add rsi, r8
    rsi = t88;

    // 0x14143ea5f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5222;

    // 0x14143ea6d: mov sil, byte ptr [rbp - 2]
    rsi = t89;

    // 0x14143ea71: mov edx, esi
    rdx = t90;

    // 0x14143ea73: or dl, byte ptr [rbp - 1]
    rdx = t91;

    // 0x14143ea8b: or rdx, r11
    rdx = v6414;

    // 0x14143ea8e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3073;

    // 0x14143ea92: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3923;

    // 0x14143ea99: sub rsi, rdi
    rsi = t92;

    // 0x14143eaa0: add rsi, rdi
    rsi = v6565;

    // 0x14143eab4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3075;

    // 0x14143eabb: sub rsi, rdx
    rsi = t93;

    // 0x14143eac8: add r8, rsi
    r8 = t94;

    // 0x14143ead8: imul r8, rcx
    r8 = v6619;

    // 0x14143eadc: add r11, r8
    r11 = t95;

    // 0x14143eae9: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t96;

    // 0x14143eaf1: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2938;

    // 0x14143eaf8: imul r13, rcx
    r13 = v6655;

    // 0x14143eafc: add r13, rdx
    r13 = t97;

    // 0x14143eb0c: mov r8, r10
    r8 = v6450;

    // 0x14143eb0f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3088;

    // 0x14143eb16: mov r14, rsi
    r14 = v6680;

    // 0x14143eb19: sub r14, rdx
    r14 = t98;

    // 0x14143eb26: add r14, rdi
    r14 = t99;

    // 0x14143eb29: mov r10, r15
    r10 = v6427;

    // 0x14143eb2c: or r10, rbx
    r10 = v6389;

    // 0x14143eb2f: or rax, r12
    rax = v6371;

    // 0x14143eb32: or rax, r10
    rax = v6711;

    // 0x14143eb35: imul rax, r14
    rax = v6694;

    // 0x14143eb39: and rsi, 0xffffffffffffff00
    rsi = t100;

    // 0x14143eb40: sub rsi, rax
    rsi = t101;

    // 0x14143eb43: add rsi, qword ptr [rbp - 0xe8]
    rsi = v6736;

    // 0x14143eb4a: sub rsi, rdx
    rsi = t102;

    // 0x14143eb4d: add rsi, rdi
    rsi = t103;

    // 0x14143eb55: sub r14, rsi
    r14 = v6694;

    // 0x14143eb5b: add rax, rdx
    rax = t104;

    // 0x14143eb5e: add rax, rsi
    rax = v6788;

    // 0x14143eb6b: add rdi, rax
    rdi = t105;

    // 0x14143eb6e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5738;

    // 0x14143eb76: add rdi, r14
    rdi = v6806;

    // 0x14143eb86: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3101;

    // 0x14143eb8d: sub rdx, rax
    rdx = t106;

    // 0x14143eb9a: add r14, rdx
    r14 = t107;

    // 0x14143eb9d: imul r14, rcx
    r14 = v6849;

    // 0x14143ebae: add rsi, r14
    rsi = t108;

    // 0x14143ebbb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3071;

    // 0x14143ebbf: mov r14, rcx
    r14 = v6881;

    // 0x14143ebc2: and r14, rax
    r14 = t109;

    // 0x14143ebc5: add r14, r14
    r14 = t110;

    // 0x14143ebc8: add rax, rcx
    rax = t111;

    // 0x14143ebcb: mov r15, rax
    r15 = v6900;

    // 0x14143ebce: sub rax, r14
    rax = t112;

    // 0x14143ebd1: mov r12, qword ptr [rbp - 0x100]
    r12 = v2792;

    // 0x14143ebd8: mov rdx, rcx
    rdx = v6881;

    // 0x14143ebe5: and rdx, r8
    rdx = t113;

    // 0x14143ebe8: and r15, r8
    r15 = t114;

    // 0x14143ebeb: and rax, r8
    rax = t115;

    // 0x14143ebee: mov r14, rcx
    r14 = v6881;

    // 0x14143ebf1: shr r14, 0x27
    r14 = t116;

    // 0x14143ebf5: shr rcx, 0x26
    rcx = t117;

    // 0x14143ebf9: and ecx, 0xe9a9e2
    rcx = t118;

    // 0x14143ebff: mov r8, rcx
    r8 = v6962;

    // 0x14143ec07: seta cl
    rcx = t119;

    // 0x14143ec0a: or ecx, r8d
    rcx = t120;

    // 0x14143ec10: mov r8, qword ptr [rbp - 0x40]
    r8 = v5846;

    // 0x14143ec18: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5942;

    // 0x14143ec26: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6491;

    // 0x14143ec32: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6579;

    // 0x14143ec5e: adc r14d, 0
    r14 = t121;

    // 0x14143ec62: sub r14d, ecx
    r14 = t122;

    // 0x14143ec65: add r14d, 0x174d4f1
    r14 = t123;

    // 0x14143ec6c: shl r14, 0x27
    r14 = t124;

    // 0x14143ec70: or r14, rax
    r14 = t125;

    // 0x14143ec73: mov al, byte ptr [rbp - 1]
    rax = t126;

    // 0x14143ec76: or al, byte ptr [rbp - 3]
    rax = t127;

    // 0x14143ec7f: or rax, rbx
    rax = v7163;

    // 0x14143ec82: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3114;

    // 0x14143ec89: sub rcx, r14
    rcx = t128;

    // 0x14143ec8c: imul rcx, rax
    rcx = v7179;

    // 0x14143ec90: add rcx, r14
    rcx = t129;

    // 0x14143ecbb: sub rcx, rax
    rcx = v7224;

    // 0x14143ecbe: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4704;

    // 0x14143ecc2: imul rcx, rsi
    rcx = v7226;

    // 0x14143ecc6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4818;

    // 0x14143eccd: sub rdx, rax
    rdx = v7240;

    // 0x14143ecd3: mov rdi, rdx
    rdi = v7250;

    // 0x14143ece8: add rax, qword ptr [rbp - 0x80]
    rax = v3032;

    // 0x14143ecfc: add rcx, rdx
    rcx = v7292;

    // 0x14143ed07: or r10, rsi
    r10 = v7234;

    // 0x14143ed14: imul rax, r10
    rax = v7326;

    // 0x14143ed29: imul rdx, r10
    rdx = v7334;

    // 0x14143ed3a: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7348;

    // 0x14143ed3f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6380;

    // 0x14143ed43: or rdi, qword ptr [rbp - 0x28]
    rdi = v5253;

    // 0x14143ed4a: mov rsi, rdx
    rsi = v7369;

    // 0x14143ed68: add rax, rdx
    rax = v7401;

    // 0x14143ed82: pop rbp
    rbp = v2057;

    // 0x140435995: mov rsp, r12
    rsp = v6918;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7017;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6440;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7041;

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
    rax = v7054;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6641;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6661;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6820;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6871;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7191;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404359a5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t130;
    *(uint8_t*)0x7fff001fee4e = t131;
    *(uint8_t*)0x7fff001fee4d = t132;
    *(uint8_t*)0x7fff001fee4c = t133;
    *(uint8_t*)0x7fff001fee4b = t134;
    *(uint8_t*)0x7fff001fee4a = t135;
    *(uint8_t*)0x7fff001fee49 = t136;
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
    *(uint8_t*)0x7fff001fee77 = t137;
    *(uint8_t*)0x7fff001fee76 = t138;
    *(uint8_t*)0x7fff001fee75 = t139;
    *(uint8_t*)0x7fff001fee74 = t140;
    *(uint8_t*)0x7fff001fee73 = t141;
    *(uint8_t*)0x7fff001fee72 = t142;
    *(uint8_t*)0x7fff001fee71 = t143;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t144;
    *(uint8_t*)0x7fff001fee96 = t145;
    *(uint8_t*)0x7fff001fee95 = t146;
    *(uint8_t*)0x7fff001fee94 = t147;
    *(uint8_t*)0x7fff001fee93 = t148;
    *(uint8_t*)0x7fff001fee92 = t149;
    *(uint8_t*)0x7fff001fee91 = t150;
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
    *(uint8_t*)0x7fff001feecf = t151;
    *(uint8_t*)0x7fff001feece = t152;
    *(uint8_t*)0x7fff001feecd = t153;
    *(uint8_t*)0x7fff001feecc = t154;
    *(uint8_t*)0x7fff001feecb = t155;
    *(uint8_t*)0x7fff001feeca = t156;
    *(uint8_t*)0x7fff001feec9 = t157;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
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
    *(uint8_t*)0x7fff001fef2f = t165;
    *(uint8_t*)0x7fff001fef2e = t166;
    *(uint8_t*)0x7fff001fef2d = t167;
    *(uint8_t*)0x7fff001fef2c = t168;
    *(uint8_t*)0x7fff001fef2b = t169;
    *(uint8_t*)0x7fff001fef2a = t170;
    *(uint8_t*)0x7fff001fef29 = t171;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t172;
    *(uint8_t*)0x7fff001fef3e = t173;
    *(uint8_t*)0x7fff001fef3d = t174;
    *(uint8_t*)0x7fff001fef3c = t175;
    *(uint8_t*)0x7fff001fef3b = t176;
    *(uint8_t*)0x7fff001fef3a = t177;
    *(uint8_t*)0x7fff001fef39 = t178;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t179;
    *(uint8_t*)0x7fff001fef46 = t180;
    *(uint8_t*)0x7fff001fef45 = t181;
    *(uint8_t*)0x7fff001fef44 = t182;
    *(uint8_t*)0x7fff001fef43 = t183;
    *(uint8_t*)0x7fff001fef42 = t184;
    *(uint8_t*)0x7fff001fef41 = t185;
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
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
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
    *(uint8_t*)0x7fff001fef97 = t193;
    *(uint8_t*)0x7fff001fef96 = t194;
    *(uint8_t*)0x7fff001fef95 = t195;
    *(uint8_t*)0x7fff001fef94 = t196;
    *(uint8_t*)0x7fff001fef93 = t197;
    *(uint8_t*)0x7fff001fef92 = t198;
    *(uint8_t*)0x7fff001fef91 = t199;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t200;
    *(uint8_t*)0x7fff001fef9e = t201;
    *(uint8_t*)0x7fff001fef9d = t202;
    *(uint8_t*)0x7fff001fef9c = t203;
    *(uint8_t*)0x7fff001fef9b = t204;
    *(uint8_t*)0x7fff001fef9a = t205;
    *(uint8_t*)0x7fff001fef99 = t206;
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
    *(uint8_t*)0x7fff001fefb7 = t207;
    *(uint8_t*)0x7fff001fefb6 = t208;
    *(uint8_t*)0x7fff001fefb5 = t209;
    *(uint8_t*)0x7fff001fefb4 = t210;
    *(uint8_t*)0x7fff001fefb3 = t211;
    *(uint8_t*)0x7fff001fefb2 = t212;
    *(uint8_t*)0x7fff001fefb1 = t213;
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

    // 0x140489083: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14233f6ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14233f6fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143deda: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143def8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x14143df11: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea38d80421e8feab;

    // 0x14143df14: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14143df24: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea38d80421e8feac;

    // 0x14143df5f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t214;
    *(uint8_t*)0x7fff001fedee = t215;
    *(uint8_t*)0x7fff001feded = t216;
    *(uint8_t*)0x7fff001fedec = t217;
    *(uint8_t*)0x7fff001fedeb = t218;
    *(uint8_t*)0x7fff001fedea = t219;
    *(uint8_t*)0x7fff001fede9 = t220;
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x14143df81: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t221;
    *(uint8_t*)0x7fff001fed3e = t222;
    *(uint8_t*)0x7fff001fed3d = t223;
    *(uint8_t*)0x7fff001fed3c = t224;
    *(uint8_t*)0x7fff001fed3b = t225;
    *(uint8_t*)0x7fff001fed3a = t226;
    *(uint8_t*)0x7fff001fed39 = t227;
    *(uint64_t*)0x7fff001fed38 = v2917;

    // 0x14143df9e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t228;
    *(uint8_t*)0x7fff001fed46 = t229;
    *(uint8_t*)0x7fff001fed45 = t230;
    *(uint8_t*)0x7fff001fed44 = t231;
    *(uint8_t*)0x7fff001fed43 = t232;
    *(uint8_t*)0x7fff001fed42 = t233;
    *(uint8_t*)0x7fff001fed41 = t234;
    *(uint64_t*)0x7fff001fed40 = v2938;

    // 0x14143dfd0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x14143dfeb: cmp r15, r8
    *(bytes<0>*)<sym> = 0x411c9639246c82bc;

    // 0x14143dff2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x55;
    *(uint8_t*)0x7fff001fedb6 = 0x90;
    *(uint8_t*)0x7fff001fedb5 = 0xa0;
    *(uint8_t*)0x7fff001fedb4 = 0x66;
    *(uint8_t*)0x7fff001fedb3 = 0xf1;
    *(uint8_t*)0x7fff001fedb2 = 0xcd;
    *(uint8_t*)0x7fff001fedb1 = 0xca;
    *(uint64_t*)0x7fff001fedb0 = v3032;

    // 0x14143dffb: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t235;
    *(uint8_t*)0x7fff001fed6e = t236;
    *(uint8_t*)0x7fff001fed6d = t237;
    *(uint8_t*)0x7fff001fed6c = t238;
    *(uint8_t*)0x7fff001fed6b = t239;
    *(uint8_t*)0x7fff001fed6a = t240;
    *(uint8_t*)0x7fff001fed69 = t241;
    *(uint64_t*)0x7fff001fed68 = v3045;

    // 0x14143e007: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3058;

    // 0x14143e021: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t242;
    *(uint8_t*)0x7fff001fed5e = t243;
    *(uint8_t*)0x7fff001fed5d = t244;
    *(uint8_t*)0x7fff001fed5c = t245;
    *(uint8_t*)0x7fff001fed5b = t246;
    *(uint8_t*)0x7fff001fed5a = t247;
    *(uint8_t*)0x7fff001fed59 = t248;
    *(uint64_t*)0x7fff001fed58 = v3075;

    // 0x14143e02f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t249;
    *(uint8_t*)0x7fff001fed56 = t250;
    *(uint8_t*)0x7fff001fed55 = t251;
    *(uint8_t*)0x7fff001fed54 = t252;
    *(uint8_t*)0x7fff001fed53 = t253;
    *(uint8_t*)0x7fff001fed52 = t254;
    *(uint8_t*)0x7fff001fed51 = t255;
    *(uint64_t*)0x7fff001fed50 = v3088;

    // 0x14143e03d: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14143e04b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t256;
    *(uint8_t*)0x7fff001fed2e = t257;
    *(uint8_t*)0x7fff001fed2d = t258;
    *(uint8_t*)0x7fff001fed2c = t259;
    *(uint8_t*)0x7fff001fed2b = t260;
    *(uint8_t*)0x7fff001fed2a = t261;
    *(uint8_t*)0x7fff001fed29 = t262;
    *(uint64_t*)0x7fff001fed28 = v3114;

    // 0x14143e056: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3127;

    // 0x14143e061: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3140;

    // 0x14143e06d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3155;

    // 0x14143e092: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa6faacde6074e1d;

    // 0x14143e095: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14143e0a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa6faacde6074e1e;

    // 0x14143e0a8: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xc5;
    *(uint8_t*)0x7fff001fedde = 0xea;
    *(uint8_t*)0x7fff001feddd = 0x63;
    *(uint8_t*)0x7fff001feddc = 0xd;
    *(uint8_t*)0x7fff001feddb = 0xd1;
    *(uint8_t*)0x7fff001fedda = 0x50;
    *(uint8_t*)0x7fff001fedd9 = 0xaf;
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x14143e0b2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3240;

    // 0x14143e107: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x14143e10e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3073;

    // 0x14143e119: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t263;
    *(uint8_t*)0x7fff001fed66 = t264;
    *(uint8_t*)0x7fff001fed65 = t265;
    *(uint8_t*)0x7fff001fed64 = t266;
    *(uint8_t*)0x7fff001fed63 = t267;
    *(uint8_t*)0x7fff001fed62 = t268;
    *(uint8_t*)0x7fff001fed61 = t269;
    *(uint64_t*)0x7fff001fed60 = v3101;

    // 0x14143e15f: lea r9d, [rcx + r12]
    *(bytes<0>*)<sym> = t270;

    // 0x14143e185: and r11d, r15d
    *(bytes<0>*)<sym> = t271;

    // 0x14143e188: and r9d, r15d
    *(bytes<0>*)<sym> = t271;

    // 0x14143e19f: add eax, ebx
    *(bytes<0>*)<sym> = t272;

    // 0x14143e1a1: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t273;
    *(uint8_t*)0x7fff001fed86 = t274;
    *(uint8_t*)0x7fff001fed85 = t275;
    *(uint8_t*)0x7fff001fed84 = t276;
    *(uint8_t*)0x7fff001fed83 = t277;
    *(uint8_t*)0x7fff001fed82 = t278;
    *(uint8_t*)0x7fff001fed81 = t279;
    *(uint64_t*)0x7fff001fed80 = v3565;

    // 0x14143e1ab: cmp r8d, r11d
    *(bytes<0>*)<sym> = t280;

    // 0x14143e1b5: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143e1bc: add eax, r10d
    *(bytes<0>*)<sym> = t281;

    // 0x14143e1c2: and r11d, r15d
    *(bytes<0>*)<sym> = t282;

    // 0x14143e1cd: and r14d, r15d
    *(bytes<0>*)<sym> = t282;

    // 0x14143e1fa: cmp r13d, r11d
    *(bytes<0>*)<sym> = t283;

    // 0x14143e200: lea r13d, [r10 + rbx]
    *(bytes<0>*)<sym> = t284;

    // 0x14143e207: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t285;

    // 0x14143e212: and r15d, r10d
    *(bytes<0>*)<sym> = t286;

    // 0x14143e215: or r15d, edx
    *(bytes<0>*)<sym> = t287;

    // 0x14143e21a: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143e228: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143e23b: add r9d, edi
    *(bytes<0>*)<sym> = t288;

    // 0x14143e23e: add r9d, r15d
    *(bytes<0>*)<sym> = t289;

    // 0x14143e25b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t290;
    *(uint8_t*)0x7fff001fed7e = t291;
    *(uint8_t*)0x7fff001fed7d = t292;
    *(uint8_t*)0x7fff001fed7c = t293;
    *(uint8_t*)0x7fff001fed7b = t294;
    *(uint8_t*)0x7fff001fed7a = t295;
    *(uint8_t*)0x7fff001fed79 = t296;
    *(uint64_t*)0x7fff001fed78 = v3923;

    // 0x14143e286: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t297;
    *(uint8_t*)0x7fff001fedc6 = t298;
    *(uint8_t*)0x7fff001fedc5 = t299;
    *(uint8_t*)0x7fff001fedc4 = t300;
    *(uint8_t*)0x7fff001fedc3 = t301;
    *(uint8_t*)0x7fff001fedc2 = t302;
    *(uint8_t*)0x7fff001fedc1 = t303;
    *(uint64_t*)0x7fff001fedc0 = v3071;

    // 0x14143e384: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x2f;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0x7c;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x44;
    *(uint8_t*)0x7fff001fed72 = 0x50;
    *(uint8_t*)0x7fff001fed71 = 0x25;
    *(uint64_t*)0x7fff001fed70 = v4275;

    // 0x14143e3dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x58e284bb56a751f0;

    // 0x14143e414: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4440;

    // 0x14143e4e4: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xae;

    // 0x14143e4f5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4704;

    // 0x14143e51b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4747;

    // 0x14143e54e: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xf0;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0xb0;
    *(uint8_t*)0x7fff001fed8c = 0xdf;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0x42;
    *(uint8_t*)0x7fff001fed89 = 0x97;
    *(uint64_t*)0x7fff001fed88 = v4818;

    // 0x14143e605: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x98;
    *(uint8_t*)0x7fff001fed96 = 0x95;
    *(uint8_t*)0x7fff001fed95 = 0xbe;
    *(uint8_t*)0x7fff001fed94 = 0xc;
    *(uint8_t*)0x7fff001fed93 = 0x54;
    *(uint8_t*)0x7fff001fed92 = 0xc0;
    *(uint8_t*)0x7fff001fed91 = 0x86;
    *(uint64_t*)0x7fff001fed90 = v5029;

    // 0x14143e623: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x83;
    *(uint8_t*)0x7fff001fed9e = 0x3d;
    *(uint8_t*)0x7fff001fed9d = 0xbd;
    *(uint8_t*)0x7fff001fed9c = 0x41;
    *(uint8_t*)0x7fff001fed9b = 0xdc;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x7d;
    *(uint64_t*)0x7fff001fed98 = v5069;

    // 0x14143e647: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5110;

    // 0x14143e68f: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff00f = t304;
    *(uint8_t*)0x7fff001ff00e = t305;
    *(uint8_t*)0x7fff001ff00d = t306;
    *(uint8_t*)0x7fff001ff00c = t307;
    *(uint8_t*)0x7fff001ff00b = t308;
    *(uint8_t*)0x7fff001ff00a = t309;
    *(uint8_t*)0x7fff001ff009 = t310;
    *(uint64_t*)0x7fff001ff008 = v4027;

    // 0x14143e6ad: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe7;
    *(uint8_t*)0x7fff001feda6 = 0x9b;
    *(uint8_t*)0x7fff001feda5 = 0x38;
    *(uint8_t*)0x7fff001feda4 = 0x5c;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0xd6;
    *(uint8_t*)0x7fff001feda1 = 0xc4;
    *(uint64_t*)0x7fff001feda0 = v5222;

    // 0x14143e6fe: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5123;

    // 0x14143e7f9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5253;

    // 0x14143e82d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5663;

    // 0x14143e89b: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5738;

    // 0x14143e8a6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xa4;
    *(uint8_t*)0x7fff001fedf6 = 0xb9;
    *(uint8_t*)0x7fff001fedf5 = 0x19;
    *(uint8_t*)0x7fff001fedf4 = 0x75;
    *(uint8_t*)0x7fff001fedf3 = 0xb7;
    *(uint8_t*)0x7fff001fedf2 = 0x8e;
    *(uint8_t*)0x7fff001fedf1 = 0x23;
    *(uint64_t*)0x7fff001fedf0 = v5846;

    // 0x14143e8e4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t311;
    *(uint8_t*)0x7fff001fede6 = t312;
    *(uint8_t*)0x7fff001fede5 = t313;
    *(uint8_t*)0x7fff001fede4 = t314;
    *(uint8_t*)0x7fff001fede3 = t315;
    *(uint8_t*)0x7fff001fede2 = t316;
    *(uint8_t*)0x7fff001fede1 = t317;
    *(uint64_t*)0x7fff001fede0 = v5942;

    // 0x14143e8ec: mov eax, r13d
    *(bytes<0>*)<sym> = t318;

    // 0x14143e8ef: and eax, 0x90e8
    *(bytes<0>*)<sym> = t319;

    // 0x14143e8f4: add eax, eax
    *(bytes<0>*)<sym> = t320;

    // 0x14143e8fb: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t321;

    // 0x14143e904: and ebx, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x14143e906: neg eax
    *(bytes<0>*)<sym> = t323;

    // 0x14143e908: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t324;

    // 0x14143e90c: add r8d, 0x4090e8
    *(bytes<0>*)<sym> = t325;

    // 0x14143e913: and r8d, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x14143e924: and r10d, 0x36e61d
    *(bytes<0>*)<sym> = t327;

    // 0x14143e92d: cmp ebx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x14143e935: cmp r8d, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x14143e93b: add edi, esi
    *(bytes<0>*)<sym> = t330;

    // 0x14143e943: lea ebx, [rdi + r9]
    *(bytes<0>*)<sym> = t331;

    // 0x14143e949: and eax, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x14143e94b: sub ebx, r10d
    *(bytes<0>*)<sym> = t333;

    // 0x14143e94e: sub ebx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x14143e950: and ecx, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x14143e967: and r15d, 0x23471
    *(bytes<0>*)<sym> = t336;

    // 0x14143e970: cmp eax, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x14143e979: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t338;

    // 0x14143e983: and r9d, esi
    *(bytes<0>*)<sym> = t339;

    // 0x14143e986: or r9d, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x14143e98b: cmp ecx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x14143e994: add eax, edx
    *(bytes<0>*)<sym> = t342;

    // 0x14143e996: neg eax
    *(bytes<0>*)<sym> = t343;

    // 0x14143e99d: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t344;

    // 0x14143e9a6: and eax, edx
    *(bytes<0>*)<sym> = t345;

    // 0x14143e9a8: or eax, esi
    *(bytes<0>*)<sym> = t346;

    // 0x14143e9aa: add eax, r15d
    *(bytes<0>*)<sym> = t347;

    // 0x14143e9ad: add r9d, r14d
    *(bytes<0>*)<sym> = t348;

    // 0x14143e9b0: sub r9d, eax
    *(bytes<0>*)<sym> = t349;

    // 0x14143e9c0: add r9d, 0x11a38
    *(bytes<0>*)<sym> = t350;

    // 0x14143ea14: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6380;

    // 0x14143ea5b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
    *(uint64_t*)0x7fff001fede8 = v6491;

    // 0x14143ea71: mov edx, esi
    *(bytes<0>*)<sym> = t358;

    // 0x14143eaa3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t359;
    *(uint8_t*)0x7fff001fedfe = t360;
    *(uint8_t*)0x7fff001fedfd = t361;
    *(uint8_t*)0x7fff001fedfc = t362;
    *(uint8_t*)0x7fff001fedfb = t363;
    *(uint8_t*)0x7fff001fedfa = t364;
    *(uint8_t*)0x7fff001fedf9 = t365;
    *(uint64_t*)0x7fff001fedf8 = v6579;

    // 0x14143ebf9: and ecx, 0xe9a9e2
    *(bytes<0>*)<sym> = t366;

    // 0x14143ec04: cmp rax, r15
    *(bytes<0>*)<sym> = t367;

    // 0x14143ec0a: or ecx, r8d
    *(bytes<0>*)<sym> = t368;

    // 0x14143ec0d: cmp r15, rdx
    *(bytes<0>*)<sym> = t369;

    // 0x14143ec14: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0xb9;
    *(uint8_t*)0x7fff001fee45 = 0x19;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0xb7;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x23;
    *(uint64_t*)0x7fff001fee40 = v7004;

    // 0x14143ec1c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v7017;

    // 0x14143ec21: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t377;
    *(uint8_t*)0x7fff001fee8e = t378;
    *(uint8_t*)0x7fff001fee8d = t379;
    *(uint8_t*)0x7fff001fee8c = t380;
    *(uint8_t*)0x7fff001fee8b = t381;
    *(uint8_t*)0x7fff001fee8a = t382;
    *(uint8_t*)0x7fff001fee89 = t383;
    *(uint64_t*)0x7fff001fee88 = v6440;

    // 0x14143ec2a: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t384;
    *(uint8_t*)0x7fff001feece = t385;
    *(uint8_t*)0x7fff001feecd = t386;
    *(uint8_t*)0x7fff001feecc = t387;
    *(uint8_t*)0x7fff001feecb = t388;
    *(uint8_t*)0x7fff001feeca = t389;
    *(uint8_t*)0x7fff001feec9 = t390;
    *(uint64_t*)0x7fff001feec8 = v7041;

    // 0x14143ec36: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t391;
    *(uint8_t*)0x7fff001fef36 = t392;
    *(uint8_t*)0x7fff001fef35 = t393;
    *(uint8_t*)0x7fff001fef34 = t394;
    *(uint8_t*)0x7fff001fef33 = t395;
    *(uint8_t*)0x7fff001fef32 = t396;
    *(uint8_t*)0x7fff001fef31 = t397;
    *(uint64_t*)0x7fff001fef30 = v7054;

    // 0x14143ec3e: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t398;
    *(uint8_t*)0x7fff001fef46 = t399;
    *(uint8_t*)0x7fff001fef45 = t400;
    *(uint8_t*)0x7fff001fef44 = t401;
    *(uint8_t*)0x7fff001fef43 = t402;
    *(uint8_t*)0x7fff001fef42 = t403;
    *(uint8_t*)0x7fff001fef41 = t404;
    *(uint64_t*)0x7fff001fef40 = v6641;

    // 0x14143ec46: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
    *(uint64_t*)0x7fff001fef60 = v6661;

    // 0x14143ec4e: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v6820;

    // 0x14143ec56: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t419;
    *(uint8_t*)0x7fff001fef9e = t420;
    *(uint8_t*)0x7fff001fef9d = t421;
    *(uint8_t*)0x7fff001fef9c = t422;
    *(uint8_t*)0x7fff001fef9b = t423;
    *(uint8_t*)0x7fff001fef9a = t424;
    *(uint8_t*)0x7fff001fef99 = t425;
    *(uint64_t*)0x7fff001fef98 = v6871;

    // 0x14143ec5e: adc r14d, 0
    *(bytes<0>*)<sym> = t426;

    // 0x14143ec62: sub r14d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x14143ec65: add r14d, 0x174d4f1
    *(bytes<0>*)<sym> = t428;

    // 0x14143ec93: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
    *(uint64_t*)0x7fff001fefb0 = v7191;

    // 0x14143ecff: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x89;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x9e;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0xde;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0xc8;
    *(uint64_t*)0x7fff001fefd8 = v7300;

    // 0x140435998: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x14043599d;

    // 0x1404359a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1404359a9;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;
```
