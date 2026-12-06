# Devirtualized pseudocode — chain bdll_1803fb4ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fb4ba` |
| seed | `0x1dffeddf247cd69d` |
| insns_emulated | `4000` |
| expected_insns | `3199` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18133e2b7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3615 |
| raw mem_writes | 2882 |
| stmts after lifting | 6496 |
| constant-only writes before fold | 4242 |
| constant-only writes after fold  | 4242 |
| byte-stores coalesced | 306 |
| stmts killed by DCE | 3227 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x74d98692767ee661
   rcx = 0x8
   rdx = 0x45ef5603b43559f2
   r12 = 0xbc88888969998e49
   r13 = 0x0
   rsp = 0x7fff001fead0
   rip = 0x18133e2ba
```

## CSE common sub-expressions

```
    t1 = (v2878 * v2247)
    t2 = (v2905 & v2903)
    t3 = -(v2914)
    t4 = (v2916 & v2903)
    t5 = (v2931 - v2792)
    t6 = (v2792 >> 0x29)
    t7 = (v2948 >> 0x29)
    t8 = zext<?>(v2976)
    t9 = zext<?>(v2985)
   t10 = (v2933 & v2903)
   t11 = zext<?>(v3009)
   t12 = (v3010 << 0x29)
   t13 = (v3018 | v2994)
   t14 = (v3034 ^ v3032)
   t15 = (v3038 * v3032)
   t16 = (v3049 >> 0x3c)
   t17 = (v3058 >> 0x20)
   t18 = (v3060 >> (zext<64>(extract<7:0>(v3051)) & 0x3f))
   t19 = (v3076 ^ v3074)
   t20 = (v3078 * v3074)
   t21 = (v3089 >> 0x3c)
   t22 = (v3098 >> 0x20)
   t23 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t24 = (v3067 ^ v3045)
   t25 = (v3114 * v3032)
   t26 = (v3107 ^ v3085)
   t27 = (v3125 * v3074)
   t28 = (v3132 ^ v3121)
   t29 = (v3145 ^ v3136)
   t30 = concat(extract<63:8>(v2053), ((v3152 == 1) ? 0x1 : 0x0))
   t31 = (v3175 ^ v3160)
   t32 = (v3177 * v3160)
   t33 = (v3188 >> 0x3c)
   t34 = (v3197 >> 0x20)
   t35 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t36 = (v3206 ^ v3184)
   t37 = (v3213 * v3160)
   t38 = (v3220 ^ v3143)
   t39 = (v3242 ^ v3224)
   t40 = concat(0x0, ((v3256 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3260)
   t42 = (v3272 ^ v3270)
   t43 = (v3274 * v3270)
   t44 = (v3285 >> 0x3c)
   t45 = (v3294 >> 0x20)
   t46 = (v3296 >> (zext<64>(extract<7:0>(v3287)) & 0x3f))
   t47 = (v3303 ^ v3281)
   t48 = (v3310 * v3270)
   t49 = concat(extract<63:8>(v3261), (((v3256 == 1) ? 0x1 : 0x0) & ((v3152 == 1) ? 0x1 : 0x0)))
   t50 = (v3317 ^ v3143)
   t51 = (v3335 ^ v3328)
   t52 = concat(0x0, ((v3349 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3353)
   t54 = zext<?>(v3427)
   t55 = zext<?>(v3430)
   t56 = (v2895 * v3431)
   t57 = (v3449 + v3453)
   t58 = (v3418 * v3431)
   t59 = (v3463 + v3453)
   t60 = (v3344 | v3251)
   t61 = (v3534 | v3147)
   t62 = concat(0x0, ((v4213 == 0) ? 0x1 : 0x0))
   t63 = (v4215 * v3526)
   t64 = (v4231 - v3560)
   t65 = (v4235 + v4243)
   t66 = (v4245 + v4217)
   t67 = zext<?>(v4267)
   t68 = zext<?>(v4272)
   t69 = (v4280 >> 0x19)
   t70 = concat(0x0, ((v4298 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4306)
   t72 = (v4315 << 0x19)
   t73 = (v4273 | v4317)
   t74 = (v4331 >> 0x32)
   t75 = concat(0x0, ((v4363 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4367)
   t77 = zext<?>(v4375)
   t78 = (v4376 << 0x32)
   t79 = (v4324 & v4391)
   t80 = (v4393 | v4384)
   t81 = (v4223 - v4400)
   t82 = (v4468 + v4243)
   t83 = (v4460 * v3431)
   t84 = (v4476 + v4484)
   t85 = (v7166 ^ v7164)
   t86 = (v7168 * v7164)
   t87 = (v7179 >> 0x3c)
   t88 = (v7188 >> 0x20)
   t89 = (v7192 >> (zext<64>(extract<7:0>(v7181)) & 0x3f))
   t90 = (v7199 ^ v7190)
   t91 = (v7216 * v7164)
   t92 = (v7223 ^ v3143)
   t93 = (v7258 - v6699)
   t94 = (v7295 + v7287)
   t95 = (v7472 - v6699)
   t96 = (v7474 + v7416)
   t97 = (v7514 + v7506)
   t98 = (v7528 ^ v7524)
   t99 = (v7530 * v7524)
  t100 = (v7541 >> 0x3c)
  t101 = (v7550 >> 0x20)
  t102 = (v7552 >> (zext<64>(extract<7:0>(v7543)) & 0x3f))
  t103 = (v7559 ^ v7537)
  t104 = (v7575 ^ v7573)
  t105 = (v7577 * v7573)
  t106 = (v7588 >> 0x3c)
  t107 = (v7597 >> 0x20)
  t108 = (v7599 >> (zext<64>(extract<7:0>(v7590)) & 0x3f))
  t109 = (v7566 * v7524)
  t110 = (v7606 ^ v7584)
  t111 = (v7617 * v7573)
  t112 = (v7624 ^ v7613)
  t113 = (v7637 ^ v7635)
  t114 = (v7639 * v7635)
  t115 = (v7650 >> 0x3c)
  t116 = (v7659 >> 0x20)
  t117 = (v7661 >> (zext<64>(extract<7:0>(v7652)) & 0x3f))
  t118 = (v7675 ^ v7628)
  t119 = (v7668 ^ v7646)
  t120 = (v7684 * v7635)
  t121 = (v7691 ^ v7613)
  t122 = (v7702 ^ v7695)
  t123 = (v7704 | v7677)
  t124 = (v7720 ^ v7718)
  t125 = (v7722 * v7718)
  t126 = (v7733 >> 0x3c)
  t127 = (v7742 >> 0x20)
  t128 = (v7744 >> (zext<64>(extract<7:0>(v7735)) & 0x3f))
  t129 = (v7751 ^ v7729)
  t130 = (v7758 * v7718)
  t131 = (v7765 ^ v7613)
  t132 = (v7776 ^ v7769)
  t133 = (v7778 | v7711)
  t134 = concat(0x0, ((v7801 == 1) ? 0x1 : 0x0))
  t135 = (v7807 ^ v7805)
  t136 = (v7809 * v7805)
  t137 = (v7820 >> 0x3c)
  t138 = (v7829 >> 0x20)
  t139 = (v7831 >> (zext<64>(extract<7:0>(v7822)) & 0x3f))
  t140 = (v7838 ^ v7816)
  t141 = (v7851 * v7805)
  t142 = (v7858 ^ v7613)
  t143 = (v7880 - v6699)
  t144 = (v7922 + v7914)
  t145 = zext<?>(v7972)
  t146 = (v8014 * v8016)
  t147 = (v8022 * v8016)
  t148 = (v8016 - v8007)
  t149 = (v8028 + v8056)
  t150 = (v8007 + v8060)
  t151 = (v8018 - v8064)
  t152 = (v8066 + v8056)
  t153 = (v8024 + v8080)
  t154 = (v8088 - v8007)
  t155 = (v8028 + v8080)
  t156 = (v8104 - v8060)
  t157 = (v8096 - v8060)
  t158 = (v8080 + v8066)
  t159 = (v8194 + v8186)
  t160 = zext<?>(v8406)
  t161 = concat(extract<63:8>(v8407), 0x0)
  t162 = zext<?>(v8425)
  t163 = zext<?>(v8462)
  t164 = (v8601 * v8603)
  t165 = (v8640 * v8636)
  t166 = (v8642 + v8605)
  t167 = (v8654 * v8603)
  t168 = (v8636 * v8599)
  t169 = (v8656 + v8660)
  t170 = (v8797 * v8787)
  t171 = -(v8793)
  t172 = (v8799 + v8803)
  t173 = (v8789 - v8793)
  t174 = (v8839 * v8787)
  t175 = (v8841 + v8803)
  t176 = (v8928 * v8930)
  t177 = (v8942 * v8938)
  t178 = (v8944 + v8932)
  t179 = (v8956 * v8930)
  t180 = (v8938 * v8926)
  t181 = (v8958 + v8962)
  t182 = (v9008 - v8590)
  t183 = (v9010 + v9018)
  t184 = zext<?>(v9026)
  t185 = (v9031 * v9027)
  t186 = (v9018 - v9022)
  t187 = (v9033 + v9037)
  t188 = (v9010 + v9037)
  t189 = (v9037 + v9027)
  t190 = (v9045 - v8590)
  t191 = (v9061 - v8590)
  t192 = (v9022 + v8590)
  t193 = (v9141 + v9133)
  t194 = (v9304 + v9285)
  t195 = (v9308 & v9295)
  t196 = zext<?>(v9354)
  t197 = (v9355 << 0x29)
  t198 = (v9363 | v9323)
  t199 = (v9377 * v9370)
  t200 = (v9737 * v9739)
  t201 = (v10029 * v10031)
  t202 = (v10041 * v10037)
  t203 = (v10043 + v10033)
  t204 = (v10037 * v10027)
  t205 = (v10059 * v10031)
  t206 = (v10065 * v10031)
  t207 = (v10061 + v10055)
  t208 = (v10067 + v10055)
  t209 = (v10265 - v10203)
  t210 = (v10367 + v10359)
  t211 = (v10477 - v10475)
  t212 = (v10487 + v10479)
  t213 = (v10497 + v7416)
  t214 = (v10499 - v10475)
  t215 = (v10529 + v10527)
  t216 = (v12858 * v11060)
  t217 = (v12860 - v12864)
  t218 = (v12890 & v12892)
  t219 = (v12888 >> 0x25)
  t220 = zext<?>(v12916)
  t221 = (v12917 << 0x25)
  t222 = (v12894 - v12864)
  t223 = (v12932 + v12925)
  t224 = concat(extract<63:8>(v12925), 0x0)
  t225 = (v13855 * v11008)
  t226 = concat(extract<63:8>(v13857), (extract<7:0>(v13857) ^ 0x1))
  t227 = zext<?>(v13880)
  t228 = zext<?>(v13894)
  t229 = zext<?>(v14285)
  t230 = zext<?>(v14294)
  t231 = (v14295 | v13895)
  t232 = (v13836 * v14297)
  t233 = (v14304 + v13773)
  t234 = (v14379 * v14297)
  t235 = (v14418 * v14297)
  t236 = (v14445 * v14297)
  t237 = (v14472 * v14297)
  t238 = (v14480 + v13773)
  t239 = (v14484 + v13773)
  t240 = (v14488 + v13773)
  t241 = (v14492 + v13773)
  t242 = (v16136 - v16134)
  t243 = (v16138 + v16146)
  t244 = (v16119 + v16150)
  t245 = (v16130 - v16154)
  t246 = (v16170 + v16162)
  t247 = (v16134 + v16150)
  t248 = (v16188 - v16194)
  t249 = (v16138 - v16150)
  t250 = (v16202 + v16146)
  t251 = (v16242 + v16146)
  t252 = (v16150 + v16260)
  t253 = -(v16401)
  t254 = (v16427 + v16415)
  t255 = (v16439 * v16401)
  t256 = -(v16615)
  t257 = (v16639 - v16629)
  t258 = (v16878 - v16871)
  t259 = (v16888 + v16871)
  t260 = (v16894 - v16888)
  t261 = (v16914 - v16898)
  t262 = (v16926 - v16898)
  t263 = (v16940 - v16898)
  t264 = (v17027 + v17019)
  t265 = (v17620 + v11034)
  t266 = (v17662 + v17628)
  t267 = -(v17791)
  t268 = (v17819 + v17829)
  t269 = (v17944 * v10850)
  t270 = (v17952 - v17956)
  t271 = (v17974 * v17956)
  t272 = (v18006 - v17956)
  t273 = concat(0x0, (0x1 | v13891))
  t274 = zext<?>(v18370)
  t275 = zext<?>(v18375)
  t276 = zext<?>(v18383)
  t277 = (v18391 * v18280)
  t278 = (v18398 + v18406)
  t279 = zext<?>(v18483)
  t280 = zext<?>(v18486)
  t281 = zext<?>(v18494)
  t282 = (v18511 - v18515)
  t283 = (v18788 - v18792)
  t284 = zext<?>(v18836)
  t285 = zext<?>(v18874)
  t286 = -(v23221)
  t287 = (v23223 & v23231)
  t288 = -(v23219)
  t289 = (v23219 >> 0x2a)
  t290 = zext<?>(v23267)
  t291 = zext<?>(v23276)
  t292 = (v23242 & v23231)
  t293 = zext<?>(v23300)
  t294 = (v23301 << 0x2a)
  t295 = (v23309 | v23285)
  t296 = (v23325 ^ v23323)
  t297 = (v23329 * v23323)
  t298 = (v23340 >> 0x3c)
  t299 = (v23349 >> 0x20)
  t300 = (v23351 >> (zext<64>(extract<7:0>(v23342)) & 0x3f))
  t301 = (v23358 ^ v23336)
  t302 = (v23374 ^ v23372)
  t303 = (v23376 * v23372)
  t304 = (v23387 >> 0x3c)
  t305 = (v23396 >> 0x20)
  t306 = (v23398 >> (zext<64>(extract<7:0>(v23389)) & 0x3f))
  t307 = (v23365 * v23323)
  t308 = (v23405 ^ v23383)
  t309 = (v23416 * v23372)
  t310 = (v23423 ^ v23412)
  t311 = concat(0x0, ((v23449 == 1) ? 0x1 : 0x0))
  t312 = (v23468 ^ v23466)
  t313 = (v23470 * v23466)
  t314 = (v23481 >> 0x3c)
  t315 = (v23490 >> 0x20)
  t316 = (v23492 >> (zext<64>(extract<7:0>(v23483)) & 0x3f))
  t317 = (v23499 ^ v23477)
  t318 = (v23506 * v23466)
  t319 = (v23513 ^ v23412)
  t320 = concat(extract<63:8>(v23427), ((v23532 == 1) ? 0x1 : 0x0))
  t321 = (v23542 ^ v23540)
  t322 = (v23555 * v23540)
  t323 = (v23566 >> 0x3c)
  t324 = (v23575 >> 0x20)
  t325 = (v23577 >> (zext<64>(extract<7:0>(v23568)) & 0x3f))
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2247)
  t383 = extract<55:48>(v2247)
  t384 = extract<47:40>(v2247)
  t385 = extract<39:32>(v2247)
  t386 = extract<31:24>(v2247)
  t387 = extract<23:16>(v2247)
  t388 = extract<15:8>(v2247)
  t389 = extract<63:56>(v2058)
  t390 = extract<55:48>(v2058)
  t391 = extract<47:40>(v2058)
  t392 = extract<39:32>(v2058)
  t393 = extract<31:24>(v2058)
  t394 = extract<23:16>(v2058)
  t395 = extract<15:8>(v2058)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2880)
  t411 = extract<55:48>(v2880)
  t412 = extract<47:40>(v2880)
  t413 = extract<39:32>(v2880)
  t414 = extract<31:24>(v2880)
  t415 = extract<23:16>(v2880)
  t416 = extract<15:8>(v2880)
  t417 = extract<63:56>(v2950)
  t418 = extract<55:48>(v2950)
  t419 = extract<47:40>(v2950)
  t420 = extract<39:32>(v2950)
  t421 = extract<31:24>(v2950)
  t422 = extract<23:16>(v2950)
  t423 = extract<15:8>(v2950)
  t424 = (v2924 - 0x1)
  t425 = ((extract<31:0>(v2950) + 0xffffffff) + zext<?>(v2970))
  t426 = (v2976 - extract<31:0>(v2941))
  t427 = (v2994 - v2907)
  t428 = (v2985 + zext<?>(v3003))
  t429 = ((v3152 == 1) ? 0x1 : 0x0)
  t430 = extract<63:56>(v3036)
  t431 = extract<55:48>(v3036)
  t432 = extract<47:40>(v3036)
  t433 = extract<39:32>(v3036)
  t434 = extract<31:24>(v3036)
  t435 = extract<23:16>(v3036)
  t436 = extract<15:8>(v3036)
  t437 = extract<63:56>(v3143)
  t438 = extract<55:48>(v3143)
  t439 = extract<47:40>(v3143)
  t440 = extract<39:32>(v3143)
  t441 = extract<31:24>(v3143)
  t442 = extract<23:16>(v3143)
  t443 = extract<15:8>(v3143)
  t444 = extract<31:0>(v3258)
  t445 = ((v3256 == 1) ? 0x1 : 0x0)
  t446 = extract<31:0>(v3351)
  t447 = (((v3256 == 1) ? 0x1 : 0x0) & ((v3152 == 1) ? 0x1 : 0x0))
  t448 = zext<?>(v3426)
  t449 = (v3427 & v3353)
  t450 = extract<63:56>(v3431)
  t451 = extract<55:48>(v3431)
  t452 = extract<47:40>(v3431)
  t453 = extract<39:32>(v3431)
  t454 = extract<31:24>(v3430)
  t455 = extract<23:16>(v3430)
  t456 = extract<15:8>(v3430)
  t457 = extract<63:56>(v3562)
  t458 = extract<55:48>(v3562)
  t459 = extract<47:40>(v3562)
  t460 = extract<39:32>(v3562)
  t461 = extract<31:24>(v3562)
  t462 = extract<23:16>(v3562)
  t463 = extract<15:8>(v3562)
  t464 = extract<63:56>(v3614)
  t465 = extract<55:48>(v3614)
  t466 = extract<47:40>(v3614)
  t467 = extract<39:32>(v3614)
  t468 = extract<31:24>(v3614)
  t469 = extract<23:16>(v3614)
  t470 = extract<15:8>(v3614)
  t471 = extract<63:56>(v3640)
  t472 = extract<55:48>(v3640)
  t473 = extract<47:40>(v3640)
  t474 = extract<39:32>(v3640)
  t475 = extract<31:24>(v3640)
  t476 = extract<23:16>(v3640)
  t477 = extract<15:8>(v3640)
  t478 = extract<63:56>(v3653)
  t479 = extract<55:48>(v3653)
  t480 = extract<47:40>(v3653)
  t481 = extract<39:32>(v3653)
  t482 = extract<31:24>(v3653)
  t483 = extract<23:16>(v3653)
  t484 = extract<15:8>(v3653)
  t485 = extract<63:56>(v3666)
  t486 = extract<55:48>(v3666)
  t487 = extract<47:40>(v3666)
  t488 = extract<39:32>(v3666)
  t489 = extract<31:24>(v3666)
  t490 = extract<23:16>(v3666)
  t491 = extract<15:8>(v3666)
  t492 = extract<63:56>(v3692)
  t493 = extract<55:48>(v3692)
  t494 = extract<47:40>(v3692)
  t495 = extract<39:32>(v3692)
  t496 = extract<31:24>(v3692)
  t497 = extract<23:16>(v3692)
  t498 = extract<15:8>(v3692)
  t499 = extract<63:56>(v3718)
  t500 = extract<55:48>(v3718)
  t501 = extract<47:40>(v3718)
  t502 = extract<39:32>(v3718)
  t503 = extract<31:24>(v3718)
  t504 = extract<23:16>(v3718)
  t505 = extract<15:8>(v3718)
  t506 = extract<31:0>((0x8 + v4233))
  t507 = (v4267 & 0x1ffffff)
  t508 = (v4272 - 0x8)
  t509 = (extract<31:0>(v4282) + extract<31:0>(v4304))
  t510 = extract<63:56>(v4233)
  t511 = extract<55:48>(v4233)
  t512 = extract<47:40>(v4233)
  t513 = extract<39:32>(v4233)
  t514 = extract<31:24>(v4233)
  t515 = extract<23:16>(v4233)
  t516 = extract<15:8>(v4233)
  t517 = (v4306 & 0x1ffffff)
  t518 = (extract<31:0>(v4365) & extract<31:0>(v4304))
  t519 = (v4367 + extract<31:0>(v4344))
  t520 = extract<63:56>(v7227)
  t521 = extract<55:48>(v7227)
  t522 = extract<47:40>(v7227)
  t523 = extract<39:32>(v7227)
  t524 = extract<31:24>(v7227)
  t525 = extract<23:16>(v7227)
  t526 = extract<15:8>(v7227)
  t527 = extract<63:56>(v7457)
  t528 = extract<55:48>(v7457)
  t529 = extract<47:40>(v7457)
  t530 = extract<39:32>(v7457)
  t531 = extract<31:24>(v7457)
  t532 = extract<23:16>(v7457)
  t533 = extract<15:8>(v7457)
  t534 = extract<63:56>(v7862)
  t535 = extract<55:48>(v7862)
  t536 = extract<47:40>(v7862)
  t537 = extract<39:32>(v7862)
  t538 = extract<31:24>(v7862)
  t539 = extract<23:16>(v7862)
  t540 = extract<15:8>(v7862)
  t541 = extract<31:0>(v7803)
  t542 = extract<63:56>(v8228)
  t543 = extract<55:48>(v8228)
  t544 = extract<47:40>(v8228)
  t545 = extract<39:32>(v8228)
  t546 = extract<31:24>(v8228)
  t547 = extract<23:16>(v8228)
  t548 = extract<15:8>(v8228)
  t549 = (extract<31:0>(v7803) | 0x40b888bd)
  t550 = (extract<31:0>(v3692) * 0x9f388735)
  t551 = (v9323 - v9297)
  t552 = (extract<31:0>(v2950) + zext<?>(v9348))
  t553 = extract<63:56>(v9592)
  t554 = extract<55:48>(v9592)
  t555 = extract<47:40>(v9592)
  t556 = extract<39:32>(v9592)
  t557 = extract<31:24>(v9592)
  t558 = extract<23:16>(v9592)
  t559 = extract<15:8>(v9592)
  t560 = extract<63:56>(v8700)
  t561 = extract<55:48>(v8700)
  t562 = extract<47:40>(v8700)
  t563 = extract<39:32>(v8700)
  t564 = extract<31:24>(v8700)
  t565 = extract<23:16>(v8700)
  t566 = extract<15:8>(v8700)
  t567 = extract<63:56>(v8918)
  t568 = extract<55:48>(v8918)
  t569 = extract<47:40>(v8918)
  t570 = extract<39:32>(v8918)
  t571 = extract<31:24>(v8918)
  t572 = extract<23:16>(v8918)
  t573 = extract<15:8>(v8918)
  t574 = extract<63:56>(v9000)
  t575 = extract<55:48>(v9000)
  t576 = extract<47:40>(v9000)
  t577 = extract<39:32>(v9000)
  t578 = extract<31:24>(v9000)
  t579 = extract<23:16>(v9000)
  t580 = extract<15:8>(v9000)
  t581 = extract<63:56>(v9197)
  t582 = extract<55:48>(v9197)
  t583 = extract<47:40>(v9197)
  t584 = extract<39:32>(v9197)
  t585 = extract<31:24>(v9197)
  t586 = extract<23:16>(v9197)
  t587 = extract<15:8>(v9197)
  t588 = extract<63:56>(v9749)
  t589 = extract<55:48>(v9749)
  t590 = extract<47:40>(v9749)
  t591 = extract<39:32>(v9749)
  t592 = extract<31:24>(v9749)
  t593 = extract<23:16>(v9749)
  t594 = extract<15:8>(v9749)
  t595 = extract<63:56>(v10113)
  t596 = extract<55:48>(v10113)
  t597 = extract<47:40>(v10113)
  t598 = extract<39:32>(v10113)
  t599 = extract<31:24>(v10113)
  t600 = extract<23:16>(v10113)
  t601 = extract<15:8>(v10113)
  t602 = extract<63:56>(v10797)
  t603 = extract<55:48>(v10797)
  t604 = extract<47:40>(v10797)
  t605 = extract<39:32>(v10797)
  t606 = extract<31:24>(v10797)
  t607 = extract<23:16>(v10797)
  t608 = extract<15:8>(v10797)
  t609 = extract<63:56>(v10837)
  t610 = extract<55:48>(v10837)
  t611 = extract<47:40>(v10837)
  t612 = extract<39:32>(v10837)
  t613 = extract<31:24>(v10837)
  t614 = extract<23:16>(v10837)
  t615 = extract<15:8>(v10837)
  t616 = extract<63:56>(v10850)
  t617 = extract<55:48>(v10850)
  t618 = extract<47:40>(v10850)
  t619 = extract<39:32>(v10850)
  t620 = extract<31:24>(v10850)
  t621 = extract<23:16>(v10850)
  t622 = extract<15:8>(v10850)
  t623 = extract<63:56>(v10995)
  t624 = extract<55:48>(v10995)
  t625 = extract<47:40>(v10995)
  t626 = extract<39:32>(v10995)
  t627 = extract<31:24>(v10995)
  t628 = extract<23:16>(v10995)
  t629 = extract<15:8>(v10995)
  t630 = extract<63:56>(v11008)
  t631 = extract<55:48>(v11008)
  t632 = extract<47:40>(v11008)
  t633 = extract<39:32>(v11008)
  t634 = extract<31:24>(v11008)
  t635 = extract<23:16>(v11008)
  t636 = extract<15:8>(v11008)
  t637 = extract<63:56>(v11034)
  t638 = extract<55:48>(v11034)
  t639 = extract<47:40>(v11034)
  t640 = extract<39:32>(v11034)
  t641 = extract<31:24>(v11034)
  t642 = extract<23:16>(v11034)
  t643 = extract<15:8>(v11034)
  t644 = extract<63:56>(v11047)
  t645 = extract<55:48>(v11047)
  t646 = extract<47:40>(v11047)
  t647 = extract<39:32>(v11047)
  t648 = extract<31:24>(v11047)
  t649 = extract<23:16>(v11047)
  t650 = extract<15:8>(v11047)
  t651 = extract<63:56>(v11060)
  t652 = extract<55:48>(v11060)
  t653 = extract<47:40>(v11060)
  t654 = extract<39:32>(v11060)
  t655 = extract<31:24>(v11060)
  t656 = extract<23:16>(v11060)
  t657 = extract<15:8>(v11060)
  t658 = extract<63:56>(v11099)
  t659 = extract<55:48>(v11099)
  t660 = extract<47:40>(v11099)
  t661 = extract<39:32>(v11099)
  t662 = extract<31:24>(v11099)
  t663 = extract<23:16>(v11099)
  t664 = extract<15:8>(v11099)
  t665 = extract<63:56>(v11112)
  t666 = extract<55:48>(v11112)
  t667 = extract<47:40>(v11112)
  t668 = extract<39:32>(v11112)
  t669 = extract<31:24>(v11112)
  t670 = extract<23:16>(v11112)
  t671 = extract<15:8>(v11112)
  t672 = extract<63:56>(v11138)
  t673 = extract<55:48>(v11138)
  t674 = extract<47:40>(v11138)
  t675 = extract<39:32>(v11138)
  t676 = extract<31:24>(v11138)
  t677 = extract<23:16>(v11138)
  t678 = extract<15:8>(v11138)
  t679 = (extract<31:0>(v12901) + zext<?>(v12910))
  t680 = extract<63:56>(v13857)
  t681 = extract<55:48>(v13857)
  t682 = extract<47:40>(v13857)
  t683 = extract<39:32>(v13857)
  t684 = extract<31:24>(v13857)
  t685 = extract<23:16>(v13857)
  t686 = extract<15:8>(v13857)
  t687 = (extract<7:0>(v13857) ^ 0x1)
  t688 = zext<?>(v13879)
  t689 = extract<63:56>(v13881)
  t690 = extract<55:48>(v13881)
  t691 = extract<47:40>(v13881)
  t692 = extract<39:32>(v13881)
  t693 = extract<31:24>(v13880)
  t694 = extract<23:16>(v13880)
  t695 = extract<15:8>(v13880)
  t696 = (v13880 & 0x1)
  t697 = (extract<31:0>(v14283) & 0x1)
  t698 = extract<7:0>(v14285)
  t699 = zext<?>(v14293)
  t700 = extract<63:56>(v16380)
  t701 = extract<55:48>(v16380)
  t702 = extract<47:40>(v16380)
  t703 = extract<39:32>(v16380)
  t704 = extract<31:24>(v16380)
  t705 = extract<23:16>(v16380)
  t706 = extract<15:8>(v16380)
  t707 = extract<63:56>(v16554)
  t708 = extract<55:48>(v16554)
  t709 = extract<47:40>(v16554)
  t710 = extract<39:32>(v16554)
  t711 = extract<31:24>(v16554)
  t712 = extract<23:16>(v16554)
  t713 = extract<15:8>(v16554)
  t714 = extract<63:56>(v16749)
  t715 = extract<55:48>(v16749)
  t716 = extract<47:40>(v16749)
  t717 = extract<39:32>(v16749)
  t718 = extract<31:24>(v16749)
  t719 = extract<23:16>(v16749)
  t720 = extract<15:8>(v16749)
  t721 = extract<63:56>(v17119)
  t722 = extract<55:48>(v17119)
  t723 = extract<47:40>(v17119)
  t724 = extract<39:32>(v17119)
  t725 = extract<31:24>(v17119)
  t726 = extract<23:16>(v17119)
  t727 = extract<15:8>(v17119)
  t728 = extract<63:56>(v17925)
  t729 = extract<55:48>(v17925)
  t730 = extract<47:40>(v17925)
  t731 = extract<39:32>(v17925)
  t732 = extract<31:24>(v17925)
  t733 = extract<23:16>(v17925)
  t734 = extract<15:8>(v17925)
  t735 = extract<63:56>(v18094)
  t736 = extract<55:48>(v18094)
  t737 = extract<47:40>(v18094)
  t738 = extract<39:32>(v18094)
  t739 = extract<31:24>(v18094)
  t740 = extract<23:16>(v18094)
  t741 = extract<15:8>(v18094)
  t742 = (0x1 | v13891)
  t743 = zext<?>(v18369)
  t744 = (v18370 & 0x1)
  t745 = (0x1 & v18375)
  t746 = extract<63:56>(v18410)
  t747 = extract<55:48>(v18410)
  t748 = extract<47:40>(v18410)
  t749 = extract<39:32>(v18410)
  t750 = extract<31:24>(v18410)
  t751 = extract<23:16>(v18410)
  t752 = extract<15:8>(v18410)
  t753 = zext<?>(v18482)
  t754 = (v18483 & 0x1)
  t755 = (v18375 & v18486)
  t756 = extract<63:56>(v18536)
  t757 = extract<55:48>(v18536)
  t758 = extract<47:40>(v18536)
  t759 = extract<39:32>(v18536)
  t760 = extract<31:24>(v18536)
  t761 = extract<23:16>(v18536)
  t762 = extract<15:8>(v18536)
  t763 = extract<63:56>(v18806)
  t764 = extract<55:48>(v18806)
  t765 = extract<47:40>(v18806)
  t766 = extract<39:32>(v18806)
  t767 = extract<31:24>(v18806)
  t768 = extract<23:16>(v18806)
  t769 = extract<15:8>(v18806)
  t770 = (0x1 & extract<31:0>(v13857))
  t771 = extract<63:56>(v19520)
  t772 = extract<55:48>(v19520)
  t773 = extract<47:40>(v19520)
  t774 = extract<39:32>(v19520)
  t775 = extract<31:24>(v19520)
  t776 = extract<23:16>(v19520)
  t777 = extract<15:8>(v19520)
  t778 = extract<63:56>(v19586)
  t779 = extract<55:48>(v19586)
  t780 = extract<47:40>(v19586)
  t781 = extract<39:32>(v19586)
  t782 = extract<31:24>(v19586)
  t783 = extract<23:16>(v19586)
  t784 = extract<15:8>(v19586)
  t785 = extract<63:56>(v19718)
  t786 = extract<55:48>(v19718)
  t787 = extract<47:40>(v19718)
  t788 = extract<39:32>(v19718)
  t789 = extract<31:24>(v19718)
  t790 = extract<23:16>(v19718)
  t791 = extract<15:8>(v19718)
  t792 = extract<63:56>(v19731)
  t793 = extract<55:48>(v19731)
  t794 = extract<47:40>(v19731)
  t795 = extract<39:32>(v19731)
  t796 = extract<31:24>(v19731)
  t797 = extract<23:16>(v19731)
  t798 = extract<15:8>(v19731)
  t799 = extract<63:56>(v19757)
  t800 = extract<55:48>(v19757)
  t801 = extract<47:40>(v19757)
  t802 = extract<39:32>(v19757)
  t803 = extract<31:24>(v19757)
  t804 = extract<23:16>(v19757)
  t805 = extract<15:8>(v19757)
  t806 = extract<63:56>(v19783)
  t807 = extract<55:48>(v19783)
  t808 = extract<47:40>(v19783)
  t809 = extract<39:32>(v19783)
  t810 = extract<31:24>(v19783)
  t811 = extract<23:16>(v19783)
  t812 = extract<15:8>(v19783)
  t813 = (v23233 - 0x1)
  t814 = (0xffffffff + zext<?>(v23259))
  t815 = (v23267 - extract<31:0>(v23250))
  t816 = (v23276 + zext<?>(v23294))
  t817 = (v23427 - v23434)
  t818 = (v23517 - v23524)
  t819 = extract<63:56>(v23327)
  t820 = extract<55:48>(v23327)
  t821 = extract<47:40>(v23327)
  t822 = extract<39:32>(v23327)
  t823 = extract<31:24>(v23327)
  t824 = extract<23:16>(v23327)
  t825 = extract<15:8>(v23327)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a44cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d0753f: mov rbp, rsp
    rbp = v2770;

    // 0x180d07549: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d07560: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180d0759e: mov rsi, rdx
    rsi = v2855;

    // 0x180d075b2: imul r8, qword ptr [r12 + 0xf0]
    r8 = t1;

    // 0x180d075cf: mov rdx, r8
    rdx = v2880;

    // 0x180d075d2: and rdx, rax
    rdx = t2;

    // 0x180d075d5: mov rsi, rcx
    rsi = v2792;

    // 0x180d075d8: neg rsi
    rsi = t3;

    // 0x180d075db: and rsi, rax
    rsi = t4;

    // 0x180d075de: mov rdi, r8
    rdi = v2880;

    // 0x180d075e1: sub rdi, rcx
    rdi = t5;

    // 0x180d075e4: shr rcx, 0x29
    rcx = t6;

    // 0x180d075e8: mov r10, r8
    r10 = v2880;

    // 0x180d075eb: shr r10, 0x29
    r10 = t7;

    // 0x180d075fa: adc r10d, -1
    r10 = t8;

    // 0x180d075fe: sub r10d, ecx
    r10 = t9;

    // 0x180d07601: and rdi, rax
    rdi = t10;

    // 0x180d07607: adc r10d, 0
    r10 = t11;

    // 0x180d0760b: shl r10, 0x29
    r10 = t12;

    // 0x180d0760f: or r10, rdi
    r10 = t13;

    // 0x180d0761c: mov rsi, r10
    rsi = v3025;

    // 0x180d0761f: mov rbx, r10
    rbx = v3025;

    // 0x180d07622: xor rsi, rdx
    rsi = t14;

    // 0x180d07625: imul rsi, rdx
    rsi = t15;

    // 0x180d07629: mov rcx, rsi
    rcx = v3045;

    // 0x180d0762c: shr rcx, 0x3c
    rcx = t16;

    // 0x180d07630: mov r11, rsi
    r11 = v3045;

    // 0x180d07633: shr r11, 0x20
    r11 = t17;

    // 0x180d07637: shr r11, cl
    r11 = t18;

    // 0x180d07644: mov r8, r10
    r8 = v3025;

    // 0x180d07647: xor r8, rdi
    r8 = t19;

    // 0x180d0764a: imul r8, rdi
    r8 = t20;

    // 0x180d0764e: mov rcx, r8
    rcx = v3085;

    // 0x180d07651: shr rcx, 0x3c
    rcx = t21;

    // 0x180d07655: mov r10, r8
    r10 = v3085;

    // 0x180d07658: shr r10, 0x20
    r10 = t22;

    // 0x180d0765c: shr r10, cl
    r10 = t23;

    // 0x180d0765f: xor r11, rsi
    r11 = t24;

    // 0x180d07662: imul r11, rdx
    r11 = t25;

    // 0x180d07666: xor r10, r8
    r10 = t26;

    // 0x180d07669: imul r10, rdi
    r10 = t27;

    // 0x180d0766d: xor r10, r11
    r10 = t28;

    // 0x180d07670: mov r15, r11
    r15 = v3121;

    // 0x180d0767d: xor rdx, r10
    rdx = t29;

    // 0x180d07680: sete r13b
    r13 = t30;

    // 0x180d07692: mov r11, rbx
    r11 = v3036;

    // 0x180d07699: mov rdi, rbx
    rdi = v3036;

    // 0x180d0769c: xor rdi, rsi
    rdi = t31;

    // 0x180d0769f: imul rdi, rsi
    rdi = t32;

    // 0x180d076a3: mov rcx, rdi
    rcx = v3184;

    // 0x180d076a6: shr rcx, 0x3c
    rcx = t33;

    // 0x180d076aa: mov r8, rdi
    r8 = v3184;

    // 0x180d076ad: shr r8, 0x20
    r8 = t34;

    // 0x180d076b1: shr r8, cl
    r8 = t35;

    // 0x180d076b4: xor r8, rdi
    r8 = t36;

    // 0x180d076b7: imul r8, rsi
    r8 = t37;

    // 0x180d076bb: xor r8, r15
    r8 = t38;

    // 0x180d076ce: xor r10, r8
    r10 = t39;

    // 0x180d076d1: sete cl
    rcx = t40;

    // 0x180d076d4: mov ebx, ecx
    rbx = t41;

    // 0x180d076e6: mov rdi, r11
    rdi = v3162;

    // 0x180d076e9: xor rdi, rsi
    rdi = t42;

    // 0x180d076ec: imul rdi, rsi
    rdi = t43;

    // 0x180d076f0: mov rcx, rdi
    rcx = v3281;

    // 0x180d076f3: shr rcx, 0x3c
    rcx = t44;

    // 0x180d076f7: mov r11, rdi
    r11 = v3281;

    // 0x180d076fa: shr r11, 0x20
    r11 = t45;

    // 0x180d076fe: shr r11, cl
    r11 = t46;

    // 0x180d07701: xor r11, rdi
    r11 = t47;

    // 0x180d07704: imul r11, rsi
    r11 = t48;

    // 0x180d07708: and bl, r13b
    rbx = t49;

    // 0x180d0770b: xor r11, r15
    r11 = t50;

    // 0x180d0771a: xor r8, r11
    r8 = t51;

    // 0x180d0771d: sete cl
    rcx = t52;

    // 0x180d07720: mov r11d, ecx
    r11 = t53;

    // 0x180d0773a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d07742: mov rsi, rax
    rsi = v3383;

    // 0x180d07763: movzx edi, bl
    rdi = t54;

    // 0x180d07766: and edi, r11d
    rdi = t55;

    // 0x180d0776d: imul r9, rdi
    r9 = t56;

    // 0x180d07771: mov r11, qword ptr [rbp - 0x10]
    r11 = v2859;

    // 0x180d07775: add r9, r11
    r9 = t57;

    // 0x180d07778: imul rcx, rdi
    rcx = t58;

    // 0x180d0777c: add rcx, r11
    rcx = t59;

    // 0x180d07790: mov r11, r15
    r11 = v3398;

    // 0x180d077aa: or r8, r10
    r8 = t60;

    // 0x180d077ad: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2840;

    // 0x180d077b5: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x180d077c0: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180d077c5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d077ce: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d077f2: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x180d0780d: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x180d0781c: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x180d0782b: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x180d07849: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x180d07858: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d07867: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180d07890: mov r9, rcx
    r9 = v3750;

    // 0x180d078a3: mov r10, r11
    r10 = v3733;

    // 0x180d078a6: sub r10, rcx
    r10 = v3771;

    // 0x180d078ca: or r11, r10
    r11 = v3795;

    // 0x180d078d7: mov r10, r11
    r10 = v3849;

    // 0x180d078da: mov rdi, r11
    rdi = v3849;

    // 0x180d078dd: xor r10, r9
    r10 = v3856;

    // 0x180d078e4: mov rcx, r10
    rcx = v3869;

    // 0x180d078eb: mov rax, r10
    rax = v3869;

    // 0x180d07902: mov r10, r11
    r10 = v3849;

    // 0x180d07905: xor r10, rbx
    r10 = v3905;

    // 0x180d0790c: mov rcx, r10
    rcx = v3916;

    // 0x180d07913: mov r11, r10
    r11 = v3916;

    // 0x180d07951: mov r11, rdi
    r11 = v3860;

    // 0x180d07954: xor r11, r9
    r11 = v3992;

    // 0x180d0795b: mov rcx, r11
    rcx = v4014;

    // 0x180d07962: mov rbx, r11
    rbx = v4014;

    // 0x180d0799c: mov rbx, rdi
    rbx = v3860;

    // 0x180d0799f: xor rbx, r11
    rbx = v4097;

    // 0x180d079a6: mov rcx, rbx
    rcx = v4108;

    // 0x180d079ad: mov r14, rbx
    r14 = v4108;

    // 0x180d079b4: shr r14, cl
    r14 = v4123;

    // 0x180d079d6: or r8, rdx
    r8 = t61;

    // 0x180d079d9: or r8, r10
    r8 = v4180;

    // 0x180d079dc: or r8, r9
    r8 = v4187;

    // 0x180d079e2: or r8, rcx
    r8 = v4194;

    // 0x180d079e5: setne r9b
    r9 = t62;

    // 0x180d079e9: imul r9, r15
    r9 = t63;

    // 0x180d079fb: mov r10, rdx
    r10 = v4223;

    // 0x180d079fe: mov rax, r13
    rax = v3560;

    // 0x180d07a01: sub r10, r13
    r10 = t64;

    // 0x180d07a04: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3477;

    // 0x180d07a08: add r10, rdi
    r10 = t65;

    // 0x180d07a0b: add r10, r9
    r10 = t66;

    // 0x180d07a0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v2840;

    // 0x180d07a16: lea r11d, [rax + 8]
    r11 = t67;

    // 0x180d07a20: and r11d, r8d
    r11 = t68;

    // 0x180d07a23: mov rcx, rax
    rcx = v4233;

    // 0x180d07a26: shr rcx, 0x19
    rcx = t69;

    // 0x180d07a30: setb bl
    rbx = t70;

    // 0x180d07a33: add ecx, ebx
    rcx = t71;

    // 0x180d07a35: mov r9, rcx
    r9 = v4307;

    // 0x180d07a38: shl r9, 0x19
    r9 = t72;

    // 0x180d07a3c: or r11, r9
    r11 = t73;

    // 0x180d07a3f: mov r9, rax
    r9 = v4233;

    // 0x180d07a46: shr r9, 0x32
    r9 = t74;

    // 0x180d07a53: sete r14b
    r14 = t75;

    // 0x180d07a57: and r14d, ebx
    r14 = t76;

    // 0x180d07a5a: add r14d, r9d
    r14 = t77;

    // 0x180d07a5d: shl r14, 0x32
    r14 = t78;

    // 0x180d07a6b: and r11, rcx
    r11 = t79;

    // 0x180d07a6e: or r11, r14
    r11 = t80;

    // 0x180d07a7b: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x180d07aa2: imul r9, rsi
    r9 = v4428;

    // 0x180d07aa9: sub rdx, r11
    rdx = t81;

    // 0x180d07aac: add rdx, rdi
    rdx = t82;

    // 0x180d07aaf: imul r9, qword ptr [rbp - 0x28]
    r9 = t83;

    // 0x180d07ab4: add rdx, r9
    rdx = t84;

    // 0x180d07ade: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3383;

    // 0x180d07b03: add r12, rdx
    r12 = v4569;

    // 0x180d07b28: mov rdi, rsi
    rdi = v4502;

    // 0x180d07b37: mov r9, rcx
    r9 = v4496;

    // 0x180d07b3a: mov rdx, rcx
    rdx = v4496;

    // 0x180d07b4e: mov r10, rsi
    r10 = v4502;

    // 0x180d07b84: or r14, r9
    r14 = v4759;

    // 0x180d07b8a: mov r9, rdx
    r9 = v4644;

    // 0x180d07bdf: or r14, r8
    r14 = v4916;

    // 0x180d07bec: mov rsi, r14
    rsi = v4923;

    // 0x180d07bef: xor rsi, rdx
    rsi = v4930;

    // 0x180d07bf6: mov rcx, rsi
    rcx = v4941;

    // 0x180d07bfd: mov rax, rsi
    rax = v4941;

    // 0x180d07c18: mov r8, r14
    r8 = v4923;

    // 0x180d07c1b: xor r8, rdx
    r8 = v4981;

    // 0x180d07c22: mov rcx, r8
    rcx = v4992;

    // 0x180d07c29: mov rsi, r8
    rsi = v4992;

    // 0x180d07c54: mov r8, r14
    r8 = v4923;

    // 0x180d07c57: xor r8, rax
    r8 = v5048;

    // 0x180d07c5e: mov rcx, r8
    rcx = v5059;

    // 0x180d07c65: mov r9, r8
    r9 = v5059;

    // 0x180d07c89: or rax, rdx
    rax = v5041;

    // 0x180d07c9a: mov rdx, r14
    rdx = v4923;

    // 0x180d07c9d: xor rdx, rax
    rdx = v5131;

    // 0x180d07ca4: mov rcx, rdx
    rcx = v5142;

    // 0x180d07cab: mov r9, rdx
    r9 = v5142;

    // 0x180d07cbf: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3679;

    // 0x180d07cec: mov r12, qword ptr [rbp - 0x70]
    r12 = v3497;

    // 0x180d07cf4: imul rax, rcx
    rax = v5227;

    // 0x180d07cf8: mov r8, rcx
    r8 = v5218;

    // 0x180d07cfb: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4528;

    // 0x180d07d08: mov r11, qword ptr [rbp - 0x18]
    r11 = v3383;

    // 0x180d07d12: mov r15, qword ptr [rbp - 0x20]
    r15 = v2840;

    // 0x180d07d1a: add r13, rbx
    r13 = v5263;

    // 0x180d07d27: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x180d07d3b: mov r9, rdi
    r9 = v5173;

    // 0x180d07d5c: mov rdi, rdx
    rdi = v5287;

    // 0x180d07d70: imul rdx, r8
    rdx = v5349;

    // 0x180d07d77: mov r13, r10
    r13 = v5235;

    // 0x180d07d87: add rax, rcx
    rax = v5381;

    // 0x180d07dd3: imul rcx, r8
    rcx = v5459;

    // 0x180d07de7: add r10, rax
    r10 = v5489;

    // 0x180d07e29: imul rcx, r8
    rcx = v5558;

    // 0x180d07e3d: add r9, rax
    r9 = v5588;

    // 0x180d07e7c: imul rcx, r8
    rcx = v5657;

    // 0x180d07e80: mov rbx, r8
    rbx = v5233;

    // 0x180d07e93: add rdx, rax
    rdx = v5689;

    // 0x180d07ed9: imul rcx, r8
    rcx = v5769;

    // 0x180d07eed: add rdx, rax
    rdx = v5799;

    // 0x180d07f22: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3575;

    // 0x180d07f50: imul rdx, rbx
    rdx = v5901;

    // 0x180d07f64: add r8, rax
    r8 = v5937;

    // 0x180d07f85: mov rdi, r12
    rdi = v5225;

    // 0x180d07f92: imul rdi, rbx
    rdi = v5989;

    // 0x180d07f96: mov r8, rbx
    r8 = v5663;

    // 0x180d07fb4: xor r14, rbx
    r14 = v6050;

    // 0x180d07fbb: mov rcx, r14
    rcx = v6059;

    // 0x180d07fc2: mov r12, r14
    r12 = v6059;

    // 0x180d07fcc: add rdx, rax
    rdx = v6038;

    // 0x180d07fe0: mov rdx, r12
    rdx = v6118;

    // 0x180d07ff4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3705;

    // 0x180d07ffb: mov rsi, rdi
    rsi = v6140;

    // 0x180d07ffe: xor rsi, rax
    rsi = v6138;

    // 0x180d08005: mov rcx, rsi
    rcx = v6151;

    // 0x180d0800c: mov r14, rsi
    r14 = v6151;

    // 0x180d08020: mov r13, rdi
    r13 = v6140;

    // 0x180d08023: xor r13, r12
    r13 = v6180;

    // 0x180d0802a: mov rcx, r13
    rcx = v6191;

    // 0x180d08031: mov rbx, r13
    rbx = v6191;

    // 0x180d08049: mov rax, qword ptr [rbp - 0xd0]
    rax = v3679;

    // 0x180d08050: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5520;

    // 0x180d0805a: mov r15, qword ptr [rbp - 0x80]
    r15 = v5619;

    // 0x180d08065: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5841;

    // 0x180d08083: imul rsi, r8
    rsi = v6300;

    // 0x180d080a9: mov r14, rdi
    r14 = v6140;

    // 0x180d080ac: xor r14, rax
    r14 = v6335;

    // 0x180d080b3: mov rcx, r14
    rcx = v6346;

    // 0x180d080ba: mov r12, r14
    r12 = v6346;

    // 0x180d08100: mov r10, rdi
    r10 = v6140;

    // 0x180d08103: xor rdi, rax
    rdi = v6434;

    // 0x180d0810a: mov rcx, rdi
    rcx = v6445;

    // 0x180d08111: mov r11, rdi
    r11 = v6445;

    // 0x180d0815d: mov rdi, r10
    rdi = v6436;

    // 0x180d08160: xor rdi, rdx
    rdi = v6542;

    // 0x180d08167: mov rcx, rdi
    rcx = v6553;

    // 0x180d0816e: mov r9, rdi
    r9 = v6553;

    // 0x180d08175: shr r9, cl
    r9 = v6568;

    // 0x180d08189: mov rcx, r9
    rcx = v6593;

    // 0x180d081a2: mov r9, rax
    r9 = v6633;

    // 0x180d081b3: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4502;

    // 0x180d081ba: mov rdi, r10
    rdi = v6655;

    // 0x180d081bd: xor rdi, rax
    rdi = v6653;

    // 0x180d081c4: mov rcx, rdi
    rcx = v6666;

    // 0x180d081cb: mov rdx, rdi
    rdx = v6666;

    // 0x180d081d9: add r11, rsi
    r11 = v6308;

    // 0x180d081ed: mov rsi, r10
    rsi = v6655;

    // 0x180d081f0: mov r9, r10
    r9 = v6655;

    // 0x180d081f3: xor rsi, rax
    rsi = v6718;

    // 0x180d081fa: mov rcx, rsi
    rcx = v6731;

    // 0x180d08201: mov rdi, rsi
    rdi = v6731;

    // 0x180d08212: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x180d08219: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2840;

    // 0x180d08261: mov rdi, r10
    rdi = v6655;

    // 0x180d08264: xor rdi, rsi
    rdi = v6854;

    // 0x180d0826b: mov rcx, rdi
    rcx = v6865;

    // 0x180d08272: mov r10, rdi
    r10 = v6865;

    // 0x180d08286: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5701;

    // 0x180d082c5: mov r10, r9
    r10 = v6722;

    // 0x180d082c8: mov rdi, r9
    rdi = v6722;

    // 0x180d082cb: xor rdi, rsi
    rdi = v6955;

    // 0x180d082d2: mov rcx, rdi
    rcx = v6968;

    // 0x180d082d9: mov r9, rdi
    r9 = v6968;

    // 0x180d082ed: mov r15, qword ptr [rbp - 0x88]
    r15 = v5811;

    // 0x180d08308: mov r15, rbx
    r15 = v6775;

    // 0x180d08327: mov rdi, r10
    rdi = v6957;

    // 0x180d08334: xor rdi, r9
    rdi = v7079;

    // 0x180d0833b: mov rcx, rdi
    rcx = v7088;

    // 0x180d08342: mov r8, rdi
    r8 = v7088;

    // 0x180d0835d: mov rdi, r8
    rdi = v7128;

    // 0x180d08363: sub rdi, rax
    rdi = v7148;

    // 0x180d08370: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3036;

    // 0x180d08374: xor rdx, r8
    rdx = t85;

    // 0x180d08377: imul rdx, r8
    rdx = t86;

    // 0x180d0837b: mov rcx, rdx
    rcx = v7175;

    // 0x180d0837e: shr rcx, 0x3c
    rcx = t87;

    // 0x180d08382: mov r10, rdx
    r10 = v7175;

    // 0x180d08385: mov r9, rdx
    r9 = v7175;

    // 0x180d08388: shr r10, 0x20
    r10 = t88;

    // 0x180d0838c: shr r10, cl
    r10 = t89;

    // 0x180d0839c: xor r10, r9
    r10 = t90;

    // 0x180d0839f: imul r10, r8
    r10 = t91;

    // 0x180d083a3: xor r10, qword ptr [rbp - 0x68]
    r10 = t92;

    // 0x180d083b5: mov rcx, r10
    rcx = v7227;

    // 0x180d083bf: sub rcx, r11
    rcx = t93;

    // 0x180d083c2: sub rcx, rax
    rcx = v7271;

    // 0x180d083c5: sub rcx, rdx
    rcx = v7279;

    // 0x180d083d2: add rdi, rcx
    rdi = t94;

    // 0x180d083d5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3431;

    // 0x180d083de: mov r15, rsi
    r15 = v7307;

    // 0x180d083f0: mov r13, rsi
    r13 = v7345;

    // 0x180d08401: mov r9, qword ptr [rbp - 0x98]
    r9 = v3860;

    // 0x180d08408: xor r9, rsi
    r9 = v7365;

    // 0x180d0840f: mov rcx, r9
    rcx = v7376;

    // 0x180d08416: mov r8, r9
    r8 = v7376;

    // 0x180d08445: mov rsi, r10
    rsi = v7227;

    // 0x180d08452: mov rcx, rsi
    rcx = v7457;

    // 0x180d08455: sub rcx, r11
    rcx = t95;

    // 0x180d08458: add rcx, r8
    rcx = t96;

    // 0x180d0845b: sub rcx, rax
    rcx = v7482;

    // 0x180d0845e: sub rcx, rdx
    rcx = v7490;

    // 0x180d08461: sub rcx, rdi
    rcx = v7498;

    // 0x180d0846e: add r8, rcx
    r8 = t97;

    // 0x180d0847b: mov r15, qword ptr [rbp - 0x40]
    r15 = v3562;

    // 0x180d0847f: mov r10, r15
    r10 = v7526;

    // 0x180d08482: xor r10, rsi
    r10 = t98;

    // 0x180d08485: imul r10, rsi
    r10 = t99;

    // 0x180d08489: mov rcx, r10
    rcx = v7537;

    // 0x180d0848c: shr rcx, 0x3c
    rcx = t100;

    // 0x180d08490: mov r9, r10
    r9 = v7537;

    // 0x180d08493: shr r9, 0x20
    r9 = t101;

    // 0x180d08497: shr r9, cl
    r9 = t102;

    // 0x180d0849a: xor r9, r10
    r9 = t103;

    // 0x180d084a7: mov r12, r15
    r12 = v7526;

    // 0x180d084aa: xor r12, r14
    r12 = t104;

    // 0x180d084ad: imul r12, r14
    r12 = t105;

    // 0x180d084b1: mov rcx, r12
    rcx = v7584;

    // 0x180d084b4: shr rcx, 0x3c
    rcx = t106;

    // 0x180d084b8: mov r10, r12
    r10 = v7584;

    // 0x180d084bb: shr r10, 0x20
    r10 = t107;

    // 0x180d084bf: shr r10, cl
    r10 = t108;

    // 0x180d084c2: imul r9, rsi
    r9 = t109;

    // 0x180d084c6: xor r10, r12
    r10 = t110;

    // 0x180d084c9: imul r10, r14
    r10 = t111;

    // 0x180d084cd: xor r10, r9
    r10 = t112;

    // 0x180d084da: mov r14, r15
    r14 = v7526;

    // 0x180d084dd: xor r14, rsi
    r14 = t113;

    // 0x180d084e0: imul r14, rsi
    r14 = t114;

    // 0x180d084e4: mov rcx, r14
    rcx = v7646;

    // 0x180d084e7: shr rcx, 0x3c
    rcx = t115;

    // 0x180d084eb: mov r12, r14
    r12 = v7646;

    // 0x180d084ee: shr r12, 0x20
    r12 = t116;

    // 0x180d084f2: shr r12, cl
    r12 = t117;

    // 0x180d084ff: xor rcx, r10
    rcx = t118;

    // 0x180d08502: xor r12, r14
    r12 = t119;

    // 0x180d08505: imul r12, rsi
    r12 = t120;

    // 0x180d08509: xor r12, r9
    r12 = t121;

    // 0x180d08516: xor r10, r12
    r10 = t122;

    // 0x180d08519: or r10, rcx
    r10 = t123;

    // 0x180d08526: mov r14, r15
    r14 = v7526;

    // 0x180d08529: xor r14, rsi
    r14 = t124;

    // 0x180d0852c: imul r14, rsi
    r14 = t125;

    // 0x180d08530: mov rcx, r14
    rcx = v7729;

    // 0x180d08533: shr rcx, 0x3c
    rcx = t126;

    // 0x180d08537: mov r12, r14
    r12 = v7729;

    // 0x180d0853a: shr r12, 0x20
    r12 = t127;

    // 0x180d0853e: shr r12, cl
    r12 = t128;

    // 0x180d08541: xor r12, r14
    r12 = t129;

    // 0x180d08544: imul r12, rsi
    r12 = t130;

    // 0x180d08548: xor r12, r9
    r12 = t131;

    // 0x180d08555: xor rcx, r12
    rcx = t132;

    // 0x180d0855e: or rcx, r10
    rcx = t133;

    // 0x180d08561: sete sil
    rsi = t134;

    // 0x180d0856f: mov r10, r15
    r10 = v7526;

    // 0x180d08572: xor r10, r14
    r10 = t135;

    // 0x180d08575: imul r10, r14
    r10 = t136;

    // 0x180d08579: mov rcx, r10
    rcx = v7816;

    // 0x180d0857c: shr rcx, 0x3c
    rcx = t137;

    // 0x180d08580: mov r15, r10
    r15 = v7816;

    // 0x180d08583: shr r15, 0x20
    r15 = t138;

    // 0x180d08587: shr r15, cl
    r15 = t139;

    // 0x180d08594: mov r12, qword ptr [rbp - 0x78]
    r12 = v5949;

    // 0x180d0859c: xor r15, r10
    r15 = t140;

    // 0x180d0859f: imul r15, r14
    r15 = t141;

    // 0x180d085a3: xor r15, r9
    r15 = t142;

    // 0x180d085aa: mov r9, r15
    r9 = v7862;

    // 0x180d085ad: sub r9, r11
    r9 = t143;

    // 0x180d085b0: sub r9, rax
    r9 = v7882;

    // 0x180d085b3: sub r9, rdx
    r9 = v7890;

    // 0x180d085b6: sub r9, rdi
    r9 = v7898;

    // 0x180d085b9: sub r9, r8
    r9 = v7906;

    // 0x180d085c6: add r14, r9
    r14 = t144;

    // 0x180d085d0: add r11, rax
    r11 = v7932;

    // 0x180d085d3: add r11, rdx
    r11 = v7940;

    // 0x180d085d6: add r11, rdi
    r11 = v7948;

    // 0x180d085d9: add r11, r8
    r11 = v7956;

    // 0x180d085dc: mov r8d, esi
    r8 = t145;

    // 0x180d085eb: add r11, r14
    r11 = v7964;

    // 0x180d08606: mov r14, qword ptr [rbp - 0x60]
    r14 = v4233;

    // 0x180d0860a: imul rdx, r14
    rdx = t146;

    // 0x180d08618: imul rdi, r14
    rdi = t147;

    // 0x180d0861c: sub r14, r9
    r14 = t148;

    // 0x180d0861f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5663;

    // 0x180d08626: or r10, qword ptr [rbp - 0x70]
    r10 = v8036;

    // 0x180d08638: lea r12, [r14 + rax]
    r12 = t149;

    // 0x180d0863c: imul r12, r10
    r12 = v8058;

    // 0x180d08640: lea r13, [r9 + r12]
    r13 = t150;

    // 0x180d08644: sub rdx, r13
    rdx = t151;

    // 0x180d08647: lea r15, [rdx + rax]
    r15 = t152;

    // 0x180d08650: sub rax, r15
    rax = v8056;

    // 0x180d08653: add rdi, rax
    rdi = t153;

    // 0x180d08656: sub rdi, r9
    rdi = t154;

    // 0x180d08659: add r14, rax
    r14 = t155;

    // 0x180d0865c: sub r14, r12
    r14 = t156;

    // 0x180d0865f: sub rdi, r12
    rdi = t157;

    // 0x180d08662: add rax, rdx
    rax = t158;

    // 0x180d08665: add r15, r13
    r15 = v8064;

    // 0x180d08668: mov r13, qword ptr [rbp - 0x38]
    r13 = v7236;

    // 0x180d08670: sub rdi, r14
    rdi = v8120;

    // 0x180d08673: sub rax, r14
    rax = v8128;

    // 0x180d08676: add r15, r14
    r15 = v8136;

    // 0x180d0867e: sub rax, rdi
    rax = v8158;

    // 0x180d08681: add r15, rdi
    r15 = v8166;

    // 0x180d0868e: add rdi, r15
    rdi = t159;

    // 0x180d08691: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7345;

    // 0x180d08695: or rdx, r8
    rdx = v7975;

    // 0x180d086a0: add rdi, rax
    rdi = v8196;

    // 0x180d086c2: mov rax, rcx
    rax = v7849;

    // 0x180d086c8: mov r14, rax
    r14 = v8257;

    // 0x180d086cb: mov rdi, rdx
    rdi = v8258;

    // 0x180d086e9: mov rax, rcx
    rax = v7849;

    // 0x180d086ef: mov r9, rax
    r9 = v8284;

    // 0x180d086f2: mov rcx, rdx
    rcx = v8285;

    // 0x180d0871e: add r9, qword ptr [rbp - 0x158]
    r9 = v8289;

    // 0x180d08725: adc rcx, qword ptr [rbp - 0x160]
    rcx = v8293;

    // 0x180d08745: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2840;

    // 0x180d08758: mov eax, dword ptr [rbp - 0xe8]
    rax = t160;

    // 0x180d0875e: and al, dl
    rax = t161;

    // 0x180d08760: and al, byte ptr [rbp - 4]
    rax = t161;

    // 0x180d08766: mov ebx, dword ptr [rbp - 0xec]
    rbx = t162;

    // 0x180d0877e: mov r15, qword ptr [rbp - 0x58]
    r15 = v2807;

    // 0x180d08782: or esi, r15d
    rsi = t163;

    // 0x180d08798: mov rax, rsi
    rax = v8505;

    // 0x180d0879b: mul r9
    rax = v8343;

    // 0x180d0879e: imul rcx, rsi
    rcx = v8351;

    // 0x180d087a2: add rdx, rcx
    rdx = v8519;

    // 0x180d087bd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4502;

    // 0x180d087c4: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6088;

    // 0x180d087d9: mov rax, r15
    rax = v8460;

    // 0x180d087ef: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3614;

    // 0x180d087f6: imul rdx, rsi
    rdx = t164;

    // 0x180d08805: mov r10, r13
    r10 = v8144;

    // 0x180d08808: or r11, r13
    r11 = v8618;

    // 0x180d0880b: mov r9, r11
    r9 = v8627;

    // 0x180d0880e: imul r9, rsi
    r9 = v8603;

    // 0x180d0881c: imul rax, r9
    rax = t165;

    // 0x180d08820: add rax, rdx
    rax = t166;

    // 0x180d0882d: imul rdx, rsi
    rdx = t167;

    // 0x180d08831: imul r9, rcx
    r9 = t168;

    // 0x180d08835: add rdx, r9
    rdx = t169;

    // 0x180d08838: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7307;

    // 0x180d08840: add rax, rdx
    rax = v8646;

    // 0x180d08843: sub r9, rdx
    r9 = v8660;

    // 0x180d08846: mov r13, qword ptr [rbp - 0x60]
    r13 = v8206;

    // 0x180d0884e: add r9, rax
    r9 = v8678;

    // 0x180d0885f: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3627;

    // 0x180d0886a: mov rbx, r11
    rbx = v8627;

    // 0x180d0887f: add rdx, rcx
    rdx = v8714;

    // 0x180d08894: add rbx, rcx
    rbx = v8740;

    // 0x180d08897: mov rax, r13
    rax = v8694;

    // 0x180d0889a: or rax, rdi
    rax = v8672;

    // 0x180d088a1: mov rdi, rax
    rdi = v8758;

    // 0x180d088a4: add rbx, rdx
    rbx = v8730;

    // 0x180d088b1: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4496;

    // 0x180d088bc: mov r8, qword ptr [rbp - 0x178]
    r8 = v3640;

    // 0x180d088c3: lea rcx, [rax + r8]
    rcx = v8787;

    // 0x180d088c7: mov r14, qword ptr [rbp - 0x68]
    r14 = v8038;

    // 0x180d088cb: imul r14, rcx
    r14 = v8789;

    // 0x180d088d9: imul rdx, r8
    rdx = t170;

    // 0x180d088dd: sub rax, r14
    rax = t171;

    // 0x180d088e0: add rdx, rax
    rdx = t172;

    // 0x180d088e8: sub rcx, r14
    rcx = t173;

    // 0x180d088eb: sub rcx, rdx
    rcx = v8823;

    // 0x180d088f8: imul r15, r8
    r15 = t174;

    // 0x180d088fc: add r15, rax
    r15 = t175;

    // 0x180d0890d: add r14, rax
    r14 = v8793;

    // 0x180d08910: sub r15, rdx
    r15 = v8845;

    // 0x180d08913: add r14, rdx
    r14 = v8859;

    // 0x180d0891a: sub r15, rcx
    r15 = v8867;

    // 0x180d0891d: add r14, rcx
    r14 = v8875;

    // 0x180d08928: add r14, r15
    r14 = v8895;

    // 0x180d08939: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3653;

    // 0x180d08940: imul rcx, rsi
    rcx = t176;

    // 0x180d08944: mov r15, r11
    r15 = v8627;

    // 0x180d08947: imul r15, rsi
    r15 = v8930;

    // 0x180d08955: imul rdx, r15
    rdx = t177;

    // 0x180d08959: add rdx, rcx
    rdx = t178;

    // 0x180d08966: imul rcx, rsi
    rcx = t179;

    // 0x180d0896a: imul r15, rax
    r15 = t180;

    // 0x180d0896e: add rcx, r15
    rcx = t181;

    // 0x180d08971: mov r8, qword ptr [rbp - 0x28]
    r8 = v7307;

    // 0x180d08979: add rdx, rcx
    rdx = v8948;

    // 0x180d0897c: sub r15, rcx
    r15 = v8962;

    // 0x180d08983: add r15, rdx
    r15 = v8980;

    // 0x180d08986: mov rax, qword ptr [rbp - 0x190]
    rax = v3666;

    // 0x180d0898d: sub rax, r12
    rax = t182;

    // 0x180d0899a: lea rcx, [rax + rsi]
    rcx = t183;

    // 0x180d0899e: imul rcx, r11
    rcx = v9020;

    // 0x180d089a2: imul r13d, dword ptr [rbp - 0x110], 0x9f388735
    r13 = t184;

    // 0x180d089b7: imul rdx, r13
    rdx = t185;

    // 0x180d089bb: sub rsi, rcx
    rsi = t186;

    // 0x180d089be: add rdx, rsi
    rdx = t187;

    // 0x180d089c1: add rax, rsi
    rax = t188;

    // 0x180d089c4: add rsi, r13
    rsi = t189;

    // 0x180d089c7: sub rdx, r12
    rdx = t190;

    // 0x180d089ca: sub rsi, r12
    rsi = t191;

    // 0x180d089cd: add rcx, r12
    rcx = t192;

    // 0x180d089d4: sub rax, rdx
    rax = v9053;

    // 0x180d089d7: sub rsi, rdx
    rsi = v9077;

    // 0x180d089da: add rcx, rdx
    rcx = v9085;

    // 0x180d089e2: sub rsi, rax
    rsi = v9105;

    // 0x180d089e5: add rcx, rax
    rcx = v9113;

    // 0x180d089f2: add r12, rcx
    r12 = t193;

    // 0x180d08a04: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4502;

    // 0x180d08a0b: mov rdx, r10
    rdx = v9157;

    // 0x180d08a0e: xor rdx, r13
    rdx = v9155;

    // 0x180d08a15: mov rcx, rdx
    rcx = v9168;

    // 0x180d08a1c: mov rax, rdx
    rax = v9168;

    // 0x180d08a26: add r12, rsi
    r12 = v9143;

    // 0x180d08a3a: mov rsi, r10
    rsi = v9157;

    // 0x180d08a3d: xor rsi, rdx
    rsi = v9216;

    // 0x180d08a44: mov rcx, rsi
    rcx = v9227;

    // 0x180d08a4b: mov r13, rsi
    r13 = v9227;

    // 0x180d08a79: mov rax, rcx
    rax = v9285;

    // 0x180d08a89: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2880;

    // 0x180d08a90: mov rdx, rsi
    rdx = v9304;

    // 0x180d08a93: add rsi, rcx
    rsi = t194;

    // 0x180d08a96: and rsi, r8
    rsi = t195;

    // 0x180d08a99: mov r8, rsi
    r8 = v9316;

    // 0x180d08a9c: sub rdx, r10
    rdx = v9306;

    // 0x180d08a9f: mov rsi, rdx
    rsi = v9325;

    // 0x180d08aae: adc ecx, dword ptr [rbp - 0x1a0]
    rcx = t196;

    // 0x180d08ab4: shl rcx, 0x29
    rcx = t197;

    // 0x180d08ab8: or rcx, r8
    rcx = t198;

    // 0x180d08ac5: imul rax, rcx
    rax = t199;

    // 0x180d08ac9: sub rdx, rsi
    rdx = v9325;

    // 0x180d08ad0: sub rax, rcx
    rax = v9379;

    // 0x180d08ad8: add rcx, rax
    rcx = v9401;

    // 0x180d08adb: sub rdx, rax
    rdx = v9383;

    // 0x180d08ae2: add rdx, rcx
    rdx = v9405;

    // 0x180d08af3: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3679;

    // 0x180d08afe: mov rax, r11
    rax = v8627;

    // 0x180d08b01: imul rax, rdi
    rax = v9437;

    // 0x180d08b38: add rcx, rsi
    rcx = v9457;

    // 0x180d08b3b: sub rax, rsi
    rax = v9465;

    // 0x180d08b3e: mov rsi, rdi
    rsi = v9475;

    // 0x180d08b41: add rsi, r10
    rsi = v9507;

    // 0x180d08b47: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7345;

    // 0x180d08b4f: add rcx, rsi
    rcx = v9491;

    // 0x180d08b52: sub rax, rsi
    rax = v9499;

    // 0x180d08b55: mov r13, qword ptr [rbp - 0x40]
    r13 = v7975;

    // 0x180d08b5d: add rax, rcx
    rax = v9531;

    // 0x180d08b60: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7057;

    // 0x180d08b67: or rcx, qword ptr [rbp - 0x150]
    rcx = v6931;

    // 0x180d08b6e: or rcx, qword ptr [rbp - 0x80]
    rcx = v6825;

    // 0x180d08b72: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2673;

    // 0x180d08b79: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8305;

    // 0x180d08b83: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8228;

    // 0x180d08b8e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8531;

    // 0x180d08b96: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8550;

    // 0x180d08bcc: mov r12, rcx
    r12 = v9577;

    // 0x180d08bd8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6777;

    // 0x180d08bde: or rax, qword ptr [rbp - 0x20]
    rax = v8769;

    // 0x180d08bec: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3692;

    // 0x180d08bf3: imul rcx, rdx
    rcx = t200;

    // 0x180d08bfb: add rcx, rdx
    rcx = v9739;

    // 0x180d08c10: mov rax, qword ptr [rbp - 0xc8]
    rax = v6280;

    // 0x180d08c29: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3705;

    // 0x180d08c30: lea rax, [rbx + r8]
    rax = v9778;

    // 0x180d08c34: mov r15, qword ptr [rbp - 0x68]
    r15 = v8038;

    // 0x180d08c38: imul r15, rax
    r15 = v9784;

    // 0x180d08c4d: add rdx, rbx
    rdx = v9798;

    // 0x180d08c57: sub rax, rdx
    rax = v9818;

    // 0x180d08c76: add r9, rbx
    r9 = v9798;

    // 0x180d08c79: mov r8, qword ptr [rbp - 0x100]
    r8 = v4496;

    // 0x180d08c80: add r8, rbx
    r8 = v9798;

    // 0x180d08c83: add r14, rbx
    r14 = v9798;

    // 0x180d08c86: mov rsi, r15
    rsi = v9788;

    // 0x180d08c8c: sub r9, rdx
    r9 = v9846;

    // 0x180d08c8f: mov rcx, r8
    rcx = v9856;

    // 0x180d08c92: sub rcx, rdx
    rcx = v9890;

    // 0x180d08c95: sub r14, rdx
    r14 = v9864;

    // 0x180d08c98: add rsi, rdx
    rsi = v9814;

    // 0x180d08c9b: mov r10, qword ptr [rbp - 0x38]
    r10 = v7236;

    // 0x180d08ca3: sub r9, rax
    r9 = v9882;

    // 0x180d08ca6: sub rcx, rax
    rcx = v9892;

    // 0x180d08ca9: sub r14, rax
    r14 = v9900;

    // 0x180d08cac: add rsi, rax
    rsi = v9918;

    // 0x180d08caf: mov r8, qword ptr [rbp - 0x28]
    r8 = v7307;

    // 0x180d08cb7: sub rcx, r9
    rcx = v9930;

    // 0x180d08cba: sub r14, r9
    r14 = v9938;

    // 0x180d08cbd: add rsi, r9
    rsi = v9956;

    // 0x180d08cc4: sub r14, rcx
    r14 = v9968;

    // 0x180d08cc7: add rsi, rcx
    rsi = v9984;

    // 0x180d08cce: add rsi, r14
    rsi = v10004;

    // 0x180d08ce7: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3718;

    // 0x180d08cee: imul rdx, rsi
    rdx = t201;

    // 0x180d08cf2: imul r11, rsi
    r11 = v10031;

    // 0x180d08d00: imul rax, r11
    rax = t202;

    // 0x180d08d04: add rax, rdx
    rax = t203;

    // 0x180d08d07: imul r11, rcx
    r11 = t204;

    // 0x180d08d15: imul rcx, rsi
    rcx = t205;

    // 0x180d08d23: imul rdx, rsi
    rdx = t206;

    // 0x180d08d27: add rcx, r11
    rcx = t207;

    // 0x180d08d2a: add rdx, r11
    rdx = t208;

    // 0x180d08d31: mov r9, r8
    r9 = v9954;

    // 0x180d08d34: add rax, rcx
    rax = v10047;

    // 0x180d08d37: sub rdx, rcx
    rdx = v10079;

    // 0x180d08d3f: add rdx, rax
    rdx = v10093;

    // 0x180d08d4a: mov rax, qword ptr [rbp - 0x1b8]
    rax = v2794;

    // 0x180d08d51: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3733;

    // 0x180d08d58: sub rcx, rax
    rcx = v10134;

    // 0x180d08d60: add rcx, rax
    rcx = v10132;

    // 0x180d08d7c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5663;

    // 0x180d08d83: imul rcx, r14
    rcx = v10169;

    // 0x180d08d87: mov r8, qword ptr [rbp - 0x118]
    r8 = v3547;

    // 0x180d08d9f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6633;

    // 0x180d08da7: add rcx, rax
    rcx = v10179;

    // 0x180d08db7: mov r15, qword ptr [rbp - 0x18]
    r15 = v6777;

    // 0x180d08dbf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7128;

    // 0x180d08dc9: sub rsi, rdx
    rsi = v10229;

    // 0x180d08dcc: mov r11, rsi
    r11 = v10237;

    // 0x180d08ddc: add rax, rdi
    rax = v10185;

    // 0x180d08ddf: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7862;

    // 0x180d08de3: sub rdi, rcx
    rdi = t209;

    // 0x180d08de6: add rax, rdx
    rax = v10257;

    // 0x180d08de9: sub rdi, rdx
    rdi = v10267;

    // 0x180d08dec: mov r13, r10
    r13 = v9916;

    // 0x180d08df3: add rax, rsi
    rax = v10275;

    // 0x180d08df6: sub rdi, rsi
    rdi = v10283;

    // 0x180d08e0a: add rax, rcx
    rax = v10297;

    // 0x180d08e0d: sub rdi, rcx
    rdi = v10305;

    // 0x180d08e1d: mov r11, qword ptr [rbp - 0x10]
    r11 = v7345;

    // 0x180d08e25: sub rdi, rcx
    rdi = v10335;

    // 0x180d08e32: add rdx, rdi
    rdx = t210;

    // 0x180d08e35: add rcx, rax
    rcx = v10327;

    // 0x180d08e45: mov r10, qword ptr [rbp - 0x40]
    r10 = v7975;

    // 0x180d08e4d: add rax, rdx
    rax = v10387;

    // 0x180d08e70: add rcx, rax
    rcx = v10426;

    // 0x180d08e8b: add rdx, rax
    rdx = v10442;

    // 0x180d08e92: add rdx, rcx
    rdx = v10444;

    // 0x180d08e9d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6593;

    // 0x180d08ea4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7227;

    // 0x180d08eab: sub rcx, rdx
    rcx = t211;

    // 0x180d08eb8: add rax, rcx
    rax = t212;

    // 0x180d08ebb: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7457;

    // 0x180d08ec2: add rcx, qword ptr [rbp - 0x90]
    rcx = t213;

    // 0x180d08ecd: sub rcx, rdx
    rcx = t214;

    // 0x180d08ed0: sub rcx, rax
    rcx = v10511;

    // 0x180d08ed3: mov rsi, rcx
    rsi = v10519;

    // 0x180d08ee0: add rcx, rsi
    rcx = t215;

    // 0x180d08ee6: add rdx, rax
    rdx = v10539;

    // 0x180d08efa: add rax, rcx
    rax = v10557;

    // 0x180d08f0f: imul rcx, r14
    rcx = v10588;

    // 0x180d08f1d: imul rdx, r14
    rdx = v10594;

    // 0x180d08f32: sub rdx, rax
    rdx = v10596;

    // 0x180d08f46: sub rdx, rsi
    rdx = v10614;

    // 0x180d08f5a: or r11, r9
    r11 = v10091;

    // 0x180d08f5d: sub rdx, r8
    rdx = v10636;

    // 0x180d08f60: mov r9, r8
    r9 = v10654;

    // 0x180d08f74: sub rdx, rdi
    rdx = v10665;

    // 0x180d08f88: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3575;

    // 0x180d08f8f: mov r10, qword ptr [rbp - 0x140]
    r10 = v8324;

    // 0x180d08fa0: add rax, rcx
    rax = v10590;

    // 0x180d08fa3: add rax, rsi
    rax = v10731;

    // 0x180d08fa6: add rax, r9
    rax = v10739;

    // 0x180d08fa9: add rax, rdi
    rax = v10747;

    // 0x180d08fac: add rax, r8
    rax = v10755;

    // 0x180d08fc6: pop rbp
    rbp = v2057;

    // 0x18082ce35: mov rbp, rsp
    rbp = v10802;

    // 0x18082ce3f: mov rax, qword ptr [r12]
    rax = v9579;

    // 0x18082ce4a: mov rax, qword ptr [r12 + 8]
    rax = v9592;

    // 0x18082ce56: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18082ce62: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18082ce6a: mov rsi, qword ptr [r12 + 0x198]
    rsi = v10401;

    // 0x18082ceb6: mov rcx, r14
    rcx = v10934;

    // 0x18082cec9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18082cedc: add rax, rdx
    rax = v10979;

    // 0x18082cedf: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8700;

    // 0x18082ceeb: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18082cefa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v8771;

    // 0x18082cf09: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v8918;

    // 0x18082cf18: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v9000;

    // 0x18082cf27: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v9197;

    // 0x18082cf36: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9425;

    // 0x18082cf45: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9553;

    // 0x18082cf54: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18082cf60: mov rcx, qword ptr [r12 + 0x138]
    rcx = v9749;

    // 0x18082cf6f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10008;

    // 0x18082cf7e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v10113;

    // 0x18082cfab: mov rcx, qword ptr [r12 + 0x190]
    rcx = v10148;

    // 0x18082cfd2: mov rdx, rcx
    rdx = v11192;

    // 0x18082cfd5: mov r11, rcx
    r11 = v11192;

    // 0x18082cfd8: xor rdx, rax
    rdx = v11194;

    // 0x18082cfdf: mov rcx, rdx
    rcx = v11207;

    // 0x18082cfe6: mov r10, rdx
    r10 = v11207;

    // 0x18082cffa: mov r8, r11
    r8 = v11198;

    // 0x18082cffd: xor r8, rdi
    r8 = v11236;

    // 0x18082d004: mov rcx, r8
    rcx = v11247;

    // 0x18082d00b: mov r9, r8
    r9 = v11247;

    // 0x18082d01c: mov rax, r10
    rax = v11283;

    // 0x18082d051: mov rsi, rax
    rsi = v11287;

    // 0x18082d077: mov r8, r11
    r8 = v11198;

    // 0x18082d081: mov r9, r11
    r9 = v11198;

    // 0x18082d084: xor r9, rax
    r9 = v11378;

    // 0x18082d08b: mov rcx, r9
    rcx = v11402;

    // 0x18082d092: mov r11, r9
    r11 = v11402;

    // 0x18082d0c5: or rcx, rdx
    rcx = v11358;

    // 0x18082d0d5: mov r9, r8
    r9 = v11380;

    // 0x18082d0d8: xor r9, rdx
    r9 = v11505;

    // 0x18082d0df: mov rcx, r9
    rcx = v11516;

    // 0x18082d0e6: mov r11, r9
    r11 = v11516;

    // 0x18082d128: imul rax, rcx
    rax = v11615;

    // 0x18082d141: add r10, rdi
    r10 = v11656;

    // 0x18082d152: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10865;

    // 0x18082d1aa: mov r8, rcx
    r8 = v11784;

    // 0x18082d22e: add rax, rdx
    rax = v11994;

    // 0x18082d271: mov r12, rax
    r12 = v12011;

    // 0x18082d3ba: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11679;

    // 0x18082d444: imul rbx, qword ptr [rbp - 0xf8]
    rbx = t216;

    // 0x18082d450: sub rbx, r10
    rbx = t217;

    // 0x18082d453: mov r9, qword ptr [rbp - 0x70]
    r9 = v10930;

    // 0x18082d46f: mov r8, qword ptr [rbp - 0x38]
    r8 = v11099;

    // 0x18082d473: lea rsi, [rdx + r8]
    rsi = v12888;

    // 0x18082d481: and rsi, rdi
    rsi = t218;

    // 0x18082d484: shr r8, 0x25
    r8 = t219;

    // 0x18082d48b: adc r8d, 0
    r8 = t220;

    // 0x18082d48f: shl r8, 0x25
    r8 = t221;

    // 0x18082d493: sub rsi, r10
    rsi = t222;

    // 0x18082d496: add rsi, r8
    rsi = t223;

    // 0x18082d4b9: setb r8b
    r8 = t224;

    // 0x18082d4c0: sbb r8b, 0
    r8 = t224;

    // 0x18082d4c4: shl r8b, 6
    r8 = t224;

    // 0x18082d4ce: mov rdi, qword ptr [rbp - 8]
    rdi = v11767;

    // 0x18082d59a: mov r10, qword ptr [rbp - 8]
    r10 = v11767;

    // 0x18082d5fe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10865;

    // 0x18082d616: mov r9, qword ptr [rbp - 0x70]
    r9 = v10930;

    // 0x18082d655: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11311;

    // 0x18082d669: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11597;

    // 0x18082d66d: imul rcx, rdx
    rcx = v13692;

    // 0x18082d69c: add r15, rdi
    r15 = v13749;

    // 0x18082d6a6: mov rbx, rdi
    rbx = v13769;

    // 0x18082d6ac: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11177;

    // 0x18082d6b3: mov r9, rcx
    r9 = v13781;

    // 0x18082d6dc: add rdx, rcx
    rdx = v13828;

    // 0x18082d6f5: imul rdi, qword ptr [rbp - 0xf0]
    rdi = t225;

    // 0x18082d701: xor dil, 1
    rdi = t226;

    // 0x18082d705: movzx edi, dil
    rdi = t227;

    // 0x18082d710: and edi, 1
    rdi = t228;

    // 0x18082d73f: mov r13, rax
    r13 = v13606;

    // 0x18082d749: mov rcx, r13
    rcx = v13980;

    // 0x18082d750: mov r12, r13
    r12 = v13980;

    // 0x18082d76e: mov r11, rax
    r11 = v13606;

    // 0x18082d778: mov rcx, r11
    rcx = v14038;

    // 0x18082d77f: mov r13, r11
    r13 = v14038;

    // 0x18082d7aa: mov r8, rax
    r8 = v13606;

    // 0x18082d7b4: mov rcx, r8
    rcx = v14105;

    // 0x18082d7bb: mov r13, r8
    r13 = v14105;

    // 0x18082d7ed: mov rcx, rax
    rcx = v14170;

    // 0x18082d7f4: mov r13, rax
    r13 = v14170;

    // 0x18082d833: mov rax, qword ptr [rbp - 0x38]
    rax = v13857;

    // 0x18082d837: and eax, ecx
    rax = t229;

    // 0x18082d839: movzx ecx, al
    rcx = t230;

    // 0x18082d83c: or rcx, rdi
    rcx = t231;

    // 0x18082d83f: imul rdx, rcx
    rdx = t232;

    // 0x18082d843: add rdx, rbx
    rdx = t233;

    // 0x18082d846: mov r12, qword ptr [rbp - 0x70]
    r12 = v10930;

    // 0x18082d852: mov rax, qword ptr [rbp - 0xc8]
    rax = v11177;

    // 0x18082d880: add r11, r9
    r11 = v14371;

    // 0x18082d883: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10863;

    // 0x18082d894: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10865;

    // 0x18082d8e5: imul r11, rcx
    r11 = t234;

    // 0x18082d8e9: imul rdx, rcx
    rdx = t235;

    // 0x18082d8ed: imul r8, rcx
    r8 = t236;

    // 0x18082d8f1: imul rsi, rcx
    rsi = t237;

    // 0x18082d8f5: add r11, rbx
    r11 = t238;

    // 0x18082d8f8: add rdx, rbx
    rdx = t239;

    // 0x18082d8fb: mov r14, rdx
    r14 = v14504;

    // 0x18082d8fe: add r8, rbx
    r8 = t240;

    // 0x18082d901: mov r13, r8
    r13 = v14514;

    // 0x18082d904: add rsi, rbx
    rsi = t241;

    // 0x18082d907: mov rbx, rsi
    rbx = v14524;

    // 0x18082d914: mov rax, qword ptr [rbp - 0xd0]
    rax = v11198;

    // 0x18082d91b: xor rax, rsi
    rax = v14534;

    // 0x18082d922: mov rcx, rax
    rcx = v14545;

    // 0x18082d929: mov rdx, rax
    rdx = v14545;

    // 0x18082d936: mov r9, rdx
    r9 = v14574;

    // 0x18082d943: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11021;

    // 0x18082d94a: mov rdi, r8
    rdi = v14585;

    // 0x18082d94d: xor rdi, rax
    rdi = v14583;

    // 0x18082d954: mov rcx, rdi
    rcx = v14596;

    // 0x18082d95b: mov rdx, rdi
    rdx = v14596;

    // 0x18082d985: mov rdi, r8
    rdi = v14585;

    // 0x18082d988: xor rdi, rax
    rdi = v14658;

    // 0x18082d98f: mov rcx, rdi
    rcx = v14669;

    // 0x18082d996: mov rsi, rdi
    rsi = v14669;

    // 0x18082d9b4: mov rdi, r8
    rdi = v14585;

    // 0x18082d9b7: mov r10, r8
    r10 = v14585;

    // 0x18082d9ba: xor rdi, rax
    rdi = v14716;

    // 0x18082d9c1: mov rcx, rdi
    rcx = v14729;

    // 0x18082d9c8: mov r8, rdi
    r8 = v14729;

    // 0x18082da22: imul rsi, qword ptr [rbp - 0x50]
    rsi = v14845;

    // 0x18082da3a: mov r8, r10
    r8 = v14720;

    // 0x18082da3d: xor r8, rax
    r8 = v14873;

    // 0x18082da44: mov rcx, r8
    rcx = v14884;

    // 0x18082da4b: mov r9, r8
    r9 = v14884;

    // 0x18082da6c: mov rax, qword ptr [rbp - 0x40]
    rax = v13653;

    // 0x18082da74: mov r8, qword ptr [rbp - 8]
    r8 = v13591;

    // 0x18082da86: mov r13, qword ptr [rax + r15]
    r13 = v11711;

    // 0x18082da94: mov r9, rax
    r9 = v14962;

    // 0x18082daa5: mov rdi, r10
    rdi = v14720;

    // 0x18082daa8: xor rdi, rax
    rdi = v14982;

    // 0x18082daaf: mov rcx, rdi
    rcx = v14993;

    // 0x18082dab6: mov r8, rdi
    r8 = v14993;

    // 0x18082dad1: mov rax, r8
    rax = v15033;

    // 0x18082dae8: add rbx, rsi
    rbx = v14853;

    // 0x18082daf5: mov rsi, r13
    rsi = v14956;

    // 0x18082daf8: xor rsi, rax
    rsi = v15083;

    // 0x18082daff: mov rcx, rsi
    rcx = v15094;

    // 0x18082db06: mov rdx, rsi
    rdx = v15094;

    // 0x18082db1a: mov r8, r13
    r8 = v14956;

    // 0x18082db1d: xor r8, rdi
    r8 = v15123;

    // 0x18082db24: mov rcx, r8
    rcx = v15134;

    // 0x18082db2b: mov r9, r8
    r9 = v15134;

    // 0x18082db53: mov rdi, r15
    rdi = v15194;

    // 0x18082db89: mov rsi, r13
    rsi = v14956;

    // 0x18082db8c: xor rsi, rax
    rsi = v15256;

    // 0x18082db93: mov rcx, rsi
    rcx = v15267;

    // 0x18082db9a: mov r8, rsi
    r8 = v15267;

    // 0x18082dbcd: mov rsi, r13
    rsi = v14956;

    // 0x18082dbd0: xor rsi, rax
    rsi = v15340;

    // 0x18082dbd7: mov rcx, rsi
    rcx = v15351;

    // 0x18082dbde: mov r8, rsi
    r8 = v15351;

    // 0x18082dc11: mov rsi, r13
    rsi = v14956;

    // 0x18082dc14: xor rsi, rax
    rsi = v15424;

    // 0x18082dc1b: mov rcx, rsi
    rcx = v15435;

    // 0x18082dc22: mov r8, rsi
    r8 = v15435;

    // 0x18082dc3d: mov rax, r8
    rax = v15475;

    // 0x18082dc43: sub rax, rdi
    rax = v15495;

    // 0x18082dc53: add rdi, rbx
    rdi = v15075;

    // 0x18082dc60: mov r9, r13
    r9 = v14956;

    // 0x18082dc63: xor r9, r10
    r9 = v15529;

    // 0x18082dc6a: mov rcx, r9
    rcx = v15540;

    // 0x18082dc71: mov rsi, r9
    rsi = v15540;

    // 0x18082dc85: mov rdx, r13
    rdx = v14956;

    // 0x18082dc88: xor rdx, rbx
    rdx = v15569;

    // 0x18082dc8f: mov rcx, rdx
    rcx = v15580;

    // 0x18082dc96: mov rax, rdx
    rax = v15580;

    // 0x18082dcc9: mov r14, r8
    r14 = v15513;

    // 0x18082dcd6: add rdi, r14
    rdi = v15521;

    // 0x18082dcff: add rdi, rdx
    rdi = v15689;

    // 0x18082dd24: mov rax, qword ptr [rbp - 0x68]
    rax = v14318;

    // 0x18082dd30: mov r11, qword ptr [rbp - 0x80]
    r11 = v14798;

    // 0x18082dd38: mov rax, qword ptr [rbp - 0x78]
    rax = v14813;

    // 0x18082dd59: mov r10, r13
    r10 = v14956;

    // 0x18082dd5c: xor r10, rax
    r10 = v15818;

    // 0x18082dd63: mov rcx, r10
    rcx = v15840;

    // 0x18082dd6a: mov r11, r10
    r11 = v15840;

    // 0x18082dd74: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13653;

    // 0x18082dd78: mov rbx, qword ptr [rbp - 0x88]
    rbx = v14828;

    // 0x18082ddb1: xor r13, rax
    r13 = v15916;

    // 0x18082ddb8: mov rcx, r13
    rcx = v15925;

    // 0x18082ddbf: mov r11, r13
    r11 = v15925;

    // 0x18082ddeb: mov r11, qword ptr [rbp - 0x30]
    r11 = v15707;

    // 0x18082ddff: sub r8, r14
    r8 = v15513;

    // 0x18082de02: sub r8, rdx
    r8 = v16031;

    // 0x18082de05: mov rax, qword ptr [rbp - 0x110]
    rax = v15760;

    // 0x18082de0c: sub r8, rax
    r8 = v16039;

    // 0x18082de16: add rdi, rax
    rdi = v16057;

    // 0x18082de20: mov rbx, rsi
    rbx = v16073;

    // 0x18082de30: add rdi, r8
    rdi = v16088;

    // 0x18082de33: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9708;

    // 0x18082de56: mov rax, qword ptr [rbp - 0x18]
    rax = v10863;

    // 0x18082de62: mov r9, qword ptr [rbp - 0x158]
    r9 = v10837;

    // 0x18082de69: sub r9, rsi
    r9 = t242;

    // 0x18082de76: lea rcx, [r9 + rax]
    rcx = t243;

    // 0x18082de7a: imul rcx, qword ptr [rbp - 0x50]
    rcx = v16148;

    // 0x18082de7f: add rdx, rcx
    rdx = t244;

    // 0x18082de82: sub r8, rdx
    r8 = t245;

    // 0x18082de8f: add rdi, r8
    rdi = t246;

    // 0x18082dea1: mov r15, qword ptr [rbp - 0x40]
    r15 = v13653;

    // 0x18082dea9: lea r8, [rsi + rcx]
    r8 = t247;

    // 0x18082dead: add r8, rdi
    r8 = v16192;

    // 0x18082deb0: sub rdx, r8
    rdx = t248;

    // 0x18082deb3: sub r9, rcx
    r9 = t249;

    // 0x18082deb6: sub r9, rdi
    r9 = v16210;

    // 0x18082deb9: add rdx, rax
    rdx = t250;

    // 0x18082debc: mov r8, rdx
    r8 = v16226;

    // 0x18082debf: mov r10, qword ptr [rbp - 0x98]
    r10 = v15206;

    // 0x18082deca: sub r9, r8
    r9 = v16218;

    // 0x18082decd: add r9, rax
    r9 = t251;

    // 0x18082dedd: add rcx, r13
    rcx = t252;

    // 0x18082dee0: add rcx, rdi
    rcx = v16268;

    // 0x18082dee3: sub rdx, r8
    rdx = v16226;

    // 0x18082dee6: add rcx, r8
    rcx = v16276;

    // 0x18082dee9: mov r8, qword ptr [rbp - 0x20]
    r8 = v15656;

    // 0x18082deed: mov rdi, r8
    rdi = v16300;

    // 0x18082def0: or rdi, r11
    rdi = v15997;

    // 0x18082def7: mov rax, r9
    rax = v16250;

    // 0x18082defa: mov rsi, r9
    rsi = v16250;

    // 0x18082df01: sub rdx, rsi
    rdx = v16284;

    // 0x18082df04: sub rax, rsi
    rax = v16322;

    // 0x18082df07: add rcx, rsi
    rcx = v16292;

    // 0x18082df0a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v15726;

    // 0x18082df15: sub rax, rdx
    rax = v16338;

    // 0x18082df18: add rcx, rdx
    rcx = v16346;

    // 0x18082df1f: add rcx, rax
    rcx = v16368;

    // 0x18082df27: mov rdx, r10
    rdx = v16236;

    // 0x18082df2a: mov rax, qword ptr [rbp - 0xe8]
    rax = v10850;

    // 0x18082df43: mov rsi, rdi
    rsi = v16409;

    // 0x18082df46: sub rsi, rax
    rsi = t253;

    // 0x18082df53: mov r14, r15
    r14 = v16186;

    // 0x18082df5a: add rcx, rsi
    rcx = t254;

    // 0x18082df6f: sub rdi, r8
    rdi = v16409;

    // 0x18082df72: imul rsi, rax
    rsi = t255;

    // 0x18082df76: add rsi, rdi
    rsi = v16457;

    // 0x18082df7d: mov r15, r11
    r15 = v15997;

    // 0x18082df80: add r8, rdi
    r8 = v16469;

    // 0x18082df83: sub rsi, rdi
    rsi = v16461;

    // 0x18082df86: add rdx, rax
    rdx = v16401;

    // 0x18082df89: add rdx, r8
    rdx = v16491;

    // 0x18082df8c: sub rcx, r8
    rcx = v16431;

    // 0x18082df93: mov r11, r9
    r11 = v16354;

    // 0x18082df96: add rdx, rsi
    rdx = v16499;

    // 0x18082df99: sub rcx, rsi
    rcx = v16507;

    // 0x18082df9c: mov r9, rbx
    r9 = v16084;

    // 0x18082dfa7: add rcx, rdx
    rcx = v16521;

    // 0x18082dfaf: mov rbx, r12
    rbx = v16104;

    // 0x18082dfb2: mov rcx, qword ptr [rbp - 0x160]
    rcx = v11365;

    // 0x18082dfb9: or rcx, qword ptr [rbp - 0x150]
    rcx = v11580;

    // 0x18082dfc0: mov rax, qword ptr [rbp - 0xc0]
    rax = v11476;

    // 0x18082dfc7: mov r8, qword ptr [rbp - 8]
    r8 = v14962;

    // 0x18082dfcb: or rax, r8
    rax = v16586;

    // 0x18082dfce: or rax, rcx
    rax = v16577;

    // 0x18082dfd8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14956;

    // 0x18082dfdf: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10995;

    // 0x18082dfe6: sub rcx, rdi
    rcx = t256;

    // 0x18082dfed: add rdi, rcx
    rdi = v16615;

    // 0x18082dffe: mov rax, r14
    rax = v16425;

    // 0x18082e001: sub rdx, rdi
    rdx = t257;

    // 0x18082e004: mov rsi, rdx
    rsi = v16645;

    // 0x18082e007: mov r14, r10
    r14 = v16236;

    // 0x18082e00e: add rdi, rsi
    rdi = v16629;

    // 0x18082e011: add rcx, rsi
    rcx = v16657;

    // 0x18082e014: sub rdx, rsi
    rdx = v16645;

    // 0x18082e01a: mov rsi, rcx
    rsi = v16685;

    // 0x18082e022: add rdi, rsi
    rdi = v16661;

    // 0x18082e025: sub rdx, rsi
    rdx = v16677;

    // 0x18082e028: sub rcx, rsi
    rcx = v16685;

    // 0x18082e02f: mov r12, r11
    r12 = v16519;

    // 0x18082e032: add rdi, rdx
    rdi = v16699;

    // 0x18082e035: sub rcx, rdx
    rcx = v16715;

    // 0x18082e03c: add rcx, rdi
    rcx = v16729;

    // 0x18082e04d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10865;

    // 0x18082e09a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11008;

    // 0x18082e0a1: sub rdx, rcx
    rdx = t258;

    // 0x18082e0a4: imul rdx, qword ptr [rbp - 0x50]
    rdx = v16880;

    // 0x18082e0b7: lea rsi, [rdx + rcx]
    rsi = t259;

    // 0x18082e0bb: sub rdi, rdx
    rdi = t260;

    // 0x18082e0c2: mov r10, r8
    r10 = v16586;

    // 0x18082e0c5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13857;

    // 0x18082e0c9: sub rcx, rsi
    rcx = t261;

    // 0x18082e0da: sub rdx, rsi
    rdx = t262;

    // 0x18082e0ea: sub r8, rsi
    r8 = t263;

    // 0x18082e0ed: add rsi, rdi
    rsi = v16898;

    // 0x18082e0f0: sub rcx, rdi
    rcx = v16916;

    // 0x18082e0f3: sub rdx, rdi
    rdx = v16930;

    // 0x18082e0f6: sub r8, rdi
    r8 = v16947;

    // 0x18082e0f9: mov rdi, rcx
    rdi = v16963;

    // 0x18082e100: mov r13, r14
    r13 = v16655;

    // 0x18082e103: sub rdx, rdi
    rdx = v16971;

    // 0x18082e106: mov r9, rdx
    r9 = v16995;

    // 0x18082e109: mov rbx, qword ptr [rbp - 0x20]
    rbx = v15656;

    // 0x18082e111: sub r8, rdi
    r8 = v16979;

    // 0x18082e114: sub r8, r9
    r8 = v17011;

    // 0x18082e121: add r11, r8
    r11 = t264;

    // 0x18082e124: add rsi, rdi
    rsi = v16955;

    // 0x18082e12f: add r9, rdi
    r9 = v16989;

    // 0x18082e132: sub rcx, r9
    rcx = v16963;

    // 0x18082e135: sub rcx, r11
    rcx = v17059;

    // 0x18082e138: add rsi, r8
    rsi = v17037;

    // 0x18082e13b: sub rdx, r8
    rdx = v16995;

    // 0x18082e13e: mov rax, r12
    rax = v16727;

    // 0x18082e145: add rsi, rcx
    rsi = v17075;

    // 0x18082e148: sub rdx, rcx
    rdx = v17083;

    // 0x18082e14b: mov r14, qword ptr [rbp - 0x68]
    r14 = v16084;

    // 0x18082e153: add rdx, rsi
    rdx = v17097;

    // 0x18082e156: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13065;

    // 0x18082e15d: mov r11, qword ptr [rbp - 0x118]
    r11 = v13407;

    // 0x18082e167: mov rdi, rcx
    rdi = v17131;

    // 0x18082e16a: mov r9, rcx
    r9 = v17131;

    // 0x18082e16d: sub rdi, qword ptr [rbp - 0x120]
    rdi = v17139;

    // 0x18082e174: mov rsi, r10
    rsi = v16912;

    // 0x18082e177: mov r10, qword ptr [rbp - 0xa8]
    r10 = v11021;

    // 0x18082e190: add rcx, r10
    rcx = v17153;

    // 0x18082e19d: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9708;

    // 0x18082e1ce: sub r9, r10
    r9 = v17230;

    // 0x18082e1d5: or r8, rdi
    r8 = v17221;

    // 0x18082e205: or r8, rdi
    r8 = v17221;

    // 0x18082e216: add rdx, r9
    rdx = v17258;

    // 0x18082e219: add rsi, r9
    rsi = v17264;

    // 0x18082e21c: add rdi, r9
    rdi = v17286;

    // 0x18082e21f: mov r8, rdx
    r8 = v17290;

    // 0x18082e226: add rcx, r8
    rcx = v17316;

    // 0x18082e229: sub rsi, r8
    rsi = v17298;

    // 0x18082e22c: mov r9, rsi
    r9 = v17328;

    // 0x18082e233: sub rdi, r8
    rdi = v17306;

    // 0x18082e236: sub rdi, r9
    rdi = v17342;

    // 0x18082e241: add r9, r8
    r9 = v17316;

    // 0x18082e244: sub rdx, r9
    rdx = v17290;

    // 0x18082e247: sub rdx, rdi
    rdx = v17372;

    // 0x18082e24a: add rcx, r11
    rcx = v17362;

    // 0x18082e24d: sub rsi, r11
    rsi = v17328;

    // 0x18082e254: add rcx, rdx
    rcx = v17404;

    // 0x18082e257: sub rsi, rdx
    rsi = v17396;

    // 0x18082e25a: mov r10, r14
    r10 = v17113;

    // 0x18082e261: add rsi, rcx
    rsi = v17408;

    // 0x18082e26c: mov r15, r12
    r15 = v17190;

    // 0x18082e279: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11198;

    // 0x18082e280: mov rdi, r8
    rdi = v17453;

    // 0x18082e283: xor rdi, rdx
    rdi = v17451;

    // 0x18082e28a: mov rcx, rdi
    rcx = v17464;

    // 0x18082e291: mov rsi, rdi
    rsi = v17464;

    // 0x18082e2a8: xor r8, rdi
    r8 = v17500;

    // 0x18082e2af: mov rcx, r8
    rcx = v17509;

    // 0x18082e2b6: mov r9, r8
    r9 = v17509;

    // 0x18082e327: mov r12, qword ptr [rbp - 0x40]
    r12 = v13653;

    // 0x18082e32f: sub rcx, rdx
    rcx = v17577;

    // 0x18082e342: add rcx, qword ptr [rbp - 0x170]
    rcx = t265;

    // 0x18082e349: mov r9, rdi
    r9 = v17638;

    // 0x18082e34c: mov r11, r13
    r11 = v16993;

    // 0x18082e353: sub rcx, r9
    rcx = v17646;

    // 0x18082e356: add rcx, r8
    rcx = t266;

    // 0x18082e359: add rdx, rsi
    rdx = v17571;

    // 0x18082e35c: sub rdi, r9
    rdi = v17638;

    // 0x18082e35f: add rdx, r9
    rdx = v17678;

    // 0x18082e362: mov rsi, rcx
    rsi = v17670;

    // 0x18082e365: mov r14, qword ptr [rbp - 0x18]
    r14 = v16304;

    // 0x18082e36d: sub rdi, rsi
    rdi = v17686;

    // 0x18082e370: sub rcx, rsi
    rcx = v17670;

    // 0x18082e373: add rdx, rsi
    rdx = v17694;

    // 0x18082e376: mov r13, rax
    r13 = v17091;

    // 0x18082e37d: sub rcx, rdi
    rcx = v17718;

    // 0x18082e380: add rdx, rdi
    rdx = v17726;

    // 0x18082e394: add rsi, rcx
    rsi = v17758;

    // 0x18082e39e: mov rsi, qword ptr [rbp - 8]
    rsi = v14962;

    // 0x18082e3a2: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11047;

    // 0x18082e3c9: add rcx, rdi
    rcx = v17791;

    // 0x18082e3cc: mov rsi, rdx
    rsi = v17805;

    // 0x18082e3cf: sub rsi, rdi
    rsi = t267;

    // 0x18082e3e0: add rsi, rdi
    rsi = t268;

    // 0x18082e3e3: mov rdi, rsi
    rdi = v17833;

    // 0x18082e3ea: add rcx, rdi
    rcx = v17809;

    // 0x18082e3ed: sub rdx, rdi
    rdx = v17805;

    // 0x18082e3f0: sub rsi, rdi
    rsi = v17833;

    // 0x18082e3f3: mov rdi, rdx
    rdi = v17855;

    // 0x18082e3fa: add rcx, rdi
    rcx = v17847;

    // 0x18082e3fd: sub rsi, rdi
    rsi = v17863;

    // 0x18082e400: sub rdx, rdi
    rdx = v17855;

    // 0x18082e407: add rcx, rsi
    rcx = v17877;

    // 0x18082e40a: sub rdx, rsi
    rdx = v17893;

    // 0x18082e411: add rdx, rcx
    rdx = v17905;

    // 0x18082e425: imul rsi, qword ptr [rbp - 0xe8]
    rsi = t269;

    // 0x18082e43b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v11060;

    // 0x18082e442: sub rcx, r9
    rcx = t270;

    // 0x18082e445: mov rdi, rcx
    rdi = v17958;

    // 0x18082e44c: mov rbx, r11
    rbx = v17656;

    // 0x18082e459: imul r11, r9
    r11 = t271;

    // 0x18082e45d: sub r11, rdi
    r11 = v17976;

    // 0x18082e460: mov rax, qword ptr [rbp - 0x20]
    rax = v15656;

    // 0x18082e464: mov r8, rax
    r8 = v17988;

    // 0x18082e46b: lea rdx, [rdi + r9]
    rdx = v17956;

    // 0x18082e46f: add rdi, r8
    rdi = v17992;

    // 0x18082e472: sub rsi, rdi
    rsi = v17946;

    // 0x18082e475: sub rsi, r9
    rsi = t272;

    // 0x18082e478: sub rcx, rdi
    rcx = v17958;

    // 0x18082e47b: mov r14, qword ptr [rbp - 0x30]
    r14 = v15707;

    // 0x18082e483: add r8, rsi
    r8 = v18032;

    // 0x18082e486: sub rcx, rsi
    rcx = v18022;

    // 0x18082e489: add rdx, r8
    rdx = v17996;

    // 0x18082e48c: mov rsi, r11
    rsi = v17980;

    // 0x18082e48f: sub rsi, r8
    rsi = v18060;

    // 0x18082e496: add rdx, rcx
    rdx = v18052;

    // 0x18082e499: sub rsi, rcx
    rsi = v18062;

    // 0x18082e4a0: add rsi, rdx
    rsi = v18074;

    // 0x18082e4b8: mov r9, qword ptr [rbp - 0x100]
    r9 = v11073;

    // 0x18082e4bf: sub rcx, r9
    rcx = v18115;

    // 0x18082e4c2: mov rsi, rcx
    rsi = v18121;

    // 0x18082e4c9: add r9, rsi
    r9 = v18131;

    // 0x18082e4da: sub rdx, r9
    rdx = v18145;

    // 0x18082e4ef: sub r8, r9
    r8 = v18163;

    // 0x18082e4f2: mov r11, r9
    r11 = v18135;

    // 0x18082e4f5: sub r8, rax
    r8 = v18167;

    // 0x18082e500: add rax, rsi
    rax = v18131;

    // 0x18082e503: sub rcx, rax
    rcx = v18121;

    // 0x18082e506: sub rcx, r8
    rcx = v18199;

    // 0x18082e509: add r11, r9
    r11 = v18189;

    // 0x18082e50c: sub rdx, r9
    rdx = v18149;

    // 0x18082e513: add r11, rcx
    r11 = v18231;

    // 0x18082e516: sub rdx, rcx
    rdx = v18223;

    // 0x18082e51d: add rdx, r11
    rdx = v18235;

    // 0x18082e53c: mov rax, qword ptr [rbp - 0x10]
    rax = v10865;

    // 0x18082e550: or sil, byte ptr [rbp - 0x140]
    rsi = t273;

    // 0x18082e56f: mov r14, qword ptr [rbp - 0x18]
    r14 = v16304;

    // 0x18082e579: or bl, sil
    rbx = t273;

    // 0x18082e57c: movzx r8d, bl
    r8 = t274;

    // 0x18082e580: mov edi, r8d
    rdi = t274;

    // 0x18082e583: and edi, 1
    rdi = t275;

    // 0x18082e586: and edx, edi
    rdx = t276;

    // 0x18082e588: or edx, r10d
    rdx = t276;

    // 0x18082e58b: imul rdx, rcx
    rdx = t277;

    // 0x18082e599: mov r13, r12
    r13 = v17614;

    // 0x18082e5a0: add rdx, rcx
    rdx = t278;

    // 0x18082e5a3: mov r12, r15
    r12 = v17449;

    // 0x18082e5ad: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11198;

    // 0x18082e5b4: mov rax, qword ptr [rbp - 0xe0]
    rax = v14956;

    // 0x18082e5bb: sub rax, rcx
    rax = v18433;

    // 0x18082e5be: mov r15, qword ptr [rbp - 0x98]
    r15 = v15206;

    // 0x18082e5c5: or r14, r15
    r14 = v18443;

    // 0x18082e5c8: or r14, r10
    r14 = v17424;

    // 0x18082e5cf: add r14, rcx
    r14 = v18431;

    // 0x18082e5da: movzx ecx, sil
    rcx = t279;

    // 0x18082e5de: and ecx, dword ptr [rbp - 0x48]
    rcx = t280;

    // 0x18082e5e1: and edi, ecx
    rdi = t281;

    // 0x18082e5f7: mov rsi, qword ptr [rbp - 0x188]
    rsi = v11112;

    // 0x18082e5fe: sub rdx, rsi
    rdx = t282;

    // 0x18082e608: add rdx, rsi
    rdx = v18515;

    // 0x18082e61d: mov rsi, qword ptr [rbp - 0x190]
    rsi = v11125;

    // 0x18082e628: mov rax, qword ptr [rbp - 0x90]
    rax = v16823;

    // 0x18082e632: mov r11, qword ptr [rbp - 0x50]
    r11 = v11597;

    // 0x18082e636: imul r11, rsi
    r11 = v18565;

    // 0x18082e654: add r14, rbx
    r14 = v18593;

    // 0x18082e657: add rbx, r11
    rbx = v18575;

    // 0x18082e65d: sub rdx, rax
    rdx = v18559;

    // 0x18082e66e: sub r11, rax
    r11 = v18633;

    // 0x18082e674: mov rax, rdx
    rax = v18623;

    // 0x18082e67b: add r14, rax
    r14 = v18655;

    // 0x18082e67e: sub r11, rax
    r11 = v18637;

    // 0x18082e681: mov rbx, r11
    rbx = v18667;

    // 0x18082e689: sub rsi, rax
    rsi = v18645;

    // 0x18082e68c: sub rsi, rbx
    rsi = v18681;

    // 0x18082e698: add rbx, rax
    rbx = v18655;

    // 0x18082e69b: sub rdx, rbx
    rdx = v18623;

    // 0x18082e69e: sub rdx, rsi
    rdx = v18711;

    // 0x18082e6a1: add r14, r15
    r14 = v18701;

    // 0x18082e6a4: sub r11, r15
    r11 = v18667;

    // 0x18082e6af: add r14, rdx
    r14 = v18743;

    // 0x18082e6b2: sub r11, rdx
    r11 = v18735;

    // 0x18082e6b9: add r11, r14
    r11 = v18747;

    // 0x18082e6d2: mov rdx, qword ptr [rbp - 0x198]
    rdx = v11138;

    // 0x18082e6d9: sub rax, rdx
    rax = t283;

    // 0x18082e6e0: add rax, rdx
    rax = v18792;

    // 0x18082e6f4: and esi, dword ptr [rbp - 0x38]
    rsi = t284;

    // 0x18082e703: and r8d, edx
    r8 = t285;

    // 0x18082e710: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v11151;

    // 0x18082e717: mov rcx, r10
    rcx = v18898;

    // 0x18082e728: mov rax, rcx
    rax = v18902;

    // 0x18082e73c: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v11164;

    // 0x18082e74b: add rsi, rdx
    rsi = v18911;

    // 0x18082e74e: add rsi, r9
    rsi = v18917;

    // 0x18082e751: add rax, r10
    rax = v18898;

    // 0x18082e775: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11177;

    // 0x18082e77c: sub rax, rcx
    rax = v18987;

    // 0x18082e783: add rax, rcx
    rax = v18991;

    // 0x18082e78e: mov rcx, qword ptr [rbp - 0x138]
    rcx = v14629;

    // 0x18082e795: mov rax, qword ptr [rbp - 0xb8]
    rax = v10824;

    // 0x18082e7b1: mov r11, qword ptr [rbp - 8]
    r11 = v14962;

    // 0x18082e7b9: add rcx, rax
    rcx = v19024;

    // 0x18082e7c6: mov r8, rdx
    r8 = v19065;

    // 0x18082e7cc: mov r10, qword ptr [rbp - 0x98]
    r10 = v15206;

    // 0x18082e7d7: add rcx, r8
    rcx = v19057;

    // 0x18082e7da: mov rsi, qword ptr [rbp - 0x130]
    rsi = v15475;

    // 0x18082e7fb: mov r15, qword ptr [rbp - 0x50]
    r15 = v11597;

    // 0x18082e7ff: imul r9, r15
    r9 = v19111;

    // 0x18082e814: sub r9, rsi
    r9 = v19115;

    // 0x18082e829: sub r9, rbx
    r9 = v19133;

    // 0x18082e83a: mov r12, qword ptr [rbp - 0x20]
    r12 = v15656;

    // 0x18082e846: add rcx, r12
    rcx = v19083;

    // 0x18082e856: mov r10, qword ptr [rbp - 0x30]
    r10 = v15707;

    // 0x18082e85e: add rcx, r13
    rcx = v19171;

    // 0x18082e864: add rax, qword ptr [rbp - 0x10]
    rax = v19028;

    // 0x18082e868: add rax, r8
    rax = v19211;

    // 0x18082e86b: sub rdi, r12
    rdi = v19103;

    // 0x18082e86e: add rax, r12
    rax = v19219;

    // 0x18082e871: sub rdi, r13
    rdi = v19227;

    // 0x18082e874: add rax, r13
    rax = v19235;

    // 0x18082e877: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15726;

    // 0x18082e882: sub rdi, rdx
    rdi = v19243;

    // 0x18082e885: add rax, rdx
    rax = v19251;

    // 0x18082e895: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16084;

    // 0x18082e89d: add rcx, rdi
    rcx = v19283;

    // 0x18082e8a0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9708;

    // 0x18082e8eb: imul rax, r15
    rax = v19360;

    // 0x18082e8f6: sub r9, r14
    r9 = v19149;

    // 0x18082e911: sub r9, rcx
    r9 = v19374;

    // 0x18082e91b: sub r9, r11
    r9 = v19404;

    // 0x18082e92f: add rsi, rax
    rsi = v19366;

    // 0x18082e932: add rsi, rbx
    rsi = v19446;

    // 0x18082e935: add rsi, r14
    rsi = v19454;

    // 0x18082e938: add rsi, rcx
    rsi = v19462;

    // 0x18082e93b: add rsi, r11
    rsi = v19470;

    // 0x18082e93e: add rsi, r9
    rsi = v19478;

    // 0x18082e959: pop rbp
    rbp = v10797;

    // 0x18133d656: mov rbp, rsp
    rbp = v19525;

    // 0x18133d659: sub rsp, 0x360
    rsp = 0x7fff001fead0;

    // 0x18133d66c: mov rax, qword ptr [r12]
    rax = v16096;

    // 0x18133d683: mov rax, qword ptr [r12 + 0x38]
    rax = v16554;

    // 0x18133d68f: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18133d697: mov r10, qword ptr [r12 + 0x198]
    r10 = v19297;

    // 0x18133d6b1: mov rdi, rdx
    rdi = v19620;

    // 0x18133d6d3: mov rcx, r9
    rcx = v19657;

    // 0x18133d6e6: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18133d6f9: add rax, rdx
    rax = v19702;

    // 0x18133d6fc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v16749;

    // 0x18133d708: mov rcx, qword ptr [r12 + 0x80]
    rcx = v17119;

    // 0x18133d717: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v17770;

    // 0x18133d726: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v18094;

    // 0x18133d735: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v18255;

    // 0x18133d741: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v18410;

    // 0x18133d76e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18767;

    // 0x18133d77d: mov rcx, qword ptr [r12 + 0x188]
    rcx = v18955;

    // 0x18133d78c: mov rcx, qword ptr [r12 + 0x180]
    rcx = v18947;

    // 0x18133d7b3: mov rsi, rbx
    rsi = v19863;

    // 0x18133d7b6: xor rsi, rdx
    rsi = v19865;

    // 0x18133d7bd: mov rcx, rsi
    rcx = v19876;

    // 0x18133d7c4: mov rax, rsi
    rax = v19876;

    // 0x18133d7df: mov rsi, rbx
    rsi = v19863;

    // 0x18133d7e2: xor rsi, rdx
    rsi = v19916;

    // 0x18133d7e9: mov rcx, rsi
    rcx = v19927;

    // 0x18133d7f0: mov rdi, rsi
    rdi = v19927;

    // 0x18133d804: mov r8, rdi
    r8 = v19963;

    // 0x18133d811: mov rsi, rbx
    rsi = v19863;

    // 0x18133d814: xor rsi, rdx
    rsi = v19976;

    // 0x18133d81b: mov rcx, rsi
    rcx = v19987;

    // 0x18133d822: mov rdi, rsi
    rdi = v19987;

    // 0x18133d829: shr rdi, cl
    rdi = v20002;

    // 0x18133d843: mov r14, r8
    r14 = v19974;

    // 0x18133d87f: mov r15, r11
    r15 = v19599;

    // 0x18133d88b: or r8, rcx
    r8 = v20018;

    // 0x18133d89c: mov r10, rbx
    r10 = v19863;

    // 0x18133d89f: xor r10, r8
    r10 = v20142;

    // 0x18133d8a6: mov rcx, r10
    rcx = v20153;

    // 0x18133d8ad: mov r11, r10
    r11 = v20153;

    // 0x18133d8e2: imul rsi, rcx
    rsi = v20118;

    // 0x18133d8f4: add rax, rdx
    rax = v20260;

    // 0x18133d90a: mov r9, rbx
    r9 = v19863;

    // 0x18133d91f: mov rax, rbx
    rax = v19863;

    // 0x18133d929: mov rsi, rax
    rsi = v20310;

    // 0x18133d946: mov rcx, rsi
    rcx = v20360;

    // 0x18133d950: mov rcx, rbx
    rcx = v19863;

    // 0x18133d961: mov r8, rcx
    r8 = v20380;

    // 0x18133d997: mov rdx, r8
    rdx = v20480;

    // 0x18133d9ae: mov rdx, r9
    rdx = v20286;

    // 0x18133d9b1: mov r11, r9
    r11 = v20286;

    // 0x18133d9bc: mov r9, qword ptr [rbp - 0x40]
    r9 = v19601;

    // 0x18133d9f0: btr r14, 0x3f
    r14 = v20500;

    // 0x18133d9ff: mov rax, r10
    rax = v20282;

    // 0x18133da08: mov r8, rax
    r8 = v20634;

    // 0x18133da13: mov rax, r10
    rax = v20282;

    // 0x18133da1a: mov r9, rax
    r9 = v20673;

    // 0x18133da24: mov r14, r10
    r14 = v20282;

    // 0x18133daa1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v20310;

    // 0x18133dada: mov rdx, qword ptr [rbp - 0x38]
    rdx = v20380;

    // 0x18133db4b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v20286;

    // 0x18133db5a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v20282;

    // 0x18133db9e: mov rax, qword ptr [rbp - 0x60]
    rax = v20310;

    // 0x18133dbef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v20380;

    // 0x18133dc47: mov rax, qword ptr [rbp - 0x80]
    rax = v20906;

    // 0x18133dc4f: or r10, rax
    r10 = v21615;

    // 0x18133dc52: mov rax, qword ptr [rbp - 0xd0]
    rax = v20989;

    // 0x18133dc6a: or r10, rax
    r10 = v21631;

    // 0x18133dc75: btr r10, 0x3f
    r10 = v21647;

    // 0x18133dc7a: or r10, rax
    r10 = v21656;

    // 0x18133dc87: mov rsi, r10
    rsi = v21666;

    // 0x18133dc8a: xor rsi, rdx
    rsi = v21673;

    // 0x18133dc91: mov rcx, rsi
    rcx = v21684;

    // 0x18133dc98: mov rax, rsi
    rax = v21684;

    // 0x18133dcac: mov r8, r10
    r8 = v21666;

    // 0x18133dcaf: xor r8, rdi
    r8 = v21713;

    // 0x18133dcb6: mov rcx, r8
    rcx = v21724;

    // 0x18133dcbd: mov r9, r8
    r9 = v21724;

    // 0x18133dcef: mov rdi, r10
    rdi = v21666;

    // 0x18133dcf2: xor rdi, rsi
    rdi = v21791;

    // 0x18133dcf9: mov rcx, rdi
    rcx = v21802;

    // 0x18133dd00: mov r8, rdi
    r8 = v21802;

    // 0x18133dd2e: xor r10, rdi
    r10 = v21865;

    // 0x18133dd35: mov rcx, r10
    rcx = v21874;

    // 0x18133dd3c: mov rdx, r10
    rdx = v21874;

    // 0x18133dd78: mov r13, qword ptr [rbp - 0x1e8]
    r13 = v20214;

    // 0x18133dd8e: mov rcx, rsi
    rcx = v21990;

    // 0x18133dd91: mov rdx, qword ptr [rbp - 0x90]
    rdx = v20607;

    // 0x18133dda1: mov r10, qword ptr [rbp - 0x10]
    r10 = v19620;

    // 0x18133ddca: mov rax, rcx
    rax = v22032;

    // 0x18133ddd8: mov rdx, rcx
    rdx = v22032;

    // 0x18133dde5: mov rdx, rcx
    rdx = v22032;

    // 0x18133de07: mov rcx, rsi
    rcx = v21990;

    // 0x18133de0d: add r9, rax
    r9 = v22148;

    // 0x18133de10: mov rsi, qword ptr [rbp - 0x18]
    rsi = v19599;

    // 0x18133de21: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19601;

    // 0x18133de38: mov r12, rcx
    r12 = v22195;

    // 0x18133de48: mov rax, rdx
    rax = v22176;

    // 0x18133de5b: mov r15, rdx
    r15 = v22226;

    // 0x18133de68: mov rsi, rdi
    rsi = v22026;

    // 0x18133de6b: xor rsi, rdx
    rsi = v22236;

    // 0x18133de72: mov rcx, rsi
    rcx = v22247;

    // 0x18133de79: mov rbx, rsi
    rbx = v22247;

    // 0x18133de8d: mov r11, rdi
    r11 = v22026;

    // 0x18133de90: xor r11, r8
    r11 = v22276;

    // 0x18133de97: mov rcx, r11
    rcx = v22287;

    // 0x18133de9e: mov r14, r11
    r14 = v22287;

    // 0x18133ded0: mov rsi, rdi
    rsi = v22026;

    // 0x18133ded3: xor rsi, rdx
    rsi = v22355;

    // 0x18133deda: mov rcx, rsi
    rcx = v22366;

    // 0x18133dee1: mov r8, rsi
    r8 = v22366;

    // 0x18133df0c: mov r8, rdi
    r8 = v22026;

    // 0x18133df16: xor r8, rdx
    r8 = v22422;

    // 0x18133df1d: mov rcx, r8
    rcx = v22444;

    // 0x18133df24: mov r14, r8
    r14 = v22444;

    // 0x18133df45: imul r9, r10
    r9 = 0x0;

    // 0x18133df59: mov r15, r10
    r15 = v22020;

    // 0x18133df6e: xor rdi, r14
    rdi = v22552;

    // 0x18133df75: mov rcx, rdi
    rcx = v22561;

    // 0x18133df7c: mov r8, rdi
    r8 = v22561;

    // 0x18133dfa7: mov r8, rcx
    r8 = v22622;

    // 0x18133dfbb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v20286;

    // 0x18133dfbf: xor rsi, rdx
    rsi = v22642;

    // 0x18133dfc6: mov rcx, rsi
    rcx = v22653;

    // 0x18133dfcd: mov rbx, rsi
    rbx = v22653;

    // 0x18133dfed: mov rcx, rbx
    rcx = v22693;

    // 0x18133dff0: sub rcx, r11
    rcx = v22715;

    // 0x18133e000: imul rdx, r13
    rdx = v22727;

    // 0x18133e004: mov rdi, rdx
    rdi = v22735;

    // 0x18133e011: mov r10, qword ptr [rbp - 0x28]
    r10 = v19770;

    // 0x18133e015: mov r8, r10
    r8 = v22743;

    // 0x18133e018: xor r8, rsi
    r8 = v22741;

    // 0x18133e01f: mov rcx, r8
    rcx = v22754;

    // 0x18133e026: mov rdx, r8
    rdx = v22754;

    // 0x18133e030: add rdi, r11
    rdi = v22739;

    // 0x18133e044: mov r11, r10
    r11 = v22743;

    // 0x18133e047: xor r11, r8
    r11 = v22802;

    // 0x18133e04e: mov rcx, r11
    rcx = v22813;

    // 0x18133e055: mov rsi, r11
    rsi = v22813;

    // 0x18133e080: mov r11, r10
    r11 = v22743;

    // 0x18133e083: xor r11, rdx
    r11 = v22869;

    // 0x18133e08a: mov rcx, r11
    rcx = v22880;

    // 0x18133e091: mov rbx, r11
    rbx = v22880;

    // 0x18133e0cb: mov r14, rdi
    r14 = v22783;

    // 0x18133e0ce: imul r13, rdx
    r13 = 0x0;

    // 0x18133e0e2: mov r11, r10
    r11 = v22743;

    // 0x18133e0e5: xor r11, r8
    r11 = v22981;

    // 0x18133e0ec: mov rcx, r11
    rcx = v22992;

    // 0x18133e0f3: mov rbx, r11
    rbx = v22992;

    // 0x18133e127: xor r10, r8
    r10 = v23065;

    // 0x18133e12e: mov rcx, r10
    rcx = v23074;

    // 0x18133e135: mov r11, r10
    r11 = v23074;

    // 0x18133e150: mov rcx, r11
    rcx = v23114;

    // 0x18133e156: mov r12, r14
    r12 = v22966;

    // 0x18133e15d: sub rcx, r13
    rcx = v23134;

    // 0x18133e17d: imul r10, rdi
    r10 = 0x0;

    // 0x18133e185: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v19718;

    // 0x18133e18c: mov rcx, rsi
    rcx = v23219;

    // 0x18133e18f: neg rcx
    rcx = t286;

    // 0x18133e19c: and rcx, rdi
    rcx = t287;

    // 0x18133e19f: mov rdx, qword ptr [rbp - 0x238]
    rdx = v22032;

    // 0x18133e1a6: sub rdx, rsi
    rdx = t288;

    // 0x18133e1a9: shr rsi, 0x2a
    rsi = t289;

    // 0x18133e1b1: mov rcx, qword ptr [rbp - 0x248]
    rcx = v22094;

    // 0x18133e1b8: adc ecx, -1
    rcx = t290;

    // 0x18133e1bb: sub ecx, esi
    rcx = t291;

    // 0x18133e1bd: and rdx, rdi
    rdx = t292;

    // 0x18133e1c7: adc ecx, 0
    rcx = t293;

    // 0x18133e1ca: shl rcx, 0x2a
    rcx = t294;

    // 0x18133e1ce: or rcx, rdx
    rcx = t295;

    // 0x18133e1db: mov r8, rcx
    r8 = v23316;

    // 0x18133e1de: mov r14, rcx
    r14 = v23316;

    // 0x18133e1e1: xor r8, rsi
    r8 = t296;

    // 0x18133e1e4: imul r8, rsi
    r8 = t297;

    // 0x18133e1e8: mov rcx, r8
    rcx = v23336;

    // 0x18133e1eb: shr rcx, 0x3c
    rcx = t298;

    // 0x18133e1ef: mov rdx, r8
    rdx = v23336;

    // 0x18133e1f2: shr rdx, 0x20
    rdx = t299;

    // 0x18133e1f6: shr rdx, cl
    rdx = t300;

    // 0x18133e1f9: xor rdx, r8
    rdx = t301;

    // 0x18133e206: mov r11, r14
    r11 = v23327;

    // 0x18133e209: xor r11, r8
    r11 = t302;

    // 0x18133e20c: imul r11, r8
    r11 = t303;

    // 0x18133e210: mov rcx, r11
    rcx = v23383;

    // 0x18133e213: shr rcx, 0x3c
    rcx = t304;

    // 0x18133e217: mov rbx, r11
    rbx = v23383;

    // 0x18133e21a: shr rbx, 0x20
    rbx = t305;

    // 0x18133e21e: shr rbx, cl
    rbx = t306;

    // 0x18133e221: imul rdx, rsi
    rdx = t307;

    // 0x18133e225: xor rbx, r11
    rbx = t308;

    // 0x18133e228: imul rbx, r8
    rbx = t309;

    // 0x18133e22c: xor rbx, rdx
    rbx = t310;

    // 0x18133e23e: sete sil
    rsi = t311;

    // 0x18133e242: mov rdi, rsi
    rdi = v23451;

    // 0x18133e253: mov r8, r14
    r8 = v23327;

    // 0x18133e256: xor r8, rsi
    r8 = t312;

    // 0x18133e259: imul r8, rsi
    r8 = t313;

    // 0x18133e25d: mov rcx, r8
    rcx = v23477;

    // 0x18133e260: shr rcx, 0x3c
    rcx = t314;

    // 0x18133e264: mov r11, r8
    r11 = v23477;

    // 0x18133e267: shr r11, 0x20
    r11 = t315;

    // 0x18133e26b: shr r11, cl
    r11 = t316;

    // 0x18133e26e: xor r11, r8
    r11 = t317;

    // 0x18133e271: imul r11, rsi
    r11 = t318;

    // 0x18133e275: xor r11, rdx
    r11 = t319;

    // 0x18133e285: sete bl
    rbx = t320;

    // 0x18133e28e: movabs rsi, 0x1692547669dc964f
    rsi = 0x1692547669dc964f;

    // 0x18133e298: mov r8, r14
    r8 = v23327;

    // 0x18133e2a2: xor r8, rsi
    r8 = t321;

    // 0x18133e2a5: imul r8, rsi
    r8 = t322;

    // 0x18133e2a9: mov rcx, r8
    rcx = v23562;

    // 0x18133e2ac: shr rcx, 0x3c
    rcx = t323;

    // 0x18133e2b0: mov r11, r8
    r11 = v23562;

    // 0x18133e2b3: shr r11, 0x20
    r11 = t324;

    // 0x18133e2b7: shr r11, cl
    r11 = t325;

    // 0x1803fb4c2: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb4c7;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t347;
    *(uint8_t*)0x7fff001feebe = t348;
    *(uint8_t*)0x7fff001feebd = t349;
    *(uint8_t*)0x7fff001feebc = t350;
    *(uint8_t*)0x7fff001feebb = t351;
    *(uint8_t*)0x7fff001feeba = t352;
    *(uint8_t*)0x7fff001feeb9 = t353;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t368;
    *(uint8_t*)0x7fff001feefe = t369;
    *(uint8_t*)0x7fff001feefd = t370;
    *(uint8_t*)0x7fff001feefc = t371;
    *(uint8_t*)0x7fff001feefb = t372;
    *(uint8_t*)0x7fff001feefa = t373;
    *(uint8_t*)0x7fff001feef9 = t374;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t375;
    *(uint8_t*)0x7fff001fef0e = t376;
    *(uint8_t*)0x7fff001fef0d = t377;
    *(uint8_t*)0x7fff001fef0c = t378;
    *(uint8_t*)0x7fff001fef0b = t379;
    *(uint8_t*)0x7fff001fef0a = t380;
    *(uint8_t*)0x7fff001fef09 = t381;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t396;
    *(uint8_t*)0x7fff001fef7e = t397;
    *(uint8_t*)0x7fff001fef7d = t398;
    *(uint8_t*)0x7fff001fef7c = t399;
    *(uint8_t*)0x7fff001fef7b = t400;
    *(uint8_t*)0x7fff001fef7a = t401;
    *(uint8_t*)0x7fff001fef79 = t402;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fb4d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a44dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a44ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d0753e: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d07559: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2794;

    // 0x180d07572: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcdc3c014e35eb1e3;

    // 0x180d07585: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcdc3c014e35eb1e4;

    // 0x180d0758c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x180d075a4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x180d075bb: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t410;
    *(uint8_t*)0x7fff001fec9e = t411;
    *(uint8_t*)0x7fff001fec9d = t412;
    *(uint8_t*)0x7fff001fec9c = t413;
    *(uint8_t*)0x7fff001fec9b = t414;
    *(uint8_t*)0x7fff001fec9a = t415;
    *(uint8_t*)0x7fff001fec99 = t416;
    *(uint64_t*)0x7fff001fec98 = v2880;

    // 0x180d075ef: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t417;
    *(uint8_t*)0x7fff001fec96 = t418;
    *(uint8_t*)0x7fff001fec95 = t419;
    *(uint8_t*)0x7fff001fec94 = t420;
    *(uint8_t*)0x7fff001fec93 = t421;
    *(uint8_t*)0x7fff001fec92 = t422;
    *(uint8_t*)0x7fff001fec91 = t423;
    *(uint64_t*)0x7fff001fec90 = v2950;

    // 0x180d075f6: cmp rsi, 1
    *(bytes<0>*)<sym> = t424;

    // 0x180d075fa: adc r10d, -1
    *(bytes<0>*)<sym> = t425;

    // 0x180d075fe: sub r10d, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x180d07604: cmp rdi, rdx
    *(bytes<0>*)<sym> = t427;

    // 0x180d07607: adc r10d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x180d07684: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2c = t429;

    // 0x180d07695: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t430;
    *(uint8_t*)0x7fff001fedfe = t431;
    *(uint8_t*)0x7fff001fedfd = t432;
    *(uint8_t*)0x7fff001fedfc = t433;
    *(uint8_t*)0x7fff001fedfb = t434;
    *(uint8_t*)0x7fff001fedfa = t435;
    *(uint8_t*)0x7fff001fedf9 = t436;
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x180d076be: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t437;
    *(uint8_t*)0x7fff001fedce = t438;
    *(uint8_t*)0x7fff001fedcd = t439;
    *(uint8_t*)0x7fff001fedcc = t440;
    *(uint8_t*)0x7fff001fedcb = t441;
    *(uint8_t*)0x7fff001fedca = t442;
    *(uint8_t*)0x7fff001fedc9 = t443;
    *(uint64_t*)0x7fff001fedc8 = v3143;

    // 0x180d076d4: mov ebx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x180d076d6: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed44 = t445;
    *(uint32_t*)0x7fff001fed44 = t444;

    // 0x180d07720: mov r11d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x180d07723: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = t446;

    // 0x180d07733: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x39;
    *(uint8_t*)0x7fff001fedde = 0xf;
    *(uint8_t*)0x7fff001feddd = 0x13;
    *(uint8_t*)0x7fff001feddc = 0x17;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x180d07745: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3383;

    // 0x180d07763: movzx edi, bl
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x180d07766: and edi, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x180d07769: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t450;
    *(uint8_t*)0x7fff001fee0e = t451;
    *(uint8_t*)0x7fff001fee0d = t452;
    *(uint8_t*)0x7fff001fee0c = t453;
    *(uint8_t*)0x7fff001fee0b = t454;
    *(uint8_t*)0x7fff001fee0a = t455;
    *(uint8_t*)0x7fff001fee09 = t456;
    *(uint64_t*)0x7fff001fee08 = v3431;

    // 0x180d0778c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3477;

    // 0x180d07796: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3497;

    // 0x180d077b9: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3547;

    // 0x180d077ca: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t457;
    *(uint8_t*)0x7fff001fedf6 = t458;
    *(uint8_t*)0x7fff001fedf5 = t459;
    *(uint8_t*)0x7fff001fedf4 = t460;
    *(uint8_t*)0x7fff001fedf3 = t461;
    *(uint8_t*)0x7fff001fedf2 = t462;
    *(uint8_t*)0x7fff001fedf1 = t463;
    *(uint64_t*)0x7fff001fedf0 = v3562;

    // 0x180d077d3: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3575;

    // 0x180d077df: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v3588;

    // 0x180d077eb: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v3601;

    // 0x180d077f7: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t464;
    *(uint8_t*)0x7fff001fecce = t465;
    *(uint8_t*)0x7fff001feccd = t466;
    *(uint8_t*)0x7fff001feccc = t467;
    *(uint8_t*)0x7fff001feccb = t468;
    *(uint8_t*)0x7fff001fecca = t469;
    *(uint8_t*)0x7fff001fecc9 = t470;
    *(uint64_t*)0x7fff001fecc8 = v3614;

    // 0x180d07806: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v3627;

    // 0x180d07815: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t471;
    *(uint8_t*)0x7fff001fecbe = t472;
    *(uint8_t*)0x7fff001fecbd = t473;
    *(uint8_t*)0x7fff001fecbc = t474;
    *(uint8_t*)0x7fff001fecbb = t475;
    *(uint8_t*)0x7fff001fecba = t476;
    *(uint8_t*)0x7fff001fecb9 = t477;
    *(uint64_t*)0x7fff001fecb8 = v3640;

    // 0x180d07824: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t478;
    *(uint8_t*)0x7fff001fecae = t479;
    *(uint8_t*)0x7fff001fecad = t480;
    *(uint8_t*)0x7fff001fecac = t481;
    *(uint8_t*)0x7fff001fecab = t482;
    *(uint8_t*)0x7fff001fecaa = t483;
    *(uint8_t*)0x7fff001feca9 = t484;
    *(uint64_t*)0x7fff001feca8 = v3653;

    // 0x180d07833: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t485;
    *(uint8_t*)0x7fff001feca6 = t486;
    *(uint8_t*)0x7fff001feca5 = t487;
    *(uint8_t*)0x7fff001feca4 = t488;
    *(uint8_t*)0x7fff001feca3 = t489;
    *(uint8_t*)0x7fff001feca2 = t490;
    *(uint8_t*)0x7fff001feca1 = t491;
    *(uint64_t*)0x7fff001feca0 = v3666;

    // 0x180d07842: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3679;

    // 0x180d07851: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v3692;

    // 0x180d07860: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3705;

    // 0x180d0786f: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t499;
    *(uint8_t*)0x7fff001fec8e = t500;
    *(uint8_t*)0x7fff001fec8d = t501;
    *(uint8_t*)0x7fff001fec8c = t502;
    *(uint8_t*)0x7fff001fec8b = t503;
    *(uint8_t*)0x7fff001fec8a = t504;
    *(uint8_t*)0x7fff001fec89 = t505;
    *(uint64_t*)0x7fff001fec88 = v3718;

    // 0x180d07881: mov qword ptr [rbp - 0x1b0], r11
    *(uint64_t*)0x7fff001fec80 = v3733;

    // 0x180d078b4: cmp r10, r9
    *(bytes<0>*)<sym> = v3795;

    // 0x180d078bb: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d0794a: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3860;

    // 0x180d07976: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3945;

    // 0x180d0798f: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180d079d3: mov dword ptr [rbp - 0x2c], eax
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x180d07a16: lea r11d, [rax + 8]
    *(bytes<0>*)<sym> = t506;

    // 0x180d07a20: and r11d, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x180d07a2c: cmp r11d, 8
    *(bytes<0>*)<sym> = t508;

    // 0x180d07a33: add ecx, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x180d07a42: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t510;
    *(uint8_t*)0x7fff001fedd6 = t511;
    *(uint8_t*)0x7fff001fedd5 = t512;
    *(uint8_t*)0x7fff001fedd4 = t513;
    *(uint8_t*)0x7fff001fedd3 = t514;
    *(uint8_t*)0x7fff001fedd2 = t515;
    *(uint8_t*)0x7fff001fedd1 = t516;
    *(uint64_t*)0x7fff001fedd0 = v4233;

    // 0x180d07a4d: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t517;

    // 0x180d07a57: and r14d, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x180d07a5a: add r14d, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x180d07ac3: mov qword ptr [rbp - 0x180], r12
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x180d07ae5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4528;

    // 0x180d07b3d: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4496;

    // 0x180d07b51: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4502;

    // 0x180d07b5e: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d07b6b: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d07b97: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d07ba0: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d07bb5: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d07cc6: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x60;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x4;
    *(uint64_t*)0x7fff001ff0b8 = v5173;

    // 0x180d07cde: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d07d4b: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fed10 = v5308;

    // 0x180d07db1: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed10 = v5420;

    // 0x180d07e04: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5520;

    // 0x180d07e5a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5619;

    // 0x180d07e96: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5701;

    // 0x180d07eb7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5731;

    // 0x180d07ef0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5811;

    // 0x180d07f11: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5841;

    // 0x180d07f67: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5949;

    // 0x180d07f99: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5663;

    // 0x180d07fcf: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v6088;

    // 0x180d07fe3: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v6118;

    // 0x180d0806f: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v6280;

    // 0x180d08094: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4f0b1736b4ee54ae;

    // 0x180d080ce: mov qword ptr [rcx + r10], r11
    *(uint64_t*)0x7fff001fed10 = v6246;

    // 0x180d080e8: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7753a13ad4df8d9a;

    // 0x180d080f0: mov dword ptr [rbp - 0xe4], ecx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180d08125: mov qword ptr [rcx + r9], r15
    *(uint64_t*)0x7fff001fed10 = v6255;

    // 0x180d08144: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x85ad26a774ec22dd;

    // 0x180d0814d: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180d08182: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6593;

    // 0x180d081a5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6633;

    // 0x180d0821f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6777;

    // 0x180d08246: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6825;

    // 0x180d08251: mov dword ptr [rbp - 0xdc], esi
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x180d08291: mov qword ptr [rcx + r15], r12
    *(uint64_t*)0x7fff001fed10 = v6898;

    // 0x180d082ac: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v6931;

    // 0x180d082f4: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fed10 = v6280;

    // 0x180d0831d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v7057;

    // 0x180d08356: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7128;

    // 0x180d083ad: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7236;

    // 0x180d083b8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t520;
    *(uint8_t*)0x7fff001fedae = t521;
    *(uint8_t*)0x7fff001fedad = t522;
    *(uint8_t*)0x7fff001fedac = t523;
    *(uint8_t*)0x7fff001fedab = t524;
    *(uint8_t*)0x7fff001fedaa = t525;
    *(uint8_t*)0x7fff001feda9 = t526;
    *(uint64_t*)0x7fff001feda8 = v7227;

    // 0x180d083e1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7307;

    // 0x180d083f3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7345;

    // 0x180d0842e: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v7416;

    // 0x180d0844b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t527;
    *(uint8_t*)0x7fff001fed9e = t528;
    *(uint8_t*)0x7fff001fed9d = t529;
    *(uint8_t*)0x7fff001fed9c = t530;
    *(uint8_t*)0x7fff001fed9b = t531;
    *(uint8_t*)0x7fff001fed9a = t532;
    *(uint8_t*)0x7fff001fed99 = t533;
    *(uint64_t*)0x7fff001fed98 = v7457;

    // 0x180d085a6: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t534;
    *(uint8_t*)0x7fff001fedbe = t535;
    *(uint8_t*)0x7fff001fedbd = t536;
    *(uint8_t*)0x7fff001fedbc = t537;
    *(uint8_t*)0x7fff001fedbb = t538;
    *(uint8_t*)0x7fff001fedba = t539;
    *(uint8_t*)0x7fff001fedb9 = t540;
    *(uint64_t*)0x7fff001fedb8 = v7862;

    // 0x180d085dc: mov r8d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x180d085e7: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7975;

    // 0x180d0862a: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v8038;

    // 0x180d08698: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8206;

    // 0x180d086a3: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t542;
    *(uint8_t*)0x7fff001fed06 = t543;
    *(uint8_t*)0x7fff001fed05 = t544;
    *(uint8_t*)0x7fff001fed04 = t545;
    *(uint8_t*)0x7fff001fed03 = t546;
    *(uint8_t*)0x7fff001fed02 = t547;
    *(uint8_t*)0x7fff001fed01 = t548;
    *(uint64_t*)0x7fff001fed00 = v8228;

    // 0x180d0870d: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v8305;

    // 0x180d08717: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v8324;

    // 0x180d08758: mov eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t446;

    // 0x180d08766: mov ebx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t444;

    // 0x180d08782: or esi, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x180d087a8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8531;

    // 0x180d087af: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8550;

    // 0x180d087cb: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed10 = v8571;

    // 0x180d08924: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8769;

    // 0x180d089a2: imul r13d, dword ptr [rbp - 0x110], 0x9f388735
    *(bytes<0>*)<sym> = t550;

    // 0x180d08aab: cmp r8, rax
    *(bytes<0>*)<sym> = t551;

    // 0x180d08aae: adc ecx, dword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t552;

    // 0x180d08b80: mov qword ptr [rcx], rsi
    *(uint64_t*)0x7fff001fee40 = v9579;

    // 0x180d08b8a: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v9592;

    // 0x180d08b92: mov qword ptr [rcx + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9605;

    // 0x180d08b9a: mov qword ptr [rcx + 0x70], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9618;

    // 0x180d08b9e: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t560;
    *(uint8_t*)0x7fff001feebe = t561;
    *(uint8_t*)0x7fff001feebd = t562;
    *(uint8_t*)0x7fff001feebc = t563;
    *(uint8_t*)0x7fff001feebb = t564;
    *(uint8_t*)0x7fff001feeba = t565;
    *(uint8_t*)0x7fff001feeb9 = t566;
    *(uint64_t*)0x7fff001feeb8 = v8700;

    // 0x180d08ba2: mov qword ptr [rcx + 0x88], rbx
    *(uint64_t*)0x7fff001feec8 = v8771;

    // 0x180d08ba9: mov qword ptr [rcx + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t567;
    *(uint8_t*)0x7fff001feee6 = t568;
    *(uint8_t*)0x7fff001feee5 = t569;
    *(uint8_t*)0x7fff001feee4 = t570;
    *(uint8_t*)0x7fff001feee3 = t571;
    *(uint8_t*)0x7fff001feee2 = t572;
    *(uint8_t*)0x7fff001feee1 = t573;
    *(uint64_t*)0x7fff001feee0 = v8918;

    // 0x180d08bb0: mov qword ptr [rcx + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t574;
    *(uint8_t*)0x7fff001feefe = t575;
    *(uint8_t*)0x7fff001feefd = t576;
    *(uint8_t*)0x7fff001feefc = t577;
    *(uint8_t*)0x7fff001feefb = t578;
    *(uint8_t*)0x7fff001feefa = t579;
    *(uint8_t*)0x7fff001feef9 = t580;
    *(uint64_t*)0x7fff001feef8 = v9000;

    // 0x180d08bb7: mov qword ptr [rcx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t581;
    *(uint8_t*)0x7fff001fef0e = t582;
    *(uint8_t*)0x7fff001fef0d = t583;
    *(uint8_t*)0x7fff001fef0c = t584;
    *(uint8_t*)0x7fff001fef0b = t585;
    *(uint8_t*)0x7fff001fef0a = t586;
    *(uint8_t*)0x7fff001fef09 = t587;
    *(uint64_t*)0x7fff001fef08 = v9197;

    // 0x180d08bbe: mov qword ptr [rcx + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v9425;

    // 0x180d08bc5: mov qword ptr [rcx + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v9553;

    // 0x180d08bfe: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t588;
    *(uint8_t*)0x7fff001fef7e = t589;
    *(uint8_t*)0x7fff001fef7d = t590;
    *(uint8_t*)0x7fff001fef7c = t591;
    *(uint8_t*)0x7fff001fef7b = t592;
    *(uint8_t*)0x7fff001fef7a = t593;
    *(uint8_t*)0x7fff001fef79 = t594;
    *(uint64_t*)0x7fff001fef78 = v9749;

    // 0x180d08cd1: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v10008;

    // 0x180d08d42: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v10113;

    // 0x180d08d63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v10148;

    // 0x180d08e50: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10401;

    // 0x180d08e95: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10456;

    // 0x180d08efd: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10569;

    // 0x18082ce34: push rbp
    *(uint8_t*)0x7fff001fee37 = t602;
    *(uint8_t*)0x7fff001fee36 = t603;
    *(uint8_t*)0x7fff001fee35 = t604;
    *(uint8_t*)0x7fff001fee34 = t605;
    *(uint8_t*)0x7fff001fee33 = t606;
    *(uint8_t*)0x7fff001fee32 = t607;
    *(uint8_t*)0x7fff001fee31 = t608;
    *(uint64_t*)0x7fff001fee30 = v10797;

    // 0x18082ce43: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x87;
    *(uint8_t*)0x7fff001fed7e = 0xdc;
    *(uint8_t*)0x7fff001fed7d = 0x9;
    *(uint8_t*)0x7fff001fed7c = 0xb4;
    *(uint8_t*)0x7fff001fed7b = 0xc2;
    *(uint8_t*)0x7fff001fed7a = 0xb0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v10824;

    // 0x18082ce4f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t609;
    *(uint8_t*)0x7fff001fecde = t610;
    *(uint8_t*)0x7fff001fecdd = t611;
    *(uint8_t*)0x7fff001fecdc = t612;
    *(uint8_t*)0x7fff001fecdb = t613;
    *(uint8_t*)0x7fff001fecda = t614;
    *(uint8_t*)0x7fff001fecd9 = t615;
    *(uint64_t*)0x7fff001fecd8 = v10837;

    // 0x18082ce5b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t616;
    *(uint8_t*)0x7fff001fed4e = t617;
    *(uint8_t*)0x7fff001fed4d = t618;
    *(uint8_t*)0x7fff001fed4c = t619;
    *(uint8_t*)0x7fff001fed4b = t620;
    *(uint8_t*)0x7fff001fed4a = t621;
    *(uint8_t*)0x7fff001fed49 = t622;
    *(uint64_t*)0x7fff001fed48 = v10850;

    // 0x18082ce8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe4d13d581964ba87;

    // 0x18082ce91: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x18082cea4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe4d13d581964ba88;

    // 0x18082cea7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10865;

    // 0x18082cece: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v10962;

    // 0x18082cee4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t623;
    *(uint8_t*)0x7fff001feda6 = t624;
    *(uint8_t*)0x7fff001feda5 = t625;
    *(uint8_t*)0x7fff001feda4 = t626;
    *(uint8_t*)0x7fff001feda3 = t627;
    *(uint8_t*)0x7fff001feda2 = t628;
    *(uint8_t*)0x7fff001feda1 = t629;
    *(uint64_t*)0x7fff001feda0 = v10995;

    // 0x18082cef3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t630;
    *(uint8_t*)0x7fff001fed46 = t631;
    *(uint8_t*)0x7fff001fed45 = t632;
    *(uint8_t*)0x7fff001fed44 = t633;
    *(uint8_t*)0x7fff001fed43 = t634;
    *(uint8_t*)0x7fff001fed42 = t635;
    *(uint8_t*)0x7fff001fed41 = t636;
    *(uint64_t*)0x7fff001fed40 = v11008;

    // 0x18082cf02: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11021;

    // 0x18082cf11: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t637;
    *(uint8_t*)0x7fff001fecc6 = t638;
    *(uint8_t*)0x7fff001fecc5 = t639;
    *(uint8_t*)0x7fff001fecc4 = t640;
    *(uint8_t*)0x7fff001fecc3 = t641;
    *(uint8_t*)0x7fff001fecc2 = t642;
    *(uint8_t*)0x7fff001fecc1 = t643;
    *(uint64_t*)0x7fff001fecc0 = v11034;

    // 0x18082cf20: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t644;
    *(uint8_t*)0x7fff001fecbe = t645;
    *(uint8_t*)0x7fff001fecbd = t646;
    *(uint8_t*)0x7fff001fecbc = t647;
    *(uint8_t*)0x7fff001fecbb = t648;
    *(uint8_t*)0x7fff001fecba = t649;
    *(uint8_t*)0x7fff001fecb9 = t650;
    *(uint64_t*)0x7fff001fecb8 = v11047;

    // 0x18082cf2f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t651;
    *(uint8_t*)0x7fff001fed3e = t652;
    *(uint8_t*)0x7fff001fed3d = t653;
    *(uint8_t*)0x7fff001fed3c = t654;
    *(uint8_t*)0x7fff001fed3b = t655;
    *(uint8_t*)0x7fff001fed3a = t656;
    *(uint8_t*)0x7fff001fed39 = t657;
    *(uint64_t*)0x7fff001fed38 = v11060;

    // 0x18082cf3e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11073;

    // 0x18082cf4d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v11086;

    // 0x18082cf5c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t658;
    *(uint8_t*)0x7fff001fedfe = t659;
    *(uint8_t*)0x7fff001fedfd = t660;
    *(uint8_t*)0x7fff001fedfc = t661;
    *(uint8_t*)0x7fff001fedfb = t662;
    *(uint8_t*)0x7fff001fedfa = t663;
    *(uint8_t*)0x7fff001fedf9 = t664;
    *(uint64_t*)0x7fff001fedf8 = v11099;

    // 0x18082cf68: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t665;
    *(uint8_t*)0x7fff001fecae = t666;
    *(uint8_t*)0x7fff001fecad = t667;
    *(uint8_t*)0x7fff001fecac = t668;
    *(uint8_t*)0x7fff001fecab = t669;
    *(uint8_t*)0x7fff001fecaa = t670;
    *(uint8_t*)0x7fff001feca9 = t671;
    *(uint64_t*)0x7fff001feca8 = v11112;

    // 0x18082cf77: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11125;

    // 0x18082cf86: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t672;
    *(uint8_t*)0x7fff001fec9e = t673;
    *(uint8_t*)0x7fff001fec9d = t674;
    *(uint8_t*)0x7fff001fec9c = t675;
    *(uint8_t*)0x7fff001fec9b = t676;
    *(uint8_t*)0x7fff001fec9a = t677;
    *(uint8_t*)0x7fff001fec99 = t678;
    *(uint64_t*)0x7fff001fec98 = v11138;

    // 0x18082cf95: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11151;

    // 0x18082cfa4: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11164;

    // 0x18082cfb3: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v11177;

    // 0x18082d03d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint64_t*)0x7fff001fede8 = v11311;

    // 0x18082d066: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11365;

    // 0x18082d07a: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v11198;

    // 0x18082d0a6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11347;

    // 0x18082d0bc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v11476;

    // 0x18082d106: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d10c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11580;

    // 0x18082d11d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11597;

    // 0x18082d12f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v10863;

    // 0x18082d139: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v10930;

    // 0x18082d144: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v11679;

    // 0x18082d17a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v11730;

    // 0x18082d192: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11767;

    // 0x18082d1ad: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11784;

    // 0x18082d1bd: cmp al, dl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x18082d1fb: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d202: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d26a: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v9708;

    // 0x18082d286: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x1f3e83;

    // 0x18082d2d0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x4000;

    // 0x18082d2d7: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffff3e83;

    // 0x18082d343: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xf5e83;

    // 0x18082d34b: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x8d06;

    // 0x18082d361: cmp edx, eax
    *(bytes<0>*)<sym> = 0x70000;

    // 0x18082d3a1: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xe0000;

    // 0x18082d3a9: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x70480;

    // 0x18082d3be: mov qword ptr [rsi + rdi], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11711;

    // 0x18082d410: cmp esi, eax
    *(bytes<0>*)<sym> = 0x2ac57;

    // 0x18082d488: cmp rsi, rdx
    *(bytes<0>*)<sym> = v12894;

    // 0x18082d48b: adc r8d, 0
    *(bytes<0>*)<sym> = t679;

    // 0x18082d4b5: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d4bd: cmp dil, dl
    *(bytes<0>*)<sym> = 0x3;

    // 0x18082d515: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18082d520: cmp r14b, dil
    *(bytes<0>*)<sym> = 0xfa;

    // 0x18082d550: cmp r11b, r12b
    *(bytes<0>*)<sym> = 0xff;

    // 0x18082d55a: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18082d568: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0xff;

    // 0x18082d574: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18082d5a2: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v13407;

    // 0x18082d5b2: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13065;

    // 0x18082d5ce: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13464;

    // 0x18082d5dc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x7;

    // 0x18082d5e5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d61e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13591;

    // 0x18082d633: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x29007;

    // 0x18082d644: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13653;

    // 0x18082d6cb: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d6fd: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t680;
    *(uint8_t*)0x7fff001fedfe = t681;
    *(uint8_t*)0x7fff001fedfd = t682;
    *(uint8_t*)0x7fff001fedfc = t683;
    *(uint8_t*)0x7fff001fedfb = t684;
    *(uint8_t*)0x7fff001fedfa = t685;
    *(uint8_t*)0x7fff001fedf9 = t686;
    *(uint64_t*)0x7fff001fedf8 = v13857;

    // 0x18082d705: movzx edi, dil
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x18082d709: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t689;
    *(uint8_t*)0x7fff001fecf6 = t690;
    *(uint8_t*)0x7fff001fecf5 = t691;
    *(uint8_t*)0x7fff001fecf4 = t692;
    *(uint8_t*)0x7fff001fecf3 = t693;
    *(uint8_t*)0x7fff001fecf2 = t694;
    *(uint8_t*)0x7fff001fecf1 = t695;
    *(uint64_t*)0x7fff001fecf0 = v13881;

    // 0x18082d710: and edi, 1
    *(bytes<0>*)<sym> = t696;

    // 0x18082d713: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xffe29007;

    // 0x18082d830: mov dword ptr [rbp - 0x24], ecx
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x18082d837: and eax, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x18082d839: movzx ecx, al
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x18082d84e: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v14318;

    // 0x18082d86a: cmp r11, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082d96d: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x9f;
    *(uint8_t*)0x7fff001fecfe = 0x93;
    *(uint8_t*)0x7fff001fecfd = 0xdf;
    *(uint8_t*)0x7fff001fecfc = 0xac;
    *(uint8_t*)0x7fff001fecfb = 0xec;
    *(uint8_t*)0x7fff001fecfa = 0x7c;
    *(uint8_t*)0x7fff001fecf9 = 0xb9;
    *(uint64_t*)0x7fff001fecf8 = v14629;

    // 0x18082d9fe: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v14798;

    // 0x18082da06: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14813;

    // 0x18082da0e: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v14828;

    // 0x18082da69: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa929aa9cf888b8b;

    // 0x18082da97: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14962;

    // 0x18082daca: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xd4;
    *(uint8_t*)0x7fff001fecee = 0xf5;
    *(uint8_t*)0x7fff001feced = 0x2c;
    *(uint8_t*)0x7fff001fecec = 0x1b;
    *(uint8_t*)0x7fff001feceb = 0x46;
    *(uint8_t*)0x7fff001fecea = 0x5;
    *(uint8_t*)0x7fff001fece9 = 0xde;
    *(uint64_t*)0x7fff001fece8 = v15033;

    // 0x18082db5c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15206;

    // 0x18082db76: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082db7c: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x18082dbba: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082dbc0: mov dword ptr [rbp - 0x5c], ecx
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x18082dbfe: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082dc04: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x18082dc36: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x87;
    *(uint8_t*)0x7fff001fed06 = 0x90;
    *(uint8_t*)0x7fff001fed05 = 0xcc;
    *(uint8_t*)0x7fff001fed04 = 0xc;
    *(uint8_t*)0x7fff001fed03 = 0x67;
    *(uint8_t*)0x7fff001fed02 = 0xd4;
    *(uint8_t*)0x7fff001fed01 = 0x3b;
    *(uint64_t*)0x7fff001fed00 = v15475;

    // 0x18082dcbc: mov dword ptr [rbp - 0xd4], ecx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x18082dcc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15656;

    // 0x18082dcea: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v15707;

    // 0x18082dcf8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15726;

    // 0x18082dd09: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15760;

    // 0x18082dd1d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb867405314d39339;

    // 0x18082dd52: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14956;

    // 0x18082dd83: mov dword ptr [rbx + r12], ecx
    *(uint8_t*)0x7fff001feddb = 0x5b;
    *(uint8_t*)0x7fff001fedda = 0x22;
    *(uint8_t*)0x7fff001fedd9 = 0x90;
    *(uint32_t*)0x7fff001fedd8 = 0x5b229008;

    // 0x18082dd9b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x167336179edbac7b;

    // 0x18082dde2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa813bd6dfaf72697;

    // 0x18082de3a: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb6;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0x7e;
    *(uint8_t*)0x7fff001fee42 = 0x30;
    *(uint8_t*)0x7fff001fee41 = 0xb0;
    *(uint64_t*)0x7fff001fee40 = v16096;

    // 0x18082def3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v16304;

    // 0x18082df22: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t700;
    *(uint8_t*)0x7fff001fee4e = t701;
    *(uint8_t*)0x7fff001fee4d = t702;
    *(uint8_t*)0x7fff001fee4c = t703;
    *(uint8_t*)0x7fff001fee4b = t704;
    *(uint8_t*)0x7fff001fee4a = t705;
    *(uint8_t*)0x7fff001fee49 = t706;
    *(uint64_t*)0x7fff001fee48 = v16380;

    // 0x18082df9f: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v16084;

    // 0x18082dfaa: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t707;
    *(uint8_t*)0x7fff001fee7e = t708;
    *(uint8_t*)0x7fff001fee7d = t709;
    *(uint8_t*)0x7fff001fee7c = t710;
    *(uint8_t*)0x7fff001fee7b = t711;
    *(uint8_t*)0x7fff001fee7a = t712;
    *(uint8_t*)0x7fff001fee79 = t713;
    *(uint64_t*)0x7fff001fee78 = v16554;

    // 0x18082dfd1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16595;

    // 0x18082e03f: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t714;
    *(uint8_t*)0x7fff001feebe = t715;
    *(uint8_t*)0x7fff001feebd = t716;
    *(uint8_t*)0x7fff001feebc = t717;
    *(uint8_t*)0x7fff001feebb = t718;
    *(uint8_t*)0x7fff001feeba = t719;
    *(uint8_t*)0x7fff001feeb9 = t720;
    *(uint64_t*)0x7fff001feeb8 = v16749;

    // 0x18082e07a: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v16823;

    // 0x18082e196: cmp r11, r9
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x18082e1a4: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t721;
    *(uint8_t*)0x7fff001feec6 = t722;
    *(uint8_t*)0x7fff001feec5 = t723;
    *(uint8_t*)0x7fff001feec4 = t724;
    *(uint8_t*)0x7fff001feec3 = t725;
    *(uint8_t*)0x7fff001feec2 = t726;
    *(uint8_t*)0x7fff001feec1 = t727;
    *(uint64_t*)0x7fff001feec0 = v17119;

    // 0x18082e1ac: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18082e264: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v17430;

    // 0x18082e397: mov qword ptr [r15 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = 0xd1;
    *(uint8_t*)0x7fff001feee6 = 0x2c;
    *(uint8_t*)0x7fff001feee5 = 0xb1;
    *(uint8_t*)0x7fff001feee4 = 0x85;
    *(uint8_t*)0x7fff001feee3 = 0xe1;
    *(uint8_t*)0x7fff001feee2 = 0xaf;
    *(uint8_t*)0x7fff001feee1 = 0x50;
    *(uint64_t*)0x7fff001feee0 = v17770;

    // 0x18082e414: mov qword ptr [r15 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t728;
    *(uint8_t*)0x7fff001feefe = t729;
    *(uint8_t*)0x7fff001feefd = t730;
    *(uint8_t*)0x7fff001feefc = t731;
    *(uint8_t*)0x7fff001feefb = t732;
    *(uint8_t*)0x7fff001feefa = t733;
    *(uint8_t*)0x7fff001feef9 = t734;
    *(uint64_t*)0x7fff001feef8 = v17925;

    // 0x18082e4a3: mov qword ptr [r15 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t735;
    *(uint8_t*)0x7fff001fef0e = t736;
    *(uint8_t*)0x7fff001fef0d = t737;
    *(uint8_t*)0x7fff001fef0c = t738;
    *(uint8_t*)0x7fff001fef0b = t739;
    *(uint8_t*)0x7fff001fef0a = t740;
    *(uint8_t*)0x7fff001fef09 = t741;
    *(uint64_t*)0x7fff001fef08 = v18094;

    // 0x18082e520: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18255;

    // 0x18082e57c: movzx r8d, bl
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x18082e583: and edi, 1
    *(bytes<0>*)<sym> = t744;

    // 0x18082e586: and edx, edi
    *(bytes<0>*)<sym> = t745;

    // 0x18082e5a6: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t746;
    *(uint8_t*)0x7fff001fef3e = t747;
    *(uint8_t*)0x7fff001fef3d = t748;
    *(uint8_t*)0x7fff001fef3c = t749;
    *(uint8_t*)0x7fff001fef3b = t750;
    *(uint8_t*)0x7fff001fef3a = t751;
    *(uint8_t*)0x7fff001fef39 = t752;
    *(uint64_t*)0x7fff001fef38 = v18410;

    // 0x18082e5d2: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v18463;

    // 0x18082e5da: movzx ecx, sil
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t753;

    // 0x18082e5de: and ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t754;

    // 0x18082e5e1: and edi, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x18082e60b: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t756;
    *(uint8_t*)0x7fff001fef7e = t757;
    *(uint8_t*)0x7fff001fef7d = t758;
    *(uint8_t*)0x7fff001fef7c = t759;
    *(uint8_t*)0x7fff001fef7b = t760;
    *(uint8_t*)0x7fff001fef7a = t761;
    *(uint8_t*)0x7fff001fef79 = t762;
    *(uint64_t*)0x7fff001fef78 = v18536;

    // 0x18082e6bc: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18767;

    // 0x18082e6e3: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t763;
    *(uint8_t*)0x7fff001fefbe = t764;
    *(uint8_t*)0x7fff001fefbd = t765;
    *(uint8_t*)0x7fff001fefbc = t766;
    *(uint8_t*)0x7fff001fefbb = t767;
    *(uint8_t*)0x7fff001fefba = t768;
    *(uint8_t*)0x7fff001fefb9 = t769;
    *(uint64_t*)0x7fff001fefb8 = v18806;

    // 0x18082e6f4: and esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t770;

    // 0x18082e703: and r8d, edx
    *(bytes<0>*)<sym> = t744;

    // 0x18082e757: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v18947;

    // 0x18082e75f: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v18955;

    // 0x18082e786: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v19005;

    // 0x18082e7a0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v19028;

    // 0x18082e8a7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x74;
    *(uint8_t*)0x7fff001fefde = 0xd9;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint8_t*)0x7fff001fefdb = 0x76;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v19297;

    // 0x18082e8b9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd7;
    *(uint8_t*)0x7fff001fefe6 = 0xa9;
    *(uint8_t*)0x7fff001fefe5 = 0x1f;
    *(uint8_t*)0x7fff001fefe4 = 0x3f;
    *(uint8_t*)0x7fff001fefe3 = 0x7f;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0x90;
    *(uint64_t*)0x7fff001fefe0 = v19318;

    // 0x18082e8d9: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x93;
    *(uint8_t*)0x7fff001fefee = 0x4e;
    *(uint8_t*)0x7fff001fefed = 0xd4;
    *(uint8_t*)0x7fff001fefec = 0xba;
    *(uint8_t*)0x7fff001fefeb = 0xb6;
    *(uint8_t*)0x7fff001fefea = 0x1c;
    *(uint8_t*)0x7fff001fefe9 = 0x9b;
    *(uint64_t*)0x7fff001fefe8 = v19341;

    // 0x18133d655: push rbp
    *(uint8_t*)0x7fff001fee37 = t771;
    *(uint8_t*)0x7fff001fee36 = t772;
    *(uint8_t*)0x7fff001fee35 = t773;
    *(uint8_t*)0x7fff001fee34 = t774;
    *(uint8_t*)0x7fff001fee33 = t775;
    *(uint8_t*)0x7fff001fee32 = t776;
    *(uint8_t*)0x7fff001fee31 = t777;
    *(uint64_t*)0x7fff001fee30 = v19520;

    // 0x18133d665: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19547;

    // 0x18133d670: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0xb6;
    *(uint8_t*)0x7fff001febc6 = 0x4c;
    *(uint8_t*)0x7fff001febc5 = 0x54;
    *(uint8_t*)0x7fff001febc4 = 0x67;
    *(uint8_t*)0x7fff001febc3 = 0x7e;
    *(uint8_t*)0x7fff001febc2 = 0x30;
    *(uint8_t*)0x7fff001febc1 = 0xb0;
    *(uint64_t*)0x7fff001febc0 = v19560;

    // 0x18133d67c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19573;

    // 0x18133d688: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t778;
    *(uint8_t*)0x7fff001fec86 = t779;
    *(uint8_t*)0x7fff001fec85 = t780;
    *(uint8_t*)0x7fff001fec84 = t781;
    *(uint8_t*)0x7fff001fec83 = t782;
    *(uint8_t*)0x7fff001fec82 = t783;
    *(uint8_t*)0x7fff001fec81 = t784;
    *(uint64_t*)0x7fff001fec80 = v19586;

    // 0x18133d6ab: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3d97acf1fced968;

    // 0x18133d6b4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19620;

    // 0x18133d6c5: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x74;
    *(uint8_t*)0x7fff001fedf6 = 0xd9;
    *(uint8_t*)0x7fff001fedf5 = 0x86;
    *(uint8_t*)0x7fff001fedf4 = 0x92;
    *(uint8_t*)0x7fff001fedf3 = 0x76;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xe6;
    *(uint64_t*)0x7fff001fedf0 = v19601;

    // 0x18133d6eb: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x7f;
    *(uint8_t*)0x7fff001feaf2 = 0xff;
    *(uint8_t*)0x7fff001feaf1 = 0xb6;
    *(uint64_t*)0x7fff001feaf0 = v19685;

    // 0x18133d701: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t785;
    *(uint8_t*)0x7fff001fed5e = t786;
    *(uint8_t*)0x7fff001fed5d = t787;
    *(uint8_t*)0x7fff001fed5c = t788;
    *(uint8_t*)0x7fff001fed5b = t789;
    *(uint8_t*)0x7fff001fed5a = t790;
    *(uint8_t*)0x7fff001fed59 = t791;
    *(uint64_t*)0x7fff001fed58 = v19718;

    // 0x18133d710: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t792;
    *(uint8_t*)0x7fff001fec5e = t793;
    *(uint8_t*)0x7fff001fec5d = t794;
    *(uint8_t*)0x7fff001fec5c = t795;
    *(uint8_t*)0x7fff001fec5b = t796;
    *(uint8_t*)0x7fff001fec5a = t797;
    *(uint8_t*)0x7fff001fec59 = t798;
    *(uint64_t*)0x7fff001fec58 = v19731;

    // 0x18133d71f: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0xd1;
    *(uint8_t*)0x7fff001febde = 0x2c;
    *(uint8_t*)0x7fff001febdd = 0xb1;
    *(uint8_t*)0x7fff001febdc = 0x85;
    *(uint8_t*)0x7fff001febdb = 0xe1;
    *(uint8_t*)0x7fff001febda = 0xaf;
    *(uint8_t*)0x7fff001febd9 = 0x50;
    *(uint64_t*)0x7fff001febd8 = v19744;

    // 0x18133d72e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t799;
    *(uint8_t*)0x7fff001fec56 = t800;
    *(uint8_t*)0x7fff001fec55 = t801;
    *(uint8_t*)0x7fff001fec54 = t802;
    *(uint8_t*)0x7fff001fec53 = t803;
    *(uint8_t*)0x7fff001fec52 = t804;
    *(uint8_t*)0x7fff001fec51 = t805;
    *(uint64_t*)0x7fff001fec50 = v19757;

    // 0x18133d73d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19770;

    // 0x18133d749: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = t806;
    *(uint8_t*)0x7fff001feb36 = t807;
    *(uint8_t*)0x7fff001feb35 = t808;
    *(uint8_t*)0x7fff001feb34 = t809;
    *(uint8_t*)0x7fff001feb33 = t810;
    *(uint8_t*)0x7fff001feb32 = t811;
    *(uint8_t*)0x7fff001feb31 = t812;
    *(uint64_t*)0x7fff001feb30 = v19783;

    // 0x18133d758: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v19796;

    // 0x18133d767: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v19809;

    // 0x18133d776: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v19822;

    // 0x18133d785: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v19835;

    // 0x18133d794: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v19848;

    // 0x18133d846: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v19974;

    // 0x18133d878: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v20084;

    // 0x18133d882: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v19599;

    // 0x18133d8cb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d8d8: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v20214;

    // 0x18133d92c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20310;

    // 0x18133d93a: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d957: mov qword ptr [rbp - 0x338], r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xee;
    *(uint64_t*)0x7fff001feaf8 = v19305;

    // 0x18133d964: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20380;

    // 0x18133d975: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d980: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d9b4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20286;

    // 0x18133d9c8: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d9d9: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d9f8: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v20607;

    // 0x18133da0b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v20634;

    // 0x18133da1d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20673;

    // 0x18133da2e: mov qword ptr [rbp - 0x1d0], r10
    *(uint64_t*)0x7fff001fec60 = v20282;

    // 0x18133da39: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133da4e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133da6e: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133da94: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133daac: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v20906;

    // 0x18133dabb: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dac4: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dae5: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v20989;

    // 0x18133daef: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dafb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db20: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db2c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db3c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db63: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v21187;

    // 0x18133db6e: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v21208;

    // 0x18133db78: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db84: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db98: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dba8: mov qword ptr [rbp - 0x2f0], r14
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v21302;

    // 0x18133dbc8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dbd5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dbf7: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v21442;

    // 0x18133dc08: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dc13: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dc27: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dc3e: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18133dd71: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v21964;

    // 0x18133ddc3: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v22032;

    // 0x18133ddd4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22057;

    // 0x18133ddde: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v22074;

    // 0x18133ddec: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v22094;

    // 0x18133ddfa: cmp r9, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133df0f: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v22026;

    // 0x18133df4d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22504;

    // 0x18133df55: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22519;

    // 0x18133df9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x90997d9e818530a2;

    // 0x18133dfaa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22622;

    // 0x18133dfe2: mov qword ptr [rbp - 0x328], rbx
    *(uint8_t*)0x7fff001feb0f = 0x5b;
    *(uint8_t*)0x7fff001feb0e = 0xc8;
    *(uint8_t*)0x7fff001feb0d = 0x19;
    *(uint8_t*)0x7fff001feb0c = 0xe9;
    *(uint8_t*)0x7fff001feb0b = 0xf3;
    *(uint8_t*)0x7fff001feb0a = 0x4a;
    *(uint8_t*)0x7fff001feb09 = 0x3f;
    *(uint64_t*)0x7fff001feb08 = v22693;

    // 0x18133e0b7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22938;

    // 0x18133e116: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2c9894e1b70c95f9;

    // 0x18133e149: mov qword ptr [rbp - 0x310], r11
    *(uint8_t*)0x7fff001feb27 = 0xcb;
    *(uint8_t*)0x7fff001feb26 = 0xdb;
    *(uint8_t*)0x7fff001feb25 = 0xe9;
    *(uint8_t*)0x7fff001feb24 = 0x5;
    *(uint8_t*)0x7fff001feb23 = 0xc8;
    *(uint8_t*)0x7fff001feb22 = 0x62;
    *(uint8_t*)0x7fff001feb21 = 0x35;
    *(uint64_t*)0x7fff001feb20 = v23114;

    // 0x18133e159: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xbc;
    *(uint8_t*)0x7fff001fedb6 = 0x88;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0x89;
    *(uint8_t*)0x7fff001fedb3 = 0x69;
    *(uint8_t*)0x7fff001fedb2 = 0x99;
    *(uint8_t*)0x7fff001fedb1 = 0x8e;
    *(uint64_t*)0x7fff001fedb0 = v22966;

    // 0x18133e160: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22968;

    // 0x18133e179: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23186;

    // 0x18133e181: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23204;

    // 0x18133e1ad: cmp rcx, 1
    *(bytes<0>*)<sym> = t813;

    // 0x18133e1b8: adc ecx, -1
    *(bytes<0>*)<sym> = t814;

    // 0x18133e1bb: sub ecx, esi
    *(bytes<0>*)<sym> = t815;

    // 0x18133e1c0: cmp rdx, qword ptr [rbp - 0x250]
    *(bytes<0>*)<sym> = v23285;

    // 0x18133e1c7: adc ecx, 0
    *(bytes<0>*)<sym> = t816;

    // 0x18133e23b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t817;

    // 0x18133e245: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23451;

    // 0x18133e282: cmp r11, rcx
    *(bytes<0>*)<sym> = t818;

    // 0x18133e29b: mov qword ptr [rbp - 0x2e0], r14
    *(uint8_t*)0x7fff001feb57 = t819;
    *(uint8_t*)0x7fff001feb56 = t820;
    *(uint8_t*)0x7fff001feb55 = t821;
    *(uint8_t*)0x7fff001feb54 = t822;
    *(uint8_t*)0x7fff001feb53 = t823;
    *(uint8_t*)0x7fff001feb52 = t824;
    *(uint8_t*)0x7fff001feb51 = t825;
    *(uint64_t*)0x7fff001feb50 = v23327;
```
