# Devirtualized pseudocode — chain driver_1403c7ff8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c7ff8` |
| seed | `0x86ad29cd187a008d` |
| insns_emulated | `4000` |
| expected_insns | `1633` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14180294a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3578 |
| raw mem_writes | 3811 |
| stmts after lifting | 7389 |
| constant-only writes before fold | 4694 |
| constant-only writes after fold  | 4694 |
| byte-stores coalesced | 397 |
| stmts killed by DCE | 3805 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3ffffffffff
   rdx = 0xfffffffffffffd80
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fec90
   rip = 0x14180294d
```

## CSE common sub-expressions

```
    t1 = (v2901 - v2844)
    t2 = (v2903 - v2861)
    t3 = (v2919 + v2911)
    t4 = (v2861 + v2844)
    t5 = (v2973 ^ v2403)
    t6 = (v3131 + v3446)
    t7 = (v3484 - v3064)
    t8 = (v3902 - v3064)
    t9 = (v3915 - v3896)
   t10 = (v3896 + v3064)
   t11 = (v3966 - v3900)
   t12 = (v4046 + v3968)
   t13 = (v4061 + v4053)
   t14 = (v4073 + v3968)
   t15 = (v4088 + v4080)
   t16 = (v4429 - v4431)
   t17 = (v4431 - v4427)
   t18 = (v4594 + v4441)
   t19 = (v7545 - v7547)
   t20 = (v7580 - v7547)
   t21 = (v7589 - v7557)
   t22 = (v7587 + v7609)
   t23 = -(v7609)
   t24 = (v7860 - v7852)
   t25 = (v7862 + v7870)
   t26 = (v8601 - v7846)
   t27 = -(v8698)
   t28 = (v8897 - v8822)
   t29 = (v8899 + v8685)
   t30 = (v8915 + v8923)
   t31 = (v8948 - v8952)
   t32 = (v9012 + v8962)
   t33 = (v9102 - v8952)
   t34 = (v9134 + v9126)
   t35 = (v8702 - v8822)
   t36 = (v9242 - v9240)
   t37 = concat(extract<63:8>(v8822), 0xea)
   t38 = concat(extract<63:8>(v8822), 0xeb)
   t39 = (v9302 + v9240)
   t40 = (v9863 - v9865)
   t41 = (v9865 + v9875)
   t42 = (v9887 - v9879)
   t43 = (v9897 + v9889)
   t44 = (v9924 - v9928)
   t45 = (v9944 + v9936)
   t46 = (v9963 - v9928)
   t47 = (v9987 + v9979)
   t48 = -(v10025)
   t49 = (v10815 - v10817)
   t50 = (v10835 - v10817)
   t51 = (v10837 + v8678)
   t52 = (v10845 - v10855)
   t53 = (v10859 + v10867)
   t54 = (v10817 + v10883)
   t55 = -(v10883)
   t56 = (v12137 & v12135)
   t57 = (v12146 & v12135)
   t58 = (v12133 >> 0x26)
   t59 = zext<?>(v12179)
   t60 = (v12180 << 0x26)
   t61 = (v12190 | v12148)
   t62 = (v12404 - v12197)
   t63 = (v13537 * v12537)
   t64 = (v13545 & v13543)
   t65 = (v13535 + v13539)
   t66 = (v13554 & v13543)
   t67 = (v13583 >> 0x2a)
   t68 = zext<?>(v13594)
   t69 = concat(0x0, (((~(v13623) & ~(v13627)) == 1) ? 0x1 : 0x0))
   t70 = (v13539 + v13535)
   t71 = (v13631 + 0x14)
   t72 = (v13639 & v13543)
   t73 = zext<?>(v13662)
   t74 = (v13663 << 0x2a)
   t75 = (v13647 - v13678)
   t76 = (v13680 + v13671)
   t77 = zext<?>(v13837)
   t78 = (v13815 + v13585)
   t79 = (v13846 & v13848)
   t80 = concat(0x0, (((~(v13866) & ~(v13870)) == 1) ? 0x1 : 0x0))
   t81 = (v13874 + 0x14)
   t82 = (v13876 & v13848)
   t83 = zext<?>(v13901)
   t84 = (v13902 << 0x2a)
   t85 = (v13886 - v13809)
   t86 = (v13917 + v13910)
   t87 = (v13935 * v12615)
   t88 = concat(0x9010a2, (0x7 & extract<7:0>(v13937)))
   t89 = zext<?>(v13961)
   t90 = zext<?>(v13966)
   t91 = concat(extract<63:8>(v13962), (extract<7:0>((v13811 + v13937)) - extract<7:0>((v13954 + v13954))))
   t92 = zext<?>(v13981)
   t93 = concat(extract<63:8>(v13982), (extract<7:0>(v13937) & 0x1f))
   t94 = concat(extract<63:8>(v13964), (extract<7:0>((v13811 + v13937)) & 0x1f))
   t95 = zext<?>(v14005)
   t96 = concat(extract<63:8>(v14006), (extract<7:0>(v13937) >> 0x5))
   t97 = concat(0x9010a2, ((0x7 & extract<7:0>(v13937)) >> 0x4))
   t98 = concat(extract<63:8>(v14006), ((extract<7:0>(v13937) >> 0x5) + zext<?>(v14024)))
   t99 = concat(extract<63:8>(v13962), ((extract<7:0>((v13811 + v13937)) - extract<7:0>((v13954 + v13954))) & 0x1f))
  t100 = concat(extract<63:8>(v14006), (((extract<7:0>(v13937) >> 0x5) + zext<?>(v14024)) - (((0x7 & extract<7:0>(v13937)) >> 0x4) + zext<?>(v14047))))
  t101 = concat(extract<63:8>(v14006), ((((extract<7:0>(v13937) >> 0x5) + zext<?>(v14024)) - (((0x7 & extract<7:0>(v13937)) >> 0x4) + zext<?>(v14047))) << 0x5))
  t102 = concat(extract<63:8>(v14006), (((((extract<7:0>(v13937) >> 0x5) + zext<?>(v14024)) - (((0x7 & extract<7:0>(v13937)) >> 0x4) + zext<?>(v14047))) << 0x5) | ((extract<7:0>((v13811 + v13937)) - extract<7:0>((v13954 + v13954))) & 0x1f)))
  t103 = (v14254 ^ v14252)
  t104 = (v14256 * v14252)
  t105 = (v14267 >> 0x3c)
  t106 = (v14276 >> 0x20)
  t107 = (v14278 >> (zext<64>(extract<7:0>(v14269)) & 0x3f))
  t108 = (v14285 ^ v14263)
  t109 = (v14300 * v14252)
  t110 = (v14313 ^ v14311)
  t111 = (v14315 * v14311)
  t112 = (v14326 >> 0x3c)
  t113 = (v14335 >> 0x20)
  t114 = (v14337 >> (zext<64>(extract<7:0>(v14328)) & 0x3f))
  t115 = (v14344 ^ v14322)
  t116 = (v14351 * v14311)
  t117 = (v14307 ^ v14358)
  t118 = (v14369 ^ v14362)
  t119 = (v14380 ^ v14378)
  t120 = (v14393 * v14378)
  t121 = (v14404 >> 0x3c)
  t122 = (v14413 >> 0x20)
  t123 = (v14415 >> (zext<64>(extract<7:0>(v14406)) & 0x3f))
  t124 = (v14422 ^ v14400)
  t125 = (v14429 * v14378)
  t126 = (v14436 ^ v14358)
  t127 = (v14447 ^ v14440)
  t128 = (v14449 | v14371)
  t129 = concat(0x0, ((v14468 == 1) ? 0x1 : 0x0))
  t130 = (v14474 ^ v14472)
  t131 = (v14476 * v14472)
  t132 = (v14487 >> 0x3c)
  t133 = (v14496 >> 0x20)
  t134 = (v14498 >> (zext<64>(extract<7:0>(v14489)) & 0x3f))
  t135 = (v14505 ^ v14483)
  t136 = (v14512 * v14472)
  t137 = (v14519 ^ v14358)
  t138 = concat(0x0, ((v14538 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v14548)
  t140 = (v14292 * v14549)
  t141 = (v14556 + v14206)
  t142 = (v14616 * v14549)
  t143 = (v14624 + v14206)
  t144 = (v14735 ^ v14731)
  t145 = (v14737 * v14731)
  t146 = (v14748 >> 0x3c)
  t147 = (v14757 >> 0x20)
  t148 = (v14759 >> (zext<64>(extract<7:0>(v14750)) & 0x3f))
  t149 = (v14766 ^ v14744)
  t150 = (v14782 ^ v14780)
  t151 = (v14784 * v14780)
  t152 = (v14795 >> 0x3c)
  t153 = (v14804 >> 0x20)
  t154 = (v14806 >> (zext<64>(extract<7:0>(v14797)) & 0x3f))
  t155 = (v14773 * v14731)
  t156 = (v14813 ^ v14791)
  t157 = (v14824 * v14780)
  t158 = (v14820 ^ v14831)
  t159 = (v14844 ^ v14842)
  t160 = (v14846 * v14842)
  t161 = (v14857 >> 0x3c)
  t162 = (v14866 >> 0x20)
  t163 = (v14868 >> (zext<64>(extract<7:0>(v14859)) & 0x3f))
  t164 = (v14882 ^ v14835)
  t165 = (v14875 ^ v14853)
  t166 = (v14904 * v14842)
  t167 = (v14911 ^ v14831)
  t168 = (v14932 ^ v14925)
  t169 = concat(0x0, ((v14946 == 1) ? 0x1 : 0x0))
  t170 = (v14963 ^ v14961)
  t171 = (v14965 * v14961)
  t172 = (v14976 >> 0x3c)
  t173 = (v14985 >> 0x20)
  t174 = (v14987 >> (zext<64>(extract<7:0>(v14978)) & 0x3f))
  t175 = (v14994 ^ v14972)
  t176 = (v15001 * v14961)
  t177 = (v15008 ^ v14831)
  t178 = (v15019 ^ v15012)
  t179 = (v14941 | v14891)
  t180 = (v15039 | v15021)
  t181 = concat(0x0, ((v15058 == 0) ? 0x1 : 0x0))
  t182 = concat(v7223, v7224, v7225, v7226, v7227, v7228, v7229, v14541)
  t183 = (v16004 ^ v16000)
  t184 = (v16006 * v16000)
  t185 = (v16017 >> 0x3c)
  t186 = (v16026 >> 0x20)
  t187 = (v16028 >> (zext<64>(extract<7:0>(v16019)) & 0x3f))
  t188 = (v16044 ^ v16042)
  t189 = (v16046 * v16042)
  t190 = (v16057 >> 0x3c)
  t191 = (v16066 >> 0x20)
  t192 = (v16068 >> (zext<64>(extract<7:0>(v16059)) & 0x3f))
  t193 = (v16035 ^ v16013)
  t194 = (v16082 * v16000)
  t195 = (v16075 ^ v16053)
  t196 = (v16093 * v16042)
  t197 = (v16100 ^ v16089)
  t198 = (v16111 ^ v16104)
  t199 = (v16122 ^ v16120)
  t200 = (v16124 * v16120)
  t201 = (v16135 >> 0x3c)
  t202 = (v16144 >> 0x20)
  t203 = (v16146 >> (zext<64>(extract<7:0>(v16137)) & 0x3f))
  t204 = (v16153 ^ v16131)
  t205 = (v16160 * v16120)
  t206 = (v16167 ^ v16089)
  t207 = (v16178 ^ v16171)
  t208 = (v16189 ^ v16187)
  t209 = (v16191 * v16187)
  t210 = (v16202 >> 0x3c)
  t211 = (v16211 >> 0x20)
  t212 = (v16213 >> (zext<64>(extract<7:0>(v16204)) & 0x3f))
  t213 = (v16180 | v16113)
  t214 = (v16220 ^ v16198)
  t215 = (v16234 * v16187)
  t216 = (v16241 ^ v16089)
  t217 = (v16252 ^ v16245)
  t218 = (v16254 | v16227)
  t219 = concat(0x0, ((v16353 == 0) ? 0x1 : 0x0))
  t220 = (v16368 ^ v16366)
  t221 = (v16370 * v16366)
  t222 = (v16381 >> 0x3c)
  t223 = (v16390 >> 0x20)
  t224 = (v16392 >> (zext<64>(extract<7:0>(v16383)) & 0x3f))
  t225 = (v16399 ^ v16377)
  t226 = (v16413 * v16366)
  t227 = (v16420 ^ v14358)
  t228 = (v16463 + v16455)
  t229 = (v16535 ^ v12654)
  t230 = (v16561 - v16554)
  t231 = (v16602 | v14884)
  t232 = concat(0x0, ((v16609 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v16615)
  t234 = (v16654 | v16616)
  t235 = (v16661 | v16636)
  t236 = (v16686 * v16563)
  t237 = (v16693 - v16695)
  t238 = (v16707 + v16699)
  t239 = (v16744 - v16554)
  t240 = (v16757 - v16695)
  t241 = (v16695 + v16554)
  t242 = -(v16845)
  t243 = (v16878 - v16870)
  t244 = (v16817 - v16870)
  t245 = (v17149 - v17147)
  t246 = (v17165 - v17147)
  t247 = (v17139 ^ v17147)
  t248 = (v17321 - v17323)
  t249 = (v17337 - v17333)
  t250 = (v17359 + v17323)
  t251 = (v17220 - v17388)
  t252 = (v17456 - v17454)
  t253 = (v17470 * v17454)
  t254 = zext<?>(v17501)
  t255 = zext<?>(v17504)
  t256 = (v17524 * v17505)
  t257 = (v17555 ^ v17551)
  t258 = (v17557 * v17551)
  t259 = (v17568 >> 0x3c)
  t260 = (v17577 >> 0x20)
  t261 = (v17579 >> (zext<64>(extract<7:0>(v17570)) & 0x3f))
  t262 = -(v17454)
  t263 = zext<?>(v17605)
  t264 = zext<?>(v17613)
  t265 = (v17620 ^ v17618)
  t266 = (v17622 * v17618)
  t267 = (v17633 >> 0x3c)
  t268 = (v17629 >> 0x20)
  t269 = (v17644 >> (zext<64>(extract<7:0>(v17637)) & 0x3f))
  t270 = zext<?>(v17658)
  t271 = zext<?>(v17666)
  t272 = zext<?>(v17671)
  t273 = concat(extract<63:8>(v17672), (extract<7:0>(v17671) ^ 0xf9))
  t274 = concat(extract<63:8>(v17672), ((extract<7:0>(v17671) ^ 0xf9) + 0x6c))
  t275 = zext<?>(v17694)
  t276 = zext<?>(v17699)
  t277 = (v17526 + v17597)
  t278 = (v17700 + v17597)
  t279 = (v17875 | v12742)
  t280 = (v17889 | v16636)
  t281 = (v17915 * v17907)
  t282 = (v17947 - v17922)
  t283 = (v17963 + v17955)
  t284 = (v17973 - v12524)
  t285 = (v17983 + v17975)
  t286 = (v18333 - v18335)
  t287 = (v18347 + v18335)
  t288 = (v18410 - v18412)
  t289 = (v18422 + v18412)
  t290 = zext<?>(v18773)
  t291 = zext<?>(v18776)
  t292 = zext<?>(v18784)
  t293 = zext<?>(v18787)
  t294 = (v18795 >> 0x1d)
  t295 = zext<?>(v18817)
  t296 = zext<?>(v18820)
  t297 = zext<?>(v18836)
  t298 = zext<?>(v18847)
  t299 = (v18837 << 0x1d)
  t300 = (v18788 | v18855)
  t301 = (v18869 >> 0x3a)
  t302 = concat(extract<63:8>(v18871), (extract<7:0>(v18871) + zext<?>(v18880)))
  t303 = zext<?>(v18895)
  t304 = (v18896 << 0x3a)
  t305 = (v18862 & v18905)
  t306 = (v18907 - v18914)
  t307 = (v18916 + v18898)
  t308 = (v19869 - v19738)
  t309 = (v19719 - v19734)
  t310 = -(v20147)
  t311 = (v20305 - v20280)
  t312 = (v21666 - v21535)
  t313 = (v21516 - v21531)
  t314 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t315 = (v21942 - v21944)
  t316 = (v21954 + v21944)
  t317 = (v22102 - v22077)
  t318 = (v22130 + v22106)
  t319 = -(v21694)
  t320 = (v22199 + v21694)
  t321 = (v22369 & v22367)
  t322 = (v22378 & v22367)
  t323 = (v22365 >> 0x26)
  t324 = zext<?>(v22411)
  t325 = (v22412 << 0x26)
  t326 = (v22422 | v22380)
  t327 = (v22636 - v22429)
  t328 = (v23769 * v22769)
  t329 = (v23777 & v23775)
  t330 = (v23786 & v23775)
  t331 = (v23815 >> 0x2a)
  t332 = zext<?>(v23826)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v2805)
  t418 = extract<55:48>(v2805)
  t419 = extract<47:40>(v2805)
  t420 = extract<39:32>(v2805)
  t421 = extract<31:24>(v2805)
  t422 = extract<23:16>(v2805)
  t423 = extract<15:8>(v2805)
  t424 = extract<63:56>(v2818)
  t425 = extract<55:48>(v2818)
  t426 = extract<47:40>(v2818)
  t427 = extract<39:32>(v2818)
  t428 = extract<31:24>(v2818)
  t429 = extract<23:16>(v2818)
  t430 = extract<15:8>(v2818)
  t431 = extract<63:56>(v2844)
  t432 = extract<55:48>(v2844)
  t433 = extract<47:40>(v2844)
  t434 = extract<39:32>(v2844)
  t435 = extract<31:24>(v2844)
  t436 = extract<23:16>(v2844)
  t437 = extract<15:8>(v2844)
  t438 = extract<63:56>(v2994)
  t439 = extract<55:48>(v2994)
  t440 = extract<47:40>(v2994)
  t441 = extract<39:32>(v2994)
  t442 = extract<31:24>(v2994)
  t443 = extract<23:16>(v2994)
  t444 = extract<15:8>(v2994)
  t445 = extract<63:56>(v3025)
  t446 = extract<55:48>(v3025)
  t447 = extract<47:40>(v3025)
  t448 = extract<39:32>(v3025)
  t449 = extract<31:24>(v3025)
  t450 = extract<23:16>(v3025)
  t451 = extract<15:8>(v3025)
  t452 = extract<63:56>(v3051)
  t453 = extract<55:48>(v3051)
  t454 = extract<47:40>(v3051)
  t455 = extract<39:32>(v3051)
  t456 = extract<31:24>(v3051)
  t457 = extract<23:16>(v3051)
  t458 = extract<15:8>(v3051)
  t459 = extract<63:56>(v3066)
  t460 = extract<55:48>(v3066)
  t461 = extract<47:40>(v3066)
  t462 = extract<39:32>(v3066)
  t463 = extract<31:24>(v3066)
  t464 = extract<23:16>(v3066)
  t465 = extract<15:8>(v3066)
  t466 = extract<63:56>(v3079)
  t467 = extract<55:48>(v3079)
  t468 = extract<47:40>(v3079)
  t469 = extract<39:32>(v3079)
  t470 = extract<31:24>(v3079)
  t471 = extract<23:16>(v3079)
  t472 = extract<15:8>(v3079)
  t473 = extract<63:56>(v3118)
  t474 = extract<55:48>(v3118)
  t475 = extract<47:40>(v3118)
  t476 = extract<39:32>(v3118)
  t477 = extract<31:24>(v3118)
  t478 = extract<23:16>(v3118)
  t479 = extract<15:8>(v3118)
  t480 = extract<63:56>(v3465)
  t481 = extract<55:48>(v3465)
  t482 = extract<47:40>(v3465)
  t483 = extract<39:32>(v3465)
  t484 = extract<31:24>(v3465)
  t485 = extract<23:16>(v3465)
  t486 = extract<15:8>(v3465)
  t487 = extract<63:56>(v3064)
  t488 = extract<55:48>(v3064)
  t489 = extract<47:40>(v3064)
  t490 = extract<39:32>(v3064)
  t491 = extract<31:24>(v3064)
  t492 = extract<23:16>(v3064)
  t493 = extract<15:8>(v3064)
  t494 = extract<63:56>(v7695)
  t495 = extract<55:48>(v7695)
  t496 = extract<47:40>(v7695)
  t497 = extract<39:32>(v7695)
  t498 = extract<31:24>(v7695)
  t499 = extract<23:16>(v7695)
  t500 = extract<15:8>(v7695)
  t501 = extract<63:56>(v9754)
  t502 = extract<55:48>(v9754)
  t503 = extract<47:40>(v9754)
  t504 = extract<39:32>(v9754)
  t505 = extract<31:24>(v9754)
  t506 = extract<23:16>(v9754)
  t507 = extract<15:8>(v9754)
  t508 = extract<63:56>(v9232)
  t509 = extract<55:48>(v9232)
  t510 = extract<47:40>(v9232)
  t511 = extract<39:32>(v9232)
  t512 = extract<31:24>(v9232)
  t513 = extract<23:16>(v9232)
  t514 = extract<15:8>(v9232)
  t515 = extract<63:56>(v9306)
  t516 = extract<55:48>(v9306)
  t517 = extract<47:40>(v9306)
  t518 = extract<39:32>(v9306)
  t519 = extract<31:24>(v9306)
  t520 = extract<23:16>(v9306)
  t521 = extract<15:8>(v9306)
  t522 = extract<63:56>(v10061)
  t523 = extract<55:48>(v10061)
  t524 = extract<47:40>(v10061)
  t525 = extract<39:32>(v10061)
  t526 = extract<31:24>(v10061)
  t527 = extract<23:16>(v10061)
  t528 = extract<15:8>(v10061)
  t529 = extract<63:56>(v10753)
  t530 = extract<55:48>(v10753)
  t531 = extract<47:40>(v10753)
  t532 = extract<39:32>(v10753)
  t533 = extract<31:24>(v10753)
  t534 = extract<23:16>(v10753)
  t535 = extract<15:8>(v10753)
  t536 = extract<63:56>(v10053)
  t537 = extract<55:48>(v10053)
  t538 = extract<47:40>(v10053)
  t539 = extract<39:32>(v10053)
  t540 = extract<31:24>(v10053)
  t541 = extract<23:16>(v10053)
  t542 = extract<15:8>(v10053)
  t543 = extract<63:56>(v10911)
  t544 = extract<55:48>(v10911)
  t545 = extract<47:40>(v10911)
  t546 = extract<39:32>(v10911)
  t547 = extract<31:24>(v10911)
  t548 = extract<23:16>(v10911)
  t549 = extract<15:8>(v10911)
  t550 = extract<63:56>(v11263)
  t551 = extract<55:48>(v11263)
  t552 = extract<47:40>(v11263)
  t553 = extract<39:32>(v11263)
  t554 = extract<31:24>(v11263)
  t555 = extract<23:16>(v11263)
  t556 = extract<15:8>(v11263)
  t557 = extract<63:56>(v11283)
  t558 = extract<55:48>(v11283)
  t559 = extract<47:40>(v11283)
  t560 = extract<39:32>(v11283)
  t561 = extract<31:24>(v11283)
  t562 = extract<23:16>(v11283)
  t563 = extract<15:8>(v11283)
  t564 = extract<63:56>(v11341)
  t565 = extract<55:48>(v11341)
  t566 = extract<47:40>(v11341)
  t567 = extract<39:32>(v11341)
  t568 = extract<31:24>(v11341)
  t569 = extract<23:16>(v11341)
  t570 = extract<15:8>(v11341)
  t571 = extract<63:56>(v11583)
  t572 = extract<55:48>(v11583)
  t573 = extract<47:40>(v11583)
  t574 = extract<39:32>(v11583)
  t575 = extract<31:24>(v11583)
  t576 = extract<23:16>(v11583)
  t577 = extract<15:8>(v11583)
  t578 = extract<63:56>(v11630)
  t579 = extract<55:48>(v11630)
  t580 = extract<47:40>(v11630)
  t581 = extract<39:32>(v11630)
  t582 = extract<31:24>(v11630)
  t583 = extract<23:16>(v11630)
  t584 = extract<15:8>(v11630)
  t585 = extract<63:56>(v11313)
  t586 = extract<55:48>(v11313)
  t587 = extract<47:40>(v11313)
  t588 = extract<39:32>(v11313)
  t589 = extract<31:24>(v11313)
  t590 = extract<23:16>(v11313)
  t591 = extract<15:8>(v11313)
  t592 = extract<63:56>(v11293)
  t593 = extract<55:48>(v11293)
  t594 = extract<47:40>(v11293)
  t595 = extract<39:32>(v11293)
  t596 = extract<31:24>(v11293)
  t597 = extract<23:16>(v11293)
  t598 = extract<15:8>(v11293)
  t599 = extract<63:56>(v11708)
  t600 = extract<55:48>(v11708)
  t601 = extract<47:40>(v11708)
  t602 = extract<39:32>(v11708)
  t603 = extract<31:24>(v11708)
  t604 = extract<23:16>(v11708)
  t605 = extract<15:8>(v11708)
  t606 = extract<63:56>(v11299)
  t607 = extract<55:48>(v11299)
  t608 = extract<47:40>(v11299)
  t609 = extract<39:32>(v11299)
  t610 = extract<31:24>(v11299)
  t611 = extract<23:16>(v11299)
  t612 = extract<15:8>(v11299)
  t613 = extract<63:56>(v11305)
  t614 = extract<55:48>(v11305)
  t615 = extract<47:40>(v11305)
  t616 = extract<39:32>(v11305)
  t617 = extract<31:24>(v11305)
  t618 = extract<23:16>(v11305)
  t619 = extract<15:8>(v11305)
  t620 = extract<63:56>(v11705)
  t621 = extract<55:48>(v11705)
  t622 = extract<47:40>(v11705)
  t623 = extract<39:32>(v11705)
  t624 = extract<31:24>(v11705)
  t625 = extract<23:16>(v11705)
  t626 = extract<15:8>(v11705)
  t627 = extract<63:56>(v11315)
  t628 = extract<55:48>(v11315)
  t629 = extract<47:40>(v11315)
  t630 = extract<39:32>(v11315)
  t631 = extract<31:24>(v11315)
  t632 = extract<23:16>(v11315)
  t633 = extract<15:8>(v11315)
  t634 = extract<63:56>(v11319)
  t635 = extract<55:48>(v11319)
  t636 = extract<47:40>(v11319)
  t637 = extract<39:32>(v11319)
  t638 = extract<31:24>(v11319)
  t639 = extract<23:16>(v11319)
  t640 = extract<15:8>(v11319)
  t641 = extract<31:0>(v12164)
  t642 = extract<63:56>(v12537)
  t643 = extract<55:48>(v12537)
  t644 = extract<47:40>(v12537)
  t645 = extract<39:32>(v12537)
  t646 = extract<31:24>(v12537)
  t647 = extract<23:16>(v12537)
  t648 = extract<15:8>(v12537)
  t649 = extract<63:56>(v12576)
  t650 = extract<55:48>(v12576)
  t651 = extract<47:40>(v12576)
  t652 = extract<39:32>(v12576)
  t653 = extract<31:24>(v12576)
  t654 = extract<23:16>(v12576)
  t655 = extract<15:8>(v12576)
  t656 = extract<63:56>(v12602)
  t657 = extract<55:48>(v12602)
  t658 = extract<47:40>(v12602)
  t659 = extract<39:32>(v12602)
  t660 = extract<31:24>(v12602)
  t661 = extract<23:16>(v12602)
  t662 = extract<15:8>(v12602)
  t663 = extract<63:56>(v12615)
  t664 = extract<55:48>(v12615)
  t665 = extract<47:40>(v12615)
  t666 = extract<39:32>(v12615)
  t667 = extract<31:24>(v12615)
  t668 = extract<23:16>(v12615)
  t669 = extract<15:8>(v12615)
  t670 = extract<63:56>(v12628)
  t671 = extract<55:48>(v12628)
  t672 = extract<47:40>(v12628)
  t673 = extract<39:32>(v12628)
  t674 = extract<31:24>(v12628)
  t675 = extract<23:16>(v12628)
  t676 = extract<15:8>(v12628)
  t677 = extract<63:56>(v12654)
  t678 = extract<55:48>(v12654)
  t679 = extract<47:40>(v12654)
  t680 = extract<39:32>(v12654)
  t681 = extract<31:24>(v12654)
  t682 = extract<23:16>(v12654)
  t683 = extract<15:8>(v12654)
  t684 = extract<63:56>(v12667)
  t685 = extract<55:48>(v12667)
  t686 = extract<47:40>(v12667)
  t687 = extract<39:32>(v12667)
  t688 = extract<31:24>(v12667)
  t689 = extract<23:16>(v12667)
  t690 = extract<15:8>(v12667)
  t691 = extract<63:56>(v12680)
  t692 = extract<55:48>(v12680)
  t693 = extract<47:40>(v12680)
  t694 = extract<39:32>(v12680)
  t695 = extract<31:24>(v12680)
  t696 = extract<23:16>(v12680)
  t697 = extract<15:8>(v12680)
  t698 = (0x1ee858 + extract<31:0>(v13587))
  t699 = (v13547 - v13556)
  t700 = (v13647 - 0x14)
  t701 = ((extract<31:0>(v13629) + v13594) + zext<?>(v13656))
  t702 = (v13547 - v13850)
  t703 = (v13886 - 0x14)
  t704 = ((extract<31:0>(v13872) + v13837) + zext<?>(v13895))
  t705 = extract<63:56>(v13937)
  t706 = extract<55:48>(v13937)
  t707 = extract<47:40>(v13937)
  t708 = extract<39:32>(v13937)
  t709 = extract<31:24>(v13937)
  t710 = extract<23:16>(v13937)
  t711 = extract<15:8>(v13937)
  t712 = extract<31:0>((v13811 + v13937))
  t713 = extract<31:0>((v13954 + v13954))
  t714 = extract<31:0>(v13937)
  t715 = ((extract<7:0>((v13811 + v13937)) & 0x1f) - (extract<7:0>(v13937) & 0x1f))
  t716 = ((extract<7:0>((v13811 + v13937)) & 0x1f) - ((extract<7:0>((v13811 + v13937)) - extract<7:0>((v13954 + v13954))) & 0x1f))
  t717 = extract<63:56>(v13884)
  t718 = extract<55:48>(v13884)
  t719 = extract<47:40>(v13884)
  t720 = extract<39:32>(v13884)
  t721 = extract<31:24>(v13884)
  t722 = extract<23:16>(v13884)
  t723 = extract<15:8>(v13884)
  t724 = (v14523 - v14530)
  t725 = (extract<31:0>(v14546) & extract<31:0>(v14470))
  t726 = extract<63:56>(v14549)
  t727 = extract<55:48>(v14549)
  t728 = extract<47:40>(v14549)
  t729 = extract<39:32>(v14549)
  t730 = extract<31:24>(v14548)
  t731 = extract<23:16>(v14548)
  t732 = extract<15:8>(v14548)
  t733 = extract<63:56>(v14884)
  t734 = extract<55:48>(v14884)
  t735 = extract<47:40>(v14884)
  t736 = extract<39:32>(v14884)
  t737 = extract<31:24>(v14884)
  t738 = extract<23:16>(v14884)
  t739 = extract<15:8>(v14884)
  t740 = extract<63:56>(v15021)
  t741 = extract<55:48>(v15021)
  t742 = extract<47:40>(v15021)
  t743 = extract<39:32>(v15021)
  t744 = extract<31:24>(v15021)
  t745 = extract<23:16>(v15021)
  t746 = extract<15:8>(v15021)
  t747 = (extract<31:0>(v16613) & extract<31:0>(v16611))
  t748 = extract<63:56>(v16616)
  t749 = extract<55:48>(v16616)
  t750 = extract<47:40>(v16616)
  t751 = extract<39:32>(v16616)
  t752 = extract<31:24>(v16615)
  t753 = extract<23:16>(v16615)
  t754 = extract<15:8>(v16615)
  t755 = extract<63:56>(v16554)
  t756 = extract<55:48>(v16554)
  t757 = extract<47:40>(v16554)
  t758 = extract<39:32>(v16554)
  t759 = extract<31:24>(v16554)
  t760 = extract<23:16>(v16554)
  t761 = extract<15:8>(v16554)
  t762 = extract<63:56>(v16809)
  t763 = extract<55:48>(v16809)
  t764 = extract<47:40>(v16809)
  t765 = extract<39:32>(v16809)
  t766 = extract<31:24>(v16809)
  t767 = extract<23:16>(v16809)
  t768 = extract<15:8>(v16809)
  t769 = extract<63:56>(v17000)
  t770 = extract<55:48>(v17000)
  t771 = extract<47:40>(v17000)
  t772 = extract<39:32>(v17000)
  t773 = extract<31:24>(v17000)
  t774 = extract<23:16>(v17000)
  t775 = extract<15:8>(v17000)
  t776 = extract<63:56>(v17227)
  t777 = extract<55:48>(v17227)
  t778 = extract<47:40>(v17227)
  t779 = extract<39:32>(v17227)
  t780 = extract<31:24>(v17227)
  t781 = extract<23:16>(v17227)
  t782 = extract<15:8>(v17227)
  t783 = extract<63:56>(v17367)
  t784 = extract<55:48>(v17367)
  t785 = extract<47:40>(v17367)
  t786 = extract<39:32>(v17367)
  t787 = extract<31:24>(v17367)
  t788 = extract<23:16>(v17367)
  t789 = extract<15:8>(v17367)
  t790 = extract<63:56>(v17402)
  t791 = extract<55:48>(v17402)
  t792 = extract<47:40>(v17402)
  t793 = extract<39:32>(v17402)
  t794 = extract<31:24>(v17402)
  t795 = extract<23:16>(v17402)
  t796 = extract<15:8>(v17402)
  t797 = extract<31:0>(v17499)
  t798 = (v17501 >> 0x8)
  t799 = (extract<31:0>(v17564) ^ extract<31:0>(v17586))
  t800 = (0xab9cda33 * v17605)
  t801 = (extract<31:0>(v17635) ^ extract<31:0>(v17651))
  t802 = (0xc58b69ab * v17658)
  t803 = (v17666 ^ v17613)
  t804 = extract<31:0>(v17686)
  t805 = (extract<31:0>(v17697) >> (zext<32>(((extract<7:0>(v17671) ^ 0xf9) + 0x6c)) & 0x1f))
  t806 = extract<63:56>(v17773)
  t807 = extract<55:48>(v17773)
  t808 = extract<47:40>(v17773)
  t809 = extract<39:32>(v17773)
  t810 = extract<31:24>(v17773)
  t811 = extract<23:16>(v17773)
  t812 = extract<15:8>(v17773)
  t813 = extract<63:56>(v17922)
  t814 = extract<55:48>(v17922)
  t815 = extract<47:40>(v17922)
  t816 = extract<39:32>(v17922)
  t817 = extract<31:24>(v17922)
  t818 = extract<23:16>(v17922)
  t819 = extract<15:8>(v17922)
  t820 = extract<63:56>(v18351)
  t821 = extract<55:48>(v18351)
  t822 = extract<47:40>(v18351)
  t823 = extract<39:32>(v18351)
  t824 = extract<31:24>(v18351)
  t825 = extract<23:16>(v18351)
  t826 = extract<15:8>(v18351)
  t827 = extract<63:56>(v18391)
  t828 = extract<55:48>(v18391)
  t829 = extract<47:40>(v18391)
  t830 = extract<39:32>(v18391)
  t831 = extract<31:24>(v18391)
  t832 = extract<23:16>(v18391)
  t833 = extract<15:8>(v18391)
  t834 = extract<63:56>(v18426)
  t835 = extract<55:48>(v18426)
  t836 = extract<47:40>(v18426)
  t837 = extract<39:32>(v18426)
  t838 = extract<31:24>(v18426)
  t839 = extract<23:16>(v18426)
  t840 = extract<15:8>(v18426)
  t841 = extract<63:56>(v18457)
  t842 = extract<55:48>(v18457)
  t843 = extract<47:40>(v18457)
  t844 = extract<39:32>(v18457)
  t845 = extract<31:24>(v18457)
  t846 = extract<23:16>(v18457)
  t847 = extract<15:8>(v18457)
  t848 = extract<63:56>(v18695)
  t849 = extract<55:48>(v18695)
  t850 = extract<47:40>(v18695)
  t851 = extract<39:32>(v18695)
  t852 = extract<31:24>(v18695)
  t853 = extract<23:16>(v18695)
  t854 = extract<15:8>(v18695)
  t855 = extract<31:0>(v18735)
  t856 = (v18773 & 0x1fffffff)
  t857 = extract<31:0>((0x10 + v18735))
  t858 = (v18784 & 0x1fffffff)
  t859 = extract<63:56>(v18735)
  t860 = extract<55:48>(v18735)
  t861 = extract<47:40>(v18735)
  t862 = extract<39:32>(v18735)
  t863 = extract<31:24>(v18735)
  t864 = extract<23:16>(v18735)
  t865 = extract<15:8>(v18735)
  t866 = extract<31:0>(v18810)
  t867 = (v18817 & 0x1fffffff)
  t868 = (v18787 - v18776)
  t869 = (extract<31:0>(v18810) + zext<?>(v18830))
  t870 = (v18836 & 0x1fffffff)
  t871 = (v18847 - v18820)
  t872 = (extract<7:0>(v18871) + zext<?>(v18880))
  t873 = zext<?>(v18894)
  t874 = extract<63:56>(v19706)
  t875 = extract<55:48>(v19706)
  t876 = extract<47:40>(v19706)
  t877 = extract<39:32>(v19706)
  t878 = extract<31:24>(v19706)
  t879 = extract<23:16>(v19706)
  t880 = extract<15:8>(v19706)
  t881 = extract<63:56>(v19721)
  t882 = extract<55:48>(v19721)
  t883 = extract<47:40>(v19721)
  t884 = extract<39:32>(v19721)
  t885 = extract<31:24>(v19721)
  t886 = extract<23:16>(v19721)
  t887 = extract<15:8>(v19721)
  t888 = extract<63:56>(v20161)
  t889 = extract<55:48>(v20161)
  t890 = extract<47:40>(v20161)
  t891 = extract<39:32>(v20161)
  t892 = extract<31:24>(v20161)
  t893 = extract<23:16>(v20161)
  t894 = extract<15:8>(v20161)
  t895 = extract<63:56>(v20337)
  t896 = extract<55:48>(v20337)
  t897 = extract<47:40>(v20337)
  t898 = extract<39:32>(v20337)
  t899 = extract<31:24>(v20337)
  t900 = extract<23:16>(v20337)
  t901 = extract<15:8>(v20337)
  t902 = extract<63:56>(v20502)
  t903 = extract<55:48>(v20502)
  t904 = extract<47:40>(v20502)
  t905 = extract<39:32>(v20502)
  t906 = extract<31:24>(v20502)
  t907 = extract<23:16>(v20502)
  t908 = extract<15:8>(v20502)
  t909 = extract<63:56>(v21503)
  t910 = extract<55:48>(v21503)
  t911 = extract<47:40>(v21503)
  t912 = extract<39:32>(v21503)
  t913 = extract<31:24>(v21503)
  t914 = extract<23:16>(v21503)
  t915 = extract<15:8>(v21503)
  t916 = extract<63:56>(v21518)
  t917 = extract<55:48>(v21518)
  t918 = extract<47:40>(v21518)
  t919 = extract<39:32>(v21518)
  t920 = extract<31:24>(v21518)
  t921 = extract<23:16>(v21518)
  t922 = extract<15:8>(v21518)
  t923 = extract<63:56>(v21958)
  t924 = extract<55:48>(v21958)
  t925 = extract<47:40>(v21958)
  t926 = extract<39:32>(v21958)
  t927 = extract<31:24>(v21958)
  t928 = extract<23:16>(v21958)
  t929 = extract<15:8>(v21958)
  t930 = extract<63:56>(v22134)
  t931 = extract<55:48>(v22134)
  t932 = extract<47:40>(v22134)
  t933 = extract<39:32>(v22134)
  t934 = extract<31:24>(v22134)
  t935 = extract<23:16>(v22134)
  t936 = extract<15:8>(v22134)
  t937 = extract<63:56>(v22203)
  t938 = extract<55:48>(v22203)
  t939 = extract<47:40>(v22203)
  t940 = extract<39:32>(v22203)
  t941 = extract<31:24>(v22203)
  t942 = extract<23:16>(v22203)
  t943 = extract<15:8>(v22203)
  t944 = extract<63:56>(v22299)
  t945 = extract<55:48>(v22299)
  t946 = extract<47:40>(v22299)
  t947 = extract<39:32>(v22299)
  t948 = extract<31:24>(v22299)
  t949 = extract<23:16>(v22299)
  t950 = extract<15:8>(v22299)
  t951 = extract<31:0>(v22396)
  t952 = extract<63:56>(v22769)
  t953 = extract<55:48>(v22769)
  t954 = extract<47:40>(v22769)
  t955 = extract<39:32>(v22769)
  t956 = extract<31:24>(v22769)
  t957 = extract<23:16>(v22769)
  t958 = extract<15:8>(v22769)
  t959 = extract<63:56>(v22795)
  t960 = extract<55:48>(v22795)
  t961 = extract<47:40>(v22795)
  t962 = extract<39:32>(v22795)
  t963 = extract<31:24>(v22795)
  t964 = extract<23:16>(v22795)
  t965 = extract<15:8>(v22795)
  t966 = extract<63:56>(v22808)
  t967 = extract<55:48>(v22808)
  t968 = extract<47:40>(v22808)
  t969 = extract<39:32>(v22808)
  t970 = extract<31:24>(v22808)
  t971 = extract<23:16>(v22808)
  t972 = extract<15:8>(v22808)
  t973 = extract<63:56>(v22834)
  t974 = extract<55:48>(v22834)
  t975 = extract<47:40>(v22834)
  t976 = extract<39:32>(v22834)
  t977 = extract<31:24>(v22834)
  t978 = extract<23:16>(v22834)
  t979 = extract<15:8>(v22834)
  t980 = extract<63:56>(v22847)
  t981 = extract<55:48>(v22847)
  t982 = extract<47:40>(v22847)
  t983 = extract<39:32>(v22847)
  t984 = extract<31:24>(v22847)
  t985 = extract<23:16>(v22847)
  t986 = extract<15:8>(v22847)
  t987 = extract<63:56>(v22860)
  t988 = extract<55:48>(v22860)
  t989 = extract<47:40>(v22860)
  t990 = extract<39:32>(v22860)
  t991 = extract<31:24>(v22860)
  t992 = extract<23:16>(v22860)
  t993 = extract<15:8>(v22860)
  t994 = extract<63:56>(v22886)
  t995 = extract<55:48>(v22886)
  t996 = extract<47:40>(v22886)
  t997 = extract<39:32>(v22886)
  t998 = extract<31:24>(v22886)
  t999 = extract<23:16>(v22886)
  t1000 = extract<15:8>(v22886)
  t1001 = extract<63:56>(v22899)
  t1002 = extract<55:48>(v22899)
  t1003 = extract<47:40>(v22899)
  t1004 = extract<39:32>(v22899)
  t1005 = extract<31:24>(v22899)
  t1006 = extract<23:16>(v22899)
  t1007 = extract<15:8>(v22899)
  t1008 = extract<63:56>(v22912)
  t1009 = extract<55:48>(v22912)
  t1010 = extract<47:40>(v22912)
  t1011 = extract<39:32>(v22912)
  t1012 = extract<31:24>(v22912)
  t1013 = extract<23:16>(v22912)
  t1014 = extract<15:8>(v22912)
  t1015 = extract<31:0>(v23819)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b8453: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c67d50: mov rbp, rsp
    rbp = v2770;

    // 0x141c67d5a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c67d65: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c67d6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c67d80: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141c67d8f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141c67dd0: sub rax, rsi
    rax = t1;

    // 0x141c67dd3: sub rax, rcx
    rax = t2;

    // 0x141c67de0: add rdx, rax
    rdx = t3;

    // 0x141c67de7: add rcx, rsi
    rcx = t4;

    // 0x141c67dea: add rcx, rdx
    rcx = v2933;

    // 0x141c67dfa: mov r14, rdi
    r14 = v2857;

    // 0x141c67e0e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141c67e1a: xor rdx, qword ptr [r12 + 0x150]
    rdx = t5;

    // 0x141c67e29: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c67e38: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141c67e47: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141c67e56: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141c67e65: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x141c67e6d: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141c67e7c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141c67ea6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141c67eb5: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141c67ee2: mov rsi, rbx
    rsi = v3150;

    // 0x141c67ee5: xor rsi, rdx
    rsi = v3157;

    // 0x141c67eec: mov rcx, rsi
    rcx = v3168;

    // 0x141c67ef3: mov rax, rsi
    rax = v3168;

    // 0x141c67f07: mov r8, rbx
    r8 = v3150;

    // 0x141c67f0a: xor r8, rdi
    r8 = v3197;

    // 0x141c67f11: mov rcx, r8
    rcx = v3208;

    // 0x141c67f18: mov r9, r8
    r9 = v3208;

    // 0x141c67f4a: mov rdi, rbx
    rdi = v3150;

    // 0x141c67f4d: xor rdi, rsi
    rdi = v3275;

    // 0x141c67f54: mov rcx, rdi
    rcx = v3286;

    // 0x141c67f5b: mov r8, rdi
    r8 = v3286;

    // 0x141c67f6c: mov r9, rax
    r9 = v3244;

    // 0x141c67f90: mov rdi, rbx
    rdi = v3150;

    // 0x141c67f93: xor rdi, rsi
    rdi = v3355;

    // 0x141c67f9a: mov rcx, rdi
    rcx = v3366;

    // 0x141c67fa1: mov r8, rdi
    r8 = v3366;

    // 0x141c67fe4: add r11, rcx
    r11 = t6;

    // 0x141c67ff5: sub rdx, r13
    rdx = t7;

    // 0x141c68026: mov rdi, rbx
    rdi = v3150;

    // 0x141c68029: xor rdi, rsi
    rdi = v3546;

    // 0x141c68030: mov rcx, rdi
    rcx = v3557;

    // 0x141c68037: mov r11, rdi
    r11 = v3557;

    // 0x141c6804b: mov r9, rbx
    r9 = v3150;

    // 0x141c6804e: xor r9, r8
    r9 = v3586;

    // 0x141c68055: mov rcx, r9
    rcx = v3597;

    // 0x141c6805c: mov r10, r9
    r10 = v3597;

    // 0x141c68095: mov r8, rbx
    r8 = v3150;

    // 0x141c68098: xor r8, rsi
    r8 = v3664;

    // 0x141c6809f: mov rcx, r8
    rcx = v3686;

    // 0x141c680a6: mov r9, r8
    r9 = v3686;

    // 0x141c680e8: xor rbx, rdi
    rbx = v3780;

    // 0x141c680ef: mov rcx, rbx
    rcx = v3789;

    // 0x141c680f6: mov r9, rbx
    r9 = v3789;

    // 0x141c6812c: or r14, rax
    r14 = v3544;

    // 0x141c68133: imul rdx, r14
    rdx = v3486;

    // 0x141c6813e: mov rcx, rax
    rcx = v3900;

    // 0x141c68148: sub rcx, r13
    rcx = t8;

    // 0x141c6814b: sub rcx, rdx
    rcx = t9;

    // 0x141c6814e: add rdx, r13
    rdx = t10;

    // 0x141c68155: mov r14, qword ptr [rbp - 0x18]
    r14 = v2857;

    // 0x141c68165: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2844;

    // 0x141c6816c: sub rcx, rax
    rcx = t11;

    // 0x141c6816f: mov rax, r15
    rax = v2899;

    // 0x141c681b8: add rdi, rcx
    rdi = t12;

    // 0x141c681c5: add rdx, rdi
    rdx = t13;

    // 0x141c681d5: add rdi, rcx
    rdi = t14;

    // 0x141c681e2: add rax, rdi
    rax = t15;

    // 0x141c681e5: mov rsi, rax
    rsi = v4090;

    // 0x141c681e8: mov rax, qword ptr [rbp - 0x70]
    rax = v2981;

    // 0x141c6820a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3038;

    // 0x141c68223: mov r11, r8
    r11 = v4144;

    // 0x141c68226: xor r11, r10
    r11 = v4151;

    // 0x141c6822d: mov rcx, r11
    rcx = v4162;

    // 0x141c68234: mov rax, r11
    rax = v4162;

    // 0x141c6825c: mov r10, r8
    r10 = v4144;

    // 0x141c6825f: xor r10, r9
    r10 = v4212;

    // 0x141c68266: mov rcx, r10
    rcx = v4223;

    // 0x141c6826d: mov r11, r10
    r11 = v4223;

    // 0x141c6829c: mov r10, r8
    r10 = v4144;

    // 0x141c682a6: xor r10, r9
    r10 = v4290;

    // 0x141c682ad: mov rcx, r10
    rcx = v4312;

    // 0x141c682b4: mov r11, r10
    r11 = v4312;

    // 0x141c682f1: mov rax, rsi
    rax = v4098;

    // 0x141c68315: mov r9, rsi
    r9 = v4427;

    // 0x141c68318: mov r15, qword ptr [rbp - 0x10]
    r15 = v3079;

    // 0x141c6831c: sub r9, r15
    r9 = t16;

    // 0x141c6831f: sub r15, rsi
    r15 = t17;

    // 0x141c6832c: or rcx, rbx
    rcx = v4283;

    // 0x141c68349: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3978;

    // 0x141c68360: xor r8, rsi
    r8 = v4505;

    // 0x141c68367: mov rcx, r8
    rcx = v4514;

    // 0x141c6836e: mov rbx, r8
    rbx = v4514;

    // 0x141c683a4: imul r9, rcx
    r9 = v4433;

    // 0x141c683a8: mov r8, rcx
    r8 = v4587;

    // 0x141c683af: add r9, r15
    r9 = t18;

    // 0x141c683b2: sub r9, rdi
    r9 = v4611;

    // 0x141c683bc: lea rax, [rdi + r15]
    rax = v4627;

    // 0x141c683c0: mov r13, qword ptr [rbp - 0x98]
    r13 = v2899;

    // 0x141c683e0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2857;

    // 0x141c683e7: mov r9, qword ptr [rbp - 0x28]
    r9 = v4104;

    // 0x141c68408: mov r11, r15
    r11 = v4627;

    // 0x141c6840b: mov rdi, r15
    rdi = v4627;

    // 0x141c68415: mov r15, qword ptr [rbp - 0x70]
    r15 = v2981;

    // 0x141c6841c: mov rdx, r11
    rdx = v4707;

    // 0x141c6842f: imul rsi, r8
    rsi = v4727;

    // 0x141c68439: imul rax, qword ptr [rbp - 0x58]
    rax = v4673;

    // 0x141c68466: mov rdx, r11
    rdx = v4707;

    // 0x141c68476: mov r10, rcx
    r10 = v4789;

    // 0x141c68479: mov r8, rcx
    r8 = v4789;

    // 0x141c6847c: xor r10, r9
    r10 = v4810;

    // 0x141c68483: mov rcx, r10
    rcx = v4823;

    // 0x141c6848a: mov rdi, r10
    rdi = v4823;

    // 0x141c684b2: mov r10, r8
    r10 = v4814;

    // 0x141c684b5: mov r9, r8
    r9 = v4814;

    // 0x141c684b8: xor r9, rdx
    r9 = v4873;

    // 0x141c684bf: mov rcx, r9
    rcx = v4886;

    // 0x141c684c6: mov r8, r9
    r8 = v4886;

    // 0x141c684da: mov r14, r15
    r14 = v4926;

    // 0x141c684e0: mov rbx, r8
    rbx = v4922;

    // 0x141c68508: mov rdi, r10
    rdi = v4875;

    // 0x141c6850b: mov r9, r10
    r9 = v4875;

    // 0x141c68512: xor rdi, rdx
    rdi = v4973;

    // 0x141c68519: mov rcx, rdi
    rcx = v4997;

    // 0x141c68520: mov r10, rdi
    r10 = v4997;

    // 0x141c68534: mov r15, rbx
    r15 = v4943;

    // 0x141c68562: mov rdi, r9
    rdi = v4977;

    // 0x141c68565: xor rdi, rdx
    rdi = v5085;

    // 0x141c6856c: mov rcx, rdi
    rcx = v5096;

    // 0x141c68573: mov r10, rdi
    r10 = v5096;

    // 0x141c685bc: mov r12, rdi
    r12 = v5138;

    // 0x141c685c6: or r12, qword ptr [rbp - 0x10]
    r12 = v5213;

    // 0x141c685ca: imul rsi, r12
    rsi = v4854;

    // 0x141c685ea: mov r15, qword ptr [rbp - 0x18]
    r15 = v2857;

    // 0x141c685f1: mov rdx, r11
    rdx = v4707;

    // 0x141c68601: mov r10, rcx
    r10 = v5256;

    // 0x141c68604: mov r8, rcx
    r8 = v5256;

    // 0x141c6860e: mov rcx, r10
    rcx = v5292;

    // 0x141c68615: mov rbx, r10
    rbx = v5292;

    // 0x141c6863d: mov rdi, r8
    rdi = v5283;

    // 0x141c68647: mov rcx, rdi
    rcx = v5353;

    // 0x141c6864e: mov r9, rdi
    r9 = v5353;

    // 0x141c68662: mov r10, r9
    r10 = v5389;

    // 0x141c6867c: mov rbx, r8
    rbx = v5283;

    // 0x141c6867f: mov r9, r8
    r9 = v5283;

    // 0x141c68690: mov rcx, rbx
    rcx = v5435;

    // 0x141c68697: mov r13, rbx
    r13 = v5435;

    // 0x141c686e1: mov rdi, r9
    rdi = v5415;

    // 0x141c686eb: mov rcx, rdi
    rcx = v5549;

    // 0x141c686f2: mov rbx, rdi
    rbx = v5549;

    // 0x141c68740: or r12, rax
    r12 = v5231;

    // 0x141c68743: imul rsi, r12
    rsi = v5323;

    // 0x141c68754: mov r13, r15
    r13 = v5260;

    // 0x141c6875a: mov rax, r11
    rax = v4707;

    // 0x141c6876d: mov r10, qword ptr [rbp - 0x98]
    r10 = v2899;

    // 0x141c6878d: mov rdi, rax
    rdi = v5730;

    // 0x141c68790: mov r8, rax
    r8 = v5730;

    // 0x141c6879a: mov rcx, rdi
    rcx = v5745;

    // 0x141c687a1: mov rax, rdi
    rax = v5745;

    // 0x141c687a8: shr rax, cl
    rax = v5760;

    // 0x141c687b8: mov rdi, r8
    rdi = v5736;

    // 0x141c687c2: mov rcx, rdi
    rcx = v5792;

    // 0x141c687c9: mov r14, rdi
    r14 = v5792;

    // 0x141c6880c: mov rdx, r8
    rdx = v5736;

    // 0x141c6881d: mov rcx, rdx
    rcx = v5903;

    // 0x141c68824: mov rsi, rdx
    rsi = v5903;

    // 0x141c68864: mov rdx, r8
    rdx = v5736;

    // 0x141c6886e: mov rcx, rdx
    rcx = v6001;

    // 0x141c68875: mov rsi, rdx
    rsi = v6001;

    // 0x141c688b1: or r12, r15
    r12 = v5672;

    // 0x141c688b4: mov rsi, r15
    rsi = v6086;

    // 0x141c688bb: imul r12, r9
    r12 = v5714;

    // 0x141c688da: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x141c688f6: mov r15, qword ptr [rbp - 0x28]
    r15 = v4104;

    // 0x141c6890a: imul r10, qword ptr [rbp - 0x58]
    r10 = v6183;

    // 0x141c68933: mov r9, rsi
    r9 = v6100;

    // 0x141c68936: or r9, qword ptr [rbp - 0x50]
    r9 = v5654;

    // 0x141c68943: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4637;

    // 0x141c6895f: mov rdi, r8
    rdi = v6254;

    // 0x141c6898b: or r12, rax
    r12 = v6274;

    // 0x141c689b2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2981;

    // 0x141c689b9: add rdx, r9
    rdx = v6407;

    // 0x141c689d0: add rax, rdx
    rax = v6440;

    // 0x141c689dc: mov r10, qword ptr [rbp - 0x20]
    r10 = v5213;

    // 0x141c689e0: imul rax, r10
    rax = v6450;

    // 0x141c689e7: sub r11, r9
    r11 = v6480;

    // 0x141c689ea: add rcx, r9
    rcx = v6466;

    // 0x141c689fd: imul r11, qword ptr [rbp - 0x10]
    r11 = v6488;

    // 0x141c68a05: mov r8, rax
    r8 = v6526;

    // 0x141c68a12: mov r13, qword ptr [rbp - 0x18]
    r13 = v2857;

    // 0x141c68a2d: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3012;

    // 0x141c68a64: imul rcx, r10
    rcx = v6587;

    // 0x141c68a7b: mov r12, qword ptr [rbp - 0x98]
    r12 = v2899;

    // 0x141c68a86: add rax, rsi
    rax = v6644;

    // 0x141c68a9a: mov r9, qword ptr [rbp - 0x150]
    r9 = v3150;

    // 0x141c68aa1: mov rdx, r9
    rdx = v6679;

    // 0x141c68aa4: xor rdx, rax
    rdx = v6677;

    // 0x141c68aab: mov rcx, rdx
    rcx = v6690;

    // 0x141c68ab2: mov rbx, rdx
    rbx = v6690;

    // 0x141c68b00: mov rdi, r9
    rdi = v6679;

    // 0x141c68b03: xor rdi, rdx
    rdi = v6790;

    // 0x141c68b0a: mov rcx, rdi
    rcx = v6801;

    // 0x141c68b11: mov r9, rdi
    r9 = v6801;

    // 0x141c68b1b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3517;

    // 0x141c68b37: sub r9, rsi
    r9 = v6861;

    // 0x141c68b51: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5736;

    // 0x141c68b5f: mov rcx, rdi
    rcx = v6901;

    // 0x141c68b66: mov r9, rdi
    r9 = v6901;

    // 0x141c68b6d: shr r9, cl
    r9 = v6916;

    // 0x141c68b75: add rdx, rsi
    rdx = v6868;

    // 0x141c68b9d: sub rax, rdx
    rax = v6991;

    // 0x141c68ba4: mov rcx, r9
    rcx = v6953;

    // 0x141c68ba7: sub rcx, rdx
    rcx = v7005;

    // 0x141c68baa: sub rcx, rax
    rcx = v7007;

    // 0x141c68bc4: mov r11, qword ptr [rbp - 0x148]
    r11 = v5283;

    // 0x141c68bcb: mov rdi, r11
    rdi = v7035;

    // 0x141c68bd5: mov rcx, rdi
    rcx = v7046;

    // 0x141c68bdc: mov r8, rdi
    r8 = v7046;

    // 0x141c68bfb: mov r14, qword ptr [rbp - 0x68]
    r14 = v6086;

    // 0x141c68c0a: mov rdi, r8
    rdi = v7086;

    // 0x141c68c0d: sub rdi, rdx
    rdi = v7128;

    // 0x141c68c10: sub rdi, rax
    rdi = v7130;

    // 0x141c68c13: sub rdi, r9
    rdi = v7138;

    // 0x141c68c20: mov r10, qword ptr [rbp - 0x38]
    r10 = v4875;

    // 0x141c68c24: xor r10, r8
    r10 = v7154;

    // 0x141c68c2b: mov rcx, r10
    rcx = v7165;

    // 0x141c68c32: mov rbx, r10
    rbx = v7165;

    // 0x141c68c5e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5654;

    // 0x141c68c69: mov r15, rcx
    r15 = v7235;

    // 0x141c68c70: mov rdi, rbx
    rdi = v7215;

    // 0x141c68c73: sub rdi, rdx
    rdi = v7259;

    // 0x141c68c76: sub rdi, rax
    rdi = v7261;

    // 0x141c68c79: sub rdi, r9
    rdi = v7269;

    // 0x141c68c7c: sub rdi, rsi
    rdi = v7277;

    // 0x141c68c89: mov r10, qword ptr [rbp - 0x188]
    r10 = v4144;

    // 0x141c68c90: xor r10, r8
    r10 = v7293;

    // 0x141c68c97: mov rcx, r10
    rcx = v7304;

    // 0x141c68c9e: mov rbx, r10
    rbx = v7304;

    // 0x141c68cc7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5213;

    // 0x141c68cd2: mov r10, rdi
    r10 = v7374;

    // 0x141c68cd9: mov rdi, rbx
    rdi = v7354;

    // 0x141c68cdc: sub rdi, rdx
    rdi = v7398;

    // 0x141c68cdf: sub rdi, rax
    rdi = v7400;

    // 0x141c68ce2: sub rdi, r9
    rdi = v7408;

    // 0x141c68ce5: sub rdi, rsi
    rdi = v7416;

    // 0x141c68ce8: sub rdi, rcx
    rdi = v7424;

    // 0x141c68cf8: add rdx, qword ptr [rbp - 0x1a8]
    rdx = v2792;

    // 0x141c68cff: add rdx, rax
    rdx = v7450;

    // 0x141c68d02: add rdx, r9
    rdx = v7458;

    // 0x141c68d05: add rdx, rsi
    rdx = v7466;

    // 0x141c68d08: add rdx, rcx
    rdx = v7474;

    // 0x141c68d18: mov rax, qword ptr [rbp - 0x10]
    rax = v4587;

    // 0x141c68d23: mov rdi, rax
    rdi = v7502;

    // 0x141c68d2a: add rcx, r8
    rcx = v7492;

    // 0x141c68d34: mov rax, qword ptr [rbp - 0x180]
    rax = v3064;

    // 0x141c68d3b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2805;

    // 0x141c68d3f: sub rax, rdx
    rax = t19;

    // 0x141c68d42: imul rax, qword ptr [rbp - 0x58]
    rax = v7549;

    // 0x141c68d55: mov rcx, rdx
    rcx = v7547;

    // 0x141c68d58: sub rsi, rdx
    rsi = t20;

    // 0x141c68d5b: sub rsi, rax
    rsi = t21;

    // 0x141c68d63: add rsi, rax
    rsi = v7557;

    // 0x141c68d66: add rcx, rsi
    rcx = t22;

    // 0x141c68d69: or r14, r15
    r14 = v7246;

    // 0x141c68d70: mov rdx, r14
    rdx = v7625;

    // 0x141c68d73: or rdx, r10
    rdx = v7385;

    // 0x141c68d7d: mov rax, rdx
    rax = v7645;

    // 0x141c68d80: or rax, rdi
    rax = v7513;

    // 0x141c68d87: neg rsi
    rsi = t23;

    // 0x141c68d8e: add rsi, rcx
    rsi = v7617;

    // 0x141c68da0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3135;

    // 0x141c68dac: mov rcx, rsi
    rcx = v7727;

    // 0x141c68db7: sub rdx, rsi
    rdx = v7748;

    // 0x141c68dba: mov rdi, rsi
    rdi = v7727;

    // 0x141c68de5: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3446;

    // 0x141c68dec: lea rcx, [r14 + rdi]
    rcx = v7842;

    // 0x141c68df0: imul r11, rcx
    r11 = v7844;

    // 0x141c68df4: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3426;

    // 0x141c68dfe: mov r10, qword ptr [rbp - 0x78]
    r10 = v2818;

    // 0x141c68e02: sub r10, r12
    r10 = t24;

    // 0x141c68e0f: add r10, rcx
    r10 = t25;

    // 0x141c68e1c: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4637;

    // 0x141c68e23: mov rdi, rbx
    rdi = v7882;

    // 0x141c68e26: xor rdi, rsi
    rdi = v7880;

    // 0x141c68e2d: mov rcx, rdi
    rcx = v7893;

    // 0x141c68e34: mov rdx, rdi
    rdx = v7893;

    // 0x141c68e4b: mov r9, rbx
    r9 = v7882;

    // 0x141c68e4e: xor r9, r8
    r9 = v7929;

    // 0x141c68e55: mov rcx, r9
    rcx = v7940;

    // 0x141c68e5c: mov rdi, r9
    rdi = v7940;

    // 0x141c68e7e: mov r8, rbx
    r8 = v7882;

    // 0x141c68e81: xor r8, rsi
    r8 = v7991;

    // 0x141c68e88: mov rcx, r8
    rcx = v8002;

    // 0x141c68e8f: mov r9, r8
    r9 = v8002;

    // 0x141c68eca: mov r8, rbx
    r8 = v7882;

    // 0x141c68ecd: xor r8, rdi
    r8 = v8074;

    // 0x141c68ed4: mov rcx, r8
    rcx = v8085;

    // 0x141c68edb: mov r9, r8
    r9 = v8085;

    // 0x141c68efc: mov r15, qword ptr [rbp - 0x30]
    r15 = v6832;

    // 0x141c68f00: mov rax, r15
    rax = v8141;

    // 0x141c68f0d: mov r8, rbx
    r8 = v7882;

    // 0x141c68f10: mov rdx, rbx
    rdx = v7882;

    // 0x141c68f28: sub rdi, rbx
    rdi = v8179;

    // 0x141c68f2e: mov rsi, rbx
    rsi = v7882;

    // 0x141c68f4a: mov rdx, rbx
    rdx = v7882;

    // 0x141c68f65: mov rsi, r14
    rsi = v7842;

    // 0x141c68f68: lea rdx, [r14 + r8]
    rdx = v7842;

    // 0x141c68f6c: imul rcx, rdx
    rcx = v8316;

    // 0x141c68f73: mov rdx, rcx
    rdx = v8322;

    // 0x141c68f76: sub rdx, rax
    rdx = v8330;

    // 0x141c68f79: mov r8, qword ptr [rbp - 0x48]
    r8 = v3860;

    // 0x141c68f81: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4875;

    // 0x141c68f85: add rsi, rbx
    rsi = v8314;

    // 0x141c68f88: sub rsi, rax
    rsi = v8348;

    // 0x141c68f8e: sub rsi, rdx
    rsi = v8364;

    // 0x141c68f91: sub r10, rax
    r10 = v7872;

    // 0x141c68f94: sub r10, rdx
    r10 = v8380;

    // 0x141c68fa4: add rax, rdi
    rax = v8398;

    // 0x141c68fa7: add rax, rdx
    rax = v8342;

    // 0x141c68faa: mov r13, qword ptr [rbp - 0x28]
    r13 = v6973;

    // 0x141c68fb2: sub r10, rsi
    r10 = v8388;

    // 0x141c68fb5: add rax, rsi
    rax = v8424;

    // 0x141c68fbd: add rax, r10
    rax = v8444;

    // 0x141c68fc7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2831;

    // 0x141c68fcb: sub rdx, rbx
    rdx = v8467;

    // 0x141c68fce: mov r10, rbx
    r10 = v8346;

    // 0x141c68fd1: mov rax, r13
    rax = v8422;

    // 0x141c68fd4: or rax, qword ptr [rbp - 0x10]
    rax = v7502;

    // 0x141c68fd8: or rax, qword ptr [rbp - 0x20]
    rax = v7374;

    // 0x141c68fdc: or rax, qword ptr [rbp - 0x40]
    rax = v7625;

    // 0x141c68fe0: mov r9, rax
    r9 = v8495;

    // 0x141c68fe6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3838;

    // 0x141c68ffe: or rax, r9
    rax = v8502;

    // 0x141c69001: mov rbx, r9
    rbx = v8502;

    // 0x141c6901d: mov r9, qword ptr [rbp - 0x18]
    r9 = v2857;

    // 0x141c69038: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3465;

    // 0x141c6903f: sub rdx, rax
    rdx = v8599;

    // 0x141c69042: sub rdx, r11
    rdx = t26;

    // 0x141c69045: sub rcx, rax
    rcx = v8322;

    // 0x141c69048: add rax, rdi
    rax = v8398;

    // 0x141c6904f: sub rdx, rcx
    rdx = v8609;

    // 0x141c69052: add rax, rcx
    rax = v8633;

    // 0x141c69059: add rax, rdx
    rax = v8653;

    // 0x141c69070: mov r11, rax
    r11 = v8678;

    // 0x141c6907a: mov rax, qword ptr [rbp - 0x100]
    rax = v2844;

    // 0x141c69081: mov rbx, rax
    rbx = v8698;

    // 0x141c69084: sub rbx, r10
    rbx = v8700;

    // 0x141c69087: or r14, r15
    r14 = v8520;

    // 0x141c6908a: imul r14, rbx
    r14 = v8702;

    // 0x141c6908e: mov rdx, r10
    rdx = v8477;

    // 0x141c69091: sub rdx, rax
    rdx = t27;

    // 0x141c6909f: mov rdi, rbx
    rdi = v8702;

    // 0x141c690a5: add rdi, rdx
    rdi = v8731;

    // 0x141c690ac: lea r15, [r14 + r10]
    r15 = v8717;

    // 0x141c690b0: mov r12, r10
    r12 = v8477;

    // 0x141c690b3: add r15, rdi
    r15 = v8768;

    // 0x141c690c0: mov r8, qword ptr [rbp - 0x88]
    r8 = v5736;

    // 0x141c690c7: mov rsi, r8
    rsi = v8782;

    // 0x141c690d1: mov rcx, rsi
    rcx = v8793;

    // 0x141c690d8: mov rdx, rsi
    rdx = v8793;

    // 0x141c690df: shr rdx, cl
    rdx = v8808;

    // 0x141c690e2: add rdi, r14
    rdi = v8717;

    // 0x141c690f6: mov rcx, r8
    rcx = v8839;

    // 0x141c690fd: mov r14, r8
    r14 = v8839;

    // 0x141c69118: mov r10, qword ptr [rbp - 0x70]
    r10 = v2981;

    // 0x141c6911c: sub r10, rdi
    r10 = t28;

    // 0x141c6911f: add r10, r11
    r10 = t29;

    // 0x141c69122: sub r10, r12
    r10 = v8907;

    // 0x141c6912f: add r10, rax
    r10 = t30;

    // 0x141c69151: lea r8, [rdi + r12]
    r8 = v8822;

    // 0x141c69155: sub r13, r8
    r13 = t31;

    // 0x141c69158: sub r13, r10
    r13 = v8954;

    // 0x141c69165: mov r11, qword ptr [rbp - 0x148]
    r11 = v5283;

    // 0x141c6916c: mov rdx, r11
    rdx = v8972;

    // 0x141c69176: mov rcx, rdx
    rcx = v8983;

    // 0x141c6917d: mov rax, rdx
    rax = v8983;

    // 0x141c69191: add rsi, r13
    rsi = t32;

    // 0x141c6919e: mov r13, r11
    r13 = v8972;

    // 0x141c691a8: mov rcx, r13
    rcx = v9033;

    // 0x141c691af: mov r11, r13
    r11 = v9033;

    // 0x141c691b6: shr r11, cl
    r11 = v9048;

    // 0x141c691e5: sub rax, r8
    rax = t33;

    // 0x141c691ed: sub rax, r10
    rax = v9106;

    // 0x141c691f0: sub rax, rsi
    rax = v9118;

    // 0x141c691fd: add rcx, rax
    rcx = t34;

    // 0x141c69200: sub rbx, rdi
    rbx = t35;

    // 0x141c69203: add r15, r10
    r15 = v8772;

    // 0x141c69206: sub rbx, r10
    rbx = v9144;

    // 0x141c69209: add r15, rsi
    r15 = v9152;

    // 0x141c6920c: sub rbx, rsi
    rbx = v9160;

    // 0x141c69214: add r15, rcx
    r15 = v9168;

    // 0x141c69217: sub rbx, rcx
    rbx = v9176;

    // 0x141c6921a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7374;

    // 0x141c6921e: mov rax, rdx
    rax = v9204;

    // 0x141c69221: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7502;

    // 0x141c69225: or rax, rsi
    rax = v9208;

    // 0x141c69230: add rbx, r15
    rbx = v9188;

    // 0x141c69233: mov rax, qword ptr [rbp - 0x228]
    rax = v2994;

    // 0x141c6923a: mov rcx, qword ptr [rbp - 0x220]
    rcx = v3025;

    // 0x141c69241: sub rcx, rax
    rcx = t36;

    // 0x141c69244: mov dil, byte ptr [rbp - 2]
    rdi = t37;

    // 0x141c69248: or dil, byte ptr [rbp - 1]
    rdi = t38;

    // 0x141c6925a: or rdi, rsi
    rdi = v9274;

    // 0x141c6925d: or rdi, rdx
    rdi = v9281;

    // 0x141c69260: or rdi, qword ptr [rbp - 0x40]
    rdi = v9288;

    // 0x141c69264: imul rdi, rcx
    rdi = v9244;

    // 0x141c69268: add rdi, rax
    rdi = t39;

    // 0x141c6926b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3038;

    // 0x141c69272: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3135;

    // 0x141c69279: sub rsi, rdx
    rsi = v9314;

    // 0x141c6927c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6832;

    // 0x141c69284: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4637;

    // 0x141c6928b: mov rax, r10
    rax = v9332;

    // 0x141c6928e: sub rax, rdx
    rax = v9334;

    // 0x141c69291: sub rax, rcx
    rax = v9336;

    // 0x141c69299: add rdx, rcx
    rdx = v9328;

    // 0x141c6929c: sub rsi, rcx
    rsi = v9318;

    // 0x141c6929f: add rdx, rax
    rdx = v9352;

    // 0x141c692a2: sub rsi, rax
    rsi = v9364;

    // 0x141c692ad: add rsi, rdx
    rsi = v9372;

    // 0x141c692c4: mov r8, qword ptr [rbp - 0x150]
    r8 = v3150;

    // 0x141c692cf: mov r15, qword ptr [rbp - 0x58]
    r15 = v3878;

    // 0x141c692e9: add rsi, rax
    rsi = v9422;

    // 0x141c692f0: mov rax, qword ptr [rbp - 0x38]
    rax = v4875;

    // 0x141c6930c: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v6283;

    // 0x141c6931d: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v6658;

    // 0x141c69324: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v6748;

    // 0x141c69336: or rax, rcx
    rax = v9475;

    // 0x141c6933f: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v6360;

    // 0x141c69365: add r15, r8
    r15 = v9448;

    // 0x141c6936f: add rax, r15
    rax = v9558;

    // 0x141c69372: add rax, rdx
    rax = v9588;

    // 0x141c69375: mov r8, qword ptr [rbp - 0x28]
    r8 = v6973;

    // 0x141c6937d: add r10, r15
    r10 = v9571;

    // 0x141c69380: sub r10, rax
    r10 = v9610;

    // 0x141c6938b: add r15, qword ptr [rbp - 0x230]
    r15 = v3051;

    // 0x141c69392: add rsi, rax
    rsi = v9606;

    // 0x141c69395: sub r15, rax
    r15 = v9630;

    // 0x141c69398: add rsi, r10
    rsi = v9626;

    // 0x141c6939b: sub r15, r10
    r15 = v9646;

    // 0x141c693a3: add r15, rsi
    r15 = v9654;

    // 0x141c693a6: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3064;

    // 0x141c693ad: mov r12, qword ptr [rbp - 0x38]
    r12 = v4875;

    // 0x141c693b1: sub rsi, r12
    rsi = v9682;

    // 0x141c693b4: mov rax, qword ptr [rbp - 0x208]
    rax = v5605;

    // 0x141c693c5: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v6057;

    // 0x141c693d8: mov r9, qword ptr [rbp - 0x88]
    r9 = v9261;

    // 0x141c693e9: mov rax, qword ptr [rbp - 0x170]
    rax = v2673;

    // 0x141c693f0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7526;

    // 0x141c693fa: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v7695;

    // 0x141c69405: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8448;

    // 0x141c69410: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9452;

    // 0x141c69418: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8657;

    // 0x141c6943f: mov r9, qword ptr [rbp - 0x18]
    r9 = v9210;

    // 0x141c69443: or rax, r9
    rax = v9841;

    // 0x141c69446: imul rax, rsi
    rax = v9686;

    // 0x141c6944a: mov rbx, rax
    rbx = v9857;

    // 0x141c6944d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x141c69451: mov rdi, qword ptr [rbp - 0x238]
    rdi = v3066;

    // 0x141c69458: sub rsi, rdi
    rsi = t40;

    // 0x141c6945b: imul rsi, qword ptr [rbp - 0x58]
    rsi = v9867;

    // 0x141c69460: add rdi, rsi
    rdi = t41;

    // 0x141c69463: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v6549;

    // 0x141c6946a: sub rcx, rdi
    rcx = t42;

    // 0x141c69477: add rax, rcx
    rax = t43;

    // 0x141c6948b: mov r14, r8
    r14 = v9604;

    // 0x141c6949c: add rdi, rax
    rdi = v9879;

    // 0x141c6949f: sub rcx, rdi
    rcx = t44;

    // 0x141c694ac: add r10, rcx
    r10 = t45;

    // 0x141c694c5: sub rcx, rdi
    rcx = t46;

    // 0x141c694c8: sub rcx, r10
    rcx = v9971;

    // 0x141c694d5: add rdx, rcx
    rdx = t47;

    // 0x141c694d8: add rax, rsi
    rax = v9875;

    // 0x141c694db: add rax, r10
    rax = v9997;

    // 0x141c694de: add r10, rdi
    r10 = v9928;

    // 0x141c694e6: add rax, rdx
    rax = v10005;

    // 0x141c694e9: add r10, rdx
    r10 = v10013;

    // 0x141c694ec: neg rax
    rax = t48;

    // 0x141c694f3: add r10, rax
    r10 = v10033;

    // 0x141c694f6: add rbx, r12
    rbx = v9861;

    // 0x141c694fd: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3105;

    // 0x141c69504: mov r13, rcx
    r13 = v10080;

    // 0x141c6950a: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3092;

    // 0x141c69517: sbb r12, rax
    r12 = v10094;

    // 0x141c6951a: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4004;

    // 0x141c69521: sub rdx, rcx
    rdx = v10104;

    // 0x141c69524: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4025;

    // 0x141c6952b: sbb rcx, rax
    rcx = v10114;

    // 0x141c6952e: mov r8, qword ptr [rbp - 0x98]
    r8 = v2899;

    // 0x141c69546: mov rax, qword ptr [rbp - 0x200]
    rax = v5977;

    // 0x141c6955c: mov rsi, r8
    rsi = v10124;

    // 0x141c69566: mov rdi, rax
    rdi = v10178;

    // 0x141c69570: mov r14, rdx
    r14 = v10188;

    // 0x141c69573: mov rax, rcx
    rax = v10116;

    // 0x141c6957a: or r14, rax
    r14 = v10207;

    // 0x141c69595: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4875;

    // 0x141c69599: mov rsi, rdi
    rsi = v10240;

    // 0x141c6959c: xor rsi, r11
    rsi = v10238;

    // 0x141c695a3: mov rcx, rsi
    rcx = v10251;

    // 0x141c695aa: mov rdx, rsi
    rdx = v10251;

    // 0x141c695b4: mov r8, qword ptr [rbp - 0x218]
    r8 = v5169;

    // 0x141c695cc: xor rdi, rax
    rdi = v10289;

    // 0x141c695d3: mov rcx, rdi
    rcx = v10298;

    // 0x141c695da: mov rbx, rdi
    rbx = v10298;

    // 0x141c6960c: mov rax, rcx
    rax = v10358;

    // 0x141c69615: mov rdi, r8
    rdi = v10374;

    // 0x141c6963a: sub r13, qword ptr [rbp - 0x30]
    r13 = v10084;

    // 0x141c6963e: sbb r12, r14
    r12 = v10096;

    // 0x141c69645: add rax, r13
    rax = v10369;

    // 0x141c69648: adc rbx, r12
    rbx = v10403;

    // 0x141c6964b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9392;

    // 0x141c69652: mov r8, qword ptr [rbp - 0x170]
    r8 = v2673;

    // 0x141c6968c: mov rax, qword ptr [rbp - 0x188]
    rax = v4144;

    // 0x141c69693: mov rbx, rax
    rbx = v10499;

    // 0x141c69696: xor rbx, rdi
    rbx = v10497;

    // 0x141c6969d: mov rcx, rbx
    rcx = v10510;

    // 0x141c696a4: mov rdx, rbx
    rdx = v10510;

    // 0x141c696bb: xor rax, rbx
    rax = v10546;

    // 0x141c696c2: mov rcx, rax
    rcx = v10555;

    // 0x141c696c9: mov r12, rax
    r12 = v10555;

    // 0x141c69709: add rax, r13
    rax = v10625;

    // 0x141c6970c: adc rcx, qword ptr [rbp - 0x38]
    rcx = v10638;

    // 0x141c69710: sub rax, r9
    rax = v10646;

    // 0x141c69713: sbb rcx, r14
    rcx = v10654;

    // 0x141c69730: mov r11, qword ptr [rbp - 0x10]
    r11 = v7502;

    // 0x141c6973c: add r9, qword ptr [rbp - 0x198]
    r9 = v3105;

    // 0x141c6974a: mov r12, r8
    r12 = v10456;

    // 0x141c69754: add r9, qword ptr [rbp - 0x30]
    r9 = v10187;

    // 0x141c6975c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10061;

    // 0x141c69767: add r9, rdx
    r9 = v10704;

    // 0x141c69782: mov rax, qword ptr [rbp - 0x100]
    rax = v2844;

    // 0x141c69789: mov rdx, qword ptr [rbp - 0x240]
    rdx = v3118;

    // 0x141c69790: sub rax, rdx
    rax = t49;

    // 0x141c69793: add rax, qword ptr [rbp - 0xf0]
    rax = v10819;

    // 0x141c6979a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2981;

    // 0x141c6979e: sub rcx, rdx
    rcx = t50;

    // 0x141c697a1: add rcx, qword ptr [rbp - 0xe8]
    rcx = t51;

    // 0x141c697a8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3878;

    // 0x141c697ac: imul rax, rdi
    rax = v10827;

    // 0x141c697b0: sub rcx, rax
    rcx = t52;

    // 0x141c697bd: add rcx, rsi
    rcx = t53;

    // 0x141c697c0: mov r10, qword ptr [rbp - 0x28]
    r10 = v6973;

    // 0x141c697c8: add rcx, rax
    rcx = v10855;

    // 0x141c697cb: add rdx, rcx
    rdx = t54;

    // 0x141c697ce: neg rcx
    rcx = t55;

    // 0x141c697d6: add rcx, rdx
    rcx = v10891;

    // 0x141c697e0: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6730;

    // 0x141c697e7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6953;

    // 0x141c69803: lea rdx, [r8 + rax]
    rdx = v10930;

    // 0x141c69807: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7086;

    // 0x141c69823: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7215;

    // 0x141c6982d: sub rsi, rcx
    rsi = v10984;

    // 0x141c69830: mov r9, rsi
    r9 = v10992;

    // 0x141c69845: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7354;

    // 0x141c6984f: sub r9, rcx
    r9 = v11018;

    // 0x141c69852: sub r9, rsi
    r9 = v11026;

    // 0x141c6986d: add r8, rax
    r8 = v11056;

    // 0x141c69870: add r8, rcx
    r8 = v11064;

    // 0x141c69873: add r8, rsi
    r8 = v11072;

    // 0x141c69883: add rax, rdx
    rax = v11090;

    // 0x141c69898: imul rax, rdi
    rax = v11117;

    // 0x141c698a6: imul rcx, rdi
    rcx = v11123;

    // 0x141c698bb: sub rcx, rdx
    rcx = v11125;

    // 0x141c698d0: sub rcx, rsi
    rcx = v11143;

    // 0x141c698ec: add rax, rdx
    rax = v11187;

    // 0x141c698ef: add rax, rsi
    rax = v11195;

    // 0x141c698f2: add rax, rdi
    rax = v11203;

    // 0x141c69910: pop rbp
    rbp = v2057;

    // 0x1404351dc: mov rsp, r12
    rsp = v10724;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9754;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9767;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9780;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9793;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9232;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9306;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10454;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9674;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10753;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10053;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10911;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027bf40: mov rax, rcx
    rax = v11263;

    // 0x14038d0ae: pop rax
    rax = v11341;

    // 0x14038d0c9: pop rax
    rax = v11583;

    // 0x14038d18b: pop rbx
    rbx = v11313;

    // 0x14038d18c: pop rax
    rax = v11630;

    // 0x1414e9d23: mov rax, qword ptr [r12]
    rax = v11979;

    // 0x1418023e8: mov rbp, rsp
    rbp = v12072;

    // 0x1418023f2: mov r8, qword ptr [r12 + 0x50]
    r8 = v11275;

    // 0x1418023fb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v11617;

    // 0x141802407: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v11297;

    // 0x141802416: mov rdi, qword ptr [r12 + 0x100]
    rdi = v11299;

    // 0x141802428: mov rcx, rdi
    rcx = v12133;

    // 0x14180242b: and rcx, rax
    rcx = t56;

    // 0x14180242e: lea rdx, [rdi + r8]
    rdx = v12133;

    // 0x141802432: and rdx, rax
    rdx = t57;

    // 0x141802435: mov rax, r8
    rax = v12094;

    // 0x14180243c: shr rdi, 0x26
    rdi = t58;

    // 0x141802443: adc edi, eax
    rdi = t59;

    // 0x141802445: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12033;

    // 0x14180244d: shl rdi, 0x26
    rdi = t60;

    // 0x141802451: or rdi, rdx
    rdi = t61;

    // 0x141802477: mov r8, rdx
    r8 = v12235;

    // 0x141802492: mov rcx, r9
    rcx = v12107;

    // 0x1418024ba: mov rsi, r13
    rsi = v12300;

    // 0x1418024bd: xor rsi, rax
    rsi = v12302;

    // 0x1418024c4: mov rcx, rsi
    rcx = v12313;

    // 0x1418024cb: mov r9, rsi
    r9 = v12313;

    // 0x1418024df: mov r11, r13
    r11 = v12300;

    // 0x1418024e2: xor r11, r10
    r11 = v12342;

    // 0x1418024e9: mov rcx, r11
    rcx = v12353;

    // 0x1418024f0: mov r14, r11
    r14 = v12353;

    // 0x14180250f: sub r10, rdi
    r10 = t62;

    // 0x141802524: mov r8, r14
    r8 = v12400;

    // 0x14180254a: mov r14, r13
    r14 = v12300;

    // 0x141802551: xor r14, rsi
    r14 = v12473;

    // 0x141802558: mov rcx, r14
    rcx = v12495;

    // 0x14180255f: mov r9, r14
    r9 = v12495;

    // 0x141802569: mov rcx, qword ptr [r12]
    rcx = v12012;

    // 0x141802574: mov rcx, qword ptr [r12 + 8]
    rcx = v11263;

    // 0x14180257d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v11269;

    // 0x141802589: mov rcx, qword ptr [r12 + 0x48]
    rcx = v11273;

    // 0x141802592: mov rcx, qword ptr [r12 + 0x88]
    rcx = v11283;

    // 0x1418025a1: mov r15, qword ptr [r12 + 0xc0]
    r15 = v11692;

    // 0x1418025b0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v11293;

    // 0x1418025bf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v11708;

    // 0x1418025cb: mov rcx, qword ptr [r12 + 0x120]
    rcx = v11305;

    // 0x1418025da: mov rcx, qword ptr [r12 + 0x128]
    rcx = v11307;

    // 0x1418025e9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v11705;

    // 0x1418025f8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v11315;

    // 0x141802607: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11319;

    // 0x141802656: xor r13, rax
    r13 = v12771;

    // 0x14180265d: mov rcx, r13
    rcx = v12780;

    // 0x141802664: mov r10, r13
    r10 = v12780;

    // 0x1418026b2: sub rax, rdx
    rax = v12892;

    // 0x1418026c9: add rdx, rax
    rdx = v12918;

    // 0x1418026cc: mov r8, qword ptr [rbp - 8]
    r8 = v12235;

    // 0x1418026e7: mov rdi, rsi
    rdi = v12951;

    // 0x1418026f1: mov rax, r10
    rax = v12955;

    // 0x1418026f7: add rdx, rcx
    rdx = v12920;

    // 0x1418026fa: sub rax, rcx
    rax = v12959;

    // 0x14180273b: add rsi, r9
    rsi = v13029;

    // 0x141802757: mov rdx, r10
    rdx = v12955;

    // 0x14180275a: mov r8, qword ptr [rbp - 0x50]
    r8 = v12107;

    // 0x141802761: mov rcx, rdx
    rcx = v13088;

    // 0x14180277e: imul rsi, r9
    rsi = v13108;

    // 0x141802792: mov rax, qword ptr [rcx + rax]
    rax = v7215;

    // 0x1418027aa: mov rcx, rdx
    rcx = v13088;

    // 0x1418027bd: imul rsi, r9
    rsi = v13183;

    // 0x1418027d1: mov rax, qword ptr [rcx + rax]
    rax = v7215;

    // 0x1418027e9: mov rcx, rdx
    rcx = v13088;

    // 0x1418027fc: imul rsi, r9
    rsi = v13247;

    // 0x141802810: mov rax, qword ptr [rcx + rax]
    rax = v7215;

    // 0x141802828: mov rcx, rdx
    rcx = v13088;

    // 0x14180283b: imul rsi, r9
    rsi = v13311;

    // 0x14180284f: mov rax, qword ptr [rcx + rax]
    rax = v7215;

    // 0x141802867: mov rcx, rdx
    rcx = v13088;

    // 0x14180287a: imul rsi, r9
    rsi = v13375;

    // 0x14180288e: mov rax, qword ptr [rcx + rax]
    rax = v7215;

    // 0x1418028a6: mov rcx, rdx
    rcx = v13088;

    // 0x1418028b9: imul rsi, r9
    rsi = v13439;

    // 0x1418028fb: add rax, r10
    rax = v13513;

    // 0x141802908: mov rdi, qword ptr [rcx + rax]
    rdi = v7215;

    // 0x141802916: imul r11, qword ptr [rbp - 0x18]
    r11 = t63;

    // 0x141802925: mov rax, r11
    rax = v13539;

    // 0x141802928: and rax, rcx
    rax = t64;

    // 0x14180292b: lea rsi, [rdi + r11]
    rsi = t65;

    // 0x14180292f: and rsi, rcx
    rsi = t66;

    // 0x141802932: mov r14, rdi
    r14 = v13535;

    // 0x141802940: mov r10, r11
    r10 = v13539;

    // 0x141802943: mov r13, r11
    r13 = v13539;

    // 0x141802946: shr r10, 0x2a
    r10 = t67;

    // 0x14180294a: add r14d, r10d
    r14 = t68;

    // 0x14180295a: seta r12b
    r12 = t69;

    // 0x14180295e: add r11, rdi
    r11 = t70;

    // 0x141802961: add r11, 0x14
    r11 = t71;

    // 0x141802965: and r11, rcx
    r11 = t72;

    // 0x14180296c: adc r12d, r14d
    r12 = t73;

    // 0x14180296f: shl r12, 0x2a
    r12 = t74;

    // 0x14180297a: sub r11, rcx
    r11 = t75;

    // 0x14180297d: add r11, r12
    r11 = t76;

    // 0x14180299d: imul r14, r9
    r14 = v13715;

    // 0x1418029c1: mov rdi, r8
    rdi = v13086;

    // 0x1418029ce: add rsi, r9
    rsi = v13772;

    // 0x1418029d5: mov r12, r15
    r12 = v13468;

    // 0x1418029dc: mov r14, rcx
    r14 = v13678;

    // 0x1418029ed: mov r8, qword ptr [r9 + rsi]
    r8 = v7215;

    // 0x1418029f8: mov rsi, r8
    rsi = v13815;

    // 0x1418029ff: add esi, r10d
    rsi = t77;

    // 0x141802a02: lea r9, [r8 + r13]
    r9 = t78;

    // 0x141802a10: and r9, rcx
    r9 = t79;

    // 0x141802a19: seta r11b
    r11 = t80;

    // 0x141802a1d: lea r10, [r8 + r13]
    r10 = t78;

    // 0x141802a21: add r10, 0x14
    r10 = t81;

    // 0x141802a25: mov r15, r13
    r15 = v13585;

    // 0x141802a28: and r10, rcx
    r10 = t82;

    // 0x141802a2f: adc r11d, esi
    r11 = t83;

    // 0x141802a32: shl r11, 0x2a
    r11 = t84;

    // 0x141802a36: sub r10, r14
    r10 = t85;

    // 0x141802a39: mov r13, r14
    r13 = v13809;

    // 0x141802a3c: add r10, r11
    r10 = t86;

    // 0x141802a49: imul r8, qword ptr [rbp - 0x78]
    r8 = t87;

    // 0x141802a57: and sil, r8b
    rsi = t88;

    // 0x141802a5a: lea eax, [rdx + r8]
    rax = t89;

    // 0x141802a5e: mov r9d, eax
    r9 = t89;

    // 0x141802a61: lea r11d, [rsi + rsi]
    r11 = t90;

    // 0x141802a65: sub al, r11b
    rax = t91;

    // 0x141802a6c: mov r14d, r8d
    r14 = t92;

    // 0x141802a6f: and r14b, 0x1f
    r14 = t93;

    // 0x141802a73: and r9b, 0x1f
    r9 = t94;

    // 0x141802a7a: mov r11d, r8d
    r11 = t95;

    // 0x141802a7d: shr r11b, 5
    r11 = t96;

    // 0x141802a81: shr sil, 4
    rsi = t97;

    // 0x141802a88: adc r11b, dl
    r11 = t98;

    // 0x141802a8b: and al, 0x1f
    rax = t99;

    // 0x141802a90: sbb r11b, sil
    r11 = t100;

    // 0x141802a93: shl r11b, 5
    r11 = t101;

    // 0x141802a97: or r11b, al
    r11 = t102;

    // 0x141802a9a: mov rax, rdi
    rax = v13762;

    // 0x141802a9d: mov rdi, r13
    rdi = v13925;

    // 0x141802adc: sub rsi, r13
    rsi = v14134;

    // 0x141802aec: mov r12, qword ptr [rbp - 0x30]
    r12 = v12094;

    // 0x141802afd: mov rbx, rdi
    rbx = v14077;

    // 0x141802b00: lea rcx, [rdi + r13]
    rcx = v14077;

    // 0x141802b04: add rcx, r8
    rcx = v14181;

    // 0x141802b12: mov r14, rcx
    r14 = v14202;

    // 0x141802b35: mov rdx, r15
    rdx = v13884;

    // 0x141802b38: xor rdx, rsi
    rdx = t103;

    // 0x141802b3b: imul rdx, rsi
    rdx = t104;

    // 0x141802b3f: mov rcx, rdx
    rcx = v14263;

    // 0x141802b42: shr rcx, 0x3c
    rcx = t105;

    // 0x141802b46: mov rax, rdx
    rax = v14263;

    // 0x141802b49: shr rax, 0x20
    rax = t106;

    // 0x141802b4d: shr rax, cl
    rax = t107;

    // 0x141802b50: add r9, r12
    r9 = v14237;

    // 0x141802b53: xor rax, rdx
    rax = t108;

    // 0x141802b56: imul rax, rsi
    rax = t109;

    // 0x141802b64: mov rsi, r15
    rsi = v13884;

    // 0x141802b67: xor rsi, rdx
    rsi = t110;

    // 0x141802b6a: imul rsi, rdx
    rsi = t111;

    // 0x141802b6e: mov rcx, rsi
    rcx = v14322;

    // 0x141802b71: shr rcx, 0x3c
    rcx = t112;

    // 0x141802b75: mov r12, rsi
    r12 = v14322;

    // 0x141802b78: shr r12, 0x20
    r12 = t113;

    // 0x141802b7c: shr r12, cl
    r12 = t114;

    // 0x141802b7f: xor r12, rsi
    r12 = t115;

    // 0x141802b82: imul r12, rdx
    r12 = t116;

    // 0x141802b86: xor rax, r12
    rax = t117;

    // 0x141802b93: xor rdx, rax
    rdx = t118;

    // 0x141802ba0: mov rax, r15
    rax = v13884;

    // 0x141802baa: xor rax, rdi
    rax = t119;

    // 0x141802bad: imul rax, rdi
    rax = t120;

    // 0x141802bb1: mov rcx, rax
    rcx = v14400;

    // 0x141802bb4: shr rcx, 0x3c
    rcx = t121;

    // 0x141802bb8: mov rsi, rax
    rsi = v14400;

    // 0x141802bbb: shr rsi, 0x20
    rsi = t122;

    // 0x141802bbf: shr rsi, cl
    rsi = t123;

    // 0x141802bc2: xor rsi, rax
    rsi = t124;

    // 0x141802bc5: imul rsi, rdi
    rsi = t125;

    // 0x141802bc9: xor rsi, r12
    rsi = t126;

    // 0x141802bd6: xor rcx, rsi
    rcx = t127;

    // 0x141802bdb: or rcx, rdx
    rcx = t128;

    // 0x141802bde: sete al
    rax = t129;

    // 0x141802beb: mov rsi, r15
    rsi = v13884;

    // 0x141802bee: xor rsi, rdx
    rsi = t130;

    // 0x141802bf1: imul rsi, rdx
    rsi = t131;

    // 0x141802bf5: mov rcx, rsi
    rcx = v14483;

    // 0x141802bf8: shr rcx, 0x3c
    rcx = t132;

    // 0x141802bfc: mov rdi, rsi
    rdi = v14483;

    // 0x141802bff: shr rdi, 0x20
    rdi = t133;

    // 0x141802c03: shr rdi, cl
    rdi = t134;

    // 0x141802c06: xor rdi, rsi
    rdi = t135;

    // 0x141802c09: imul rdi, rdx
    rdi = t136;

    // 0x141802c0d: xor rdi, r12
    rdi = t137;

    // 0x141802c26: sete cl
    rcx = t138;

    // 0x141802c29: and ecx, eax
    rcx = t139;

    // 0x141802c2b: imul r9, rcx
    r9 = t140;

    // 0x141802c33: add r9, r14
    r9 = t141;

    // 0x141802c36: sub r9, r13
    r9 = v14571;

    // 0x141802c39: sub r9, r8
    r9 = v14579;

    // 0x141802c46: mov r13, qword ptr [rbp - 0xb8]
    r13 = v12188;

    // 0x141802c61: imul r15, rcx
    r15 = t142;

    // 0x141802c65: add r15, r14
    r15 = t143;

    // 0x141802c7f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12300;

    // 0x141802c83: xor rdi, rdx
    rdi = v14645;

    // 0x141802c8a: mov rcx, rdi
    rcx = v14656;

    // 0x141802c91: mov rsi, rdi
    rsi = v14656;

    // 0x141802cd1: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v12576;

    // 0x141802cd8: mov rax, rbx
    rax = v14733;

    // 0x141802cdb: xor rax, rdx
    rax = t144;

    // 0x141802cde: imul rax, rdx
    rax = t145;

    // 0x141802ce2: mov rcx, rax
    rcx = v14744;

    // 0x141802ce5: shr rcx, 0x3c
    rcx = t146;

    // 0x141802ce9: mov r11, rax
    r11 = v14744;

    // 0x141802cec: shr r11, 0x20
    r11 = t147;

    // 0x141802cf0: shr r11, cl
    r11 = t148;

    // 0x141802cf3: xor r11, rax
    r11 = t149;

    // 0x141802d00: mov rdi, rbx
    rdi = v14733;

    // 0x141802d03: xor rdi, rsi
    rdi = t150;

    // 0x141802d06: imul rdi, rsi
    rdi = t151;

    // 0x141802d0a: mov rcx, rdi
    rcx = v14791;

    // 0x141802d0d: shr rcx, 0x3c
    rcx = t152;

    // 0x141802d11: mov rax, rdi
    rax = v14791;

    // 0x141802d14: shr rax, 0x20
    rax = t153;

    // 0x141802d18: shr rax, cl
    rax = t154;

    // 0x141802d1b: imul r11, rdx
    r11 = t155;

    // 0x141802d1f: xor rax, rdi
    rax = t156;

    // 0x141802d22: imul rax, rsi
    rax = t157;

    // 0x141802d26: xor r11, rax
    r11 = t158;

    // 0x141802d33: mov rsi, rbx
    rsi = v14733;

    // 0x141802d36: xor rsi, rdx
    rsi = t159;

    // 0x141802d39: imul rsi, rdx
    rsi = t160;

    // 0x141802d3d: mov rcx, rsi
    rcx = v14853;

    // 0x141802d40: shr rcx, 0x3c
    rcx = t161;

    // 0x141802d44: mov rdi, rsi
    rdi = v14853;

    // 0x141802d47: shr rdi, 0x20
    rdi = t162;

    // 0x141802d4b: shr rdi, cl
    rdi = t163;

    // 0x141802d58: xor rcx, r11
    rcx = t164;

    // 0x141802d5b: mov r14, rcx
    r14 = v14884;

    // 0x141802d65: xor rdi, rsi
    rdi = t165;

    // 0x141802d68: imul rdi, rdx
    rdi = t166;

    // 0x141802d6c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13468;

    // 0x141802d78: xor rdi, rax
    rdi = t167;

    // 0x141802d87: xor rdx, rdi
    rdx = t168;

    // 0x141802d8a: sete cl
    rcx = t169;

    // 0x141802d9b: mov rdi, rbx
    rdi = v14733;

    // 0x141802d9e: xor rdi, rsi
    rdi = t170;

    // 0x141802da1: imul rdi, rsi
    rdi = t171;

    // 0x141802da5: mov rcx, rdi
    rcx = v14972;

    // 0x141802da8: shr rcx, 0x3c
    rcx = t172;

    // 0x141802dac: mov r11, rdi
    r11 = v14972;

    // 0x141802daf: shr r11, 0x20
    r11 = t173;

    // 0x141802db3: shr r11, cl
    r11 = t174;

    // 0x141802db6: xor r11, rdi
    r11 = t175;

    // 0x141802db9: imul r11, rsi
    r11 = t176;

    // 0x141802dbd: xor r11, rax
    r11 = t177;

    // 0x141802dca: xor rcx, r11
    rcx = t178;

    // 0x141802dd4: or rdx, r14
    rdx = t179;

    // 0x141802dd9: or rdx, rcx
    rdx = t180;

    // 0x141802ddc: setne al
    rax = t181;

    // 0x141802ddf: mov rdi, rax
    rdi = v15060;

    // 0x141802dec: mov r11, qword ptr [rbp - 0xd8]
    r11 = v13535;

    // 0x141802df3: mov rsi, r11
    rsi = v15066;

    // 0x141802dfd: mov rcx, rsi
    rcx = v15077;

    // 0x141802e04: mov rax, rsi
    rax = v15077;

    // 0x141802e0e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14183;

    // 0x141802e12: mov rcx, qword ptr [r9 + rcx]
    rcx = t182;

    // 0x141802e20: mov r14, rdi
    r14 = v15121;

    // 0x141802e38: mov rdi, r11
    rdi = v15066;

    // 0x141802e42: mov rcx, rdi
    rcx = v15163;

    // 0x141802e49: mov rdx, rdi
    rdx = v15163;

    // 0x141802e67: mov rdi, r11
    rdi = v15066;

    // 0x141802e71: mov rcx, rdi
    rcx = v15221;

    // 0x141802e78: mov r9, rdi
    r9 = v15221;

    // 0x141802eb8: mov r14, qword ptr [rbp - 8]
    r14 = v12235;

    // 0x141802ecc: sub rdx, r8
    rdx = v15323;

    // 0x141802eea: mov rdi, r11
    rdi = v15066;

    // 0x141802ef4: mov rcx, rdi
    rcx = v15370;

    // 0x141802efb: mov r9, rdi
    r9 = v15370;

    // 0x141802f3f: mov r9, rsi
    r9 = v15463;

    // 0x141802f50: mov rdi, r11
    rdi = v15066;

    // 0x141802f5a: mov rcx, rdi
    rcx = v15494;

    // 0x141802f61: mov r10, rdi
    r10 = v15494;

    // 0x141802f7c: add rdx, r8
    rdx = v15308;

    // 0x141802f7f: mov rax, r10
    rax = v15534;

    // 0x141802f82: sub rax, rdx
    rax = v15560;

    // 0x141802fa0: mov r14, qword ptr [rbp - 0x80]
    r14 = v12563;

    // 0x141802fa4: mov r8, r14
    r8 = v15586;

    // 0x141802fa7: xor r8, rax
    r8 = v15584;

    // 0x141802fae: mov rcx, r8
    rcx = v15597;

    // 0x141802fb5: mov rsi, r8
    rsi = v15597;

    // 0x141802fbf: add r15, rdx
    r15 = v15552;

    // 0x141802fd3: mov r8, r14
    r8 = v15586;

    // 0x141802fd6: xor r8, rdx
    r8 = v15645;

    // 0x141802fdd: mov rcx, r8
    rcx = v15656;

    // 0x141802fe4: mov rax, r8
    rax = v15656;

    // 0x14180300f: mov r9, r14
    r9 = v15586;

    // 0x141803012: xor r9, r8
    r9 = v15712;

    // 0x141803019: mov rcx, r9
    rcx = v15723;

    // 0x141803020: mov rsi, r9
    rsi = v15723;

    // 0x14180303e: mov r9, r14
    r9 = v15586;

    // 0x141803041: xor r9, r8
    r9 = v15770;

    // 0x141803048: mov rcx, r9
    rcx = v15781;

    // 0x14180304f: mov r10, r9
    r10 = v15781;

    // 0x141803080: mov r10, qword ptr [rbp - 0x28]
    r10 = v12953;

    // 0x141803094: sub rdi, r15
    rdi = v15864;

    // 0x1418030ac: mov r11, r8
    r11 = v15905;

    // 0x1418030b9: mov r8, r14
    r8 = v15586;

    // 0x1418030bc: xor r8, rsi
    r8 = v15909;

    // 0x1418030c3: mov rcx, r8
    rcx = v15920;

    // 0x1418030ca: mov r9, r8
    r9 = v15920;

    // 0x1418030d7: mov rdx, r11
    rdx = v15949;

    // 0x1418030e8: mov rbx, r9
    rbx = v15980;

    // 0x1418030f9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v15108;

    // 0x141803100: mov r8, r14
    r8 = v16002;

    // 0x141803103: xor r8, rsi
    r8 = t183;

    // 0x141803106: imul r8, rsi
    r8 = t184;

    // 0x14180310a: mov rcx, r8
    rcx = v16013;

    // 0x14180310d: shr rcx, 0x3c
    rcx = t185;

    // 0x141803111: mov rax, r8
    rax = v16013;

    // 0x141803114: shr rax, 0x20
    rax = t186;

    // 0x141803118: shr rax, cl
    rax = t187;

    // 0x141803125: mov r10, r14
    r10 = v16002;

    // 0x141803128: xor r10, r9
    r10 = t188;

    // 0x14180312b: imul r10, r9
    r10 = t189;

    // 0x14180312f: mov rcx, r10
    rcx = v16053;

    // 0x141803132: shr rcx, 0x3c
    rcx = t190;

    // 0x141803136: mov r11, r10
    r11 = v16053;

    // 0x141803139: shr r11, 0x20
    r11 = t191;

    // 0x14180313d: shr r11, cl
    r11 = t192;

    // 0x141803140: xor rax, r8
    rax = t193;

    // 0x141803143: imul rax, rsi
    rax = t194;

    // 0x141803147: xor r11, r10
    r11 = t195;

    // 0x14180314a: imul r11, r9
    r11 = t196;

    // 0x14180314e: xor r11, rax
    r11 = t197;

    // 0x14180315b: xor rsi, r11
    rsi = t198;

    // 0x141803168: mov r9, r14
    r9 = v16002;

    // 0x14180316b: xor r9, r8
    r9 = t199;

    // 0x14180316e: imul r9, r8
    r9 = t200;

    // 0x141803172: mov rcx, r9
    rcx = v16131;

    // 0x141803175: shr rcx, 0x3c
    rcx = t201;

    // 0x141803179: mov r10, r9
    r10 = v16131;

    // 0x14180317c: shr r10, 0x20
    r10 = t202;

    // 0x141803180: shr r10, cl
    r10 = t203;

    // 0x141803183: xor r10, r9
    r10 = t204;

    // 0x141803186: imul r10, r8
    r10 = t205;

    // 0x14180318a: xor r10, rax
    r10 = t206;

    // 0x141803197: xor r8, r10
    r8 = t207;

    // 0x1418031a4: mov r10, r14
    r10 = v16002;

    // 0x1418031a7: xor r10, r9
    r10 = t208;

    // 0x1418031aa: imul r10, r9
    r10 = t209;

    // 0x1418031ae: mov rcx, r10
    rcx = v16198;

    // 0x1418031b1: shr rcx, 0x3c
    rcx = t210;

    // 0x1418031b5: mov r11, r10
    r11 = v16198;

    // 0x1418031b8: shr r11, 0x20
    r11 = t211;

    // 0x1418031bc: shr r11, cl
    r11 = t212;

    // 0x1418031bf: or r8, rsi
    r8 = t213;

    // 0x1418031c2: xor r11, r10
    r11 = t214;

    // 0x1418031c5: imul r11, r9
    r11 = t215;

    // 0x1418031c9: xor r11, rax
    r11 = t216;

    // 0x1418031d6: xor rcx, r11
    rcx = t217;

    // 0x1418031d9: mov rsi, rbx
    rsi = v15987;

    // 0x1418031dc: sub rsi, r15
    rsi = v16261;

    // 0x1418031df: sub rsi, rdi
    rsi = v16263;

    // 0x1418031f3: mov r10, qword ptr [rbp - 0x10]
    r10 = v13468;

    // 0x141803201: add r11, r15
    r11 = v15626;

    // 0x14180320e: sub rax, r11
    rax = v16314;

    // 0x141803221: or rcx, r8
    rcx = t218;

    // 0x141803224: setne bl
    rbx = t219;

    // 0x141803227: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14549;

    // 0x141803238: mov r9, qword ptr [rbp - 0xe8]
    r9 = v13884;

    // 0x14180323f: xor r9, r8
    r9 = t220;

    // 0x141803242: imul r9, r8
    r9 = t221;

    // 0x141803246: mov rcx, r9
    rcx = v16377;

    // 0x141803249: shr rcx, 0x3c
    rcx = t222;

    // 0x14180324d: mov r10, r9
    r10 = v16377;

    // 0x141803250: shr r10, 0x20
    r10 = t223;

    // 0x141803254: shr r10, cl
    r10 = t224;

    // 0x141803259: xor r10, r9
    r10 = t225;

    // 0x14180325c: imul r10, r8
    r10 = t226;

    // 0x141803260: xor r10, r12
    r10 = t227;

    // 0x141803263: sub r10, r15
    r10 = v16424;

    // 0x141803266: sub r10, rdi
    r10 = v16431;

    // 0x141803269: sub r10, rsi
    r10 = v16439;

    // 0x14180326c: sub r10, rax
    r10 = v16447;

    // 0x141803279: add rcx, r10
    rcx = t228;

    // 0x14180327c: add r11, qword ptr [rbp - 0xa0]
    r11 = v12524;

    // 0x141803283: add r11, rax
    r11 = v16473;

    // 0x141803297: add r11, rcx
    r11 = v16495;

    // 0x1418032a8: mov r8, r13
    r8 = v14597;

    // 0x1418032c2: xor rdi, qword ptr [rbp - 0x88]
    rdi = t229;

    // 0x1418032c9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12537;

    // 0x1418032cd: sub rcx, rdi
    rcx = t230;

    // 0x1418032d0: mov r13, qword ptr [rbp - 0x40]
    r13 = v15333;

    // 0x1418032d4: mov rax, r13
    rax = v16571;

    // 0x1418032d7: or rax, qword ptr [rbp - 0x38]
    rax = v15874;

    // 0x1418032db: mov rdx, rax
    rdx = v16575;

    // 0x1418032e4: mov rsi, qword ptr [rbp - 0x118]
    rsi = v15021;

    // 0x1418032eb: or rsi, qword ptr [rbp - 0x120]
    rsi = t231;

    // 0x1418032f2: sete al
    rax = t232;

    // 0x1418032f5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14948;

    // 0x1418032f9: and esi, eax
    rsi = t233;

    // 0x1418032ff: mov rax, qword ptr [rbp - 0x58]
    rax = v12844;

    // 0x14180330e: or rdx, qword ptr [rbp - 0xf8]
    rdx = v12742;

    // 0x141803315: or rdx, rsi
    rdx = t234;

    // 0x141803318: or rdx, rax
    rdx = t235;

    // 0x14180331b: mov r12, qword ptr [rbp - 8]
    r12 = v15949;

    // 0x14180331f: or rdx, r12
    rdx = v16668;

    // 0x141803322: mov r15, qword ptr [rbp - 0x20]
    r15 = v15463;

    // 0x141803326: or rdx, r15
    rdx = v16677;

    // 0x141803329: mov rax, rcx
    rax = v16563;

    // 0x14180332c: imul rdx, rcx
    rdx = t236;

    // 0x141803330: sub rax, rdx
    rax = t237;

    // 0x14180333d: add rsi, rax
    rsi = t238;

    // 0x14180335e: mov rax, r9
    rax = v16736;

    // 0x141803368: sub rax, rdi
    rax = t239;

    // 0x14180336b: sub rax, rdx
    rax = t240;

    // 0x14180336e: add rdx, rdi
    rdx = t241;

    // 0x141803371: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v16324;

    // 0x14180337c: add rdx, rsi
    rdx = v16773;

    // 0x14180337f: sub rax, rsi
    rax = v16765;

    // 0x141803382: mov rdi, rbx
    rdi = v16406;

    // 0x141803389: add rax, rdx
    rax = v16787;

    // 0x14180338c: mov r11, r14
    r11 = v16002;

    // 0x14180338f: mov r8, r14
    r8 = v16002;

    // 0x141803392: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12550;

    // 0x141803399: sub r8, rdx
    r8 = v16819;

    // 0x1418033a0: add r8, rdx
    r8 = v16821;

    // 0x1418033a3: mov r10, qword ptr [rbp - 0x80]
    r10 = v12563;

    // 0x1418033a7: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12628;

    // 0x1418033ae: sub r10, rdx
    r10 = t242;

    // 0x1418033b1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15121;

    // 0x1418033b9: mov r14, r13
    r14 = v16571;

    // 0x1418033bc: or r14, r15
    r14 = v16684;

    // 0x1418033bf: add rdx, rsi
    rdx = v16845;

    // 0x1418033c2: mov rbx, qword ptr [rbp - 0x150]
    rbx = v13405;

    // 0x1418033c9: sub rbx, rdx
    rbx = t243;

    // 0x1418033d0: mov r15, r14
    r15 = v16863;

    // 0x1418033d3: sub r11, rdx
    r11 = t244;

    // 0x1418033d6: add rdx, rbx
    rdx = v16870;

    // 0x1418033d9: sub r11, rbx
    r11 = v16894;

    // 0x1418033dc: add rbx, rsi
    rbx = v16857;

    // 0x1418033df: sub r10, rbx
    r10 = v16847;

    // 0x1418033e2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v15874;

    // 0x1418033ea: add rdx, r11
    rdx = v16902;

    // 0x1418033ed: sub r10, r11
    r10 = v16926;

    // 0x1418033f0: mov r11, r12
    r11 = v16675;

    // 0x1418033f3: or r11, rcx
    r11 = v16781;

    // 0x1418033f6: mov rsi, r11
    rsi = v16958;

    // 0x141803404: or rsi, rdi
    rsi = v16803;

    // 0x14180340b: add r10, rdx
    r10 = v16940;

    // 0x14180340e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v15439;

    // 0x14180341c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12094;

    // 0x14180342b: or r11, rbx
    r11 = v16934;

    // 0x14180342e: mov rbx, rdi
    rbx = v16803;

    // 0x141803431: or rbx, r11
    rbx = v17038;

    // 0x141803434: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12188;

    // 0x14180344e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11975;

    // 0x141803455: mov r12, qword ptr [rbp - 0x60]
    r12 = v16503;

    // 0x141803479: mov r13, rdx
    r13 = v17054;

    // 0x141803489: mov rdi, qword ptr [rbp - 0x88]
    rdi = v12654;

    // 0x141803490: mov rdx, qword ptr [rbp - 0x110]
    rdx = v16554;

    // 0x141803497: sub rdx, rdi
    rdx = t245;

    // 0x14180349a: mov r12, qword ptr [rbp - 0x68]
    r12 = v15121;

    // 0x1418034a2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v13149;

    // 0x1418034a9: sub r10, rdi
    r10 = t246;

    // 0x1418034ac: sub r10, rdx
    r10 = v17167;

    // 0x1418034b7: add r10, rdx
    r10 = v17161;

    // 0x1418034c0: xor rax, rdi
    rax = t247;

    // 0x1418034c3: add rdi, r10
    rdi = v17147;

    // 0x1418034df: or rbx, rsi
    rbx = v17269;

    // 0x1418034e6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17019;

    // 0x1418034ea: imul rdi, rbx
    rdi = v17289;

    // 0x1418034f9: or r11, rsi
    r11 = v17269;

    // 0x1418034fc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12576;

    // 0x141803503: mov rdi, qword ptr [rbp - 0x168]
    rdi = v13341;

    // 0x14180350a: sub rsi, rdi
    rsi = t248;

    // 0x14180350d: imul r11, rsi
    r11 = v17325;

    // 0x141803514: sub r9, r11
    r9 = t249;

    // 0x141803517: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16803;

    // 0x14180351f: add r9, r11
    r9 = v17333;

    // 0x141803522: add r9, rdi
    r9 = t250;

    // 0x141803525: mov rsi, rcx
    rsi = v17076;

    // 0x14180352f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12602;

    // 0x141803536: sub rax, rcx
    rax = t251;

    // 0x14180353d: add rax, rcx
    rax = v17388;

    // 0x141803551: mov rax, r13
    rax = v17135;

    // 0x14180356a: mov r13, qword ptr [rbp - 0x78]
    r13 = v12615;

    // 0x14180356e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v16535;

    // 0x141803575: sub rsi, r13
    rsi = t252;

    // 0x141803586: imul rdx, r13
    rdx = t253;

    // 0x14180358a: sub rdx, rsi
    rdx = v17472;

    // 0x141803593: mov r14, qword ptr [rbp - 0x160]
    r14 = v13937;

    // 0x14180359a: mov eax, r14d
    rax = t254;

    // 0x14180359d: shr eax, cl
    rax = t255;

    // 0x1418035a3: add rdx, rsi
    rdx = v17466;

    // 0x1418035b0: imul rsi, rax
    rsi = t256;

    // 0x1418035b4: mov r9, qword ptr [rbp - 8]
    r9 = v15949;

    // 0x1418035b8: mov r15, qword ptr [rbp - 0x38]
    r15 = v15874;

    // 0x1418035bc: or r9, r15
    r9 = v17532;

    // 0x1418035bf: lea r8, [rdx + r13]
    r8 = v17454;

    // 0x1418035d0: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v13884;

    // 0x1418035d7: mov rax, rbx
    rax = v17553;

    // 0x1418035da: xor rax, r10
    rax = t257;

    // 0x1418035dd: imul rax, r10
    rax = t258;

    // 0x1418035e1: mov rcx, rax
    rcx = v17564;

    // 0x1418035e4: shr rcx, 0x3c
    rcx = t259;

    // 0x1418035e8: mov r11, rax
    r11 = v17564;

    // 0x1418035eb: shr r11, 0x20
    r11 = t260;

    // 0x1418035ef: shr r11, cl
    r11 = t261;

    // 0x1418035f6: sub rdx, r13
    rdx = t262;

    // 0x1418035f9: xor eax, r11d
    rax = t263;

    // 0x1418035fc: imul r10d, eax
    r10 = t264;

    // 0x14180360a: mov r11, rbx
    r11 = v17553;

    // 0x14180360d: xor r11, rax
    r11 = t265;

    // 0x141803610: imul r11, rax
    r11 = t266;

    // 0x141803614: mov rcx, r11
    rcx = v17629;

    // 0x141803617: mov rbx, r11
    rbx = v17629;

    // 0x14180361a: shr rcx, 0x3c
    rcx = t267;

    // 0x14180361e: shr r11, 0x20
    r11 = t268;

    // 0x141803622: shr r11, cl
    r11 = t269;

    // 0x141803625: xor ebx, r11d
    rbx = t270;

    // 0x141803628: imul eax, ebx
    rax = t271;

    // 0x14180362b: xor eax, r10d
    rax = t272;

    // 0x14180362e: xor al, 0xf9
    rax = t273;

    // 0x141803630: add al, 0x6c
    rax = t274;

    // 0x141803632: mov ecx, eax
    rcx = t275;

    // 0x141803634: mov rax, r14
    rax = v17499;

    // 0x141803637: shr eax, cl
    rax = t276;

    // 0x141803639: add rsi, rdx
    rsi = t277;

    // 0x14180363c: add rax, rdx
    rax = t278;

    // 0x14180363f: add r8, r9
    r8 = v17541;

    // 0x141803642: sub rsi, r9
    rsi = v17707;

    // 0x141803645: sub rax, r9
    rax = v17715;

    // 0x141803648: mov r13, qword ptr [rbp - 0xc0]
    r13 = v16324;

    // 0x141803653: add r8, rsi
    r8 = v17723;

    // 0x141803656: sub rax, rsi
    rax = v17739;

    // 0x14180365e: add rax, r8
    rax = v17753;

    // 0x141803661: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11975;

    // 0x14180367d: mov r10, qword ptr [rbp - 0x190]
    r10 = v12120;

    // 0x1418036a4: mov r8, r12
    r8 = v17159;

    // 0x1418036b5: mov rdx, r8
    rdx = v17818;

    // 0x1418036bc: add rdx, rsi
    rdx = v17800;

    // 0x1418036cb: add r11, qword ptr [rbp - 0xd8]
    r11 = v13535;

    // 0x1418036da: mov rsi, r10
    rsi = v17867;

    // 0x1418036dd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16575;

    // 0x1418036e1: or rdx, qword ptr [rbp - 0x48]
    rdx = v16616;

    // 0x1418036e5: or rdx, qword ptr [rbp - 0xf8]
    rdx = t279;

    // 0x1418036ec: or rdx, qword ptr [rbp - 0x90]
    rdx = v17882;

    // 0x1418036f3: or rdx, qword ptr [rbp - 0x58]
    rdx = t280;

    // 0x1418036f7: mov r9, qword ptr [rbp - 0x80]
    r9 = v12563;

    // 0x1418036fb: mov rcx, qword ptr [rbp - 0x188]
    rcx = v12680;

    // 0x141803702: sub rcx, r9
    rcx = v17905;

    // 0x141803705: or rdx, qword ptr [rbp - 0x20]
    rdx = v17896;

    // 0x141803709: imul rdx, rcx
    rdx = t281;

    // 0x141803711: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12107;

    // 0x141803715: sub rcx, r9
    rcx = v17937;

    // 0x14180371b: sub rcx, rdx
    rcx = t282;

    // 0x141803728: add r12, rcx
    r12 = t283;

    // 0x14180372b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v15108;

    // 0x141803732: sub rdi, qword ptr [rbp - 0xa0]
    rdi = t284;

    // 0x141803743: add r10, rdi
    r10 = t285;

    // 0x141803746: mov r9, qword ptr [rbp - 0x40]
    r9 = v16892;

    // 0x141803758: sub rdi, r10
    rdi = v17999;

    // 0x14180375f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15980;

    // 0x141803763: sub rcx, r10
    rcx = v18013;

    // 0x141803766: sub rcx, rdi
    rcx = v18015;

    // 0x141803776: mov rdx, rcx
    rdx = v18033;

    // 0x141803779: add r11, r8
    r11 = v17855;

    // 0x14180378a: add rcx, rax
    rcx = v18055;

    // 0x141803795: sub r8, r11
    r8 = v17863;

    // 0x141803798: add rsi, r8
    rsi = v18080;

    // 0x14180379b: mov r9, rsi
    r9 = v18088;

    // 0x1418037a2: mov rbx, r15
    rbx = v17532;

    // 0x1418037a5: sub rax, rcx
    rax = v17812;

    // 0x1418037b2: add r15, rax
    r15 = v18112;

    // 0x1418037b9: sub r8, r9
    r8 = v18080;

    // 0x1418037bc: mov rcx, qword ptr [rbp - 8]
    rcx = v15949;

    // 0x1418037cc: sub rax, r15
    rax = v18104;

    // 0x1418037d7: sub rax, rcx
    rax = v18155;

    // 0x1418037e4: add rcx, rax
    rcx = v18186;

    // 0x1418037ee: mov rdx, r13
    rdx = v17747;

    // 0x1418037f9: sub rax, rcx
    rax = v18178;

    // 0x141803806: add r13, rax
    r13 = v18229;

    // 0x141803813: mov rbx, qword ptr [rbp - 0x198]
    rbx = v12641;

    // 0x14180381e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16803;

    // 0x14180382e: or rcx, rdx
    rcx = v18204;

    // 0x141803831: sub rsi, r9
    rsi = v18088;

    // 0x141803834: sub rsi, r8
    rsi = v18268;

    // 0x14180383b: add r11, qword ptr [rbp - 0x78]
    r11 = v17830;

    // 0x14180383f: add r11, r9
    r11 = v18098;

    // 0x141803842: add r11, r8
    r11 = v18136;

    // 0x141803845: add r11, rsi
    r11 = v18284;

    // 0x141803848: mov r8, qword ptr [rbp - 0x98]
    r8 = v11975;

    // 0x141803856: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12628;

    // 0x14180385d: mov rsi, qword ptr [rbp - 0x180]
    rsi = v13213;

    // 0x141803864: sub rcx, rsi
    rcx = t286;

    // 0x141803867: mov r9, qword ptr [rbp - 0x70]
    r9 = v17271;

    // 0x14180386b: imul rcx, r9
    rcx = v18337;

    // 0x14180386f: add rcx, rsi
    rcx = t287;

    // 0x141803879: add rax, rbx
    rax = v18241;

    // 0x141803883: mov rax, qword ptr [rbp - 0xa8]
    rax = v17254;

    // 0x14180388a: add rax, qword ptr [rbp - 0x88]
    rax = v17227;

    // 0x141803898: mov rax, qword ptr [rbp - 0x1a0]
    rax = v12667;

    // 0x14180389f: mov rcx, qword ptr [rbp - 0x178]
    rcx = v13277;

    // 0x1418038a6: sub rax, rcx
    rax = t288;

    // 0x1418038a9: imul rax, r9
    rax = v18414;

    // 0x1418038ad: add rax, rcx
    rax = t289;

    // 0x1418038b7: mov rax, qword ptr [rbp - 0x80]
    rax = v12563;

    // 0x1418038bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17922;

    // 0x1418038bf: add rax, rcx
    rax = v18447;

    // 0x1418038c2: add r12, rax
    r12 = v18449;

    // 0x1418038cc: mov r12, r8
    r12 = v18320;

    // 0x1418038cf: add rdi, r10
    rdi = v17995;

    // 0x1418038d2: add rdi, qword ptr [rbp - 0x28]
    rdi = v18140;

    // 0x1418038e0: sub rax, rdi
    rax = v18494;

    // 0x1418038e7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12524;

    // 0x1418038ee: add rdi, rsi
    rdi = v18508;

    // 0x1418038fe: add rcx, rax
    rcx = v18520;

    // 0x141803933: mov rdi, qword ptr [rbp - 0x100]
    rdi = v12589;

    // 0x14180394a: add rcx, rax
    rcx = v18594;

    // 0x141803954: add r14, rdi
    r14 = v18582;

    // 0x141803957: add r14, qword ptr [rbp - 0x58]
    r14 = v18621;

    // 0x14180395b: add r14, r15
    r14 = v18629;

    // 0x14180395e: add r14, qword ptr [rbp - 8]
    r14 = v18637;

    // 0x141803962: add r14, qword ptr [rbp - 0x50]
    r14 = v18645;

    // 0x141803966: add r14, r13
    r14 = v18653;

    // 0x141803981: pop rbp
    rbp = v11305;

    // 0x14152e87d: mov rbp, rsp
    rbp = v18700;

    // 0x14152e884: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v18312;

    // 0x14152e890: mov rdx, qword ptr [r12 + 0x100]
    rdx = v11299;

    // 0x14152e898: mov rcx, qword ptr [r12 + 0x198]
    rcx = v18528;

    // 0x14152e8b7: mov r10, rdi
    r10 = v18767;

    // 0x14152e8bf: mov eax, edx
    rax = t290;

    // 0x14152e8c1: and eax, ebx
    rax = t291;

    // 0x14152e8c3: lea r13d, [rdx + 0x10]
    r13 = t292;

    // 0x14152e8c7: and r13d, ebx
    r13 = t293;

    // 0x14152e8ca: mov rcx, rdx
    rcx = v18735;

    // 0x14152e8cd: mov rdi, rdx
    rdi = v18735;

    // 0x14152e8d4: shr rcx, 0x1d
    rcx = t294;

    // 0x14152e8d8: mov edx, ecx
    rdx = t295;

    // 0x14152e8da: and edx, ebx
    rdx = t296;

    // 0x14152e8df: adc ecx, 0
    rcx = t297;

    // 0x14152e8e2: mov eax, ecx
    rax = t297;

    // 0x14152e8e4: and eax, ebx
    rax = t298;

    // 0x14152e8e6: shl rcx, 0x1d
    rcx = t299;

    // 0x14152e8ea: or r13, rcx
    r13 = t300;

    // 0x14152e8ed: mov rcx, rdi
    rcx = v18797;

    // 0x14152e8f0: shr rcx, 0x3a
    rcx = t301;

    // 0x14152e8f6: adc cl, 0
    rcx = t302;

    // 0x14152e8f9: movzx eax, cl
    rax = t303;

    // 0x14152e8fc: shl rax, 0x3a
    rax = t304;

    // 0x14152e90a: and r13, rcx
    r13 = t305;

    // 0x14152e911: sub r13, rcx
    r13 = t306;

    // 0x14152e914: add r13, rax
    r13 = t307;

    // 0x14152e92f: mov rsi, rax
    rsi = v18934;

    // 0x14152e932: mov r9, rax
    r9 = v18934;

    // 0x14152e935: xor rsi, rdx
    rsi = v18938;

    // 0x14152e93c: mov rcx, rsi
    rcx = v18951;

    // 0x14152e943: mov rax, rsi
    rax = v18951;

    // 0x14152e957: mov r8, r9
    r8 = v18942;

    // 0x14152e95a: xor r8, rdi
    r8 = v18980;

    // 0x14152e961: mov rcx, r8
    rcx = v18991;

    // 0x14152e968: mov r11, r8
    r11 = v18991;

    // 0x14152e980: mov rbx, r11
    rbx = v19038;

    // 0x14152e98d: mov rdi, r9
    rdi = v18942;

    // 0x14152e990: xor rdi, rsi
    rdi = v19044;

    // 0x14152e997: mov rcx, rdi
    rcx = v19055;

    // 0x14152e99e: mov rdx, rdi
    rdx = v19055;

    // 0x14152e9bc: mov rdi, r9
    rdi = v18942;

    // 0x14152e9c3: xor rdi, rsi
    rdi = v19102;

    // 0x14152e9ca: mov rcx, rdi
    rcx = v19124;

    // 0x14152e9d1: mov r8, rdi
    r8 = v19124;

    // 0x14152ea03: mov r15, r10
    r15 = v18769;

    // 0x14152ea0a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v17295;

    // 0x14152ea47: mov rdi, r9
    rdi = v18942;

    // 0x14152ea4a: xor rdi, rsi
    rdi = v19269;

    // 0x14152ea51: mov rcx, rdi
    rcx = v19280;

    // 0x14152ea58: mov r8, rdi
    r8 = v19280;

    // 0x14152ea7e: mov r9, rcx
    r9 = v19344;

    // 0x14152ea81: mov rdi, qword ptr [r12 + 0x30]
    rdi = v16835;

    // 0x14152ea90: mov r8, rdi
    r8 = v19348;

    // 0x14152ea93: xor r8, rax
    r8 = v19350;

    // 0x14152ea9a: mov rcx, r8
    rcx = v19361;

    // 0x14152eaa1: mov rsi, r8
    rsi = v19361;

    // 0x14152eaae: mov r14, r9
    r14 = v19390;

    // 0x14152eac6: mov r8, rdi
    r8 = v19348;

    // 0x14152eac9: xor r8, rdx
    r8 = v19421;

    // 0x14152ead0: mov rcx, r8
    rcx = v19432;

    // 0x14152ead7: mov rax, r8
    rax = v19432;

    // 0x14152eb02: mov r9, rdi
    r9 = v19348;

    // 0x14152eb05: xor r9, r8
    r9 = v19488;

    // 0x14152eb0c: mov rcx, r9
    rcx = v19499;

    // 0x14152eb13: mov rsi, r9
    rsi = v19499;

    // 0x14152eb31: mov r9, rdi
    r9 = v19348;

    // 0x14152eb34: xor r9, r8
    r9 = v19546;

    // 0x14152eb3b: mov rcx, r9
    rcx = v19557;

    // 0x14152eb42: mov rbx, r9
    rbx = v19557;

    // 0x14152eb77: mov rdx, qword ptr [rbp - 8]
    rdx = v18737;

    // 0x14152eb8f: sub rdx, r10
    rdx = v19655;

    // 0x14152eb96: mov r8, qword ptr [r12]
    r8 = v17078;

    // 0x14152eb9e: lea rbx, [r10 + r8]
    rbx = v19669;

    // 0x14152eba2: add rbx, rdx
    rbx = v19682;

    // 0x14152ebab: mov rcx, qword ptr [r12 + 8]
    rcx = v16809;

    // 0x14152ebb4: mov rsi, qword ptr [r12 + 0x48]
    rsi = v17000;

    // 0x14152ebb9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v17773;

    // 0x14152ebc5: mov r15, qword ptr [r12 + 0x158]
    r15 = v18426;

    // 0x14152ebcd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v11692;

    // 0x14152ebec: xor rdi, r13
    rdi = v19753;

    // 0x14152ebf3: mov rcx, rdi
    rcx = v19762;

    // 0x14152ebfa: mov r11, rdi
    r11 = v19762;

    // 0x14152ec0e: mov rax, r11
    rax = v19802;

    // 0x14152ec11: sub rax, r10
    rax = v19809;

    // 0x14152ec14: sub rax, rdx
    rax = v19811;

    // 0x14152ec24: mov r10, qword ptr [rbp - 0x10]
    r10 = v18769;

    // 0x14152ec33: add rdx, rbx
    rdx = v19684;

    // 0x14152ec36: mov rax, r15
    rax = v19734;

    // 0x14152ec39: sub rax, r14
    rax = t308;

    // 0x14152ec40: mov rcx, qword ptr [rax + r14]
    rcx = v19221;

    // 0x14152ec44: sub rsi, r15
    rsi = t309;

    // 0x14152ec65: mov r9, rcx
    r9 = v19883;

    // 0x14152ec77: mov r8, r9
    r8 = v19957;

    // 0x14152ec7e: or rsi, r8
    rsi = v19905;

    // 0x14152ec81: mov r8, rcx
    r8 = v19883;

    // 0x14152ecb1: add rsi, rdi
    rsi = v20032;

    // 0x14152ecce: mov r15, qword ptr [rbp - 0x30]
    r15 = v19390;

    // 0x14152ece0: sub rsi, rdx
    rsi = v20090;

    // 0x14152ece3: mov r8, qword ptr [rbp - 0x28]
    r8 = v19637;

    // 0x14152eceb: sub r11, rdx
    r11 = v19802;

    // 0x14152ecee: sub r11, rsi
    r11 = v20106;

    // 0x14152ecfe: mov rbx, qword ptr [rbp - 0x18]
    rbx = v19839;

    // 0x14152ed06: or rbx, r8
    rbx = v20100;

    // 0x14152ed09: mov r8, rax
    r8 = v19897;

    // 0x14152ed0c: mov r9, qword ptr [rbp - 0x38]
    r9 = v19706;

    // 0x14152ed10: sub r8, r9
    r8 = t310;

    // 0x14152ed17: add r8, r9
    r8 = v20147;

    // 0x14152ed2d: mov r14, qword ptr [rbp - 0x58]
    r14 = v19206;

    // 0x14152ed35: mov r10, r15
    r10 = v20084;

    // 0x14152ed4a: add r11, r9
    r11 = v20186;

    // 0x14152ed5f: add r10, r9
    r10 = v20212;

    // 0x14152ed66: add r10, r11
    r10 = v20202;

    // 0x14152ed6e: mov r8, qword ptr [rbp - 8]
    r8 = v18737;

    // 0x14152ed83: or r8, rcx
    r8 = v20269;

    // 0x14152ed86: mov rcx, r15
    rcx = v20084;

    // 0x14152ed89: mov r11, qword ptr [rbp - 0x48]
    r11 = v19721;

    // 0x14152edb4: add rcx, r11
    rcx = v20280;

    // 0x14152edb7: sub r10, r11
    r10 = t311;

    // 0x14152edba: add r9, r10
    r9 = v20317;

    // 0x14152edc1: add r9, rcx
    r9 = v20309;

    // 0x14152eddf: add rcx, qword ptr [rbp - 0x60]
    rcx = v18942;

    // 0x14152edeb: or rbx, r15
    rbx = v20084;

    // 0x14152edee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18735;

    // 0x14152edf2: sub rcx, rax
    rcx = v20392;

    // 0x14152edf9: add rcx, rax
    rcx = v19897;

    // 0x14152ee04: add rdx, qword ptr [rbp - 0x50]
    rdx = v19669;

    // 0x14152ee08: add rdx, rsi
    rdx = v20425;

    // 0x14152ee18: add rax, rdi
    rax = v20443;

    // 0x14152ee3b: add rcx, rax
    rcx = v20476;

    // 0x14152ee46: pop rbp
    rbp = v18695;

    // 0x14152e87d: mov rbp, rsp
    rbp = v20507;

    // 0x14152e884: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v20366;

    // 0x14152e890: mov rdx, qword ptr [r12 + 0x100]
    rdx = v20406;

    // 0x14152e898: mov rcx, qword ptr [r12 + 0x198]
    rcx = v20451;

    // 0x14152e8b7: mov r10, rdi
    r10 = v20574;

    // 0x14152e8ca: mov rcx, rdx
    rcx = v20542;

    // 0x14152e8cd: mov rdi, rdx
    rdi = v20542;

    // 0x14152e8ea: or r13, rcx
    r13 = v20591;

    // 0x14152e8ed: mov rcx, rdi
    rcx = v20600;

    // 0x14152e914: add r13, rax
    r13 = v20713;

    // 0x14152e92f: mov rsi, rax
    rsi = v20731;

    // 0x14152e932: mov r9, rax
    r9 = v20731;

    // 0x14152e935: xor rsi, rdx
    rsi = v20735;

    // 0x14152e93c: mov rcx, rsi
    rcx = v20748;

    // 0x14152e943: mov rax, rsi
    rax = v20748;

    // 0x14152e957: mov r8, r9
    r8 = v20739;

    // 0x14152e95a: xor r8, rdi
    r8 = v20777;

    // 0x14152e961: mov rcx, r8
    rcx = v20788;

    // 0x14152e968: mov r11, r8
    r11 = v20788;

    // 0x14152e980: mov rbx, r11
    rbx = v20835;

    // 0x14152e98d: mov rdi, r9
    rdi = v20739;

    // 0x14152e990: xor rdi, rsi
    rdi = v20841;

    // 0x14152e997: mov rcx, rdi
    rcx = v20852;

    // 0x14152e99e: mov rdx, rdi
    rdx = v20852;

    // 0x14152e9bc: mov rdi, r9
    rdi = v20739;

    // 0x14152e9c3: xor rdi, rsi
    rdi = v20899;

    // 0x14152e9ca: mov rcx, rdi
    rcx = v20921;

    // 0x14152e9d1: mov r8, rdi
    r8 = v20921;

    // 0x14152e9ff: imul r13, r10
    r13 = v20721;

    // 0x14152ea03: mov r15, r10
    r15 = v20576;

    // 0x14152ea0a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v20232;

    // 0x14152ea47: mov rdi, r9
    rdi = v20739;

    // 0x14152ea4a: xor rdi, rsi
    rdi = v21066;

    // 0x14152ea51: mov rcx, rdi
    rcx = v21077;

    // 0x14152ea58: mov r8, rdi
    r8 = v21077;

    // 0x14152ea7e: mov r9, rcx
    r9 = v21141;

    // 0x14152ea81: mov rdi, qword ptr [r12 + 0x30]
    rdi = v16835;

    // 0x14152ea90: mov r8, rdi
    r8 = v21145;

    // 0x14152ea93: xor r8, rax
    r8 = v21147;

    // 0x14152ea9a: mov rcx, r8
    rcx = v21158;

    // 0x14152eaa1: mov rsi, r8
    rsi = v21158;

    // 0x14152eaae: mov r14, r9
    r14 = v21187;

    // 0x14152eac6: mov r8, rdi
    r8 = v21145;

    // 0x14152eac9: xor r8, rdx
    r8 = v21218;

    // 0x14152ead0: mov rcx, r8
    rcx = v21229;

    // 0x14152ead7: mov rax, r8
    rax = v21229;

    // 0x14152eb02: mov r9, rdi
    r9 = v21145;

    // 0x14152eb05: xor r9, r8
    r9 = v21285;

    // 0x14152eb0c: mov rcx, r9
    rcx = v21296;

    // 0x14152eb13: mov rsi, r9
    rsi = v21296;

    // 0x14152eb31: mov r9, rdi
    r9 = v21145;

    // 0x14152eb34: xor r9, r8
    r9 = v21343;

    // 0x14152eb3b: mov rcx, r9
    rcx = v21354;

    // 0x14152eb42: mov rbx, r9
    rbx = v21354;

    // 0x14152eb77: mov rdx, qword ptr [rbp - 8]
    rdx = v20544;

    // 0x14152eb8f: sub rdx, r10
    rdx = v21452;

    // 0x14152eb92: imul rdx, r8
    rdx = v21454;

    // 0x14152eb96: mov r8, qword ptr [r12]
    r8 = v19861;

    // 0x14152eb9e: lea rbx, [r10 + r8]
    rbx = v21466;

    // 0x14152ebab: mov rcx, qword ptr [r12 + 8]
    rcx = v20161;

    // 0x14152ebb4: mov rsi, qword ptr [r12 + 0x48]
    rsi = v17000;

    // 0x14152ebb9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v20337;

    // 0x14152ebc5: mov r15, qword ptr [r12 + 0x158]
    r15 = v18426;

    // 0x14152ebcd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v11692;

    // 0x14152ebec: xor rdi, r13
    rdi = v21550;

    // 0x14152ebf3: mov rcx, rdi
    rcx = v21559;

    // 0x14152ebfa: mov r11, rdi
    r11 = v21559;

    // 0x14152ec0e: mov rax, r11
    rax = v21599;

    // 0x14152ec11: sub rax, r10
    rax = v21606;

    // 0x14152ec24: mov r10, qword ptr [rbp - 0x10]
    r10 = v20576;

    // 0x14152ec33: add rdx, rbx
    rdx = v21481;

    // 0x14152ec36: mov rax, r15
    rax = v21531;

    // 0x14152ec39: sub rax, r14
    rax = t312;

    // 0x14152ec3c: imul rax, r10
    rax = v21668;

    // 0x14152ec44: sub rsi, r15
    rsi = t313;

    // 0x14152ec47: imul rsi, r10
    rsi = v21682;

    // 0x14152ec4b: mov rax, qword ptr [rsi + r15]
    rax = t314;

    // 0x14152ec65: mov r9, rcx
    r9 = v21680;

    // 0x14152ec77: mov r8, r9
    r8 = v21754;

    // 0x14152ec7e: or rsi, r8
    rsi = v21702;

    // 0x14152ec81: mov r8, rcx
    r8 = v21680;

    // 0x14152ecb1: add rsi, rdi
    rsi = v21829;

    // 0x14152ecb4: imul rsi, r10
    rsi = v21837;

    // 0x14152ecce: mov r15, qword ptr [rbp - 0x30]
    r15 = v21187;

    // 0x14152ece0: sub rsi, rdx
    rsi = v21887;

    // 0x14152ece3: mov r8, qword ptr [rbp - 0x28]
    r8 = v21434;

    // 0x14152ece7: imul rsi, r8
    rsi = v21889;

    // 0x14152eceb: sub r11, rdx
    r11 = v21599;

    // 0x14152ecfe: mov rbx, qword ptr [rbp - 0x18]
    rbx = v21636;

    // 0x14152ed06: or rbx, r8
    rbx = v21897;

    // 0x14152ed09: mov r8, rax
    r8 = v21694;

    // 0x14152ed0c: mov r9, qword ptr [rbp - 0x38]
    r9 = v21503;

    // 0x14152ed10: sub r8, r9
    r8 = t315;

    // 0x14152ed13: imul r8, rbx
    r8 = v21946;

    // 0x14152ed17: add r8, r9
    r8 = t316;

    // 0x14152ed2d: mov r14, qword ptr [rbp - 0x58]
    r14 = v21003;

    // 0x14152ed35: mov r10, r15
    r10 = v21881;

    // 0x14152ed4a: add r11, r9
    r11 = v21983;

    // 0x14152ed5f: add r10, r9
    r10 = v22009;

    // 0x14152ed66: add r10, r11
    r10 = v21999;

    // 0x14152ed6e: mov r8, qword ptr [rbp - 8]
    r8 = v20544;

    // 0x14152ed83: or r8, rcx
    r8 = v22066;

    // 0x14152ed86: mov rcx, r15
    rcx = v21881;

    // 0x14152ed89: mov r11, qword ptr [rbp - 0x48]
    r11 = v21518;

    // 0x14152edb0: imul r10, r8
    r10 = v22095;

    // 0x14152edb4: add rcx, r11
    rcx = v22077;

    // 0x14152edb7: sub r10, r11
    r10 = t317;

    // 0x14152edba: add r9, r10
    r9 = v22114;

    // 0x14152edbd: imul r9, rbx
    r9 = v22122;

    // 0x14152edc1: add r9, rcx
    r9 = t318;

    // 0x14152eddf: add rcx, qword ptr [rbp - 0x60]
    rcx = v20739;

    // 0x14152edeb: or rbx, r15
    rbx = v21935;

    // 0x14152edee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v20542;

    // 0x14152edf2: sub rcx, rax
    rcx = t319;

    // 0x14152edf5: imul rcx, rbx
    rcx = v22191;

    // 0x14152edf9: add rcx, rax
    rcx = t320;

    // 0x14152ee04: add rdx, qword ptr [rbp - 0x50]
    rdx = v21466;

    // 0x14152ee18: add rax, rdi
    rax = v22240;

    // 0x14152ee2d: imul rax, rbx
    rax = v22267;

    // 0x14152ee46: pop rbp
    rbp = v20502;

    // 0x1418023e8: mov rbp, rsp
    rbp = v22304;

    // 0x1418023eb: sub rsp, 0x1a0
    rsp = 0x7fff001fec90;

    // 0x1418023f2: mov r8, qword ptr [r12 + 0x50]
    r8 = v22029;

    // 0x1418023fb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v11617;

    // 0x141802407: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v22163;

    // 0x141802416: mov rdi, qword ptr [r12 + 0x100]
    rdi = v22203;

    // 0x141802428: mov rcx, rdi
    rcx = v22365;

    // 0x14180242b: and rcx, rax
    rcx = t321;

    // 0x14180242e: lea rdx, [rdi + r8]
    rdx = v22365;

    // 0x141802432: and rdx, rax
    rdx = t322;

    // 0x141802435: mov rax, r8
    rax = v22326;

    // 0x14180243c: shr rdi, 0x26
    rdi = t323;

    // 0x141802443: adc edi, eax
    rdi = t324;

    // 0x141802445: mov rbx, qword ptr [r12 + 0x198]
    rbx = v22248;

    // 0x14180244d: shl rdi, 0x26
    rdi = t325;

    // 0x141802451: or rdi, rdx
    rdi = t326;

    // 0x141802477: mov r8, rdx
    r8 = v22467;

    // 0x141802492: mov rcx, r9
    rcx = v22339;

    // 0x1418024ba: mov rsi, r13
    rsi = v22532;

    // 0x1418024bd: xor rsi, rax
    rsi = v22534;

    // 0x1418024c4: mov rcx, rsi
    rcx = v22545;

    // 0x1418024cb: mov r9, rsi
    r9 = v22545;

    // 0x1418024df: mov r11, r13
    r11 = v22532;

    // 0x1418024e2: xor r11, r10
    r11 = v22574;

    // 0x1418024e9: mov rcx, r11
    rcx = v22585;

    // 0x1418024f0: mov r14, r11
    r14 = v22585;

    // 0x14180250f: sub r10, rdi
    r10 = t327;

    // 0x141802512: imul r10, r8
    r10 = v22638;

    // 0x141802524: mov r8, r14
    r8 = v22632;

    // 0x14180254a: mov r14, r13
    r14 = v22532;

    // 0x141802551: xor r14, rsi
    r14 = v22705;

    // 0x141802558: mov rcx, r14
    rcx = v22727;

    // 0x14180255f: mov r9, r14
    r9 = v22727;

    // 0x141802569: mov rcx, qword ptr [r12]
    rcx = v21658;

    // 0x141802574: mov rcx, qword ptr [r12 + 8]
    rcx = v21958;

    // 0x14180257d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v16835;

    // 0x141802589: mov rcx, qword ptr [r12 + 0x48]
    rcx = v17000;

    // 0x141802592: mov rcx, qword ptr [r12 + 0x88]
    rcx = v17367;

    // 0x1418025a1: mov r15, qword ptr [r12 + 0xc0]
    r15 = v11692;

    // 0x1418025b0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17402;

    // 0x1418025bf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v22134;

    // 0x1418025cb: mov rcx, qword ptr [r12 + 0x120]
    rcx = v18351;

    // 0x1418025da: mov rcx, qword ptr [r12 + 0x128]
    rcx = v18370;

    // 0x1418025e9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v18391;

    // 0x1418025f8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v18426;

    // 0x141802607: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18457;

    // 0x141802656: xor r13, rax
    r13 = v23003;

    // 0x14180265d: mov rcx, r13
    rcx = v23012;

    // 0x141802664: mov r10, r13
    r10 = v23012;

    // 0x1418026b2: sub rax, rdx
    rax = v23124;

    // 0x1418026c9: add rdx, rax
    rdx = v23150;

    // 0x1418026cc: mov r8, qword ptr [rbp - 8]
    r8 = v22467;

    // 0x1418026d0: imul rcx, r8
    rcx = v23142;

    // 0x1418026e7: mov rdi, rsi
    rdi = v23183;

    // 0x1418026f1: mov rax, r10
    rax = v23187;

    // 0x141802737: imul r9, r8
    r9 = v23251;

    // 0x141802757: mov rdx, r10
    rdx = v23187;

    // 0x14180275a: mov r8, qword ptr [rbp - 0x50]
    r8 = v22339;

    // 0x14180275e: sub rdx, r8
    rdx = 0xfffffffffffffd80;

    // 0x141802761: mov rcx, rdx
    rcx = v23320;

    // 0x14180277a: movzx r9d, cl
    r9 = 0x0;

    // 0x141802785: add rax, rsi
    rax = v23363;

    // 0x1418027aa: mov rcx, rdx
    rcx = v23320;

    // 0x1418027c4: add rax, rsi
    rax = v23427;

    // 0x1418027e9: mov rcx, rdx
    rcx = v23320;

    // 0x141802803: add rax, rsi
    rax = v23491;

    // 0x141802828: mov rcx, rdx
    rcx = v23320;

    // 0x141802842: add rax, rsi
    rax = v23555;

    // 0x141802867: mov rcx, rdx
    rcx = v23320;

    // 0x141802881: add rax, rsi
    rax = v23619;

    // 0x1418028a6: mov rcx, rdx
    rcx = v23320;

    // 0x1418028cd: seta r15b
    r15 = 0x0;

    // 0x1418028e1: sub rcx, rsi
    rcx = v23711;

    // 0x1418028f4: add rax, rsi
    rax = v23737;

    // 0x1418028fb: add rax, r10
    rax = v23745;

    // 0x141802908: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x141802916: imul r11, qword ptr [rbp - 0x18]
    r11 = t328;

    // 0x14180291b: movabs rcx, 0x3ffffffffff
    rcx = 0x3ffffffffff;

    // 0x141802925: mov rax, r11
    rax = v23771;

    // 0x141802928: and rax, rcx
    rax = t329;

    // 0x14180292b: lea rsi, [rdi + r11]
    rsi = v23771;

    // 0x14180292f: and rsi, rcx
    rsi = t330;

    // 0x141802932: mov r14, rdi
    r14 = v23767;

    // 0x141802940: mov r10, r11
    r10 = v23771;

    // 0x141802943: mov r13, r11
    r13 = v23771;

    // 0x141802946: shr r10, 0x2a
    r10 = t331;

    // 0x14180294a: add r14d, r10d
    r14 = t332;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c800f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b8464: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b8475: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c67d4f: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c67d5e: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x57;
    *(uint8_t*)0x7fff001fec8e = 0xc1;
    *(uint8_t*)0x7fff001fec8d = 0x4f;
    *(uint8_t*)0x7fff001fec8c = 0x42;
    *(uint8_t*)0x7fff001fec8b = 0x77;
    *(uint8_t*)0x7fff001fec8a = 0x25;
    *(uint8_t*)0x7fff001fec89 = 0xd;
    *(uint64_t*)0x7fff001fec88 = v2792;

    // 0x141c67d6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t417;
    *(uint8_t*)0x7fff001fedb6 = t418;
    *(uint8_t*)0x7fff001fedb5 = t419;
    *(uint8_t*)0x7fff001fedb4 = t420;
    *(uint8_t*)0x7fff001fedb3 = t421;
    *(uint8_t*)0x7fff001fedb2 = t422;
    *(uint8_t*)0x7fff001fedb1 = t423;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141c67d73: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t424;
    *(uint8_t*)0x7fff001fedbe = t425;
    *(uint8_t*)0x7fff001fedbd = t426;
    *(uint8_t*)0x7fff001fedbc = t427;
    *(uint8_t*)0x7fff001fedbb = t428;
    *(uint8_t*)0x7fff001fedba = t429;
    *(uint8_t*)0x7fff001fedb9 = t430;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x141c67d7c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141c67d88: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t431;
    *(uint8_t*)0x7fff001fed36 = t432;
    *(uint8_t*)0x7fff001fed35 = t433;
    *(uint8_t*)0x7fff001fed34 = t434;
    *(uint8_t*)0x7fff001fed33 = t435;
    *(uint8_t*)0x7fff001fed32 = t436;
    *(uint8_t*)0x7fff001fed31 = t437;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x141c67dae: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbe6ead3c72aadced;

    // 0x141c67dc2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbe6ead3c72aadcee;

    // 0x141c67dfd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x141c67e16: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2981;

    // 0x141c67e22: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t438;
    *(uint8_t*)0x7fff001fec0e = t439;
    *(uint8_t*)0x7fff001fec0d = t440;
    *(uint8_t*)0x7fff001fec0c = t441;
    *(uint8_t*)0x7fff001fec0b = t442;
    *(uint8_t*)0x7fff001fec0a = t443;
    *(uint8_t*)0x7fff001fec09 = t444;
    *(uint64_t*)0x7fff001fec08 = v2994;

    // 0x141c67e31: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3012;

    // 0x141c67e40: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t445;
    *(uint8_t*)0x7fff001fec16 = t446;
    *(uint8_t*)0x7fff001fec15 = t447;
    *(uint8_t*)0x7fff001fec14 = t448;
    *(uint8_t*)0x7fff001fec13 = t449;
    *(uint8_t*)0x7fff001fec12 = t450;
    *(uint8_t*)0x7fff001fec11 = t451;
    *(uint64_t*)0x7fff001fec10 = v3025;

    // 0x141c67e4f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3038;

    // 0x141c67e5e: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t452;
    *(uint8_t*)0x7fff001fec06 = t453;
    *(uint8_t*)0x7fff001fec05 = t454;
    *(uint8_t*)0x7fff001fec04 = t455;
    *(uint8_t*)0x7fff001fec03 = t456;
    *(uint8_t*)0x7fff001fec02 = t457;
    *(uint8_t*)0x7fff001fec01 = t458;
    *(uint64_t*)0x7fff001fec00 = v3051;

    // 0x141c67e75: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = t459;
    *(uint8_t*)0x7fff001febfe = t460;
    *(uint8_t*)0x7fff001febfd = t461;
    *(uint8_t*)0x7fff001febfc = t462;
    *(uint8_t*)0x7fff001febfb = t463;
    *(uint8_t*)0x7fff001febfa = t464;
    *(uint8_t*)0x7fff001febf9 = t465;
    *(uint64_t*)0x7fff001febf8 = v3066;

    // 0x141c67e84: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v3079;

    // 0x141c67e90: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v3092;

    // 0x141c67e9f: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v3105;

    // 0x141c67eae: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t473;
    *(uint8_t*)0x7fff001febf6 = t474;
    *(uint8_t*)0x7fff001febf5 = t475;
    *(uint8_t*)0x7fff001febf4 = t476;
    *(uint8_t*)0x7fff001febf3 = t477;
    *(uint8_t*)0x7fff001febf2 = t478;
    *(uint8_t*)0x7fff001febf1 = t479;
    *(uint64_t*)0x7fff001febf0 = v3118;

    // 0x141c67ec9: mov qword ptr [rbp - 0x158], rbx
    *(uint64_t*)0x7fff001fecd8 = v3135;

    // 0x141c67f6f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3244;

    // 0x141c67fae: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3395;

    // 0x141c67fc9: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3426;

    // 0x141c67fdd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3446;

    // 0x141c67fe7: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t480;
    *(uint8_t*)0x7fff001fed46 = t481;
    *(uint8_t*)0x7fff001fed45 = t482;
    *(uint8_t*)0x7fff001fed44 = t483;
    *(uint8_t*)0x7fff001fed43 = t484;
    *(uint8_t*)0x7fff001fed42 = t485;
    *(uint8_t*)0x7fff001fed41 = t486;
    *(uint64_t*)0x7fff001fed40 = v3465;

    // 0x141c6800e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3517;

    // 0x141c6808e: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v3150;

    // 0x141c680b7: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3633;

    // 0x141c680d3: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3760;

    // 0x141c68117: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3838;

    // 0x141c68128: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3860;

    // 0x141c6812f: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3878;

    // 0x141c68141: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t487;
    *(uint8_t*)0x7fff001fecb6 = t488;
    *(uint8_t*)0x7fff001fecb5 = t489;
    *(uint8_t*)0x7fff001fecb4 = t490;
    *(uint8_t*)0x7fff001fecb3 = t491;
    *(uint8_t*)0x7fff001fecb2 = t492;
    *(uint8_t*)0x7fff001fecb1 = t493;
    *(uint64_t*)0x7fff001fecb0 = v3064;

    // 0x141c68176: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3978;

    // 0x141c68194: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v4004;

    // 0x141c681a4: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v4025;

    // 0x141c681f6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4104;

    // 0x141c68281: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4208;

    // 0x141c6829f: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v4144;

    // 0x141c682d5: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v2899;

    // 0x141c68322: mov qword ptr [rbp - 0x170], r12
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x141c6834d: movups xmmword ptr [rcx + r14], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0xb90033a93d6935f6;

    // 0x141c68378: mov dword ptr [rdx + r14], r13d
    *(uint32_t*)0x7fff001fecf0 = 0xaa9bdfa;

    // 0x141c6837c: mov word ptr [rax + r14], r10w
    *(uint16_t*)0x7fff001fecf0 = 0x4206;

    // 0x141c68396: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c683ab: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4587;

    // 0x141c683cf: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4637;

    // 0x141c6840e: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v4627;

    // 0x141c684ef: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c684f8: mov dword ptr [rbp - 0x128], edx
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x141c6850e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4875;

    // 0x141c68537: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v4943;

    // 0x141c6854a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c68552: mov dword ptr [rbp - 0x124], edx
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x141c68598: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c6859e: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v5169;

    // 0x141c685a8: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4934;

    // 0x141c685c2: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5213;

    // 0x141c68682: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v5283;

    // 0x141c686ab: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5400;

    // 0x141c686c4: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x96;
    *(uint8_t*)0x7fff001fec26 = 0x6c;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0x38;
    *(uint8_t*)0x7fff001fec23 = 0xed;
    *(uint8_t*)0x7fff001fec22 = 0x5b;
    *(uint8_t*)0x7fff001fec21 = 0xff;
    *(uint64_t*)0x7fff001fec20 = v5509;

    // 0x141c686d1: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141c68715: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x9e;
    *(uint8_t*)0x7fff001fec2e = 0x8c;
    *(uint8_t*)0x7fff001fec2d = 0x6f;
    *(uint8_t*)0x7fff001fec2c = 0xe1;
    *(uint8_t*)0x7fff001fec2b = 0x5e;
    *(uint8_t*)0x7fff001fec2a = 0x3c;
    *(uint8_t*)0x7fff001fec29 = 0xa8;
    *(uint64_t*)0x7fff001fec28 = v5605;

    // 0x141c68721: mov dword ptr [rbp - 0x11c], ecx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x141c6873c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5654;

    // 0x141c687f0: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x3c;
    *(uint8_t*)0x7fff001fec3e = 0x63;
    *(uint8_t*)0x7fff001fec3d = 0xbc;
    *(uint8_t*)0x7fff001fec3c = 0xa2;
    *(uint8_t*)0x7fff001fec3b = 0x22;
    *(uint8_t*)0x7fff001fec3a = 0x27;
    *(uint8_t*)0x7fff001fec39 = 0x49;
    *(uint64_t*)0x7fff001fec38 = v5852;

    // 0x141c687fc: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141c6880f: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5736;

    // 0x141c68848: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0xba;
    *(uint8_t*)0x7fff001fec46 = 0xf0;
    *(uint8_t*)0x7fff001fec45 = 0xca;
    *(uint8_t*)0x7fff001fec44 = 0xbf;
    *(uint8_t*)0x7fff001fec43 = 0x71;
    *(uint8_t*)0x7fff001fec42 = 0xec;
    *(uint8_t*)0x7fff001fec41 = 0x9c;
    *(uint64_t*)0x7fff001fec40 = v5959;

    // 0x141c68853: mov qword ptr [rbp - 0x200], r15
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5977;

    // 0x141c68899: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x75;
    *(uint8_t*)0x7fff001fec4e = 0x76;
    *(uint8_t*)0x7fff001fec4d = 0xc4;
    *(uint8_t*)0x7fff001fec4c = 0x53;
    *(uint8_t*)0x7fff001fec4b = 0x9b;
    *(uint8_t*)0x7fff001fec4a = 0x77;
    *(uint8_t*)0x7fff001fec49 = 0x46;
    *(uint64_t*)0x7fff001fec48 = v6057;

    // 0x141c688a8: mov dword ptr [rbp - 0x114], eax
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141c688b7: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v6086;

    // 0x141c688e5: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fecf0 = v6147;

    // 0x141c6894f: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141c68966: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6283;

    // 0x141c68971: mov dword ptr [rbp - 0x10c], ebx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141c6897d: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x118;

    // 0x141c68995: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6360;

    // 0x141c6899c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c68a26: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0xf0;
    *(uint8_t*)0x7fff001fec56 = 0x8b;
    *(uint8_t*)0x7fff001fec55 = 0x1a;
    *(uint8_t*)0x7fff001fec54 = 0x9a;
    *(uint8_t*)0x7fff001fec53 = 0xf5;
    *(uint8_t*)0x7fff001fec52 = 0xda;
    *(uint8_t*)0x7fff001fec51 = 0x5e;
    *(uint64_t*)0x7fff001fec50 = v6549;

    // 0x141c68a89: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x40;
    *(uint8_t*)0x7fff001fec6a = 0x27;
    *(uint8_t*)0x7fff001fec69 = 0xbf;
    *(uint64_t*)0x7fff001fec68 = v6658;

    // 0x141c68aca: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v6730;

    // 0x141c68ad5: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6748;

    // 0x141c68aeb: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v3395;

    // 0x141c68b21: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6832;

    // 0x141c68b82: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v6953;

    // 0x141c68b8f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6973;

    // 0x141c68bf4: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v7086;

    // 0x141c68c06: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v7106;

    // 0x141c68c57: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v7215;

    // 0x141c68c6c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7235;

    // 0x141c68cc0: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v7354;

    // 0x141c68cd5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7374;

    // 0x141c68d26: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7502;

    // 0x141c68d2d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7526;

    // 0x141c68d6c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v7625;

    // 0x141c68d76: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7645;

    // 0x141c68d83: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7665;

    // 0x141c68d91: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t494;
    *(uint8_t*)0x7fff001fec7e = t495;
    *(uint8_t*)0x7fff001fec7d = t496;
    *(uint8_t*)0x7fff001fec7c = t497;
    *(uint8_t*)0x7fff001fec7b = t498;
    *(uint8_t*)0x7fff001fec7a = t499;
    *(uint8_t*)0x7fff001fec79 = t500;
    *(uint64_t*)0x7fff001fec78 = v7695;

    // 0x141c68dbd: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141c68dc9: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7750;

    // 0x141c68f35: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141c68f3c: cmp rdi, rdx
    *(bytes<0>*)<sym> = v8189;

    // 0x141c68fc0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8448;

    // 0x141c69004: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v8502;

    // 0x141c6900f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8551;

    // 0x141c6905c: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v8657;

    // 0x141c69073: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8678;

    // 0x141c69098: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v8731;

    // 0x141c69228: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9210;

    // 0x141c69250: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v9261;

    // 0x141c692b0: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9392;

    // 0x141c692f4: add qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9452;

    // 0x141c69306: cmp eax, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x120;

    // 0x141c6932b: mov qword ptr [r13 + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xbf;
    *(uint64_t*)0x7fff001ff008 = v9502;

    // 0x141c69339: cmp edx, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c693f7: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v9741;

    // 0x141c69401: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v9754;

    // 0x141c6940c: mov qword ptr [rax + 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v9767;

    // 0x141c69414: mov qword ptr [rax + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v9780;

    // 0x141c6941f: mov qword ptr [rax + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v9793;

    // 0x141c69423: mov qword ptr [rax + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t508;
    *(uint8_t*)0x7fff001feece = t509;
    *(uint8_t*)0x7fff001feecd = t510;
    *(uint8_t*)0x7fff001feecc = t511;
    *(uint8_t*)0x7fff001feecb = t512;
    *(uint8_t*)0x7fff001feeca = t513;
    *(uint8_t*)0x7fff001feec9 = t514;
    *(uint64_t*)0x7fff001feec8 = v9232;

    // 0x141c6942a: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v9306;

    // 0x141c694f9: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t522;
    *(uint8_t*)0x7fff001fedee = t523;
    *(uint8_t*)0x7fff001feded = t524;
    *(uint8_t*)0x7fff001fedec = t525;
    *(uint8_t*)0x7fff001fedeb = t526;
    *(uint8_t*)0x7fff001fedea = t527;
    *(uint8_t*)0x7fff001fede9 = t528;
    *(uint64_t*)0x7fff001fede8 = v10061;

    // 0x141c6956c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10187;

    // 0x141c6957d: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v10211;

    // 0x141c69641: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v10419;

    // 0x141c69659: mov qword ptr [r8 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10454;

    // 0x141c6974d: mov qword ptr [r8 + 0xf8], r15
    *(uint64_t*)0x7fff001fef38 = v9674;

    // 0x141c69760: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t529;
    *(uint8_t*)0x7fff001fef46 = t530;
    *(uint8_t*)0x7fff001fef45 = t531;
    *(uint8_t*)0x7fff001fef44 = t532;
    *(uint8_t*)0x7fff001fef43 = t533;
    *(uint8_t*)0x7fff001fef42 = t534;
    *(uint8_t*)0x7fff001fef41 = t535;
    *(uint64_t*)0x7fff001fef40 = v10753;

    // 0x141c6976d: mov qword ptr [r8 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v10053;

    // 0x141c69774: mov qword ptr [r8 + 0x168], r14
    *(uint64_t*)0x7fff001fefa8 = v10774;

    // 0x141c6977b: mov qword ptr [r8 + 0x160], r9
    *(uint64_t*)0x7fff001fefa0 = v10766;

    // 0x141c697d9: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v10911;

    // 0x141c69886: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11098;

    // 0x1404351ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x1404351f0;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x14027bf80: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404351f8: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x1404351fd;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t554;
    *(uint8_t*)0x7fff001fee4a = t555;
    *(uint8_t*)0x7fff001fee49 = t556;
    *(uint64_t*)0x7fff001fee48 = v11263;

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
    *(uint64_t*)0x7fff001fee70 = v11269;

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
    *(uint64_t*)0x7fff001fee88 = v11273;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint64_t*)0x7fff001fee90 = v11275;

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
    *(uint8_t*)0x7fff001feecf = t557;
    *(uint8_t*)0x7fff001feece = t558;
    *(uint8_t*)0x7fff001feecd = t559;
    *(uint8_t*)0x7fff001feecc = t560;
    *(uint8_t*)0x7fff001feecb = t561;
    *(uint8_t*)0x7fff001feeca = t562;
    *(uint8_t*)0x7fff001feec9 = t563;
    *(uint64_t*)0x7fff001feec8 = v11283;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t564;
    *(uint8_t*)0x7fff001fee36 = t565;
    *(uint8_t*)0x7fff001fee35 = t566;
    *(uint8_t*)0x7fff001fee34 = t567;
    *(uint8_t*)0x7fff001fee33 = t568;
    *(uint8_t*)0x7fff001fee32 = t569;
    *(uint8_t*)0x7fff001fee31 = t570;
    *(uint64_t*)0x7fff001fee30 = v11341;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11569;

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
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v11583;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11617;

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
    *(uint8_t*)0x7fff001fee2f = t578;
    *(uint8_t*)0x7fff001fee2e = t579;
    *(uint8_t*)0x7fff001fee2d = t580;
    *(uint8_t*)0x7fff001fee2c = t581;
    *(uint8_t*)0x7fff001fee2b = t582;
    *(uint8_t*)0x7fff001fee2a = t583;
    *(uint8_t*)0x7fff001fee29 = t584;
    *(uint64_t*)0x7fff001fee28 = v11630;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v11313;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v11692;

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
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v11293;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t599;
    *(uint8_t*)0x7fff001fef36 = t600;
    *(uint8_t*)0x7fff001fef35 = t601;
    *(uint8_t*)0x7fff001fef34 = t602;
    *(uint8_t*)0x7fff001fef33 = t603;
    *(uint8_t*)0x7fff001fef32 = t604;
    *(uint8_t*)0x7fff001fef31 = t605;
    *(uint64_t*)0x7fff001fef30 = v11708;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint64_t*)0x7fff001fef38 = v11297;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t606;
    *(uint8_t*)0x7fff001fef46 = t607;
    *(uint8_t*)0x7fff001fef45 = t608;
    *(uint8_t*)0x7fff001fef44 = t609;
    *(uint8_t*)0x7fff001fef43 = t610;
    *(uint8_t*)0x7fff001fef42 = t611;
    *(uint8_t*)0x7fff001fef41 = t612;
    *(uint64_t*)0x7fff001fef40 = v11299;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11301;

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
    *(uint8_t*)0x7fff001fef67 = t613;
    *(uint8_t*)0x7fff001fef66 = t614;
    *(uint8_t*)0x7fff001fef65 = t615;
    *(uint8_t*)0x7fff001fef64 = t616;
    *(uint8_t*)0x7fff001fef63 = t617;
    *(uint8_t*)0x7fff001fef62 = t618;
    *(uint8_t*)0x7fff001fef61 = t619;
    *(uint64_t*)0x7fff001fef60 = v11305;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v11307;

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
    *(uint8_t*)0x7fff001fef97 = t620;
    *(uint8_t*)0x7fff001fef96 = t621;
    *(uint8_t*)0x7fff001fef95 = t622;
    *(uint8_t*)0x7fff001fef94 = t623;
    *(uint8_t*)0x7fff001fef93 = t624;
    *(uint8_t*)0x7fff001fef92 = t625;
    *(uint8_t*)0x7fff001fef91 = t626;
    *(uint64_t*)0x7fff001fef90 = v11705;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t627;
    *(uint8_t*)0x7fff001fef9e = t628;
    *(uint8_t*)0x7fff001fef9d = t629;
    *(uint8_t*)0x7fff001fef9c = t630;
    *(uint8_t*)0x7fff001fef9b = t631;
    *(uint8_t*)0x7fff001fef9a = t632;
    *(uint8_t*)0x7fff001fef99 = t633;
    *(uint64_t*)0x7fff001fef98 = v11315;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v11319;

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

    // 0x140435207: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11979;

    // 0x1414e9d34: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12012;

    // 0x1414e9d45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12033;

    // 0x1418023e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t613;
    *(uint8_t*)0x7fff001fee36 = t614;
    *(uint8_t*)0x7fff001fee35 = t615;
    *(uint8_t*)0x7fff001fee34 = t616;
    *(uint8_t*)0x7fff001fee33 = t617;
    *(uint8_t*)0x7fff001fee32 = t618;
    *(uint8_t*)0x7fff001fee31 = t619;
    *(uint64_t*)0x7fff001fee30 = v11305;

    // 0x1418023f7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v12094;

    // 0x141802403: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v12107;

    // 0x14180240f: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v12120;

    // 0x141802440: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141802443: adc edi, eax
    *(bytes<0>*)<sym> = t641;

    // 0x14180245e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf62d174c288ad519;

    // 0x141802471: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf62d174c288ad51a;

    // 0x14180247a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v12235;

    // 0x141802498: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12263;

    // 0x141802539: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v12460;

    // 0x14180254d: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v12300;

    // 0x14180256d: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v12524;

    // 0x141802579: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t642;
    *(uint8_t*)0x7fff001fee1e = t643;
    *(uint8_t*)0x7fff001fee1d = t644;
    *(uint8_t*)0x7fff001fee1c = t645;
    *(uint8_t*)0x7fff001fee1b = t646;
    *(uint8_t*)0x7fff001fee1a = t647;
    *(uint8_t*)0x7fff001fee19 = t648;
    *(uint64_t*)0x7fff001fee18 = v12537;

    // 0x141802582: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12550;

    // 0x14180258e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v12563;

    // 0x14180259a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t649;
    *(uint8_t*)0x7fff001fed66 = t650;
    *(uint8_t*)0x7fff001fed65 = t651;
    *(uint8_t*)0x7fff001fed64 = t652;
    *(uint8_t*)0x7fff001fed63 = t653;
    *(uint8_t*)0x7fff001fed62 = t654;
    *(uint8_t*)0x7fff001fed61 = t655;
    *(uint64_t*)0x7fff001fed60 = v12576;

    // 0x1418025a9: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v12589;

    // 0x1418025b8: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t656;
    *(uint8_t*)0x7fff001fecc6 = t657;
    *(uint8_t*)0x7fff001fecc5 = t658;
    *(uint8_t*)0x7fff001fecc4 = t659;
    *(uint8_t*)0x7fff001fecc3 = t660;
    *(uint8_t*)0x7fff001fecc2 = t661;
    *(uint8_t*)0x7fff001fecc1 = t662;
    *(uint64_t*)0x7fff001fecc0 = v12602;

    // 0x1418025c7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t663;
    *(uint8_t*)0x7fff001fedbe = t664;
    *(uint8_t*)0x7fff001fedbd = t665;
    *(uint8_t*)0x7fff001fedbc = t666;
    *(uint8_t*)0x7fff001fedbb = t667;
    *(uint8_t*)0x7fff001fedba = t668;
    *(uint8_t*)0x7fff001fedb9 = t669;
    *(uint64_t*)0x7fff001fedb8 = v12615;

    // 0x1418025d3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t670;
    *(uint8_t*)0x7fff001fed46 = t671;
    *(uint8_t*)0x7fff001fed45 = t672;
    *(uint8_t*)0x7fff001fed44 = t673;
    *(uint8_t*)0x7fff001fed43 = t674;
    *(uint8_t*)0x7fff001fed42 = t675;
    *(uint8_t*)0x7fff001fed41 = t676;
    *(uint64_t*)0x7fff001fed40 = v12628;

    // 0x1418025e2: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v12641;

    // 0x1418025f1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t677;
    *(uint8_t*)0x7fff001fedae = t678;
    *(uint8_t*)0x7fff001fedad = t679;
    *(uint8_t*)0x7fff001fedac = t680;
    *(uint8_t*)0x7fff001fedab = t681;
    *(uint8_t*)0x7fff001fedaa = t682;
    *(uint8_t*)0x7fff001feda9 = t683;
    *(uint64_t*)0x7fff001feda8 = v12654;

    // 0x141802600: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t684;
    *(uint8_t*)0x7fff001fec96 = t685;
    *(uint8_t*)0x7fff001fec95 = t686;
    *(uint8_t*)0x7fff001fec94 = t687;
    *(uint8_t*)0x7fff001fec93 = t688;
    *(uint8_t*)0x7fff001fec92 = t689;
    *(uint8_t*)0x7fff001fec91 = t690;
    *(uint64_t*)0x7fff001fec90 = v12667;

    // 0x14180260f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t691;
    *(uint8_t*)0x7fff001fecae = t692;
    *(uint8_t*)0x7fff001fecad = t693;
    *(uint8_t*)0x7fff001fecac = t694;
    *(uint8_t*)0x7fff001fecab = t695;
    *(uint8_t*)0x7fff001fecaa = t696;
    *(uint8_t*)0x7fff001feca9 = t697;
    *(uint64_t*)0x7fff001feca8 = v12680;

    // 0x141802616: mov byte ptr [r10 + rdi], r11b
    *(uint8_t*)0x0 = 0x0;

    // 0x141802621: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v12442;

    // 0x14180263b: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v12742;

    // 0x141802684: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4c67764fcdd015f;

    // 0x14180268a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12844;

    // 0x141802699: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12861;

    // 0x1418026e0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe965d273b7bb24ec;

    // 0x14180273e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v12953;

    // 0x141802746: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x1b;
    *(uint8_t*)0x7fff001fed29 = 0xd;
    *(uint64_t*)0x7fff001fed28 = v13041;

    // 0x141802796: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v13149;

    // 0x1418027d5: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v13213;

    // 0x141802814: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v13277;

    // 0x141802853: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v13341;

    // 0x141802892: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v13405;

    // 0x1418028ca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb4e9e263133f63c6;

    // 0x141802935: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v13535;

    // 0x14180294a: add r14d, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x14180294d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v11975;

    // 0x141802957: cmp rax, rsi
    *(bytes<0>*)<sym> = t699;

    // 0x141802968: cmp r11, 0x14
    *(bytes<0>*)<sym> = t700;

    // 0x14180296c: adc r12d, r14d
    *(bytes<0>*)<sym> = t701;

    // 0x1418029d8: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v13468;

    // 0x1418029f1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x7b;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0x61;
    *(uint8_t*)0x7fff001fed54 = 0xb0;
    *(uint8_t*)0x7fff001fed53 = 0x2b;
    *(uint8_t*)0x7fff001fed52 = 0xc4;
    *(uint8_t*)0x7fff001fed51 = 0xe2;
    *(uint64_t*)0x7fff001fed50 = v13815;

    // 0x1418029ff: add esi, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x141802a16: cmp rax, r9
    *(bytes<0>*)<sym> = t702;

    // 0x141802a2b: cmp r10, 0x14
    *(bytes<0>*)<sym> = t703;

    // 0x141802a2f: adc r11d, esi
    *(bytes<0>*)<sym> = t704;

    // 0x141802a4e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t705;
    *(uint8_t*)0x7fff001fecd6 = t706;
    *(uint8_t*)0x7fff001fecd5 = t707;
    *(uint8_t*)0x7fff001fecd4 = t708;
    *(uint8_t*)0x7fff001fecd3 = t709;
    *(uint8_t*)0x7fff001fecd2 = t710;
    *(uint8_t*)0x7fff001fecd1 = t711;
    *(uint64_t*)0x7fff001fecd0 = v13937;

    // 0x141802a5a: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t712;

    // 0x141802a61: lea r11d, [rsi + rsi]
    *(bytes<0>*)<sym> = t713;

    // 0x141802a6c: mov r14d, r8d
    *(bytes<0>*)<sym> = t714;

    // 0x141802a7a: mov r11d, r8d
    *(bytes<0>*)<sym> = t714;

    // 0x141802a85: cmp r9b, r14b
    *(bytes<0>*)<sym> = t715;

    // 0x141802a8d: cmp r9b, al
    *(bytes<0>*)<sym> = t716;

    // 0x141802aad: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xa6;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0x35;
    *(uint8_t*)0x7fff001fed7c = 0x79;
    *(uint8_t*)0x7fff001fed7b = 0xda;
    *(uint8_t*)0x7fff001fed7a = 0x65;
    *(uint8_t*)0x7fff001fed79 = 0xce;
    *(uint64_t*)0x7fff001fed78 = v12188;

    // 0x141802b07: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v14183;

    // 0x141802b1c: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141802ba3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t717;
    *(uint8_t*)0x7fff001fed4e = t718;
    *(uint8_t*)0x7fff001fed4d = t719;
    *(uint8_t*)0x7fff001fed4c = t720;
    *(uint8_t*)0x7fff001fed4b = t721;
    *(uint8_t*)0x7fff001fed4a = t722;
    *(uint8_t*)0x7fff001fed49 = t723;
    *(uint64_t*)0x7fff001fed48 = v13884;

    // 0x141802c1a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t724;

    // 0x141802c29: and ecx, eax
    *(bytes<0>*)<sym> = t725;

    // 0x141802c2f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t726;
    *(uint8_t*)0x7fff001fedd6 = t727;
    *(uint8_t*)0x7fff001fedd5 = t728;
    *(uint8_t*)0x7fff001fedd4 = t729;
    *(uint8_t*)0x7fff001fedd3 = t730;
    *(uint8_t*)0x7fff001fedd2 = t731;
    *(uint8_t*)0x7fff001fedd1 = t732;
    *(uint64_t*)0x7fff001fedd0 = v14549;

    // 0x141802d5e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t733;
    *(uint8_t*)0x7fff001fed16 = t734;
    *(uint8_t*)0x7fff001fed15 = t735;
    *(uint8_t*)0x7fff001fed14 = t736;
    *(uint8_t*)0x7fff001fed13 = t737;
    *(uint8_t*)0x7fff001fed12 = t738;
    *(uint8_t*)0x7fff001fed11 = t739;
    *(uint64_t*)0x7fff001fed10 = v14884;

    // 0x141802d8d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14948;

    // 0x141802dcd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t740;
    *(uint8_t*)0x7fff001fed1e = t741;
    *(uint8_t*)0x7fff001fed1d = t742;
    *(uint8_t*)0x7fff001fed1c = t743;
    *(uint8_t*)0x7fff001fed1b = t744;
    *(uint8_t*)0x7fff001fed1a = t745;
    *(uint8_t*)0x7fff001fed19 = t746;
    *(uint64_t*)0x7fff001fed18 = v15021;

    // 0x141802e16: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = v7223;
    *(uint8_t*)0x7fff001fed6e = v7224;
    *(uint8_t*)0x7fff001fed6d = v7225;
    *(uint8_t*)0x7fff001fed6c = v7226;
    *(uint8_t*)0x7fff001fed6b = v7227;
    *(uint8_t*)0x7fff001fed6a = v7228;
    *(uint8_t*)0x7fff001fed69 = v7229;
    *(uint64_t*)0x7fff001fed68 = v15108;

    // 0x141802e23: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v15121;

    // 0x141802e8f: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x59;
    *(uint8_t*)0x7fff001fecf6 = 0x4b;
    *(uint8_t*)0x7fff001fecf5 = 0x8f;
    *(uint8_t*)0x7fff001fecf4 = 0x24;
    *(uint8_t*)0x7fff001fecf3 = 0x79;
    *(uint8_t*)0x7fff001fecf2 = 0x92;
    *(uint8_t*)0x7fff001fecf1 = 0xa9;
    *(uint64_t*)0x7fff001fecf0 = v15252;

    // 0x141802ead: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x4c;
    *(uint8_t*)0x7fff001fecfe = 0x97;
    *(uint8_t*)0x7fff001fecfd = 0x88;
    *(uint8_t*)0x7fff001fecfc = 0xcf;
    *(uint8_t*)0x7fff001fecfb = 0x89;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0x33;
    *(uint64_t*)0x7fff001fecf8 = v15290;

    // 0x141802ed2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v15333;

    // 0x141802f0c: mov qword ptr [r15 + rcx], r10
    *(uint8_t*)0x7fff001fed87 = 0xa3;
    *(uint8_t*)0x7fff001fed86 = 0xd3;
    *(uint8_t*)0x7fff001fed85 = 0x66;
    *(uint8_t*)0x7fff001fed84 = 0x4d;
    *(uint8_t*)0x7fff001fed83 = 0x93;
    *(uint8_t*)0x7fff001fed82 = 0xdd;
    *(uint8_t*)0x7fff001fed81 = 0x78;
    *(uint64_t*)0x7fff001fed80 = v14695;

    // 0x141802f2a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x70;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0xbc;
    *(uint8_t*)0x7fff001fed04 = 0x85;
    *(uint8_t*)0x7fff001fed03 = 0x91;
    *(uint8_t*)0x7fff001fed02 = 0x6f;
    *(uint8_t*)0x7fff001fed01 = 0x14;
    *(uint64_t*)0x7fff001fed00 = v15439;

    // 0x141802f42: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v15463;

    // 0x141802f75: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0xdf;
    *(uint8_t*)0x7fff001fecee = 0xd;
    *(uint8_t*)0x7fff001feced = 0x56;
    *(uint8_t*)0x7fff001fecec = 0x36;
    *(uint8_t*)0x7fff001feceb = 0x2;
    *(uint8_t*)0x7fff001fecea = 0x6d;
    *(uint8_t*)0x7fff001fece9 = 0x86;
    *(uint64_t*)0x7fff001fece8 = v15534;

    // 0x14180309a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15874;

    // 0x1418030da: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v15949;

    // 0x1418030eb: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v15980;

    // 0x141803214: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16324;

    // 0x14180329a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v16503;

    // 0x1418032bb: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x51;
    *(uint8_t*)0x7fff001fed0e = 0x7e;
    *(uint8_t*)0x7fff001fed0d = 0x5a;
    *(uint8_t*)0x7fff001fed0c = 0x90;
    *(uint8_t*)0x7fff001fed0b = 0x22;
    *(uint8_t*)0x7fff001fed0a = 0x6b;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v16535;

    // 0x1418032de: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16575;

    // 0x1418032f9: and esi, eax
    *(bytes<0>*)<sym> = t747;

    // 0x1418032fb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t748;
    *(uint8_t*)0x7fff001fedee = t749;
    *(uint8_t*)0x7fff001feded = t750;
    *(uint8_t*)0x7fff001fedec = t751;
    *(uint8_t*)0x7fff001fedeb = t752;
    *(uint8_t*)0x7fff001fedea = t753;
    *(uint8_t*)0x7fff001fede9 = t754;
    *(uint64_t*)0x7fff001fede8 = v16616;

    // 0x14180330a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16636;

    // 0x141803361: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t755;
    *(uint8_t*)0x7fff001fed26 = t756;
    *(uint8_t*)0x7fff001fed25 = t757;
    *(uint8_t*)0x7fff001fed24 = t758;
    *(uint8_t*)0x7fff001fed23 = t759;
    *(uint8_t*)0x7fff001fed22 = t760;
    *(uint8_t*)0x7fff001fed21 = t761;
    *(uint64_t*)0x7fff001fed20 = v16554;

    // 0x1418033f9: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v16958;

    // 0x141803400: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16803;

    // 0x141803427: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v17019;

    // 0x141803459: mov qword ptr [rcx], r12
    *(uint64_t*)0x7fff001fee40 = v17078;

    // 0x14180345c: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t762;
    *(uint8_t*)0x7fff001fee4e = t763;
    *(uint8_t*)0x7fff001fee4d = t764;
    *(uint8_t*)0x7fff001fee4c = t765;
    *(uint8_t*)0x7fff001fee4b = t766;
    *(uint8_t*)0x7fff001fee4a = t767;
    *(uint8_t*)0x7fff001fee49 = t768;
    *(uint64_t*)0x7fff001fee48 = v16809;

    // 0x141803460: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v16835;

    // 0x141803464: mov qword ptr [rcx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t769;
    *(uint8_t*)0x7fff001fee8e = t770;
    *(uint8_t*)0x7fff001fee8d = t771;
    *(uint8_t*)0x7fff001fee8c = t772;
    *(uint8_t*)0x7fff001fee8b = t773;
    *(uint8_t*)0x7fff001fee8a = t774;
    *(uint8_t*)0x7fff001fee89 = t775;
    *(uint64_t*)0x7fff001fee88 = v17000;

    // 0x1418034af: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v16892;

    // 0x1418034c6: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t776;
    *(uint8_t*)0x7fff001fedae = t777;
    *(uint8_t*)0x7fff001fedad = t778;
    *(uint8_t*)0x7fff001fedac = t779;
    *(uint8_t*)0x7fff001fedab = t780;
    *(uint8_t*)0x7fff001fedaa = t781;
    *(uint8_t*)0x7fff001feda9 = t782;
    *(uint64_t*)0x7fff001feda8 = v17227;

    // 0x1418034d4: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v17254;

    // 0x1418034e2: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v17271;

    // 0x1418034f5: mov qword ptr [rcx + 0x50], rdi
    *(uint64_t*)0x7fff001fee90 = v17295;

    // 0x141803528: mov qword ptr [rcx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t783;
    *(uint8_t*)0x7fff001feece = t784;
    *(uint8_t*)0x7fff001feecd = t785;
    *(uint8_t*)0x7fff001feecc = t786;
    *(uint8_t*)0x7fff001feecb = t787;
    *(uint8_t*)0x7fff001feeca = t788;
    *(uint8_t*)0x7fff001feec9 = t789;
    *(uint64_t*)0x7fff001feec8 = v17367;

    // 0x141803540: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t790;
    *(uint8_t*)0x7fff001fef2e = t791;
    *(uint8_t*)0x7fff001fef2d = t792;
    *(uint8_t*)0x7fff001fef2c = t793;
    *(uint8_t*)0x7fff001fef2b = t794;
    *(uint8_t*)0x7fff001fef2a = t795;
    *(uint8_t*)0x7fff001fef29 = t796;
    *(uint64_t*)0x7fff001fef28 = v17402;

    // 0x141803564: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v17434;

    // 0x14180359a: mov eax, r14d
    *(bytes<0>*)<sym> = t797;

    // 0x14180359d: shr eax, cl
    *(bytes<0>*)<sym> = t798;

    // 0x1418035f9: xor eax, r11d
    *(bytes<0>*)<sym> = t799;

    // 0x1418035fc: imul r10d, eax
    *(bytes<0>*)<sym> = t800;

    // 0x141803625: xor ebx, r11d
    *(bytes<0>*)<sym> = t801;

    // 0x141803628: imul eax, ebx
    *(bytes<0>*)<sym> = t802;

    // 0x14180362b: xor eax, r10d
    *(bytes<0>*)<sym> = t803;

    // 0x141803632: mov ecx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x141803637: shr eax, cl
    *(bytes<0>*)<sym> = t805;

    // 0x141803668: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t806;
    *(uint8_t*)0x7fff001fef36 = t807;
    *(uint8_t*)0x7fff001fef35 = t808;
    *(uint8_t*)0x7fff001fef34 = t809;
    *(uint8_t*)0x7fff001fef33 = t810;
    *(uint8_t*)0x7fff001fef32 = t811;
    *(uint8_t*)0x7fff001fef31 = t812;
    *(uint64_t*)0x7fff001fef30 = v17773;

    // 0x1418036bf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17830;

    // 0x14180370d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t813;
    *(uint8_t*)0x7fff001fee1e = t814;
    *(uint8_t*)0x7fff001fee1d = t815;
    *(uint8_t*)0x7fff001fee1c = t816;
    *(uint8_t*)0x7fff001fee1b = t817;
    *(uint8_t*)0x7fff001fee1a = t818;
    *(uint8_t*)0x7fff001fee19 = t819;
    *(uint64_t*)0x7fff001fee18 = v17922;

    // 0x141803791: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v18065;

    // 0x1418037c8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18140;

    // 0x1418037d3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18163;

    // 0x1418037f5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v18206;

    // 0x14180384f: mov qword ptr [r8 + 0xf8], r11
    *(uint64_t*)0x7fff001fef38 = v18312;

    // 0x141803872: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t820;
    *(uint8_t*)0x7fff001fef66 = t821;
    *(uint8_t*)0x7fff001fef65 = t822;
    *(uint8_t*)0x7fff001fef64 = t823;
    *(uint8_t*)0x7fff001fef63 = t824;
    *(uint8_t*)0x7fff001fef62 = t825;
    *(uint8_t*)0x7fff001fef61 = t826;
    *(uint64_t*)0x7fff001fef60 = v18351;

    // 0x14180387c: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v18370;

    // 0x141803891: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t827;
    *(uint8_t*)0x7fff001fef96 = t828;
    *(uint8_t*)0x7fff001fef95 = t829;
    *(uint8_t*)0x7fff001fef94 = t830;
    *(uint8_t*)0x7fff001fef93 = t831;
    *(uint8_t*)0x7fff001fef92 = t832;
    *(uint8_t*)0x7fff001fef91 = t833;
    *(uint64_t*)0x7fff001fef90 = v18391;

    // 0x1418038b0: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t834;
    *(uint8_t*)0x7fff001fef9e = t835;
    *(uint8_t*)0x7fff001fef9d = t836;
    *(uint8_t*)0x7fff001fef9c = t837;
    *(uint8_t*)0x7fff001fef9b = t838;
    *(uint8_t*)0x7fff001fef9a = t839;
    *(uint8_t*)0x7fff001fef99 = t840;
    *(uint64_t*)0x7fff001fef98 = v18426;

    // 0x1418038c5: mov qword ptr [r8 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t841;
    *(uint8_t*)0x7fff001fefb6 = t842;
    *(uint8_t*)0x7fff001fefb5 = t843;
    *(uint8_t*)0x7fff001fefb4 = t844;
    *(uint8_t*)0x7fff001fefb3 = t845;
    *(uint8_t*)0x7fff001fefb2 = t846;
    *(uint8_t*)0x7fff001fefb1 = t847;
    *(uint64_t*)0x7fff001fefb0 = v18457;

    // 0x141803901: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v18528;

    // 0x141803916: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xed;
    *(uint8_t*)0x7fff001fefe6 = 0x6f;
    *(uint8_t*)0x7fff001fefe5 = 0x33;
    *(uint8_t*)0x7fff001fefe4 = 0xb4;
    *(uint8_t*)0x7fff001fefe3 = 0xd5;
    *(uint8_t*)0x7fff001fefe2 = 0xae;
    *(uint8_t*)0x7fff001fefe1 = 0x7b;
    *(uint64_t*)0x7fff001fefe0 = v18549;

    // 0x14180394d: mov qword ptr [r8 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0xcf;
    *(uint64_t*)0x7fff001fefe8 = v18602;

    // 0x14152e87c: push rbp
    *(uint8_t*)0x7fff001fee37 = t848;
    *(uint8_t*)0x7fff001fee36 = t849;
    *(uint8_t*)0x7fff001fee35 = t850;
    *(uint8_t*)0x7fff001fee34 = t851;
    *(uint8_t*)0x7fff001fee33 = t852;
    *(uint8_t*)0x7fff001fee32 = t853;
    *(uint8_t*)0x7fff001fee31 = t854;
    *(uint64_t*)0x7fff001fee30 = v18695;

    // 0x14152e88c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v18722;

    // 0x14152e8a0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18737;

    // 0x14152e8b0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcc139d07e156d784;

    // 0x14152e8bf: mov eax, edx
    *(bytes<0>*)<sym> = t855;

    // 0x14152e8c1: and eax, ebx
    *(bytes<0>*)<sym> = t856;

    // 0x14152e8c3: lea r13d, [rdx + 0x10]
    *(bytes<0>*)<sym> = t857;

    // 0x14152e8c7: and r13d, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x14152e8d0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t859;
    *(uint8_t*)0x7fff001fedc6 = t860;
    *(uint8_t*)0x7fff001fedc5 = t861;
    *(uint8_t*)0x7fff001fedc4 = t862;
    *(uint8_t*)0x7fff001fedc3 = t863;
    *(uint8_t*)0x7fff001fedc2 = t864;
    *(uint8_t*)0x7fff001fedc1 = t865;
    *(uint64_t*)0x7fff001fedc0 = v18735;

    // 0x14152e8d8: mov edx, ecx
    *(bytes<0>*)<sym> = t866;

    // 0x14152e8da: and edx, ebx
    *(bytes<0>*)<sym> = t867;

    // 0x14152e8dc: cmp r13d, eax
    *(bytes<0>*)<sym> = t868;

    // 0x14152e8df: adc ecx, 0
    *(bytes<0>*)<sym> = t869;

    // 0x14152e8e4: and eax, ebx
    *(bytes<0>*)<sym> = t870;

    // 0x14152e8f4: cmp eax, edx
    *(bytes<0>*)<sym> = t871;

    // 0x14152e8f9: movzx eax, cl
    *(bytes<0>*)<sym> = t872;
    *(bytes<0>*)<sym> = t873;

    // 0x14152e9bf: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v18942;

    // 0x14152ea06: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v18769;

    // 0x14152ea0f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v19206;

    // 0x14152ea24: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v19225;

    // 0x14152ea78: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1eb24df713e4d351;

    // 0x14152eab1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v19390;

    // 0x14152eb81: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v19637;

    // 0x14152eb9a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v19669;

    // 0x14152ebb0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t874;
    *(uint8_t*)0x7fff001fedfe = t875;
    *(uint8_t*)0x7fff001fedfd = t876;
    *(uint8_t*)0x7fff001fedfc = t877;
    *(uint8_t*)0x7fff001fedfb = t878;
    *(uint8_t*)0x7fff001fedfa = t879;
    *(uint8_t*)0x7fff001fedf9 = t880;
    *(uint64_t*)0x7fff001fedf8 = v19706;

    // 0x14152ebc1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t881;
    *(uint8_t*)0x7fff001fedee = t882;
    *(uint8_t*)0x7fff001feded = t883;
    *(uint8_t*)0x7fff001fedec = t884;
    *(uint8_t*)0x7fff001fedeb = t885;
    *(uint8_t*)0x7fff001fedea = t886;
    *(uint8_t*)0x7fff001fede9 = t887;
    *(uint64_t*)0x7fff001fede8 = v19721;

    // 0x14152ebd9: mov qword ptr [r13 + r14], r11
    *(uint64_t*)0x7fff001fedb8 = v19221;

    // 0x14152ec2b: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v19839;

    // 0x14152ec61: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v19912;

    // 0x14152ec6e: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152ec88: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152ecb8: mov qword ptr [rsi + r14], rax
    *(uint64_t*)0x7fff001fedb8 = v19897;

    // 0x14152ecbc: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v19861;

    // 0x14152ed1a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t888;
    *(uint8_t*)0x7fff001fee4e = t889;
    *(uint8_t*)0x7fff001fee4d = t890;
    *(uint8_t*)0x7fff001fee4c = t891;
    *(uint8_t*)0x7fff001fee4b = t892;
    *(uint8_t*)0x7fff001fee4a = t893;
    *(uint8_t*)0x7fff001fee49 = t894;
    *(uint64_t*)0x7fff001fee48 = v20161;

    // 0x14152ed69: mov qword ptr [r12 + 0x50], r10
    *(uint64_t*)0x7fff001fee90 = v20232;

    // 0x14152edc4: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t895;
    *(uint8_t*)0x7fff001fef36 = t896;
    *(uint8_t*)0x7fff001fef35 = t897;
    *(uint8_t*)0x7fff001fef34 = t898;
    *(uint8_t*)0x7fff001fef33 = t899;
    *(uint8_t*)0x7fff001fef32 = t900;
    *(uint8_t*)0x7fff001fef31 = t901;
    *(uint64_t*)0x7fff001fef30 = v20337;

    // 0x14152ede3: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v20366;

    // 0x14152edfc: mov qword ptr [r12 + 0x100], rcx
    *(uint64_t*)0x7fff001fef40 = v20406;

    // 0x14152ee1b: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v20451;

    // 0x14152e87c: push rbp
    *(uint8_t*)0x7fff001fee37 = t902;
    *(uint8_t*)0x7fff001fee36 = t903;
    *(uint8_t*)0x7fff001fee35 = t904;
    *(uint8_t*)0x7fff001fee34 = t905;
    *(uint8_t*)0x7fff001fee33 = t906;
    *(uint8_t*)0x7fff001fee32 = t907;
    *(uint8_t*)0x7fff001fee31 = t908;
    *(uint64_t*)0x7fff001fee30 = v20502;

    // 0x14152e88c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20529;

    // 0x14152e8a0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v20544;

    // 0x14152e8b0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6164157d460c3272;

    // 0x14152e8d0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20542;

    // 0x14152e8dc: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x14152e8f4: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152e9bf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20739;

    // 0x14152ea06: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20576;

    // 0x14152ea0f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v21003;

    // 0x14152ea24: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v21022;

    // 0x14152ea78: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1eb24df713e4d351;

    // 0x14152eab1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v21187;

    // 0x14152eb81: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v21434;

    // 0x14152eb9a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v21466;

    // 0x14152ebb0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t909;
    *(uint8_t*)0x7fff001fedfe = t910;
    *(uint8_t*)0x7fff001fedfd = t911;
    *(uint8_t*)0x7fff001fedfc = t912;
    *(uint8_t*)0x7fff001fedfb = t913;
    *(uint8_t*)0x7fff001fedfa = t914;
    *(uint8_t*)0x7fff001fedf9 = t915;
    *(uint64_t*)0x7fff001fedf8 = v21503;

    // 0x14152ebc1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t916;
    *(uint8_t*)0x7fff001fedee = t917;
    *(uint8_t*)0x7fff001feded = t918;
    *(uint8_t*)0x7fff001fedec = t919;
    *(uint8_t*)0x7fff001fedeb = t920;
    *(uint8_t*)0x7fff001fedea = t921;
    *(uint8_t*)0x7fff001fede9 = t922;
    *(uint64_t*)0x7fff001fede8 = v21518;

    // 0x14152ebd9: mov qword ptr [r13 + r14], r11
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v21018;

    // 0x14152ec2b: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v21636;

    // 0x14152ec61: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v21709;

    // 0x14152ec6e: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152ec88: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152ecb8: mov qword ptr [rsi + r14], rax
    *(uint8_t*)0x227 = v1039;
    *(uint8_t*)0x226 = v1037;
    *(uint8_t*)0x225 = v1035;
    *(uint8_t*)0x224 = v1033;
    *(uint8_t*)0x223 = v1031;
    *(uint8_t*)0x222 = v1029;
    *(uint8_t*)0x221 = v1027;
    *(uint64_t*)0x220 = v21694;

    // 0x14152ecbc: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x4;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0xea;
    *(uint8_t*)0x7fff001fee43 = 0x5e;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0x1;
    *(uint64_t*)0x7fff001fee40 = v21658;

    // 0x14152ed1a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t923;
    *(uint8_t*)0x7fff001fee4e = t924;
    *(uint8_t*)0x7fff001fee4d = t925;
    *(uint8_t*)0x7fff001fee4c = t926;
    *(uint8_t*)0x7fff001fee4b = t927;
    *(uint8_t*)0x7fff001fee4a = t928;
    *(uint8_t*)0x7fff001fee49 = t929;
    *(uint64_t*)0x7fff001fee48 = v21958;

    // 0x14152ed69: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v22029;

    // 0x14152edc4: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t930;
    *(uint8_t*)0x7fff001fef36 = t931;
    *(uint8_t*)0x7fff001fef35 = t932;
    *(uint8_t*)0x7fff001fef34 = t933;
    *(uint8_t*)0x7fff001fef33 = t934;
    *(uint8_t*)0x7fff001fef32 = t935;
    *(uint8_t*)0x7fff001fef31 = t936;
    *(uint64_t*)0x7fff001fef30 = v22134;

    // 0x14152ede3: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v22163;

    // 0x14152edfc: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t937;
    *(uint8_t*)0x7fff001fef46 = t938;
    *(uint8_t*)0x7fff001fef45 = t939;
    *(uint8_t*)0x7fff001fef44 = t940;
    *(uint8_t*)0x7fff001fef43 = t941;
    *(uint8_t*)0x7fff001fef42 = t942;
    *(uint8_t*)0x7fff001fef41 = t943;
    *(uint64_t*)0x7fff001fef40 = v22203;

    // 0x14152ee1b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb0;
    *(uint8_t*)0x7fff001fefde = 0x81;
    *(uint8_t*)0x7fff001fefdd = 0x61;
    *(uint8_t*)0x7fff001fefdc = 0xac;
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0x37;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v22248;

    // 0x1418023e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t944;
    *(uint8_t*)0x7fff001fee36 = t945;
    *(uint8_t*)0x7fff001fee35 = t946;
    *(uint8_t*)0x7fff001fee34 = t947;
    *(uint8_t*)0x7fff001fee33 = t948;
    *(uint8_t*)0x7fff001fee32 = t949;
    *(uint8_t*)0x7fff001fee31 = t950;
    *(uint64_t*)0x7fff001fee30 = v22299;

    // 0x1418023f7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22326;

    // 0x141802403: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v22339;

    // 0x14180240f: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22352;

    // 0x141802440: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141802443: adc edi, eax
    *(bytes<0>*)<sym> = t951;

    // 0x14180245e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7e437e825c4cc7;

    // 0x141802471: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7e437e825c4cc8;

    // 0x14180247a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22467;

    // 0x141802498: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x2;
    *(uint64_t*)0x7fff001fee10 = v22495;

    // 0x141802539: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v22692;

    // 0x14180254d: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22532;

    // 0x14180256d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4;
    *(uint8_t*)0x7fff001fed96 = 0xdd;
    *(uint8_t*)0x7fff001fed95 = 0xe6;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0x5e;
    *(uint8_t*)0x7fff001fed92 = 0xbb;
    *(uint8_t*)0x7fff001fed91 = 0x1;
    *(uint64_t*)0x7fff001fed90 = v22756;

    // 0x141802579: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t952;
    *(uint8_t*)0x7fff001fee1e = t953;
    *(uint8_t*)0x7fff001fee1d = t954;
    *(uint8_t*)0x7fff001fee1c = t955;
    *(uint8_t*)0x7fff001fee1b = t956;
    *(uint8_t*)0x7fff001fee1a = t957;
    *(uint8_t*)0x7fff001fee19 = t958;
    *(uint64_t*)0x7fff001fee18 = v22769;

    // 0x141802582: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22782;

    // 0x14180258e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t959;
    *(uint8_t*)0x7fff001fedb6 = t960;
    *(uint8_t*)0x7fff001fedb5 = t961;
    *(uint8_t*)0x7fff001fedb4 = t962;
    *(uint8_t*)0x7fff001fedb3 = t963;
    *(uint8_t*)0x7fff001fedb2 = t964;
    *(uint8_t*)0x7fff001fedb1 = t965;
    *(uint64_t*)0x7fff001fedb0 = v22795;

    // 0x14180259a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t966;
    *(uint8_t*)0x7fff001fed66 = t967;
    *(uint8_t*)0x7fff001fed65 = t968;
    *(uint8_t*)0x7fff001fed64 = t969;
    *(uint8_t*)0x7fff001fed63 = t970;
    *(uint8_t*)0x7fff001fed62 = t971;
    *(uint8_t*)0x7fff001fed61 = t972;
    *(uint64_t*)0x7fff001fed60 = v22808;

    // 0x1418025a9: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v22821;

    // 0x1418025b8: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t973;
    *(uint8_t*)0x7fff001fecc6 = t974;
    *(uint8_t*)0x7fff001fecc5 = t975;
    *(uint8_t*)0x7fff001fecc4 = t976;
    *(uint8_t*)0x7fff001fecc3 = t977;
    *(uint8_t*)0x7fff001fecc2 = t978;
    *(uint8_t*)0x7fff001fecc1 = t979;
    *(uint64_t*)0x7fff001fecc0 = v22834;

    // 0x1418025c7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t980;
    *(uint8_t*)0x7fff001fedbe = t981;
    *(uint8_t*)0x7fff001fedbd = t982;
    *(uint8_t*)0x7fff001fedbc = t983;
    *(uint8_t*)0x7fff001fedbb = t984;
    *(uint8_t*)0x7fff001fedba = t985;
    *(uint8_t*)0x7fff001fedb9 = t986;
    *(uint64_t*)0x7fff001fedb8 = v22847;

    // 0x1418025d3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t987;
    *(uint8_t*)0x7fff001fed46 = t988;
    *(uint8_t*)0x7fff001fed45 = t989;
    *(uint8_t*)0x7fff001fed44 = t990;
    *(uint8_t*)0x7fff001fed43 = t991;
    *(uint8_t*)0x7fff001fed42 = t992;
    *(uint8_t*)0x7fff001fed41 = t993;
    *(uint64_t*)0x7fff001fed40 = v22860;

    // 0x1418025e2: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v22873;

    // 0x1418025f1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t994;
    *(uint8_t*)0x7fff001fedae = t995;
    *(uint8_t*)0x7fff001fedad = t996;
    *(uint8_t*)0x7fff001fedac = t997;
    *(uint8_t*)0x7fff001fedab = t998;
    *(uint8_t*)0x7fff001fedaa = t999;
    *(uint8_t*)0x7fff001feda9 = t1000;
    *(uint64_t*)0x7fff001feda8 = v22886;

    // 0x141802600: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t1001;
    *(uint8_t*)0x7fff001fec96 = t1002;
    *(uint8_t*)0x7fff001fec95 = t1003;
    *(uint8_t*)0x7fff001fec94 = t1004;
    *(uint8_t*)0x7fff001fec93 = t1005;
    *(uint8_t*)0x7fff001fec92 = t1006;
    *(uint8_t*)0x7fff001fec91 = t1007;
    *(uint64_t*)0x7fff001fec90 = v22899;

    // 0x14180260f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t1008;
    *(uint8_t*)0x7fff001fecae = t1009;
    *(uint8_t*)0x7fff001fecad = t1010;
    *(uint8_t*)0x7fff001fecac = t1011;
    *(uint8_t*)0x7fff001fecab = t1012;
    *(uint8_t*)0x7fff001fecaa = t1013;
    *(uint8_t*)0x7fff001feca9 = t1014;
    *(uint64_t*)0x7fff001feca8 = v22912;

    // 0x141802621: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x37;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0x65;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0xf5;
    *(uint8_t*)0x7fff001fedea = 0xc2;
    *(uint8_t*)0x7fff001fede9 = 0x9c;
    *(uint64_t*)0x7fff001fede8 = v22674;

    // 0x14180263b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22974;

    // 0x141802684: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4c67764fcdd015f;

    // 0x14180268a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23076;

    // 0x141802699: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23093;

    // 0x1418026e0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf3b6fea6118c9c9a;

    // 0x14180273e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23185;

    // 0x141802746: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v23273;

    // 0x141802796: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23381;

    // 0x1418027d5: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23445;

    // 0x141802814: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v23509;

    // 0x141802853: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v23573;

    // 0x141802892: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v23637;

    // 0x1418028ca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbf3b0e956d10db74;

    // 0x141802935: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23767;

    // 0x14180294a: add r14d, r10d
    *(bytes<0>*)<sym> = t1015;
```
