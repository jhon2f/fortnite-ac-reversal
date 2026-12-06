# Devirtualized pseudocode — chain driver_140438b4e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438b4e` |
| seed | `0x6f50067fb8d75de0` |
| insns_emulated | `4000` |
| expected_insns | `2273` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b06e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 5507 |
| stmts after lifting | 4284 |
| constant-only writes before fold | 2871 |
| constant-only writes after fold  | 2871 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 1888 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.38 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b070
```

## CSE common sub-expressions

```
    t1 = (v3644 ^ v3640)
    t2 = (v3646 * v3640)
    t3 = (v3657 >> 0x3c)
    t4 = (v3666 >> 0x20)
    t5 = (v3668 >> (zext<64>(extract<7:0>(v3659)) & 0x3f))
    t6 = (v3675 ^ v3653)
    t7 = (v3709 * v3640)
    t8 = (v3722 ^ v3720)
    t9 = (v3726 * v3720)
   t10 = (v3737 >> 0x3c)
   t11 = (v3746 >> 0x20)
   t12 = (v3748 >> (zext<64>(extract<7:0>(v3739)) & 0x3f))
   t13 = (v3755 ^ v3733)
   t14 = (v3762 * v3720)
   t15 = (v3716 ^ v3769)
   t16 = (v3837 ^ v3830)
   t17 = concat(0x0, ((v3851 == 0) ? 0x1 : 0x0))
   t18 = (v3879 ^ v3866)
   t19 = (v3883 * v3866)
   t20 = (v3894 >> 0x3c)
   t21 = (v3903 >> 0x20)
   t22 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t23 = (v3912 ^ v3890)
   t24 = (v3951 * v3866)
   t25 = (v3958 ^ v3962)
   t26 = (v3971 ^ v3964)
   t27 = concat(0x0, ((v3985 == 0) ? 0x1 : 0x0))
   t28 = (v3980 | v3846)
   t29 = concat(0x0, ((v4012 == 1) ? 0x1 : 0x0))
   t30 = (v3881 ^ v4016)
   t31 = (v4018 * v4016)
   t32 = (v4029 >> 0x3c)
   t33 = (v4038 >> 0x20)
   t34 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t35 = (v4047 ^ v4025)
   t36 = (v4067 * v4016)
   t37 = (v4074 ^ v3962)
   t38 = concat(0x0, ((v4100 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v4100 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4119)
   t41 = (v4127 * v4120)
   t42 = (v4144 - v4129)
   t43 = (v4162 + v4129)
   t44 = (v4170 + v4180)
   t45 = (v4228 * v4120)
   t46 = (v4240 - v4236)
   t47 = (v4287 - v4236)
   t48 = (v4303 + v4236)
   t49 = (v4295 - v4256)
   t50 = (v4311 + v4256)
   t51 = (v7998 * v4120)
   t52 = (v8006 + v7978)
   t53 = (v8010 + 0xffffffffffffff80)
   t54 = (v8037 - v8045)
   t55 = (v8057 + v8049)
   t56 = (v8045 + v7976)
   t57 = (v8075 + v8067)
   t58 = (v8216 - v8087)
   t59 = (v10989 ^ v10985)
   t60 = (v10991 * v10985)
   t61 = (v11002 >> 0x3c)
   t62 = (v11011 >> 0x20)
   t63 = (v11013 >> (zext<64>(extract<7:0>(v11004)) & 0x3f))
   t64 = (v11029 ^ v11027)
   t65 = (v11031 * v11027)
   t66 = (v11042 >> 0x3c)
   t67 = (v11051 >> 0x20)
   t68 = (v11053 >> (zext<64>(extract<7:0>(v11044)) & 0x3f))
   t69 = (v11020 ^ v10998)
   t70 = (v11067 * v10985)
   t71 = (v11060 ^ v11038)
   t72 = (v11078 * v11027)
   t73 = (v11085 ^ v11074)
   t74 = (v11096 + v11089)
   t75 = (v11108 ^ v11106)
   t76 = (v11110 * v11106)
   t77 = (v11121 >> 0x3c)
   t78 = (v11130 >> 0x20)
   t79 = (v11132 >> (zext<64>(extract<7:0>(v11123)) & 0x3f))
   t80 = (v11139 ^ v11117)
   t81 = (v11146 * v11106)
   t82 = (v11153 ^ v11074)
   t83 = (v11164 ^ v11157)
   t84 = (v11175 ^ v11173)
   t85 = (v11179 * v11173)
   t86 = (v11190 >> 0x3c)
   t87 = (v11199 >> 0x20)
   t88 = (v11201 >> (zext<64>(extract<7:0>(v11192)) & 0x3f))
   t89 = (v11208 ^ v11186)
   t90 = (v11215 * v11173)
   t91 = (v11222 ^ v11074)
   t92 = (v11233 ^ v11226)
   t93 = (v11235 | v11166)
   t94 = concat(0x0, ((v11295 == 1) ? 0x1 : 0x0))
   t95 = (v11301 ^ v11299)
   t96 = (v11303 * v11299)
   t97 = (v11314 >> 0x3c)
   t98 = (v11323 >> 0x20)
   t99 = (v11325 >> (zext<64>(extract<7:0>(v11316)) & 0x3f))
  t100 = (v11332 ^ v11310)
  t101 = (v11339 * v11299)
  t102 = (v11346 ^ v11074)
  t103 = concat(0x0, ((v11372 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v11376)
  t105 = (v11377 * v11098)
  t106 = zext<?>(v11414)
  t107 = (v11435 ^ v11433)
  t108 = (v11437 * v11433)
  t109 = (v11448 >> 0x3c)
  t110 = (v11457 >> 0x20)
  t111 = (v11459 >> (zext<64>(extract<7:0>(v11450)) & 0x3f))
  t112 = (v11466 ^ v11444)
  t113 = (v11473 * v11433)
  t114 = (v11480 ^ v3769)
  t115 = (v11504 - v11384)
  t116 = (v11514 + v11384)
  t117 = (v11491 - v11518)
  t118 = (v11534 + v11526)
  t119 = (v11536 * v11415)
  t120 = (v11584 + v11518)
  t121 = -(v11826)
  t122 = (v11836 - v11588)
  t123 = (v12199 - v11848)
  t124 = (v11972 + v12201)
  t125 = (v11828 - v12250)
  t126 = (v12266 + v12258)
  t127 = (v12388 + v12347)
  t128 = (v12404 + v12396)
  t129 = (v11588 + v2805)
  t130 = (v12414 + v12250)
  t131 = (v12438 + v12430)
  t132 = (v12516 - v12503)
  t133 = (v12546 * v12518)
  t134 = (v12557 - v12503)
  t135 = (v12503 + v12553)
  t136 = (v12559 - v12553)
  t137 = (v12518 - v12553)
  t138 = (v12567 + v12602)
  t139 = (v12583 - v12602)
  t140 = (v12691 & v12687)
  t141 = (v12693 + v12693)
  t142 = (v12514 + v12687)
  t143 = (v12708 - v12700)
  t144 = (v12710 & v12720)
  t145 = (v12689 >> 0x27)
  t146 = zext<?>(v12738)
  t147 = zext<?>(v12748)
  t148 = (v12712 & v12720)
  t149 = concat(0x0, (((~(v12772) & ~(v12776)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v12793)
  t151 = zext<?>(v12802)
  t152 = zext<?>(v12813)
  t153 = zext<?>(v12829)
  t154 = zext<?>(v12834)
  t155 = zext<?>(v12843)
  t156 = zext<?>(v12852)
  t157 = (v12853 << 0x27)
  t158 = (v12861 | v12756)
  t159 = (v12891 | v12544)
  t160 = (v12918 - v12868)
  t161 = (v12931 * v12909)
  t162 = (v12939 + v12868)
  t163 = (v12962 - v12916)
  t164 = (v12964 * v12909)
  t165 = (v12972 + v12916)
  t166 = (v13006 >> 0x27)
  t167 = (v12916 + v13015)
  t168 = (v13017 & v13019)
  t169 = zext<?>(v13036)
  t170 = (v13037 << 0x27)
  t171 = (v13045 | v13021)
  t172 = (v13059 - v13052)
  t173 = (v13061 * v12909)
  t174 = (v13069 + v13052)
  t175 = (v13094 ^ v13092)
  t176 = (v13096 * v13092)
  t177 = (v13107 >> 0x3c)
  t178 = (v13116 >> 0x20)
  t179 = (v13118 >> (zext<64>(extract<7:0>(v13109)) & 0x3f))
  t180 = (v13125 ^ v13103)
  t181 = (v13132 * v13092)
  t182 = (v13145 ^ v13143)
  t183 = (v13147 * v13143)
  t184 = (v13158 >> 0x3c)
  t185 = (v13167 >> 0x20)
  t186 = (v13169 >> (zext<64>(extract<7:0>(v13160)) & 0x3f))
  t187 = (v13176 ^ v13154)
  t188 = (v13183 * v13143)
  t189 = (v13190 ^ v13139)
  t190 = (v13201 ^ v13194)
  t191 = (v13210 + v13203)
  t192 = (v13231 & v13019)
  t193 = (v13212 + v13220)
  t194 = (v13240 & v13019)
  t195 = (v13212 >> 0x27)
  t196 = zext<?>(v13273)
  t197 = (v13274 << 0x27)
  t198 = (v13282 | v13242)
  t199 = (v13296 | v3987)
  t200 = (v13305 | v13298)
  t201 = (v13307 | v12877)
  t202 = (v13321 * v13289)
  t203 = (v13327 * v13289)
  t204 = (v13329 + v13220)
  t205 = (v13360 * v13353)
  t206 = (v13368 + v13323)
  t207 = (v13517 - v13510)
  t208 = (v13519 * v12909)
  t209 = (v13527 + v13510)
  t210 = (v13550 ^ v13194)
  t211 = (v13559 + v13552)
  t212 = (v13595 + v13561)
  t213 = (v13597 & v13460)
  t214 = (v13561 >> 0x27)
  t215 = zext<?>(v13627)
  t216 = (v13628 << 0x27)
  t217 = (v13636 | v13605)
  t218 = (v13650 * v13643)
  t219 = (v13652 - v13587)
  t220 = (v13656 * v13664)
  t221 = (v13587 + v13666)
  t222 = (v13682 + v13666)
  t223 = -(v13666)
  t224 = (v13700 - v13680)
  t225 = (v13680 + v13712)
  t226 = (v13684 + v13712)
  t227 = (v13692 - v13712)
  t228 = -(v13724)
  t229 = (v13780 & v13460)
  t230 = (v12803 << 0x27)
  t231 = (v13782 - v13796)
  t232 = (v13798 + v13789)
  t233 = (v13818 - v13796)
  t234 = (v13796 + v13814)
  t235 = (v13820 - v13814)
  t236 = (v13844 | v13664)
  t237 = (v13853 * v13836)
  t238 = (v13860 + v13828)
  t239 = concat(extract<63:8>(v14435), 0x0)
  t240 = (v14607 - v14609)
  t241 = (v14611 * v14619)
  t242 = (v14621 + v14609)
  t243 = (v14653 - v14646)
  t244 = (v14663 + v14655)
  t245 = (v14665 * v14619)
  t246 = (v14675 + v14683)
  t247 = (v14706 - v14708)
  t248 = (v14710 * v14619)
  t249 = (v14718 + v14708)
  t250 = (v14741 - v14743)
  t251 = (v14765 - v14757)
  t252 = (v14775 + v14767)
  t253 = (v14757 + v2805)
  t254 = (v14797 + v14789)
  t255 = (v14850 * v11415)
  t256 = (v14844 - v14852)
  t257 = (v14873 + v14865)
  t258 = (v14865 - v14883)
  t259 = (v14887 + v14848)
  t260 = (v14907 + v14852)
  t261 = (v14915 + v14883)
  t262 = (v14939 + v14357)
  t263 = (v14941 + v14931)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2818)
  t349 = extract<55:48>(v2818)
  t350 = extract<47:40>(v2818)
  t351 = extract<39:32>(v2818)
  t352 = extract<31:24>(v2818)
  t353 = extract<23:16>(v2818)
  t354 = extract<15:8>(v2818)
  t355 = extract<63:56>(v3008)
  t356 = extract<55:48>(v3008)
  t357 = extract<47:40>(v3008)
  t358 = extract<39:32>(v3008)
  t359 = extract<31:24>(v3008)
  t360 = extract<23:16>(v3008)
  t361 = extract<15:8>(v3008)
  t362 = extract<63:56>(v3034)
  t363 = extract<55:48>(v3034)
  t364 = extract<47:40>(v3034)
  t365 = extract<39:32>(v3034)
  t366 = extract<31:24>(v3034)
  t367 = extract<23:16>(v3034)
  t368 = extract<15:8>(v3034)
  t369 = extract<63:56>(v3047)
  t370 = extract<55:48>(v3047)
  t371 = extract<47:40>(v3047)
  t372 = extract<39:32>(v3047)
  t373 = extract<31:24>(v3047)
  t374 = extract<23:16>(v3047)
  t375 = extract<15:8>(v3047)
  t376 = extract<63:56>(v3062)
  t377 = extract<55:48>(v3062)
  t378 = extract<47:40>(v3062)
  t379 = extract<39:32>(v3062)
  t380 = extract<31:24>(v3062)
  t381 = extract<23:16>(v3062)
  t382 = extract<15:8>(v3062)
  t383 = extract<63:56>(v3088)
  t384 = extract<55:48>(v3088)
  t385 = extract<47:40>(v3088)
  t386 = extract<39:32>(v3088)
  t387 = extract<31:24>(v3088)
  t388 = extract<23:16>(v3088)
  t389 = extract<15:8>(v3088)
  t390 = extract<63:56>(v3114)
  t391 = extract<55:48>(v3114)
  t392 = extract<47:40>(v3114)
  t393 = extract<39:32>(v3114)
  t394 = extract<31:24>(v3114)
  t395 = extract<23:16>(v3114)
  t396 = extract<15:8>(v3114)
  t397 = extract<63:56>(v3127)
  t398 = extract<55:48>(v3127)
  t399 = extract<47:40>(v3127)
  t400 = extract<39:32>(v3127)
  t401 = extract<31:24>(v3127)
  t402 = extract<23:16>(v3127)
  t403 = extract<15:8>(v3127)
  t404 = extract<63:56>(v3140)
  t405 = extract<55:48>(v3140)
  t406 = extract<47:40>(v3140)
  t407 = extract<39:32>(v3140)
  t408 = extract<31:24>(v3140)
  t409 = extract<23:16>(v3140)
  t410 = extract<15:8>(v3140)
  t411 = extract<63:56>(v3769)
  t412 = extract<55:48>(v3769)
  t413 = extract<47:40>(v3769)
  t414 = extract<39:32>(v3769)
  t415 = extract<31:24>(v3769)
  t416 = extract<23:16>(v3769)
  t417 = extract<15:8>(v3769)
  t418 = extract<63:56>(v3921)
  t419 = extract<55:48>(v3921)
  t420 = extract<47:40>(v3921)
  t421 = extract<39:32>(v3921)
  t422 = extract<31:24>(v3921)
  t423 = extract<23:16>(v3921)
  t424 = extract<15:8>(v3921)
  t425 = (v4078 - v4085)
  t426 = (extract<31:0>(v4117) & extract<31:0>(v4014))
  t427 = extract<63:56>(v4120)
  t428 = extract<55:48>(v4120)
  t429 = extract<47:40>(v4120)
  t430 = extract<39:32>(v4120)
  t431 = extract<31:24>(v4119)
  t432 = extract<23:16>(v4119)
  t433 = extract<15:8>(v4119)
  t434 = extract<63:56>(v8079)
  t435 = extract<55:48>(v8079)
  t436 = extract<47:40>(v8079)
  t437 = extract<39:32>(v8079)
  t438 = extract<31:24>(v8079)
  t439 = extract<23:16>(v8079)
  t440 = extract<15:8>(v8079)
  t441 = (v11350 - v11357)
  t442 = (extract<31:0>(v11374) & extract<31:0>(v11297))
  t443 = (v4119 & 0x1)
  t444 = extract<63:56>(v11415)
  t445 = extract<55:48>(v11415)
  t446 = extract<47:40>(v11415)
  t447 = extract<39:32>(v11415)
  t448 = extract<31:24>(v11414)
  t449 = extract<23:16>(v11414)
  t450 = extract<15:8>(v11414)
  t451 = extract<63:56>(v11484)
  t452 = extract<55:48>(v11484)
  t453 = extract<47:40>(v11484)
  t454 = extract<39:32>(v11484)
  t455 = extract<31:24>(v11484)
  t456 = extract<23:16>(v11484)
  t457 = extract<15:8>(v11484)
  t458 = extract<63:56>(v12463)
  t459 = extract<55:48>(v12463)
  t460 = extract<47:40>(v12463)
  t461 = extract<39:32>(v12463)
  t462 = extract<31:24>(v12463)
  t463 = extract<23:16>(v12463)
  t464 = extract<15:8>(v12463)
  t465 = extract<63:56>(v12668)
  t466 = extract<55:48>(v12668)
  t467 = extract<47:40>(v12668)
  t468 = extract<39:32>(v12668)
  t469 = extract<31:24>(v12668)
  t470 = extract<23:16>(v12668)
  t471 = extract<15:8>(v12668)
  t472 = (extract<31:0>(v12736) << 0x17)
  t473 = (v12738 & extract<31:0>(v12729))
  t474 = (v12756 - v12722)
  t475 = (v12738 + extract<31:0>(v12729))
  t476 = (v12793 - v12748)
  t477 = (v12802 & 0x43327f)
  t478 = (v12722 - v12687)
  t479 = extract<31:0>((v12778 + (v12814 * 0x2)))
  t480 = (v12802 + zext<?>(v12823))
  t481 = (v12834 - v12829)
  t482 = (v12843 + 0x43327f)
  t483 = extract<63:56>(v12868)
  t484 = extract<55:48>(v12868)
  t485 = extract<47:40>(v12868)
  t486 = extract<39:32>(v12868)
  t487 = extract<31:24>(v12868)
  t488 = extract<23:16>(v12868)
  t489 = extract<15:8>(v12868)
  t490 = extract<63:56>(v12943)
  t491 = extract<55:48>(v12943)
  t492 = extract<47:40>(v12943)
  t493 = extract<39:32>(v12943)
  t494 = extract<31:24>(v12943)
  t495 = extract<23:16>(v12943)
  t496 = extract<15:8>(v12943)
  t497 = extract<63:56>(v12909)
  t498 = extract<55:48>(v12909)
  t499 = extract<47:40>(v12909)
  t500 = extract<39:32>(v12909)
  t501 = extract<31:24>(v12909)
  t502 = extract<23:16>(v12909)
  t503 = extract<15:8>(v12909)
  t504 = extract<63:56>(v12987)
  t505 = extract<55:48>(v12987)
  t506 = extract<47:40>(v12987)
  t507 = extract<39:32>(v12987)
  t508 = extract<31:24>(v12987)
  t509 = extract<23:16>(v12987)
  t510 = extract<15:8>(v12987)
  t511 = (v13021 - v13015)
  t512 = (extract<31:0>(v13008) + zext<?>(v13030))
  t513 = extract<63:56>(v13073)
  t514 = extract<55:48>(v13073)
  t515 = extract<47:40>(v13073)
  t516 = extract<39:32>(v13073)
  t517 = extract<31:24>(v13073)
  t518 = extract<23:16>(v13073)
  t519 = extract<15:8>(v13073)
  t520 = (v13242 - v13233)
  t521 = ((extract<31:0>(v13258) + 0xff) + zext<?>(v13267))
  t522 = extract<63:56>(v13372)
  t523 = extract<55:48>(v13372)
  t524 = extract<47:40>(v13372)
  t525 = extract<39:32>(v13372)
  t526 = extract<31:24>(v13372)
  t527 = extract<23:16>(v13372)
  t528 = extract<15:8>(v13372)
  t529 = extract<63:56>(v13531)
  t530 = extract<55:48>(v13531)
  t531 = extract<47:40>(v13531)
  t532 = extract<39:32>(v13531)
  t533 = extract<31:24>(v13531)
  t534 = extract<23:16>(v13531)
  t535 = extract<15:8>(v13531)
  t536 = (v13605 - v13224)
  t537 = ((extract<31:0>(v13612) + 0xff) + zext<?>(v13621))
  t538 = extract<63:56>(v14357)
  t539 = extract<55:48>(v14357)
  t540 = extract<47:40>(v14357)
  t541 = extract<39:32>(v14357)
  t542 = extract<31:24>(v14357)
  t543 = extract<23:16>(v14357)
  t544 = extract<15:8>(v14357)
  t545 = extract<63:56>(v14370)
  t546 = extract<55:48>(v14370)
  t547 = extract<47:40>(v14370)
  t548 = extract<39:32>(v14370)
  t549 = extract<31:24>(v14370)
  t550 = extract<23:16>(v14370)
  t551 = extract<15:8>(v14370)
  t552 = extract<63:56>(v14383)
  t553 = extract<55:48>(v14383)
  t554 = extract<47:40>(v14383)
  t555 = extract<39:32>(v14383)
  t556 = extract<31:24>(v14383)
  t557 = extract<23:16>(v14383)
  t558 = extract<15:8>(v14383)
  t559 = extract<63:56>(v14396)
  t560 = extract<55:48>(v14396)
  t561 = extract<47:40>(v14396)
  t562 = extract<39:32>(v14396)
  t563 = extract<31:24>(v14396)
  t564 = extract<23:16>(v14396)
  t565 = extract<15:8>(v14396)
  t566 = extract<63:56>(v14409)
  t567 = extract<55:48>(v14409)
  t568 = extract<47:40>(v14409)
  t569 = extract<39:32>(v14409)
  t570 = extract<31:24>(v14409)
  t571 = extract<23:16>(v14409)
  t572 = extract<15:8>(v14409)
  t573 = extract<63:56>(v14422)
  t574 = extract<55:48>(v14422)
  t575 = extract<47:40>(v14422)
  t576 = extract<39:32>(v14422)
  t577 = extract<31:24>(v14422)
  t578 = extract<23:16>(v14422)
  t579 = extract<15:8>(v14422)
  t580 = extract<63:56>(v14435)
  t581 = extract<55:48>(v14435)
  t582 = extract<47:40>(v14435)
  t583 = extract<39:32>(v14435)
  t584 = extract<31:24>(v14435)
  t585 = extract<23:16>(v14435)
  t586 = extract<15:8>(v14435)
  t587 = extract<63:56>(v13772)
  t588 = extract<55:48>(v13772)
  t589 = extract<47:40>(v13772)
  t590 = extract<39:32>(v13772)
  t591 = extract<31:24>(v13772)
  t592 = extract<23:16>(v13772)
  t593 = extract<15:8>(v13772)
  t594 = extract<63:56>(v13864)
  t595 = extract<55:48>(v13864)
  t596 = extract<47:40>(v13864)
  t597 = extract<39:32>(v13864)
  t598 = extract<31:24>(v13864)
  t599 = extract<23:16>(v13864)
  t600 = extract<15:8>(v13864)
  t601 = extract<63:56>(v14625)
  t602 = extract<55:48>(v14625)
  t603 = extract<47:40>(v14625)
  t604 = extract<39:32>(v14625)
  t605 = extract<31:24>(v14625)
  t606 = extract<23:16>(v14625)
  t607 = extract<15:8>(v14625)
  t608 = extract<63:56>(v14687)
  t609 = extract<55:48>(v14687)
  t610 = extract<47:40>(v14687)
  t611 = extract<39:32>(v14687)
  t612 = extract<31:24>(v14687)
  t613 = extract<23:16>(v14687)
  t614 = extract<15:8>(v14687)
  t615 = extract<63:56>(v14722)
  t616 = extract<55:48>(v14722)
  t617 = extract<47:40>(v14722)
  t618 = extract<39:32>(v14722)
  t619 = extract<31:24>(v14722)
  t620 = extract<23:16>(v14722)
  t621 = extract<15:8>(v14722)
  t622 = extract<63:56>(v14807)
  t623 = extract<55:48>(v14807)
  t624 = extract<47:40>(v14807)
  t625 = extract<39:32>(v14807)
  t626 = extract<31:24>(v14807)
  t627 = extract<23:16>(v14807)
  t628 = extract<15:8>(v14807)
  t629 = extract<7:0>(v15015)
  t630 = (0x2 * extract<7:0>(v15015))
  t631 = (0x3 * extract<7:0>(v15015))
  t632 = (0x4 * extract<7:0>(v15015))
  t633 = (0x5 * extract<7:0>(v15015))
  t634 = (0x6 * extract<7:0>(v15015))
  t635 = (0x7 * extract<7:0>(v15015))
  t636 = (0x8 * extract<7:0>(v15015))
  t637 = (0x9 * extract<7:0>(v15015))
  t638 = (0xa * extract<7:0>(v15015))
  t639 = (0xb * extract<7:0>(v15015))
  t640 = (0xc * extract<7:0>(v15015))
  t641 = (0xd * extract<7:0>(v15015))
  t642 = (0xe * extract<7:0>(v15015))
  t643 = (0xf * extract<7:0>(v15015))
  t644 = (0x10 * extract<7:0>(v15015))
  t645 = (0x11 * extract<7:0>(v15015))
  t646 = (0x12 * extract<7:0>(v15015))
  t647 = (0x13 * extract<7:0>(v15015))
  t648 = (0x14 * extract<7:0>(v15015))
  t649 = (0x15 * extract<7:0>(v15015))
  t650 = (0x16 * extract<7:0>(v15015))
  t651 = (0x17 * extract<7:0>(v15015))
  t652 = (0x18 * extract<7:0>(v15015))
  t653 = (0x19 * extract<7:0>(v15015))
  t654 = (0x1a * extract<7:0>(v15015))
  t655 = (0x1b * extract<7:0>(v15015))
  t656 = (0x1c * extract<7:0>(v15015))
  t657 = (0x1d * extract<7:0>(v15015))
  t658 = (0x1e * extract<7:0>(v15015))
  t659 = (0x1f * extract<7:0>(v15015))
  t660 = (0x20 * extract<7:0>(v15015))
  t661 = (0x21 * extract<7:0>(v15015))
  t662 = (0x22 * extract<7:0>(v15015))
  t663 = (0x23 * extract<7:0>(v15015))
  t664 = (0x24 * extract<7:0>(v15015))
  t665 = (0x25 * extract<7:0>(v15015))
  t666 = (0x26 * extract<7:0>(v15015))
  t667 = (0x27 * extract<7:0>(v15015))
  t668 = (0x28 * extract<7:0>(v15015))
  t669 = (0x29 * extract<7:0>(v15015))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14126fe2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411980f8: mov rbp, rsp
    rbp = v2783;

    // 0x141198102: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14119810d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141198119: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141198128: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x141198150: mov r9, rsi
    r9 = v2872;

    // 0x141198187: mov rdi, rsi
    rdi = v2934;

    // 0x141198198: mov rax, rcx
    rax = v2951;

    // 0x1411981ab: mov rax, rdi
    rax = v2936;

    // 0x1411981ae: or rax, r9
    rax = v2874;

    // 0x1411981b1: imul rsi, rax
    rsi = v2971;

    // 0x1411981bb: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1411981d0: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1411981dc: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1411981eb: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1411981f3: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141198202: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141198211: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14119822f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14119823e: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14119824d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14119825c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x141198286: mov rsi, rcx
    rsi = v2951;

    // 0x141198299: imul rdi, rax
    rdi = v3200;

    // 0x1411982be: mov rsi, rcx
    rsi = v2951;

    // 0x1411982d1: imul rdi, rax
    rdi = v3262;

    // 0x1411982f6: mov rsi, rcx
    rsi = v2951;

    // 0x141198309: imul rdi, rax
    rdi = v3324;

    // 0x14119832e: mov rsi, rcx
    rsi = v2951;

    // 0x141198341: imul rdi, rax
    rdi = v3386;

    // 0x141198366: mov rdx, rcx
    rdx = v2951;

    // 0x141198379: imul rdi, rax
    rdi = v3448;

    // 0x14119837d: mov r9, rax
    r9 = v2981;

    // 0x1411983f7: mov rcx, rdx
    rcx = v3597;

    // 0x14119840a: imul rdi, rax
    rdi = v3617;

    // 0x14119841c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3008;

    // 0x141198423: mov rbx, rax
    rbx = v3642;

    // 0x141198426: xor rbx, r11
    rbx = t1;

    // 0x141198429: imul rbx, r11
    rbx = t2;

    // 0x14119842d: mov rcx, rbx
    rcx = v3653;

    // 0x141198430: shr rcx, 0x3c
    rcx = t3;

    // 0x141198434: mov r14, rbx
    r14 = v3653;

    // 0x141198437: shr r14, 0x20
    r14 = t4;

    // 0x14119843b: shr r14, cl
    r14 = t5;

    // 0x14119844b: xor r14, rbx
    r14 = t6;

    // 0x14119844e: imul r14, r11
    r14 = t7;

    // 0x14119845c: mov r11, rax
    r11 = v3642;

    // 0x14119845f: mov r10, rax
    r10 = v3642;

    // 0x141198462: xor r11, rdi
    r11 = t8;

    // 0x141198465: imul r11, rdi
    r11 = t9;

    // 0x141198469: mov rcx, r11
    rcx = v3733;

    // 0x14119846c: shr rcx, 0x3c
    rcx = t10;

    // 0x141198470: mov rax, r11
    rax = v3733;

    // 0x141198473: shr rax, 0x20
    rax = t11;

    // 0x141198477: shr rax, cl
    rax = t12;

    // 0x14119847a: xor rax, r11
    rax = t13;

    // 0x14119847d: imul rax, rdi
    rax = t14;

    // 0x141198488: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3497;

    // 0x14119848c: imul rcx, r9
    rcx = v3784;

    // 0x1411984b5: xor r14, rax
    r14 = t15;

    // 0x1411984c4: xor r15, r14
    r15 = t16;

    // 0x1411984c7: setne al
    rax = t17;

    // 0x1411984e2: mov r12, r10
    r12 = v3724;

    // 0x1411984e5: mov r9, r10
    r9 = v3724;

    // 0x1411984e8: xor r12, r14
    r12 = t18;

    // 0x1411984eb: imul r12, r14
    r12 = t19;

    // 0x1411984ef: mov rcx, r12
    rcx = v3890;

    // 0x1411984f2: shr rcx, 0x3c
    rcx = t20;

    // 0x1411984f6: mov r13, r12
    r13 = v3890;

    // 0x1411984f9: shr r13, 0x20
    r13 = t21;

    // 0x1411984fd: shr r13, cl
    r13 = t22;

    // 0x14119850a: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3114;

    // 0x141198515: mov rax, qword ptr [rbp - 0xf0]
    rax = v3526;

    // 0x14119851c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3786;

    // 0x141198520: mov rsi, qword ptr [rbp - 8]
    rsi = v3556;

    // 0x141198528: xor r13, r12
    r13 = t23;

    // 0x14119852b: imul r13, r14
    r13 = t24;

    // 0x14119852f: mov r12, qword ptr [rbp - 0x90]
    r12 = v3769;

    // 0x141198536: xor r13, r12
    r13 = t25;

    // 0x141198545: xor rcx, r13
    rcx = t26;

    // 0x141198548: setne sil
    rsi = t27;

    // 0x141198555: or rcx, r15
    rcx = t28;

    // 0x141198558: sete sil
    rsi = t29;

    // 0x141198566: xor r9, r15
    r9 = t30;

    // 0x141198569: imul r9, r15
    r9 = t31;

    // 0x14119856d: mov rcx, r9
    rcx = v4025;

    // 0x141198570: shr rcx, 0x3c
    rcx = t32;

    // 0x141198574: mov r14, r9
    r14 = v4025;

    // 0x141198577: shr r14, 0x20
    r14 = t33;

    // 0x14119857b: shr r14, cl
    r14 = t34;

    // 0x14119858c: xor r14, r9
    r14 = t35;

    // 0x14119858f: imul r14, r15
    r14 = t36;

    // 0x141198593: xor r14, r12
    r14 = t37;

    // 0x1411985a5: setne al
    rax = t38;

    // 0x1411985b5: sete r8b
    r8 = t39;

    // 0x1411985b9: and r8d, esi
    r8 = t40;

    // 0x1411985c0: imul rcx, r8
    rcx = t41;

    // 0x1411985ce: sub rbx, rcx
    rbx = t42;

    // 0x1411985d1: mov r15, qword ptr [rbp - 0x180]
    r15 = v3060;

    // 0x1411985db: add r11, rcx
    r11 = t43;

    // 0x1411985de: mov r10, qword ptr [rbp - 0x38]
    r10 = v2981;

    // 0x1411985e2: imul rbx, r10
    rbx = v4152;

    // 0x1411985e6: add r11, rbx
    r11 = t44;

    // 0x1411985f3: mov rax, qword ptr [rcx + r11]
    rax = v3934;

    // 0x141198608: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2844;

    // 0x141198622: imul rdi, r8
    rdi = t45;

    // 0x141198629: sub rdx, rdi
    rdx = t46;

    // 0x14119862c: imul rdx, r10
    rdx = v4248;

    // 0x14119864b: sub rsi, rdi
    rsi = t47;

    // 0x141198651: add rcx, rdi
    rcx = t48;

    // 0x141198654: sub rsi, rdx
    rsi = t49;

    // 0x141198657: add rcx, rdx
    rcx = t50;

    // 0x14119865e: add rcx, rsi
    rcx = v4327;

    // 0x14119866b: mov r10, qword ptr [rax + rcx]
    r10 = v3934;

    // 0x141198680: mov rdi, r15
    rdi = v4360;

    // 0x141198690: mov r9, r10
    r9 = v4349;

    // 0x14119869a: mov rcx, r9
    rcx = v4383;

    // 0x1411986a1: mov rsi, r9
    rsi = v4383;

    // 0x1411986c9: mov r8, r10
    r8 = v4349;

    // 0x1411986d3: mov rcx, r8
    rcx = v4444;

    // 0x1411986da: mov r9, r8
    r9 = v4444;

    // 0x1411986ee: mov r11, r9
    r11 = v4480;

    // 0x141198708: mov r8, r10
    r8 = v4349;

    // 0x141198712: mov rcx, r8
    rcx = v4513;

    // 0x141198719: mov r9, r8
    r9 = v4513;

    // 0x141198754: mov r8, r10
    r8 = v4349;

    // 0x14119875e: mov rcx, r8
    rcx = v4607;

    // 0x141198765: mov r9, r8
    r9 = v4607;

    // 0x141198790: mov r11, rcx
    r11 = v4668;

    // 0x1411987ab: add rcx, rdx
    rcx = v4689;

    // 0x1411987c2: mov rcx, r15
    rcx = v4360;

    // 0x1411987e9: add r12, rdx
    r12 = v4759;

    // 0x1411987f9: mov rcx, r15
    rcx = v4360;

    // 0x141198820: add r8, rdx
    r8 = v4818;

    // 0x141198830: mov rcx, r15
    rcx = v4360;

    // 0x141198857: add rdi, r9
    rdi = v4877;

    // 0x141198867: mov rcx, r15
    rcx = v4360;

    // 0x14119888e: add rsi, r9
    rsi = v4936;

    // 0x14119889e: mov rcx, r15
    rcx = v4360;

    // 0x1411988c5: add rdx, r9
    rdx = v4995;

    // 0x1411988c8: mov r9, rdx
    r9 = v5007;

    // 0x1411988cb: mov rax, r10
    rax = v4349;

    // 0x1411988d1: mov rcx, r15
    rcx = v4360;

    // 0x1411988db: mov r15, r11
    r15 = v4675;

    // 0x1411988de: add rcx, rax
    rcx = v5019;

    // 0x1411988ff: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4701;

    // 0x14119894b: mov rdx, r10
    rdx = v4349;

    // 0x14119894e: mov rsi, r10
    rsi = v4349;

    // 0x141198969: mov r10, rdx
    r10 = v5188;

    // 0x141198980: mov rdx, rsi
    rdx = v5186;

    // 0x141198983: mov rdi, rsi
    rdi = v5186;

    // 0x1411989b5: mov rcx, r11
    rcx = v5345;

    // 0x1411989ca: add rcx, rax
    rcx = v5359;

    // 0x141198a04: mov r10, r9
    r10 = v5468;

    // 0x141198a2b: mov rdx, r11
    rdx = v5345;

    // 0x141198a3c: add rdx, rax
    rdx = v5545;

    // 0x141198a50: mov r12, rcx
    r12 = v5543;

    // 0x141198a63: mov r13, rax
    r13 = v5580;

    // 0x141198acb: mov rax, r13
    rax = v5606;

    // 0x141198b47: mov r14, qword ptr [rbp - 0x38]
    r14 = v5186;

    // 0x141198b59: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5188;

    // 0x141198b6e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5284;

    // 0x141198b9b: add rcx, rax
    rcx = v6068;

    // 0x141198b9e: mov r8, rcx
    r8 = v6080;

    // 0x141198ba1: mov rax, qword ptr [rbp - 0x30]
    rax = v5095;

    // 0x141198ba9: mov rcx, r14
    rcx = v5961;

    // 0x141198bed: mov r11, rdi
    r11 = v6092;

    // 0x141198c13: mov r13, r11
    r13 = v6185;

    // 0x141198c87: mov r12, qword ptr [rbp - 0x38]
    r12 = v5186;

    // 0x141198cc2: mov rsi, rcx
    rsi = v6510;

    // 0x141198d3c: mov r15, qword ptr [rbp - 0x38]
    r15 = v5186;

    // 0x141198d53: mov r13, qword ptr [rbp - 0x28]
    r13 = v5188;

    // 0x141198d5b: mov rsi, rdx
    rsi = v6747;

    // 0x141198d70: mov r12, qword ptr [rbp - 0x78]
    r12 = v5284;

    // 0x141198d9c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5041;

    // 0x141198da4: add rdx, rax
    rdx = v6828;

    // 0x141198da7: mov rsi, rdx
    rsi = v6842;

    // 0x141198daa: mov rax, qword ptr [rbp - 0x68]
    rax = v5110;

    // 0x141198db5: mov rax, qword ptr [rbp - 0x40]
    rax = v5565;

    // 0x141198dc1: mov r14, rax
    r14 = v6858;

    // 0x141198dce: mov rdi, rdx
    rdi = v6891;

    // 0x141198dde: mov r8, rdx
    r8 = v6913;

    // 0x141198e0d: mov r8, qword ptr [rbp - 8]
    r8 = v4277;

    // 0x141198eba: mov rsi, rdx
    rsi = v7268;

    // 0x141198efb: add rcx, rax
    rcx = v7347;

    // 0x141198efe: mov rdi, rcx
    rdi = v7359;

    // 0x141198f01: mov rax, qword ptr [rbp - 0x48]
    rax = v3021;

    // 0x141198f52: mov rax, qword ptr [rbp - 0x70]
    rax = v5125;

    // 0x141198fe0: mov r9, qword ptr [rbp - 0x48]
    r9 = v3021;

    // 0x14119902e: mov rsi, rax
    rsi = v7797;

    // 0x141199088: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2831;

    // 0x14119908f: mov rax, rdx
    rax = v7972;

    // 0x14119909d: mov rcx, rsi
    rcx = v7986;

    // 0x1411990a7: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t51;

    // 0x1411990af: add rcx, rax
    rcx = t52;

    // 0x1411990b2: add rcx, -0x80
    rcx = t53;

    // 0x1411990c0: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2844;

    // 0x1411990cd: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v8018;

    // 0x1411990d5: sub rdx, rcx
    rdx = t54;

    // 0x1411990e2: add rax, rdx
    rax = t55;

    // 0x1411990e5: add rcx, r8
    rcx = t56;

    // 0x1411990e8: imul rax, qword ptr [rbp - 0xc0]
    rax = v8059;

    // 0x1411990f0: add rax, rcx
    rax = t57;

    // 0x1411990f3: mov rdx, rax
    rdx = v8079;

    // 0x141199107: mov rax, qword ptr [rbp - 0x38]
    rax = v5186;

    // 0x14119911d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5188;

    // 0x141199124: mov rcx, r8
    rcx = v8150;

    // 0x141199154: mov rax, rsi
    rax = v7986;

    // 0x14119915f: sub rdi, rdx
    rdi = t58;

    // 0x141199162: add rdi, rax
    rdi = v8237;

    // 0x141199165: mov r15, rdi
    r15 = v8245;

    // 0x14119916d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3075;

    // 0x141199174: mov rbx, rax
    rbx = v8257;

    // 0x141199188: mov r11, r10
    r11 = v8282;

    // 0x141199196: add r11, r14
    r11 = v8295;

    // 0x1411991a0: mov rdx, r12
    rdx = v8307;

    // 0x1411991a7: add rdx, r11
    rdx = v8299;

    // 0x1411991c4: mov r13, rdx
    r13 = v8320;

    // 0x1411991ca: mov rsi, rdx
    rsi = v8320;

    // 0x1411991cd: add rdx, rcx
    rdx = v8344;

    // 0x1411991d0: add r13, r13
    r13 = v8348;

    // 0x1411991d3: mov r8, rdx
    r8 = v8357;

    // 0x1411991d6: sub rdx, r13
    rdx = v8357;

    // 0x141199224: mov rax, qword ptr [rbp - 0xb8]
    rax = v3075;

    // 0x14119923f: mov r12, rdi
    r12 = v8337;

    // 0x141199252: mov r9, qword ptr [rbp - 0x58]
    r9 = v5062;

    // 0x141199256: mov r15, qword ptr [rbp - 0x88]
    r15 = v5140;

    // 0x141199267: mov r9, qword ptr [rbp - 0x158]
    r9 = v5390;

    // 0x141199279: mov r9, rbx
    r9 = v8540;

    // 0x141199296: mov rax, qword ptr [rbp - 0x130]
    rax = v5882;

    // 0x14119929d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5943;

    // 0x1411992ae: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5633;

    // 0x1411992d8: mov rax, r12
    rax = v8684;

    // 0x1411992eb: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v8722;

    // 0x14119932c: add rax, rsi
    rax = v8779;

    // 0x141199336: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3021;

    // 0x14119934e: mov rsi, rdx
    rsi = v8810;

    // 0x141199351: mov rdi, rdx
    rdi = v8810;

    // 0x141199374: mov rsi, rdx
    rsi = v8894;

    // 0x14119937e: mov rsi, rdi
    rsi = v8841;

    // 0x1411993ae: or rax, rcx
    rax = v8967;

    // 0x1411993c0: add rcx, rax
    rcx = v8991;

    // 0x1411993c7: mov rax, qword ptr [rbp - 0xa0]
    rax = v5606;

    // 0x1411993d0: mov r9, qword ptr [rbp - 0x40]
    r9 = v5565;

    // 0x1411993ee: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6248;

    // 0x1411993fb: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v5578;

    // 0x141199437: mov r9, qword ptr [rbp - 0x118]
    r9 = v6854;

    // 0x14119943e: mov rbx, qword ptr [rbp - 0x108]
    rbx = v7473;

    // 0x141199478: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7452;

    // 0x14119949c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6175;

    // 0x1411994b4: mov rsi, rax
    rsi = v9368;

    // 0x1411994e1: mov rax, qword ptr [rbp - 0x78]
    rax = v9003;

    // 0x1411994fb: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v9060;

    // 0x141199519: mov r13, qword ptr [rbp - 0x40]
    r13 = v9190;

    // 0x14119952a: mov r13, qword ptr [rbp - 0x58]
    r13 = v9265;

    // 0x141199574: mov rax, qword ptr [rbp - 0x20]
    rax = v6351;

    // 0x141199578: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v6891;

    // 0x1411995b2: mov rax, rcx
    rax = v9504;

    // 0x1411995ba: mov r10, qword ptr [rbp - 0x100]
    r10 = v9520;

    // 0x1411995d6: mov rsi, rax
    rsi = v9794;

    // 0x1411995dc: mov rax, qword ptr [rbp - 0x218]
    rax = v5766;

    // 0x1411995e3: mov r8, qword ptr [rbp - 0x68]
    r8 = v6913;

    // 0x14119961a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7626;

    // 0x141199628: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7797;

    // 0x141199648: mov r8, qword ptr [rbp - 0x40]
    r8 = v9547;

    // 0x141199657: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9707;

    // 0x141199673: mov r10, qword ptr [rbp - 0x58]
    r10 = v9579;

    // 0x1411996cc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9611;

    // 0x1411996d9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9953;

    // 0x1411996ff: mov r15, qword ptr [rbp - 0x120]
    r15 = v9657;

    // 0x14119970f: mov rbx, rdi
    rbx = v10366;

    // 0x141199712: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9982;

    // 0x14119973c: mov r14, qword ptr [rbp - 0x30]
    r14 = v6510;

    // 0x141199740: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10003;

    // 0x1411997b0: mov rdx, qword ptr [rbp - 0x220]
    rdx = v6637;

    // 0x1411997b7: mov rsi, qword ptr [rbp - 0x210]
    rsi = v6697;

    // 0x1411997c9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9446;

    // 0x1411997ee: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6231;

    // 0x141199804: mov rcx, qword ptr [rbp - 0x200]
    rcx = v7164;

    // 0x14119980b: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v7222;

    // 0x141199825: mov r14, qword ptr [rbp - 0x48]
    r14 = v3021;

    // 0x14119983a: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8843;

    // 0x141199844: mov rdx, qword ptr [rbp - 0x208]
    rdx = v6995;

    // 0x14119985f: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v8914;

    // 0x14119987d: or rax, rcx
    rax = v10939;

    // 0x14119988f: add rcx, rax
    rcx = v10963;

    // 0x141199892: mov r10, rcx
    r10 = v10975;

    // 0x14119989f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3047;

    // 0x1411998a6: mov rsi, r15
    rsi = v10987;

    // 0x1411998a9: xor rsi, rdx
    rsi = t59;

    // 0x1411998ac: imul rsi, rdx
    rsi = t60;

    // 0x1411998b0: mov rcx, rsi
    rcx = v10998;

    // 0x1411998b3: shr rcx, 0x3c
    rcx = t61;

    // 0x1411998b7: mov rax, rsi
    rax = v10998;

    // 0x1411998ba: shr rax, 0x20
    rax = t62;

    // 0x1411998be: shr rax, cl
    rax = t63;

    // 0x1411998cb: mov r8, r15
    r8 = v10987;

    // 0x1411998ce: xor r8, rdi
    r8 = t64;

    // 0x1411998d1: imul r8, rdi
    r8 = t65;

    // 0x1411998d5: mov rcx, r8
    rcx = v11038;

    // 0x1411998d8: shr rcx, 0x3c
    rcx = t66;

    // 0x1411998dc: mov r9, r8
    r9 = v11038;

    // 0x1411998df: shr r9, 0x20
    r9 = t67;

    // 0x1411998e3: shr r9, cl
    r9 = t68;

    // 0x1411998e6: xor rax, rsi
    rax = t69;

    // 0x1411998e9: imul rax, rdx
    rax = t70;

    // 0x1411998ed: xor r9, r8
    r9 = t71;

    // 0x1411998f0: imul r9, rdi
    r9 = t72;

    // 0x1411998f4: xor r9, rax
    r9 = t73;

    // 0x141199901: add rdx, r9
    rdx = t74;

    // 0x14119990e: mov rdi, r15
    rdi = v10987;

    // 0x141199911: xor rdi, rsi
    rdi = t75;

    // 0x141199914: imul rdi, rsi
    rdi = t76;

    // 0x141199918: mov rcx, rdi
    rcx = v11117;

    // 0x14119991b: shr rcx, 0x3c
    rcx = t77;

    // 0x14119991f: mov r8, rdi
    r8 = v11117;

    // 0x141199922: shr r8, 0x20
    r8 = t78;

    // 0x141199926: shr r8, cl
    r8 = t79;

    // 0x141199929: xor r8, rdi
    r8 = t80;

    // 0x14119992c: imul r8, rsi
    r8 = t81;

    // 0x141199930: xor r8, rax
    r8 = t82;

    // 0x14119993d: xor rdi, r8
    rdi = t83;

    // 0x14119994a: mov r8, r15
    r8 = v10987;

    // 0x14119994d: mov r11, r15
    r11 = v10987;

    // 0x141199950: xor r8, rsi
    r8 = t84;

    // 0x141199953: imul r8, rsi
    r8 = t85;

    // 0x141199957: mov rcx, r8
    rcx = v11186;

    // 0x14119995a: shr rcx, 0x3c
    rcx = t86;

    // 0x14119995e: mov r9, r8
    r9 = v11186;

    // 0x141199961: shr r9, 0x20
    r9 = t87;

    // 0x141199965: shr r9, cl
    r9 = t88;

    // 0x141199968: xor r9, r8
    r9 = t89;

    // 0x14119996b: imul r9, rsi
    r9 = t90;

    // 0x14119996f: xor r9, rax
    r9 = t91;

    // 0x14119997c: xor rcx, r9
    rcx = t92;

    // 0x141199988: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2844;

    // 0x1411999a3: or rcx, rdi
    rcx = t93;

    // 0x1411999a6: sete sil
    rsi = t94;

    // 0x1411999b4: mov r8, r11
    r8 = v11177;

    // 0x1411999b7: xor r8, rdi
    r8 = t95;

    // 0x1411999ba: imul r8, rdi
    r8 = t96;

    // 0x1411999be: mov rcx, r8
    rcx = v11310;

    // 0x1411999c1: shr rcx, 0x3c
    rcx = t97;

    // 0x1411999c5: mov r9, r8
    r9 = v11310;

    // 0x1411999c8: shr r9, 0x20
    r9 = t98;

    // 0x1411999cc: shr r9, cl
    r9 = t99;

    // 0x1411999cf: xor r9, r8
    r9 = t100;

    // 0x1411999d2: imul r9, rdi
    r9 = t101;

    // 0x1411999d6: xor r9, rax
    r9 = t102;

    // 0x1411999e8: sete al
    rax = t103;

    // 0x1411999eb: and eax, esi
    rax = t104;

    // 0x1411999ed: imul rax, rdx
    rax = t105;

    // 0x1411999f4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2904;

    // 0x1411999fd: mov rdi, rdx
    rdi = v11392;

    // 0x141199a07: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4120;

    // 0x141199a0e: and r9d, ecx
    r9 = t106;

    // 0x141199a22: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3008;

    // 0x141199a29: xor rsi, rdx
    rsi = t107;

    // 0x141199a2c: imul rsi, rdx
    rsi = t108;

    // 0x141199a30: mov rcx, rsi
    rcx = v11444;

    // 0x141199a33: shr rcx, 0x3c
    rcx = t109;

    // 0x141199a37: mov r8, rsi
    r8 = v11444;

    // 0x141199a3a: shr r8, 0x20
    r8 = t110;

    // 0x141199a3e: shr r8, cl
    r8 = t111;

    // 0x141199a41: xor r8, rsi
    r8 = t112;

    // 0x141199a44: imul r8, rdx
    r8 = t113;

    // 0x141199a48: xor r8, qword ptr [rbp - 0x90]
    r8 = t114;

    // 0x141199a4f: mov rcx, r8
    rcx = v11484;

    // 0x141199a60: sub rsi, rax
    rsi = t115;

    // 0x141199a63: imul rsi, rdi
    rsi = v11506;

    // 0x141199a67: add rsi, rax
    rsi = t116;

    // 0x141199a6a: sub rcx, rsi
    rcx = t117;

    // 0x141199a77: add rax, rcx
    rax = t118;

    // 0x141199a84: mov r8, r14
    r8 = v10847;

    // 0x141199a8e: mov rcx, r8
    rcx = v11555;

    // 0x141199a95: mov rdx, r8
    rdx = v11555;

    // 0x141199a9f: imul rax, r9
    rax = t119;

    // 0x141199aa3: add rax, rsi
    rax = t120;

    // 0x141199ab7: mov r8, r14
    r8 = v10847;

    // 0x141199ac1: mov rcx, r8
    rcx = v11618;

    // 0x141199ac8: mov rdi, r8
    rdi = v11618;

    // 0x141199ae6: mov r8, r14
    r8 = v10847;

    // 0x141199af0: mov rcx, r8
    rcx = v11676;

    // 0x141199af7: mov r9, r8
    r9 = v11676;

    // 0x141199b32: mov rsi, r14
    rsi = v10847;

    // 0x141199b3c: mov rcx, rsi
    rcx = v11759;

    // 0x141199b43: mov r9, rsi
    r9 = v11759;

    // 0x141199b64: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2872;

    // 0x141199b71: mov rsi, rax
    rsi = v11588;

    // 0x141199b74: neg rsi
    rsi = t121;

    // 0x141199b81: sub rdx, rax
    rdx = t122;

    // 0x141199b88: imul rdx, r12
    rdx = v11838;

    // 0x141199b9a: mov r13, rcx
    r13 = v11863;

    // 0x141199ba7: mov r10, r14
    r10 = v10847;

    // 0x141199bb1: mov rcx, r10
    rcx = v11883;

    // 0x141199bb8: mov r9, r10
    r9 = v11883;

    // 0x141199bd6: mov r11, r14
    r11 = v10847;

    // 0x141199be0: mov rcx, r11
    rcx = v11941;

    // 0x141199be7: mov r8, r11
    r8 = v11941;

    // 0x141199c0f: mov r10, r14
    r10 = v10847;

    // 0x141199c19: mov rcx, r10
    rcx = v12002;

    // 0x141199c20: mov r11, r10
    r11 = v12002;

    // 0x141199c4b: mov r11, r14
    r11 = v10847;

    // 0x141199c55: mov rcx, r11
    rcx = v12069;

    // 0x141199c5c: mov rbx, r11
    rbx = v12069;

    // 0x141199c87: mov rbx, r14
    rbx = v10847;

    // 0x141199c91: mov rcx, rbx
    rcx = v12136;

    // 0x141199c94: mov r14, rbx
    r14 = v12136;

    // 0x141199cbc: mov r9, rsi
    r9 = v11828;

    // 0x141199cbf: sub r9, rdx
    r9 = t123;

    // 0x141199cc2: add rdi, r9
    rdi = t124;

    // 0x141199ccf: mov rcx, qword ptr [rbp - 0x230]
    rcx = v7870;

    // 0x141199cd6: mov r8, qword ptr [rbp - 0x228]
    r8 = v8100;

    // 0x141199cef: add rdx, rdi
    rdx = v11848;

    // 0x141199cf2: sub rsi, rdx
    rsi = t125;

    // 0x141199cff: add r10, rsi
    r10 = t126;

    // 0x141199d02: mov rcx, qword ptr [rbp - 8]
    rcx = v4277;

    // 0x141199d09: mov r8, r11
    r8 = v12278;

    // 0x141199d0c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5041;

    // 0x141199d1c: mov r11, qword ptr [rbp - 0x38]
    r11 = v5186;

    // 0x141199d27: mov rcx, r11
    rcx = v12307;

    // 0x141199d2e: mov r14, r11
    r14 = v12307;

    // 0x141199d4d: sub r9, rdi
    r9 = v12201;

    // 0x141199d58: sub r9, r10
    r9 = v12365;

    // 0x141199d5b: add r9, r14
    r9 = t127;

    // 0x141199d68: add rcx, r9
    rcx = t128;

    // 0x141199d6b: add rax, qword ptr [rbp - 0x1d8]
    rax = t129;

    // 0x141199d72: add rax, rdx
    rax = t130;

    // 0x141199d75: add rax, r10
    rax = v12422;

    // 0x141199d82: add rdx, rax
    rdx = t131;

    // 0x141199d8d: add rdx, rcx
    rdx = v12440;

    // 0x141199d94: mov rdx, r15
    rdx = v11257;

    // 0x141199d9f: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4194;

    // 0x141199dad: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2818;

    // 0x141199db4: mov rsi, r14
    rsi = v12514;

    // 0x141199db7: sub rsi, rax
    rsi = t132;

    // 0x141199dc2: mov rcx, r10
    rcx = v12528;

    // 0x141199dc5: or rcx, qword ptr [rbp - 0xe8]
    rcx = v2934;

    // 0x141199dcc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11415;

    // 0x141199dd3: or rcx, r11
    rcx = v12544;

    // 0x141199dd6: imul rcx, rsi
    rcx = t133;

    // 0x141199dda: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3047;

    // 0x141199de1: sub rdx, rax
    rdx = t134;

    // 0x141199de4: add rax, rcx
    rax = t135;

    // 0x141199de7: sub rdx, rcx
    rdx = t136;

    // 0x141199dea: sub rsi, rcx
    rsi = t137;

    // 0x141199df1: imul rdx, r12
    rdx = v12575;

    // 0x141199df5: add rax, rdx
    rax = t138;

    // 0x141199df8: sub rsi, rdx
    rsi = t139;

    // 0x141199dfb: mov rcx, rbx
    rcx = v12289;

    // 0x141199dfe: or rcx, r8
    rcx = v12285;

    // 0x141199e05: mov rdx, rcx
    rdx = v12624;

    // 0x141199e08: mov r8, r13
    r8 = v11870;

    // 0x141199e0b: or rdx, r13
    rdx = v11870;

    // 0x141199e19: add rsi, rax
    rsi = v12606;

    // 0x141199e2d: mov rdi, r14
    rdi = v12514;

    // 0x141199e30: mov rdx, r14
    rdx = v12514;

    // 0x141199e33: and rdx, rcx
    rdx = t140;

    // 0x141199e36: add rdx, rdx
    rdx = t141;

    // 0x141199e39: lea rax, [r14 + rcx]
    rax = t142;

    // 0x141199e3d: mov rsi, rax
    rsi = v12708;

    // 0x141199e40: sub rax, rdx
    rax = t143;

    // 0x141199e4d: and rsi, r9
    rsi = t144;

    // 0x141199e50: shr rdi, 0x27
    rdi = t145;

    // 0x141199e54: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v3140;

    // 0x141199e5b: shl edx, 0x17
    rdx = t146;

    // 0x141199e5e: mov ebx, edx
    rbx = t146;

    // 0x141199e60: and ebx, edi
    rbx = t147;

    // 0x141199e62: and rax, r9
    rax = t148;

    // 0x141199e6b: seta r9b
    r9 = t149;

    // 0x141199e6f: mov r14, qword ptr [rbp - 0x240]
    r14 = v7504;

    // 0x141199e85: add edx, edi
    rdx = t150;

    // 0x141199e87: sub edx, ebx
    rdx = t151;

    // 0x141199e89: mov edi, edx
    rdi = t151;

    // 0x141199e8b: and edi, 0x43327f
    rdi = t152;

    // 0x141199e94: lea ecx, [r9 + rdi*2]
    rcx = t153;

    // 0x141199e98: mov esi, edx
    rsi = t151;

    // 0x141199e9a: adc esi, 0
    rsi = t154;

    // 0x141199e9d: sub esi, ecx
    rsi = t155;

    // 0x141199e9f: add esi, 0x43327f
    rsi = t156;

    // 0x141199ea5: shl rsi, 0x27
    rsi = t157;

    // 0x141199ea9: or rsi, rax
    rsi = t158;

    // 0x141199eac: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2934;

    // 0x141199eb3: or r9, r12
    r9 = v11846;

    // 0x141199eb6: or r10, r9
    r10 = v12877;

    // 0x141199eb9: or r10, r8
    r10 = v12884;

    // 0x141199ebc: mov r14, r8
    r14 = v12644;

    // 0x141199ebf: or r10, r11
    r10 = t159;

    // 0x141199ec2: mov r12, qword ptr [rbp - 0x48]
    r12 = v12624;

    // 0x141199ec6: or r10, r12
    r10 = v12900;

    // 0x141199ec9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3008;

    // 0x141199ed0: mov rax, r8
    rax = v12916;

    // 0x141199eda: sub rax, rsi
    rax = t160;

    // 0x141199edd: imul rax, r10
    rax = t161;

    // 0x141199ee1: add rax, rsi
    rax = t162;

    // 0x141199eeb: mov rax, qword ptr [rbp - 0x170]
    rax = v3034;

    // 0x141199ef2: sub rax, r8
    rax = t163;

    // 0x141199ef5: imul rax, r10
    rax = t164;

    // 0x141199efd: add rax, r8
    rax = t165;

    // 0x141199f07: mov rax, r8
    rax = v12916;

    // 0x141199f0a: shr rax, 0x27
    rax = t166;

    // 0x141199f13: lea rsi, [r8 + rcx]
    rsi = t167;

    // 0x141199f21: and rsi, r11
    rsi = t168;

    // 0x141199f27: adc eax, 0
    rax = t169;

    // 0x141199f2a: shl rax, 0x27
    rax = t170;

    // 0x141199f2e: or rax, rsi
    rax = t171;

    // 0x141199f31: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3047;

    // 0x141199f38: sub rcx, rax
    rcx = t172;

    // 0x141199f3b: imul rcx, r10
    rcx = t173;

    // 0x141199f3f: add rcx, rax
    rcx = t174;

    // 0x141199f53: mov rsi, r8
    rsi = v12916;

    // 0x141199f56: xor rsi, rax
    rsi = t175;

    // 0x141199f59: imul rsi, rax
    rsi = t176;

    // 0x141199f5d: mov rcx, rsi
    rcx = v13103;

    // 0x141199f60: shr rcx, 0x3c
    rcx = t177;

    // 0x141199f64: mov rdi, rsi
    rdi = v13103;

    // 0x141199f67: shr rdi, 0x20
    rdi = t178;

    // 0x141199f6b: shr rdi, cl
    rdi = t179;

    // 0x141199f6e: xor rdi, rsi
    rdi = t180;

    // 0x141199f71: imul rdi, rax
    rdi = t181;

    // 0x141199f7f: mov rsi, r8
    rsi = v12916;

    // 0x141199f82: xor rsi, rax
    rsi = t182;

    // 0x141199f85: imul rsi, rax
    rsi = t183;

    // 0x141199f89: mov rcx, rsi
    rcx = v13154;

    // 0x141199f8c: shr rcx, 0x3c
    rcx = t184;

    // 0x141199f90: mov r13, rsi
    r13 = v13154;

    // 0x141199f93: shr r13, 0x20
    r13 = t185;

    // 0x141199f97: shr r13, cl
    r13 = t186;

    // 0x141199f9a: xor r13, rsi
    r13 = t187;

    // 0x141199f9d: imul r13, rax
    r13 = t188;

    // 0x141199fa1: xor r13, rdi
    r13 = t189;

    // 0x141199fae: xor rax, r13
    rax = t190;

    // 0x141199fbb: add rcx, rax
    rcx = t191;

    // 0x141199fbe: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v2831;

    // 0x141199fc5: mov r8, rbx
    r8 = v13220;

    // 0x141199fcb: mov rsi, rcx
    rsi = v13212;

    // 0x141199fce: and rsi, r11
    rsi = t192;

    // 0x141199fd1: lea rdi, [rcx + rbx]
    rdi = t193;

    // 0x141199fd5: and rdi, r11
    rdi = t194;

    // 0x141199fd8: mov rax, rbx
    rax = v13220;

    // 0x141199fdf: shr rcx, 0x27
    rcx = t195;

    // 0x141199fe6: adc ecx, eax
    rcx = t196;

    // 0x141199fe8: shl rcx, 0x27
    rcx = t197;

    // 0x141199fec: or rcx, rdi
    rcx = t198;

    // 0x141199fef: mov rsi, qword ptr [rbp - 0x258]
    rsi = v4102;

    // 0x141199ff6: or rsi, qword ptr [rbp - 0x260]
    rsi = t199;

    // 0x141199ffd: mov rdi, qword ptr [rbp - 0x268]
    rdi = v3853;

    // 0x14119a004: or rdi, rsi
    rdi = t200;

    // 0x14119a007: or rdi, r9
    rdi = t201;

    // 0x14119a014: imul rsi, rcx
    rsi = t202;

    // 0x14119a022: imul r9, rcx
    r9 = t203;

    // 0x14119a026: mov r10, r14
    r10 = v12898;

    // 0x14119a030: or rdi, r14
    rdi = v13314;

    // 0x14119a033: or rdi, r12
    rdi = v13346;

    // 0x14119a036: add r9, rbx
    r9 = t204;

    // 0x14119a039: imul r9, rdi
    r9 = t205;

    // 0x14119a03d: add r9, rsi
    r9 = t206;

    // 0x14119a047: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v4194;

    // 0x14119a04e: mov rcx, r11
    rcx = v13391;

    // 0x14119a062: mov r15, r11
    r15 = v13391;

    // 0x14119a07f: mov rcx, r15
    rcx = v13415;

    // 0x14119a085: mov r15, r14
    r15 = v13417;

    // 0x14119a08e: mov rdi, qword ptr [rbp - 0x160]
    rdi = v8079;

    // 0x14119a095: mov r9, qword ptr [rbp - 0x238]
    r9 = v8406;

    // 0x14119a09c: mov r14, qword ptr [rbp - 0x150]
    r14 = v8791;

    // 0x14119a0b1: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3062;

    // 0x14119a0b8: sub rcx, r11
    rcx = t207;

    // 0x14119a0bb: imul rcx, qword ptr [rbp - 8]
    rcx = t208;

    // 0x14119a0c0: add rcx, r11
    rcx = t209;

    // 0x14119a0d4: xor rcx, r13
    rcx = t210;

    // 0x14119a0e1: add rsi, rcx
    rsi = t211;

    // 0x14119a0e4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3075;

    // 0x14119a0eb: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3526;

    // 0x14119a0f2: sub r9, rdi
    r9 = v13571;

    // 0x14119a0f5: mov r11, qword ptr [rbp - 0x98]
    r11 = v11392;

    // 0x14119a0fc: imul r9, r11
    r9 = v13573;

    // 0x14119a100: add rdi, r9
    rdi = v13583;

    // 0x14119a103: mov rcx, rbx
    rcx = v13220;

    // 0x14119a106: add rcx, rsi
    rcx = t212;

    // 0x14119a109: and rcx, r15
    rcx = t213;

    // 0x14119a10c: shr rsi, 0x27
    rsi = t214;

    // 0x14119a113: adc esi, eax
    rsi = t215;

    // 0x14119a115: shl rsi, 0x27
    rsi = t216;

    // 0x14119a119: or rsi, rcx
    rsi = t217;

    // 0x14119a126: imul rax, rsi
    rax = t218;

    // 0x14119a12a: sub rax, rdi
    rax = t219;

    // 0x14119a12d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11415;

    // 0x14119a134: imul rax, rsi
    rax = t220;

    // 0x14119a138: mov r13, qword ptr [rbp - 0x38]
    r13 = v5186;

    // 0x14119a13f: lea rcx, [rdi + rax]
    rcx = t221;

    // 0x14119a143: mov rdi, r9
    rdi = v13583;

    // 0x14119a146: add rdi, rax
    rdi = t222;

    // 0x14119a149: sub r13, rax
    r13 = t223;

    // 0x14119a14c: mov rax, qword ptr [rbp - 0x158]
    rax = v8684;

    // 0x14119a153: sub rax, rcx
    rax = t224;

    // 0x14119a156: mov r8, qword ptr [rbp - 0x20]
    r8 = v11846;

    // 0x14119a15a: imul rax, r8
    rax = v13702;

    // 0x14119a15e: add rcx, rax
    rcx = t225;

    // 0x14119a161: add rdi, rax
    rdi = t226;

    // 0x14119a164: sub r13, rax
    r13 = t227;

    // 0x14119a167: neg rdi
    rdi = t228;

    // 0x14119a16e: add rcx, rdi
    rcx = v13716;

    // 0x14119a171: sub r13, rdi
    r13 = v13732;

    // 0x14119a178: add r13, rcx
    r13 = v13752;

    // 0x14119a17b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2818;

    // 0x14119a182: and rcx, r15
    rcx = t229;

    // 0x14119a185: shl rdx, 0x27
    rdx = t230;

    // 0x14119a189: mov rax, qword ptr [rbp - 0x278]
    rax = v3153;

    // 0x14119a190: sub rcx, rax
    rcx = t231;

    // 0x14119a193: add rcx, rdx
    rcx = t232;

    // 0x14119a196: imul rcx, r11
    rcx = v13806;

    // 0x14119a19a: mov rdx, qword ptr [rbp - 0x280]
    rdx = v3088;

    // 0x14119a1a1: sub rdx, rax
    rdx = t233;

    // 0x14119a1a4: add rax, rcx
    rax = t234;

    // 0x14119a1a7: sub rdx, rcx
    rdx = t235;

    // 0x14119a1aa: mov r11, r8
    r11 = v13710;

    // 0x14119a1ad: or r11, rsi
    r11 = t236;

    // 0x14119a1b0: or r11, qword ptr [rbp - 0x88]
    r11 = v13846;

    // 0x14119a1b7: imul r11, rdx
    r11 = t237;

    // 0x14119a1bb: add r11, rax
    r11 = t238;

    // 0x14119a1be: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v5578;

    // 0x14119a1dc: mov rsi, qword ptr [rbp - 0x250]
    rsi = v5625;

    // 0x14119a205: mov r15, r8
    r15 = v13964;

    // 0x14119a208: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5606;

    // 0x14119a224: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5586;

    // 0x14119a233: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10727;

    // 0x14119a237: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10829;

    // 0x14119a2b5: mov r15, qword ptr [rbp - 0x78]
    r15 = v9476;

    // 0x14119a2e1: mov r14, qword ptr [rbp - 0x68]
    r14 = v11242;

    // 0x14119a31c: mov r12, qword ptr [rbp - 0x270]
    r12 = v2673;

    // 0x14119a323: mov r14, qword ptr [rbp - 0x40]
    r14 = v12463;

    // 0x14119a32b: mov rax, qword ptr [rbp - 0xe0]
    rax = v12668;

    // 0x14119a337: mov rax, qword ptr [rbp - 0xe8]
    rax = v12943;

    // 0x14119a343: mov rax, qword ptr [rbp - 0x170]
    rax = v12987;

    // 0x14119a34f: mov rax, qword ptr [rbp - 0xd8]
    rax = v13073;

    // 0x14119a35e: mov rax, qword ptr [rbp - 0xc8]
    rax = v13372;

    // 0x14119a36d: mov rax, qword ptr [rbp - 0x178]
    rax = v13531;

    // 0x14119a38c: seta al
    rax = t239;

    // 0x14119a3b6: or r9, rax
    r9 = v14521;

    // 0x14119a3cb: mov rsi, qword ptr [rbp - 0x290]
    rsi = v3101;

    // 0x14119a3d2: sub rcx, rsi
    rcx = v14548;

    // 0x14119a3d5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12285;

    // 0x14119a3e5: sub rsi, rcx
    rsi = v14570;

    // 0x14119a3e8: mov r8, qword ptr [rbp - 0x10]
    r8 = v12289;

    // 0x14119a3f0: add rsi, rdx
    rsi = v14568;

    // 0x14119a3fb: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3114;

    // 0x14119a402: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12868;

    // 0x14119a409: sub rax, rcx
    rax = t240;

    // 0x14119a40c: mov rsi, qword ptr [rbp - 8]
    rsi = v12909;

    // 0x14119a410: imul rax, rsi
    rax = t241;

    // 0x14119a414: add rax, rcx
    rax = t242;

    // 0x14119a430: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3127;

    // 0x14119a437: sub rdx, rax
    rdx = t243;

    // 0x14119a444: add rcx, rdx
    rcx = t244;

    // 0x14119a454: imul rcx, rsi
    rcx = t245;

    // 0x14119a458: add rdx, rcx
    rdx = t246;

    // 0x14119a463: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3140;

    // 0x14119a46a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5186;

    // 0x14119a46e: sub rax, rcx
    rax = t247;

    // 0x14119a471: imul rax, rsi
    rax = t248;

    // 0x14119a475: add rax, rcx
    rax = t249;

    // 0x14119a48a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11484;

    // 0x14119a48e: sub rax, rcx
    rax = t250;

    // 0x14119a495: add rax, rcx
    rax = v14743;

    // 0x14119a498: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12347;

    // 0x14119a49f: sub rdx, rax
    rdx = t251;

    // 0x14119a4ac: add rcx, rdx
    rcx = t252;

    // 0x14119a4b3: add rax, qword ptr [rbp - 0x1d8]
    rax = t253;

    // 0x14119a4c4: add rdx, rax
    rdx = t254;

    // 0x14119a4c7: add rdx, rcx
    rdx = v14799;

    // 0x14119a4dc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11392;

    // 0x14119a4e3: imul rax, rcx
    rax = v14826;

    // 0x14119a4f8: imul rdi, rcx
    rdi = v14836;

    // 0x14119a50a: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t255;

    // 0x14119a512: mov r8, qword ptr [rbp - 0x148]
    r8 = v12898;

    // 0x14119a519: or r8, qword ptr [rbp - 0x20]
    r8 = v11846;

    // 0x14119a51d: sub rdi, rdx
    rdi = t256;

    // 0x14119a52a: add rsi, rdi
    rsi = t257;

    // 0x14119a52d: imul rsi, r8
    rsi = v14875;

    // 0x14119a531: sub rdi, rsi
    rdi = t258;

    // 0x14119a534: add rdi, rcx
    rdi = t259;

    // 0x14119a543: add rax, rdx
    rax = t260;

    // 0x14119a546: add rax, rsi
    rax = t261;

    // 0x14119a549: add rax, rdi
    rax = v14923;

    // 0x14119a556: add rcx, r14
    rcx = t262;

    // 0x14119a559: add rcx, rax
    rcx = t263;

    // 0x14119a563: pop rbp
    rbp = v2057;

    // 0x1403f0405: mov rsp, r12
    rsp = v14355;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14370;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14383;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14396;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14409;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14435;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13772;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13864;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14588;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14625;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14687;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14722;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f0415: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x140438b65: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14126fe40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14126fe4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14126fe63: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6f;
    *(uint8_t*)0x7fff001fefe6 = 0x5b;
    *(uint8_t*)0x7fff001fefe5 = 0x8a;
    *(uint8_t*)0x7fff001fefe4 = 0x89;
    *(uint8_t*)0x7fff001fefe3 = 0xbf;
    *(uint8_t*)0x7fff001fefe2 = 0xb2;
    *(uint8_t*)0x7fff001fefe1 = 0x9a;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1411980f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141198106: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x7f;
    *(uint8_t*)0x7fff001fec5e = 0x20;
    *(uint8_t*)0x7fff001fec5d = 0x5;
    *(uint8_t*)0x7fff001fec5c = 0x46;
    *(uint8_t*)0x7fff001fec5b = 0x43;
    *(uint8_t*)0x7fff001fec5a = 0xd2;
    *(uint8_t*)0x7fff001fec59 = 0xe0;
    *(uint64_t*)0x7fff001fec58 = v2805;

    // 0x141198112: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t348;
    *(uint8_t*)0x7fff001fed3e = t349;
    *(uint8_t*)0x7fff001fed3d = t350;
    *(uint8_t*)0x7fff001fed3c = t351;
    *(uint8_t*)0x7fff001fed3b = t352;
    *(uint8_t*)0x7fff001fed3a = t353;
    *(uint8_t*)0x7fff001fed39 = t354;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x141198121: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xf0;
    *(uint64_t*)0x7fff001fec78 = v2831;

    // 0x141198149: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1bead08595468406;

    // 0x141198153: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2872;

    // 0x141198166: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3ba3a60520e85ef4;

    // 0x14119816d: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2904;

    // 0x141198180: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3ba3a60520e85ef3;

    // 0x14119818a: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2934;

    // 0x1411981c0: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t355;
    *(uint8_t*)0x7fff001fed6e = t356;
    *(uint8_t*)0x7fff001fed6d = t357;
    *(uint8_t*)0x7fff001fed6c = t358;
    *(uint8_t*)0x7fff001fed6b = t359;
    *(uint8_t*)0x7fff001fed6a = t360;
    *(uint8_t*)0x7fff001fed69 = t361;
    *(uint64_t*)0x7fff001fed68 = v3008;

    // 0x1411981cc: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3021;

    // 0x1411981d5: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t362;
    *(uint8_t*)0x7fff001fecc6 = t363;
    *(uint8_t*)0x7fff001fecc5 = t364;
    *(uint8_t*)0x7fff001fecc4 = t365;
    *(uint8_t*)0x7fff001fecc3 = t366;
    *(uint8_t*)0x7fff001fecc2 = t367;
    *(uint8_t*)0x7fff001fecc1 = t368;
    *(uint64_t*)0x7fff001fecc0 = v3034;

    // 0x1411981e4: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t369;
    *(uint8_t*)0x7fff001fed5e = t370;
    *(uint8_t*)0x7fff001fed5d = t371;
    *(uint8_t*)0x7fff001fed5c = t372;
    *(uint8_t*)0x7fff001fed5b = t373;
    *(uint8_t*)0x7fff001fed5a = t374;
    *(uint8_t*)0x7fff001fed59 = t375;
    *(uint64_t*)0x7fff001fed58 = v3047;

    // 0x1411981fb: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t376;
    *(uint8_t*)0x7fff001fecbe = t377;
    *(uint8_t*)0x7fff001fecbd = t378;
    *(uint8_t*)0x7fff001fecbc = t379;
    *(uint8_t*)0x7fff001fecbb = t380;
    *(uint8_t*)0x7fff001fecba = t381;
    *(uint8_t*)0x7fff001fecb9 = t382;
    *(uint64_t*)0x7fff001fecb8 = v3062;

    // 0x14119820a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3075;

    // 0x141198219: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = t383;
    *(uint8_t*)0x7fff001febb6 = t384;
    *(uint8_t*)0x7fff001febb5 = t385;
    *(uint8_t*)0x7fff001febb4 = t386;
    *(uint8_t*)0x7fff001febb3 = t387;
    *(uint8_t*)0x7fff001febb2 = t388;
    *(uint8_t*)0x7fff001febb1 = t389;
    *(uint64_t*)0x7fff001febb0 = v3088;

    // 0x141198228: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3101;

    // 0x141198237: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t390;
    *(uint8_t*)0x7fff001fec6e = t391;
    *(uint8_t*)0x7fff001fec6d = t392;
    *(uint8_t*)0x7fff001fec6c = t393;
    *(uint8_t*)0x7fff001fec6b = t394;
    *(uint8_t*)0x7fff001fec6a = t395;
    *(uint8_t*)0x7fff001fec69 = t396;
    *(uint64_t*)0x7fff001fec68 = v3114;

    // 0x141198246: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = t397;
    *(uint8_t*)0x7fff001febae = t398;
    *(uint8_t*)0x7fff001febad = t399;
    *(uint8_t*)0x7fff001febac = t400;
    *(uint8_t*)0x7fff001febab = t401;
    *(uint8_t*)0x7fff001febaa = t402;
    *(uint8_t*)0x7fff001feba9 = t403;
    *(uint64_t*)0x7fff001feba8 = v3127;

    // 0x141198255: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t404;
    *(uint8_t*)0x7fff001fec66 = t405;
    *(uint8_t*)0x7fff001fec65 = t406;
    *(uint8_t*)0x7fff001fec64 = t407;
    *(uint8_t*)0x7fff001fec63 = t408;
    *(uint8_t*)0x7fff001fec62 = t409;
    *(uint8_t*)0x7fff001fec61 = t410;
    *(uint64_t*)0x7fff001fec60 = v3140;

    // 0x141198264: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0xc9;
    *(uint8_t*)0x7fff001febbe = 0x37;
    *(uint8_t*)0x7fff001febbd = 0x22;
    *(uint8_t*)0x7fff001febbc = 0x8d;
    *(uint8_t*)0x7fff001febbb = 0x68;
    *(uint8_t*)0x7fff001febba = 0xba;
    *(uint8_t*)0x7fff001febb9 = 0x30;
    *(uint64_t*)0x7fff001febb8 = v3153;

    // 0x141198275: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v3088;

    // 0x1411982ad: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v3034;

    // 0x1411982e5: mov qword ptr [rsi + rdx], r14
    *(uint64_t*)0x7fff001fee18 = v3021;

    // 0x14119831d: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t373;
    *(uint8_t*)0x7fff001fee1a = t374;
    *(uint8_t*)0x7fff001fee19 = t375;
    *(uint64_t*)0x7fff001fee18 = v3047;

    // 0x141198355: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001fee1f = t397;
    *(uint8_t*)0x7fff001fee1e = t398;
    *(uint8_t*)0x7fff001fee1d = t399;
    *(uint8_t*)0x7fff001fee1c = t400;
    *(uint8_t*)0x7fff001fee1b = t401;
    *(uint8_t*)0x7fff001fee1a = t402;
    *(uint8_t*)0x7fff001fee19 = t403;
    *(uint64_t*)0x7fff001fee18 = v3127;

    // 0x1411983a3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3497;

    // 0x1411983b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xc3;
    *(uint8_t*)0x7fff001fed46 = 0x70;
    *(uint8_t*)0x7fff001fed45 = 0x43;
    *(uint8_t*)0x7fff001fed44 = 0x76;
    *(uint8_t*)0x7fff001fed43 = 0x9;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0x47;
    *(uint64_t*)0x7fff001fed40 = v3526;

    // 0x1411983d8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3556;

    // 0x1411983e9: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x6f;
    *(uint8_t*)0x7fff001fed66 = 0x5b;
    *(uint8_t*)0x7fff001fed65 = 0x8a;
    *(uint8_t*)0x7fff001fed64 = 0x89;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0xb2;
    *(uint8_t*)0x7fff001fed61 = 0x9a;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x14119840e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2981;

    // 0x141198441: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3060;

    // 0x141198481: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t411;
    *(uint8_t*)0x7fff001feda6 = t412;
    *(uint8_t*)0x7fff001feda5 = t413;
    *(uint8_t*)0x7fff001feda4 = t414;
    *(uint8_t*)0x7fff001feda3 = t415;
    *(uint8_t*)0x7fff001feda2 = t416;
    *(uint8_t*)0x7fff001feda1 = t417;
    *(uint64_t*)0x7fff001feda0 = v3769;

    // 0x141198490: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3786;

    // 0x1411984ca: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3853;

    // 0x1411984db: mov qword ptr [rbp - 0x270], r12
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xee;
    *(uint64_t*)0x7fff001febc0 = v2673;

    // 0x141198511: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fee1f = t418;
    *(uint8_t*)0x7fff001fee1e = t419;
    *(uint8_t*)0x7fff001fee1d = t420;
    *(uint8_t*)0x7fff001fee1c = t421;
    *(uint8_t*)0x7fff001fee1b = t422;
    *(uint8_t*)0x7fff001fee1a = t423;
    *(uint8_t*)0x7fff001fee19 = t424;
    *(uint64_t*)0x7fff001fee18 = v3921;

    // 0x141198524: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fee18 = v3938;

    // 0x14119854c: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3987;

    // 0x141198588: mov qword ptr [rcx + r8], rax
    *(uint64_t*)0x7fff001fee18 = v3934;

    // 0x1411985a2: cmp r14, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x1411985a8: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4102;

    // 0x1411985b9: and r8d, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1411985c4: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t427;
    *(uint8_t*)0x7fff001fed8e = t428;
    *(uint8_t*)0x7fff001fed8d = t429;
    *(uint8_t*)0x7fff001fed8c = t430;
    *(uint8_t*)0x7fff001fed8b = t431;
    *(uint8_t*)0x7fff001fed8a = t432;
    *(uint8_t*)0x7fff001fed89 = t433;
    *(uint64_t*)0x7fff001fed88 = v4120;

    // 0x1411985f7: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xc3;
    *(uint8_t*)0x7fff001fec76 = 0x70;
    *(uint8_t*)0x7fff001fec75 = 0x43;
    *(uint8_t*)0x7fff001fec74 = 0x76;
    *(uint8_t*)0x7fff001fec73 = 0x9;
    *(uint8_t*)0x7fff001fec72 = 0xee;
    *(uint8_t*)0x7fff001fec71 = 0x47;
    *(uint64_t*)0x7fff001fec70 = v4194;

    // 0x14119863d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe83f3285ef153770;

    // 0x14119872d: mov qword ptr [rbp - 0x248], r11
    *(uint8_t*)0x7fff001febef = 0x7b;
    *(uint8_t*)0x7fff001febee = 0x9d;
    *(uint8_t*)0x7fff001febed = 0x46;
    *(uint8_t*)0x7fff001febec = 0xe9;
    *(uint8_t*)0x7fff001febeb = 0x17;
    *(uint8_t*)0x7fff001febea = 0x7a;
    *(uint8_t*)0x7fff001febe9 = 0x6e;
    *(uint64_t*)0x7fff001febe8 = v4491;

    // 0x141198783: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1c6cc1efaae5f450;

    // 0x1411987ae: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4701;

    // 0x1411988fb: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5062;

    // 0x141198916: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5095;

    // 0x14119891e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5110;

    // 0x141198926: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5125;

    // 0x14119892e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5140;

    // 0x141198964: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x14119896c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5188;

    // 0x141198986: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc3;
    *(uint8_t*)0x7fff001fedfe = 0x70;
    *(uint8_t*)0x7fff001fedfd = 0x43;
    *(uint8_t*)0x7fff001fedfc = 0x76;
    *(uint8_t*)0x7fff001fedfb = 0x9;
    *(uint8_t*)0x7fff001fedfa = 0xee;
    *(uint8_t*)0x7fff001fedf9 = 0x47;
    *(uint64_t*)0x7fff001fedf8 = v5186;

    // 0x14119898e: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141198993: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5284;

    // 0x1411989c6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5041;

    // 0x1411989d1: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v4277;

    // 0x1411989d5: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5390;

    // 0x1411989e8: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0xb800a78;

    // 0x1411989fa: cmp eax, 0xc
    *(bytes<0>*)<sym> = 0x9ee47fe;

    // 0x141198a0e: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x7043760;

    // 0x141198a44: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5565;

    // 0x141198a58: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v5586;

    // 0x141198a66: mov dword ptr [rbp - 0x1a8], r8d
    *(uint8_t*)0x7fff001fec8b = 0x13;
    *(uint8_t*)0x7fff001fec8a = 0xdc;
    *(uint8_t*)0x7fff001fec89 = 0x8f;
    *(uint8_t*)0x7fff001fec88 = 0xfc;
    *(uint32_t*)0x7fff001fec88 = 0x13dc8ffc;

    // 0x141198a7a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5633;

    // 0x141198aac: mov qword ptr [rbp - 0x250], r15
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v5625;

    // 0x141198ab8: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x9;
    *(uint8_t*)0x7fff001fec82 = 0xee;
    *(uint8_t*)0x7fff001fec81 = 0x47;
    *(uint64_t*)0x7fff001fec80 = v5578;

    // 0x141198ace: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5606;

    // 0x141198ada: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v5766;

    // 0x141198ae8: mov dword ptr [rbp - 0x1a4], r13d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x1;
    *(uint8_t*)0x7fff001fec8c = 0x3d;
    *(uint32_t*)0x7fff001fec8c = 0x13d;

    // 0x141198afd: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xc8ffc;

    // 0x141198b05: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffe47fe;

    // 0x141198b22: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5882;

    // 0x141198b2b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141198b31: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141198b40: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5943;

    // 0x141198b56: cmp eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x10;

    // 0x141198b6b: cmp esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141198bf8: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6175;

    // 0x141198c09: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v6231;

    // 0x141198c60: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6248;

    // 0x141198c6b: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6351;

    // 0x141198c6f: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xfffc46ff;

    // 0x141198cb1: cmp dword ptr [rbp - 0x30], esi
    *(bytes<0>*)<sym> = 0xff048000;

    // 0x141198cb7: cmp eax, esi
    *(bytes<0>*)<sym> = 0x87ac000;

    // 0x141198cc5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6510;

    // 0x141198cd1: mov dword ptr [rbp - 0x1a0], ebx
    *(uint8_t*)0x7fff001fec93 = 0xde;
    *(uint8_t*)0x7fff001fec92 = 0x16;
    *(uint8_t*)0x7fff001fec91 = 0x17;
    *(uint8_t*)0x7fff001fec90 = 0x47;
    *(uint32_t*)0x7fff001fec90 = 0xde161747;

    // 0x141198cdd: mov dword ptr [rbp - 0x19c], ecx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x1;
    *(uint8_t*)0x7fff001fec94 = 0x3d;
    *(uint32_t*)0x7fff001fec94 = 0x13d;

    // 0x141198ced: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x88dfc;

    // 0x141198d13: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x8;
    *(uint8_t*)0x7fff001fec11 = 0x4b;
    *(uint64_t*)0x7fff001fec10 = v6637;

    // 0x141198d1a: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x40000;

    // 0x141198d26: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x20101;

    // 0x141198d35: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x8f;
    *(uint8_t*)0x7fff001fec22 = 0x50;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6697;

    // 0x141198d4d: cmp eax, 0x14
    *(bytes<0>*)<sym> = 0x9ee47fe;

    // 0x141198d65: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7043760;

    // 0x141198dd1: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6891;

    // 0x141198de1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6913;

    // 0x141198de8: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v6854;

    // 0x141198df2: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x1;
    *(uint8_t*)0x7fff001fec98 = 0x3d;
    *(uint32_t*)0x7fff001fec98 = 0x13d;

    // 0x141198dfe: mov dword ptr [rbp - 0x120], ebx
    *(uint32_t*)0x7fff001fed10 = 0x13d;

    // 0x141198e15: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6995;

    // 0x141198e26: mov dword ptr [rbp - 0x190], edx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0xe;
    *(uint8_t*)0x7fff001feca1 = 0x47;
    *(uint8_t*)0x7fff001feca0 = 0xfe;
    *(uint32_t*)0x7fff001feca0 = 0xe47fe;

    // 0x141198e33: mov dword ptr [rbp - 0x194], edx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0xe;
    *(uint8_t*)0x7fff001fec9d = 0x47;
    *(uint8_t*)0x7fff001fec9c = 0xfe;
    *(uint32_t*)0x7fff001fec9c = 0xe47fe;

    // 0x141198e5a: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffe47fe;

    // 0x141198e6e: cmp eax, edx
    *(bytes<0>*)<sym> = 0xc8ffc;

    // 0x141198e81: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0xe;
    *(uint8_t*)0x7fff001fec31 = 0xc5;
    *(uint64_t*)0x7fff001fec30 = v7164;

    // 0x141198e88: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141198e8e: cmp edi, edx
    *(bytes<0>*)<sym> = 0xec539;

    // 0x141198e9c: mov qword ptr [rbp - 0x1f8], r11
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7222;

    // 0x141198eb0: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x9ee47fe;

    // 0x141198ec4: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7043760;

    // 0x141198f3c: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0xb0100;

    // 0x141198f4b: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7452;

    // 0x141198f6f: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7504;

    // 0x141198f8f: mov dword ptr [rbp - 0x188], ebx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0xb;
    *(uint8_t*)0x7fff001feca9 = 0x1;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0xb0100;

    // 0x141198fb7: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7473;

    // 0x141198fc2: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v7626;

    // 0x141198fc6: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xfffe47fe;

    // 0x14119900b: cmp dword ptr [rbp - 0x160], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141199016: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x5400000;

    // 0x141199031: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7797;

    // 0x14119903f: mov dword ptr [rbp - 0x18c], r9d
    *(uint8_t*)0x7fff001feca7 = 0x7f;
    *(uint8_t*)0x7fff001feca6 = 0xfa;
    *(uint8_t*)0x7fff001feca5 = 0xc0;
    *(uint8_t*)0x7fff001feca4 = 0xa9;
    *(uint32_t*)0x7fff001feca4 = 0x7ffac0a9;

    // 0x14119904c: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x1;
    *(uint8_t*)0x7fff001fecac = 0x3d;
    *(uint32_t*)0x7fff001fecac = 0x13d;

    // 0x14119905c: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x2;
    *(uint8_t*)0x7fff001fec01 = 0x87;
    *(uint64_t*)0x7fff001fec00 = v7870;

    // 0x141199065: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfff57f74;

    // 0x14119906e: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x40200;

    // 0x14119907c: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x7c147;

    // 0x1411990f6: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t434;
    *(uint8_t*)0x7fff001fecd6 = t435;
    *(uint8_t*)0x7fff001fecd5 = t436;
    *(uint8_t*)0x7fff001fecd4 = t437;
    *(uint8_t*)0x7fff001fecd3 = t438;
    *(uint8_t*)0x7fff001fecd2 = t439;
    *(uint8_t*)0x7fff001fecd1 = t440;
    *(uint64_t*)0x7fff001fecd0 = v8079;

    // 0x141199100: mov qword ptr [rbp - 0x228], rbx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0xfc;
    *(uint8_t*)0x7fff001fec0a = 0xa0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8100;

    // 0x141199117: cmp edi, 0x1c
    *(bytes<0>*)<sym> = 0x9ee47fe;

    // 0x14119912e: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x7043760;

    // 0x1411991f1: mov qword ptr [rbp - 0x238], r15
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8406;

    // 0x141199208: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141199248: cmp r14, r11
    *(bytes<0>*)<sym> = v8295;

    // 0x14119925d: mov qword ptr [r15 + rbx], r9
    *(uint8_t*)0x7fff001fee1f = 0x9f;
    *(uint8_t*)0x7fff001fee1e = 0xe3;
    *(uint8_t*)0x7fff001fee1d = 0xfa;
    *(uint8_t*)0x7fff001fee1c = 0xa;
    *(uint64_t*)0x7fff001fee18 = v8542;

    // 0x141199261: cmp rdi, r11
    *(bytes<0>*)<sym> = v8337;

    // 0x141199293: cmp r8, rsi
    *(bytes<0>*)<sym> = v8392;

    // 0x1411992ca: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x51;
    *(uint8_t*)0x7fff001fecde = 0x5a;
    *(uint8_t*)0x7fff001fecdd = 0x8;
    *(uint8_t*)0x7fff001fecdc = 0xd0;
    *(uint8_t*)0x7fff001fecdb = 0x96;
    *(uint8_t*)0x7fff001fecda = 0x27;
    *(uint8_t*)0x7fff001fecd9 = 0xa3;
    *(uint64_t*)0x7fff001fecd8 = v8684;

    // 0x14119932f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x51;
    *(uint8_t*)0x7fff001fece6 = 0x5a;
    *(uint8_t*)0x7fff001fece5 = 0x8;
    *(uint8_t*)0x7fff001fece4 = 0xd0;
    *(uint8_t*)0x7fff001fece3 = 0x96;
    *(uint8_t*)0x7fff001fece2 = 0x27;
    *(uint8_t*)0x7fff001fece1 = 0xa3;
    *(uint64_t*)0x7fff001fece0 = v8791;

    // 0x141199343: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint32_t*)0x7fff001fed00 = 0x400;

    // 0x14119935a: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x6;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8843;

    // 0x141199363: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x60000;

    // 0x14119936b: cmp eax, 0xc
    *(bytes<0>*)<sym> = 0x400;

    // 0x141199385: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v8914;

    // 0x14119938c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1411993c3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9003;

    // 0x1411993dd: mov dword ptr [rbp - 0x100], esi
    *(uint32_t*)0x7fff001fed30 = 0x13dc8ffc;

    // 0x1411993e7: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v9060;

    // 0x14119944d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9190;

    // 0x14119946e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9265;

    // 0x1411994d2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9446;

    // 0x1411994ea: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9476;

    // 0x14119950f: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0xe;
    *(uint8_t*)0x7fff001fed31 = 0x47;
    *(uint64_t*)0x7fff001fed30 = v9520;

    // 0x141199520: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v9547;

    // 0x141199524: and dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0xe47fe;

    // 0x141199531: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v9579;

    // 0x141199538: mov dword ptr [rbp - 0x108], r15d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0xc;
    *(uint8_t*)0x7fff001fed29 = 0x8f;
    *(uint32_t*)0x7fff001fed28 = 0xc8ffc;

    // 0x141199542: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9611;

    // 0x14119954c: mov dword ptr [rbp - 0xb0], r8d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x7;
    *(uint8_t*)0x7fff001fed81 = 0x47;
    *(uint32_t*)0x7fff001fed80 = 0x747ff;

    // 0x141199556: mov dword ptr [rbp - 0x110], r11d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0xb;
    *(uint8_t*)0x7fff001fed21 = 0x1;
    *(uint32_t*)0x7fff001fed20 = 0xb0100;

    // 0x141199560: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0xb;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint64_t*)0x7fff001fed10 = v9657;

    // 0x141199569: mov dword ptr [rbp - 0x140], ebx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x7;
    *(uint8_t*)0x7fff001fecf1 = 0x47;
    *(uint32_t*)0x7fff001fecf0 = 0x747ff;

    // 0x141199571: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1;
    *(uint8_t*)0x7fff001fedb1 = 0x79;
    *(uint8_t*)0x7fff001fedb0 = 0x28;
    *(uint32_t*)0x7fff001fedb0 = 0x17928;

    // 0x141199582: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9707;

    // 0x141199590: mov dword ptr [rbp - 0x98], r14d
    *(uint32_t*)0x7fff001fed98 = 0x1da;

    // 0x14119959c: cmp dword ptr [rbp - 0x190], edx
    *(bytes<0>*)<sym> = 0x1b802;

    // 0x1411995a8: cmp dword ptr [rbp - 0x7c], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411995b0: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfff37004;

    // 0x1411995c1: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x1b802;

    // 0x1411995ca: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x1411995cf: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141199616: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v9953;

    // 0x141199624: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9982;

    // 0x14119962e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v10003;

    // 0x14119963b: cmp dword ptr [rbp - 0x194], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119964c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xfff37004;

    // 0x14119967e: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x1b802;

    // 0x141199684: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x14119968a: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411996c0: cmp dword ptr [rbp - 0x188], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411996d3: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfff37004;

    // 0x141199706: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141199769: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xfffc46ff;

    // 0x1411997a9: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411997d4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10727;

    // 0x1411997e4: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfff40252;

    // 0x1411997fd: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfff747ff;

    // 0x141199821: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10829;

    // 0x141199834: cmp eax, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = 0x8;

    // 0x141199859: cmp ecx, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141199984: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11242;

    // 0x14119999e: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x3;
    *(uint8_t*)0x7fff001fedd2 = 0x10;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint32_t*)0x7fff001fedd0 = 0x310fe48;

    // 0x1411999e5: cmp r9, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x1411999eb: and eax, esi
    *(bytes<0>*)<sym> = t442;

    // 0x141199a00: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11392;

    // 0x141199a0e: and r9d, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x141199a11: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t444;
    *(uint8_t*)0x7fff001fed8e = t445;
    *(uint8_t*)0x7fff001fed8d = t446;
    *(uint8_t*)0x7fff001fed8c = t447;
    *(uint8_t*)0x7fff001fed8b = t448;
    *(uint8_t*)0x7fff001fed8a = t449;
    *(uint8_t*)0x7fff001fed89 = t450;
    *(uint64_t*)0x7fff001fed88 = v11415;

    // 0x141199a52: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t451;
    *(uint8_t*)0x7fff001fedc6 = t452;
    *(uint8_t*)0x7fff001fedc5 = t453;
    *(uint8_t*)0x7fff001fedc4 = t454;
    *(uint8_t*)0x7fff001fedc3 = t455;
    *(uint8_t*)0x7fff001fedc2 = t456;
    *(uint8_t*)0x7fff001fedc1 = t457;
    *(uint64_t*)0x7fff001fedc0 = v11484;

    // 0x141199ce5: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x66e287b9;

    // 0x141199d46: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0xf0;
    *(uint8_t*)0x7fff001fed75 = 0xf5;
    *(uint8_t*)0x7fff001fed74 = 0xdf;
    *(uint8_t*)0x7fff001fed73 = 0x46;
    *(uint8_t*)0x7fff001fed72 = 0x53;
    *(uint8_t*)0x7fff001fed71 = 0xf1;
    *(uint64_t*)0x7fff001fed70 = v12347;

    // 0x141199d54: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12285;

    // 0x141199d89: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12289;

    // 0x141199d90: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t458;
    *(uint8_t*)0x7fff001fedf6 = t459;
    *(uint8_t*)0x7fff001fedf5 = t460;
    *(uint8_t*)0x7fff001fedf4 = t461;
    *(uint8_t*)0x7fff001fedf3 = t462;
    *(uint8_t*)0x7fff001fedf2 = t463;
    *(uint8_t*)0x7fff001fedf1 = t464;
    *(uint64_t*)0x7fff001fedf0 = v12463;

    // 0x141199ded: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11846;

    // 0x141199e01: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12624;

    // 0x141199e0e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12646;

    // 0x141199e1c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v12668;

    // 0x141199e5b: shl edx, 0x17
    *(bytes<0>*)<sym> = t472;

    // 0x141199e60: and ebx, edi
    *(bytes<0>*)<sym> = t473;

    // 0x141199e68: cmp rax, rsi
    *(bytes<0>*)<sym> = t474;

    // 0x141199e85: add edx, edi
    *(bytes<0>*)<sym> = t475;

    // 0x141199e87: sub edx, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x141199e8b: and edi, 0x43327f
    *(bytes<0>*)<sym> = t477;

    // 0x141199e91: cmp rsi, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x141199e94: lea ecx, [r9 + rdi*2]
    *(bytes<0>*)<sym> = t479;

    // 0x141199e9a: adc esi, 0
    *(bytes<0>*)<sym> = t480;

    // 0x141199e9d: sub esi, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x141199e9f: add esi, 0x43327f
    *(bytes<0>*)<sym> = t482;

    // 0x141199ed3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t483;
    *(uint8_t*)0x7fff001feda6 = t484;
    *(uint8_t*)0x7fff001feda5 = t485;
    *(uint8_t*)0x7fff001feda4 = t486;
    *(uint8_t*)0x7fff001feda3 = t487;
    *(uint8_t*)0x7fff001feda2 = t488;
    *(uint8_t*)0x7fff001feda1 = t489;
    *(uint64_t*)0x7fff001feda0 = v12868;

    // 0x141199ee4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t490;
    *(uint8_t*)0x7fff001fed4e = t491;
    *(uint8_t*)0x7fff001fed4d = t492;
    *(uint8_t*)0x7fff001fed4c = t493;
    *(uint8_t*)0x7fff001fed4b = t494;
    *(uint8_t*)0x7fff001fed4a = t495;
    *(uint8_t*)0x7fff001fed49 = t496;
    *(uint64_t*)0x7fff001fed48 = v12943;

    // 0x141199ef9: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t497;
    *(uint8_t*)0x7fff001fee2e = t498;
    *(uint8_t*)0x7fff001fee2d = t499;
    *(uint8_t*)0x7fff001fee2c = t500;
    *(uint8_t*)0x7fff001fee2b = t501;
    *(uint8_t*)0x7fff001fee2a = t502;
    *(uint8_t*)0x7fff001fee29 = t503;
    *(uint64_t*)0x7fff001fee28 = v12909;

    // 0x141199f00: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t504;
    *(uint8_t*)0x7fff001fecc6 = t505;
    *(uint8_t*)0x7fff001fecc5 = t506;
    *(uint8_t*)0x7fff001fecc4 = t507;
    *(uint8_t*)0x7fff001fecc3 = t508;
    *(uint8_t*)0x7fff001fecc2 = t509;
    *(uint8_t*)0x7fff001fecc1 = t510;
    *(uint64_t*)0x7fff001fecc0 = v12987;

    // 0x141199f24: cmp rsi, rcx
    *(bytes<0>*)<sym> = t511;

    // 0x141199f27: adc eax, 0
    *(bytes<0>*)<sym> = t512;

    // 0x141199f42: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t513;
    *(uint8_t*)0x7fff001fed5e = t514;
    *(uint8_t*)0x7fff001fed5d = t515;
    *(uint8_t*)0x7fff001fed5c = t516;
    *(uint8_t*)0x7fff001fed5b = t517;
    *(uint8_t*)0x7fff001fed5a = t518;
    *(uint8_t*)0x7fff001fed59 = t519;
    *(uint64_t*)0x7fff001fed58 = v13073;

    // 0x141199fe3: cmp rdi, rsi
    *(bytes<0>*)<sym> = t520;

    // 0x141199fe6: adc ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14119a029: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12898;

    // 0x14119a040: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t522;
    *(uint8_t*)0x7fff001fed6e = t523;
    *(uint8_t*)0x7fff001fed6d = t524;
    *(uint8_t*)0x7fff001fed6c = t525;
    *(uint8_t*)0x7fff001fed6b = t526;
    *(uint8_t*)0x7fff001fed6a = t527;
    *(uint8_t*)0x7fff001fed69 = t528;
    *(uint64_t*)0x7fff001fed68 = v13372;

    // 0x14119a075: cmp r9, r14
    *(bytes<0>*)<sym> = 0xfffffff609ee47fe;

    // 0x14119a088: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14119a0a3: mov qword ptr [r9 + rdi], r14
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v13482;

    // 0x14119a0c3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t529;
    *(uint8_t*)0x7fff001fecbe = t530;
    *(uint8_t*)0x7fff001fecbd = t531;
    *(uint8_t*)0x7fff001fecbc = t532;
    *(uint8_t*)0x7fff001fecbb = t533;
    *(uint8_t*)0x7fff001fecba = t534;
    *(uint8_t*)0x7fff001fecb9 = t535;
    *(uint64_t*)0x7fff001fecb8 = v13531;

    // 0x14119a110: cmp rcx, r8
    *(bytes<0>*)<sym> = t536;

    // 0x14119a113: adc esi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x14119a215: cmp edx, edi
    *(bytes<0>*)<sym> = 0x611b802;

    // 0x14119a21d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13999;

    // 0x14119a231: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfc237004;

    // 0x14119a242: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0xf1;
    *(uint8_t*)0x7fff001fed7a = 0x1d;
    *(uint8_t*)0x7fff001fed79 = 0x76;
    *(uint32_t*)0x7fff001fed78 = 0xf11d76d6;

    // 0x14119a24f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14057;

    // 0x14119a25a: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x14119a266: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119a276: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119a28d: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0xb;

    // 0x14119a29a: mov dword ptr [rbp - 0x28], r14d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0xb;

    // 0x14119a2ab: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14119a2c8: cmp dword ptr [rbp - 0xa0], 0
    *(bytes<0>*)<sym> = 0x1;

    // 0x14119a2dc: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14119a2ed: mov dword ptr [r14 + r12], r15d
    *(uint8_t*)0x7fff001fee1b = 0x3;
    *(uint8_t*)0x7fff001fee1a = 0x10;
    *(uint8_t*)0x7fff001fee19 = 0xfe;
    *(uint32_t*)0x7fff001fee18 = 0x310fe48;

    // 0x14119a2f1: cmp dword ptr [rbp - 0x168], 0
    *(bytes<0>*)<sym> = 0x1;

    // 0x14119a305: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119a30d: cmp ecx, 0xb
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119a319: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119a327: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v14357;

    // 0x14119a332: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v14370;

    // 0x14119a33e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t552;
    *(uint8_t*)0x7fff001fee76 = t553;
    *(uint8_t*)0x7fff001fee75 = t554;
    *(uint8_t*)0x7fff001fee74 = t555;
    *(uint8_t*)0x7fff001fee73 = t556;
    *(uint8_t*)0x7fff001fee72 = t557;
    *(uint8_t*)0x7fff001fee71 = t558;
    *(uint64_t*)0x7fff001fee70 = v14383;

    // 0x14119a34a: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v14396;

    // 0x14119a356: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t566;
    *(uint8_t*)0x7fff001feece = t567;
    *(uint8_t*)0x7fff001feecd = t568;
    *(uint8_t*)0x7fff001feecc = t569;
    *(uint8_t*)0x7fff001feecb = t570;
    *(uint8_t*)0x7fff001feeca = t571;
    *(uint8_t*)0x7fff001feec9 = t572;
    *(uint64_t*)0x7fff001feec8 = v14409;

    // 0x14119a365: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t573;
    *(uint8_t*)0x7fff001feeee = t574;
    *(uint8_t*)0x7fff001feeed = t575;
    *(uint8_t*)0x7fff001feeec = t576;
    *(uint8_t*)0x7fff001feeeb = t577;
    *(uint8_t*)0x7fff001feeea = t578;
    *(uint8_t*)0x7fff001feee9 = t579;
    *(uint64_t*)0x7fff001feee8 = v14422;

    // 0x14119a374: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t580;
    *(uint8_t*)0x7fff001fef2e = t581;
    *(uint8_t*)0x7fff001fef2d = t582;
    *(uint8_t*)0x7fff001fef2c = t583;
    *(uint8_t*)0x7fff001fef2b = t584;
    *(uint8_t*)0x7fff001fef2a = t585;
    *(uint8_t*)0x7fff001fef29 = t586;
    *(uint64_t*)0x7fff001fef28 = v14435;

    // 0x14119a37c: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t587;
    *(uint8_t*)0x7fff001fef36 = t588;
    *(uint8_t*)0x7fff001fef35 = t589;
    *(uint8_t*)0x7fff001fef34 = t590;
    *(uint8_t*)0x7fff001fef33 = t591;
    *(uint8_t*)0x7fff001fef32 = t592;
    *(uint8_t*)0x7fff001fef31 = t593;
    *(uint64_t*)0x7fff001fef30 = v13772;

    // 0x14119a384: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t594;
    *(uint8_t*)0x7fff001fef46 = t595;
    *(uint8_t*)0x7fff001fef45 = t596;
    *(uint8_t*)0x7fff001fef44 = t597;
    *(uint8_t*)0x7fff001fef43 = t598;
    *(uint8_t*)0x7fff001fef42 = t599;
    *(uint8_t*)0x7fff001fef41 = t600;
    *(uint64_t*)0x7fff001fef40 = v13864;

    // 0x14119a3f3: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14588;

    // 0x14119a417: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t601;
    *(uint8_t*)0x7fff001fef96 = t602;
    *(uint8_t*)0x7fff001fef95 = t603;
    *(uint8_t*)0x7fff001fef94 = t604;
    *(uint8_t*)0x7fff001fef93 = t605;
    *(uint8_t*)0x7fff001fef92 = t606;
    *(uint8_t*)0x7fff001fef91 = t607;
    *(uint64_t*)0x7fff001fef90 = v14625;

    // 0x14119a45b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t608;
    *(uint8_t*)0x7fff001fef9e = t609;
    *(uint8_t*)0x7fff001fef9d = t610;
    *(uint8_t*)0x7fff001fef9c = t611;
    *(uint8_t*)0x7fff001fef9b = t612;
    *(uint8_t*)0x7fff001fef9a = t613;
    *(uint8_t*)0x7fff001fef99 = t614;
    *(uint64_t*)0x7fff001fef98 = v14687;

    // 0x14119a478: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t615;
    *(uint8_t*)0x7fff001fefb6 = t616;
    *(uint8_t*)0x7fff001fefb5 = t617;
    *(uint8_t*)0x7fff001fefb4 = t618;
    *(uint8_t*)0x7fff001fefb3 = t619;
    *(uint8_t*)0x7fff001fefb2 = t620;
    *(uint8_t*)0x7fff001fefb1 = t621;
    *(uint64_t*)0x7fff001fefb0 = v14722;

    // 0x14119a4ca: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v14807;

    // 0x1403f0408: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1403f040d;

    // 0x1403f0415: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1403f0419;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t629;
    *(uint8_t*)0x515a08d09627a36c = t629;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t630;
    *(uint8_t*)0x515a08d09627a36c = t630;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t631;
    *(uint8_t*)0x515a08d09627a36c = t631;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t632;
    *(uint8_t*)0x515a08d09627a36c = t632;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t633;
    *(uint8_t*)0x515a08d09627a36c = t633;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t634;
    *(uint8_t*)0x515a08d09627a36c = t634;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t635;
    *(uint8_t*)0x515a08d09627a36c = t635;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t636;
    *(uint8_t*)0x515a08d09627a36c = t636;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t637;
    *(uint8_t*)0x515a08d09627a36c = t637;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t638;
    *(uint8_t*)0x515a08d09627a36c = t638;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t639;
    *(uint8_t*)0x515a08d09627a36c = t639;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t640;
    *(uint8_t*)0x515a08d09627a36c = t640;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t641;
    *(uint8_t*)0x515a08d09627a36c = t641;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t642;
    *(uint8_t*)0x515a08d09627a36c = t642;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t643;
    *(uint8_t*)0x515a08d09627a36c = t643;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t644;
    *(uint8_t*)0x515a08d09627a36c = t644;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t645;
    *(uint8_t*)0x515a08d09627a36c = t645;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t646;
    *(uint8_t*)0x515a08d09627a36c = t646;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t647;
    *(uint8_t*)0x515a08d09627a36c = t647;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t648;
    *(uint8_t*)0x515a08d09627a36c = t648;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t649;
    *(uint8_t*)0x515a08d09627a36c = t649;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t650;
    *(uint8_t*)0x515a08d09627a36c = t650;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t651;
    *(uint8_t*)0x515a08d09627a36c = t651;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t652;
    *(uint8_t*)0x515a08d09627a36c = t652;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t653;
    *(uint8_t*)0x515a08d09627a36c = t653;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t654;
    *(uint8_t*)0x515a08d09627a36c = t654;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t655;
    *(uint8_t*)0x515a08d09627a36c = t655;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t656;
    *(uint8_t*)0x515a08d09627a36c = t656;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t657;
    *(uint8_t*)0x515a08d09627a36c = t657;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t658;
    *(uint8_t*)0x515a08d09627a36c = t658;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t659;
    *(uint8_t*)0x515a08d09627a36c = t659;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t660;
    *(uint8_t*)0x515a08d09627a36c = t660;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t661;
    *(uint8_t*)0x515a08d09627a36c = t661;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t662;
    *(uint8_t*)0x515a08d09627a36c = t662;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t663;
    *(uint8_t*)0x515a08d09627a36c = t663;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t664;
    *(uint8_t*)0x515a08d09627a36c = t664;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t665;
    *(uint8_t*)0x515a08d09627a36c = t665;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t666;
    *(uint8_t*)0x515a08d09627a36c = t666;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t667;
    *(uint8_t*)0x515a08d09627a36c = t667;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t668;
    *(uint8_t*)0x515a08d09627a36c = t668;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t669;
    *(uint8_t*)0x515a08d09627a36c = t669;
```
