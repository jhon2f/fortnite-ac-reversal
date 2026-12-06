# Devirtualized pseudocode — chain bdll_1803b901d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b901d` |
| seed | `0x198d8fd3d69cbc2d` |
| insns_emulated | `4467` |
| expected_insns | `1918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb86b692da1ac57e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1827 |
| raw mem_writes | 6834 |
| stmts after lifting | 3887 |
| constant-only writes before fold | 2046 |
| constant-only writes after fold  | 2046 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 1478 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xff28137e8d481730
   rdx = 0x7fd7dfe2210d3d2e
   r12 = 0x0
   r13 = 0x7fff001ff050
   rsp = 0x7fff001fef68
   rip = 0xb86b692da1ac57e4
```

## CSE common sub-expressions

```
    t1 = (v2794 + v2058)
    t2 = (v2967 - v2955)
    t3 = (v2959 + v2969)
    t4 = (v3084 ^ v3082)
    t5 = (v3086 * v3082)
    t6 = (v3097 >> 0x3c)
    t7 = (v3106 >> 0x20)
    t8 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
    t9 = (v3115 ^ v3093)
   t10 = (v3130 * v3082)
   t11 = (v3143 ^ v3141)
   t12 = (v3145 * v3141)
   t13 = (v3156 >> 0x3c)
   t14 = (v3165 >> 0x20)
   t15 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t16 = (v3174 ^ v3152)
   t17 = (v3181 * v3141)
   t18 = (v3188 ^ v3137)
   t19 = (v3199 ^ v3192)
   t20 = (v3210 ^ v3208)
   t21 = (v3212 * v3208)
   t22 = (v3223 >> 0x3c)
   t23 = (v3232 >> 0x20)
   t24 = (v3234 >> (zext<64>(extract<7:0>(v3225)) & 0x3f))
   t25 = (v3241 ^ v3219)
   t26 = (v3248 * v3208)
   t27 = (v3255 ^ v3137)
   t28 = (v3266 ^ v3259)
   t29 = (v3268 | v3201)
   t30 = concat(0x0, ((v3287 == 1) ? 0x1 : 0x0))
   t31 = (v3293 ^ v3291)
   t32 = (v3306 * v3291)
   t33 = (v3317 >> 0x3c)
   t34 = (v3326 >> 0x20)
   t35 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t36 = (v3335 ^ v3313)
   t37 = (v3342 * v3291)
   t38 = (v3349 ^ v3137)
   t39 = concat(0x0, ((v3368 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3374)
   t41 = (v3393 * v3375)
   t42 = (v3395 + v2234)
   t43 = (v3729 - v3722)
   t44 = (v3739 + v3731)
   t45 = (v3076 ^ v3765)
   t46 = (v3767 * v3765)
   t47 = (v3778 >> 0x3c)
   t48 = (v3787 >> 0x20)
   t49 = (v3789 >> (zext<64>(extract<7:0>(v3780)) & 0x3f))
   t50 = (v3796 ^ v3774)
   t51 = (v3811 * v3765)
   t52 = (v3818 ^ v3137)
   t53 = (v3869 + v3822)
   t54 = (v4024 * v3444)
   t55 = (v3524 + v4026)
   t56 = (v3871 * v3375)
   t57 = (v4118 - v4077)
   t58 = (v4128 + v4077)
   t59 = (v4324 - v4316)
   t60 = (v4334 + v4326)
   t61 = (v4554 - v4356)
   t62 = (v4784 - v4356)
   t63 = (v4826 + v4818)
   t64 = (v5094 - v5075)
   t65 = (v5244 + v2919)
   t66 = (v5299 - v5295)
   t67 = (v5317 + v5309)
   t68 = concat(extract<63:8>(v5309), 0x3e)
   t69 = concat(extract<63:8>(v5309), 0x3f)
   t70 = (v5274 - v5295)
   t71 = (v5475 * v3375)
   t72 = (v5559 + v5477)
   t73 = (v5477 - v5569)
   t74 = (v5581 + v5573)
   t75 = (v5614 + v5606)
   t76 = (v5650 - v4356)
   t77 = (v5691 + v5683)
   t78 = (v5701 + v3418)
   t79 = (v5711 + v5723)
   t80 = (v5812 + v5723)
   t81 = (v5820 + 0x1e252)
   t82 = (v5852 - v5854)
   t83 = (v5887 + v5854)
   t84 = (v5923 * v5925)
   t85 = (v5927 + v5935)
   t86 = (v5947 - v5935)
   t87 = (v5933 - v5935)
   t88 = (v6016 - v6014)
   t89 = (v6030 - v6014)
   t90 = (v6032 - v6026)
   t91 = (v6018 - v6026)
   t92 = (v6026 + v6014)
   t93 = (v6014 - v6105)
   t94 = (v6126 + v6105)
   t95 = (v6153 - v6151)
   t96 = (v6163 + v6151)
   t97 = (v6353 + v6345)
   t98 = (v6375 + v6367)
   t99 = (v5569 + v3399)
  t100 = (v6437 + v6429)
  t101 = (v6439 + v5733)
  t102 = (v6621 ^ v6619)
  t103 = (v6623 * v6619)
  t104 = (v6634 >> 0x3c)
  t105 = (v6643 >> 0x20)
  t106 = (v6645 >> (zext<64>(extract<7:0>(v6636)) & 0x3f))
  t107 = (v6652 ^ v6630)
  t108 = (v6667 * v6619)
  t109 = (v6682 ^ v6680)
  t110 = (v6686 * v6680)
  t111 = (v6697 >> 0x3c)
  t112 = (v6706 >> 0x20)
  t113 = (v6708 >> (zext<64>(extract<7:0>(v6699)) & 0x3f))
  t114 = (v6715 ^ v6693)
  t115 = (v6731 ^ v6729)
  t116 = (v6744 * v6729)
  t117 = (v6755 >> 0x3c)
  t118 = (v6764 >> 0x20)
  t119 = (v6766 >> (zext<64>(extract<7:0>(v6757)) & 0x3f))
  t120 = (v6722 * v6680)
  t121 = (v6773 ^ v6751)
  t122 = (v6784 * v6729)
  t123 = (v6797 ^ v6795)
  t124 = (v6799 * v6795)
  t125 = (v6810 >> 0x3c)
  t126 = (v6819 >> 0x20)
  t127 = (v6821 >> (zext<64>(extract<7:0>(v6812)) & 0x3f))
  t128 = (v6828 ^ v6806)
  t129 = (v6835 * v6795)
  t130 = (v6880 + v6867)
  t131 = (v6780 ^ v6678)
  t132 = (v6791 ^ v6678)
  t133 = (v6842 ^ v6678)
  t134 = concat(0x0, ((v6946 == 0) ? 0x1 : 0x0))
  t135 = concat(0x0, ((v6946 == 1) ? 0x1 : 0x0))
  t136 = (v6963 ^ v6910)
  t137 = concat(0x0, ((v6977 == 0) ? 0x1 : 0x0))
  t138 = (v6992 ^ v6903)
  t139 = concat(0x0, ((v7006 == 0) ? 0x1 : 0x0))
  t140 = (v7001 | v6972)
  t141 = concat(0x0, ((v7033 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7037)
  t143 = (v7056 * v7038)
  t144 = (v7058 + v2234)
  t145 = (v7269 - v6890)
  t146 = (v7271 - v7230)
  t147 = (v7287 + v7279)
  t148 = (v7230 + v6890)
  t149 = (v7310 + v7306)
  t150 = (v7341 - v6890)
  t151 = (v7364 - v7332)
  t152 = (v7416 + v7366)
  t153 = (v7612 - v7614)
  t154 = (v7332 + v7616)
  t155 = (v7732 - v7610)
  t156 = (v7750 + v7742)
  t157 = (v7752 + v7760)
  t158 = (v7343 - v7888)
  t159 = (v7954 + v7906)
  t160 = (v7616 + v7888)
  t161 = (v8484 - v8185)
  t162 = (v8500 + v8492)
  t163 = (v8502 + v8480)
  t164 = (v9414 ^ v9412)
  t165 = (v9416 * v9412)
  t166 = (v9427 >> 0x3c)
  t167 = (v9436 >> 0x20)
  t168 = (v9438 >> (zext<64>(extract<7:0>(v9429)) & 0x3f))
  t169 = (v9445 ^ v9423)
  t170 = (v9492 * v9412)
  t171 = (v9499 ^ v6678)
  t172 = (v9579 + v9543)
  t173 = (v9581 * v7038)
  t174 = (v9572 - v9589)
  t175 = (v9601 + v9593)
  t176 = (v9611 + v9589)
  t177 = (v9886 * v7144)
  t178 = (v9892 - v9894)
  t179 = (v9935 - v9615)
  t180 = (v10122 - v9615)
  t181 = (v10153 + v10132)
  t182 = (v9615 + v10167)
  t183 = (v10231 - v10181)
  t184 = (v10622 - v9615)
  t185 = (v10656 + v10648)
  t186 = (v10693 | v6948)
  t187 = (v10702 | v10695)
  t188 = (v10751 | v10758)
  t189 = (v10789 * v10769)
  t190 = (v10808 + v10791)
  t191 = (v10810 * v7105)
  t192 = (v10846 - v10848)
  t193 = -(v10848)
  t194 = (v10864 - v10858)
  t195 = (v10848 + v10886)
  t196 = -(v10886)
  t197 = (v10944 * v10795)
  t198 = (v10950 + v10946)
  t199 = -(v10966)
  t200 = (v10952 * v10980)
  t201 = (v10980 - v10966)
  t202 = (v10986 - v10976)
  t203 = (v10966 + v11006)
  t204 = -(v11006)
  t205 = (v11063 + v11067)
  t206 = (v11069 * v11071)
  t207 = (v11057 + v11073)
  t208 = (v11063 - v11073)
  t209 = (v11093 * v11067)
  t210 = (v11077 + v11109)
  t211 = (v11121 + v11123)
  t212 = (v11125 + v11085)
  t213 = (v9888 + v11085)
  t214 = (v11095 + v11085)
  t215 = (v11167 - v11109)
  t216 = (v11133 - v11109)
  t217 = (v11141 - v11109)
  t218 = (v11149 - v11109)
  t219 = (v11157 - v11109)
  t220 = (v11227 + v11259)
  t221 = (v11397 * v11399)
  t222 = (v10760 * v11399)
  t223 = (v11409 * v11405)
  t224 = (v11411 + v11401)
  t225 = (v11423 * v11399)
  t226 = (v11405 * v11395)
  t227 = (v11429 + v11425)
  t228 = (v11633 + v11637)
  t229 = (v11639 + v11652)
  t230 = (v11654 * v11071)
  t231 = (v11652 - v11666)
  t232 = (v11633 + v11718)
  t233 = (v11607 + v11726)
  t234 = (v11734 + v11711)
  t235 = (v11752 * v11637)
  t236 = (v11776 + v7888)
  t237 = (v11792 + v11800)
  t238 = (v11878 - v11880)
  t239 = (v11882 * v11679)
  t240 = (v11880 + v11890)
  t241 = (v11913 - v11894)
  t242 = (v11937 - v11929)
  t243 = (v11947 - v11929)
  t244 = (v11982 + v11974)
  t245 = (v12003 * v11679)
  t246 = (v12026 + v12005)
  t247 = (v11754 + v11726)
  t248 = (v11726 + v12048)
  t249 = (v12050 - v12011)
  t250 = (v12005 - v12036)
  t251 = (v12074 + v12066)
  t252 = (v12096 + v12088)
  t253 = (v12118 + v12110)
  t254 = (v12140 + v12132)
  t255 = (v11718 + v11639)
  t256 = (v12040 - v12210)
  t257 = (v12202 - v12210)
  t258 = (v12262 + v11616)
  t259 = (v12264 + v12210)
  t260 = (v12298 + v12296)
  t261 = (v12329 * v12331)
  t262 = (v12337 + v12333)
  t263 = (v12339 * v7183)
  t264 = (v12362 * v12331)
  t265 = (v12368 + v12364)
  t266 = (v12370 * v6867)
  t267 = (v12457 + v12449)
  t268 = (v12542 - v12540)
  t269 = (v12552 + v12544)
  t270 = (v12540 + v7092)
  t271 = (v12576 + v12574)
  t272 = (v12036 + v7073)
  t273 = (v12645 + v12637)
  t274 = (v12647 + v10672)
  t275 = (v12883 * v12881)
  t276 = (v12889 >> 0x20)
  t277 = (v12898 >> 0x3c)
  t278 = (v12891 >> (zext<64>(extract<7:0>(v12900)) & 0x3f))
  t279 = (v12907 ^ v12885)
  t280 = (v12914 * v12881)
  t281 = (v12921 ^ v12879)
  t282 = (v12963 * v12925)
  t283 = (v12969 ^ v12965)
  t284 = (v13005 * v12925)
  t285 = (v13011 ^ v13007)
  t286 = (((v13039 | v13043) == 1) ? v12978 : v13029)
  t287 = (((~(v13049) & ~(v13053)) == 1) ? v13013 : v13045)
  t288 = (v13057 * v12925)
  t289 = (v13063 ^ v12879)
  t290 = (v13065 ^ v13059)
  t291 = (v13079 * v12925)
  t292 = (v13085 - v13081)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2247)
  t350 = extract<55:48>(v2247)
  t351 = extract<47:40>(v2247)
  t352 = extract<39:32>(v2247)
  t353 = extract<31:24>(v2247)
  t354 = extract<23:16>(v2247)
  t355 = extract<15:8>(v2247)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2919)
  t378 = extract<55:48>(v2919)
  t379 = extract<47:40>(v2919)
  t380 = extract<39:32>(v2919)
  t381 = extract<31:24>(v2919)
  t382 = extract<23:16>(v2919)
  t383 = extract<15:8>(v2919)
  t384 = extract<63:56>(v3076)
  t385 = extract<55:48>(v3076)
  t386 = extract<47:40>(v3076)
  t387 = extract<39:32>(v3076)
  t388 = extract<31:24>(v3076)
  t389 = extract<23:16>(v3076)
  t390 = extract<15:8>(v3076)
  t391 = (v3353 - v3360)
  t392 = (extract<31:0>(v3372) & extract<31:0>(v3289))
  t393 = extract<63:56>(v3375)
  t394 = extract<55:48>(v3375)
  t395 = extract<47:40>(v3375)
  t396 = extract<39:32>(v3375)
  t397 = extract<31:24>(v3374)
  t398 = extract<23:16>(v3374)
  t399 = extract<15:8>(v3374)
  t400 = extract<63:56>(v3399)
  t401 = extract<55:48>(v3399)
  t402 = extract<47:40>(v3399)
  t403 = extract<39:32>(v3399)
  t404 = extract<31:24>(v3399)
  t405 = extract<23:16>(v3399)
  t406 = extract<15:8>(v3399)
  t407 = extract<63:56>(v3431)
  t408 = extract<55:48>(v3431)
  t409 = extract<47:40>(v3431)
  t410 = extract<39:32>(v3431)
  t411 = extract<31:24>(v3431)
  t412 = extract<23:16>(v3431)
  t413 = extract<15:8>(v3431)
  t414 = extract<63:56>(v3444)
  t415 = extract<55:48>(v3444)
  t416 = extract<47:40>(v3444)
  t417 = extract<39:32>(v3444)
  t418 = extract<31:24>(v3444)
  t419 = extract<23:16>(v3444)
  t420 = extract<15:8>(v3444)
  t421 = extract<63:56>(v3457)
  t422 = extract<55:48>(v3457)
  t423 = extract<47:40>(v3457)
  t424 = extract<39:32>(v3457)
  t425 = extract<31:24>(v3457)
  t426 = extract<23:16>(v3457)
  t427 = extract<15:8>(v3457)
  t428 = extract<63:56>(v3470)
  t429 = extract<55:48>(v3470)
  t430 = extract<47:40>(v3470)
  t431 = extract<39:32>(v3470)
  t432 = extract<31:24>(v3470)
  t433 = extract<23:16>(v3470)
  t434 = extract<15:8>(v3470)
  t435 = extract<63:56>(v3483)
  t436 = extract<55:48>(v3483)
  t437 = extract<47:40>(v3483)
  t438 = extract<39:32>(v3483)
  t439 = extract<31:24>(v3483)
  t440 = extract<23:16>(v3483)
  t441 = extract<15:8>(v3483)
  t442 = extract<63:56>(v3509)
  t443 = extract<55:48>(v3509)
  t444 = extract<47:40>(v3509)
  t445 = extract<39:32>(v3509)
  t446 = extract<31:24>(v3509)
  t447 = extract<23:16>(v3509)
  t448 = extract<15:8>(v3509)
  t449 = extract<63:56>(v4026)
  t450 = extract<55:48>(v4026)
  t451 = extract<47:40>(v4026)
  t452 = extract<39:32>(v4026)
  t453 = extract<31:24>(v4026)
  t454 = extract<23:16>(v4026)
  t455 = extract<15:8>(v4026)
  t456 = extract<63:56>(v4041)
  t457 = extract<55:48>(v4041)
  t458 = extract<47:40>(v4041)
  t459 = extract<39:32>(v4041)
  t460 = extract<31:24>(v4041)
  t461 = extract<23:16>(v4041)
  t462 = extract<15:8>(v4041)
  t463 = extract<63:56>(v4356)
  t464 = extract<55:48>(v4356)
  t465 = extract<47:40>(v4356)
  t466 = extract<39:32>(v4356)
  t467 = extract<31:24>(v4356)
  t468 = extract<23:16>(v4356)
  t469 = extract<15:8>(v4356)
  t470 = extract<63:56>(v5075)
  t471 = extract<55:48>(v5075)
  t472 = extract<47:40>(v5075)
  t473 = extract<39:32>(v5075)
  t474 = extract<31:24>(v5075)
  t475 = extract<23:16>(v5075)
  t476 = extract<15:8>(v5075)
  t477 = extract<63:56>(v5259)
  t478 = extract<55:48>(v5259)
  t479 = extract<47:40>(v5259)
  t480 = extract<39:32>(v5259)
  t481 = extract<31:24>(v5259)
  t482 = extract<23:16>(v5259)
  t483 = extract<15:8>(v5259)
  t484 = extract<63:56>(v5498)
  t485 = extract<55:48>(v5498)
  t486 = extract<47:40>(v5498)
  t487 = extract<39:32>(v5498)
  t488 = extract<31:24>(v5498)
  t489 = extract<23:16>(v5498)
  t490 = extract<15:8>(v5498)
  t491 = extract<63:56>(v5733)
  t492 = extract<55:48>(v5733)
  t493 = extract<47:40>(v5733)
  t494 = extract<39:32>(v5733)
  t495 = extract<31:24>(v5733)
  t496 = extract<23:16>(v5733)
  t497 = extract<15:8>(v5733)
  t498 = extract<63:56>(v5891)
  t499 = extract<55:48>(v5891)
  t500 = extract<47:40>(v5891)
  t501 = extract<39:32>(v5891)
  t502 = extract<31:24>(v5891)
  t503 = extract<23:16>(v5891)
  t504 = extract<15:8>(v5891)
  t505 = extract<63:56>(v5995)
  t506 = extract<55:48>(v5995)
  t507 = extract<47:40>(v5995)
  t508 = extract<39:32>(v5995)
  t509 = extract<31:24>(v5995)
  t510 = extract<23:16>(v5995)
  t511 = extract<15:8>(v5995)
  t512 = extract<63:56>(v6084)
  t513 = extract<55:48>(v6084)
  t514 = extract<47:40>(v6084)
  t515 = extract<39:32>(v6084)
  t516 = extract<31:24>(v6084)
  t517 = extract<23:16>(v6084)
  t518 = extract<15:8>(v6084)
  t519 = extract<63:56>(v6132)
  t520 = extract<55:48>(v6132)
  t521 = extract<47:40>(v6132)
  t522 = extract<39:32>(v6132)
  t523 = extract<31:24>(v6132)
  t524 = extract<23:16>(v6132)
  t525 = extract<15:8>(v6132)
  t526 = extract<63:56>(v6167)
  t527 = extract<55:48>(v6167)
  t528 = extract<47:40>(v6167)
  t529 = extract<39:32>(v6167)
  t530 = extract<31:24>(v6167)
  t531 = extract<23:16>(v6167)
  t532 = extract<15:8>(v6167)
  t533 = extract<63:56>(v6260)
  t534 = extract<55:48>(v6260)
  t535 = extract<47:40>(v6260)
  t536 = extract<39:32>(v6260)
  t537 = extract<31:24>(v6260)
  t538 = extract<23:16>(v6260)
  t539 = extract<15:8>(v6260)
  t540 = extract<63:56>(v6463)
  t541 = extract<55:48>(v6463)
  t542 = extract<47:40>(v6463)
  t543 = extract<39:32>(v6463)
  t544 = extract<31:24>(v6463)
  t545 = extract<23:16>(v6463)
  t546 = extract<15:8>(v6463)
  t547 = extract<63:56>(v6684)
  t548 = extract<55:48>(v6684)
  t549 = extract<47:40>(v6684)
  t550 = extract<39:32>(v6684)
  t551 = extract<31:24>(v6684)
  t552 = extract<23:16>(v6684)
  t553 = extract<15:8>(v6684)
  t554 = extract<63:56>(v6867)
  t555 = extract<55:48>(v6867)
  t556 = extract<47:40>(v6867)
  t557 = extract<39:32>(v6867)
  t558 = extract<31:24>(v6867)
  t559 = extract<23:16>(v6867)
  t560 = extract<15:8>(v6867)
  t561 = extract<63:56>(v6678)
  t562 = extract<55:48>(v6678)
  t563 = extract<47:40>(v6678)
  t564 = extract<39:32>(v6678)
  t565 = extract<31:24>(v6678)
  t566 = extract<23:16>(v6678)
  t567 = extract<15:8>(v6678)
  t568 = (v6917 - v6924)
  t569 = (extract<31:0>(v6961) & extract<31:0>(v7035))
  t570 = extract<63:56>(v7038)
  t571 = extract<55:48>(v7038)
  t572 = extract<47:40>(v7038)
  t573 = extract<39:32>(v7038)
  t574 = extract<31:24>(v7037)
  t575 = extract<23:16>(v7037)
  t576 = extract<15:8>(v7037)
  t577 = extract<63:56>(v7073)
  t578 = extract<55:48>(v7073)
  t579 = extract<47:40>(v7073)
  t580 = extract<39:32>(v7073)
  t581 = extract<31:24>(v7073)
  t582 = extract<23:16>(v7073)
  t583 = extract<15:8>(v7073)
  t584 = extract<63:56>(v7092)
  t585 = extract<55:48>(v7092)
  t586 = extract<47:40>(v7092)
  t587 = extract<39:32>(v7092)
  t588 = extract<31:24>(v7092)
  t589 = extract<23:16>(v7092)
  t590 = extract<15:8>(v7092)
  t591 = extract<63:56>(v7105)
  t592 = extract<55:48>(v7105)
  t593 = extract<47:40>(v7105)
  t594 = extract<39:32>(v7105)
  t595 = extract<31:24>(v7105)
  t596 = extract<23:16>(v7105)
  t597 = extract<15:8>(v7105)
  t598 = extract<63:56>(v7118)
  t599 = extract<55:48>(v7118)
  t600 = extract<47:40>(v7118)
  t601 = extract<39:32>(v7118)
  t602 = extract<31:24>(v7118)
  t603 = extract<23:16>(v7118)
  t604 = extract<15:8>(v7118)
  t605 = extract<63:56>(v7131)
  t606 = extract<55:48>(v7131)
  t607 = extract<47:40>(v7131)
  t608 = extract<39:32>(v7131)
  t609 = extract<31:24>(v7131)
  t610 = extract<23:16>(v7131)
  t611 = extract<15:8>(v7131)
  t612 = extract<63:56>(v7144)
  t613 = extract<55:48>(v7144)
  t614 = extract<47:40>(v7144)
  t615 = extract<39:32>(v7144)
  t616 = extract<31:24>(v7144)
  t617 = extract<23:16>(v7144)
  t618 = extract<15:8>(v7144)
  t619 = extract<63:56>(v7157)
  t620 = extract<55:48>(v7157)
  t621 = extract<47:40>(v7157)
  t622 = extract<39:32>(v7157)
  t623 = extract<31:24>(v7157)
  t624 = extract<23:16>(v7157)
  t625 = extract<15:8>(v7157)
  t626 = extract<63:56>(v7170)
  t627 = extract<55:48>(v7170)
  t628 = extract<47:40>(v7170)
  t629 = extract<39:32>(v7170)
  t630 = extract<31:24>(v7170)
  t631 = extract<23:16>(v7170)
  t632 = extract<15:8>(v7170)
  t633 = extract<63:56>(v7183)
  t634 = extract<55:48>(v7183)
  t635 = extract<47:40>(v7183)
  t636 = extract<39:32>(v7183)
  t637 = extract<31:24>(v7183)
  t638 = extract<23:16>(v7183)
  t639 = extract<15:8>(v7183)
  t640 = extract<63:56>(v6890)
  t641 = extract<55:48>(v6890)
  t642 = extract<47:40>(v6890)
  t643 = extract<39:32>(v6890)
  t644 = extract<31:24>(v6890)
  t645 = extract<23:16>(v6890)
  t646 = extract<15:8>(v6890)
  t647 = extract<63:56>(v9543)
  t648 = extract<55:48>(v9543)
  t649 = extract<47:40>(v9543)
  t650 = extract<39:32>(v9543)
  t651 = extract<31:24>(v9543)
  t652 = extract<23:16>(v9543)
  t653 = extract<15:8>(v9543)
  t654 = extract<63:56>(v10414)
  t655 = extract<55:48>(v10414)
  t656 = extract<47:40>(v10414)
  t657 = extract<39:32>(v10414)
  t658 = extract<31:24>(v10414)
  t659 = extract<23:16>(v10414)
  t660 = extract<15:8>(v10414)
  t661 = extract<63:56>(v10672)
  t662 = extract<55:48>(v10672)
  t663 = extract<47:40>(v10672)
  t664 = extract<39:32>(v10672)
  t665 = extract<31:24>(v10672)
  t666 = extract<23:16>(v10672)
  t667 = extract<15:8>(v10672)
  t668 = extract<63:56>(v10769)
  t669 = extract<55:48>(v10769)
  t670 = extract<47:40>(v10769)
  t671 = extract<39:32>(v10769)
  t672 = extract<31:24>(v10769)
  t673 = extract<23:16>(v10769)
  t674 = extract<15:8>(v10769)
  t675 = extract<63:56>(v10680)
  t676 = extract<55:48>(v10680)
  t677 = extract<47:40>(v10680)
  t678 = extract<39:32>(v10680)
  t679 = extract<31:24>(v10680)
  t680 = extract<23:16>(v10680)
  t681 = extract<15:8>(v10680)
  t682 = extract<63:56>(v10818)
  t683 = extract<55:48>(v10818)
  t684 = extract<47:40>(v10818)
  t685 = extract<39:32>(v10818)
  t686 = extract<31:24>(v10818)
  t687 = extract<23:16>(v10818)
  t688 = extract<15:8>(v10818)
  t689 = extract<63:56>(v10925)
  t690 = extract<55:48>(v10925)
  t691 = extract<47:40>(v10925)
  t692 = extract<39:32>(v10925)
  t693 = extract<31:24>(v10925)
  t694 = extract<23:16>(v10925)
  t695 = extract<15:8>(v10925)
  t696 = extract<63:56>(v11034)
  t697 = extract<55:48>(v11034)
  t698 = extract<47:40>(v11034)
  t699 = extract<39:32>(v11034)
  t700 = extract<31:24>(v11034)
  t701 = extract<23:16>(v11034)
  t702 = extract<15:8>(v11034)
  t703 = extract<63:56>(v11363)
  t704 = extract<55:48>(v11363)
  t705 = extract<47:40>(v11363)
  t706 = extract<39:32>(v11363)
  t707 = extract<31:24>(v11363)
  t708 = extract<23:16>(v11363)
  t709 = extract<15:8>(v11363)
  t710 = extract<63:56>(v10982)
  t711 = extract<55:48>(v10982)
  t712 = extract<47:40>(v10982)
  t713 = extract<39:32>(v10982)
  t714 = extract<31:24>(v10982)
  t715 = extract<23:16>(v10982)
  t716 = extract<15:8>(v10982)
  t717 = extract<63:56>(v11445)
  t718 = extract<55:48>(v11445)
  t719 = extract<47:40>(v11445)
  t720 = extract<39:32>(v11445)
  t721 = extract<31:24>(v11445)
  t722 = extract<23:16>(v11445)
  t723 = extract<15:8>(v11445)
  t724 = extract<63:56>(v11639)
  t725 = extract<55:48>(v11639)
  t726 = extract<47:40>(v11639)
  t727 = extract<39:32>(v11639)
  t728 = extract<31:24>(v11639)
  t729 = extract<23:16>(v11639)
  t730 = extract<15:8>(v11639)
  t731 = extract<63:56>(v11662)
  t732 = extract<55:48>(v11662)
  t733 = extract<47:40>(v11662)
  t734 = extract<39:32>(v11662)
  t735 = extract<31:24>(v11662)
  t736 = extract<23:16>(v11662)
  t737 = extract<15:8>(v11662)
  t738 = extract<63:56>(v11894)
  t739 = extract<55:48>(v11894)
  t740 = extract<47:40>(v11894)
  t741 = extract<39:32>(v11894)
  t742 = extract<31:24>(v11894)
  t743 = extract<23:16>(v11894)
  t744 = extract<15:8>(v11894)
  t745 = extract<63:56>(v11984)
  t746 = extract<55:48>(v11984)
  t747 = extract<47:40>(v11984)
  t748 = extract<39:32>(v11984)
  t749 = extract<31:24>(v11984)
  t750 = extract<23:16>(v11984)
  t751 = extract<15:8>(v11984)
  t752 = extract<63:56>(v12011)
  t753 = extract<55:48>(v12011)
  t754 = extract<47:40>(v12011)
  t755 = extract<39:32>(v12011)
  t756 = extract<31:24>(v12011)
  t757 = extract<23:16>(v12011)
  t758 = extract<15:8>(v12011)
  t759 = extract<63:56>(v12308)
  t760 = extract<55:48>(v12308)
  t761 = extract<47:40>(v12308)
  t762 = extract<39:32>(v12308)
  t763 = extract<31:24>(v12308)
  t764 = extract<23:16>(v12308)
  t765 = extract<15:8>(v12308)
  t766 = extract<63:56>(v12347)
  t767 = extract<55:48>(v12347)
  t768 = extract<47:40>(v12347)
  t769 = extract<39:32>(v12347)
  t770 = extract<31:24>(v12347)
  t771 = extract<23:16>(v12347)
  t772 = extract<15:8>(v12347)
  t773 = extract<63:56>(v12378)
  t774 = extract<55:48>(v12378)
  t775 = extract<47:40>(v12378)
  t776 = extract<39:32>(v12378)
  t777 = extract<31:24>(v12378)
  t778 = extract<23:16>(v12378)
  t779 = extract<15:8>(v12378)
  t780 = extract<63:56>(v12467)
  t781 = extract<55:48>(v12467)
  t782 = extract<47:40>(v12467)
  t783 = extract<39:32>(v12467)
  t784 = extract<31:24>(v12467)
  t785 = extract<23:16>(v12467)
  t786 = extract<15:8>(v12467)
  t787 = extract<63:56>(v12586)
  t788 = extract<55:48>(v12586)
  t789 = extract<47:40>(v12586)
  t790 = extract<39:32>(v12586)
  t791 = extract<31:24>(v12586)
  t792 = extract<23:16>(v12586)
  t793 = extract<15:8>(v12586)
  t794 = extract<63:56>(v12713)
  t795 = extract<55:48>(v12713)
  t796 = extract<47:40>(v12713)
  t797 = extract<39:32>(v12713)
  t798 = extract<31:24>(v12713)
  t799 = extract<23:16>(v12713)
  t800 = extract<15:8>(v12713)
  t801 = extract<63:56>(v12717)
  t802 = extract<55:48>(v12717)
  t803 = extract<47:40>(v12717)
  t804 = extract<39:32>(v12717)
  t805 = extract<31:24>(v12717)
  t806 = extract<23:16>(v12717)
  t807 = extract<15:8>(v12717)
  t808 = extract<63:56>(v12737)
  t809 = extract<55:48>(v12737)
  t810 = extract<47:40>(v12737)
  t811 = extract<39:32>(v12737)
  t812 = extract<31:24>(v12737)
  t813 = extract<23:16>(v12737)
  t814 = extract<15:8>(v12737)
  t815 = extract<63:56>(v12733)
  t816 = extract<55:48>(v12733)
  t817 = extract<47:40>(v12733)
  t818 = extract<39:32>(v12733)
  t819 = extract<31:24>(v12733)
  t820 = extract<23:16>(v12733)
  t821 = extract<15:8>(v12733)
  t822 = extract<63:56>(v12691)
  t823 = extract<55:48>(v12691)
  t824 = extract<47:40>(v12691)
  t825 = extract<39:32>(v12691)
  t826 = extract<31:24>(v12691)
  t827 = extract<23:16>(v12691)
  t828 = extract<15:8>(v12691)
  t829 = extract<63:56>(v12747)
  t830 = extract<55:48>(v12747)
  t831 = extract<47:40>(v12747)
  t832 = extract<39:32>(v12747)
  t833 = extract<31:24>(v12747)
  t834 = extract<23:16>(v12747)
  t835 = extract<15:8>(v12747)
  t836 = extract<63:56>(v12725)
  t837 = extract<55:48>(v12725)
  t838 = extract<47:40>(v12725)
  t839 = extract<39:32>(v12725)
  t840 = extract<31:24>(v12725)
  t841 = extract<23:16>(v12725)
  t842 = extract<15:8>(v12725)
  t843 = extract<63:56>(v12877)
  t844 = extract<55:48>(v12877)
  t845 = extract<47:40>(v12877)
  t846 = extract<39:32>(v12877)
  t847 = extract<31:24>(v12877)
  t848 = extract<23:16>(v12877)
  t849 = extract<15:8>(v12877)
  t850 = -(v12978)
  t851 = -(v13022)
  t852 = extract<7:0>(v13081)
  t853 = (0x2 * extract<7:0>(v13081))
  t854 = (0x3 * extract<7:0>(v13081))
  t855 = (0x4 * extract<7:0>(v13081))
  t856 = (0x5 * extract<7:0>(v13081))
  t857 = (0x6 * extract<7:0>(v13081))
  t858 = (0x7 * extract<7:0>(v13081))
  t859 = (0x8 * extract<7:0>(v13081))
  t860 = (0x9 * extract<7:0>(v13081))
  t861 = (0xa * extract<7:0>(v13081))
  t862 = (0xb * extract<7:0>(v13081))
  t863 = (0xc * extract<7:0>(v13081))
  t864 = (0xd * extract<7:0>(v13081))
  t865 = (0xe * extract<7:0>(v13081))
  t866 = (0xf * extract<7:0>(v13081))
  t867 = (0x10 * extract<7:0>(v13081))
  t868 = (0x11 * extract<7:0>(v13081))
  t869 = (0x12 * extract<7:0>(v13081))
  t870 = (0x13 * extract<7:0>(v13081))
  t871 = (0x14 * extract<7:0>(v13081))
  t872 = (0x15 * extract<7:0>(v13081))
  t873 = (0x16 * extract<7:0>(v13081))
  t874 = (0x17 * extract<7:0>(v13081))
  t875 = (0x18 * extract<7:0>(v13081))
  t876 = (0x19 * extract<7:0>(v13081))
  t877 = (0x1a * extract<7:0>(v13081))
  t878 = (0x1b * extract<7:0>(v13081))
  t879 = (0x1c * extract<7:0>(v13081))
  t880 = (0x1d * extract<7:0>(v13081))
  t881 = (0x1e * extract<7:0>(v13081))
  t882 = (0x1f * extract<7:0>(v13081))
  t883 = (0x20 * extract<7:0>(v13081))
  t884 = (0x21 * extract<7:0>(v13081))
  t885 = (0x22 * extract<7:0>(v13081))
  t886 = (0x23 * extract<7:0>(v13081))
  t887 = (0x24 * extract<7:0>(v13081))
  t888 = (0x25 * extract<7:0>(v13081))
  t889 = (0x26 * extract<7:0>(v13081))
  t890 = (0x27 * extract<7:0>(v13081))
  t891 = (0x28 * extract<7:0>(v13081))
  t892 = (0x29 * extract<7:0>(v13081))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18083df6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eaf061: mov rbp, rsp
    rbp = v2770;

    // 0x180eaf06b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180eaf073: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180eaf07b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180eaf0a3: mov r9, rsi
    r9 = v2824;

    // 0x180eaf0b4: mov r8, rsi
    r8 = v2841;

    // 0x180eaf0c7: imul rcx, r9
    rcx = v2861;

    // 0x180eaf0f0: mov r10, r9
    r10 = v2904;

    // 0x180eaf0f7: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x180eaf124: mov r9, rax
    r9 = v2919;

    // 0x180eaf127: sub r9, rdi
    r9 = t2;

    // 0x180eaf12a: add r8, r9
    r8 = t3;

    // 0x180eaf168: sub r9, r8
    r9 = v3042;

    // 0x180eaf178: add r8, rdi
    r8 = v2955;

    // 0x180eaf17b: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x180eaf191: mov r11, r13
    r11 = v3076;

    // 0x180eaf194: xor r11, r9
    r11 = t4;

    // 0x180eaf197: imul r11, r9
    r11 = t5;

    // 0x180eaf19b: mov rcx, r11
    rcx = v3093;

    // 0x180eaf19e: shr rcx, 0x3c
    rcx = t6;

    // 0x180eaf1a2: mov rdi, r11
    rdi = v3093;

    // 0x180eaf1a5: shr rdi, 0x20
    rdi = t7;

    // 0x180eaf1a9: shr rdi, cl
    rdi = t8;

    // 0x180eaf1ac: add r8, r10
    r8 = v3068;

    // 0x180eaf1af: xor rdi, r11
    rdi = t9;

    // 0x180eaf1b2: imul rdi, r9
    rdi = t10;

    // 0x180eaf1c0: mov r10, r13
    r10 = v3076;

    // 0x180eaf1c3: xor r10, r9
    r10 = t11;

    // 0x180eaf1c6: imul r10, r9
    r10 = t12;

    // 0x180eaf1ca: mov rcx, r10
    rcx = v3152;

    // 0x180eaf1cd: shr rcx, 0x3c
    rcx = t13;

    // 0x180eaf1d1: mov r11, r10
    r11 = v3152;

    // 0x180eaf1d4: shr r11, 0x20
    r11 = t14;

    // 0x180eaf1d8: shr r11, cl
    r11 = t15;

    // 0x180eaf1db: xor r11, r10
    r11 = t16;

    // 0x180eaf1de: imul r11, r9
    r11 = t17;

    // 0x180eaf1e2: xor r11, rdi
    r11 = t18;

    // 0x180eaf1ef: xor r9, r11
    r9 = t19;

    // 0x180eaf1fc: mov r11, r13
    r11 = v3076;

    // 0x180eaf1ff: xor r11, r10
    r11 = t20;

    // 0x180eaf202: imul r11, r10
    r11 = t21;

    // 0x180eaf206: mov rcx, r11
    rcx = v3219;

    // 0x180eaf209: shr rcx, 0x3c
    rcx = t22;

    // 0x180eaf20d: mov rbx, r11
    rbx = v3219;

    // 0x180eaf210: shr rbx, 0x20
    rbx = t23;

    // 0x180eaf214: shr rbx, cl
    rbx = t24;

    // 0x180eaf217: xor rbx, r11
    rbx = t25;

    // 0x180eaf21a: imul rbx, r10
    rbx = t26;

    // 0x180eaf21e: xor rbx, rdi
    rbx = t27;

    // 0x180eaf22b: xor rcx, rbx
    rcx = t28;

    // 0x180eaf230: or rcx, r9
    rcx = t29;

    // 0x180eaf233: sete bl
    rbx = t30;

    // 0x180eaf240: mov r10, r13
    r10 = v3076;

    // 0x180eaf24a: xor r10, r9
    r10 = t31;

    // 0x180eaf24d: imul r10, r9
    r10 = t32;

    // 0x180eaf251: mov rcx, r10
    rcx = v3313;

    // 0x180eaf254: shr rcx, 0x3c
    rcx = t33;

    // 0x180eaf258: mov r11, r10
    r11 = v3313;

    // 0x180eaf25b: shr r11, 0x20
    r11 = t34;

    // 0x180eaf25f: shr r11, cl
    r11 = t35;

    // 0x180eaf262: xor r11, r10
    r11 = t36;

    // 0x180eaf265: imul r11, r9
    r11 = t37;

    // 0x180eaf269: xor r11, rdi
    r11 = t38;

    // 0x180eaf27e: sete al
    rax = t39;

    // 0x180eaf281: and eax, ebx
    rax = t40;

    // 0x180eaf291: imul rcx, rax
    rcx = t41;

    // 0x180eaf295: add rcx, qword ptr [r12 + 0x50]
    rcx = t42;

    // 0x180eaf2a1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180eaf2ac: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180eaf2b8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180eaf2c4: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180eaf2d3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180eaf2e2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180eaf300: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180eaf30c: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180eaf314: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180eaf34e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3020;

    // 0x180eaf358: imul r8, rsi
    r8 = v3560;

    // 0x180eaf3ac: add r8, rsi
    r8 = v3623;

    // 0x180eaf3b3: sub rcx, rsi
    rcx = v3660;

    // 0x180eaf3d4: mov rsi, r9
    rsi = v3457;

    // 0x180eaf3d7: sub rsi, rcx
    rsi = t43;

    // 0x180eaf3e4: add r8, rsi
    r8 = t44;

    // 0x180eaf3f8: mov rdx, r10
    rdx = v3570;

    // 0x180eaf405: xor r13, r10
    r13 = t45;

    // 0x180eaf408: imul r13, r10
    r13 = t46;

    // 0x180eaf40c: mov rcx, r13
    rcx = v3774;

    // 0x180eaf40f: shr rcx, 0x3c
    rcx = t47;

    // 0x180eaf413: mov r9, r13
    r9 = v3774;

    // 0x180eaf416: shr r9, 0x20
    r9 = t48;

    // 0x180eaf41a: shr r9, cl
    r9 = t49;

    // 0x180eaf41d: add rsi, r8
    rsi = v3751;

    // 0x180eaf420: xor r9, r13
    r9 = t50;

    // 0x180eaf423: imul r9, r10
    r9 = t51;

    // 0x180eaf427: xor r9, rdi
    r9 = t52;

    // 0x180eaf434: mov r11, r15
    r11 = v3522;

    // 0x180eaf437: xor r11, r10
    r11 = v3829;

    // 0x180eaf43e: mov rcx, r11
    rcx = v3840;

    // 0x180eaf445: mov rdi, r11
    rdi = v3840;

    // 0x180eaf459: add r8, r9
    r8 = t53;

    // 0x180eaf46d: mov r11, r15
    r11 = v3522;

    // 0x180eaf470: xor r11, r10
    r11 = v3890;

    // 0x180eaf477: mov rcx, r11
    rcx = v3901;

    // 0x180eaf47e: mov r9, r11
    r9 = v3901;

    // 0x180eaf485: shr r9, cl
    r9 = v3916;

    // 0x180eaf49c: mov r11, r15
    r11 = v3522;

    // 0x180eaf49f: xor r11, r10
    r11 = v3948;

    // 0x180eaf4a6: mov rcx, r11
    rcx = v3959;

    // 0x180eaf4ad: mov rbx, r11
    rbx = v3959;

    // 0x180eaf4e5: imul r9, qword ptr [rbp - 0x80]
    r9 = t54;

    // 0x180eaf4ee: add rax, r9
    rax = t55;

    // 0x180eaf4f8: mov rax, qword ptr [rbp - 0x10]
    rax = v3701;

    // 0x180eaf504: imul r8, qword ptr [rbp - 0x30]
    r8 = t56;

    // 0x180eaf509: mov r13, r14
    r13 = v2796;

    // 0x180eaf517: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2824;

    // 0x180eaf52b: sub r9, r8
    r9 = t57;

    // 0x180eaf52e: imul r9, rax
    r9 = v4120;

    // 0x180eaf542: mov r11, r15
    r11 = v3522;

    // 0x180eaf545: xor r11, r10
    r11 = v4141;

    // 0x180eaf54c: mov rcx, r11
    rcx = v4152;

    // 0x180eaf553: mov r14, r11
    r14 = v4152;

    // 0x180eaf57b: mov rbx, rax
    rbx = v4223;

    // 0x180eaf588: mov r11, r15
    r11 = v3522;

    // 0x180eaf58b: xor r11, r10
    r11 = v4227;

    // 0x180eaf592: mov rcx, r11
    rcx = v4238;

    // 0x180eaf599: mov r14, r11
    r14 = v4238;

    // 0x180eaf5bd: add r9, r8
    r9 = t58;

    // 0x180eaf5c0: mov rax, r14
    rax = v4298;

    // 0x180eaf5c3: sub rax, r9
    rax = t59;

    // 0x180eaf5d0: add rcx, rax
    rcx = t60;

    // 0x180eaf5d7: add rcx, r9
    rcx = v4316;

    // 0x180eaf5da: mov r14, rcx
    r14 = v4348;

    // 0x180eaf5e7: mov r9, r15
    r9 = v3522;

    // 0x180eaf5ea: xor r9, r8
    r9 = v4358;

    // 0x180eaf5f1: mov rcx, r9
    rcx = v4369;

    // 0x180eaf5f8: mov rdi, r9
    rdi = v4369;

    // 0x180eaf60c: mov r11, r15
    r11 = v3522;

    // 0x180eaf60f: xor r11, r10
    r11 = v4398;

    // 0x180eaf616: mov rcx, r11
    rcx = v4409;

    // 0x180eaf61d: mov rax, r11
    rax = v4409;

    // 0x180eaf64f: mov r9, r15
    r9 = v3522;

    // 0x180eaf652: xor r9, rdi
    r9 = v4476;

    // 0x180eaf659: mov rcx, r9
    rcx = v4487;

    // 0x180eaf660: mov r10, r9
    r10 = v4487;

    // 0x180eaf684: mov r10, qword ptr [rbp - 0x28]
    r10 = v2904;

    // 0x180eaf695: sub r11, r14
    r11 = t61;

    // 0x180eaf6b3: mov r8, r15
    r8 = v3522;

    // 0x180eaf6ba: xor r8, rdi
    r8 = v4590;

    // 0x180eaf6c1: mov rcx, r8
    rcx = v4612;

    // 0x180eaf6c8: mov r9, r8
    r9 = v4612;

    // 0x180eaf6d2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3672;

    // 0x180eaf6d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4062;

    // 0x180eaf705: mov r9, rdx
    r9 = v4697;

    // 0x180eaf712: xor r15, rdx
    r15 = v4706;

    // 0x180eaf719: mov rcx, r15
    rcx = v4715;

    // 0x180eaf724: mov rdi, r15
    rdi = v4715;

    // 0x180eaf73c: mov rax, rdi
    rax = v4766;

    // 0x180eaf73f: sub rax, r14
    rax = t62;

    // 0x180eaf742: mov r10, r14
    r10 = v4356;

    // 0x180eaf753: sub rax, r11
    rax = v4786;

    // 0x180eaf760: add rbx, rax
    rbx = t63;

    // 0x180eaf76d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3528;

    // 0x180eaf774: mov rdx, r8
    rdx = v4838;

    // 0x180eaf777: xor rdx, rax
    rdx = v4836;

    // 0x180eaf77e: mov rcx, rdx
    rcx = v4849;

    // 0x180eaf785: mov r15, rdx
    r15 = v4849;

    // 0x180eaf79c: mov rdi, r8
    rdi = v4838;

    // 0x180eaf79f: xor rdi, rsi
    rdi = v4885;

    // 0x180eaf7a6: mov rcx, rdi
    rcx = v4896;

    // 0x180eaf7ad: mov rdx, rdi
    rdx = v4896;

    // 0x180eaf7cf: mov rsi, r8
    rsi = v4838;

    // 0x180eaf7d2: xor rsi, rax
    rsi = v4947;

    // 0x180eaf7d9: mov rcx, rsi
    rcx = v4958;

    // 0x180eaf7e0: mov rdi, rsi
    rdi = v4958;

    // 0x180eaf819: mov r14, r9
    r14 = v4704;

    // 0x180eaf82d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3020;

    // 0x180eaf838: add r9, r10
    r9 = v4794;

    // 0x180eaf849: sub rdi, r9
    rdi = t64;

    // 0x180eaf85a: mov r11, rdx
    r11 = v5104;

    // 0x180eaf877: mov rsi, r8
    rsi = v4838;

    // 0x180eaf87a: xor rsi, rdx
    rsi = v5150;

    // 0x180eaf881: mov rcx, rsi
    rcx = v5161;

    // 0x180eaf888: mov rdi, rsi
    rdi = v5161;

    // 0x180eaf88f: shr rdi, cl
    rdi = v5176;

    // 0x180eaf8c7: add rax, qword ptr [rbp - 0x60]
    rax = t65;

    // 0x180eaf8cb: mov r9, qword ptr [rbp - 0x68]
    r9 = v3509;

    // 0x180eaf8d3: mov rsi, r8
    rsi = v4838;

    // 0x180eaf8d6: sub r9, r8
    r9 = v5259;

    // 0x180eaf8d9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4269;

    // 0x180eaf8e0: mov rcx, r8
    rcx = v5282;

    // 0x180eaf8e3: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4100;

    // 0x180eaf8e7: or rcx, rbx
    rcx = v5286;

    // 0x180eaf8ea: imul rcx, r9
    rcx = v5274;

    // 0x180eaf8ee: sub rax, rsi
    rax = v5251;

    // 0x180eaf8f1: mov rdx, rsi
    rdx = v5272;

    // 0x180eaf8f4: sub rax, rcx
    rax = t66;

    // 0x180eaf901: add rsi, rax
    rsi = t67;

    // 0x180eaf904: mov al, byte ptr [rbp - 0x50]
    rax = t68;

    // 0x180eaf90a: or al, byte ptr [rbp - 0x38]
    rax = t69;

    // 0x180eaf915: mov r10, r14
    r10 = v5038;

    // 0x180eaf918: or r10, r11
    r10 = v5121;

    // 0x180eaf91b: mov rax, qword ptr [rbp - 0x18]
    rax = v4564;

    // 0x180eaf927: or rax, rbx
    rax = v5286;

    // 0x180eaf92a: or rax, r8
    rax = v5380;

    // 0x180eaf92d: mov r14, r8
    r14 = v5282;

    // 0x180eaf930: or rax, r10
    rax = v5387;

    // 0x180eaf937: mov r12, qword ptr [rbp - 0x20]
    r12 = v5224;

    // 0x180eaf93b: or r10, r12
    r10 = v5414;

    // 0x180eaf93e: sub r9, rcx
    r9 = t70;

    // 0x180eaf941: sub r9, rsi
    r9 = v5423;

    // 0x180eaf94c: mov rax, qword ptr [rbp - 0x40]
    rax = v3522;

    // 0x180eaf950: sub rax, rdx
    rax = v5454;

    // 0x180eaf953: or r10, r13
    r10 = v5347;

    // 0x180eaf964: imul rdi, qword ptr [rbp - 0x30]
    rdi = t71;

    // 0x180eaf96d: lea rax, [rcx + rdx]
    rax = v5295;

    // 0x180eaf975: add r10, rdx
    r10 = v5307;

    // 0x180eaf978: mov rax, rdx
    rax = v5307;

    // 0x180eaf985: xor rax, r11
    rax = v5521;

    // 0x180eaf98c: mov rcx, rax
    rcx = v5530;

    // 0x180eaf993: mov rdx, rax
    rdx = v5530;

    // 0x180eaf9a7: add r9, rdi
    r9 = t72;

    // 0x180eaf9aa: imul r9, rbx
    r9 = v5561;

    // 0x180eaf9ae: sub rdi, r9
    rdi = t73;

    // 0x180eaf9bb: add rcx, rdi
    rcx = t74;

    // 0x180eaf9c6: sub rdi, rcx
    rdi = v5573;

    // 0x180eaf9d3: add r8, rdi
    r8 = t75;

    // 0x180eaf9e9: sub rdx, qword ptr [rbp - 0xb0]
    rdx = t76;

    // 0x180eaf9f0: sub rdx, qword ptr [rbp - 0xb8]
    rdx = v5657;

    // 0x180eaf9f7: sub rdx, qword ptr [rbp - 0xc0]
    rdx = v5665;

    // 0x180eaf9fe: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5106;

    // 0x180eafa05: sub rdx, r11
    rdx = v5673;

    // 0x180eafa12: add rax, rdx
    rax = t77;

    // 0x180eafa15: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5075;

    // 0x180eafa19: add rsi, qword ptr [rbp - 0x88]
    rsi = t78;

    // 0x180eafa20: add rsi, r11
    rsi = v5703;

    // 0x180eafa31: add rsi, rdx
    rsi = t79;

    // 0x180eafa34: add rsi, rax
    rsi = v5725;

    // 0x180eafa45: imul rax, rbx
    rax = v5752;

    // 0x180eafa62: sub rax, r11
    rax = v5780;

    // 0x180eafa72: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4704;

    // 0x180eafa7d: sub rdi, r8
    rdi = v5606;

    // 0x180eafa80: lea rax, [rdi + rdx]
    rax = t80;

    // 0x180eafa84: add rax, 0x1e252
    rax = t81;

    // 0x180eafa92: or rcx, r13
    rcx = v5347;

    // 0x180eafa95: mov rax, qword ptr [rbp - 0xf8]
    rax = v3431;

    // 0x180eafa9c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3483;

    // 0x180eafaa3: sub rax, rdx
    rax = t82;

    // 0x180eafab5: imul rax, r14
    rax = v5856;

    // 0x180eafab9: add rax, rdx
    rax = t83;

    // 0x180eafabc: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2673;

    // 0x180eafad1: mov r8, qword ptr [rbp - 0x80]
    r8 = v3444;

    // 0x180eafad5: imul r13, r8
    r13 = t84;

    // 0x180eafad9: mov rax, rcx
    rax = v5845;

    // 0x180eafadc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4041;

    // 0x180eafae3: imul rax, rdx
    rax = v5933;

    // 0x180eafae7: add r13, rax
    r13 = t85;

    // 0x180eafaea: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4026;

    // 0x180eafaee: sub rsi, rax
    rsi = t86;

    // 0x180eafaf1: sub rdx, rax
    rdx = t87;

    // 0x180eafaf4: mov rax, rdx
    rax = v5957;

    // 0x180eafaf7: mov rdx, rsi
    rdx = v5949;

    // 0x180eafafa: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5104;

    // 0x180eafb05: add r13, rdx
    r13 = v5939;

    // 0x180eafb08: sub rax, rdx
    rax = v5965;

    // 0x180eafb0f: add rax, r13
    rax = v5975;

    // 0x180eafb16: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3457;

    // 0x180eafb1d: mov rdx, r8
    rdx = v5925;

    // 0x180eafb20: sub rdx, r13
    rdx = t88;

    // 0x180eafb23: imul rcx, rdx
    rcx = v6018;

    // 0x180eafb27: mov r8, qword ptr [rbp - 0x60]
    r8 = v5259;

    // 0x180eafb2b: sub r8, r13
    r8 = t89;

    // 0x180eafb2e: sub r8, rcx
    r8 = t90;

    // 0x180eafb31: sub rdx, rcx
    rdx = t91;

    // 0x180eafb34: lea rax, [rcx + r13]
    rax = t92;

    // 0x180eafb3c: add rax, r8
    rax = v6056;

    // 0x180eafb3f: mov rcx, rdx
    rcx = v6048;

    // 0x180eafb42: sub rcx, r8
    rcx = v6070;

    // 0x180eafb49: add rcx, rax
    rcx = v6062;

    // 0x180eafb4c: mov rdx, rbx
    rdx = v5899;

    // 0x180eafb56: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3496;

    // 0x180eafb5d: sub r13, rcx
    r13 = t93;

    // 0x180eafb60: mov rax, qword ptr [rbp - 0x50]
    rax = v5396;

    // 0x180eafb64: or rax, r12
    rax = v6115;

    // 0x180eafb67: mov rbx, r12
    rbx = v5414;

    // 0x180eafb6a: imul r13, rax
    r13 = v6107;

    // 0x180eafb6e: mov r8, rax
    r8 = v6117;

    // 0x180eafb71: add r13, rcx
    r13 = t94;

    // 0x180eafb7b: mov rax, qword ptr [rbp - 0xe8]
    rax = v3076;

    // 0x180eafb82: mov r12, qword ptr [rbp - 0x108]
    r12 = v3470;

    // 0x180eafb89: sub r12, rax
    r12 = t95;

    // 0x180eafb8c: imul r12, r14
    r12 = v6155;

    // 0x180eafb90: add r12, rax
    r12 = t96;

    // 0x180eafbae: mov r14, rcx
    r14 = v6195;

    // 0x180eafbbe: imul rcx, r8
    rcx = v6207;

    // 0x180eafbd9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5498;

    // 0x180eafbdd: add rcx, qword ptr [rbp - 0x38]
    rcx = v6248;

    // 0x180eafbe1: mov rax, qword ptr [rbp - 0x68]
    rax = v5439;

    // 0x180eafbe5: add rax, rcx
    rax = v6250;

    // 0x180eafbf6: mov r12, rdx
    r12 = v6092;

    // 0x180eafc03: imul rax, qword ptr [rbp - 0x70]
    rax = v6292;

    // 0x180eafc0f: add rax, r11
    rax = v6298;

    // 0x180eafc1f: add rcx, r15
    rcx = v6316;

    // 0x180eafc29: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5830;

    // 0x180eafc2d: sub rdi, rdx
    rdi = v5812;

    // 0x180eafc3a: add rax, rdi
    rax = t97;

    // 0x180eafc41: sub rdi, rax
    rdi = v6345;

    // 0x180eafc4e: add rcx, rdi
    rcx = t98;

    // 0x180eafc55: add r9, qword ptr [rbp - 0x110]
    r9 = t99;

    // 0x180eafc5c: add r9, qword ptr [rbp - 0x30]
    r9 = v6389;

    // 0x180eafc60: add r9, qword ptr [rbp - 0x18]
    r9 = v6397;

    // 0x180eafc64: add r9, rdx
    r9 = v6405;

    // 0x180eafc67: add r9, rax
    r9 = v6413;

    // 0x180eafc6a: add r9, rcx
    r9 = v6421;

    // 0x180eafc77: add rax, r9
    rax = t100;

    // 0x180eafc7a: add rax, qword ptr [rbp - 0x10]
    rax = t101;

    // 0x180eafc85: pop rbp
    rbp = v2057;

    // 0x18175e3d4: mov rbp, rsp
    rbp = v6468;

    // 0x18175e3de: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x18175e3e6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18175e3ee: mov r14, qword ptr [r12 + 0x198]
    r14 = v6324;

    // 0x18175e427: mov r9, r8
    r9 = v6534;

    // 0x18175e435: mov rax, rdi
    rax = v6549;

    // 0x18175e438: mov r13, rdi
    r13 = v6549;

    // 0x18175e43b: mov r8, rcx
    r8 = v6492;

    // 0x18175e449: mov rcx, rax
    rcx = v6568;

    // 0x18175e46d: mov r9, r10
    r9 = v6490;

    // 0x18175e470: xor r9, r8
    r9 = t102;

    // 0x18175e473: imul r9, r8
    r9 = t103;

    // 0x18175e477: mov rcx, r9
    rcx = v6630;

    // 0x18175e47a: shr rcx, 0x3c
    rcx = t104;

    // 0x18175e47e: mov r11, r9
    r11 = v6630;

    // 0x18175e481: shr r11, 0x20
    r11 = t105;

    // 0x18175e485: shr r11, cl
    r11 = t106;

    // 0x18175e488: add rsi, rdi
    rsi = v6611;

    // 0x18175e48b: xor r11, r9
    r11 = t107;

    // 0x18175e48e: imul r11, r8
    r11 = t108;

    // 0x18175e492: mov r15, r11
    r15 = v6674;

    // 0x18175e49f: mov r8, r10
    r8 = v6490;

    // 0x18175e4a2: mov rbx, r10
    rbx = v6490;

    // 0x18175e4a5: xor r8, r9
    r8 = t109;

    // 0x18175e4a8: imul r8, r9
    r8 = t110;

    // 0x18175e4ac: mov rcx, r8
    rcx = v6693;

    // 0x18175e4af: shr rcx, 0x3c
    rcx = t111;

    // 0x18175e4b3: mov rdi, r8
    rdi = v6693;

    // 0x18175e4b6: shr rdi, 0x20
    rdi = t112;

    // 0x18175e4ba: shr rdi, cl
    rdi = t113;

    // 0x18175e4bd: xor rdi, r8
    rdi = t114;

    // 0x18175e4ca: mov r11, rbx
    r11 = v6684;

    // 0x18175e4d4: xor r11, r10
    r11 = t115;

    // 0x18175e4d7: imul r11, r10
    r11 = t116;

    // 0x18175e4db: mov rcx, r11
    rcx = v6751;

    // 0x18175e4de: shr rcx, 0x3c
    rcx = t117;

    // 0x18175e4e2: mov r8, r11
    r8 = v6751;

    // 0x18175e4e5: shr r8, 0x20
    r8 = t118;

    // 0x18175e4e9: shr r8, cl
    r8 = t119;

    // 0x18175e4ec: imul rdi, r9
    rdi = t120;

    // 0x18175e4f0: xor r8, r11
    r8 = t121;

    // 0x18175e4f3: imul r8, r10
    r8 = t122;

    // 0x18175e501: mov r10, rbx
    r10 = v6684;

    // 0x18175e504: xor r10, r9
    r10 = t123;

    // 0x18175e507: imul r10, r9
    r10 = t124;

    // 0x18175e50b: mov rcx, r10
    rcx = v6806;

    // 0x18175e50e: shr rcx, 0x3c
    rcx = t125;

    // 0x18175e512: mov r11, r10
    r11 = v6806;

    // 0x18175e515: shr r11, 0x20
    r11 = t126;

    // 0x18175e519: shr r11, cl
    r11 = t127;

    // 0x18175e51c: xor r11, r10
    r11 = t128;

    // 0x18175e51f: imul r11, r9
    r11 = t129;

    // 0x18175e52d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18175e53c: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x18175e544: add r9, rcx
    r9 = t130;

    // 0x18175e547: mov r10, r9
    r10 = v6882;

    // 0x18175e54e: xor rdi, r15
    rdi = t131;

    // 0x18175e551: xor r8, r15
    r8 = t132;

    // 0x18175e554: xor r11, r15
    r11 = t133;

    // 0x18175e569: setne bl
    rbx = t134;

    // 0x18175e573: sete r9b
    r9 = t135;

    // 0x18175e584: xor rcx, r8
    rcx = t136;

    // 0x18175e587: setne r11b
    r11 = t137;

    // 0x18175e59f: xor r8, rdi
    r8 = t138;

    // 0x18175e5a2: setne r11b
    r11 = t139;

    // 0x18175e5af: or r8, rcx
    r8 = t140;

    // 0x18175e5b2: sete dil
    rdi = t141;

    // 0x18175e5b6: and r9d, edi
    r9 = t142;

    // 0x18175e5c7: imul rcx, r9
    rcx = t143;

    // 0x18175e5d2: add rcx, qword ptr [r12 + 0x50]
    rcx = t144;

    // 0x18175e5de: mov rcx, qword ptr [r12]
    rcx = v5733;

    // 0x18175e5e9: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18175e5f5: mov rcx, qword ptr [r12 + 0x38]
    rcx = v5891;

    // 0x18175e601: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5995;

    // 0x18175e60d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6084;

    // 0x18175e619: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6132;

    // 0x18175e628: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6167;

    // 0x18175e637: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18175e646: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5511;

    // 0x18175e68e: mov rax, rdi
    rax = v7254;

    // 0x18175e695: mov rsi, r13
    rsi = v6553;

    // 0x18175e698: sub rsi, r10
    rsi = t145;

    // 0x18175e69b: sub rsi, rcx
    rsi = t146;

    // 0x18175e6a8: add rdi, rsi
    rdi = t147;

    // 0x18175e6b0: imul rdi, rdx
    rdi = v7289;

    // 0x18175e6b4: add rcx, r10
    rcx = t148;

    // 0x18175e6b7: add rcx, rdi
    rcx = t149;

    // 0x18175e6d5: mov r13, r14
    r13 = v6494;

    // 0x18175e6df: sub rdi, r10
    rdi = t150;

    // 0x18175e6e2: mov rbx, r10
    rbx = v6890;

    // 0x18175e6e9: mov rsi, rdi
    rsi = v7343;

    // 0x18175e6ec: sub rsi, r8
    rsi = t151;

    // 0x18175e6f9: mov r11, rcx
    r11 = v7328;

    // 0x18175e6fc: mov r14, rcx
    r14 = v7328;

    // 0x18175e6ff: xor r11, r10
    r11 = v7374;

    // 0x18175e706: mov rcx, r11
    rcx = v7387;

    // 0x18175e70d: mov rdx, r11
    rdx = v7387;

    // 0x18175e714: shr rdx, cl
    rdx = v7402;

    // 0x18175e721: add r9, rsi
    r9 = t152;

    // 0x18175e735: mov r10, r14
    r10 = v7378;

    // 0x18175e738: mov r15, r14
    r15 = v7378;

    // 0x18175e73b: xor r10, rsi
    r10 = v7437;

    // 0x18175e742: mov rcx, r10
    rcx = v7450;

    // 0x18175e749: mov r11, r10
    r11 = v7450;

    // 0x18175e75d: mov r14, r11
    r14 = v7486;

    // 0x18175e777: mov rsi, r15
    rsi = v7441;

    // 0x18175e77a: mov rax, r15
    rax = v7441;

    // 0x18175e784: xor rsi, rdx
    rsi = v7508;

    // 0x18175e78b: mov rcx, rsi
    rcx = v7532;

    // 0x18175e792: mov r11, rsi
    r11 = v7532;

    // 0x18175e7a3: mov rdx, r14
    rdx = v7497;

    // 0x18175e7ca: mov r12, rsi
    r12 = v7603;

    // 0x18175e7cd: mov rsi, rbx
    rsi = v7351;

    // 0x18175e7d0: mov r15, qword ptr [rbp - 0x48]
    r15 = v6492;

    // 0x18175e7d4: sub rsi, r15
    rsi = t153;

    // 0x18175e7d9: or rcx, r10
    rcx = v7501;

    // 0x18175e7e9: mov r11, rax
    r11 = v7512;

    // 0x18175e7ec: xor r11, r10
    r11 = v7640;

    // 0x18175e7f3: mov rcx, r11
    rcx = v7651;

    // 0x18175e7fa: mov r14, r11
    r14 = v7651;

    // 0x18175e825: mov rdx, rcx
    rdx = v7712;

    // 0x18175e82c: add r8, rsi
    r8 = t154;

    // 0x18175e82f: mov rax, r12
    rax = v7610;

    // 0x18175e832: sub r8, r12
    r8 = t155;

    // 0x18175e83f: add rcx, r8
    rcx = t156;

    // 0x18175e842: imul r9, rdx
    r9 = v7418;

    // 0x18175e846: add rcx, r9
    rcx = t157;

    // 0x18175e849: mov r12, qword ptr [rbp - 0x40]
    r12 = v6534;

    // 0x18175e851: mov r8, qword ptr [rbp - 0x28]
    r8 = v6568;

    // 0x18175e858: mov rdx, rax
    rdx = v7740;

    // 0x18175e873: sub r8, rcx
    r8 = v7803;

    // 0x18175e88f: add rcx, rax
    rcx = v7844;

    // 0x18175e8a0: mov rax, r13
    rax = v7339;

    // 0x18175e8ae: sub rdi, rcx
    rdi = t158;

    // 0x18175e8bb: mov r11, rdx
    r11 = v7871;

    // 0x18175e8be: xor r11, r10
    r11 = v7914;

    // 0x18175e8c5: mov rcx, r11
    rcx = v7925;

    // 0x18175e8cc: mov r9, r11
    r9 = v7925;

    // 0x18175e8e0: add r8, rdi
    r8 = t159;

    // 0x18175e8f4: mov r10, rdx
    r10 = v7871;

    // 0x18175e8f7: xor r10, rdi
    r10 = v7975;

    // 0x18175e8fe: mov rcx, r10
    rcx = v7986;

    // 0x18175e905: mov r11, r10
    r11 = v7986;

    // 0x18175e930: mov rbx, rdx
    rbx = v7871;

    // 0x18175e933: xor rbx, r11
    rbx = v8042;

    // 0x18175e93a: mov rcx, rbx
    rcx = v8053;

    // 0x18175e941: mov r10, rbx
    r10 = v8053;

    // 0x18175e95f: mov rbx, rdx
    rbx = v7871;

    // 0x18175e962: xor rbx, r11
    rbx = v8100;

    // 0x18175e969: mov rcx, rbx
    rcx = v8111;

    // 0x18175e970: mov r15, rbx
    r15 = v8111;

    // 0x18175e9b5: mov r9, rdx
    r9 = v7871;

    // 0x18175e9bc: mov r10, rdx
    r10 = v7871;

    // 0x18175ea29: mov r9, rdx
    r9 = v7871;

    // 0x18175ea50: mov r13, qword ptr [rbp - 0x38]
    r13 = v7712;

    // 0x18175ea57: imul rdi, r8
    rdi = v7956;

    // 0x18175ea5b: add rsi, qword ptr [rbp - 0x30]
    rsi = t160;

    // 0x18175ea5f: sub rsi, rcx
    rsi = t161;

    // 0x18175ea6c: add r8, rsi
    r8 = t162;

    // 0x18175ea6f: add r8, rdi
    r8 = t163;

    // 0x18175ea76: mov rax, qword ptr [rbp - 0x28]
    rax = v6568;

    // 0x18175ea7d: sub rax, r8
    rax = v8524;

    // 0x18175ea8d: mov r12, qword ptr [rbp - 0x48]
    r12 = v6492;

    // 0x18175ea94: add rcx, r8
    rcx = v8552;

    // 0x18175ea9c: add rcx, rsi
    rcx = v8560;

    // 0x18175eabb: mov rsi, rax
    rsi = v8595;

    // 0x18175eabe: mov r14, rax
    r14 = v8595;

    // 0x18175eac1: mov rdi, rdx
    rdi = v7871;

    // 0x18175eacb: sub rsi, rdx
    rsi = v8597;

    // 0x18175ead8: mov r15, rdx
    r15 = v7871;

    // 0x18175eade: mov rax, r8
    rax = v8582;

    // 0x18175eae7: mov rcx, rdx
    rcx = v7871;

    // 0x18175eaea: sub rcx, r8
    rcx = v8650;

    // 0x18175eb0e: or rdx, rcx
    rdx = v8674;

    // 0x18175eb1b: mov r9, rdx
    r9 = v8730;

    // 0x18175eb1e: xor r9, rax
    r9 = v8737;

    // 0x18175eb25: mov rcx, r9
    rcx = v8748;

    // 0x18175eb2c: mov r8, r9
    r8 = v8748;

    // 0x18175eb47: mov r10, rdx
    r10 = v8730;

    // 0x18175eb4a: xor r10, r9
    r10 = v8788;

    // 0x18175eb51: mov rcx, r10
    rcx = v8799;

    // 0x18175eb58: mov rax, r10
    rax = v8799;

    // 0x18175eb83: mov r10, rdx
    r10 = v8730;

    // 0x18175eb8a: xor r10, r8
    r10 = v8855;

    // 0x18175eb91: mov rcx, r10
    rcx = v8877;

    // 0x18175eb98: mov r11, r10
    r11 = v8877;

    // 0x18175ebbb: or rcx, r9
    rcx = v8848;

    // 0x18175ebcb: mov r9, rdx
    r9 = v8730;

    // 0x18175ebce: xor r9, r8
    r9 = v8949;

    // 0x18175ebd5: mov rcx, r9
    rcx = v8960;

    // 0x18175ebdc: mov r10, r9
    r10 = v8960;

    // 0x18175ebe3: shr r10, cl
    r10 = v8975;

    // 0x18175ec07: mov rdx, rcx
    rdx = v9021;

    // 0x18175ec0a: mov rcx, r14
    rcx = v8599;

    // 0x18175ec0d: mov r10, r12
    r10 = v8550;

    // 0x18175ec13: mov rbx, rcx
    rbx = v9034;

    // 0x18175ec16: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7740;

    // 0x18175ec37: mov r14, qword ptr [rbp - 0x18]
    r14 = v7339;

    // 0x18175ec51: imul r9, r13
    r9 = v9085;

    // 0x18175ec58: mov r13, rdx
    r13 = v9028;

    // 0x18175ec5b: imul rbx, rdx
    rbx = v9056;

    // 0x18175ec6f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7803;

    // 0x18175ec7a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6534;

    // 0x18175ec82: sub rdx, rcx
    rdx = v9139;

    // 0x18175ec85: add rbx, rcx
    rbx = v9147;

    // 0x18175ec8f: imul rsi, r13
    rsi = v8614;

    // 0x18175ec9a: mov rcx, r9
    rcx = v9192;

    // 0x18175ec9d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v7871;

    // 0x18175eca4: sub rcx, r12
    rcx = v9194;

    // 0x18175ecaa: add rsi, r12
    rsi = v9188;

    // 0x18175ecdc: or rdi, rdx
    rdi = v9245;

    // 0x18175ece3: mov rcx, r10
    rcx = v9032;

    // 0x18175ed24: imul rdi, r13
    rdi = v9330;

    // 0x18175ed33: mov rcx, r9
    rcx = v9192;

    // 0x18175ed3d: sub rdx, rcx
    rdx = v9347;

    // 0x18175ed40: mov r10, rcx
    r10 = v9390;

    // 0x18175ed50: mov r8, qword ptr [rbp - 0x88]
    r8 = v6684;

    // 0x18175ed57: xor r8, rdi
    r8 = t164;

    // 0x18175ed5a: imul r8, rdi
    r8 = t165;

    // 0x18175ed5e: mov rcx, r8
    rcx = v9423;

    // 0x18175ed61: shr rcx, 0x3c
    rcx = t166;

    // 0x18175ed65: mov r9, r8
    r9 = v9423;

    // 0x18175ed68: shr r9, 0x20
    r9 = t167;

    // 0x18175ed6c: shr r9, cl
    r9 = t168;

    // 0x18175ed80: add r10, rsi
    r10 = v9372;

    // 0x18175ed8a: xor r9, r8
    r9 = t169;

    // 0x18175ed8d: imul r9, rdi
    r9 = t170;

    // 0x18175ed9b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8730;

    // 0x18175ed9f: xor rsi, rdx
    rsi = v9503;

    // 0x18175eda6: mov rcx, rsi
    rcx = v9514;

    // 0x18175edad: mov rdi, rsi
    rdi = v9514;

    // 0x18175edb7: xor r9, qword ptr [rbp - 0x50]
    r9 = t171;

    // 0x18175edd6: add rax, r9
    rax = t172;

    // 0x18175edd9: imul rax, qword ptr [rbp - 0x80]
    rax = t173;

    // 0x18175edde: sub rdi, rax
    rdi = t174;

    // 0x18175edeb: add r15, rdi
    r15 = t175;

    // 0x18175edee: imul r15, r13
    r15 = v9603;

    // 0x18175edf2: add r15, rax
    r15 = t176;

    // 0x18175edff: mov rax, qword ptr [rbp - 0xd0]
    rax = v7441;

    // 0x18175ee06: mov rdi, rax
    rdi = v9625;

    // 0x18175ee09: xor rdi, rdx
    rdi = v9623;

    // 0x18175ee10: mov rcx, rdi
    rcx = v9636;

    // 0x18175ee17: mov rsi, rdi
    rsi = v9636;

    // 0x18175ee2b: mov r9, rax
    r9 = v9625;

    // 0x18175ee2e: mov r10, rax
    r10 = v9625;

    // 0x18175ee31: xor r9, r8
    r9 = v9665;

    // 0x18175ee38: mov rcx, r9
    rcx = v9678;

    // 0x18175ee3f: mov rax, r9
    rax = v9678;

    // 0x18175ee71: mov rdi, r10
    rdi = v9669;

    // 0x18175ee74: xor rdi, rsi
    rdi = v9745;

    // 0x18175ee7b: mov rcx, rdi
    rcx = v9756;

    // 0x18175ee82: mov r8, rdi
    r8 = v9756;

    // 0x18175eead: mov r8, r10
    r8 = v9669;

    // 0x18175eeb0: xor r8, rdi
    r8 = v9812;

    // 0x18175eeb7: mov rcx, r8
    rcx = v9823;

    // 0x18175eebe: mov r9, r8
    r9 = v9823;

    // 0x18175eeec: imul r12, qword ptr [rbp - 0x78]
    r12 = t177;

    // 0x18175eef1: mov rbx, r12
    rbx = v9888;

    // 0x18175eef4: mov r14, qword ptr [rbp - 0x58]
    r14 = v9281;

    // 0x18175eef8: sub rbx, r14
    rbx = t178;

    // 0x18175eefb: mov rdx, r11
    rdx = v9155;

    // 0x18175ef02: add rbx, r14
    rbx = v9894;

    // 0x18175ef05: mov rax, qword ptr [rbp - 0x10]
    rax = v9454;

    // 0x18175ef1c: sub r14, r15
    r14 = t179;

    // 0x18175ef21: mov r13, qword ptr [rbp - 0x18]
    r13 = v7339;

    // 0x18175ef2e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8458;

    // 0x18175ef3e: mov r9, rcx
    r9 = v9976;

    // 0x18175ef48: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7712;

    // 0x18175ef5c: mov rsi, r10
    rsi = v9669;

    // 0x18175ef5f: xor rsi, rdx
    rsi = v10016;

    // 0x18175ef66: mov rcx, rsi
    rcx = v10027;

    // 0x18175ef6d: mov r8, rsi
    r8 = v10027;

    // 0x18175ef93: mov rax, r9
    rax = v9983;

    // 0x18175ef96: or rax, rcx
    rax = v10085;

    // 0x18175efa1: mov rax, r8
    rax = v10067;

    // 0x18175efa4: sub rax, r15
    rax = t180;

    // 0x18175efa7: sub rax, r14
    rax = v10124;

    // 0x18175efaa: mov rcx, r14
    rcx = v10118;

    // 0x18175efbe: add r14, rax
    r14 = t181;

    // 0x18175efc5: mov rax, qword ptr [rbp - 0xb8]
    rax = v7092;

    // 0x18175efcc: lea r11, [r15 + rax]
    r11 = t182;

    // 0x18175efd4: add r11, rsi
    r11 = v10169;

    // 0x18175efd7: add rsi, r15
    rsi = v9615;

    // 0x18175efe4: mov r9, qword ptr [rbp - 0x68]
    r9 = v7196;

    // 0x18175efe8: mov rax, r9
    rax = v10191;

    // 0x18175efeb: xor rax, rdi
    rax = v10189;

    // 0x18175eff2: mov rcx, rax
    rcx = v10202;

    // 0x18175eff9: mov rdx, rax
    rdx = v10202;

    // 0x18175f00d: sub r10, rsi
    r10 = t183;

    // 0x18175f021: mov rsi, r9
    rsi = v10191;

    // 0x18175f024: xor rsi, rax
    rsi = v10252;

    // 0x18175f02b: mov rcx, rsi
    rcx = v10263;

    // 0x18175f032: mov rdi, rsi
    rdi = v10263;

    // 0x18175f050: mov rax, r9
    rax = v10191;

    // 0x18175f053: xor rax, r8
    rax = v10310;

    // 0x18175f05a: mov rcx, rax
    rcx = v10321;

    // 0x18175f061: mov rsi, rax
    rsi = v10321;

    // 0x18175f08f: mov rdx, qword ptr [rbp - 8]
    rdx = v7254;

    // 0x18175f093: mov rsi, r13
    rsi = v9947;

    // 0x18175f0a5: add r11, r10
    r11 = v10173;

    // 0x18175f0bc: mov rsi, r9
    rsi = v10191;

    // 0x18175f0bf: mov r8, r9
    r8 = v10191;

    // 0x18175f0c2: xor rsi, r11
    rsi = v10442;

    // 0x18175f0c9: mov rcx, rsi
    rcx = v10455;

    // 0x18175f0d0: mov r9, rsi
    r9 = v10455;

    // 0x18175f0da: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9169;

    // 0x18175f0e1: mov r13, qword ptr [rbp - 0x20]
    r13 = v9226;

    // 0x18175f103: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9920;

    // 0x18175f107: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9473;

    // 0x18175f11f: mov r11, rcx
    r11 = v10546;

    // 0x18175f12c: xor r8, rax
    r8 = v10555;

    // 0x18175f133: mov rcx, r8
    rcx = v10564;

    // 0x18175f13a: mov r9, r8
    r9 = v10564;

    // 0x18175f152: mov rax, r9
    rax = v10604;

    // 0x18175f155: sub rax, r15
    rax = t184;

    // 0x18175f158: sub rax, qword ptr [rbp - 0xf8]
    rax = v10624;

    // 0x18175f15f: sub rax, r14
    rax = v10632;

    // 0x18175f162: sub rax, r10
    rax = v10640;

    // 0x18175f16f: add rcx, rax
    rcx = t185;

    // 0x18175f172: mov rdi, r11
    rdi = v10553;

    // 0x18175f179: add rcx, qword ptr [rbp - 0x18]
    rcx = v10414;

    // 0x18175f17d: mov rdx, rcx
    rdx = v10672;

    // 0x18175f184: mov rax, qword ptr [rbp - 0x118]
    rax = v6979;

    // 0x18175f18b: or rax, qword ptr [rbp - 0xa8]
    rax = t186;

    // 0x18175f192: mov r10, qword ptr [rbp - 0x110]
    r10 = v7008;

    // 0x18175f199: or r10, rax
    r10 = t187;

    // 0x18175f19c: mov rax, qword ptr [rbp - 0x38]
    rax = v9998;

    // 0x18175f1a0: or rax, qword ptr [rbp - 0x28]
    rax = v10397;

    // 0x18175f1a4: mov r11, qword ptr [rbp - 0x50]
    r11 = v10085;

    // 0x18175f1a8: or r10, r11
    r10 = v10704;

    // 0x18175f1ab: or r10, rax
    r10 = v10722;

    // 0x18175f1ae: mov r8, rax
    r8 = v10713;

    // 0x18175f1b8: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9976;

    // 0x18175f1bf: or r10, rbx
    r10 = v10729;

    // 0x18175f1c2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9113;

    // 0x18175f1c9: or r10, r13
    r10 = t188;

    // 0x18175f1cc: mov rcx, r10
    rcx = v10760;

    // 0x18175f1cf: or rcx, rdi
    rcx = v10767;

    // 0x18175f1d2: mov r15, rdi
    r15 = v10666;

    // 0x18175f1e3: imul rax, rcx
    rax = t189;

    // 0x18175f1e7: mov rdi, rcx
    rdi = v10769;

    // 0x18175f1f8: add rcx, rax
    rcx = t190;

    // 0x18175f1fb: imul rcx, qword ptr [rbp - 0x120]
    rcx = t191;

    // 0x18175f203: mov r14, qword ptr [rbp - 0xe8]
    r14 = v6290;

    // 0x18175f211: mov rax, qword ptr [rbp - 0xb0]
    rax = v7183;

    // 0x18175f218: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7118;

    // 0x18175f21f: sub rax, rcx
    rax = t192;

    // 0x18175f222: imul rax, r13
    rax = v10850;

    // 0x18175f226: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7441;

    // 0x18175f22d: sub rdx, rcx
    rdx = t193;

    // 0x18175f230: sub rdx, rax
    rdx = t194;

    // 0x18175f233: mov r9, qword ptr [rbp - 0x40]
    r9 = v10100;

    // 0x18175f23b: add rdx, rax
    rdx = v10858;

    // 0x18175f23e: add rcx, rdx
    rcx = t195;

    // 0x18175f241: mov rax, rcx
    rax = v10894;

    // 0x18175f244: mov rcx, r8
    rcx = v10736;

    // 0x18175f247: or rcx, r15
    rcx = v10776;

    // 0x18175f24a: neg rdx
    rdx = t196;

    // 0x18175f251: add rdx, rax
    rdx = v10902;

    // 0x18175f262: imul rdx, rdi
    rdx = t197;

    // 0x18175f270: add rax, rdx
    rax = t198;

    // 0x18175f281: mov r8, qword ptr [rbp - 0x130]
    r8 = v7131;

    // 0x18175f288: sub rsi, r8
    rsi = t199;

    // 0x18175f28b: imul rsi, r13
    rsi = v10968;

    // 0x18175f28f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v7157;

    // 0x18175f296: imul rax, rdi
    rax = t200;

    // 0x18175f29a: sub rdi, r8
    rdi = t201;

    // 0x18175f29d: sub rdi, rsi
    rdi = t202;

    // 0x18175f2a4: add rdi, rsi
    rdi = v10976;

    // 0x18175f2a7: add r8, rdi
    r8 = t203;

    // 0x18175f2aa: neg rdi
    rdi = t204;

    // 0x18175f2b1: add rdi, r8
    rdi = v11014;

    // 0x18175f2c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9281;

    // 0x18175f2c6: imul rcx, rsi
    rcx = v11053;

    // 0x18175f2d4: imul rdi, rsi
    rdi = v11061;

    // 0x18175f2d8: mov r8, qword ptr [rbp - 0x78]
    r8 = v7144;

    // 0x18175f2dc: lea rsi, [rdi + r8]
    rsi = t205;

    // 0x18175f2e0: mov r9, qword ptr [rbp - 0x80]
    r9 = v7038;

    // 0x18175f2e4: imul rsi, r9
    rsi = t206;

    // 0x18175f2e8: add rcx, rsi
    rcx = t207;

    // 0x18175f2eb: sub rdi, rsi
    rdi = t208;

    // 0x18175f2f8: imul rsi, r8
    rsi = t209;

    // 0x18175f2fc: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7871;

    // 0x18175f303: add r15, rdi
    r15 = v11085;

    // 0x18175f306: imul r15, r13
    r15 = v11101;

    // 0x18175f30a: add rcx, r15
    rcx = t210;

    // 0x18175f30d: mov r8, qword ptr [rbp - 0x70]
    r8 = v6890;

    // 0x18175f311: mov r13, qword ptr [rbp - 0x30]
    r13 = v7888;

    // 0x18175f315: add r8, r13
    r8 = t211;

    // 0x18175f318: add r8, rdi
    r8 = t212;

    // 0x18175f31b: add r12, rdi
    r12 = t213;

    // 0x18175f31e: add rdx, rdi
    rdx = v11085;

    // 0x18175f321: add rsi, rdi
    rsi = t214;

    // 0x18175f324: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8582;

    // 0x18175f32b: add rdi, r13
    rdi = v11085;

    // 0x18175f32e: sub rdi, r15
    rdi = t215;

    // 0x18175f331: sub r8, r15
    r8 = t216;

    // 0x18175f334: sub r12, r15
    r12 = t217;

    // 0x18175f337: sub rdx, r15
    rdx = t218;

    // 0x18175f33a: sub rsi, r15
    rsi = t219;

    // 0x18175f341: add rcx, rdi
    rcx = v11113;

    // 0x18175f344: sub r8, rdi
    r8 = v11183;

    // 0x18175f347: sub r12, rdi
    r12 = v11191;

    // 0x18175f34a: sub rdx, rdi
    rdx = v11199;

    // 0x18175f34d: sub rsi, rdi
    rsi = v11207;

    // 0x18175f35a: add r8, rdi
    r8 = t220;

    // 0x18175f361: mov r11, rbx
    r11 = v10749;

    // 0x18175f364: add rcx, r8
    rcx = v11219;

    // 0x18175f367: sub r12, r8
    r12 = v11235;

    // 0x18175f36a: sub rdx, r8
    rdx = v11243;

    // 0x18175f36d: sub rsi, r8
    rsi = v11251;

    // 0x18175f370: mov r15, qword ptr [rbp - 0x38]
    r15 = v9998;

    // 0x18175f378: add rcx, r12
    rcx = v11275;

    // 0x18175f37b: sub rdx, r12
    rdx = v11291;

    // 0x18175f37e: sub rsi, r12
    rsi = v11299;

    // 0x18175f386: add rcx, rdx
    rcx = v11313;

    // 0x18175f389: sub rsi, rdx
    rsi = v11329;

    // 0x18175f38c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10666;

    // 0x18175f394: add rsi, rcx
    rsi = v11341;

    // 0x18175f3a5: mov r12, r14
    r12 = v10822;

    // 0x18175f3b6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6684;

    // 0x18175f3bd: imul rcx, rsi
    rcx = t221;

    // 0x18175f3c1: imul r10, rsi
    r10 = t222;

    // 0x18175f3cf: imul rdx, r10
    rdx = t223;

    // 0x18175f3d3: add rdx, rcx
    rdx = t224;

    // 0x18175f3e0: imul rcx, rsi
    rcx = t225;

    // 0x18175f3e4: imul r10, rax
    r10 = t226;

    // 0x18175f3e8: add r10, rcx
    r10 = t227;

    // 0x18175f3ef: add r10, rdx
    r10 = v11415;

    // 0x18175f3fc: mov r14, qword ptr [rbp - 0x60]
    r14 = v8730;

    // 0x18175f400: mov rsi, r14
    rsi = v11455;

    // 0x18175f403: xor rsi, rax
    rsi = v11453;

    // 0x18175f40a: mov rcx, rsi
    rcx = v11466;

    // 0x18175f411: mov rdx, rsi
    rdx = v11466;

    // 0x18175f42d: xor r14, rdi
    r14 = v11506;

    // 0x18175f434: mov rcx, r14
    rcx = v11515;

    // 0x18175f43b: mov r8, r14
    r8 = v11515;

    // 0x18175f470: mov rcx, rax
    rcx = v11584;

    // 0x18175f480: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6492;

    // 0x18175f4ae: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7170;

    // 0x18175f4b5: lea rdx, [r10 + rdi]
    rdx = t228;

    // 0x18175f4c7: add rdx, r8
    rdx = t229;

    // 0x18175f4ca: imul rdx, r9
    rdx = t230;

    // 0x18175f4ce: mov rbx, rdx
    rbx = v11662;

    // 0x18175f4d5: mov rdx, r9
    rdx = v11071;

    // 0x18175f4e9: sub r8, rbx
    r8 = t231;

    // 0x18175f4ec: add r10, r8
    r10 = t232;

    // 0x18175f4ef: add r14, r10
    r14 = t233;

    // 0x18175f4f2: add r14, rax
    r14 = t234;

    // 0x18175f4f5: mov r12, r14
    r12 = v11742;

    // 0x18175f502: imul r9, rdi
    r9 = t235;

    // 0x18175f506: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7196;

    // 0x18175f50a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8582;

    // 0x18175f511: sub rsi, rcx
    rsi = v11760;

    // 0x18175f519: mov rax, qword ptr [rbp - 0x70]
    rax = v6890;

    // 0x18175f51d: sub rax, rcx
    rax = v11774;

    // 0x18175f520: add rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x18175f524: sub rax, rsi
    rax = v11784;

    // 0x18175f531: add rax, rdi
    rax = t237;

    // 0x18175f538: add rax, rsi
    rax = v11770;

    // 0x18175f549: add rcx, rax
    rcx = v11814;

    // 0x18175f550: sub rbx, rax
    rbx = v11824;

    // 0x18175f56c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7092;

    // 0x18175f573: sub rax, rcx
    rax = t238;

    // 0x18175f576: imul rax, rdx
    rax = t239;

    // 0x18175f57a: add rcx, rax
    rcx = t240;

    // 0x18175f58b: sub r11, rcx
    r11 = t241;

    // 0x18175f58e: mov rsi, r15
    rsi = v11307;

    // 0x18175f595: add rax, r11
    rax = v11890;

    // 0x18175f5a2: sub r14, rax
    r14 = t242;

    // 0x18175f5a5: mov rcx, qword ptr [rbp - 8]
    rcx = v10604;

    // 0x18175f5a9: sub rcx, rax
    rcx = t243;

    // 0x18175f5ac: mov r15, qword ptr [rbp - 0x28]
    r15 = v10397;

    // 0x18175f5b8: sub rcx, r14
    rcx = v11949;

    // 0x18175f5c5: add rax, rcx
    rax = t244;

    // 0x18175f5d6: imul rax, rdx
    rax = t245;

    // 0x18175f5da: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9113;

    // 0x18175f5e1: imul r12, rcx
    r12 = v11750;

    // 0x18175f5f3: add r14, rax
    r14 = t246;

    // 0x18175f5f6: imul r14, rcx
    r14 = v12028;

    // 0x18175f5fa: add r9, r10
    r9 = t247;

    // 0x18175f5fd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7183;

    // 0x18175f604: lea rdx, [r10 + rcx]
    rdx = t248;

    // 0x18175f608: sub rdx, r12
    rdx = t249;

    // 0x18175f60b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10100;

    // 0x18175f613: sub rax, r14
    rax = t250;

    // 0x18175f620: add r10, rax
    r10 = t251;

    // 0x18175f627: sub rax, r10
    rax = v12066;

    // 0x18175f634: add r12, rax
    r12 = t252;

    // 0x18175f63b: sub rax, r12
    rax = v12088;

    // 0x18175f648: add rsi, rax
    rsi = t253;

    // 0x18175f64f: sub rax, rsi
    rax = v12110;

    // 0x18175f65c: add rdi, rax
    rdi = t254;

    // 0x18175f65f: sub rbx, qword ptr [rbp - 0x30]
    rbx = v11847;

    // 0x18175f663: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10666;

    // 0x18175f681: mov r13, qword ptr [rbp - 8]
    r13 = v11984;

    // 0x18175f691: or rcx, r15
    rcx = v11957;

    // 0x18175f694: add r8, qword ptr [rbp - 0x78]
    r8 = t255;

    // 0x18175f698: mov r15, qword ptr [rbp - 0x80]
    r15 = v12011;

    // 0x18175f69c: sub r9, r15
    r9 = t256;

    // 0x18175f69f: sub r9, rdx
    r9 = v12212;

    // 0x18175f6a2: mov r13, qword ptr [rbp - 0x38]
    r13 = v9998;

    // 0x18175f6aa: sub r8, r15
    r8 = t257;

    // 0x18175f6ad: sub r8, rdx
    r8 = v12234;

    // 0x18175f6b0: sub r8, r9
    r8 = v12242;

    // 0x18175f6b7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11662;

    // 0x18175f6bb: add rcx, qword ptr [rbp - 0x88]
    rcx = t258;

    // 0x18175f6c2: add rcx, r15
    rcx = t259;

    // 0x18175f6c5: add rcx, rdx
    rcx = v12272;

    // 0x18175f6c8: add rcx, r9
    rcx = v12280;

    // 0x18175f6cb: mov rdx, rcx
    rdx = v12288;

    // 0x18175f6d8: add rcx, rdx
    rcx = t260;

    // 0x18175f6db: add rcx, r8
    rcx = v12300;

    // 0x18175f6de: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6290;

    // 0x18175f6f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v10769;

    // 0x18175f6fa: imul rcx, r9
    rcx = t261;

    // 0x18175f708: add rdx, rcx
    rdx = t262;

    // 0x18175f70b: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t263;

    // 0x18175f724: imul rcx, r9
    rcx = t264;

    // 0x18175f732: add rdx, rcx
    rdx = t265;

    // 0x18175f735: imul rdx, qword ptr [rbp - 0x150]
    rdx = t266;

    // 0x18175f744: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11828;

    // 0x18175f748: add rcx, qword ptr [rbp - 0x30]
    rcx = v11863;

    // 0x18175f74c: add rbx, rcx
    rbx = v12395;

    // 0x18175f756: add rax, qword ptr [rbp - 0xf0]
    rax = v7209;

    // 0x18175f764: add r11, qword ptr [rbp - 0x70]
    r11 = v11894;

    // 0x18175f768: add r11, qword ptr [rbp - 0x68]
    r11 = v12441;

    // 0x18175f776: add rax, r11
    rax = t267;

    // 0x18175f779: add rax, qword ptr [rbp - 8]
    rax = v12459;

    // 0x18175f79c: add rcx, rax
    rcx = v12492;

    // 0x18175f7be: add rcx, rax
    rcx = v12519;

    // 0x18175f7c8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9543;

    // 0x18175f7cf: mov r9, qword ptr [rbp - 0x98]
    r9 = v10067;

    // 0x18175f7d6: sub r9, rcx
    r9 = t268;

    // 0x18175f7e3: add rax, r9
    rax = t269;

    // 0x18175f7ea: add rcx, qword ptr [rbp - 0xb8]
    rcx = t270;

    // 0x18175f7f1: mov rdx, rcx
    rdx = v12566;

    // 0x18175f7fe: add rcx, rdx
    rcx = t271;

    // 0x18175f801: add rcx, rax
    rcx = v12578;

    // 0x18175f80b: add r14, qword ptr [rbp - 0x148]
    r14 = t272;

    // 0x18175f812: add r14, r10
    r14 = v12605;

    // 0x18175f815: add r14, r12
    r14 = v12613;

    // 0x18175f818: add r14, rsi
    r14 = v12621;

    // 0x18175f81b: add r14, rdi
    r14 = v12629;

    // 0x18175f828: add rax, r14
    rax = t273;

    // 0x18175f82b: add rax, qword ptr [rbp - 0x10]
    rax = t274;

    // 0x18175f82f: mov r12, r8
    r12 = v12316;

    // 0x18175f839: pop rbp
    rbp = v6463;

    // 0x1803e8ace: mov rsp, r12
    rsp = v12663;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10818;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10925;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11034;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11363;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10982;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11445;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12308;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12347;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6229;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12378;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6260;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12403;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12422;

    // 0x18000e5ca: mov r13, r9
    r13 = v12719;

    // 0x18000e5cd: mov rsi, r8
    rsi = v12697;

    // 0x18000e5d0: mov r14, rdx
    r14 = v12707;

    // 0x18000e5d3: mov rdi, rcx
    rdi = v12705;

    // 0x18000e5e0: mov rdx, rcx
    rdx = v12705;

    // 0x18000e5e3: imul rdx, rax
    rdx = t275;

    // 0x18000e5e7: mov r12, rdx
    r12 = v12885;

    // 0x18000e5ea: shr r12, 0x20
    r12 = t276;

    // 0x18000e5ee: mov rcx, rdx
    rcx = v12885;

    // 0x18000e5f1: shr rcx, 0x3c
    rcx = t277;

    // 0x18000e5f5: shr r12, cl
    r12 = t278;

    // 0x18000e5f8: xor r12, rdx
    r12 = t279;

    // 0x18000e5fb: imul r12, rax
    r12 = t280;

    // 0x18000e5ff: xor r12, rdi
    r12 = t281;

    // 0x18000e60e: sub r14, rax
    r14 = v12877;

    // 0x18000e611: sub rbx, rax
    rbx = v12934;

    // 0x18000e61e: imul rdx, r12
    rdx = t282;

    // 0x18000e62c: xor rcx, rdx
    rcx = t283;

    // 0x18000e62f: add rbx, rcx
    rbx = v12971;

    // 0x18000e636: sub rdx, rax
    rdx = v12986;

    // 0x18000e639: mov r15, rdx
    r15 = v12988;

    // 0x18000e649: imul rax, r12
    rax = t284;

    // 0x18000e657: xor rcx, rax
    rcx = t285;

    // 0x18000e65a: mov rax, rcx
    rax = v13013;

    // 0x18000e65d: xor rax, r15
    rax = v13020;

    // 0x18000e660: add r15, rdx
    r15 = v12988;

    // 0x18000e666: cmovbe r15, rbx
    r15 = t286;

    // 0x18000e66d: cmova r15, rcx
    r15 = t287;

    // 0x18000e67b: imul rax, r12
    rax = t288;

    // 0x18000e689: xor rcx, rdi
    rcx = t289;

    // 0x18000e68c: xor rcx, rax
    rcx = t290;

    // 0x18000e699: imul rax, r12
    rax = t291;

    // 0x18000e6a4: sub r8, rax
    r8 = t292;

    // 0x18000e6a7: mov rdx, r15
    rdx = v13055;

    // 0x18000e6aa: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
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
    *(uint8_t*)0x7fff001fee7f = t300;
    *(uint8_t*)0x7fff001fee7e = t301;
    *(uint8_t*)0x7fff001fee7d = t302;
    *(uint8_t*)0x7fff001fee7c = t303;
    *(uint8_t*)0x7fff001fee7b = t304;
    *(uint8_t*)0x7fff001fee7a = t305;
    *(uint8_t*)0x7fff001fee79 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t314;
    *(uint8_t*)0x7fff001feebe = t315;
    *(uint8_t*)0x7fff001feebd = t316;
    *(uint8_t*)0x7fff001feebc = t317;
    *(uint8_t*)0x7fff001feebb = t318;
    *(uint8_t*)0x7fff001feeba = t319;
    *(uint8_t*)0x7fff001feeb9 = t320;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t321;
    *(uint8_t*)0x7fff001feec6 = t322;
    *(uint8_t*)0x7fff001feec5 = t323;
    *(uint8_t*)0x7fff001feec4 = t324;
    *(uint8_t*)0x7fff001feec3 = t325;
    *(uint8_t*)0x7fff001feec2 = t326;
    *(uint8_t*)0x7fff001feec1 = t327;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t328;
    *(uint8_t*)0x7fff001feee6 = t329;
    *(uint8_t*)0x7fff001feee5 = t330;
    *(uint8_t*)0x7fff001feee4 = t331;
    *(uint8_t*)0x7fff001feee3 = t332;
    *(uint8_t*)0x7fff001feee2 = t333;
    *(uint8_t*)0x7fff001feee1 = t334;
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
    *(uint8_t*)0x7fff001feeff = t335;
    *(uint8_t*)0x7fff001feefe = t336;
    *(uint8_t*)0x7fff001feefd = t337;
    *(uint8_t*)0x7fff001feefc = t338;
    *(uint8_t*)0x7fff001feefb = t339;
    *(uint8_t*)0x7fff001feefa = t340;
    *(uint8_t*)0x7fff001feef9 = t341;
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
    *(uint8_t*)0x7fff001fef0f = t342;
    *(uint8_t*)0x7fff001fef0e = t343;
    *(uint8_t*)0x7fff001fef0d = t344;
    *(uint8_t*)0x7fff001fef0c = t345;
    *(uint8_t*)0x7fff001fef0b = t346;
    *(uint8_t*)0x7fff001fef0a = t347;
    *(uint8_t*)0x7fff001fef09 = t348;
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
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t363;
    *(uint8_t*)0x7fff001fef7e = t364;
    *(uint8_t*)0x7fff001fef7d = t365;
    *(uint8_t*)0x7fff001fef7c = t366;
    *(uint8_t*)0x7fff001fef7b = t367;
    *(uint8_t*)0x7fff001fef7a = t368;
    *(uint8_t*)0x7fff001fef79 = t369;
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
    *(uint8_t*)0x7fff001fefbf = t370;
    *(uint8_t*)0x7fff001fefbe = t371;
    *(uint8_t*)0x7fff001fefbd = t372;
    *(uint8_t*)0x7fff001fefbc = t373;
    *(uint8_t*)0x7fff001fefbb = t374;
    *(uint8_t*)0x7fff001fefba = t375;
    *(uint8_t*)0x7fff001fefb9 = t376;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b9034: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18083df7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18083df8f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eaf060: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eaf09c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f4c43712f4c626;

    // 0x180eaf0a6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x180eaf0d5: cmp r14, r8
    *(bytes<0>*)<sym> = 0xf60c7219171f4353;

    // 0x180eaf0e9: cmp r14, r8
    *(bytes<0>*)<sym> = 0xf60c7219171f4354;

    // 0x180eaf0f3: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x180eaf0ff: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v2919;

    // 0x180eaf13b: cmp r14, r9
    *(bytes<0>*)<sym> = 0xcdf558a022bed2b1;

    // 0x180eaf14e: cmp r14, r9
    *(bytes<0>*)<sym> = 0xcdf558a022bed2b2;

    // 0x180eaf154: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x180eaf243: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t384;
    *(uint8_t*)0x7fff001fed4e = t385;
    *(uint8_t*)0x7fff001fed4d = t386;
    *(uint8_t*)0x7fff001fed4c = t387;
    *(uint8_t*)0x7fff001fed4b = t388;
    *(uint8_t*)0x7fff001fed4a = t389;
    *(uint8_t*)0x7fff001fed49 = t390;
    *(uint64_t*)0x7fff001fed48 = v3076;

    // 0x180eaf276: cmp r11, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x180eaf281: and eax, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x180eaf283: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t393;
    *(uint8_t*)0x7fff001fee06 = t394;
    *(uint8_t*)0x7fff001fee05 = t395;
    *(uint8_t*)0x7fff001fee04 = t396;
    *(uint8_t*)0x7fff001fee03 = t397;
    *(uint8_t*)0x7fff001fee02 = t398;
    *(uint8_t*)0x7fff001fee01 = t399;
    *(uint64_t*)0x7fff001fee00 = v3375;

    // 0x180eaf29a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t400;
    *(uint8_t*)0x7fff001fed26 = t401;
    *(uint8_t*)0x7fff001fed25 = t402;
    *(uint8_t*)0x7fff001fed24 = t403;
    *(uint8_t*)0x7fff001fed23 = t404;
    *(uint8_t*)0x7fff001fed22 = t405;
    *(uint8_t*)0x7fff001fed21 = t406;
    *(uint64_t*)0x7fff001fed20 = v3399;

    // 0x180eaf2a5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3418;

    // 0x180eaf2b1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t407;
    *(uint8_t*)0x7fff001fed3e = t408;
    *(uint8_t*)0x7fff001fed3d = t409;
    *(uint8_t*)0x7fff001fed3c = t410;
    *(uint8_t*)0x7fff001fed3b = t411;
    *(uint8_t*)0x7fff001fed3a = t412;
    *(uint8_t*)0x7fff001fed39 = t413;
    *(uint64_t*)0x7fff001fed38 = v3431;

    // 0x180eaf2c0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v3444;

    // 0x180eaf2cc: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t421;
    *(uint8_t*)0x7fff001fed56 = t422;
    *(uint8_t*)0x7fff001fed55 = t423;
    *(uint8_t*)0x7fff001fed54 = t424;
    *(uint8_t*)0x7fff001fed53 = t425;
    *(uint8_t*)0x7fff001fed52 = t426;
    *(uint8_t*)0x7fff001fed51 = t427;
    *(uint64_t*)0x7fff001fed50 = v3457;

    // 0x180eaf2db: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t428;
    *(uint8_t*)0x7fff001fed2e = t429;
    *(uint8_t*)0x7fff001fed2d = t430;
    *(uint8_t*)0x7fff001fed2c = t431;
    *(uint8_t*)0x7fff001fed2b = t432;
    *(uint8_t*)0x7fff001fed2a = t433;
    *(uint8_t*)0x7fff001fed29 = t434;
    *(uint64_t*)0x7fff001fed28 = v3470;

    // 0x180eaf2ea: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v3483;

    // 0x180eaf2f9: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3496;

    // 0x180eaf308: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t442;
    *(uint8_t*)0x7fff001fedce = t443;
    *(uint8_t*)0x7fff001fedcd = t444;
    *(uint8_t*)0x7fff001fedcc = t445;
    *(uint8_t*)0x7fff001fedcb = t446;
    *(uint8_t*)0x7fff001fedca = t447;
    *(uint8_t*)0x7fff001fedc9 = t448;
    *(uint64_t*)0x7fff001fedc8 = v3509;

    // 0x180eaf327: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v3528;

    // 0x180eaf36c: mov qword ptr [rsi + rcx], r11
    *(uint64_t*)0x7fff001fed18 = v3528;

    // 0x180eaf3af: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3672;

    // 0x180eaf3c3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3701;

    // 0x180eaf4ea: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t449;
    *(uint8_t*)0x7fff001fedbe = t450;
    *(uint8_t*)0x7fff001fedbd = t451;
    *(uint8_t*)0x7fff001fedbc = t452;
    *(uint8_t*)0x7fff001fedbb = t453;
    *(uint8_t*)0x7fff001fedba = t454;
    *(uint8_t*)0x7fff001fedb9 = t455;
    *(uint64_t*)0x7fff001fedb8 = v4026;

    // 0x180eaf4f1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t456;
    *(uint8_t*)0x7fff001fed5e = t457;
    *(uint8_t*)0x7fff001fed5d = t458;
    *(uint8_t*)0x7fff001fed5c = t459;
    *(uint8_t*)0x7fff001fed5b = t460;
    *(uint8_t*)0x7fff001fed5a = t461;
    *(uint8_t*)0x7fff001fed59 = t462;
    *(uint64_t*)0x7fff001fed58 = v4041;

    // 0x180eaf500: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4062;

    // 0x180eaf51d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4100;

    // 0x180eaf575: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2bfd1030361c156b;

    // 0x180eaf5a8: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v4269;

    // 0x180eaf5b9: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4298;

    // 0x180eaf69b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4564;

    // 0x180eaf6b6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3522;

    // 0x180eaf6da: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed18 = v3803;

    // 0x180eaf6f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e82a76069d90d88;

    // 0x180eaf720: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180eaf738: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4766;

    // 0x180eaf745: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t463;
    *(uint8_t*)0x7fff001fed86 = t464;
    *(uint8_t*)0x7fff001fed85 = t465;
    *(uint8_t*)0x7fff001fed84 = t466;
    *(uint8_t*)0x7fff001fed83 = t467;
    *(uint8_t*)0x7fff001fed82 = t468;
    *(uint8_t*)0x7fff001fed81 = t469;
    *(uint64_t*)0x7fff001fed80 = v4356;

    // 0x180eaf74c: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4577;

    // 0x180eaf812: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v5023;

    // 0x180eaf81c: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4704;

    // 0x180eaf826: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v4081;

    // 0x180eaf83b: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v5075;

    // 0x180eaf853: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5106;

    // 0x180eaf85d: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5104;

    // 0x180eaf8a6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3a8d1598d8caba63;

    // 0x180eaf8b6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5224;

    // 0x180eaf8cf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t477;
    *(uint8_t*)0x7fff001fedd6 = t478;
    *(uint8_t*)0x7fff001fedd5 = t479;
    *(uint8_t*)0x7fff001fedd4 = t480;
    *(uint8_t*)0x7fff001fedd3 = t481;
    *(uint8_t*)0x7fff001fedd2 = t482;
    *(uint8_t*)0x7fff001fedd1 = t483;
    *(uint64_t*)0x7fff001fedd0 = v5259;

    // 0x180eaf923: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5365;

    // 0x180eaf933: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5396;

    // 0x180eaf948: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5439;

    // 0x180eaf969: add qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t449;
    *(uint8_t*)0x7fff001fedbe = t450;
    *(uint8_t*)0x7fff001fedbd = t451;
    *(uint8_t*)0x7fff001fedbc = t452;
    *(uint8_t*)0x7fff001fedbb = t453;
    *(uint8_t*)0x7fff001fedba = t454;
    *(uint8_t*)0x7fff001fedb9 = t455;
    *(uint64_t*)0x7fff001fedb8 = v4026;

    // 0x180eaf971: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t484;
    *(uint8_t*)0x7fff001fedf6 = t485;
    *(uint8_t*)0x7fff001fedf5 = t486;
    *(uint8_t*)0x7fff001fedf4 = t487;
    *(uint8_t*)0x7fff001fedf3 = t488;
    *(uint8_t*)0x7fff001fedf2 = t489;
    *(uint8_t*)0x7fff001fedf1 = t490;
    *(uint64_t*)0x7fff001fedf0 = v5498;

    // 0x180eaf9c2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5591;

    // 0x180eaf9db: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5624;

    // 0x180eafa37: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v5733;

    // 0x180eafa8e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5830;

    // 0x180eafac0: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t491;
    *(uint8_t*)0x7fff001fee46 = t492;
    *(uint8_t*)0x7fff001fee45 = t493;
    *(uint8_t*)0x7fff001fee44 = t494;
    *(uint8_t*)0x7fff001fee43 = t495;
    *(uint8_t*)0x7fff001fee42 = t496;
    *(uint8_t*)0x7fff001fee41 = t497;
    *(uint64_t*)0x7fff001fee40 = v5733;

    // 0x180eafac3: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
    *(uint64_t*)0x7fff001fee78 = v5891;

    // 0x180eafb12: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t505;
    *(uint8_t*)0x7fff001feebe = t506;
    *(uint8_t*)0x7fff001feebd = t507;
    *(uint8_t*)0x7fff001feebc = t508;
    *(uint8_t*)0x7fff001feebb = t509;
    *(uint8_t*)0x7fff001feeba = t510;
    *(uint8_t*)0x7fff001feeb9 = t511;
    *(uint64_t*)0x7fff001feeb8 = v5995;

    // 0x180eafb4f: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t512;
    *(uint8_t*)0x7fff001feec6 = t513;
    *(uint8_t*)0x7fff001feec5 = t514;
    *(uint8_t*)0x7fff001feec4 = t515;
    *(uint8_t*)0x7fff001feec3 = t516;
    *(uint8_t*)0x7fff001feec2 = t517;
    *(uint8_t*)0x7fff001feec1 = t518;
    *(uint64_t*)0x7fff001feec0 = v6084;

    // 0x180eafb74: mov qword ptr [rdx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t519;
    *(uint8_t*)0x7fff001feee6 = t520;
    *(uint8_t*)0x7fff001feee5 = t521;
    *(uint8_t*)0x7fff001feee4 = t522;
    *(uint8_t*)0x7fff001feee3 = t523;
    *(uint8_t*)0x7fff001feee2 = t524;
    *(uint8_t*)0x7fff001feee1 = t525;
    *(uint64_t*)0x7fff001feee0 = v6132;

    // 0x180eafb93: mov qword ptr [rdx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t526;
    *(uint8_t*)0x7fff001fef0e = t527;
    *(uint8_t*)0x7fff001fef0d = t528;
    *(uint8_t*)0x7fff001fef0c = t529;
    *(uint8_t*)0x7fff001fef0b = t530;
    *(uint8_t*)0x7fff001fef0a = t531;
    *(uint8_t*)0x7fff001fef09 = t532;
    *(uint64_t*)0x7fff001fef08 = v6167;

    // 0x180eafbd2: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6229;

    // 0x180eafbe8: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t533;
    *(uint8_t*)0x7fff001fef7e = t534;
    *(uint8_t*)0x7fff001fef7d = t535;
    *(uint8_t*)0x7fff001fef7c = t536;
    *(uint8_t*)0x7fff001fef7b = t537;
    *(uint8_t*)0x7fff001fef7a = t538;
    *(uint8_t*)0x7fff001fef79 = t539;
    *(uint64_t*)0x7fff001fef78 = v6260;

    // 0x180eafbef: mov qword ptr [rdx + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v5511;

    // 0x180eafc22: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6324;

    // 0x18175e3d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t540;
    *(uint8_t*)0x7fff001fee36 = t541;
    *(uint8_t*)0x7fff001fee35 = t542;
    *(uint8_t*)0x7fff001fee34 = t543;
    *(uint8_t*)0x7fff001fee33 = t544;
    *(uint8_t*)0x7fff001fee32 = t545;
    *(uint8_t*)0x7fff001fee31 = t546;
    *(uint64_t*)0x7fff001fee30 = v6463;

    // 0x18175e40d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe52862d3deee5f43;

    // 0x18175e420: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe52862d3deee5f44;

    // 0x18175e42a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6534;

    // 0x18175e43e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6492;

    // 0x18175e445: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6568;

    // 0x18175e4cd: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t547;
    *(uint8_t*)0x7fff001fedae = t548;
    *(uint8_t*)0x7fff001fedad = t549;
    *(uint8_t*)0x7fff001fedac = t550;
    *(uint8_t*)0x7fff001fedab = t551;
    *(uint8_t*)0x7fff001fedaa = t552;
    *(uint8_t*)0x7fff001feda9 = t553;
    *(uint64_t*)0x7fff001feda8 = v6684;

    // 0x18175e535: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t554;
    *(uint8_t*)0x7fff001fece6 = t555;
    *(uint8_t*)0x7fff001fece5 = t556;
    *(uint8_t*)0x7fff001fece4 = t557;
    *(uint8_t*)0x7fff001fece3 = t558;
    *(uint8_t*)0x7fff001fece2 = t559;
    *(uint8_t*)0x7fff001fece1 = t560;
    *(uint64_t*)0x7fff001fece0 = v6867;

    // 0x18175e54a: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t561;
    *(uint8_t*)0x7fff001fede6 = t562;
    *(uint8_t*)0x7fff001fede5 = t563;
    *(uint8_t*)0x7fff001fede4 = t564;
    *(uint8_t*)0x7fff001fede3 = t565;
    *(uint8_t*)0x7fff001fede2 = t566;
    *(uint8_t*)0x7fff001fede1 = t567;
    *(uint64_t*)0x7fff001fede0 = v6678;

    // 0x18175e566: cmp r11, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x18175e56c: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v6948;

    // 0x18175e58b: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6979;

    // 0x18175e5a6: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7008;

    // 0x18175e5b6: and r9d, edi
    *(bytes<0>*)<sym> = t569;

    // 0x18175e5b9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t570;
    *(uint8_t*)0x7fff001fedb6 = t571;
    *(uint8_t*)0x7fff001fedb5 = t572;
    *(uint8_t*)0x7fff001fedb4 = t573;
    *(uint8_t*)0x7fff001fedb3 = t574;
    *(uint8_t*)0x7fff001fedb2 = t575;
    *(uint8_t*)0x7fff001fedb1 = t576;
    *(uint64_t*)0x7fff001fedb0 = v7038;

    // 0x18175e5cb: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v6290;

    // 0x18175e5d7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t577;
    *(uint8_t*)0x7fff001fecee = t578;
    *(uint8_t*)0x7fff001feced = t579;
    *(uint8_t*)0x7fff001fecec = t580;
    *(uint8_t*)0x7fff001feceb = t581;
    *(uint8_t*)0x7fff001fecea = t582;
    *(uint8_t*)0x7fff001fece9 = t583;
    *(uint64_t*)0x7fff001fece8 = v7073;

    // 0x18175e5e2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t584;
    *(uint8_t*)0x7fff001fed7e = t585;
    *(uint8_t*)0x7fff001fed7d = t586;
    *(uint8_t*)0x7fff001fed7c = t587;
    *(uint8_t*)0x7fff001fed7b = t588;
    *(uint8_t*)0x7fff001fed7a = t589;
    *(uint8_t*)0x7fff001fed79 = t590;
    *(uint64_t*)0x7fff001fed78 = v7092;

    // 0x18175e5ee: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t591;
    *(uint8_t*)0x7fff001fed16 = t592;
    *(uint8_t*)0x7fff001fed15 = t593;
    *(uint8_t*)0x7fff001fed14 = t594;
    *(uint8_t*)0x7fff001fed13 = t595;
    *(uint8_t*)0x7fff001fed12 = t596;
    *(uint8_t*)0x7fff001fed11 = t597;
    *(uint64_t*)0x7fff001fed10 = v7105;

    // 0x18175e5fa: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t598;
    *(uint8_t*)0x7fff001fed0e = t599;
    *(uint8_t*)0x7fff001fed0d = t600;
    *(uint8_t*)0x7fff001fed0c = t601;
    *(uint8_t*)0x7fff001fed0b = t602;
    *(uint8_t*)0x7fff001fed0a = t603;
    *(uint8_t*)0x7fff001fed09 = t604;
    *(uint64_t*)0x7fff001fed08 = v7118;

    // 0x18175e606: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t605;
    *(uint8_t*)0x7fff001fed06 = t606;
    *(uint8_t*)0x7fff001fed05 = t607;
    *(uint8_t*)0x7fff001fed04 = t608;
    *(uint8_t*)0x7fff001fed03 = t609;
    *(uint8_t*)0x7fff001fed02 = t610;
    *(uint8_t*)0x7fff001fed01 = t611;
    *(uint64_t*)0x7fff001fed00 = v7131;

    // 0x18175e615: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t612;
    *(uint8_t*)0x7fff001fedbe = t613;
    *(uint8_t*)0x7fff001fedbd = t614;
    *(uint8_t*)0x7fff001fedbc = t615;
    *(uint8_t*)0x7fff001fedbb = t616;
    *(uint8_t*)0x7fff001fedba = t617;
    *(uint8_t*)0x7fff001fedb9 = t618;
    *(uint64_t*)0x7fff001fedb8 = v7144;

    // 0x18175e621: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t619;
    *(uint8_t*)0x7fff001fecfe = t620;
    *(uint8_t*)0x7fff001fecfd = t621;
    *(uint8_t*)0x7fff001fecfc = t622;
    *(uint8_t*)0x7fff001fecfb = t623;
    *(uint8_t*)0x7fff001fecfa = t624;
    *(uint8_t*)0x7fff001fecf9 = t625;
    *(uint64_t*)0x7fff001fecf8 = v7157;

    // 0x18175e630: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t626;
    *(uint8_t*)0x7fff001fecf6 = t627;
    *(uint8_t*)0x7fff001fecf5 = t628;
    *(uint8_t*)0x7fff001fecf4 = t629;
    *(uint8_t*)0x7fff001fecf3 = t630;
    *(uint8_t*)0x7fff001fecf2 = t631;
    *(uint8_t*)0x7fff001fecf1 = t632;
    *(uint64_t*)0x7fff001fecf0 = v7170;

    // 0x18175e63f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t633;
    *(uint8_t*)0x7fff001fed86 = t634;
    *(uint8_t*)0x7fff001fed85 = t635;
    *(uint8_t*)0x7fff001fed84 = t636;
    *(uint8_t*)0x7fff001fed83 = t637;
    *(uint8_t*)0x7fff001fed82 = t638;
    *(uint8_t*)0x7fff001fed81 = t639;
    *(uint64_t*)0x7fff001fed80 = v7183;

    // 0x18175e64e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7196;

    // 0x18175e65a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7209;

    // 0x18175e66b: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x7fff001ff050 = 0x0;

    // 0x18175e687: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x665d6fa4edfbe378;

    // 0x18175e691: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7254;

    // 0x18175e6e5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t640;
    *(uint8_t*)0x7fff001fedc6 = t641;
    *(uint8_t*)0x7fff001fedc5 = t642;
    *(uint8_t*)0x7fff001fedc4 = t643;
    *(uint8_t*)0x7fff001fedc3 = t644;
    *(uint8_t*)0x7fff001fedc2 = t645;
    *(uint8_t*)0x7fff001fedc1 = t646;
    *(uint64_t*)0x7fff001fedc0 = v6890;

    // 0x18175e77d: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7441;

    // 0x18175e7a6: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v7497;

    // 0x18175e818: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175e828: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7712;

    // 0x18175e85b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7740;

    // 0x18175e86f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7803;

    // 0x18175e88b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7844;

    // 0x18175e8a3: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7339;

    // 0x18175e8aa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7888;

    // 0x18175e9ef: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18175ea02: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175ea16: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175ea49: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v8458;

    // 0x18175eaad: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8582;

    // 0x18175eac4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7871;

    // 0x18175eaf8: cmp rcx, r15
    *(bytes<0>*)<sym> = v8674;

    // 0x18175eb00: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18175eb86: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8730;

    // 0x18175ebfa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175ec88: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v9169;

    // 0x18175ecb6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9226;

    // 0x18175eccc: cmp rdx, r15
    *(bytes<0>*)<sym> = v9245;

    // 0x18175ecdf: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9281;

    // 0x18175ed1d: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9113;

    // 0x18175ed7c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9454;

    // 0x18175ed83: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v9473;

    // 0x18175edbb: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t647;
    *(uint8_t*)0x7fff001fed96 = t648;
    *(uint8_t*)0x7fff001fed95 = t649;
    *(uint8_t*)0x7fff001fed94 = t650;
    *(uint8_t*)0x7fff001fed93 = t651;
    *(uint8_t*)0x7fff001fed92 = t652;
    *(uint8_t*)0x7fff001fed91 = t653;
    *(uint64_t*)0x7fff001fed90 = v9543;

    // 0x18175ef0e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9920;

    // 0x18175ef41: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9976;

    // 0x18175ef4e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9998;

    // 0x18175ef85: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x95;
    *(uint8_t*)0x7fff001fed9e = 0x4a;
    *(uint8_t*)0x7fff001fed9d = 0x75;
    *(uint8_t*)0x7fff001fed9c = 0x65;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x87;
    *(uint64_t*)0x7fff001fed98 = v10067;

    // 0x18175ef8f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10085;

    // 0x18175ef99: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10100;

    // 0x18175efad: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10118;

    // 0x18175f09d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10397;

    // 0x18175f0a8: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t654;
    *(uint8_t*)0x7fff001fee1e = t655;
    *(uint8_t*)0x7fff001fee1d = t656;
    *(uint8_t*)0x7fff001fee1c = t657;
    *(uint8_t*)0x7fff001fee1b = t658;
    *(uint8_t*)0x7fff001fee1a = t659;
    *(uint8_t*)0x7fff001fee19 = t660;
    *(uint64_t*)0x7fff001fee18 = v10414;

    // 0x18175f0e5: mov qword ptr [r13 + rcx], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9910;

    // 0x18175f100: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd52375ea4a847834;

    // 0x18175f14e: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v10604;

    // 0x18175f180: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t661;
    *(uint8_t*)0x7fff001fee26 = t662;
    *(uint8_t*)0x7fff001fee25 = t663;
    *(uint8_t*)0x7fff001fee24 = t664;
    *(uint8_t*)0x7fff001fee23 = t665;
    *(uint8_t*)0x7fff001fee22 = t666;
    *(uint8_t*)0x7fff001fee21 = t667;
    *(uint64_t*)0x7fff001fee20 = v10672;

    // 0x18175f1b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10713;

    // 0x18175f1d5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10666;

    // 0x18175f1ea: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t668;
    *(uint8_t*)0x7fff001fee1e = t669;
    *(uint8_t*)0x7fff001fee1d = t670;
    *(uint8_t*)0x7fff001fee1c = t671;
    *(uint8_t*)0x7fff001fee1b = t672;
    *(uint8_t*)0x7fff001fee1a = t673;
    *(uint8_t*)0x7fff001fee19 = t674;
    *(uint64_t*)0x7fff001fee18 = v10769;

    // 0x18175f20a: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v10680;

    // 0x18175f20d: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v10818;

    // 0x18175f254: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t689;
    *(uint8_t*)0x7fff001fee7e = t690;
    *(uint8_t*)0x7fff001fee7d = t691;
    *(uint8_t*)0x7fff001fee7c = t692;
    *(uint8_t*)0x7fff001fee7b = t693;
    *(uint8_t*)0x7fff001fee7a = t694;
    *(uint8_t*)0x7fff001fee79 = t695;
    *(uint64_t*)0x7fff001fee78 = v10925;

    // 0x18175f2b4: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t696;
    *(uint8_t*)0x7fff001feebe = t697;
    *(uint8_t*)0x7fff001feebd = t698;
    *(uint8_t*)0x7fff001feebc = t699;
    *(uint8_t*)0x7fff001feebb = t700;
    *(uint8_t*)0x7fff001feeba = t701;
    *(uint8_t*)0x7fff001feeb9 = t702;
    *(uint64_t*)0x7fff001feeb8 = v11034;

    // 0x18175f397: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t703;
    *(uint8_t*)0x7fff001feec6 = t704;
    *(uint8_t*)0x7fff001feec5 = t705;
    *(uint8_t*)0x7fff001feec4 = t706;
    *(uint8_t*)0x7fff001feec3 = t707;
    *(uint8_t*)0x7fff001feec2 = t708;
    *(uint8_t*)0x7fff001feec1 = t709;
    *(uint64_t*)0x7fff001feec0 = v11363;

    // 0x18175f39e: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t710;
    *(uint8_t*)0x7fff001feee6 = t711;
    *(uint8_t*)0x7fff001feee5 = t712;
    *(uint8_t*)0x7fff001feee4 = t713;
    *(uint8_t*)0x7fff001feee3 = t714;
    *(uint8_t*)0x7fff001feee2 = t715;
    *(uint8_t*)0x7fff001feee1 = t716;
    *(uint64_t*)0x7fff001feee0 = v10982;

    // 0x18175f41b: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t717;
    *(uint8_t*)0x7fff001feefe = t718;
    *(uint8_t*)0x7fff001feefd = t719;
    *(uint8_t*)0x7fff001feefc = t720;
    *(uint8_t*)0x7fff001feefb = t721;
    *(uint8_t*)0x7fff001feefa = t722;
    *(uint8_t*)0x7fff001feef9 = t723;
    *(uint64_t*)0x7fff001feef8 = v11445;

    // 0x18175f499: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x9;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0xee;
    *(uint8_t*)0x7fff001fedac = 0x92;
    *(uint8_t*)0x7fff001fedab = 0x54;
    *(uint8_t*)0x7fff001fedaa = 0x25;
    *(uint8_t*)0x7fff001feda9 = 0x30;
    *(uint64_t*)0x7fff001feda8 = v11616;

    // 0x18175f4b9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t724;
    *(uint8_t*)0x7fff001fedbe = t725;
    *(uint8_t*)0x7fff001fedbd = t726;
    *(uint8_t*)0x7fff001fedbc = t727;
    *(uint8_t*)0x7fff001fedbb = t728;
    *(uint8_t*)0x7fff001fedba = t729;
    *(uint8_t*)0x7fff001fedb9 = t730;
    *(uint64_t*)0x7fff001fedb8 = v11639;

    // 0x18175f4d1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t731;
    *(uint8_t*)0x7fff001fedd6 = t732;
    *(uint8_t*)0x7fff001fedd5 = t733;
    *(uint8_t*)0x7fff001fedd4 = t734;
    *(uint8_t*)0x7fff001fedd3 = t735;
    *(uint8_t*)0x7fff001fedd2 = t736;
    *(uint8_t*)0x7fff001fedd1 = t737;
    *(uint64_t*)0x7fff001fedd0 = v11662;

    // 0x18175f4e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x18175f54c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11828;

    // 0x18175f55e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11863;

    // 0x18175f57d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t738;
    *(uint8_t*)0x7fff001fedc6 = t739;
    *(uint8_t*)0x7fff001fedc5 = t740;
    *(uint8_t*)0x7fff001fedc4 = t741;
    *(uint8_t*)0x7fff001fedc3 = t742;
    *(uint8_t*)0x7fff001fedc2 = t743;
    *(uint8_t*)0x7fff001fedc1 = t744;
    *(uint64_t*)0x7fff001fedc0 = v11894;

    // 0x18175f5b4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11959;

    // 0x18175f5c8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t745;
    *(uint8_t*)0x7fff001fee2e = t746;
    *(uint8_t*)0x7fff001fee2d = t747;
    *(uint8_t*)0x7fff001fee2c = t748;
    *(uint8_t*)0x7fff001fee2b = t749;
    *(uint8_t*)0x7fff001fee2a = t750;
    *(uint8_t*)0x7fff001fee29 = t751;
    *(uint64_t*)0x7fff001fee28 = v11984;

    // 0x18175f5e5: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t752;
    *(uint8_t*)0x7fff001fedb6 = t753;
    *(uint8_t*)0x7fff001fedb5 = t754;
    *(uint8_t*)0x7fff001fedb4 = t755;
    *(uint8_t*)0x7fff001fedb3 = t756;
    *(uint8_t*)0x7fff001fedb2 = t757;
    *(uint8_t*)0x7fff001fedb1 = t758;
    *(uint64_t*)0x7fff001fedb0 = v12011;

    // 0x18175f689: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12176;

    // 0x18175f6e5: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t759;
    *(uint8_t*)0x7fff001fef0e = t760;
    *(uint8_t*)0x7fff001fef0d = t761;
    *(uint8_t*)0x7fff001fef0c = t762;
    *(uint8_t*)0x7fff001fef0b = t763;
    *(uint8_t*)0x7fff001fef0a = t764;
    *(uint8_t*)0x7fff001fef09 = t765;
    *(uint64_t*)0x7fff001fef08 = v12308;

    // 0x18175f713: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t766;
    *(uint8_t*)0x7fff001fef36 = t767;
    *(uint8_t*)0x7fff001fef35 = t768;
    *(uint8_t*)0x7fff001fef34 = t769;
    *(uint8_t*)0x7fff001fef33 = t770;
    *(uint8_t*)0x7fff001fef32 = t771;
    *(uint8_t*)0x7fff001fef31 = t772;
    *(uint64_t*)0x7fff001fef30 = v12347;

    // 0x18175f73d: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t773;
    *(uint8_t*)0x7fff001fef66 = t774;
    *(uint8_t*)0x7fff001fef65 = t775;
    *(uint8_t*)0x7fff001fef64 = t776;
    *(uint8_t*)0x7fff001fef63 = t777;
    *(uint8_t*)0x7fff001fef62 = t778;
    *(uint8_t*)0x7fff001fef61 = t779;
    *(uint64_t*)0x7fff001fef60 = v12378;

    // 0x18175f74f: mov qword ptr [r8 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v12403;

    // 0x18175f75d: mov qword ptr [r8 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v12422;

    // 0x18175f77d: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t780;
    *(uint8_t*)0x7fff001fefde = t781;
    *(uint8_t*)0x7fff001fefdd = t782;
    *(uint8_t*)0x7fff001fefdc = t783;
    *(uint8_t*)0x7fff001fefdb = t784;
    *(uint8_t*)0x7fff001fefda = t785;
    *(uint8_t*)0x7fff001fefd9 = t786;
    *(uint64_t*)0x7fff001fefd8 = v12467;

    // 0x18175f79f: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12494;

    // 0x18175f7c1: mov qword ptr [r8 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12521;

    // 0x18175f804: mov qword ptr [r8 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t787;
    *(uint8_t*)0x7fff001feff6 = t788;
    *(uint8_t*)0x7fff001feff5 = t789;
    *(uint8_t*)0x7fff001feff4 = t790;
    *(uint8_t*)0x7fff001feff3 = t791;
    *(uint8_t*)0x7fff001feff2 = t792;
    *(uint8_t*)0x7fff001feff1 = t793;
    *(uint64_t*)0x7fff001feff0 = v12586;

    // 0x1803e8ad1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x8a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e8ad6;

    // 0x1803e8ade: call 0x18000e5ba
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x8a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e8ae3;

    // 0x18000e5ba: push r15
    *(uint8_t*)0x7fff001feff7 = t794;
    *(uint8_t*)0x7fff001feff6 = t795;
    *(uint8_t*)0x7fff001feff5 = t796;
    *(uint8_t*)0x7fff001feff4 = t797;
    *(uint8_t*)0x7fff001feff3 = t798;
    *(uint8_t*)0x7fff001feff2 = t799;
    *(uint8_t*)0x7fff001feff1 = t800;
    *(uint64_t*)0x7fff001feff0 = v12713;

    // 0x18000e5bc: push r14
    *(uint8_t*)0x7fff001fefef = t801;
    *(uint8_t*)0x7fff001fefee = t802;
    *(uint8_t*)0x7fff001fefed = t803;
    *(uint8_t*)0x7fff001fefec = t804;
    *(uint8_t*)0x7fff001fefeb = t805;
    *(uint8_t*)0x7fff001fefea = t806;
    *(uint8_t*)0x7fff001fefe9 = t807;
    *(uint64_t*)0x7fff001fefe8 = v12717;

    // 0x18000e5be: push r13
    *(uint8_t*)0x7fff001fefe7 = t808;
    *(uint8_t*)0x7fff001fefe6 = t809;
    *(uint8_t*)0x7fff001fefe5 = t810;
    *(uint8_t*)0x7fff001fefe4 = t811;
    *(uint8_t*)0x7fff001fefe3 = t812;
    *(uint8_t*)0x7fff001fefe2 = t813;
    *(uint8_t*)0x7fff001fefe1 = t814;
    *(uint64_t*)0x7fff001fefe0 = v12737;

    // 0x18000e5c0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12727;

    // 0x18000e5c2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t815;
    *(uint8_t*)0x7fff001fefd6 = t816;
    *(uint8_t*)0x7fff001fefd5 = t817;
    *(uint8_t*)0x7fff001fefd4 = t818;
    *(uint8_t*)0x7fff001fefd3 = t819;
    *(uint8_t*)0x7fff001fefd2 = t820;
    *(uint8_t*)0x7fff001fefd1 = t821;
    *(uint64_t*)0x7fff001fefd0 = v12733;

    // 0x18000e5c3: push rdi
    *(uint8_t*)0x7fff001fefcf = t822;
    *(uint8_t*)0x7fff001fefce = t823;
    *(uint8_t*)0x7fff001fefcd = t824;
    *(uint8_t*)0x7fff001fefcc = t825;
    *(uint8_t*)0x7fff001fefcb = t826;
    *(uint8_t*)0x7fff001fefca = t827;
    *(uint8_t*)0x7fff001fefc9 = t828;
    *(uint64_t*)0x7fff001fefc8 = v12691;

    // 0x18000e5c4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t829;
    *(uint8_t*)0x7fff001fefc6 = t830;
    *(uint8_t*)0x7fff001fefc5 = t831;
    *(uint8_t*)0x7fff001fefc4 = t832;
    *(uint8_t*)0x7fff001fefc3 = t833;
    *(uint8_t*)0x7fff001fefc2 = t834;
    *(uint8_t*)0x7fff001fefc1 = t835;
    *(uint64_t*)0x7fff001fefc0 = v12747;

    // 0x18000e5c5: push rbx
    *(uint8_t*)0x7fff001fefbf = t836;
    *(uint8_t*)0x7fff001fefbe = t837;
    *(uint8_t*)0x7fff001fefbd = t838;
    *(uint8_t*)0x7fff001fefbc = t839;
    *(uint8_t*)0x7fff001fefbb = t840;
    *(uint8_t*)0x7fff001fefba = t841;
    *(uint8_t*)0x7fff001fefb9 = t842;
    *(uint64_t*)0x7fff001fefb8 = v12725;

    // 0x18000e609: mov qword ptr [rsp + 0x40], r14
    *(uint8_t*)0x7fff001fefb7 = t843;
    *(uint8_t*)0x7fff001fefb6 = t844;
    *(uint8_t*)0x7fff001fefb5 = t845;
    *(uint8_t*)0x7fff001fefb4 = t846;
    *(uint8_t*)0x7fff001fefb3 = t847;
    *(uint8_t*)0x7fff001fefb2 = t848;
    *(uint8_t*)0x7fff001fefb1 = t849;
    *(uint64_t*)0x7fff001fefb0 = v12877;

    // 0x18000e663: cmp r15, rbx
    *(bytes<0>*)<sym> = t850;

    // 0x18000e66a: cmp rdx, rax
    *(bytes<0>*)<sym> = t851;

    // 0x18000e6aa: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0xe6;
    *(uint64_t*)0x7fff001fef68 = 0x18000e6ad;

    // 0xb86b692da1ac44ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xb86b692da1ac44ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xb86b692da1ac44f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xb86b692da1ac44f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xb86b692da1ac44f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xb86b692da1ac44f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xb86b692da1ac44f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xb86b692da1ac44fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xb86b692da1ac44fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xb86b692da1ac44fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xb86b692da1ac4500: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xb86b692da1ac4502: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xb86b692da1ac4504: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xb86b692da1ac4506: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xb86b692da1ac4508: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xb86b692da1ac450a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xb86b692da1ac450c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xb86b692da1ac450e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xb86b692da1ac4510: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xb86b692da1ac4512: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xb86b692da1ac4514: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xb86b692da1ac4516: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xb86b692da1ac4518: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xb86b692da1ac451a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xb86b692da1ac451c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xb86b692da1ac451e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xb86b692da1ac4520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xb86b692da1ac4522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xb86b692da1ac4524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xb86b692da1ac4526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xb86b692da1ac4528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xb86b692da1ac452a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xb86b692da1ac452c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xb86b692da1ac452e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xb86b692da1ac4530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xb86b692da1ac4532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xb86b692da1ac4534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xb86b692da1ac4536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xb86b692da1ac4538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xb86b692da1ac453a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xb86b692da1ac453c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;
```
