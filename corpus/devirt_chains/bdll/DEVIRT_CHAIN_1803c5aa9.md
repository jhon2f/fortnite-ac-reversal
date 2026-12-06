# Devirtualized pseudocode — chain bdll_1803c5aa9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5aa9` |
| seed | `0xf36ec5a1624f229b` |
| insns_emulated | `2405` |
| expected_insns | `2344` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803af870` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2073 |
| raw mem_writes | 2950 |
| stmts after lifting | 5023 |
| constant-only writes before fold | 3069 |
| constant-only writes after fold  | 3069 |
| byte-stores coalesced | 316 |
| stmts killed by DCE | 1859 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff220
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3628 - v3354)
    t2 = (v3638 - v3621)
    t3 = (v3648 + v3640)
    t4 = (v3621 + v3354)
    t5 = (v3662 + v3658)
    t6 = (v3700 - v3693)
    t7 = (v3710 + v3702)
    t8 = (v3722 + v3354)
    t9 = (v3845 - v3838)
   t10 = (v3855 + v3847)
   t11 = (v3838 + v3354)
   t12 = (v3869 + v3865)
   t13 = (v3926 - v3919)
   t14 = (v3936 + v3928)
   t15 = (v3919 + v3354)
   t16 = (v3950 + v3946)
   t17 = (v3630 - v4011)
   t18 = (v4026 + v4018)
   t19 = (v4011 + v3354)
   t20 = (v4040 + v4036)
   t21 = -(v4809)
   t22 = -(v6834)
   t23 = (v6855 + v6834)
   t24 = (v6891 * v6893)
   t25 = (v6978 - v6990)
   t26 = (v6960 - v6990)
   t27 = (v7040 + v7024)
   t28 = (v7217 - v7219)
   t29 = (v7235 - v7219)
   t30 = (v7269 + v7279)
   t31 = (v7261 - v7279)
   t32 = (v7324 + v7283)
   t33 = (v7347 * v7349)
   t34 = (v7357 - v7393)
   t35 = (v7425 - v7389)
   t36 = (v7461 - v7479)
   t37 = (v7453 - v7479)
   t38 = (v7469 + v7479)
   t39 = (v7519 + v7527)
   t40 = -(v7684)
   t41 = (v7694 + v7684)
   t42 = (v7706 * v7708)
   t43 = (v7708 - v7714)
   t44 = (v7730 - v7714)
   t45 = (v7716 - v7754)
   t46 = (v7710 - v7752)
   t47 = (v7752 + v7748)
   t48 = (v7770 - v7748)
   t49 = (v7778 + v7801)
   t50 = (v7786 - v7801)
   t51 = (v7762 - v7801)
   t52 = (v7851 + v7835)
   t53 = (v7865 + v7237)
   t54 = -(v7714)
   t55 = (v7961 + v7714)
   t56 = -(v7984)
   t57 = (v7994 + v7984)
   t58 = -(v8602)
   t59 = (v8614 + v8602)
   t60 = zext<?>(v9169)
   t61 = zext<?>(v9290)
   t62 = zext<?>(v9321)
   t63 = zext<?>(v9412)
   t64 = zext<?>(v9503)
   t65 = zext<?>(v9534)
   t66 = zext<?>(v9565)
   t67 = zext<?>(v9626)
   t68 = zext<?>(v9657)
   t69 = zext<?>(v9778)
   t70 = zext<?>(v9869)
   t71 = (v10233 ^ v10231)
   t72 = (v10235 * v10231)
   t73 = (v10246 >> 0x3c)
   t74 = (v10255 >> 0x20)
   t75 = (v10257 >> (zext<64>(extract<7:0>(v10248)) & 0x3f))
   t76 = (v10273 ^ v10271)
   t77 = (v10275 * v10271)
   t78 = (v10286 >> 0x3c)
   t79 = (v10295 >> 0x20)
   t80 = (v10297 >> (zext<64>(extract<7:0>(v10288)) & 0x3f))
   t81 = (v10264 ^ v10242)
   t82 = (v10311 * v10231)
   t83 = (v10304 ^ v10282)
   t84 = (v10322 * v10271)
   t85 = (v10329 ^ v10318)
   t86 = (v10367 ^ v10354)
   t87 = (v10369 * v10354)
   t88 = (v10380 >> 0x3c)
   t89 = (v10389 >> 0x20)
   t90 = (v10391 >> (zext<64>(extract<7:0>(v10382)) & 0x3f))
   t91 = (v10398 ^ v10376)
   t92 = (v10405 * v10354)
   t93 = (v10412 ^ v10318)
   t94 = (v10021 ^ v10448)
   t95 = (v10450 * v10448)
   t96 = (v10461 >> 0x3c)
   t97 = (v10470 >> 0x20)
   t98 = (v10472 >> (zext<64>(extract<7:0>(v10463)) & 0x3f))
   t99 = (v10479 ^ v10457)
  t100 = (v10486 * v10448)
  t101 = (v10493 ^ v10318)
  t102 = concat(extract<63:8>(v10318), ((v10512 == 1) ? 0x1 : 0x0))
  t103 = -(v10522)
  t104 = (v10524 & v10532)
  t105 = (v10543 - v10520)
  t106 = (v10553 >> 0x26)
  t107 = (v10520 >> 0x26)
  t108 = (v10545 & v10532)
  t109 = zext<?>(v10606)
  t110 = zext<?>(v10609)
  t111 = zext<?>(v10626)
  t112 = zext<?>(v10635)
  t113 = (v10636 << 0x26)
  t114 = (v10644 | v10591)
  t115 = (v10660 ^ v10658)
  t116 = (v10662 * v10658)
  t117 = (v10673 >> 0x3c)
  t118 = (v10682 >> 0x20)
  t119 = (v10684 >> (zext<64>(extract<7:0>(v10675)) & 0x3f))
  t120 = (v10691 ^ v10669)
  t121 = (v10707 ^ v10705)
  t122 = (v10709 * v10705)
  t123 = (v10720 >> 0x3c)
  t124 = (v10729 >> 0x20)
  t125 = (v10731 >> (zext<64>(extract<7:0>(v10722)) & 0x3f))
  t126 = (v10698 * v10658)
  t127 = (v10738 ^ v10716)
  t128 = (v10749 * v10705)
  t129 = (v10756 ^ v10745)
  t130 = concat(0x0, ((v10782 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v10786)
  t132 = (v10798 ^ v10796)
  t133 = (v10800 * v10796)
  t134 = (v10811 >> 0x3c)
  t135 = (v10820 >> 0x20)
  t136 = (v10822 >> (zext<64>(extract<7:0>(v10813)) & 0x3f))
  t137 = (v10829 ^ v10807)
  t138 = (v10836 * v10796)
  t139 = (v10843 ^ v10745)
  t140 = concat(0x0, ((v10880 == 1) ? 0x1 : 0x0))
  t141 = (v10893 ^ v10891)
  t142 = (v10895 * v10891)
  t143 = (v10906 >> 0x3c)
  t144 = (v10915 >> 0x20)
  t145 = (v10917 >> (zext<64>(extract<7:0>(v10908)) & 0x3f))
  t146 = (v10924 ^ v10902)
  t147 = (v10931 * v10891)
  t148 = (v10938 ^ v10745)
  t149 = concat(0x0, ((v10964 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v10968)
  t151 = zext<?>(v10989)
  t152 = zext<?>(v10992)
  t153 = concat(extract<63:8>(v10318), (((v10512 == 1) ? 0x1 : 0x0) & ((v10348 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v10318), ((((v10512 == 1) ? 0x1 : 0x0) & ((v10348 == 1) ? 0x1 : 0x0)) & ((v10442 == 1) ? 0x1 : 0x0)))
  t155 = zext<?>(v11022)
  t156 = (v11113 * v10541)
  t157 = zext<?>(v11130)
  t158 = (v11133 * v11131)
  t159 = (v11135 + v8274)
  t160 = (v11202 * v11131)
  t161 = (v11215 + v8326)
  t162 = (v11238 * v11131)
  t163 = (v11240 + v7698)
  t164 = (v12942 ^ v12940)
  t165 = (v12944 * v12940)
  t166 = (v12955 >> 0x3c)
  t167 = (v12964 >> 0x20)
  t168 = (v12966 >> (zext<64>(extract<7:0>(v12957)) & 0x3f))
  t169 = (v12973 ^ v12951)
  t170 = (v12990 * v12940)
  t171 = (v12997 ^ v10318)
  t172 = (v13078 + v13070)
  t173 = zext<?>(v13088)
  t174 = concat(extract<63:8>(v13089), (((v10880 == 1) ? 0x1 : 0x0) & v10793))
  t175 = concat(extract<63:8>(v13089), 0x0)
  t176 = (v10651 ^ v13114)
  t177 = (v13116 * v13114)
  t178 = (v13127 >> 0x3c)
  t179 = (v13136 >> 0x20)
  t180 = (v13138 >> (zext<64>(extract<7:0>(v13129)) & 0x3f))
  t181 = (v13145 ^ v13123)
  t182 = (v13152 * v13114)
  t183 = (v13159 ^ v10745)
  t184 = concat(extract<63:8>(v13129), ((v10442 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v13129), (((v10442 == 1) ? 0x1 : 0x0) & ((v10348 == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v13129), ((((v10442 == 1) ? 0x1 : 0x0) & ((v10348 == 1) ? 0x1 : 0x0)) & ((v10512 == 1) ? 0x1 : 0x0)))
  t187 = zext<?>(v13214)
  t188 = (v13257 + v13249)
  t189 = (v13335 * v13337)
  t190 = (v13406 + v13339)
  t191 = (v13571 * v13573)
  t192 = (v13657 * v13337)
  t193 = (v13665 + v13659)
  t194 = (v13849 + v13847)
  t195 = (v13851 & v13853)
  t196 = (v13862 * v13849)
  t197 = zext<?>(v13901)
  t198 = (v13902 << 0x26)
  t199 = (v13910 | v13855)
  t200 = (v13926 * v13924)
  t201 = (v14006 * v13337)
  t202 = (v14014 + v14008)
  t203 = (v14037 * v13337)
  t204 = (v14043 * v14045)
  t205 = (v14039 + v14045)
  t206 = (v14047 + v14039)
  t207 = (v14061 * v13337)
  t208 = (v14063 + v14076)
  t209 = (v14053 - v14076)
  t210 = (v14051 - v14076)
  t211 = (v14136 * v13337)
  t212 = (v14154 * v13337)
  t213 = (v14150 + v14156)
  t214 = (v14260 * v13337)
  t215 = (v14262 - v14288)
  t216 = (v14362 * v13337)
  t217 = (v14288 + v14364)
  t218 = (v14400 * v13337)
  t219 = (v14406 * v13337)
  t220 = (v14412 * v14414)
  t221 = (v14414 + v14408)
  t222 = (v14416 + v14408)
  t223 = (v14402 + v14430)
  t224 = (v14422 - v14430)
  t225 = (v14420 - v14430)
  t226 = (v14956 + v13163)
  t227 = (v14996 + v14988)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2247)
  t285 = extract<55:48>(v2247)
  t286 = extract<47:40>(v2247)
  t287 = extract<39:32>(v2247)
  t288 = extract<31:24>(v2247)
  t289 = extract<23:16>(v2247)
  t290 = extract<15:8>(v2247)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v3211)
  t313 = extract<55:48>(v3211)
  t314 = extract<47:40>(v3211)
  t315 = extract<39:32>(v3211)
  t316 = extract<31:24>(v3211)
  t317 = extract<23:16>(v3211)
  t318 = extract<15:8>(v3211)
  t319 = extract<63:56>(v3224)
  t320 = extract<55:48>(v3224)
  t321 = extract<47:40>(v3224)
  t322 = extract<39:32>(v3224)
  t323 = extract<31:24>(v3224)
  t324 = extract<23:16>(v3224)
  t325 = extract<15:8>(v3224)
  t326 = extract<63:56>(v3276)
  t327 = extract<55:48>(v3276)
  t328 = extract<47:40>(v3276)
  t329 = extract<39:32>(v3276)
  t330 = extract<31:24>(v3276)
  t331 = extract<23:16>(v3276)
  t332 = extract<15:8>(v3276)
  t333 = extract<63:56>(v3289)
  t334 = extract<55:48>(v3289)
  t335 = extract<47:40>(v3289)
  t336 = extract<39:32>(v3289)
  t337 = extract<31:24>(v3289)
  t338 = extract<23:16>(v3289)
  t339 = extract<15:8>(v3289)
  t340 = extract<63:56>(v3315)
  t341 = extract<55:48>(v3315)
  t342 = extract<47:40>(v3315)
  t343 = extract<39:32>(v3315)
  t344 = extract<31:24>(v3315)
  t345 = extract<23:16>(v3315)
  t346 = extract<15:8>(v3315)
  t347 = extract<63:56>(v3328)
  t348 = extract<55:48>(v3328)
  t349 = extract<47:40>(v3328)
  t350 = extract<39:32>(v3328)
  t351 = extract<31:24>(v3328)
  t352 = extract<23:16>(v3328)
  t353 = extract<15:8>(v3328)
  t354 = extract<63:56>(v3341)
  t355 = extract<55:48>(v3341)
  t356 = extract<47:40>(v3341)
  t357 = extract<39:32>(v3341)
  t358 = extract<31:24>(v3341)
  t359 = extract<23:16>(v3341)
  t360 = extract<15:8>(v3341)
  t361 = extract<63:56>(v3369)
  t362 = extract<55:48>(v3369)
  t363 = extract<47:40>(v3369)
  t364 = extract<39:32>(v3369)
  t365 = extract<31:24>(v3369)
  t366 = extract<23:16>(v3369)
  t367 = extract<15:8>(v3369)
  t368 = extract<63:56>(v3382)
  t369 = extract<55:48>(v3382)
  t370 = extract<47:40>(v3382)
  t371 = extract<39:32>(v3382)
  t372 = extract<31:24>(v3382)
  t373 = extract<23:16>(v3382)
  t374 = extract<15:8>(v3382)
  t375 = extract<63:56>(v3397)
  t376 = extract<55:48>(v3397)
  t377 = extract<47:40>(v3397)
  t378 = extract<39:32>(v3397)
  t379 = extract<31:24>(v3397)
  t380 = extract<23:16>(v3397)
  t381 = extract<15:8>(v3397)
  t382 = extract<63:56>(v3354)
  t383 = extract<55:48>(v3354)
  t384 = extract<47:40>(v3354)
  t385 = extract<39:32>(v3354)
  t386 = extract<31:24>(v3354)
  t387 = extract<23:16>(v3354)
  t388 = extract<15:8>(v3354)
  t389 = extract<63:56>(v4840)
  t390 = extract<55:48>(v4840)
  t391 = extract<47:40>(v4840)
  t392 = extract<39:32>(v4840)
  t393 = extract<31:24>(v4840)
  t394 = extract<23:16>(v4840)
  t395 = extract<15:8>(v4840)
  t396 = extract<63:56>(v6872)
  t397 = extract<55:48>(v6872)
  t398 = extract<47:40>(v6872)
  t399 = extract<39:32>(v6872)
  t400 = extract<31:24>(v6872)
  t401 = extract<23:16>(v6872)
  t402 = extract<15:8>(v6872)
  t403 = extract<63:56>(v7044)
  t404 = extract<55:48>(v7044)
  t405 = extract<47:40>(v7044)
  t406 = extract<39:32>(v7044)
  t407 = extract<31:24>(v7044)
  t408 = extract<23:16>(v7044)
  t409 = extract<15:8>(v7044)
  t410 = extract<63:56>(v7328)
  t411 = extract<55:48>(v7328)
  t412 = extract<47:40>(v7328)
  t413 = extract<39:32>(v7328)
  t414 = extract<31:24>(v7328)
  t415 = extract<23:16>(v7328)
  t416 = extract<15:8>(v7328)
  t417 = extract<63:56>(v7659)
  t418 = extract<55:48>(v7659)
  t419 = extract<47:40>(v7659)
  t420 = extract<39:32>(v7659)
  t421 = extract<31:24>(v7659)
  t422 = extract<23:16>(v7659)
  t423 = extract<15:8>(v7659)
  t424 = extract<63:56>(v7869)
  t425 = extract<55:48>(v7869)
  t426 = extract<47:40>(v7869)
  t427 = extract<39:32>(v7869)
  t428 = extract<31:24>(v7869)
  t429 = extract<23:16>(v7869)
  t430 = extract<15:8>(v7869)
  t431 = extract<63:56>(v7965)
  t432 = extract<55:48>(v7965)
  t433 = extract<47:40>(v7965)
  t434 = extract<39:32>(v7965)
  t435 = extract<31:24>(v7965)
  t436 = extract<23:16>(v7965)
  t437 = extract<15:8>(v7965)
  t438 = extract<63:56>(v8274)
  t439 = extract<55:48>(v8274)
  t440 = extract<47:40>(v8274)
  t441 = extract<39:32>(v8274)
  t442 = extract<31:24>(v8274)
  t443 = extract<23:16>(v8274)
  t444 = extract<15:8>(v8274)
  t445 = extract<63:56>(v8287)
  t446 = extract<55:48>(v8287)
  t447 = extract<47:40>(v8287)
  t448 = extract<39:32>(v8287)
  t449 = extract<31:24>(v8287)
  t450 = extract<23:16>(v8287)
  t451 = extract<15:8>(v8287)
  t452 = extract<63:56>(v8326)
  t453 = extract<55:48>(v8326)
  t454 = extract<47:40>(v8326)
  t455 = extract<39:32>(v8326)
  t456 = extract<31:24>(v8326)
  t457 = extract<23:16>(v8326)
  t458 = extract<15:8>(v8326)
  t459 = extract<63:56>(v7531)
  t460 = extract<55:48>(v7531)
  t461 = extract<47:40>(v7531)
  t462 = extract<39:32>(v7531)
  t463 = extract<31:24>(v7531)
  t464 = extract<23:16>(v7531)
  t465 = extract<15:8>(v7531)
  t466 = extract<63:56>(v8363)
  t467 = extract<55:48>(v8363)
  t468 = extract<47:40>(v8363)
  t469 = extract<39:32>(v8363)
  t470 = extract<31:24>(v8363)
  t471 = extract<23:16>(v8363)
  t472 = extract<15:8>(v8363)
  t473 = extract<63:56>(v7698)
  t474 = extract<55:48>(v7698)
  t475 = extract<47:40>(v7698)
  t476 = extract<39:32>(v7698)
  t477 = extract<31:24>(v7698)
  t478 = extract<23:16>(v7698)
  t479 = extract<15:8>(v7698)
  t480 = extract<63:56>(v7855)
  t481 = extract<55:48>(v7855)
  t482 = extract<47:40>(v7855)
  t483 = extract<39:32>(v7855)
  t484 = extract<31:24>(v7855)
  t485 = extract<23:16>(v7855)
  t486 = extract<15:8>(v7855)
  t487 = extract<63:56>(v8398)
  t488 = extract<55:48>(v8398)
  t489 = extract<47:40>(v8398)
  t490 = extract<39:32>(v8398)
  t491 = extract<31:24>(v8398)
  t492 = extract<23:16>(v8398)
  t493 = extract<15:8>(v8398)
  t494 = extract<63:56>(v8424)
  t495 = extract<55:48>(v8424)
  t496 = extract<47:40>(v8424)
  t497 = extract<39:32>(v8424)
  t498 = extract<31:24>(v8424)
  t499 = extract<23:16>(v8424)
  t500 = extract<15:8>(v8424)
  t501 = extract<63:56>(v7998)
  t502 = extract<55:48>(v7998)
  t503 = extract<47:40>(v7998)
  t504 = extract<39:32>(v7998)
  t505 = extract<31:24>(v7998)
  t506 = extract<23:16>(v7998)
  t507 = extract<15:8>(v7998)
  t508 = extract<63:56>(v8618)
  t509 = extract<55:48>(v8618)
  t510 = extract<47:40>(v8618)
  t511 = extract<39:32>(v8618)
  t512 = extract<31:24>(v8618)
  t513 = extract<23:16>(v8618)
  t514 = extract<15:8>(v8618)
  t515 = concat(v8627, v8628, v8629, v8630, v8631, v8632, v8633, v8634, v8592, v8593, v8594, v8595, v8596, v8597, v8598, v8599)
  t516 = concat(v8438, v8439, v8440, v8441, v8442, v8443, v8444, v8445, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t517 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v8427, v8428, v8429, v8430, v8431, v8432, v8433, v8434)
  t518 = concat(v8414, v8415, v8416, v8417, v8418, v8419, v8420, v8421, v8401, v8402, v8403, v8404, v8405, v8406, v8407, v8408)
  t519 = concat(v8388, v8389, v8390, v8391, v8392, v8393, v8394, v8395, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t520 = concat(v8377, v8378, v8379, v8380, v8381, v8382, v8383, v8384, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t521 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v8366, v8367, v8368, v8369, v8370, v8371, v8372, v8373)
  t522 = concat(v8353, v8354, v8355, v8356, v8357, v8358, v8359, v8360, v8340, v8341, v8342, v8343, v8344, v8345, v8346, v8347)
  t523 = concat(v8329, v8330, v8331, v8332, v8333, v8334, v8335, v8336, v8316, v8317, v8318, v8319, v8320, v8321, v8322, v8323)
  t524 = concat(v8290, v8291, v8292, v8293, v8294, v8295, v8296, v8297, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t525 = concat(v8277, v8278, v8279, v8280, v8281, v8282, v8283, v8284, v8264, v8265, v8266, v8267, v8268, v8269, v8270, v8271)
  t526 = extract<63:56>(v9079)
  t527 = extract<55:48>(v9079)
  t528 = extract<47:40>(v9079)
  t529 = extract<39:32>(v9079)
  t530 = extract<31:24>(v9079)
  t531 = extract<23:16>(v9079)
  t532 = extract<15:8>(v9079)
  t533 = (v10333 - v10340)
  t534 = extract<63:56>(v10021)
  t535 = extract<55:48>(v10021)
  t536 = extract<47:40>(v10021)
  t537 = extract<39:32>(v10021)
  t538 = extract<31:24>(v10021)
  t539 = extract<23:16>(v10021)
  t540 = extract<15:8>(v10021)
  t541 = extract<63:56>(v10318)
  t542 = extract<55:48>(v10318)
  t543 = extract<47:40>(v10318)
  t544 = extract<39:32>(v10318)
  t545 = extract<31:24>(v10318)
  t546 = extract<23:16>(v10318)
  t547 = extract<15:8>(v10318)
  t548 = (v10427 - v10434)
  t549 = (v10497 - v10504)
  t550 = extract<63:56>(v10541)
  t551 = extract<55:48>(v10541)
  t552 = extract<47:40>(v10541)
  t553 = extract<39:32>(v10541)
  t554 = extract<31:24>(v10541)
  t555 = extract<23:16>(v10541)
  t556 = extract<15:8>(v10541)
  t557 = extract<63:56>(v10566)
  t558 = extract<55:48>(v10566)
  t559 = extract<47:40>(v10566)
  t560 = extract<39:32>(v10566)
  t561 = extract<31:24>(v10566)
  t562 = extract<23:16>(v10566)
  t563 = extract<15:8>(v10566)
  t564 = (v10591 - v10534)
  t565 = extract<31:0>(v10566)
  t566 = (v10606 + zext<?>(v10600))
  t567 = (v10534 - 0x1)
  t568 = ((v10609 + 0xffffffff) + zext<?>(v10620))
  t569 = (v10626 - extract<31:0>(v10584))
  t570 = (v10760 - v10767)
  t571 = extract<31:0>(v10784)
  t572 = extract<63:56>(v10745)
  t573 = extract<55:48>(v10745)
  t574 = extract<47:40>(v10745)
  t575 = extract<39:32>(v10745)
  t576 = extract<31:24>(v10745)
  t577 = extract<23:16>(v10745)
  t578 = extract<15:8>(v10745)
  t579 = (v10847 - v10865)
  t580 = ((v10880 == 1) ? 0x1 : 0x0)
  t581 = extract<31:0>(v10882)
  t582 = (v10942 - v10949)
  t583 = extract<31:0>(v10966)
  t584 = (v10989 & v10968)
  t585 = ((((v10512 == 1) ? 0x1 : 0x0) & ((v10348 == 1) ? 0x1 : 0x0)) & ((v10442 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v11021)
  t587 = extract<63:56>(v11115)
  t588 = extract<55:48>(v11115)
  t589 = extract<47:40>(v11115)
  t590 = extract<39:32>(v11115)
  t591 = extract<31:24>(v11115)
  t592 = extract<23:16>(v11115)
  t593 = extract<15:8>(v11115)
  t594 = extract<31:0>(v11115)
  t595 = extract<63:56>(v11139)
  t596 = extract<55:48>(v11139)
  t597 = extract<47:40>(v11139)
  t598 = extract<39:32>(v11139)
  t599 = extract<31:24>(v11139)
  t600 = extract<23:16>(v11139)
  t601 = extract<15:8>(v11139)
  t602 = extract<63:56>(v11131)
  t603 = extract<55:48>(v11131)
  t604 = extract<47:40>(v11131)
  t605 = extract<39:32>(v11131)
  t606 = extract<63:56>(v11219)
  t607 = extract<55:48>(v11219)
  t608 = extract<47:40>(v11219)
  t609 = extract<39:32>(v11219)
  t610 = extract<31:24>(v11219)
  t611 = extract<23:16>(v11219)
  t612 = extract<15:8>(v11219)
  t613 = extract<63:56>(v11255)
  t614 = extract<55:48>(v11255)
  t615 = extract<47:40>(v11255)
  t616 = extract<39:32>(v11255)
  t617 = extract<31:24>(v11255)
  t618 = extract<23:16>(v11255)
  t619 = extract<15:8>(v11255)
  t620 = extract<63:56>(v11313)
  t621 = extract<55:48>(v11313)
  t622 = extract<47:40>(v11313)
  t623 = extract<39:32>(v11313)
  t624 = extract<31:24>(v11313)
  t625 = extract<23:16>(v11313)
  t626 = extract<15:8>(v11313)
  t627 = extract<63:56>(v11406)
  t628 = extract<55:48>(v11406)
  t629 = extract<47:40>(v11406)
  t630 = extract<39:32>(v11406)
  t631 = extract<31:24>(v11406)
  t632 = extract<23:16>(v11406)
  t633 = extract<15:8>(v11406)
  t634 = extract<63:56>(v13163)
  t635 = extract<55:48>(v13163)
  t636 = extract<47:40>(v13163)
  t637 = extract<39:32>(v13163)
  t638 = extract<31:24>(v13163)
  t639 = extract<23:16>(v13163)
  t640 = extract<15:8>(v13163)
  t641 = ((((v10442 == 1) ? 0x1 : 0x0) & ((v10348 == 1) ? 0x1 : 0x0)) & ((v10512 == 1) ? 0x1 : 0x0))
  t642 = zext<?>(v13213)
  t643 = extract<63:56>(v13410)
  t644 = extract<55:48>(v13410)
  t645 = extract<47:40>(v13410)
  t646 = extract<39:32>(v13410)
  t647 = extract<31:24>(v13410)
  t648 = extract<23:16>(v13410)
  t649 = extract<15:8>(v13410)
  t650 = extract<63:56>(v13585)
  t651 = extract<55:48>(v13585)
  t652 = extract<47:40>(v13585)
  t653 = extract<39:32>(v13585)
  t654 = extract<31:24>(v13585)
  t655 = extract<23:16>(v13585)
  t656 = extract<15:8>(v13585)
  t657 = extract<63:56>(v13669)
  t658 = extract<55:48>(v13669)
  t659 = extract<47:40>(v13669)
  t660 = extract<39:32>(v13669)
  t661 = extract<31:24>(v13669)
  t662 = extract<23:16>(v13669)
  t663 = extract<15:8>(v13669)
  t664 = (v13855 - v13847)
  t665 = (extract<31:0>(v13899) + zext<?>(v13893))
  t666 = extract<63:56>(v14018)
  t667 = extract<55:48>(v14018)
  t668 = extract<47:40>(v14018)
  t669 = extract<39:32>(v14018)
  t670 = extract<31:24>(v14018)
  t671 = extract<23:16>(v14018)
  t672 = extract<15:8>(v14018)
  t673 = extract<63:56>(v14648)
  t674 = extract<55:48>(v14648)
  t675 = extract<47:40>(v14648)
  t676 = extract<39:32>(v14648)
  t677 = extract<31:24>(v14648)
  t678 = extract<23:16>(v14648)
  t679 = extract<15:8>(v14648)
  t680 = extract<63:56>(v14687)
  t681 = extract<55:48>(v14687)
  t682 = extract<47:40>(v14687)
  t683 = extract<39:32>(v14687)
  t684 = extract<31:24>(v14687)
  t685 = extract<23:16>(v14687)
  t686 = extract<15:8>(v14687)
  t687 = extract<63:56>(v14726)
  t688 = extract<55:48>(v14726)
  t689 = extract<47:40>(v14726)
  t690 = extract<39:32>(v14726)
  t691 = extract<31:24>(v14726)
  t692 = extract<23:16>(v14726)
  t693 = extract<15:8>(v14726)
  t694 = extract<63:56>(v14763)
  t695 = extract<55:48>(v14763)
  t696 = extract<47:40>(v14763)
  t697 = extract<39:32>(v14763)
  t698 = extract<31:24>(v14763)
  t699 = extract<23:16>(v14763)
  t700 = extract<15:8>(v14763)
  t701 = extract<63:56>(v14128)
  t702 = extract<55:48>(v14128)
  t703 = extract<47:40>(v14128)
  t704 = extract<39:32>(v14128)
  t705 = extract<31:24>(v14128)
  t706 = extract<23:16>(v14128)
  t707 = extract<15:8>(v14128)
  t708 = extract<63:56>(v14160)
  t709 = extract<55:48>(v14160)
  t710 = extract<47:40>(v14160)
  t711 = extract<39:32>(v14160)
  t712 = extract<31:24>(v14160)
  t713 = extract<23:16>(v14160)
  t714 = extract<15:8>(v14160)
  t715 = extract<63:56>(v14392)
  t716 = extract<55:48>(v14392)
  t717 = extract<47:40>(v14392)
  t718 = extract<39:32>(v14392)
  t719 = extract<31:24>(v14392)
  t720 = extract<23:16>(v14392)
  t721 = extract<15:8>(v14392)
  t722 = extract<63:56>(v14482)
  t723 = extract<55:48>(v14482)
  t724 = extract<47:40>(v14482)
  t725 = extract<39:32>(v14482)
  t726 = extract<31:24>(v14482)
  t727 = extract<23:16>(v14482)
  t728 = extract<15:8>(v14482)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181588ee4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812b7824: mov rbp, rsp
    rbp = v2770;

    // 0x1812b782e: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1812b7836: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1812b785e: mov rax, rdi
    rax = v2822;

    // 0x1812b7877: mov r10, r12
    r10 = v2673;

    // 0x1812b787a: mov r12, rsi
    r12 = v2794;

    // 0x1812b7881: mov r8, rdi
    r8 = v2858;

    // 0x1812b788f: mov rcx, r14
    rcx = v2873;

    // 0x1812b7895: mov rdi, rcx
    rdi = v2877;

    // 0x1812b78a8: mov rdi, rsi
    rdi = v2897;

    // 0x1812b78ab: imul rdi, r8
    rdi = v2905;

    // 0x1812b78de: mov rbx, r9
    rbx = v2958;

    // 0x1812b7901: imul r9, rbx
    r9 = v2989;

    // 0x1812b792d: imul rsi, r11
    rsi = v3066;

    // 0x1812b797a: add r9, r8
    r9 = v3105;

    // 0x1812b7995: mov rdi, qword ptr [r10]
    rdi = v2710;

    // 0x1812b799f: mov rdi, qword ptr [r10 + 8]
    rdi = v2059;

    // 0x1812b79aa: mov rdi, qword ptr [r10 + 0x38]
    rdi = v2050;

    // 0x1812b79b2: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2234;

    // 0x1812b79d0: mov rdi, qword ptr [r10 + 0x78]
    rdi = v2048;

    // 0x1812b79db: mov rdi, qword ptr [r10 + 0x80]
    rdi = v2049;

    // 0x1812b79f4: mov rdi, qword ptr [r10 + 0xa0]
    rdi = v2055;

    // 0x1812b7a02: mov rdi, qword ptr [r10 + 0xb8]
    rdi = v2054;

    // 0x1812b7a10: mov rdi, qword ptr [r10 + 0xc8]
    rdi = v2051;

    // 0x1812b7a1e: mov r15, qword ptr [r10 + 0xf0]
    r15 = v2247;

    // 0x1812b7a33: mov r11, qword ptr [r10 + 0x120]
    r11 = v2058;

    // 0x1812b7a41: mov rdi, qword ptr [r10 + 0x138]
    rdi = v2053;

    // 0x1812b7a4f: mov r9, qword ptr [r10 + 0x170]
    r9 = v2411;

    // 0x1812b7a56: mov rdi, qword ptr [r10 + 0x178]
    rdi = v2057;

    // 0x1812b7a79: mov rdi, r14
    rdi = v2873;

    // 0x1812b7a7c: sub rdi, r9
    rdi = v3425;

    // 0x1812b7a7f: mov rdx, rax
    rdx = v2824;

    // 0x1812b7a82: or rdx, rbx
    rdx = v2960;

    // 0x1812b7a85: imul rdi, rdx
    rdi = v3427;

    // 0x1812b7a97: mov r8, r9
    r8 = v3395;

    // 0x1812b7a9a: mov rax, r9
    rax = v3395;

    // 0x1812b7aac: mov r9, r8
    r9 = v3496;

    // 0x1812b7ab3: or rdi, r9
    rdi = v3461;

    // 0x1812b7ab6: mov r9, rax
    r9 = v3470;

    // 0x1812b7ae2: or r8, r10
    r8 = v3562;

    // 0x1812b7ae5: mov rdi, r14
    rdi = v2873;

    // 0x1812b7aeb: imul rdi, rdx
    rdi = v3585;

    // 0x1812b7b04: mov rdi, r14
    rdi = v2873;

    // 0x1812b7b07: sub rdi, r15
    rdi = t1;

    // 0x1812b7b0a: mov r9, rdi
    r9 = v3630;

    // 0x1812b7b0d: sub r9, r8
    r9 = t2;

    // 0x1812b7b1a: add r10, r9
    r10 = t3;

    // 0x1812b7b1d: imul r10, rdx
    r10 = v3650;

    // 0x1812b7b21: add r8, r15
    r8 = t4;

    // 0x1812b7b24: add r8, r10
    r8 = t5;

    // 0x1812b7b42: mov r9, rdi
    r9 = v3630;

    // 0x1812b7b45: sub r9, r8
    r9 = t6;

    // 0x1812b7b52: add r10, r9
    r10 = t7;

    // 0x1812b7b69: imul r10, rdx
    r10 = v3712;

    // 0x1812b7b6d: lea r8, [rax + r15]
    r8 = t8;

    // 0x1812b7b75: mov r8, rdx
    r8 = v3437;

    // 0x1812b7b78: imul r8, rdi
    r8 = v3630;

    // 0x1812b7bbe: mov r8, rdi
    r8 = v3630;

    // 0x1812b7bc1: sub r8, rsi
    r8 = t9;

    // 0x1812b7bce: add r9, r8
    r9 = t10;

    // 0x1812b7bd1: imul r9, rdx
    r9 = v3857;

    // 0x1812b7bd5: add rsi, r15
    rsi = t11;

    // 0x1812b7bd8: add rsi, r9
    rsi = t12;

    // 0x1812b7c10: mov r8, rdi
    r8 = v3630;

    // 0x1812b7c13: sub r8, rsi
    r8 = t13;

    // 0x1812b7c20: add r9, r8
    r9 = t14;

    // 0x1812b7c23: imul r9, rdx
    r9 = v3938;

    // 0x1812b7c27: add rsi, r15
    rsi = t15;

    // 0x1812b7c2e: add rsi, r9
    rsi = t16;

    // 0x1812b7c66: sub rdi, rsi
    rdi = t17;

    // 0x1812b7c73: add r8, rdi
    r8 = t18;

    // 0x1812b7c76: imul r8, rdx
    r8 = v4028;

    // 0x1812b7c7a: add rsi, r15
    rsi = t19;

    // 0x1812b7c7d: add rsi, r8
    rsi = t20;

    // 0x1812b7cba: imul rdi, rdx
    rdi = v4101;

    // 0x1812b7ce4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3029;

    // 0x1812b7ce8: imul rdx, rdi
    rdx = v4140;

    // 0x1812b7d24: mov r8, r12
    r8 = v2856;

    // 0x1812b7d37: imul rdx, rdi
    rdx = v4236;

    // 0x1812b7d7a: mov rax, r8
    rax = v4224;

    // 0x1812b7dcb: mov rax, qword ptr [rbp - 0x30]
    rax = v3302;

    // 0x1812b7dcf: mov rbx, rax
    rbx = v4401;

    // 0x1812b7dd2: xor rbx, r11
    rbx = v4399;

    // 0x1812b7dd9: mov rcx, rbx
    rcx = v4412;

    // 0x1812b7de0: mov r10, rbx
    r10 = v4412;

    // 0x1812b7e08: mov r14, rax
    r14 = v4401;

    // 0x1812b7e0b: xor r14, rbx
    r14 = v4462;

    // 0x1812b7e12: mov rcx, r14
    rcx = v4473;

    // 0x1812b7e19: mov rdi, r14
    rdi = v4473;

    // 0x1812b7e2d: mov r13, rax
    r13 = v4401;

    // 0x1812b7e30: xor r13, r15
    r13 = v4502;

    // 0x1812b7e37: mov rcx, r13
    rcx = v4513;

    // 0x1812b7e3e: mov rsi, r13
    rsi = v4513;

    // 0x1812b7e60: mov r14, rax
    r14 = v4401;

    // 0x1812b7e63: xor r14, rbx
    r14 = v4564;

    // 0x1812b7e6a: mov rcx, r14
    rcx = v4575;

    // 0x1812b7e71: mov r15, r14
    r15 = v4575;

    // 0x1812b7e82: mov rax, qword ptr [rbp - 0x10]
    rax = v3029;

    // 0x1812b7e86: imul r12, rax
    r12 = v4307;

    // 0x1812b7e8a: imul r9, rax
    r9 = v4347;

    // 0x1812b7e8e: imul r8, rax
    r8 = v4374;

    // 0x1812b7e92: imul rdx, rax
    rdx = v4443;

    // 0x1812b7f13: mov rax, qword ptr [rbp - 0x60]
    rax = v2960;

    // 0x1812b7f1d: mov rsi, rcx
    rsi = v4789;

    // 0x1812b7f20: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3354;

    // 0x1812b7f3d: sub rdx, rcx
    rdx = t21;

    // 0x1812b7f40: add rdx, qword ptr [r8 + rdi]
    rdx = v4832;

    // 0x1812b7f55: mov r12, qword ptr [rbp - 0x38]
    r12 = v4224;

    // 0x1812b7f5c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4278;

    // 0x1812b7fc7: mov rdi, rdx
    rdi = v4963;

    // 0x1812b7fd4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3470;

    // 0x1812b7fd8: mov rdx, rbx
    rdx = v4975;

    // 0x1812b7fdb: xor rdx, r8
    rdx = v4973;

    // 0x1812b7fe2: mov rcx, rdx
    rcx = v4986;

    // 0x1812b7fe9: mov rsi, rdx
    rsi = v4986;

    // 0x1812b7ff0: shr rsi, cl
    rsi = v5001;

    // 0x1812b8000: mov r10, rbx
    r10 = v4975;

    // 0x1812b8003: xor r10, r9
    r10 = v5022;

    // 0x1812b800a: mov rcx, r10
    rcx = v5033;

    // 0x1812b8011: mov r11, r10
    r11 = v5033;

    // 0x1812b8026: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3029;

    // 0x1812b802a: imul r14, rcx
    r14 = v4882;

    // 0x1812b802e: imul r15, rcx
    r15 = v4909;

    // 0x1812b8032: imul r13, rcx
    r13 = v4936;

    // 0x1812b8036: imul rdi, rcx
    rdi = v4971;

    // 0x1812b806c: mov r9, rbx
    r9 = v4975;

    // 0x1812b806f: mov r8, rbx
    r8 = v4975;

    // 0x1812b8072: xor r9, rsi
    r9 = v5153;

    // 0x1812b8079: mov rcx, r9
    rcx = v5166;

    // 0x1812b8080: mov r10, r9
    r10 = v5166;

    // 0x1812b80b7: mov r10, rbx
    r10 = v4975;

    // 0x1812b80ba: xor r10, rsi
    r10 = v5242;

    // 0x1812b80c1: mov rcx, r10
    rcx = v5253;

    // 0x1812b80c8: mov rbx, r10
    rbx = v5253;

    // 0x1812b80f2: mov rbx, rsi
    rbx = v5324;

    // 0x1812b810f: mov rcx, rax
    rcx = v5350;

    // 0x1812b8112: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5363;

    // 0x1812b8123: or rcx, r10
    rcx = v5383;

    // 0x1812b8129: or rcx, qword ptr [rbp - 0x58]
    rcx = v5397;

    // 0x1812b812d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3356;

    // 0x1812b8134: imul rcx, rax
    rcx = v5411;

    // 0x1812b8138: mov rdx, rcx
    rdx = v5413;

    // 0x1812b814c: mov rcx, rax
    rcx = v5411;

    // 0x1812b816b: mov rax, qword ptr [rbp - 0x20]
    rax = v4629;

    // 0x1812b818d: add rdx, qword ptr [r13 + rcx]
    rdx = v5444;

    // 0x1812b81a6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4278;

    // 0x1812b81ba: mov r13, rax
    r13 = v5535;

    // 0x1812b81d7: mov rdx, r8
    rdx = v5157;

    // 0x1812b81da: mov rdi, r8
    rdi = v5157;

    // 0x1812b81dd: xor rdi, rax
    rdi = v5562;

    // 0x1812b81e4: mov rcx, rdi
    rcx = v5575;

    // 0x1812b81eb: mov r10, rdi
    r10 = v5575;

    // 0x1812b8209: mov r15, r10
    r15 = v5621;

    // 0x1812b8216: mov rdi, rdx
    rdi = v5564;

    // 0x1812b8219: xor rdi, rsi
    rdi = v5627;

    // 0x1812b8220: mov rcx, rdi
    rcx = v5638;

    // 0x1812b8227: mov rax, rdi
    rax = v5638;

    // 0x1812b823e: mov r14, rdx
    r14 = v5564;

    // 0x1812b8241: xor r14, r10
    r14 = v5674;

    // 0x1812b8248: mov rcx, r14
    rcx = v5685;

    // 0x1812b824f: mov rdi, r14
    rdi = v5685;

    // 0x1812b8271: mov r10, rdx
    r10 = v5564;

    // 0x1812b8274: xor r10, rsi
    r10 = v5736;

    // 0x1812b827b: mov rcx, r10
    rcx = v5747;

    // 0x1812b8282: mov r14, r10
    r14 = v5747;

    // 0x1812b82b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3029;

    // 0x1812b82b4: imul r13, rsi
    r13 = v5543;

    // 0x1812b82bf: imul r8, rsi
    r8 = v5606;

    // 0x1812b82f4: mov r14, rdx
    r14 = v5564;

    // 0x1812b82f7: mov r8, rdx
    r8 = v5564;

    // 0x1812b82fa: xor r14, r10
    r14 = v5888;

    // 0x1812b8301: mov rcx, r14
    rcx = v5901;

    // 0x1812b8308: mov r15, r14
    r15 = v5901;

    // 0x1812b833b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2858;

    // 0x1812b834e: sub rax, rdi
    rax = v5995;

    // 0x1812b835b: imul rax, rcx
    rax = v5997;

    // 0x1812b837b: xor r8, rsi
    r8 = v6058;

    // 0x1812b8382: mov rcx, r8
    rcx = v6067;

    // 0x1812b8389: mov rdx, r8
    rdx = v6067;

    // 0x1812b83a4: add rax, rdi
    rax = v6018;

    // 0x1812b83a7: mov rcx, rdx
    rcx = v6107;

    // 0x1812b83c8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3302;

    // 0x1812b83cc: xor rdi, rdx
    rdi = v6157;

    // 0x1812b83d3: mov rcx, rdi
    rcx = v6168;

    // 0x1812b83da: mov r8, rdi
    r8 = v6168;

    // 0x1812b83e4: add rsi, rax
    rsi = v6125;

    // 0x1812b83f6: mov rax, rsi
    rax = v6197;

    // 0x1812b8409: imul r14, qword ptr [rbp - 0x88]
    r14 = v6246;

    // 0x1812b8411: mov r11, rax
    r11 = v6236;

    // 0x1812b842c: add r14, r15
    r14 = v6254;

    // 0x1812b8449: mov r9, qword ptr [rbp - 0x20]
    r9 = v5482;

    // 0x1812b844d: mov rdi, r9
    rdi = v6318;

    // 0x1812b8450: xor rdi, rax
    rdi = v6316;

    // 0x1812b8457: mov rcx, rdi
    rcx = v6329;

    // 0x1812b845e: mov rdx, rdi
    rdx = v6329;

    // 0x1812b8475: mov r10, r9
    r10 = v6318;

    // 0x1812b8478: xor r10, rdi
    r10 = v6365;

    // 0x1812b847f: mov rcx, r10
    rcx = v6376;

    // 0x1812b8486: mov r13, r10
    r13 = v6376;

    // 0x1812b849b: mov rax, qword ptr [rbp - 0x38]
    rax = v4224;

    // 0x1812b84a1: mov r8, qword ptr [rbp - 0x10]
    r8 = v3029;

    // 0x1812b84af: imul r12, rax
    r12 = v6308;

    // 0x1812b84c8: mov r10, rax
    r10 = v6474;

    // 0x1812b84d9: mov rdi, r9
    rdi = v6318;

    // 0x1812b84dc: xor rdi, rax
    rdi = v6489;

    // 0x1812b84e3: mov rcx, rdi
    rcx = v6500;

    // 0x1812b84ea: mov r13, rdi
    r13 = v6500;

    // 0x1812b851b: mov rdi, r9
    rdi = v6318;

    // 0x1812b851e: xor rdi, rbx
    rdi = v6563;

    // 0x1812b8525: mov rcx, rdi
    rcx = v6574;

    // 0x1812b852c: mov r13, rdi
    r13 = v6574;

    // 0x1812b8566: xor r9, r10
    r9 = v6656;

    // 0x1812b856d: mov rcx, r9
    rcx = v6665;

    // 0x1812b8574: mov r13, r9
    r13 = v6665;

    // 0x1812b857b: shr r13, cl
    r13 = v6680;

    // 0x1812b8592: sub r11, r15
    r11 = v6723;

    // 0x1812b85d0: add rcx, rax
    rcx = v6783;

    // 0x1812b85da: mov rax, qword ptr [rbp - 0x180]
    rax = v3211;

    // 0x1812b85e1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5469;

    // 0x1812b85e8: sub rcx, rax
    rcx = t22;

    // 0x1812b85eb: mov r10, qword ptr [rbp - 0x18]
    r10 = v6433;

    // 0x1812b85ef: or r10, rdx
    r10 = v6846;

    // 0x1812b85f2: imul rcx, r10
    rcx = v6838;

    // 0x1812b85f6: mov rdi, r10
    rdi = v6848;

    // 0x1812b85fd: add rcx, rax
    rcx = t23;

    // 0x1812b8611: mov r14, qword ptr [rbp - 0x70]
    r14 = v3224;

    // 0x1812b8615: imul rax, r14
    rax = t24;

    // 0x1812b8619: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3412;

    // 0x1812b8620: sub r14, rsi
    r14 = v6893;

    // 0x1812b8623: mov r11, qword ptr [rbp - 0x80]
    r11 = v5962;

    // 0x1812b8627: mov rcx, r11
    rcx = v6909;

    // 0x1812b862e: mov r15, qword ptr [rbp - 0x40]
    r15 = v6040;

    // 0x1812b8632: mov rdx, r15
    rdx = v6917;

    // 0x1812b8635: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6005;

    // 0x1812b863c: or rdx, r13
    rdx = v6921;

    // 0x1812b863f: add rsi, rcx
    rsi = v6913;

    // 0x1812b8642: mov r9, qword ptr [rbp - 0x50]
    r9 = v3470;

    // 0x1812b8646: sub r9, rsi
    r9 = v6938;

    // 0x1812b864d: add rcx, r9
    rcx = v6948;

    // 0x1812b8650: sub r14, rcx
    r14 = v6901;

    // 0x1812b8653: sub rax, rsi
    rax = v6895;

    // 0x1812b865a: sub rax, r9
    rax = v6968;

    // 0x1812b865d: mov rdx, r14
    rdx = v6960;

    // 0x1812b8660: mov r10, qword ptr [rbp - 0x88]
    r10 = v5350;

    // 0x1812b8667: imul rdx, r10
    rdx = v6986;

    // 0x1812b866b: add rcx, rdx
    rcx = v6990;

    // 0x1812b866e: sub rax, rdx
    rax = t25;

    // 0x1812b8671: sub r14, rdx
    r14 = t26;

    // 0x1812b8674: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4789;

    // 0x1812b867c: add rcx, rax
    rcx = v6994;

    // 0x1812b867f: sub r14, rax
    r14 = v7010;

    // 0x1812b8682: imul r14, rdi
    r14 = v7032;

    // 0x1812b8686: add r14, rcx
    r14 = t27;

    // 0x1812b8697: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3263;

    // 0x1812b869e: sub r9, rdi
    r9 = v7065;

    // 0x1812b86a6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3250;

    // 0x1812b86aa: sbb rcx, rdx
    rcx = v7077;

    // 0x1812b86b1: mov r12, qword ptr [rbp - 0x10]
    r12 = v3029;

    // 0x1812b86bc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6474;

    // 0x1812b86c5: mov r12, qword ptr [rbp - 0x38]
    r12 = v4224;

    // 0x1812b86d2: mov rax, qword ptr [rbp - 0x60]
    rax = v2960;

    // 0x1812b86e5: add r9, rdi
    r9 = v7067;

    // 0x1812b8705: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3276;

    // 0x1812b870c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3328;

    // 0x1812b8713: sub rdx, rdi
    rdx = t28;

    // 0x1812b8716: mov rax, r11
    rax = v6909;

    // 0x1812b871d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3354;

    // 0x1812b8721: add r14, rcx
    r14 = v7235;

    // 0x1812b8724: sub rcx, rdi
    rcx = t29;

    // 0x1812b8727: sub rcx, rax
    rcx = v7245;

    // 0x1812b872a: sub rdx, rax
    rdx = v7221;

    // 0x1812b872d: add rax, rdi
    rax = v7219;

    // 0x1812b8730: mov r12, r13
    r12 = v6921;

    // 0x1812b8733: imul rcx, r13
    rcx = v7253;

    // 0x1812b8737: add rax, rcx
    rax = t30;

    // 0x1812b873a: sub rdx, rcx
    rdx = t31;

    // 0x1812b873d: mov rcx, r10
    rcx = v6988;

    // 0x1812b8740: or rcx, rbx
    rcx = v7299;

    // 0x1812b8743: or rcx, r15
    rcx = v7301;

    // 0x1812b8746: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6848;

    // 0x1812b874d: imul rdx, rcx
    rdx = v7291;

    // 0x1812b8751: add rdx, rax
    rdx = t32;

    // 0x1812b8765: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3289;

    // 0x1812b876c: imul rcx, rax
    rcx = t33;

    // 0x1812b8770: mov r8, qword ptr [rbp - 0x50]
    r8 = v3470;

    // 0x1812b8774: sub rax, r8
    rax = v7349;

    // 0x1812b8777: mov rdx, r11
    rdx = v6909;

    // 0x1812b8788: mov r11, qword ptr [rbp - 0x190]
    r11 = v4197;

    // 0x1812b8797: sub r11, r9
    r11 = v7373;

    // 0x1812b879a: imul r11, r13
    r11 = v7381;

    // 0x1812b879e: add rdx, r11
    rdx = v7389;

    // 0x1812b87a1: sub rax, rdx
    rax = t34;

    // 0x1812b87a4: sub rsi, r9
    rsi = v7375;

    // 0x1812b87aa: sub rcx, r9
    rcx = v7351;

    // 0x1812b87ad: sub rcx, r11
    rcx = t35;

    // 0x1812b87b0: add r11, r9
    r11 = v7389;

    // 0x1812b87b7: sub rax, rsi
    rax = v7401;

    // 0x1812b87ba: sub rcx, rsi
    rcx = v7433;

    // 0x1812b87bd: add r11, rsi
    r11 = v7441;

    // 0x1812b87c0: mov rdx, rax
    rdx = v7453;

    // 0x1812b87c3: imul rdx, r10
    rdx = v7477;

    // 0x1812b87c7: sub rcx, rdx
    rcx = t36;

    // 0x1812b87ca: sub rax, rdx
    rax = t37;

    // 0x1812b87cd: add r11, rdx
    r11 = t38;

    // 0x1812b87d4: sub rax, rcx
    rax = v7491;

    // 0x1812b87d7: add r11, rcx
    r11 = v7499;

    // 0x1812b87da: imul rax, rdi
    rax = v7511;

    // 0x1812b87de: add r11, rax
    r11 = t39;

    // 0x1812b87e1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4750;

    // 0x1812b87ef: mov rax, qword ptr [rbp - 0x170]
    rax = v4692;

    // 0x1812b87f9: or rax, qword ptr [rbp - 0x1d0]
    rax = v7550;

    // 0x1812b8803: mov rcx, rax
    rcx = v7564;

    // 0x1812b8810: imul rax, rcx
    rax = v7573;

    // 0x1812b882a: mov rax, qword ptr [rbp - 0x128]
    rax = v5365;

    // 0x1812b8831: or rax, rbx
    rax = v7604;

    // 0x1812b883b: or rax, qword ptr [rbp - 0xc0]
    rax = v7613;

    // 0x1812b884c: mov rcx, rax
    rcx = v7634;

    // 0x1812b8859: imul rax, rcx
    rax = v7643;

    // 0x1812b886a: imul rcx, qword ptr [rbp - 0x1b8]
    rcx = v3315;

    // 0x1812b887d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5091;

    // 0x1812b8888: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5814;

    // 0x1812b8893: mov rax, qword ptr [rbp - 0xe0]
    rax = v3328;

    // 0x1812b889a: sub r8, rax
    r8 = t40;

    // 0x1812b889d: imul r8, rdi
    r8 = v7686;

    // 0x1812b88a1: add r8, rax
    r8 = t41;

    // 0x1812b88ae: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3341;

    // 0x1812b88b5: imul r9, rdx
    r9 = t42;

    // 0x1812b88b9: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3369;

    // 0x1812b88c0: sub rdx, rcx
    rdx = t43;

    // 0x1812b88c3: mov r13, qword ptr [rbp - 0x80]
    r13 = v5962;

    // 0x1812b88cb: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3722;

    // 0x1812b88d2: sub rsi, rcx
    rsi = t44;

    // 0x1812b88d5: sub rsi, r13
    rsi = v7732;

    // 0x1812b88d8: imul rsi, r12
    rsi = v7740;

    // 0x1812b88dc: lea rax, [rcx + r13]
    rax = v7714;

    // 0x1812b88e0: add r13, rsi
    r13 = v7748;

    // 0x1812b88e3: sub rdx, r13
    rdx = t45;

    // 0x1812b88e6: sub r9, rax
    r9 = t46;

    // 0x1812b88e9: add rax, rsi
    rax = t47;

    // 0x1812b88ec: sub r9, rsi
    r9 = t48;

    // 0x1812b88ef: or r15, r10
    r15 = v6988;

    // 0x1812b88f2: imul r15, rdx
    r15 = v7762;

    // 0x1812b88f6: add rax, r15
    rax = t49;

    // 0x1812b88f9: sub r9, r15
    r9 = t50;

    // 0x1812b88fc: sub rdx, r15
    rdx = t51;

    // 0x1812b88ff: mov r10, qword ptr [rbp - 0x58]
    r10 = v4789;

    // 0x1812b8907: add rax, r9
    rax = v7805;

    // 0x1812b890a: sub rdx, r9
    rdx = v7821;

    // 0x1812b890d: imul rdx, rdi
    rdx = v7843;

    // 0x1812b8911: add rdx, rax
    rdx = t52;

    // 0x1812b8914: mov rax, qword ptr [rbp - 0xa8]
    rax = v4840;

    // 0x1812b891b: imul rax, rdi
    rax = v7863;

    // 0x1812b891f: add rax, r14
    rax = t53;

    // 0x1812b893e: mov rsi, rax
    rsi = v7897;

    // 0x1812b8959: mov rsi, rax
    rsi = v7916;

    // 0x1812b895c: mov rax, qword ptr [rbp - 0x98]
    rax = v5495;

    // 0x1812b8963: imul rax, rdi
    rax = v7926;

    // 0x1812b8971: mov rax, qword ptr [rbp - 0x20]
    rax = v5482;

    // 0x1812b8975: sub rax, rcx
    rax = t54;

    // 0x1812b8978: imul rax, rdi
    rax = v7953;

    // 0x1812b897c: add rax, rcx
    rax = t55;

    // 0x1812b8983: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3382;

    // 0x1812b898a: sub rbx, rax
    rbx = t56;

    // 0x1812b898d: imul rbx, rdi
    rbx = v7986;

    // 0x1812b8991: add rbx, rax
    rbx = t57;

    // 0x1812b8994: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5328;

    // 0x1812b89a2: mov rax, qword ptr [rbp - 0x38]
    rax = v4224;

    // 0x1812b89a8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2822;

    // 0x1812b89b1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5229;

    // 0x1812b89c1: mov rax, qword ptr [rbp - 0x60]
    rax = v7147;

    // 0x1812b89c8: mov r14, r10
    r14 = v7829;

    // 0x1812b89cf: or r9, rax
    r9 = v8053;

    // 0x1812b89d2: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v3179;

    // 0x1812b89dd: imul r9, qword ptr [rbp - 0x1e8]
    r9 = v3158;

    // 0x1812b89ea: add rax, qword ptr [rbp - 0x1f0]
    rax = v3105;

    // 0x1812b8a05: sbb rdi, r12
    rdi = v8095;

    // 0x1812b8a08: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7127;

    // 0x1812b8a22: add r9, rax
    r9 = v8125;

    // 0x1812b8a2d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3412;

    // 0x1812b8a3f: mov r13, rsi
    r13 = v8163;

    // 0x1812b8a59: or r15, r13
    r15 = v8176;

    // 0x1812b8a62: mov rax, qword ptr [rbp - 0x138]
    rax = v5829;

    // 0x1812b8a74: mov r10, qword ptr [rbp - 0x200]
    r10 = v2854;

    // 0x1812b8a7b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6815;

    // 0x1812b8a85: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6872;

    // 0x1812b8a90: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7044;

    // 0x1812b8a98: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7173;

    // 0x1812b8aa0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7192;

    // 0x1812b8aa8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7328;

    // 0x1812b8aba: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7589;

    // 0x1812b8ac5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7659;

    // 0x1812b8ade: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7869;

    // 0x1812b8aec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7932;

    // 0x1812b8afa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7965;

    // 0x1812b8b33: or rax, rcx
    rax = v8480;

    // 0x1812b8b40: imul rcx, rax
    rcx = v8503;

    // 0x1812b8b4e: imul rdx, rax
    rdx = v8509;

    // 0x1812b8b52: mov rax, qword ptr [rbp - 0x50]
    rax = v3470;

    // 0x1812b8b56: sub rcx, rax
    rcx = v8505;

    // 0x1812b8b59: mov r8, qword ptr [rbp - 0x88]
    r8 = v5350;

    // 0x1812b8b60: imul rcx, r8
    rcx = v8517;

    // 0x1812b8b64: sub rdx, rax
    rdx = v8511;

    // 0x1812b8b6a: mov rbx, r14
    rbx = v8060;

    // 0x1812b8b71: add rdx, rcx
    rdx = v8527;

    // 0x1812b8b74: add rax, rdx
    rax = v8553;

    // 0x1812b8b7a: mov r14, qword ptr [rbp - 0x18]
    r14 = v6848;

    // 0x1812b8b7e: imul rdx, r14
    rdx = v8569;

    // 0x1812b8b8c: mov rax, qword ptr [rbp - 0x208]
    rax = v3397;

    // 0x1812b8b93: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5456;

    // 0x1812b8b9a: sub rcx, rax
    rcx = t58;

    // 0x1812b8b9d: imul rcx, r14
    rcx = v8606;

    // 0x1812b8ba1: add rcx, rax
    rcx = t59;

    // 0x1812b8bab: mov rax, qword ptr [rbp - 0x150]
    rax = v5844;

    // 0x1812b8bb2: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6107;

    // 0x1812b8bc9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6040;

    // 0x1812b8bd1: add rcx, rax
    rcx = v8637;

    // 0x1812b8be1: imul rax, r8
    rax = v8675;

    // 0x1812b8be8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6216;

    // 0x1812b8c03: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3198;

    // 0x1812b8c0a: sub rdi, rcx
    rdi = v8719;

    // 0x1812b8c20: add rax, rcx
    rax = v8755;

    // 0x1812b8c30: imul rdx, r14
    rdx = v8747;

    // 0x1812b8c79: mov r11, qword ptr [rbp - 0x210]
    r11 = v3237;

    // 0x1812b8c90: add rcx, rax
    rcx = v8860;

    // 0x1812b8ca4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5962;

    // 0x1812b8cc4: add rcx, rdx
    rcx = v8901;

    // 0x1812b8cc7: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8903;

    // 0x1812b8ce3: sub rdx, rsi
    rdx = v8915;

    // 0x1812b8cf3: imul rdi, r8
    rdi = v8947;

    // 0x1812b8d0b: sub rdx, r8
    rdx = v8959;

    // 0x1812b8d1b: imul r9, r14
    r9 = v8991;

    // 0x1812b8d1f: add rax, r11
    rax = v8848;

    // 0x1812b8d25: add rax, rsi
    rax = v9011;

    // 0x1812b8d2b: add rax, r8
    rax = v9027;

    // 0x1812b8d41: mov r12, r10
    r12 = v8259;

    // 0x1812b8d4b: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8815;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8868;

    // 0x180390c4e: mov rsp, r12
    rsp = v9069;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t60;
    zmm0 = t61;
    zmm0 = t62;
    zmm0 = t63;
    zmm0 = t64;
    zmm0 = t65;
    zmm0 = t66;
    zmm0 = t67;
    zmm0 = t68;
    zmm0 = t69;
    zmm0 = t70;

    // 0x180390c85: mov r12, rsp
    r12 = v9892;

    // 0x1807fb370: mov rbp, rsp
    rbp = v9984;

    // 0x1807fb37a: mov r10, r12
    r10 = v9901;

    // 0x1807fb38c: mov rax, qword ptr [r12 + 0xc8]
    rax = v7855;

    // 0x1807fb394: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v9945;

    // 0x1807fb3ff: mov rsi, rdx
    rsi = v10135;

    // 0x1807fb435: imul rdx, rcx
    rdx = v10181;

    // 0x1807fb449: mov rsi, rax
    rsi = v10021;

    // 0x1807fb44c: xor rsi, rdx
    rsi = t71;

    // 0x1807fb44f: imul rsi, rdx
    rsi = t72;

    // 0x1807fb453: mov rcx, rsi
    rcx = v10242;

    // 0x1807fb456: shr rcx, 0x3c
    rcx = t73;

    // 0x1807fb45a: mov r14, rsi
    r14 = v10242;

    // 0x1807fb45d: shr r14, 0x20
    r14 = t74;

    // 0x1807fb461: shr r14, cl
    r14 = t75;

    // 0x1807fb46e: mov r11, rax
    r11 = v10021;

    // 0x1807fb471: xor r11, r8
    r11 = t76;

    // 0x1807fb474: imul r11, r8
    r11 = t77;

    // 0x1807fb478: mov rcx, r11
    rcx = v10282;

    // 0x1807fb47b: shr rcx, 0x3c
    rcx = t78;

    // 0x1807fb47f: mov rbx, r11
    rbx = v10282;

    // 0x1807fb482: shr rbx, 0x20
    rbx = t79;

    // 0x1807fb486: shr rbx, cl
    rbx = t80;

    // 0x1807fb489: xor r14, rsi
    r14 = t81;

    // 0x1807fb48c: imul r14, rdx
    r14 = t82;

    // 0x1807fb490: xor rbx, r11
    rbx = t83;

    // 0x1807fb493: imul rbx, r8
    rbx = t84;

    // 0x1807fb497: xor rbx, r14
    rbx = t85;

    // 0x1807fb4b9: mov rsi, rax
    rsi = v10021;

    // 0x1807fb4bc: xor rsi, rdx
    rsi = t86;

    // 0x1807fb4bf: imul rsi, rdx
    rsi = t87;

    // 0x1807fb4c3: mov rcx, rsi
    rcx = v10376;

    // 0x1807fb4c6: shr rcx, 0x3c
    rcx = t88;

    // 0x1807fb4ca: mov r8, rsi
    r8 = v10376;

    // 0x1807fb4cd: shr r8, 0x20
    r8 = t89;

    // 0x1807fb4d1: shr r8, cl
    r8 = t90;

    // 0x1807fb4d4: xor r8, rsi
    r8 = t91;

    // 0x1807fb4d7: imul r8, rdx
    r8 = t92;

    // 0x1807fb4df: xor r8, r14
    r8 = t93;

    // 0x1807fb4fd: xor rax, rdx
    rax = t94;

    // 0x1807fb500: imul rax, rdx
    rax = t95;

    // 0x1807fb504: mov rcx, rax
    rcx = v10457;

    // 0x1807fb507: shr rcx, 0x3c
    rcx = t96;

    // 0x1807fb50b: mov r8, rax
    r8 = v10457;

    // 0x1807fb50e: shr r8, 0x20
    r8 = t97;

    // 0x1807fb512: shr r8, cl
    r8 = t98;

    // 0x1807fb515: xor r8, rax
    r8 = t99;

    // 0x1807fb518: imul r8, rdx
    r8 = t100;

    // 0x1807fb51c: xor r8, r14
    r8 = t101;

    // 0x1807fb52c: sete r14b
    r14 = t102;

    // 0x1807fb534: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8398;

    // 0x1807fb53c: mov rdx, rcx
    rdx = v10520;

    // 0x1807fb53f: neg rdx
    rdx = t103;

    // 0x1807fb54c: and rdx, r11
    rdx = t104;

    // 0x1807fb54f: mov r13, qword ptr [r12 + 0xa0]
    r13 = v8363;

    // 0x1807fb557: mov r8, r13
    r8 = v10541;

    // 0x1807fb55a: sub r8, rcx
    r8 = t105;

    // 0x1807fb55d: mov rsi, r13
    rsi = v10541;

    // 0x1807fb567: shr rsi, 0x26
    rsi = t106;

    // 0x1807fb572: shr rcx, 0x26
    rcx = t107;

    // 0x1807fb576: and r8, r11
    r8 = t108;

    // 0x1807fb57c: mov r12d, esi
    r12 = t109;

    // 0x1807fb57f: adc r12d, 0
    r12 = t110;

    // 0x1807fb587: adc r12d, -1
    r12 = t111;

    // 0x1807fb58b: sub r12d, ecx
    r12 = t112;

    // 0x1807fb58e: shl r12, 0x26
    r12 = t113;

    // 0x1807fb592: or r12, r8
    r12 = t114;

    // 0x1807fb59f: mov r8, r12
    r8 = v10651;

    // 0x1807fb5a2: xor r8, rdx
    r8 = t115;

    // 0x1807fb5a5: imul r8, rdx
    r8 = t116;

    // 0x1807fb5a9: mov rcx, r8
    rcx = v10669;

    // 0x1807fb5ac: shr rcx, 0x3c
    rcx = t117;

    // 0x1807fb5b0: mov rax, r8
    rax = v10669;

    // 0x1807fb5b3: shr rax, 0x20
    rax = t118;

    // 0x1807fb5b7: shr rax, cl
    rax = t119;

    // 0x1807fb5ba: xor rax, r8
    rax = t120;

    // 0x1807fb5c7: mov rsi, r12
    rsi = v10651;

    // 0x1807fb5ca: xor rsi, r8
    rsi = t121;

    // 0x1807fb5cd: imul rsi, r8
    rsi = t122;

    // 0x1807fb5d1: mov rcx, rsi
    rcx = v10716;

    // 0x1807fb5d4: shr rcx, 0x3c
    rcx = t123;

    // 0x1807fb5d8: mov rbx, rsi
    rbx = v10716;

    // 0x1807fb5db: shr rbx, 0x20
    rbx = t124;

    // 0x1807fb5df: shr rbx, cl
    rbx = t125;

    // 0x1807fb5e2: imul rax, rdx
    rax = t126;

    // 0x1807fb5e6: xor rbx, rsi
    rbx = t127;

    // 0x1807fb5e9: imul rbx, r8
    rbx = t128;

    // 0x1807fb5ed: xor rbx, rax
    rbx = t129;

    // 0x1807fb5ff: sete dl
    rdx = t130;

    // 0x1807fb602: mov r8d, edx
    r8 = t131;

    // 0x1807fb612: mov rsi, r12
    rsi = v10651;

    // 0x1807fb615: xor rsi, rdx
    rsi = t132;

    // 0x1807fb618: imul rsi, rdx
    rsi = t133;

    // 0x1807fb61c: mov rcx, rsi
    rcx = v10807;

    // 0x1807fb61f: shr rcx, 0x3c
    rcx = t134;

    // 0x1807fb623: mov rbx, rsi
    rbx = v10807;

    // 0x1807fb626: shr rbx, 0x20
    rbx = t135;

    // 0x1807fb62a: shr rbx, cl
    rbx = t136;

    // 0x1807fb62d: xor rbx, rsi
    rbx = t137;

    // 0x1807fb630: imul rbx, rdx
    rbx = t138;

    // 0x1807fb634: xor rbx, rax
    rbx = t139;

    // 0x1807fb64a: sete dil
    rdi = t140;

    // 0x1807fb65e: mov rsi, r12
    rsi = v10651;

    // 0x1807fb661: xor rsi, rdx
    rsi = t141;

    // 0x1807fb664: imul rsi, rdx
    rsi = t142;

    // 0x1807fb668: mov rcx, rsi
    rcx = v10902;

    // 0x1807fb66b: shr rcx, 0x3c
    rcx = t143;

    // 0x1807fb66f: mov rbx, rsi
    rbx = v10902;

    // 0x1807fb672: shr rbx, 0x20
    rbx = t144;

    // 0x1807fb676: shr rbx, cl
    rbx = t145;

    // 0x1807fb679: xor rbx, rsi
    rbx = t146;

    // 0x1807fb67c: imul rbx, rdx
    rbx = t147;

    // 0x1807fb680: xor rbx, rax
    rbx = t148;

    // 0x1807fb692: sete al
    rax = t149;

    // 0x1807fb695: mov esi, eax
    rsi = t150;

    // 0x1807fb69a: mov ecx, r8d
    rcx = t131;

    // 0x1807fb6a2: mov edx, edi
    rdx = t151;

    // 0x1807fb6a4: and edx, esi
    rdx = t152;

    // 0x1807fb6a8: and r14b, byte ptr [rbp - 0x10]
    r14 = t153;

    // 0x1807fb6ac: and r14b, byte ptr [rbp - 8]
    r14 = t154;

    // 0x1807fb6b0: movzx ecx, r14b
    rcx = t155;

    // 0x1807fb6bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10023;

    // 0x1807fb6ce: or r9, rax
    r9 = v10062;

    // 0x1807fb6d1: or r9, rdx
    r9 = v11076;

    // 0x1807fb6de: imul rcx, r9
    rcx = v11090;

    // 0x1807fb6ec: mov rax, r9
    rax = v11083;

    // 0x1807fb6ef: mul rdx
    rax = v11096;

    // 0x1807fb6f2: add rdx, rcx
    rdx = v11092;

    // 0x1807fb6ff: imul rcx, r13
    rcx = t156;

    // 0x1807fb70a: mov ecx, ecx
    rcx = t157;

    // 0x1807fb716: imul rdi, rcx
    rdi = t158;

    // 0x1807fb71a: add rdi, qword ptr [r10 + 8]
    rdi = t159;

    // 0x1807fb732: mov rbx, rax
    rbx = v11160;

    // 0x1807fb761: imul rax, rcx
    rax = t160;

    // 0x1807fb765: add rax, qword ptr [r10 + 0x78]
    rax = t161;

    // 0x1807fb77a: imul rax, rcx
    rax = t162;

    // 0x1807fb785: add rax, qword ptr [r10 + 0xb8]
    rax = t163;

    // 0x1807fb79e: mov rax, qword ptr [r10]
    rax = v9924;

    // 0x1807fb7b3: mov rax, qword ptr [r10 + 0x38]
    rax = v8287;

    // 0x1807fb80d: mov rax, qword ptr [r10 + 0x178]
    rax = v8618;

    // 0x1807fb861: mov rax, qword ptr [rax + r15]
    rax = v2234;

    // 0x1807fb872: mov r11, rsi
    r11 = v11050;

    // 0x1807fb875: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10152;

    // 0x1807fb893: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10198;

    // 0x1807fb89a: imul rdx, rsi
    rdx = v11510;

    // 0x1807fb89e: imul rcx, rsi
    rcx = v11500;

    // 0x1807fb8ac: mov r14, qword ptr [rdx + rax]
    r14 = v2234;

    // 0x1807fb8ba: mov rdi, r13
    rdi = v11365;

    // 0x1807fb8bd: xor rdi, rsi
    rdi = v11546;

    // 0x1807fb8c4: mov rcx, rdi
    rcx = v11557;

    // 0x1807fb8cb: mov rdx, rdi
    rdx = v11557;

    // 0x1807fb8f4: mov rdi, r13
    rdi = v11365;

    // 0x1807fb8f7: xor rdi, rsi
    rdi = v11610;

    // 0x1807fb8fe: mov rcx, rdi
    rcx = v11621;

    // 0x1807fb905: mov r10, rdi
    r10 = v11621;

    // 0x1807fb923: mov r15, r13
    r15 = v11365;

    // 0x1807fb926: xor r15, rsi
    r15 = v11668;

    // 0x1807fb92d: mov rcx, r15
    rcx = v11679;

    // 0x1807fb934: mov r9, r15
    r9 = v11679;

    // 0x1807fb95f: mov r10, r13
    r10 = v11365;

    // 0x1807fb969: xor r10, rsi
    r10 = v11736;

    // 0x1807fb970: mov rcx, r10
    rcx = v11758;

    // 0x1807fb977: mov r15, r10
    r15 = v11758;

    // 0x1807fb9c4: mov r10, r13
    r10 = v11365;

    // 0x1807fb9c7: xor r10, rsi
    r10 = v11854;

    // 0x1807fb9ce: mov rcx, r10
    rcx = v11865;

    // 0x1807fb9d5: mov r15, r10
    r15 = v11865;

    // 0x1807fba04: mov rsi, rax
    rsi = v11475;

    // 0x1807fba1e: mov rcx, r14
    rcx = v11544;

    // 0x1807fba3e: sub rdx, r10
    rdx = v12011;

    // 0x1807fba6a: or r14, rcx
    r14 = v11982;

    // 0x1807fba77: mov rsi, r14
    rsi = v12094;

    // 0x1807fba7a: xor rsi, rax
    rsi = v12101;

    // 0x1807fba81: mov rcx, rsi
    rcx = v12112;

    // 0x1807fba88: mov r9, rsi
    r9 = v12112;

    // 0x1807fbaa3: mov rsi, r14
    rsi = v12094;

    // 0x1807fbaa6: xor rsi, rax
    rsi = v12152;

    // 0x1807fbaad: mov rcx, rsi
    rcx = v12163;

    // 0x1807fbab4: mov r8, rsi
    r8 = v12163;

    // 0x1807fbac5: add rdx, r10
    rdx = v11938;

    // 0x1807fbad2: mov rcx, r8
    rcx = v12211;

    // 0x1807fbad5: sub rcx, rdx
    rcx = v12229;

    // 0x1807fbaef: mov r10, r14
    r10 = v12094;

    // 0x1807fbaf2: xor r10, rsi
    r10 = v12249;

    // 0x1807fbaf9: mov rcx, r10
    rcx = v12260;

    // 0x1807fbb00: mov r15, r10
    r15 = v12260;

    // 0x1807fbb1e: mov r10, r14
    r10 = v12094;

    // 0x1807fbb21: xor r10, rsi
    r10 = v12307;

    // 0x1807fbb28: mov rcx, r10
    rcx = v12318;

    // 0x1807fbb2f: mov r13, r10
    r13 = v12318;

    // 0x1807fbb36: shr r13, cl
    r13 = v12333;

    // 0x1807fbb46: mov rcx, rax
    rcx = v12349;

    // 0x1807fbb6e: or rcx, rax
    rcx = v12389;

    // 0x1807fbb7f: xor r14, r10
    r14 = v12416;

    // 0x1807fbb86: mov rcx, r14
    rcx = v12425;

    // 0x1807fbb8d: mov r15, r14
    r15 = v12425;

    // 0x1807fbbdd: mov r13, rax
    r13 = v12519;

    // 0x1807fbbe0: xor r13, rsi
    r13 = v12523;

    // 0x1807fbbe7: mov rcx, r13
    rcx = v12534;

    // 0x1807fbbee: mov r15, r13
    r15 = v12534;

    // 0x1807fbc0f: mov r13, rax
    r13 = v12519;

    // 0x1807fbc12: xor r13, rsi
    r13 = v12583;

    // 0x1807fbc19: mov rcx, r13
    rcx = v12594;

    // 0x1807fbc20: mov r10, r13
    r10 = v12594;

    // 0x1807fbc3e: mov r9, rax
    r9 = v12519;

    // 0x1807fbc41: xor r9, rsi
    r9 = v12641;

    // 0x1807fbc48: mov rcx, r9
    rcx = v12652;

    // 0x1807fbc4f: mov r13, r9
    r13 = v12652;

    // 0x1807fbc66: mov r14, rcx
    r14 = v12683;

    // 0x1807fbc84: mov r9, rax
    r9 = v12519;

    // 0x1807fbc87: xor r9, rsi
    r9 = v12721;

    // 0x1807fbc8e: mov rcx, r9
    rcx = v12732;

    // 0x1807fbc95: mov r15, r9
    r15 = v12732;

    // 0x1807fbce1: mov r13, rsi
    r13 = v12844;

    // 0x1807fbcee: xor rax, rsi
    rax = v12848;

    // 0x1807fbcf5: mov rcx, rax
    rcx = v12857;

    // 0x1807fbcfc: mov r9, rax
    r9 = v12857;

    // 0x1807fbd1a: add r8, rdx
    r8 = v12203;

    // 0x1807fbd1d: mov rdx, r9
    rdx = v12904;

    // 0x1807fbd20: sub rdx, r8
    rdx = v12930;

    // 0x1807fbd2d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10021;

    // 0x1807fbd31: xor rsi, rax
    rsi = t164;

    // 0x1807fbd34: imul rsi, rax
    rsi = t165;

    // 0x1807fbd38: mov rcx, rsi
    rcx = v12951;

    // 0x1807fbd3b: shr rcx, 0x3c
    rcx = t166;

    // 0x1807fbd3f: mov r15, rsi
    r15 = v12951;

    // 0x1807fbd42: shr r15, 0x20
    r15 = t167;

    // 0x1807fbd46: shr r15, cl
    r15 = t168;

    // 0x1807fbd56: xor r15, rsi
    r15 = t169;

    // 0x1807fbd59: imul r15, rax
    r15 = t170;

    // 0x1807fbd5d: xor r15, qword ptr [rbp - 0x18]
    r15 = t171;

    // 0x1807fbd6a: mov rsi, r11
    rsi = v11486;

    // 0x1807fbd7e: sub r9, rdx
    r9 = v13027;

    // 0x1807fbd8c: sub r15, r8
    r15 = v13001;

    // 0x1807fbd8f: sub r15, r10
    r15 = v13054;

    // 0x1807fbd92: sub r15, r9
    r15 = v13062;

    // 0x1807fbd9f: add r14, r15
    r14 = t172;

    // 0x1807fbda2: mov eax, dword ptr [rbp - 0xbc]
    rax = t173;

    // 0x1807fbda8: and al, byte ptr [rbp - 0x60]
    rax = t174;

    // 0x1807fbdab: and al, bl
    rax = t175;

    // 0x1807fbdbf: xor r12, rax
    r12 = t176;

    // 0x1807fbdc2: imul r12, rax
    r12 = t177;

    // 0x1807fbdc6: mov rcx, r12
    rcx = v13123;

    // 0x1807fbdc9: shr rcx, 0x3c
    rcx = t178;

    // 0x1807fbdcd: mov r11, r12
    r11 = v13123;

    // 0x1807fbdd0: shr r11, 0x20
    r11 = t179;

    // 0x1807fbdd4: shr r11, cl
    r11 = t180;

    // 0x1807fbdd7: xor r11, r12
    r11 = t181;

    // 0x1807fbdda: imul r11, rax
    r11 = t182;

    // 0x1807fbdde: xor r11, qword ptr [rbp - 0x80]
    r11 = t183;

    // 0x1807fbde6: sub r11, r8
    r11 = v13163;

    // 0x1807fbde9: sub r11, r10
    r11 = v13181;

    // 0x1807fbdec: mov cl, byte ptr [rbp - 8]
    rcx = t184;

    // 0x1807fbdef: and cl, byte ptr [rbp - 0x10]
    rcx = t185;

    // 0x1807fbdf2: and cl, byte ptr [rbp - 0x68]
    rcx = t186;

    // 0x1807fbdf5: movzx ecx, cl
    rcx = t187;

    // 0x1807fbdfe: mov r8, rcx
    r8 = v13217;

    // 0x1807fbe05: sub r11, r9
    r11 = v13189;

    // 0x1807fbe08: sub r11, r14
    r11 = v13241;

    // 0x1807fbe15: add rcx, r11
    rcx = t188;

    // 0x1807fbe18: add rdx, qword ptr [rbp - 0xc8]
    rdx = v11287;

    // 0x1807fbe1f: add rdx, r9
    rdx = v13267;

    // 0x1807fbe22: add rdx, r14
    rdx = v13275;

    // 0x1807fbe3a: add rax, rcx
    rax = v13293;

    // 0x1807fbe4b: mov r9, qword ptr [rbp - 0x118]
    r9 = v11131;

    // 0x1807fbe52: imul rax, r9
    rax = t189;

    // 0x1807fbe56: mov rcx, r15
    rcx = v13107;

    // 0x1807fbe59: or rcx, r8
    rcx = v13228;

    // 0x1807fbe5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v11058;

    // 0x1807fbe60: or r14, qword ptr [rbp - 0xd0]
    r14 = v10135;

    // 0x1807fbe6b: mov r15, qword ptr [rbp - 0x18]
    r15 = v13037;

    // 0x1807fbe6f: or r14, r15
    r14 = v13354;

    // 0x1807fbe72: or r14, r13
    r14 = v13374;

    // 0x1807fbe75: or r14, rcx
    r14 = v13381;

    // 0x1807fbe78: mov r12, rcx
    r12 = v13345;

    // 0x1807fbe7b: or r14, rdi
    r14 = v13388;

    // 0x1807fbe7e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11139;

    // 0x1807fbe85: imul rcx, r14
    rcx = v13404;

    // 0x1807fbe89: add rcx, rax
    rcx = t190;

    // 0x1807fbe9c: mov rbx, qword ptr [rbp - 0x120]
    rbx = v11300;

    // 0x1807fbea3: mov rax, rbx
    rax = v13454;

    // 0x1807fbea9: mov r11, rdx
    r11 = v13459;

    // 0x1807fbeac: mov r10, qword ptr [rbp - 0x128]
    r10 = v11274;

    // 0x1807fbeb3: mov rcx, r10
    rcx = v13465;

    // 0x1807fbeba: or r11, rcx
    r11 = v13469;

    // 0x1807fbedc: add rdx, rsi
    rdx = v13488;

    // 0x1807fbedf: add rdx, r11
    rdx = v13482;

    // 0x1807fbee2: add rax, rbx
    rax = v13454;

    // 0x1807fbef0: mov rcx, r12
    rcx = v13395;

    // 0x1807fbef7: or rcx, r15
    rcx = v13372;

    // 0x1807fbf04: mov rax, qword ptr [rbp - 0x70]
    rax = v11313;

    // 0x1807fbf08: imul rdx, rax
    rdx = t191;

    // 0x1807fbf10: mov r10, rcx
    r10 = v13564;

    // 0x1807fbf13: add rdx, rax
    rdx = v13573;

    // 0x1807fbf1a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11183;

    // 0x1807fbf21: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11339;

    // 0x1807fbf2c: mov rax, qword ptr [rbp - 0xe8]
    rax = v11160;

    // 0x1807fbf3d: add rdx, rcx
    rdx = v13608;

    // 0x1807fbf40: add rdx, qword ptr [rbp - 0xf0]
    rdx = v11823;

    // 0x1807fbf58: imul rax, r9
    rax = t192;

    // 0x1807fbf5c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11219;

    // 0x1807fbf63: imul rcx, r14
    rcx = v13663;

    // 0x1807fbf67: add rcx, rax
    rcx = t193;

    // 0x1807fbf71: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11993;

    // 0x1807fbf75: or rcx, rdi
    rcx = v12565;

    // 0x1807fbf78: mov r8, rdi
    r8 = v12565;

    // 0x1807fbf82: mov rax, rcx
    rax = v13690;

    // 0x1807fbf85: mov rsi, rcx
    rsi = v13690;

    // 0x1807fbf8c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11352;

    // 0x1807fbfa2: add rdx, rcx
    rdx = v13725;

    // 0x1807fbfa5: mov rdi, rdx
    rdi = v13737;

    // 0x1807fbfa8: mov rdx, rcx
    rdx = v13725;

    // 0x1807fbfc7: add rcx, rdx
    rcx = v13757;

    // 0x1807fbfce: add rdi, rcx
    rdi = v13769;

    // 0x1807fbfd1: sub rdx, rcx
    rdx = v13757;

    // 0x1807fbfdc: add rdx, rdi
    rdx = v13773;

    // 0x1807fbfe3: mov rdi, qword ptr [rbp - 0x158]
    rdi = v11115;

    // 0x1807fbfea: mov rax, qword ptr [rbp - 0x140]
    rax = v11458;

    // 0x1807fbff1: sub rdi, rax
    rdi = v13823;

    // 0x1807fbff8: add rdi, rax
    rdi = v13825;

    // 0x1807fc000: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10541;

    // 0x1807fc007: lea rcx, [rdx + rax]
    rcx = t194;

    // 0x1807fc015: and rcx, rsi
    rcx = t195;

    // 0x1807fc022: imul r11, rdx
    r11 = t196;

    // 0x1807fc026: sub r11, rdi
    r11 = v13864;

    // 0x1807fc034: mov rax, qword ptr [rbp - 0x180]
    rax = v10566;

    // 0x1807fc03b: adc eax, 0
    rax = t197;

    // 0x1807fc03e: shl rax, 0x26
    rax = t198;

    // 0x1807fc042: or rax, rcx
    rax = t199;

    // 0x1807fc045: mov rcx, rax
    rcx = v13917;

    // 0x1807fc052: imul rax, rcx
    rax = t200;

    // 0x1807fc056: sub rax, rdi
    rax = v13928;

    // 0x1807fc059: sub rax, r11
    rax = v13932;

    // 0x1807fc05c: mov rcx, rdx
    rcx = v13849;

    // 0x1807fc05f: sub rcx, rdi
    rcx = v13948;

    // 0x1807fc062: sub rcx, r11
    rcx = v13950;

    // 0x1807fc065: add r11, rdi
    r11 = v13839;

    // 0x1807fc06c: sub rcx, rax
    rcx = v13958;

    // 0x1807fc06f: add r11, rax
    r11 = v13974;

    // 0x1807fc076: add r11, rcx
    r11 = v13994;

    // 0x1807fc083: imul rax, r9
    rax = t201;

    // 0x1807fc087: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11255;

    // 0x1807fc08e: imul rcx, r14
    rcx = v14012;

    // 0x1807fc092: add rcx, rax
    rcx = t202;

    // 0x1807fc0a6: imul rax, r9
    rax = t203;

    // 0x1807fc0b4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10021;

    // 0x1807fc0b8: imul rcx, rdx
    rcx = t204;

    // 0x1807fc0bc: lea rbx, [rax + rdx]
    rbx = t205;

    // 0x1807fc0c0: add rcx, rax
    rcx = t206;

    // 0x1807fc0cd: imul rax, r9
    rax = t207;

    // 0x1807fc0d1: or r8, qword ptr [rbp - 0x50]
    r8 = v13354;

    // 0x1807fc0d5: mov rdx, r8
    rdx = v14067;

    // 0x1807fc0d8: imul rdx, rbx
    rdx = v14051;

    // 0x1807fc0dc: add rax, rdx
    rax = t208;

    // 0x1807fc0df: sub rcx, rdx
    rcx = t209;

    // 0x1807fc0e2: sub rbx, rdx
    rbx = t210;

    // 0x1807fc0e9: add rax, rcx
    rax = v14080;

    // 0x1807fc0ec: sub rbx, rcx
    rbx = v14096;

    // 0x1807fc0f3: add rbx, rax
    rbx = v14108;

    // 0x1807fc100: imul r15, r9
    r15 = t211;

    // 0x1807fc104: add r15, qword ptr [rbp - 0x138]
    r15 = v14138;

    // 0x1807fc10b: imul r15, r14
    r15 = v14142;

    // 0x1807fc119: imul rax, r9
    rax = t212;

    // 0x1807fc11d: add r15, rax
    r15 = t213;

    // 0x1807fc120: mov rdi, qword ptr [rbp - 0x168]
    rdi = v11380;

    // 0x1807fc127: mov rcx, rdi
    rcx = v14168;

    // 0x1807fc12a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13436;

    // 0x1807fc132: mov r10, qword ptr [rbp - 0x170]
    r10 = v11367;

    // 0x1807fc139: mov rax, r10
    rax = v14178;

    // 0x1807fc13f: mov r14, rdx
    r14 = v14183;

    // 0x1807fc142: or r14, rcx
    r14 = v14174;

    // 0x1807fc164: mov r12, qword ptr [rbp - 0xe0]
    r12 = v10006;

    // 0x1807fc16b: mov r13, rdx
    r13 = v14209;

    // 0x1807fc16e: add r13, rsi
    r13 = v14204;

    // 0x1807fc171: add r13, r14
    r13 = v14198;

    // 0x1807fc174: add rax, r10
    rax = v14178;

    // 0x1807fc188: imul rdx, r9
    rdx = t214;

    // 0x1807fc196: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11393;

    // 0x1807fc1bd: lea rdi, [rsi + rdx]
    rdi = v14262;

    // 0x1807fc1c1: imul rdi, r8
    rdi = v14286;

    // 0x1807fc1c5: sub rdx, rdi
    rdx = t215;

    // 0x1807fc1c8: add rax, rdx
    rax = v14292;

    // 0x1807fc1cb: add rcx, rdx
    rcx = v14292;

    // 0x1807fc1ce: add r14, rdx
    r14 = v14292;

    // 0x1807fc1d1: mov r10, qword ptr [rbp - 0x28]
    r10 = v12886;

    // 0x1807fc1d9: sub rcx, rax
    rcx = v14308;

    // 0x1807fc1e1: sub r14, rax
    r14 = v14316;

    // 0x1807fc1e4: sub r14, rcx
    r14 = v14342;

    // 0x1807fc1f6: imul rdx, r9
    rdx = t216;

    // 0x1807fc1fa: add rdi, rdx
    rdi = t217;

    // 0x1807fc1fd: add rdi, rax
    rdi = v14368;

    // 0x1807fc200: add rdi, rcx
    rdi = v14376;

    // 0x1807fc203: add rdi, r14
    rdi = v14384;

    // 0x1807fc210: imul rax, r9
    rax = t218;

    // 0x1807fc21e: imul rdx, r9
    rdx = t219;

    // 0x1807fc22c: mov rcx, qword ptr [rbp - 0x188]
    rcx = v11406;

    // 0x1807fc233: imul r14, rcx
    r14 = t220;

    // 0x1807fc237: lea rsi, [rcx + rdx]
    rsi = t221;

    // 0x1807fc23b: add r14, rdx
    r14 = t222;

    // 0x1807fc23e: imul r8, rsi
    r8 = v14420;

    // 0x1807fc242: add rax, r8
    rax = t223;

    // 0x1807fc245: sub r14, r8
    r14 = t224;

    // 0x1807fc248: sub rsi, r8
    rsi = t225;

    // 0x1807fc24f: add rax, r14
    rax = v14434;

    // 0x1807fc252: sub rsi, r14
    rsi = v14450;

    // 0x1807fc25a: add rsi, rax
    rsi = v14462;

    // 0x1807fc25d: mov r10, qword ptr [rbp - 0x190]
    r10 = v11432;

    // 0x1807fc264: mov rcx, r10
    rcx = v14490;

    // 0x1807fc267: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13436;

    // 0x1807fc26f: mov r9, qword ptr [rbp - 0x198]
    r9 = v11419;

    // 0x1807fc276: mov rax, r9
    rax = v14500;

    // 0x1807fc27c: mov r8, rax
    r8 = v14504;

    // 0x1807fc27f: mov r14, rdx
    r14 = v14505;

    // 0x1807fc282: or r14, rcx
    r14 = v14496;

    // 0x1807fc2a4: add rdx, rcx
    rdx = v14533;

    // 0x1807fc2a7: add rdx, r14
    rdx = v14522;

    // 0x1807fc2aa: add rax, r9
    rax = v14500;

    // 0x1807fc2b0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12801;

    // 0x1807fc2be: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v11445;

    // 0x1807fc2c5: mov r10, qword ptr [rbp - 0x98]
    r10 = v11544;

    // 0x1807fc2d9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10135;

    // 0x1807fc2e6: mov r8, qword ptr [rbp - 0x50]
    r8 = v13354;

    // 0x1807fc2ed: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12490;

    // 0x1807fc2f4: or rcx, qword ptr [rbp - 0x148]
    rcx = v12389;

    // 0x1807fc2fb: or rcx, qword ptr [rbp - 0x150]
    rcx = v12349;

    // 0x1807fc302: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13316;

    // 0x1807fc30a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13410;

    // 0x1807fc316: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13513;

    // 0x1807fc31f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13532;

    // 0x1807fc328: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13585;

    // 0x1807fc331: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13638;

    // 0x1807fc33d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13614;

    // 0x1807fc349: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13669;

    // 0x1807fc355: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13804;

    // 0x1807fc369: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14018;

    // 0x1807fc390: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14233;

    // 0x1807fc3c8: or rax, qword ptr [rbp - 8]
    rax = v14877;

    // 0x1807fc3cc: imul rax, r14
    rax = v14582;

    // 0x1807fc3f6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v12565;

    // 0x1807fc401: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11287;

    // 0x1807fc408: add rcx, rdi
    rcx = v14932;

    // 0x1807fc40e: mov r10, qword ptr [rbp - 0x28]
    r10 = v12886;

    // 0x1807fc416: sub rcx, rax
    rcx = v14934;

    // 0x1807fc426: add rcx, qword ptr [rbp - 0x60]
    rcx = t226;

    // 0x1807fc42a: mov r11, qword ptr [rbp - 0x18]
    r11 = v13037;

    // 0x1807fc432: sub rcx, rdx
    rcx = v14974;

    // 0x1807fc43f: add rsi, rcx
    rsi = t227;

    // 0x1807fc450: add rax, rcx
    rax = v15008;

    // 0x1807fc453: add rax, rdx
    rax = v14984;

    // 0x1807fc460: add rcx, rax
    rcx = v15028;

    // 0x1807fc463: mov r9, qword ptr [rbp - 0x58]
    r9 = v13107;

    // 0x1807fc46b: add rcx, rsi
    rcx = v15030;

    // 0x1807fc48e: add rcx, rax
    rcx = v15069;

    // 0x1807fc4bb: add rcx, rax
    rcx = v15106;

    // 0x1807fc4d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13690;

    // 0x1807fc4d8: add rcx, qword ptr [rbp - 0x1a8]
    rcx = v11326;

    // 0x1807fc4f7: add rax, rdi
    rax = v15155;

    // 0x1807fc4fe: sub rdi, rax
    rdi = v15151;

    // 0x1807fc50b: add rdx, rdi
    rdx = v15177;

    // 0x1807fc512: sub rdi, rdx
    rdi = v15169;

    // 0x1807fc51f: add rsi, rdi
    rsi = v15199;

    // 0x1807fc527: sub rdi, rsi
    rdi = v15191;

    // 0x1807fc52a: mov r8, rdi
    r8 = v15213;

    // 0x1807fc537: add rdi, r8
    rdi = v15223;

    // 0x1807fc53e: add rax, rcx
    rax = v15141;

    // 0x1807fc541: add rax, rdx
    rax = v15237;

    // 0x1807fc544: add rax, rsi
    rax = v15245;

    // 0x1807fc547: add rax, rdi
    rax = v15253;

    // 0x1807fc562: pop rbp
    rbp = v9079;

    // 0x1803af860: mov rsp, r12
    rsp = v14213;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14648;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14687;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14726;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7531;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14739;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13998;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14763;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14128;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8398;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14160;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8424;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7998;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14392;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14482;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14895;

    // 0x1803af870: ret
    rsp = 0x7fff001ff220;

    // 0x1803c5ab1: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5ab6;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t263;
    *(uint8_t*)0x7fff001feee6 = t264;
    *(uint8_t*)0x7fff001feee5 = t265;
    *(uint8_t*)0x7fff001feee4 = t266;
    *(uint8_t*)0x7fff001feee3 = t267;
    *(uint8_t*)0x7fff001feee2 = t268;
    *(uint8_t*)0x7fff001feee1 = t269;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t270;
    *(uint8_t*)0x7fff001feefe = t271;
    *(uint8_t*)0x7fff001feefd = t272;
    *(uint8_t*)0x7fff001feefc = t273;
    *(uint8_t*)0x7fff001feefb = t274;
    *(uint8_t*)0x7fff001feefa = t275;
    *(uint8_t*)0x7fff001feef9 = t276;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t277;
    *(uint8_t*)0x7fff001fef0e = t278;
    *(uint8_t*)0x7fff001fef0d = t279;
    *(uint8_t*)0x7fff001fef0c = t280;
    *(uint8_t*)0x7fff001fef0b = t281;
    *(uint8_t*)0x7fff001fef0a = t282;
    *(uint8_t*)0x7fff001fef09 = t283;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t284;
    *(uint8_t*)0x7fff001fef36 = t285;
    *(uint8_t*)0x7fff001fef35 = t286;
    *(uint8_t*)0x7fff001fef34 = t287;
    *(uint8_t*)0x7fff001fef33 = t288;
    *(uint8_t*)0x7fff001fef32 = t289;
    *(uint8_t*)0x7fff001fef31 = t290;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t298;
    *(uint8_t*)0x7fff001fef7e = t299;
    *(uint8_t*)0x7fff001fef7d = t300;
    *(uint8_t*)0x7fff001fef7c = t301;
    *(uint8_t*)0x7fff001fef7b = t302;
    *(uint8_t*)0x7fff001fef7a = t303;
    *(uint8_t*)0x7fff001fef79 = t304;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t305;
    *(uint8_t*)0x7fff001fefbe = t306;
    *(uint8_t*)0x7fff001fefbd = t307;
    *(uint8_t*)0x7fff001fefbc = t308;
    *(uint8_t*)0x7fff001fefbb = t309;
    *(uint8_t*)0x7fff001fefba = t310;
    *(uint8_t*)0x7fff001fefb9 = t311;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c5ac0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181588ef5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181588f06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812b7823: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812b7857: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7bea6c648df13d3b;

    // 0x1812b7861: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2822;

    // 0x1812b7874: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7bea6c648df13d3c;

    // 0x1812b7884: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2858;

    // 0x1812b78bc: cmp r12, r8
    *(bytes<0>*)<sym> = 0x4b848b9bb4d00a73;

    // 0x1812b78c3: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2928;

    // 0x1812b78d7: cmp r12, r8
    *(bytes<0>*)<sym> = 0x4b848b9bb4d00a74;

    // 0x1812b7905: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2960;

    // 0x1812b7916: cmp r12, r8
    *(bytes<0>*)<sym> = 0x9b0c541d3a238c8;

    // 0x1812b791d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x1812b7951: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x67;
    *(uint8_t*)0x7fff001fec46 = 0x59;
    *(uint8_t*)0x7fff001fec45 = 0x2a;
    *(uint8_t*)0x7fff001fec44 = 0xd7;
    *(uint8_t*)0x7fff001fec43 = 0x74;
    *(uint8_t*)0x7fff001fec42 = 0xf4;
    *(uint8_t*)0x7fff001fec41 = 0x38;
    *(uint64_t*)0x7fff001fec40 = v3105;

    // 0x1812b7965: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3126;

    // 0x1812b796c: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2854;

    // 0x1812b797d: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x67;
    *(uint8_t*)0x7fff001fec4e = 0x59;
    *(uint8_t*)0x7fff001fec4d = 0x2a;
    *(uint8_t*)0x7fff001fec4c = 0xd7;
    *(uint8_t*)0x7fff001fec4b = 0x74;
    *(uint8_t*)0x7fff001fec4a = 0xf4;
    *(uint8_t*)0x7fff001fec49 = 0x38;
    *(uint64_t*)0x7fff001fec48 = v3158;

    // 0x1812b798e: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3179;

    // 0x1812b7998: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xc;
    *(uint8_t*)0x7fff001fed46 = 0xbc;
    *(uint8_t*)0x7fff001fed45 = 0x54;
    *(uint8_t*)0x7fff001fed44 = 0x85;
    *(uint8_t*)0x7fff001fed43 = 0xdc;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0x1f;
    *(uint64_t*)0x7fff001fed40 = v3198;

    // 0x1812b79a3: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t312;
    *(uint8_t*)0x7fff001fecb6 = t313;
    *(uint8_t*)0x7fff001fecb5 = t314;
    *(uint8_t*)0x7fff001fecb4 = t315;
    *(uint8_t*)0x7fff001fecb3 = t316;
    *(uint8_t*)0x7fff001fecb2 = t317;
    *(uint8_t*)0x7fff001fecb1 = t318;
    *(uint64_t*)0x7fff001fecb0 = v3211;

    // 0x1812b79ae: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t319;
    *(uint8_t*)0x7fff001fedc6 = t320;
    *(uint8_t*)0x7fff001fedc5 = t321;
    *(uint8_t*)0x7fff001fedc4 = t322;
    *(uint8_t*)0x7fff001fedc3 = t323;
    *(uint8_t*)0x7fff001fedc2 = t324;
    *(uint8_t*)0x7fff001fedc1 = t325;
    *(uint64_t*)0x7fff001fedc0 = v3224;

    // 0x1812b79b6: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x7f;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xb6;
    *(uint64_t*)0x7fff001fec20 = v3237;

    // 0x1812b79c1: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3250;

    // 0x1812b79c9: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3263;

    // 0x1812b79d4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t326;
    *(uint8_t*)0x7fff001fed86 = t327;
    *(uint8_t*)0x7fff001fed85 = t328;
    *(uint8_t*)0x7fff001fed84 = t329;
    *(uint8_t*)0x7fff001fed83 = t330;
    *(uint8_t*)0x7fff001fed82 = t331;
    *(uint8_t*)0x7fff001fed81 = t332;
    *(uint64_t*)0x7fff001fed80 = v3276;

    // 0x1812b79e2: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t333;
    *(uint8_t*)0x7fff001fec8e = t334;
    *(uint8_t*)0x7fff001fec8d = t335;
    *(uint8_t*)0x7fff001fec8c = t336;
    *(uint8_t*)0x7fff001fec8b = t337;
    *(uint8_t*)0x7fff001fec8a = t338;
    *(uint8_t*)0x7fff001fec89 = t339;
    *(uint64_t*)0x7fff001fec88 = v3289;

    // 0x1812b79f0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3302;

    // 0x1812b79fb: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t340;
    *(uint8_t*)0x7fff001fec7e = t341;
    *(uint8_t*)0x7fff001fec7d = t342;
    *(uint8_t*)0x7fff001fec7c = t343;
    *(uint8_t*)0x7fff001fec7b = t344;
    *(uint8_t*)0x7fff001fec7a = t345;
    *(uint8_t*)0x7fff001fec79 = t346;
    *(uint64_t*)0x7fff001fec78 = v3315;

    // 0x1812b7a09: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t347;
    *(uint8_t*)0x7fff001fed56 = t348;
    *(uint8_t*)0x7fff001fed55 = t349;
    *(uint8_t*)0x7fff001fed54 = t350;
    *(uint8_t*)0x7fff001fed53 = t351;
    *(uint8_t*)0x7fff001fed52 = t352;
    *(uint8_t*)0x7fff001fed51 = t353;
    *(uint64_t*)0x7fff001fed50 = v3328;

    // 0x1812b7a17: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t354;
    *(uint8_t*)0x7fff001fec6e = t355;
    *(uint8_t*)0x7fff001fec6d = t356;
    *(uint8_t*)0x7fff001fec6c = t357;
    *(uint8_t*)0x7fff001fec6b = t358;
    *(uint8_t*)0x7fff001fec6a = t359;
    *(uint8_t*)0x7fff001fec69 = t360;
    *(uint64_t*)0x7fff001fec68 = v3341;

    // 0x1812b7a2c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3356;

    // 0x1812b7a3a: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t361;
    *(uint8_t*)0x7fff001fec9e = t362;
    *(uint8_t*)0x7fff001fec9d = t363;
    *(uint8_t*)0x7fff001fec9c = t364;
    *(uint8_t*)0x7fff001fec9b = t365;
    *(uint8_t*)0x7fff001fec9a = t366;
    *(uint8_t*)0x7fff001fec99 = t367;
    *(uint64_t*)0x7fff001fec98 = v3369;

    // 0x1812b7a48: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t368;
    *(uint8_t*)0x7fff001fec5e = t369;
    *(uint8_t*)0x7fff001fec5d = t370;
    *(uint8_t*)0x7fff001fec5c = t371;
    *(uint8_t*)0x7fff001fec5b = t372;
    *(uint8_t*)0x7fff001fec5a = t373;
    *(uint8_t*)0x7fff001fec59 = t374;
    *(uint64_t*)0x7fff001fec58 = v3382;

    // 0x1812b7a5d: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t375;
    *(uint8_t*)0x7fff001fec2e = t376;
    *(uint8_t*)0x7fff001fec2d = t377;
    *(uint8_t*)0x7fff001fec2c = t378;
    *(uint8_t*)0x7fff001fec2b = t379;
    *(uint8_t*)0x7fff001fec2a = t380;
    *(uint8_t*)0x7fff001fec29 = t381;
    *(uint64_t*)0x7fff001fec28 = v3397;

    // 0x1812b7a72: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3412;

    // 0x1812b7a89: mov qword ptr [rdi + r9], r9
    *(uint64_t*)0x7fff001fed30 = v3395;

    // 0x1812b7aa3: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b7ac0: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b7aef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3470;

    // 0x1812b7af3: mov qword ptr [rdi + r8], rax
    *(uint64_t*)0x7fff001fed30 = v3470;

    // 0x1812b7b31: mov qword ptr [r9 + r8], rax
    *(uint64_t*)0x7fff001fed30 = v3470;

    // 0x1812b7b62: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x67;
    *(uint8_t*)0x7fff001fec96 = 0x27;
    *(uint8_t*)0x7fff001fec95 = 0x68;
    *(uint8_t*)0x7fff001fec94 = 0xa9;
    *(uint8_t*)0x7fff001fec93 = 0x7b;
    *(uint8_t*)0x7fff001fec92 = 0xb;
    *(uint8_t*)0x7fff001fec91 = 0xd9;
    *(uint64_t*)0x7fff001fec90 = v3722;

    // 0x1812b7b71: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fed37 = t361;
    *(uint8_t*)0x7fff001fed36 = t362;
    *(uint8_t*)0x7fff001fed35 = t363;
    *(uint8_t*)0x7fff001fed34 = t364;
    *(uint8_t*)0x7fff001fed33 = t365;
    *(uint8_t*)0x7fff001fed32 = t366;
    *(uint8_t*)0x7fff001fed31 = t367;
    *(uint64_t*)0x7fff001fed30 = v3369;

    // 0x1812b7b8b: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x98;
    *(uint8_t*)0x7fff001fec86 = 0xa6;
    *(uint8_t*)0x7fff001fec85 = 0xd5;
    *(uint8_t*)0x7fff001fec84 = 0x28;
    *(uint8_t*)0x7fff001fec83 = 0x8b;
    *(uint8_t*)0x7fff001fec82 = 0xb;
    *(uint8_t*)0x7fff001fec81 = 0xc7;
    *(uint64_t*)0x7fff001fec80 = v3773;

    // 0x1812b7b96: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xff;
    *(uint8_t*)0x7fff001fec76 = 0xff;
    *(uint8_t*)0x7fff001fec75 = 0xff;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0xff;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xff;
    *(uint64_t*)0x7fff001fec70 = v3792;

    // 0x1812b7bab: movdqu xmmword ptr [r8 + r15], xmm0
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint8_t*)0x7fff001fed38 = 0xff;
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffff98a6d5288b0bc708;

    // 0x1812b7bff: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fed30 = v3896;

    // 0x1812b7c2a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t382;
    *(uint8_t*)0x7fff001fedee = t383;
    *(uint8_t*)0x7fff001feded = t384;
    *(uint8_t*)0x7fff001fedec = t385;
    *(uint8_t*)0x7fff001fedeb = t386;
    *(uint8_t*)0x7fff001fedea = t387;
    *(uint8_t*)0x7fff001fede9 = t388;
    *(uint64_t*)0x7fff001fede8 = v3354;

    // 0x1812b7c55: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fed37 = 0x99;
    *(uint8_t*)0x7fff001fed36 = 0x5a;
    *(uint8_t*)0x7fff001fed35 = 0x2a;
    *(uint8_t*)0x7fff001fed34 = 0xe6;
    *(uint64_t*)0x7fff001fed30 = v3988;

    // 0x1812b7c99: mov dword ptr [r8 + rsi], edi
    *(uint8_t*)0x7fff001fed33 = 0xcc;
    *(uint8_t*)0x7fff001fed32 = 0x8c;
    *(uint8_t*)0x7fff001fed31 = 0x8;
    *(uint32_t*)0x7fff001fed30 = 0xcc8c08f8;

    // 0x1812b7d10: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xb5;
    *(uint8_t*)0x7fff001feca6 = 0x19;
    *(uint8_t*)0x7fff001feca5 = 0x4a;
    *(uint8_t*)0x7fff001feca4 = 0x3a;
    *(uint8_t*)0x7fff001feca3 = 0x3f;
    *(uint8_t*)0x7fff001feca2 = 0x27;
    *(uint8_t*)0x7fff001feca1 = 0xf3;
    *(uint64_t*)0x7fff001feca0 = v4197;

    // 0x1812b7d48: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001ff1a8 = v4248;

    // 0x1812b7d5f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4278;

    // 0x1812b7d7d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xce;
    *(uint8_t*)0x7fff001fedfe = 0x3c;
    *(uint8_t*)0x7fff001fedfd = 0x4e;
    *(uint8_t*)0x7fff001fedfc = 0xc3;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0x85;
    *(uint64_t*)0x7fff001fedf8 = v4224;

    // 0x1812b7e96: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4629;

    // 0x1812b7e9a: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4549;

    // 0x1812b7eb9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4692;

    // 0x1812b7ed2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4721;

    // 0x1812b7eeb: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4750;

    // 0x1812b7f19: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4789;

    // 0x1812b7f28: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4811;

    // 0x1812b7f44: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t389;
    *(uint8_t*)0x7fff001fed8e = t390;
    *(uint8_t*)0x7fff001fed8d = t391;
    *(uint8_t*)0x7fff001fed8c = t392;
    *(uint8_t*)0x7fff001fed8b = t393;
    *(uint8_t*)0x7fff001fed8a = t394;
    *(uint8_t*)0x7fff001fed89 = t395;
    *(uint64_t*)0x7fff001fed88 = v4840;

    // 0x1812b803a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v5091;

    // 0x1812b8053: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5122;

    // 0x1812b805b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5140;

    // 0x1812b80a6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5229;

    // 0x1812b80eb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1501fb98cc9e784f;

    // 0x1812b80f9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5328;

    // 0x1812b8108: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5350;

    // 0x1812b8119: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5365;

    // 0x1812b813b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v5413;

    // 0x1812b8173: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5456;

    // 0x1812b817e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5469;

    // 0x1812b8189: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5482;

    // 0x1812b8192: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5495;

    // 0x1812b82b8: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v5814;

    // 0x1812b82c3: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v5829;

    // 0x1812b82cd: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xbc;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0x67;
    *(uint8_t*)0x7fff001fece4 = 0x3b;
    *(uint8_t*)0x7fff001fece3 = 0x56;
    *(uint8_t*)0x7fff001fece2 = 0x7c;
    *(uint8_t*)0x7fff001fece1 = 0x70;
    *(uint64_t*)0x7fff001fece0 = v5844;

    // 0x1812b8326: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2d6c98e8ee879c96;

    // 0x1812b8333: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5962;

    // 0x1812b8354: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6005;

    // 0x1812b836d: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6040;

    // 0x1812b839d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x3d;
    *(uint8_t*)0x7fff001fed06 = 0xbf;
    *(uint8_t*)0x7fff001fed05 = 0x98;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0xd4;
    *(uint8_t*)0x7fff001fed02 = 0x85;
    *(uint8_t*)0x7fff001fed01 = 0xde;
    *(uint64_t*)0x7fff001fed00 = v6107;

    // 0x1812b83f2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0xe0;
    *(uint8_t*)0x7fff001fedcd = 0xb1;
    *(uint8_t*)0x7fff001fedcc = 0x1d;
    *(uint8_t*)0x7fff001fedcb = 0x7a;
    *(uint8_t*)0x7fff001fedca = 0x6;
    *(uint8_t*)0x7fff001fedc9 = 0xeb;
    *(uint64_t*)0x7fff001fedc8 = v6216;

    // 0x1812b84ab: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6433;

    // 0x1812b84c2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x164ce155f5c3291;

    // 0x1812b84cb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6474;

    // 0x1812b8508: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x53809a778aa4352c;

    // 0x1812b850e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1812b8555: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28e83514496db873;

    // 0x1812b8588: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0xba;
    *(uint8_t*)0x7fff001fed1e = 0x29;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x69;
    *(uint8_t*)0x7fff001fed1b = 0x13;
    *(uint8_t*)0x7fff001fed1a = 0x86;
    *(uint8_t*)0x7fff001fed19 = 0x82;
    *(uint64_t*)0x7fff001fed18 = v6705;

    // 0x1812b85c5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6793;

    // 0x1812b85d3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0x67;
    *(uint8_t*)0x7fff001fed2d = 0x93;
    *(uint8_t*)0x7fff001fed2c = 0x28;
    *(uint8_t*)0x7fff001fed2b = 0x6e;
    *(uint8_t*)0x7fff001fed2a = 0xca;
    *(uint8_t*)0x7fff001fed29 = 0x48;
    *(uint64_t*)0x7fff001fed28 = v6815;

    // 0x1812b85f9: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6848;

    // 0x1812b8600: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t396;
    *(uint8_t*)0x7fff001feda6 = t397;
    *(uint8_t*)0x7fff001feda5 = t398;
    *(uint8_t*)0x7fff001feda4 = t399;
    *(uint8_t*)0x7fff001feda3 = t400;
    *(uint8_t*)0x7fff001feda2 = t401;
    *(uint8_t*)0x7fff001feda1 = t402;
    *(uint64_t*)0x7fff001feda0 = v6872;

    // 0x1812b8689: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t403;
    *(uint8_t*)0x7fff001fedc6 = t404;
    *(uint8_t*)0x7fff001fedc5 = t405;
    *(uint8_t*)0x7fff001fedc4 = t406;
    *(uint8_t*)0x7fff001fedc3 = t407;
    *(uint8_t*)0x7fff001fedc2 = t408;
    *(uint8_t*)0x7fff001fedc1 = t409;
    *(uint64_t*)0x7fff001fedc0 = v7044;

    // 0x1812b86ce: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7127;

    // 0x1812b86d9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7147;

    // 0x1812b86e8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7173;

    // 0x1812b86ef: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7192;

    // 0x1812b8754: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t410;
    *(uint8_t*)0x7fff001fed86 = t411;
    *(uint8_t*)0x7fff001fed85 = t412;
    *(uint8_t*)0x7fff001fed84 = t413;
    *(uint8_t*)0x7fff001fed83 = t414;
    *(uint8_t*)0x7fff001fed82 = t415;
    *(uint8_t*)0x7fff001fed81 = t416;
    *(uint64_t*)0x7fff001fed80 = v7328;

    // 0x1812b8826: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7589;

    // 0x1812b8872: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v7659;

    // 0x1812b8922: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t424;
    *(uint8_t*)0x7fff001fed8e = t425;
    *(uint8_t*)0x7fff001fed8d = t426;
    *(uint8_t*)0x7fff001fed8c = t427;
    *(uint8_t*)0x7fff001fed8b = t428;
    *(uint8_t*)0x7fff001fed8a = t429;
    *(uint8_t*)0x7fff001fed89 = t430;
    *(uint64_t*)0x7fff001fed88 = v7869;

    // 0x1812b896a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7932;

    // 0x1812b897f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v7965;

    // 0x1812b8a4b: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1812b8a60: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b8a82: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0x6e;
    *(uint8_t*)0x7fff001fee42 = 0xca;
    *(uint8_t*)0x7fff001fee41 = 0x48;
    *(uint64_t*)0x7fff001fee40 = v8261;

    // 0x1812b8a8c: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v8274;

    // 0x1812b8a94: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t445;
    *(uint8_t*)0x7fff001fee7e = t446;
    *(uint8_t*)0x7fff001fee7d = t447;
    *(uint8_t*)0x7fff001fee7c = t448;
    *(uint8_t*)0x7fff001fee7b = t449;
    *(uint8_t*)0x7fff001fee7a = t450;
    *(uint8_t*)0x7fff001fee79 = t451;
    *(uint64_t*)0x7fff001fee78 = v8287;

    // 0x1812b8a9c: mov qword ptr [r10 + 0x68], rcx
    *(uint64_t*)0x7fff001feea8 = v8300;

    // 0x1812b8aa4: mov qword ptr [r10 + 0x70], rcx
    *(uint64_t*)0x7fff001feeb0 = v8313;

    // 0x1812b8aaf: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t452;
    *(uint8_t*)0x7fff001feebe = t453;
    *(uint8_t*)0x7fff001feebd = t454;
    *(uint8_t*)0x7fff001feebc = t455;
    *(uint8_t*)0x7fff001feebb = t456;
    *(uint8_t*)0x7fff001feeba = t457;
    *(uint8_t*)0x7fff001feeb9 = t458;
    *(uint64_t*)0x7fff001feeb8 = v8326;

    // 0x1812b8ab3: mov qword ptr [r10 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t459;
    *(uint8_t*)0x7fff001feec6 = t460;
    *(uint8_t*)0x7fff001feec5 = t461;
    *(uint8_t*)0x7fff001feec4 = t462;
    *(uint8_t*)0x7fff001feec3 = t463;
    *(uint8_t*)0x7fff001feec2 = t464;
    *(uint8_t*)0x7fff001feec1 = t465;
    *(uint64_t*)0x7fff001feec0 = v7531;

    // 0x1812b8abe: mov qword ptr [r10 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v8350;

    // 0x1812b8ac9: mov qword ptr [r10 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t466;
    *(uint8_t*)0x7fff001feee6 = t467;
    *(uint8_t*)0x7fff001feee5 = t468;
    *(uint8_t*)0x7fff001feee4 = t469;
    *(uint8_t*)0x7fff001feee3 = t470;
    *(uint8_t*)0x7fff001feee2 = t471;
    *(uint8_t*)0x7fff001feee1 = t472;
    *(uint64_t*)0x7fff001feee0 = v8363;

    // 0x1812b8ad0: mov qword ptr [r10 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t473;
    *(uint8_t*)0x7fff001feefe = t474;
    *(uint8_t*)0x7fff001feefd = t475;
    *(uint8_t*)0x7fff001feefc = t476;
    *(uint8_t*)0x7fff001feefb = t477;
    *(uint8_t*)0x7fff001feefa = t478;
    *(uint8_t*)0x7fff001feef9 = t479;
    *(uint64_t*)0x7fff001feef8 = v7698;

    // 0x1812b8ad7: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t480;
    *(uint8_t*)0x7fff001fef0e = t481;
    *(uint8_t*)0x7fff001fef0d = t482;
    *(uint8_t*)0x7fff001fef0c = t483;
    *(uint8_t*)0x7fff001fef0b = t484;
    *(uint8_t*)0x7fff001fef0a = t485;
    *(uint8_t*)0x7fff001fef09 = t486;
    *(uint64_t*)0x7fff001fef08 = v7855;

    // 0x1812b8ae5: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v8398;

    // 0x1812b8af3: mov qword ptr [r10 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v8411;

    // 0x1812b8afe: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v8424;

    // 0x1812b8b05: mov qword ptr [r10 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t501;
    *(uint8_t*)0x7fff001fef7e = t502;
    *(uint8_t*)0x7fff001fef7d = t503;
    *(uint8_t*)0x7fff001fef7c = t504;
    *(uint8_t*)0x7fff001fef7b = t505;
    *(uint8_t*)0x7fff001fef7a = t506;
    *(uint8_t*)0x7fff001fef79 = t507;
    *(uint64_t*)0x7fff001fef78 = v7998;

    // 0x1812b8b0c: mov qword ptr [r10 + 0x150], r9
    *(uint64_t*)0x7fff001fef90 = v8145;

    // 0x1812b8b13: mov qword ptr [r10 + 0x158], r12
    *(uint64_t*)0x7fff001fef98 = v8153;

    // 0x1812b8b85: mov qword ptr [r10 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8583;

    // 0x1812b8ba4: mov qword ptr [r10 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t508;
    *(uint8_t*)0x7fff001fefbe = t509;
    *(uint8_t*)0x7fff001fefbd = t510;
    *(uint8_t*)0x7fff001fefbc = t511;
    *(uint8_t*)0x7fff001fefbb = t512;
    *(uint8_t*)0x7fff001fefba = t513;
    *(uint8_t*)0x7fff001fefb9 = t514;
    *(uint64_t*)0x7fff001fefb8 = v8618;

    // 0x1812b8c37: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8785;

    // 0x1812b8c59: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8815;

    // 0x1812b8c93: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8868;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9083;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t515;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v8627;
    *(uint8_t*)0x7fff001ff1d6 = v8628;
    *(uint8_t*)0x7fff001ff1d5 = v8629;
    *(uint8_t*)0x7fff001ff1d4 = v8630;
    *(uint8_t*)0x7fff001ff1d3 = v8631;
    *(uint8_t*)0x7fff001ff1d2 = v8632;
    *(uint8_t*)0x7fff001ff1d1 = v8633;
    *(uint8_t*)0x7fff001ff1cf = v8592;
    *(uint8_t*)0x7fff001ff1ce = v8593;
    *(uint8_t*)0x7fff001ff1cd = v8594;
    *(uint8_t*)0x7fff001ff1cc = v8595;
    *(uint8_t*)0x7fff001ff1cb = v8596;
    *(uint8_t*)0x7fff001ff1ca = v8597;
    *(uint8_t*)0x7fff001ff1c9 = v8598;
    *(uint128_t*)0x7fff001ff1c8 = v9169;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t516;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v8438;
    *(uint8_t*)0x7fff001ff196 = v8439;
    *(uint8_t*)0x7fff001ff195 = v8440;
    *(uint8_t*)0x7fff001ff194 = v8441;
    *(uint8_t*)0x7fff001ff193 = v8442;
    *(uint8_t*)0x7fff001ff192 = v8443;
    *(uint8_t*)0x7fff001ff191 = v8444;
    *(uint8_t*)0x7fff001ff190 = v8445;
    *(uint8_t*)0x7fff001ff18f = v2535;
    *(uint8_t*)0x7fff001ff18e = v2536;
    *(uint8_t*)0x7fff001ff18d = v2537;
    *(uint8_t*)0x7fff001ff18c = v2538;
    *(uint8_t*)0x7fff001ff18b = v2539;
    *(uint8_t*)0x7fff001ff18a = v2540;
    *(uint8_t*)0x7fff001ff189 = v2541;
    *(uint128_t*)0x7fff001ff188 = v9290;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2543;
    *(uint8_t*)0x7fff001ff186 = v2544;
    *(uint8_t*)0x7fff001ff185 = v2545;
    *(uint8_t*)0x7fff001ff184 = v2546;
    *(uint8_t*)0x7fff001ff183 = v2547;
    *(uint8_t*)0x7fff001ff182 = v2548;
    *(uint8_t*)0x7fff001ff181 = v2549;
    *(uint8_t*)0x7fff001ff180 = v2550;
    *(uint8_t*)0x7fff001ff17f = v8427;
    *(uint8_t*)0x7fff001ff17e = v8428;
    *(uint8_t*)0x7fff001ff17d = v8429;
    *(uint8_t*)0x7fff001ff17c = v8430;
    *(uint8_t*)0x7fff001ff17b = v8431;
    *(uint8_t*)0x7fff001ff17a = v8432;
    *(uint8_t*)0x7fff001ff179 = v8433;
    *(uint128_t*)0x7fff001ff178 = v9321;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t518;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v8414;
    *(uint8_t*)0x7fff001ff156 = v8415;
    *(uint8_t*)0x7fff001ff155 = v8416;
    *(uint8_t*)0x7fff001ff154 = v8417;
    *(uint8_t*)0x7fff001ff153 = v8418;
    *(uint8_t*)0x7fff001ff152 = v8419;
    *(uint8_t*)0x7fff001ff151 = v8420;
    *(uint8_t*)0x7fff001ff14f = v8401;
    *(uint8_t*)0x7fff001ff14e = v8402;
    *(uint8_t*)0x7fff001ff14d = v8403;
    *(uint8_t*)0x7fff001ff14c = v8404;
    *(uint8_t*)0x7fff001ff14b = v8405;
    *(uint8_t*)0x7fff001ff14a = v8406;
    *(uint8_t*)0x7fff001ff149 = v8407;
    *(uint128_t*)0x7fff001ff148 = v9412;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t519;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = v8388;
    *(uint8_t*)0x7fff001ff126 = v8389;
    *(uint8_t*)0x7fff001ff125 = v8390;
    *(uint8_t*)0x7fff001ff124 = v8391;
    *(uint8_t*)0x7fff001ff123 = v8392;
    *(uint8_t*)0x7fff001ff122 = v8393;
    *(uint8_t*)0x7fff001ff121 = v8394;
    *(uint8_t*)0x7fff001ff11f = v2401;
    *(uint8_t*)0x7fff001ff11e = v2402;
    *(uint8_t*)0x7fff001ff11d = v2403;
    *(uint8_t*)0x7fff001ff11c = v2404;
    *(uint8_t*)0x7fff001ff11b = v2405;
    *(uint8_t*)0x7fff001ff11a = v2406;
    *(uint8_t*)0x7fff001ff119 = v2407;
    *(uint128_t*)0x7fff001ff118 = v9503;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t520;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v8377;
    *(uint8_t*)0x7fff001ff116 = v8378;
    *(uint8_t*)0x7fff001ff115 = v8379;
    *(uint8_t*)0x7fff001ff114 = v8380;
    *(uint8_t*)0x7fff001ff113 = v8381;
    *(uint8_t*)0x7fff001ff112 = v8382;
    *(uint8_t*)0x7fff001ff111 = v8383;
    *(uint8_t*)0x7fff001ff10f = v2357;
    *(uint8_t*)0x7fff001ff10e = v2358;
    *(uint8_t*)0x7fff001ff10d = v2359;
    *(uint8_t*)0x7fff001ff10c = v2360;
    *(uint8_t*)0x7fff001ff10b = v2361;
    *(uint8_t*)0x7fff001ff10a = v2362;
    *(uint8_t*)0x7fff001ff109 = v2363;
    *(uint128_t*)0x7fff001ff108 = v9534;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t521;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff107 = v2365;
    *(uint8_t*)0x7fff001ff106 = v2366;
    *(uint8_t*)0x7fff001ff105 = v2367;
    *(uint8_t*)0x7fff001ff104 = v2368;
    *(uint8_t*)0x7fff001ff103 = v2369;
    *(uint8_t*)0x7fff001ff102 = v2370;
    *(uint8_t*)0x7fff001ff101 = v2371;
    *(uint8_t*)0x7fff001ff100 = v2372;
    *(uint8_t*)0x7fff001ff0ff = v8366;
    *(uint8_t*)0x7fff001ff0fe = v8367;
    *(uint8_t*)0x7fff001ff0fd = v8368;
    *(uint8_t*)0x7fff001ff0fc = v8369;
    *(uint8_t*)0x7fff001ff0fb = v8370;
    *(uint8_t*)0x7fff001ff0fa = v8371;
    *(uint8_t*)0x7fff001ff0f9 = v8372;
    *(uint128_t*)0x7fff001ff0f8 = v9565;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t522;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v8353;
    *(uint8_t*)0x7fff001ff0e6 = v8354;
    *(uint8_t*)0x7fff001ff0e5 = v8355;
    *(uint8_t*)0x7fff001ff0e4 = v8356;
    *(uint8_t*)0x7fff001ff0e3 = v8357;
    *(uint8_t*)0x7fff001ff0e2 = v8358;
    *(uint8_t*)0x7fff001ff0e1 = v8359;
    *(uint8_t*)0x7fff001ff0df = v8340;
    *(uint8_t*)0x7fff001ff0de = v8341;
    *(uint8_t*)0x7fff001ff0dd = v8342;
    *(uint8_t*)0x7fff001ff0dc = v8343;
    *(uint8_t*)0x7fff001ff0db = v8344;
    *(uint8_t*)0x7fff001ff0da = v8345;
    *(uint8_t*)0x7fff001ff0d9 = v8346;
    *(uint128_t*)0x7fff001ff0d8 = v9626;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t523;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v8329;
    *(uint8_t*)0x7fff001ff0d6 = v8330;
    *(uint8_t*)0x7fff001ff0d5 = v8331;
    *(uint8_t*)0x7fff001ff0d4 = v8332;
    *(uint8_t*)0x7fff001ff0d3 = v8333;
    *(uint8_t*)0x7fff001ff0d2 = v8334;
    *(uint8_t*)0x7fff001ff0d1 = v8335;
    *(uint8_t*)0x7fff001ff0cf = v8316;
    *(uint8_t*)0x7fff001ff0ce = v8317;
    *(uint8_t*)0x7fff001ff0cd = v8318;
    *(uint8_t*)0x7fff001ff0cc = v8319;
    *(uint8_t*)0x7fff001ff0cb = v8320;
    *(uint8_t*)0x7fff001ff0ca = v8321;
    *(uint8_t*)0x7fff001ff0c9 = v8322;
    *(uint128_t*)0x7fff001ff0c8 = v9657;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x1;
    *(uint8_t*)0x7fff001ff0ab = 0x7f;
    *(uint8_t*)0x7fff001ff0aa = 0xff;
    *(uint8_t*)0x7fff001ff0a9 = 0xb6;
    *(uint128_t*)0x7fff001ff0a8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v8290;
    *(uint8_t*)0x7fff001ff096 = v8291;
    *(uint8_t*)0x7fff001ff095 = v8292;
    *(uint8_t*)0x7fff001ff094 = v8293;
    *(uint8_t*)0x7fff001ff093 = v8294;
    *(uint8_t*)0x7fff001ff092 = v8295;
    *(uint8_t*)0x7fff001ff091 = v8296;
    *(uint8_t*)0x7fff001ff08f = v2146;
    *(uint8_t*)0x7fff001ff08e = v2147;
    *(uint8_t*)0x7fff001ff08d = v2148;
    *(uint8_t*)0x7fff001ff08c = v2149;
    *(uint8_t*)0x7fff001ff08b = v2150;
    *(uint8_t*)0x7fff001ff08a = v2151;
    *(uint8_t*)0x7fff001ff089 = v2152;
    *(uint128_t*)0x7fff001ff088 = v9778;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t525;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v8277;
    *(uint8_t*)0x7fff001ff066 = v8278;
    *(uint8_t*)0x7fff001ff065 = v8279;
    *(uint8_t*)0x7fff001ff064 = v8280;
    *(uint8_t*)0x7fff001ff063 = v8281;
    *(uint8_t*)0x7fff001ff062 = v8282;
    *(uint8_t*)0x7fff001ff061 = v8283;
    *(uint8_t*)0x7fff001ff05f = v8264;
    *(uint8_t*)0x7fff001ff05e = v8265;
    *(uint8_t*)0x7fff001ff05d = v8266;
    *(uint8_t*)0x7fff001ff05c = v8267;
    *(uint8_t*)0x7fff001ff05b = v8268;
    *(uint8_t*)0x7fff001ff05a = v8269;
    *(uint8_t*)0x7fff001ff059 = v8270;
    *(uint128_t*)0x7fff001ff058 = v9869;

    // 0x18111e7e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff058 = v9924;

    // 0x18111e7f6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff1f8 = v9945;

    // 0x1807fb36f: push rbp
    *(uint8_t*)0x7fff001ff047 = t526;
    *(uint8_t*)0x7fff001ff046 = t527;
    *(uint8_t*)0x7fff001ff045 = t528;
    *(uint8_t*)0x7fff001ff044 = t529;
    *(uint8_t*)0x7fff001ff043 = t530;
    *(uint8_t*)0x7fff001ff042 = t531;
    *(uint8_t*)0x7fff001ff041 = t532;
    *(uint64_t*)0x7fff001ff040 = v9079;

    // 0x1807fb385: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fefa0 = v10008;

    // 0x1807fb39c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001feff8 = v10023;

    // 0x1807fb3ba: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa844852640586011;

    // 0x1807fb3cd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa844852640586012;

    // 0x1807fb3d5: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001ff010 = 0x0;

    // 0x1807fb3e4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfeca63f7e97e4466;

    // 0x1807fb3ea: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001ff018 = 0x0;

    // 0x1807fb3f9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfeca63f7e97e4465;

    // 0x1807fb402: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v10135;

    // 0x1807fb413: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001ff020 = v10152;

    // 0x1807fb42e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fefa8 = v10198;

    // 0x1807fb4a4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x1807fb4b5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff007 = t534;
    *(uint8_t*)0x7fff001ff006 = t535;
    *(uint8_t*)0x7fff001ff005 = t536;
    *(uint8_t*)0x7fff001ff004 = t537;
    *(uint8_t*)0x7fff001ff003 = t538;
    *(uint8_t*)0x7fff001ff002 = t539;
    *(uint8_t*)0x7fff001ff001 = t540;
    *(uint64_t*)0x7fff001ff000 = v10021;

    // 0x1807fb4db: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001ff02f = t541;
    *(uint8_t*)0x7fff001ff02e = t542;
    *(uint8_t*)0x7fff001ff02d = t543;
    *(uint8_t*)0x7fff001ff02c = t544;
    *(uint8_t*)0x7fff001ff02b = t545;
    *(uint8_t*)0x7fff001ff02a = t546;
    *(uint8_t*)0x7fff001ff029 = t547;
    *(uint64_t*)0x7fff001ff028 = v10318;

    // 0x1807fb4ec: cmp r8, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x1807fb529: cmp r8, rcx
    *(bytes<0>*)<sym> = t549;

    // 0x1807fb560: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001feee7 = t550;
    *(uint8_t*)0x7fff001feee6 = t551;
    *(uint8_t*)0x7fff001feee5 = t552;
    *(uint8_t*)0x7fff001feee4 = t553;
    *(uint8_t*)0x7fff001feee3 = t554;
    *(uint8_t*)0x7fff001feee2 = t555;
    *(uint8_t*)0x7fff001feee1 = t556;
    *(uint64_t*)0x7fff001feee0 = v10541;

    // 0x1807fb56b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
    *(uint64_t*)0x7fff001feec0 = v10566;

    // 0x1807fb579: cmp r8, rdx
    *(bytes<0>*)<sym> = t564;

    // 0x1807fb57c: mov r12d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x1807fb57f: adc r12d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x1807fb583: cmp rdx, 1
    *(bytes<0>*)<sym> = t567;

    // 0x1807fb587: adc r12d, -1
    *(bytes<0>*)<sym> = t568;

    // 0x1807fb58b: sub r12d, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x1807fb5fc: cmp rbx, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x1807fb602: mov r8d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1807fb605: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fefe0 = t571;

    // 0x1807fb637: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fefc7 = t572;
    *(uint8_t*)0x7fff001fefc6 = t573;
    *(uint8_t*)0x7fff001fefc5 = t574;
    *(uint8_t*)0x7fff001fefc4 = t575;
    *(uint8_t*)0x7fff001fefc3 = t576;
    *(uint8_t*)0x7fff001fefc2 = t577;
    *(uint8_t*)0x7fff001fefc1 = t578;
    *(uint64_t*)0x7fff001fefc0 = v10745;

    // 0x1807fb647: cmp rbx, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x1807fb64e: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = t580;
    *(uint32_t*)0x7fff001fef84 = t581;

    // 0x1807fb68f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x1807fb695: mov esi, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1807fb697: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fefe8 = t583;

    // 0x1807fb6a2: mov edx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1807fb6a4: and edx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1807fb6b0: movzx ecx, r14b
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x1807fb6b8: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fefc8 = v11032;

    // 0x1807fb6ca: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001feff0 = v11058;

    // 0x1807fb703: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001feeef = t587;
    *(uint8_t*)0x7fff001feeee = t588;
    *(uint8_t*)0x7fff001feeed = t589;
    *(uint8_t*)0x7fff001feeec = t590;
    *(uint8_t*)0x7fff001feeeb = t591;
    *(uint8_t*)0x7fff001feeea = t592;
    *(uint8_t*)0x7fff001feee9 = t593;
    *(uint64_t*)0x7fff001feee8 = v11115;

    // 0x1807fb70a: mov ecx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1807fb71e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fef9f = t595;
    *(uint8_t*)0x7fff001fef9e = t596;
    *(uint8_t*)0x7fff001fef9d = t597;
    *(uint8_t*)0x7fff001fef9c = t598;
    *(uint8_t*)0x7fff001fef9b = t599;
    *(uint8_t*)0x7fff001fef9a = t600;
    *(uint8_t*)0x7fff001fef99 = t601;
    *(uint64_t*)0x7fff001fef98 = v11139;

    // 0x1807fb735: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v11160;

    // 0x1807fb749: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001fefb0 = v11183;

    // 0x1807fb75a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fef2f = t602;
    *(uint8_t*)0x7fff001fef2e = t603;
    *(uint8_t*)0x7fff001fef2d = t604;
    *(uint8_t*)0x7fff001fef2c = t605;
    *(uint8_t*)0x7fff001fef2b = t591;
    *(uint8_t*)0x7fff001fef2a = t592;
    *(uint8_t*)0x7fff001fef29 = t593;
    *(uint64_t*)0x7fff001fef28 = v11131;

    // 0x1807fb769: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef97 = t606;
    *(uint8_t*)0x7fff001fef96 = t607;
    *(uint8_t*)0x7fff001fef95 = t608;
    *(uint8_t*)0x7fff001fef94 = t609;
    *(uint8_t*)0x7fff001fef93 = t610;
    *(uint8_t*)0x7fff001fef92 = t611;
    *(uint8_t*)0x7fff001fef91 = t612;
    *(uint64_t*)0x7fff001fef90 = v11219;

    // 0x1807fb77e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v10006;

    // 0x1807fb78c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fef8f = t613;
    *(uint8_t*)0x7fff001fef8e = t614;
    *(uint8_t*)0x7fff001fef8d = t615;
    *(uint8_t*)0x7fff001fef8c = t616;
    *(uint8_t*)0x7fff001fef8b = t617;
    *(uint8_t*)0x7fff001fef8a = t618;
    *(uint8_t*)0x7fff001fef89 = t619;
    *(uint64_t*)0x7fff001fef88 = v11255;

    // 0x1807fb797: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v11274;

    // 0x1807fb7a1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fef7f = 0x15;
    *(uint8_t*)0x7fff001fef7e = 0x35;
    *(uint8_t*)0x7fff001fef7d = 0x33;
    *(uint8_t*)0x7fff001fef7c = 0xa;
    *(uint8_t*)0x7fff001fef7b = 0x88;
    *(uint8_t*)0x7fff001fef7a = 0x8d;
    *(uint8_t*)0x7fff001fef79 = 0x2d;
    *(uint64_t*)0x7fff001fef78 = v11287;

    // 0x1807fb7ac: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v11300;

    // 0x1807fb7b7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v11313;

    // 0x1807fb7bf: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x7f;
    *(uint8_t*)0x7fff001fee9a = 0xff;
    *(uint8_t*)0x7fff001fee99 = 0xb6;
    *(uint64_t*)0x7fff001fee98 = v11326;

    // 0x1807fb7ca: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001fefb8 = v11339;

    // 0x1807fb7d8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001ff008 = v11352;

    // 0x1807fb7ea: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11367;

    // 0x1807fb7f8: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v11380;

    // 0x1807fb806: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11393;

    // 0x1807fb814: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001feebf = t627;
    *(uint8_t*)0x7fff001feebe = t628;
    *(uint8_t*)0x7fff001feebd = t629;
    *(uint8_t*)0x7fff001feebc = t630;
    *(uint8_t*)0x7fff001feebb = t631;
    *(uint8_t*)0x7fff001feeba = t632;
    *(uint8_t*)0x7fff001feeb9 = t633;
    *(uint64_t*)0x7fff001feeb8 = v11406;

    // 0x1807fb822: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v11419;

    // 0x1807fb830: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v11432;

    // 0x1807fb83e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v11445;

    // 0x1807fb84c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v11458;

    // 0x1807fb8df: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v11475;

    // 0x1807fb962: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v11365;

    // 0x1807fb9a9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v11823;

    // 0x1807fb9f6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa97dc2c85504cecd;

    // 0x1807fba17: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x7f;
    *(uint8_t*)0x7fff001fefaa = 0xff;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = v11544;

    // 0x1807fba30: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001ff020 = v11993;

    // 0x1807fba54: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffffe17fffb669;

    // 0x1807fba5b: cmp rsi, 1
    *(bytes<0>*)<sym> = 0x1e80004996;

    // 0x1807fbacb: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fefa7 = 0xd4;
    *(uint8_t*)0x7fff001fefa6 = 0x2;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x5f;
    *(uint8_t*)0x7fff001fefa3 = 0x77;
    *(uint8_t*)0x7fff001fefa2 = 0x8;
    *(uint8_t*)0x7fff001fefa1 = 0xf3;
    *(uint64_t*)0x7fff001fefa0 = v12211;

    // 0x1807fbb49: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v12349;

    // 0x1807fbb67: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v12389;

    // 0x1807fbbb6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v12490;

    // 0x1807fbc69: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x42;
    *(uint8_t*)0x7fff001fef46 = 0x81;
    *(uint8_t*)0x7fff001fef45 = 0x4;
    *(uint8_t*)0x7fff001fef44 = 0x83;
    *(uint8_t*)0x7fff001fef43 = 0x71;
    *(uint8_t*)0x7fff001fef42 = 0xcf;
    *(uint8_t*)0x7fff001fef41 = 0xcd;
    *(uint64_t*)0x7fff001fef40 = v12683;

    // 0x1807fbcac: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fef3f = 0xa3;
    *(uint8_t*)0x7fff001fef3e = 0x75;
    *(uint8_t*)0x7fff001fef3d = 0x9a;
    *(uint8_t*)0x7fff001fef3c = 0xc3;
    *(uint8_t*)0x7fff001fef3b = 0x1b;
    *(uint8_t*)0x7fff001fef3a = 0x10;
    *(uint8_t*)0x7fff001fef39 = 0x2b;
    *(uint64_t*)0x7fff001fef38 = v12763;

    // 0x1807fbcca: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fef4f = 0xf2;
    *(uint8_t*)0x7fff001fef4e = 0xe1;
    *(uint8_t*)0x7fff001fef4d = 0xcf;
    *(uint8_t*)0x7fff001fef4c = 0x9c;
    *(uint8_t*)0x7fff001fef4b = 0x3f;
    *(uint8_t*)0x7fff001fef4a = 0x67;
    *(uint8_t*)0x7fff001fef49 = 0x4d;
    *(uint64_t*)0x7fff001fef48 = v12801;

    // 0x1807fbd13: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fef37 = 0x6c;
    *(uint8_t*)0x7fff001fef36 = 0x34;
    *(uint8_t*)0x7fff001fef35 = 0xae;
    *(uint8_t*)0x7fff001fef34 = 0x6a;
    *(uint8_t*)0x7fff001fef33 = 0x1a;
    *(uint8_t*)0x7fff001fef32 = 0x29;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v12904;

    // 0x1807fbd84: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v13037;

    // 0x1807fbda2: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t581;

    // 0x1807fbde2: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fefe7 = t634;
    *(uint8_t*)0x7fff001fefe6 = t635;
    *(uint8_t*)0x7fff001fefe5 = t636;
    *(uint8_t*)0x7fff001fefe4 = t637;
    *(uint8_t*)0x7fff001fefe3 = t638;
    *(uint8_t*)0x7fff001fefe2 = t639;
    *(uint8_t*)0x7fff001fefe1 = t640;
    *(uint64_t*)0x7fff001fefe0 = v13163;

    // 0x1807fbdf5: movzx ecx, cl
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x1807fbe01: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13217;

    // 0x1807fbe32: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v13107;

    // 0x1807fbe3d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001ff037 = 0xd5;
    *(uint8_t*)0x7fff001ff036 = 0xba;
    *(uint8_t*)0x7fff001ff035 = 0xed;
    *(uint8_t*)0x7fff001ff034 = 0x2b;
    *(uint8_t*)0x7fff001ff033 = 0xe5;
    *(uint8_t*)0x7fff001ff032 = 0x77;
    *(uint8_t*)0x7fff001ff031 = 0x91;
    *(uint64_t*)0x7fff001ff030 = v13316;

    // 0x1807fbe67: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v13354;

    // 0x1807fbe8c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fef9f = t643;
    *(uint8_t*)0x7fff001fef9e = t644;
    *(uint8_t*)0x7fff001fef9d = t645;
    *(uint8_t*)0x7fff001fef9c = t646;
    *(uint8_t*)0x7fff001fef9b = t647;
    *(uint8_t*)0x7fff001fef9a = t648;
    *(uint8_t*)0x7fff001fef99 = t649;
    *(uint64_t*)0x7fff001fef98 = v13410;

    // 0x1807fbe98: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v13436;

    // 0x1807fbee5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v13513;

    // 0x1807fbeec: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v13532;

    // 0x1807fbef3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13395;

    // 0x1807fbf16: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fefd7 = t650;
    *(uint8_t*)0x7fff001fefd6 = t651;
    *(uint8_t*)0x7fff001fefd5 = t652;
    *(uint8_t*)0x7fff001fefd4 = t653;
    *(uint8_t*)0x7fff001fefd3 = t654;
    *(uint8_t*)0x7fff001fefd2 = t655;
    *(uint8_t*)0x7fff001fefd1 = t656;
    *(uint64_t*)0x7fff001fefd0 = v13585;

    // 0x1807fbf36: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13614;

    // 0x1807fbf47: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v13638;

    // 0x1807fbf6a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fef97 = t657;
    *(uint8_t*)0x7fff001fef96 = t658;
    *(uint8_t*)0x7fff001fef95 = t659;
    *(uint8_t*)0x7fff001fef94 = t660;
    *(uint8_t*)0x7fff001fef93 = t661;
    *(uint8_t*)0x7fff001fef92 = t662;
    *(uint8_t*)0x7fff001fef91 = t663;
    *(uint64_t*)0x7fff001fef90 = v13669;

    // 0x1807fbf7b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12565;

    // 0x1807fbf88: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v13690;

    // 0x1807fbfd8: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v13583;

    // 0x1807fbfdf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v13804;

    // 0x1807fc02d: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v12886;

    // 0x1807fc031: cmp rcx, rax
    *(bytes<0>*)<sym> = t664;

    // 0x1807fc03b: adc eax, 0
    *(bytes<0>*)<sym> = t665;

    // 0x1807fc095: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fef8f = t666;
    *(uint8_t*)0x7fff001fef8e = t667;
    *(uint8_t*)0x7fff001fef8d = t668;
    *(uint8_t*)0x7fff001fef8c = t669;
    *(uint8_t*)0x7fff001fef8b = t670;
    *(uint8_t*)0x7fff001fef8a = t671;
    *(uint8_t*)0x7fff001fef89 = t672;
    *(uint64_t*)0x7fff001fef88 = v14018;

    // 0x1807fc177: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v14233;

    // 0x1807fc306: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff05f = 0xd5;
    *(uint8_t*)0x7fff001ff05e = 0xba;
    *(uint8_t*)0x7fff001ff05d = 0xed;
    *(uint8_t*)0x7fff001ff05c = 0x2b;
    *(uint8_t*)0x7fff001ff05b = 0xe5;
    *(uint8_t*)0x7fff001ff05a = 0x77;
    *(uint8_t*)0x7fff001ff059 = 0x91;
    *(uint64_t*)0x7fff001ff058 = v14635;

    // 0x1807fc311: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001ff067 = t673;
    *(uint8_t*)0x7fff001ff066 = t674;
    *(uint8_t*)0x7fff001ff065 = t675;
    *(uint8_t*)0x7fff001ff064 = t676;
    *(uint8_t*)0x7fff001ff063 = t677;
    *(uint8_t*)0x7fff001ff062 = t678;
    *(uint8_t*)0x7fff001ff061 = t679;
    *(uint64_t*)0x7fff001ff060 = v14648;

    // 0x1807fc31a: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v14661;

    // 0x1807fc323: mov qword ptr [r12 + 0x20], rcx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v14674;

    // 0x1807fc32c: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001ff097 = t680;
    *(uint8_t*)0x7fff001ff096 = t681;
    *(uint8_t*)0x7fff001ff095 = t682;
    *(uint8_t*)0x7fff001ff094 = t683;
    *(uint8_t*)0x7fff001ff093 = t684;
    *(uint8_t*)0x7fff001ff092 = t685;
    *(uint8_t*)0x7fff001ff091 = t686;
    *(uint64_t*)0x7fff001ff090 = v14687;

    // 0x1807fc338: mov qword ptr [r12 + 0x70], rcx
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v14700;

    // 0x1807fc344: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v14713;

    // 0x1807fc350: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001ff0d7 = t687;
    *(uint8_t*)0x7fff001ff0d6 = t688;
    *(uint8_t*)0x7fff001ff0d5 = t689;
    *(uint8_t*)0x7fff001ff0d4 = t690;
    *(uint8_t*)0x7fff001ff0d3 = t691;
    *(uint8_t*)0x7fff001ff0d2 = t692;
    *(uint8_t*)0x7fff001ff0d1 = t693;
    *(uint64_t*)0x7fff001ff0d0 = v14726;

    // 0x1807fc359: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v14739;

    // 0x1807fc361: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v13998;

    // 0x1807fc370: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001ff117 = t694;
    *(uint8_t*)0x7fff001ff116 = t695;
    *(uint8_t*)0x7fff001ff115 = t696;
    *(uint8_t*)0x7fff001ff114 = t697;
    *(uint8_t*)0x7fff001ff113 = t698;
    *(uint8_t*)0x7fff001ff112 = t699;
    *(uint8_t*)0x7fff001ff111 = t700;
    *(uint64_t*)0x7fff001ff110 = v14763;

    // 0x1807fc378: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001ff127 = t701;
    *(uint8_t*)0x7fff001ff126 = t702;
    *(uint8_t*)0x7fff001ff125 = t703;
    *(uint8_t*)0x7fff001ff124 = t704;
    *(uint8_t*)0x7fff001ff123 = t705;
    *(uint8_t*)0x7fff001ff122 = t706;
    *(uint8_t*)0x7fff001ff121 = t707;
    *(uint64_t*)0x7fff001ff120 = v14128;

    // 0x1807fc380: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001ff157 = t708;
    *(uint8_t*)0x7fff001ff156 = t709;
    *(uint8_t*)0x7fff001ff155 = t710;
    *(uint8_t*)0x7fff001ff154 = t711;
    *(uint8_t*)0x7fff001ff153 = t712;
    *(uint8_t*)0x7fff001ff152 = t713;
    *(uint8_t*)0x7fff001ff151 = t714;
    *(uint64_t*)0x7fff001ff150 = v14160;

    // 0x1807fc388: mov qword ptr [r12 + 0x148], r13
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint64_t*)0x7fff001ff1a0 = v14252;

    // 0x1807fc394: mov qword ptr [r12 + 0x140], rcx
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint64_t*)0x7fff001ff198 = v14809;

    // 0x1807fc39c: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001ff1cf = t715;
    *(uint8_t*)0x7fff001ff1ce = t716;
    *(uint8_t*)0x7fff001ff1cd = t717;
    *(uint8_t*)0x7fff001ff1cc = t718;
    *(uint8_t*)0x7fff001ff1cb = t719;
    *(uint8_t*)0x7fff001ff1ca = t720;
    *(uint8_t*)0x7fff001ff1c9 = t721;
    *(uint64_t*)0x7fff001ff1c8 = v14392;

    // 0x1807fc3a4: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001ff1d7 = t722;
    *(uint8_t*)0x7fff001ff1d6 = t723;
    *(uint8_t*)0x7fff001ff1d5 = t724;
    *(uint8_t*)0x7fff001ff1d4 = t725;
    *(uint8_t*)0x7fff001ff1d3 = t726;
    *(uint8_t*)0x7fff001ff1d2 = t727;
    *(uint8_t*)0x7fff001ff1d1 = t728;
    *(uint64_t*)0x7fff001ff1d0 = v14482;

    // 0x1807fc3ac: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint64_t*)0x7fff001ff1e0 = v14561;

    // 0x1807fc3b4: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint64_t*)0x7fff001ff1d8 = v14553;

    // 0x1807fc3d3: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint64_t*)0x7fff001ff1e8 = v14895;

    // 0x1807fc46e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff1f7 = 0xa2;
    *(uint8_t*)0x7fff001ff1f6 = 0xe6;
    *(uint8_t*)0x7fff001ff1f5 = 0xfa;
    *(uint8_t*)0x7fff001ff1f4 = 0xe7;
    *(uint8_t*)0x7fff001ff1f3 = 0x84;
    *(uint8_t*)0x7fff001ff1f2 = 0xbe;
    *(uint8_t*)0x7fff001ff1f1 = 0x6b;
    *(uint64_t*)0x7fff001ff1f0 = v15044;

    // 0x1807fc491: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff1ff = 0xf9;
    *(uint8_t*)0x7fff001ff1fe = 0xa1;
    *(uint8_t*)0x7fff001ff1fd = 0xfe;
    *(uint8_t*)0x7fff001ff1fc = 0x8d;
    *(uint8_t*)0x7fff001ff1fb = 0x9a;
    *(uint8_t*)0x7fff001ff1fa = 0x25;
    *(uint8_t*)0x7fff001ff1f9 = 0x58;
    *(uint64_t*)0x7fff001ff1f8 = v15071;

    // 0x1807fc4be: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff207 = 0x78;
    *(uint8_t*)0x7fff001ff206 = 0x69;
    *(uint8_t*)0x7fff001ff205 = 0x36;
    *(uint8_t*)0x7fff001ff204 = 0x2c;
    *(uint8_t*)0x7fff001ff203 = 0x84;
    *(uint8_t*)0x7fff001ff202 = 0x91;
    *(uint8_t*)0x7fff001ff201 = 0xd2;
    *(uint64_t*)0x7fff001ff200 = v15114;

    // 0x1803af863: call 0x180390039
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x80;
    *(uint8_t*)0x7fff001ff052 = 0x3a;
    *(uint8_t*)0x7fff001ff051 = 0xf8;
    *(uint64_t*)0x7fff001ff050 = 0x1803af868;
```
