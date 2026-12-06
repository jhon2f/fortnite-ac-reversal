# Devirtualized pseudocode — chain bdll_1803c9466

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9466` |
| seed | `0xe18f21c4c04c90a` |
| insns_emulated | `4000` |
| expected_insns | `1241` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180ab6c24` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3564 |
| raw mem_writes | 3595 |
| stmts after lifting | 7159 |
| constant-only writes before fold | 4926 |
| constant-only writes after fold  | 4926 |
| byte-stores coalesced | 372 |
| stmts killed by DCE | 3889 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff0a0
   rdx = 0x0
   r12 = 0x37
   r13 = 0x37
   rsp = 0x7fff001fecb8
   rip = 0x180ab6c2b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = (v2807 >> 0x18)
    t4 = concat(0x0, ((v2838 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2846)
    t6 = (v2855 << 0x18)
    t7 = (v2800 | v2857)
    t8 = (v2871 >> 0x30)
    t9 = concat(0x0, ((v2892 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2896)
   t11 = zext<?>(v2904)
   t12 = (v2905 << 0x30)
   t13 = (v2920 & v2864)
   t14 = (v2922 | v2913)
   t15 = (v3064 - v2929)
   t16 = (v2792 ^ v3074)
   t17 = (v3078 * v3074)
   t18 = (v3089 >> 0x3c)
   t19 = (v3098 >> 0x20)
   t20 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t21 = (v3107 ^ v3085)
   t22 = (v3118 * v3074)
   t23 = (v3131 ^ v3129)
   t24 = (v3133 * v3129)
   t25 = (v3144 >> 0x3c)
   t26 = (v3153 >> 0x20)
   t27 = (v3155 >> (zext<64>(extract<7:0>(v3146)) & 0x3f))
   t28 = (v3162 ^ v3140)
   t29 = (v3169 * v3129)
   t30 = (v3176 ^ v3125)
   t31 = (v3187 ^ v3180)
   t32 = (v3198 ^ v3196)
   t33 = (v3200 * v3196)
   t34 = (v3211 >> 0x3c)
   t35 = (v3220 >> 0x20)
   t36 = (v3222 >> (zext<64>(extract<7:0>(v3213)) & 0x3f))
   t37 = (v3229 ^ v3207)
   t38 = (v3236 * v3196)
   t39 = (v3243 ^ v3125)
   t40 = (v3254 ^ v3247)
   t41 = (v3256 | v3189)
   t42 = concat(0x0, ((v3275 == 1) ? 0x1 : 0x0))
   t43 = (v3281 ^ v3279)
   t44 = (v3296 * v3279)
   t45 = (v3307 >> 0x3c)
   t46 = (v3316 >> 0x20)
   t47 = (v3318 >> (zext<64>(extract<7:0>(v3309)) & 0x3f))
   t48 = (v3325 ^ v3303)
   t49 = (v3332 * v3279)
   t50 = (v3339 ^ v3125)
   t51 = concat(0x0, ((v3358 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3364)
   t53 = (v3387 * v3283)
   t54 = (v3409 * v3372)
   t55 = (v3411 + v2234)
   t56 = (v3434 + v3394)
   t57 = (v4513 ^ v4511)
   t58 = (v4515 * v4511)
   t59 = (v4526 >> 0x3c)
   t60 = (v4535 >> 0x20)
   t61 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t62 = (v4544 ^ v4522)
   t63 = (v4551 * v4511)
   t64 = (v4558 ^ v3125)
   t65 = (v4569 + v4562)
   t66 = (v4571 * v3365)
   t67 = (v4787 - v4772)
   t68 = (v4810 + v4772)
   t69 = (v5001 - v4993)
   t70 = (v5011 + v5003)
   t71 = (v5231 - v5065)
   t72 = (v5457 - v5065)
   t73 = (v5459 - v5254)
   t74 = (v5515 + v5467)
   t75 = (v5624 + v5065)
   t76 = (v5634 - v5626)
   t77 = (v5925 - v5065)
   t78 = (v5932 - v5254)
   t79 = (v5964 + v5956)
   t80 = (v5626 + v3498)
   t81 = (v6026 * v6028)
   t82 = (v6120 * v6116)
   t83 = (v6122 + v6030)
   t84 = (v6116 * v6024)
   t85 = (v6138 * v6028)
   t86 = (v6134 + v6140)
   t87 = (v6203 - v6295)
   t88 = (v6496 & v6498)
   t89 = (v6469 + v6494)
   t90 = (v6516 & v6498)
   t91 = (v6547 >> 0x23)
   t92 = zext<?>(v6586)
   t93 = (v6587 << 0x23)
   t94 = (v6606 | v6529)
   t95 = (v6613 >> 0x27)
   t96 = (v6631 - v6383)
   t97 = (v6692 - v6688)
   t98 = (v6708 * v6028)
   t99 = (v6710 + v6670)
  t100 = (v6724 * v3076)
  t101 = (v6714 - v6688)
  t102 = (v6754 + v6688)
  t103 = (v6967 * v6969)
  t104 = (v6975 + v6969)
  t105 = (v6971 + v6975)
  t106 = (v6977 - v6987)
  t107 = (v6979 - v6987)
  t108 = (v7081 * v7087)
  t109 = (v7095 + v3394)
  t110 = (v7110 + v7102)
  t111 = (v7085 * v7120)
  t112 = (v7126 * v7120)
  t113 = (v7112 + v7089)
  t114 = (v7128 + v7089)
  t115 = (v7122 + v6731)
  t116 = (0x10e76 + (v7715 + v7717))
  t117 = concat(extract<63:8>(v7734), 0x0)
  t118 = (v7931 + v7929)
  t119 = (v7931 | v7929)
  t120 = (v7933 - v7935)
  t121 = (v7973 + v7965)
  t122 = (v7942 & v7987)
  t123 = zext<?>(v8009)
  t124 = zext<?>(v8025)
  t125 = (v7944 & v7987)
  t126 = zext<?>(v8049)
  t127 = (v8071 + v8034)
  t128 = (v8050 << 0x23)
  t129 = (v8079 + v8087)
  t130 = (0x20 + v8134)
  t131 = (v8136 & v7987)
  t132 = zext<?>(v8171)
  t133 = (v8172 << 0x23)
  t134 = (v8191 | v8138)
  t135 = (v8205 * v8198)
  t136 = (v8288 + v7929)
  t137 = (v8316 + v6731)
  t138 = (v8430 - v3710)
  t139 = (v8432 - v6226)
  t140 = (v8450 + v8448)
  t141 = -(v8697)
  t142 = (v8963 * v3365)
  t143 = (v8969 + v8965)
  t144 = (v8965 - v8979)
  t145 = (v8991 + v8983)
  t146 = (v9013 + v9005)
  t147 = (v9005 - v9023)
  t148 = (v9035 + v9027)
  t149 = (v9057 + v9049)
  t150 = (v9079 + v9071)
  t151 = (v8979 + v3415)
  t152 = (v9101 + v9023)
  t153 = (v9117 + v7719)
  t154 = (v9141 + v9133)
  t155 = (v11507 & v11505)
  t156 = (v11516 >> 0x22)
  t157 = (v11542 & v11505)
  t158 = zext<?>(v11559)
  t159 = (v11585 << 0x22)
  t160 = (v11544 + v11343)
  t161 = (v11749 + v11742)
  t162 = (v11757 - v11422)
  t163 = zext<?>(v12843)
  t164 = (v12850 ^ v12848)
  t165 = (v12852 * v12848)
  t166 = (v12863 >> 0x3c)
  t167 = (v12872 >> 0x20)
  t168 = (v12874 >> (zext<64>(extract<7:0>(v12865)) & 0x3f))
  t169 = (v12881 ^ v12859)
  t170 = (v12897 ^ v12895)
  t171 = (v12899 * v12895)
  t172 = (v12910 >> 0x3c)
  t173 = (v12919 >> 0x20)
  t174 = (v12921 >> (zext<64>(extract<7:0>(v12912)) & 0x3f))
  t175 = (v12888 * v12848)
  t176 = (v12928 ^ v12906)
  t177 = (v12939 * v12895)
  t178 = (v12935 ^ v12946)
  t179 = (v13020 ^ v13013)
  t180 = concat(0x0, ((v13034 == 0) ? 0x1 : 0x0))
  t181 = (v13051 ^ v13049)
  t182 = (v13053 * v13049)
  t183 = (v13064 >> 0x3c)
  t184 = (v13073 >> 0x20)
  t185 = (v13075 >> (zext<64>(extract<7:0>(v13066)) & 0x3f))
  t186 = (v13082 ^ v13060)
  t187 = (v13089 * v13049)
  t188 = (v13096 ^ v12946)
  t189 = (v13107 ^ v13100)
  t190 = concat(0x0, ((v13121 == 0) ? 0x1 : 0x0))
  t191 = (v13116 | v13029)
  t192 = concat(extract<63:8>(v13029), ((v13141 == 1) ? 0x1 : 0x0))
  t193 = (v13147 ^ v13145)
  t194 = (v13149 * v13145)
  t195 = (v13160 >> 0x3c)
  t196 = (v13169 >> 0x20)
  t197 = (v13171 >> (zext<64>(extract<7:0>(v13162)) & 0x3f))
  t198 = (v13178 ^ v13156)
  t199 = (v13185 * v13145)
  t200 = (v13192 ^ v12946)
  t201 = concat(0x0, ((v13232 == 0) ? 0x1 : 0x0))
  t202 = concat(0x0, ((v13232 == 1) ? 0x1 : 0x0))
  t203 = (v13255 ^ v13253)
  t204 = (v13257 * v13253)
  t205 = (v13268 >> 0x3c)
  t206 = (v13277 >> 0x20)
  t207 = (v13279 >> (zext<64>(extract<7:0>(v13270)) & 0x3f))
  t208 = (v13286 ^ v13264)
  t209 = (v13311 * v13253)
  t210 = (v13318 ^ v12946)
  t211 = (v13339 + v13322)
  t212 = (v15047 ^ v15045)
  t213 = (v15049 * v15045)
  t214 = (v15060 >> 0x3c)
  t215 = (v15069 >> 0x20)
  t216 = (v15071 >> (zext<64>(extract<7:0>(v15062)) & 0x3f))
  t217 = (v15078 ^ v15056)
  t218 = (v15085 * v15045)
  t219 = (v12844 ^ v15096)
  t220 = (v15098 * v15096)
  t221 = (v15109 >> 0x3c)
  t222 = (v15118 >> 0x20)
  t223 = (v15120 >> (zext<64>(extract<7:0>(v15111)) & 0x3f))
  t224 = (v15127 ^ v15105)
  t225 = (v15134 * v15096)
  t226 = zext<?>(v15174)
  t227 = zext<?>(v15177)
  t228 = concat(extract<63:8>(v15178), (extract<7:0>(v15177) ^ 0x92))
  t229 = concat(extract<63:8>(v15178), ((extract<7:0>(v15177) ^ 0x92) + 0xdb))
  t230 = -(v15168)
  t231 = (v15345 - v15331)
  t232 = (v15141 ^ v15092)
  t233 = (v15444 ^ v15437)
  t234 = (v15453 + v15446)
  t235 = (v15465 & v15467)
  t236 = (v15455 >> 0x22)
  t237 = zext<?>(v15565)
  t238 = (v15566 << 0x22)
  t239 = (v15469 + v15584)
  t240 = (v15599 - v15546)
  t241 = (v15607 + v15592)
  t242 = -(v15850)
  t243 = (v16687 + v15889)
  t244 = (v17178 - v17182)
  t245 = (v17198 - v17182)
  t246 = -(v17553)
  t247 = (v17571 * v17567)
  t248 = (v17573 + v17577)
  t249 = (v17577 + v17553)
  t250 = (v17579 - v17607)
  t251 = (v17595 - v17607)
  t252 = (v17785 | v13036)
  t253 = (v17796 | v13123)
  t254 = (v17803 | v17787)
  t255 = (v17829 * v17819)
  t256 = -(v23360)
  t257 = (v23841 - v23829)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2247)
  t315 = extract<55:48>(v2247)
  t316 = extract<47:40>(v2247)
  t317 = extract<39:32>(v2247)
  t318 = extract<31:24>(v2247)
  t319 = extract<23:16>(v2247)
  t320 = extract<15:8>(v2247)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<31:0>((0x40 + v2794))
  t343 = (v2796 & 0xffffff)
  t344 = extract<63:56>(v2794)
  t345 = extract<55:48>(v2794)
  t346 = extract<47:40>(v2794)
  t347 = extract<39:32>(v2794)
  t348 = extract<31:24>(v2794)
  t349 = extract<23:16>(v2794)
  t350 = extract<15:8>(v2794)
  t351 = (v2799 - 0x40)
  t352 = (extract<31:0>(v2822) + extract<31:0>(v2844))
  t353 = (v2846 & 0xffffff)
  t354 = (extract<31:0>(v2894) & extract<31:0>(v2844))
  t355 = (v2896 + extract<31:0>(v2873))
  t356 = extract<63:56>(v3076)
  t357 = extract<55:48>(v3076)
  t358 = extract<47:40>(v3076)
  t359 = extract<39:32>(v3076)
  t360 = extract<31:24>(v3076)
  t361 = extract<23:16>(v3076)
  t362 = extract<15:8>(v3076)
  t363 = (v3343 - v3350)
  t364 = (extract<31:0>(v3362) & extract<31:0>(v3277))
  t365 = extract<63:56>(v3365)
  t366 = extract<55:48>(v3365)
  t367 = extract<47:40>(v3365)
  t368 = extract<39:32>(v3365)
  t369 = extract<31:24>(v3364)
  t370 = extract<23:16>(v3364)
  t371 = extract<15:8>(v3364)
  t372 = extract<63:56>(v3394)
  t373 = extract<55:48>(v3394)
  t374 = extract<47:40>(v3394)
  t375 = extract<39:32>(v3394)
  t376 = extract<31:24>(v3394)
  t377 = extract<23:16>(v3394)
  t378 = extract<15:8>(v3394)
  t379 = extract<63:56>(v3415)
  t380 = extract<55:48>(v3415)
  t381 = extract<47:40>(v3415)
  t382 = extract<39:32>(v3415)
  t383 = extract<31:24>(v3415)
  t384 = extract<23:16>(v3415)
  t385 = extract<15:8>(v3415)
  t386 = extract<63:56>(v3436)
  t387 = extract<55:48>(v3436)
  t388 = extract<47:40>(v3436)
  t389 = extract<39:32>(v3436)
  t390 = extract<31:24>(v3436)
  t391 = extract<23:16>(v3436)
  t392 = extract<15:8>(v3436)
  t393 = extract<63:56>(v3511)
  t394 = extract<55:48>(v3511)
  t395 = extract<47:40>(v3511)
  t396 = extract<39:32>(v3511)
  t397 = extract<31:24>(v3511)
  t398 = extract<23:16>(v3511)
  t399 = extract<15:8>(v3511)
  t400 = extract<63:56>(v3524)
  t401 = extract<55:48>(v3524)
  t402 = extract<47:40>(v3524)
  t403 = extract<39:32>(v3524)
  t404 = extract<31:24>(v3524)
  t405 = extract<23:16>(v3524)
  t406 = extract<15:8>(v3524)
  t407 = extract<63:56>(v3537)
  t408 = extract<55:48>(v3537)
  t409 = extract<47:40>(v3537)
  t410 = extract<39:32>(v3537)
  t411 = extract<31:24>(v3537)
  t412 = extract<23:16>(v3537)
  t413 = extract<15:8>(v3537)
  t414 = extract<63:56>(v3550)
  t415 = extract<55:48>(v3550)
  t416 = extract<47:40>(v3550)
  t417 = extract<39:32>(v3550)
  t418 = extract<31:24>(v3550)
  t419 = extract<23:16>(v3550)
  t420 = extract<15:8>(v3550)
  t421 = extract<63:56>(v3565)
  t422 = extract<55:48>(v3565)
  t423 = extract<47:40>(v3565)
  t424 = extract<39:32>(v3565)
  t425 = extract<31:24>(v3565)
  t426 = extract<23:16>(v3565)
  t427 = extract<15:8>(v3565)
  t428 = extract<63:56>(v3591)
  t429 = extract<55:48>(v3591)
  t430 = extract<47:40>(v3591)
  t431 = extract<39:32>(v3591)
  t432 = extract<31:24>(v3591)
  t433 = extract<23:16>(v3591)
  t434 = extract<15:8>(v3591)
  t435 = extract<63:56>(v3604)
  t436 = extract<55:48>(v3604)
  t437 = extract<47:40>(v3604)
  t438 = extract<39:32>(v3604)
  t439 = extract<31:24>(v3604)
  t440 = extract<23:16>(v3604)
  t441 = extract<15:8>(v3604)
  t442 = extract<63:56>(v3656)
  t443 = extract<55:48>(v3656)
  t444 = extract<47:40>(v3656)
  t445 = extract<39:32>(v3656)
  t446 = extract<31:24>(v3656)
  t447 = extract<23:16>(v3656)
  t448 = extract<15:8>(v3656)
  t449 = extract<7:0>(v4106)
  t450 = extract<63:56>(v6005)
  t451 = extract<55:48>(v6005)
  t452 = extract<47:40>(v6005)
  t453 = extract<39:32>(v6005)
  t454 = extract<31:24>(v6005)
  t455 = extract<23:16>(v6005)
  t456 = extract<15:8>(v6005)
  t457 = extract<63:56>(v6180)
  t458 = extract<55:48>(v6180)
  t459 = extract<47:40>(v6180)
  t460 = extract<39:32>(v6180)
  t461 = extract<31:24>(v6180)
  t462 = extract<23:16>(v6180)
  t463 = extract<15:8>(v6180)
  t464 = extract<63:56>(v6516)
  t465 = extract<55:48>(v6516)
  t466 = extract<47:40>(v6516)
  t467 = extract<39:32>(v6516)
  t468 = extract<31:24>(v6516)
  t469 = extract<23:16>(v6516)
  t470 = extract<15:8>(v6516)
  t471 = extract<63:56>(v6529)
  t472 = extract<55:48>(v6529)
  t473 = extract<47:40>(v6529)
  t474 = extract<39:32>(v6529)
  t475 = extract<31:24>(v6529)
  t476 = extract<23:16>(v6529)
  t477 = extract<15:8>(v6529)
  t478 = extract<63:56>(v6549)
  t479 = extract<55:48>(v6549)
  t480 = extract<47:40>(v6549)
  t481 = extract<39:32>(v6549)
  t482 = extract<31:24>(v6549)
  t483 = extract<23:16>(v6549)
  t484 = extract<15:8>(v6549)
  t485 = (v6529 - v6500)
  t486 = (extract<31:0>(v6549) + zext<?>(v6578))
  t487 = extract<63:56>(v6587)
  t488 = extract<55:48>(v6587)
  t489 = extract<47:40>(v6587)
  t490 = extract<39:32>(v6587)
  t491 = extract<31:24>(v6586)
  t492 = extract<23:16>(v6586)
  t493 = extract<15:8>(v6586)
  t494 = extract<63:56>(v6613)
  t495 = extract<55:48>(v6613)
  t496 = extract<47:40>(v6613)
  t497 = extract<39:32>(v6613)
  t498 = extract<31:24>(v6613)
  t499 = extract<23:16>(v6613)
  t500 = extract<15:8>(v6613)
  t501 = extract<63:56>(v6731)
  t502 = extract<55:48>(v6731)
  t503 = extract<47:40>(v6731)
  t504 = extract<39:32>(v6731)
  t505 = extract<31:24>(v6731)
  t506 = extract<23:16>(v6731)
  t507 = extract<15:8>(v6731)
  t508 = extract<63:56>(v7224)
  t509 = extract<55:48>(v7224)
  t510 = extract<47:40>(v7224)
  t511 = extract<39:32>(v7224)
  t512 = extract<31:24>(v7224)
  t513 = extract<23:16>(v7224)
  t514 = extract<15:8>(v7224)
  t515 = extract<63:56>(v7719)
  t516 = extract<55:48>(v7719)
  t517 = extract<47:40>(v7719)
  t518 = extract<39:32>(v7719)
  t519 = extract<31:24>(v7719)
  t520 = extract<23:16>(v7719)
  t521 = extract<15:8>(v7719)
  t522 = extract<63:56>(v7734)
  t523 = extract<55:48>(v7734)
  t524 = extract<47:40>(v7734)
  t525 = extract<39:32>(v7734)
  t526 = extract<31:24>(v7734)
  t527 = extract<23:16>(v7734)
  t528 = extract<15:8>(v7734)
  t529 = extract<63:56>(v6796)
  t530 = extract<55:48>(v6796)
  t531 = extract<47:40>(v6796)
  t532 = extract<39:32>(v6796)
  t533 = extract<31:24>(v6796)
  t534 = extract<23:16>(v6796)
  t535 = extract<15:8>(v6796)
  t536 = (v6586 | 0xc00)
  t537 = (v7989 - v6529)
  t538 = ((v6586 + 0xc00) + zext<?>(v8019))
  t539 = (v7989 - v8034)
  t540 = (v8025 - (v8009 + zext<?>(v8043)))
  t541 = extract<63:56>(v8058)
  t542 = extract<55:48>(v8058)
  t543 = extract<47:40>(v8058)
  t544 = extract<39:32>(v8058)
  t545 = extract<31:24>(v8058)
  t546 = extract<23:16>(v8058)
  t547 = extract<15:8>(v8058)
  t548 = (v8138 - 0x20)
  t549 = (extract<31:0>(v8169) + zext<?>(v8163))
  t550 = extract<63:56>(v8320)
  t551 = extract<55:48>(v8320)
  t552 = extract<47:40>(v8320)
  t553 = extract<39:32>(v8320)
  t554 = extract<31:24>(v8320)
  t555 = extract<23:16>(v8320)
  t556 = extract<15:8>(v8320)
  t557 = extract<63:56>(v8711)
  t558 = extract<55:48>(v8711)
  t559 = extract<47:40>(v8711)
  t560 = extract<39:32>(v8711)
  t561 = extract<31:24>(v8711)
  t562 = extract<23:16>(v8711)
  t563 = extract<15:8>(v8711)
  t564 = extract<63:56>(v9211)
  t565 = extract<55:48>(v9211)
  t566 = extract<47:40>(v9211)
  t567 = extract<39:32>(v9211)
  t568 = extract<31:24>(v9211)
  t569 = extract<23:16>(v9211)
  t570 = extract<15:8>(v9211)
  t571 = extract<63:56>(v9221)
  t572 = extract<55:48>(v9221)
  t573 = extract<47:40>(v9221)
  t574 = extract<39:32>(v9221)
  t575 = extract<31:24>(v9221)
  t576 = extract<23:16>(v9221)
  t577 = extract<15:8>(v9221)
  t578 = extract<63:56>(v9185)
  t579 = extract<55:48>(v9185)
  t580 = extract<47:40>(v9185)
  t581 = extract<39:32>(v9185)
  t582 = extract<31:24>(v9185)
  t583 = extract<23:16>(v9185)
  t584 = extract<15:8>(v9185)
  t585 = extract<63:56>(v9241)
  t586 = extract<55:48>(v9241)
  t587 = extract<47:40>(v9241)
  t588 = extract<39:32>(v9241)
  t589 = extract<31:24>(v9241)
  t590 = extract<23:16>(v9241)
  t591 = extract<15:8>(v9241)
  t592 = extract<63:56>(v9442)
  t593 = extract<55:48>(v9442)
  t594 = extract<47:40>(v9442)
  t595 = extract<39:32>(v9442)
  t596 = extract<31:24>(v9442)
  t597 = extract<23:16>(v9442)
  t598 = extract<15:8>(v9442)
  t599 = (v9498 - 0xf)
  t600 = extract<63:56>(v9560)
  t601 = extract<55:48>(v9560)
  t602 = extract<47:40>(v9560)
  t603 = extract<39:32>(v9560)
  t604 = extract<31:24>(v9560)
  t605 = extract<23:16>(v9560)
  t606 = extract<15:8>(v9560)
  t607 = extract<63:56>(v9498)
  t608 = extract<55:48>(v9498)
  t609 = extract<47:40>(v9498)
  t610 = extract<39:32>(v9498)
  t611 = extract<31:24>(v9498)
  t612 = extract<23:16>(v9498)
  t613 = extract<15:8>(v9498)
  t614 = extract<63:56>(v9371)
  t615 = extract<55:48>(v9371)
  t616 = extract<47:40>(v9371)
  t617 = extract<39:32>(v9371)
  t618 = extract<31:24>(v9371)
  t619 = extract<23:16>(v9371)
  t620 = extract<15:8>(v9371)
  t621 = extract<63:56>(v9572)
  t622 = extract<55:48>(v9572)
  t623 = extract<47:40>(v9572)
  t624 = extract<39:32>(v9572)
  t625 = extract<31:24>(v9572)
  t626 = extract<23:16>(v9572)
  t627 = extract<15:8>(v9572)
  t628 = extract<63:56>(v9566)
  t629 = extract<55:48>(v9566)
  t630 = extract<47:40>(v9566)
  t631 = extract<39:32>(v9566)
  t632 = extract<31:24>(v9566)
  t633 = extract<23:16>(v9566)
  t634 = extract<15:8>(v9566)
  t635 = extract<63:56>(v9557)
  t636 = extract<55:48>(v9557)
  t637 = extract<47:40>(v9557)
  t638 = extract<39:32>(v9557)
  t639 = extract<31:24>(v9557)
  t640 = extract<23:16>(v9557)
  t641 = extract<15:8>(v9557)
  t642 = extract<63:56>(v11492)
  t643 = extract<55:48>(v11492)
  t644 = extract<47:40>(v11492)
  t645 = extract<39:32>(v11492)
  t646 = extract<31:24>(v11492)
  t647 = extract<23:16>(v11492)
  t648 = extract<15:8>(v11492)
  t649 = extract<31:0>(v11518)
  t650 = extract<63:56>(v11606)
  t651 = extract<55:48>(v11606)
  t652 = extract<47:40>(v11606)
  t653 = extract<39:32>(v11606)
  t654 = extract<31:24>(v11606)
  t655 = extract<23:16>(v11606)
  t656 = extract<15:8>(v11606)
  t657 = extract<63:56>(v11619)
  t658 = extract<55:48>(v11619)
  t659 = extract<47:40>(v11619)
  t660 = extract<39:32>(v11619)
  t661 = extract<31:24>(v11619)
  t662 = extract<23:16>(v11619)
  t663 = extract<15:8>(v11619)
  t664 = extract<63:56>(v11658)
  t665 = extract<55:48>(v11658)
  t666 = extract<47:40>(v11658)
  t667 = extract<39:32>(v11658)
  t668 = extract<31:24>(v11658)
  t669 = extract<23:16>(v11658)
  t670 = extract<15:8>(v11658)
  t671 = extract<63:56>(v11673)
  t672 = extract<55:48>(v11673)
  t673 = extract<47:40>(v11673)
  t674 = extract<39:32>(v11673)
  t675 = extract<31:24>(v11673)
  t676 = extract<23:16>(v11673)
  t677 = extract<15:8>(v11673)
  t678 = extract<63:56>(v11699)
  t679 = extract<55:48>(v11699)
  t680 = extract<47:40>(v11699)
  t681 = extract<39:32>(v11699)
  t682 = extract<31:24>(v11699)
  t683 = extract<23:16>(v11699)
  t684 = extract<15:8>(v11699)
  t685 = zext<?>(v6196)
  t686 = (v13203 - v13210)
  t687 = extract<63:56>(v14445)
  t688 = extract<55:48>(v14445)
  t689 = extract<47:40>(v14445)
  t690 = extract<39:32>(v14445)
  t691 = extract<31:24>(v14445)
  t692 = extract<23:16>(v14445)
  t693 = extract<15:8>(v14445)
  t694 = extract<31:0>(v15092)
  t695 = (v15174 ^ extract<31:0>(v15141))
  t696 = extract<63:56>(v15287)
  t697 = extract<55:48>(v15287)
  t698 = extract<47:40>(v15287)
  t699 = extract<39:32>(v15287)
  t700 = extract<31:24>(v15287)
  t701 = extract<23:16>(v15287)
  t702 = extract<15:8>(v15287)
  t703 = (extract<31:0>(v15550) + zext<?>(v15559))
  t704 = extract<63:56>(v15870)
  t705 = extract<55:48>(v15870)
  t706 = extract<47:40>(v15870)
  t707 = extract<39:32>(v15870)
  t708 = extract<31:24>(v15870)
  t709 = extract<23:16>(v15870)
  t710 = extract<15:8>(v15870)
  t711 = extract<63:56>(v15889)
  t712 = extract<55:48>(v15889)
  t713 = extract<47:40>(v15889)
  t714 = extract<39:32>(v15889)
  t715 = extract<31:24>(v15889)
  t716 = extract<23:16>(v15889)
  t717 = extract<15:8>(v15889)
  t718 = extract<63:56>(v16703)
  t719 = extract<55:48>(v16703)
  t720 = extract<47:40>(v16703)
  t721 = extract<39:32>(v16703)
  t722 = extract<31:24>(v16703)
  t723 = extract<23:16>(v16703)
  t724 = extract<15:8>(v16703)
  t725 = extract<63:56>(v17078)
  t726 = extract<55:48>(v17078)
  t727 = extract<47:40>(v17078)
  t728 = extract<39:32>(v17078)
  t729 = extract<31:24>(v17078)
  t730 = extract<23:16>(v17078)
  t731 = extract<15:8>(v17078)
  t732 = extract<63:56>(v17163)
  t733 = extract<55:48>(v17163)
  t734 = extract<47:40>(v17163)
  t735 = extract<39:32>(v17163)
  t736 = extract<31:24>(v17163)
  t737 = extract<23:16>(v17163)
  t738 = extract<15:8>(v17163)
  t739 = extract<63:56>(v17252)
  t740 = extract<55:48>(v17252)
  t741 = extract<47:40>(v17252)
  t742 = extract<39:32>(v17252)
  t743 = extract<31:24>(v17252)
  t744 = extract<23:16>(v17252)
  t745 = extract<15:8>(v17252)
  t746 = extract<63:56>(v17848)
  t747 = extract<55:48>(v17848)
  t748 = extract<47:40>(v17848)
  t749 = extract<39:32>(v17848)
  t750 = extract<31:24>(v17848)
  t751 = extract<23:16>(v17848)
  t752 = extract<15:8>(v17848)
  t753 = extract<63:56>(v18366)
  t754 = extract<55:48>(v18366)
  t755 = extract<47:40>(v18366)
  t756 = extract<39:32>(v18366)
  t757 = extract<31:24>(v18366)
  t758 = extract<23:16>(v18366)
  t759 = extract<15:8>(v18366)
  t760 = extract<63:56>(v18419)
  t761 = extract<55:48>(v18419)
  t762 = extract<47:40>(v18419)
  t763 = extract<39:32>(v18419)
  t764 = extract<31:24>(v18419)
  t765 = extract<23:16>(v18419)
  t766 = extract<15:8>(v18419)
  t767 = extract<63:56>(v18613)
  t768 = extract<55:48>(v18613)
  t769 = extract<47:40>(v18613)
  t770 = extract<39:32>(v18613)
  t771 = extract<31:24>(v18613)
  t772 = extract<23:16>(v18613)
  t773 = extract<15:8>(v18613)
  t774 = extract<63:56>(v23341)
  t775 = extract<55:48>(v23341)
  t776 = extract<47:40>(v23341)
  t777 = extract<39:32>(v23341)
  t778 = extract<31:24>(v23341)
  t779 = extract<23:16>(v23341)
  t780 = extract<15:8>(v23341)
  t781 = extract<63:56>(v23879)
  t782 = extract<55:48>(v23879)
  t783 = extract<47:40>(v23879)
  t784 = extract<39:32>(v23879)
  t785 = extract<31:24>(v23879)
  t786 = extract<23:16>(v23879)
  t787 = extract<15:8>(v23879)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18103cef7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b37be5: mov rbp, rsp
    rbp = v2770;

    // 0x180b37bef: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180b37bf7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180b37bff: lea eax, [rdx + 0x40]
    rax = t1;

    // 0x180b37c02: and eax, 0xffffff
    rax = t2;

    // 0x180b37c07: mov rcx, rdx
    rcx = v2794;

    // 0x180b37c0a: mov rdi, rdx
    rdi = v2794;

    // 0x180b37c14: shr rcx, 0x18
    rcx = t3;

    // 0x180b37c1d: setb dl
    rdx = t4;

    // 0x180b37c20: add ecx, edx
    rcx = t5;

    // 0x180b37c22: mov rsi, rcx
    rsi = v2847;

    // 0x180b37c25: shl rsi, 0x18
    rsi = t6;

    // 0x180b37c29: or rax, rsi
    rax = t7;

    // 0x180b37c2c: mov rsi, rdi
    rsi = v2809;

    // 0x180b37c2f: shr rsi, 0x30
    rsi = t8;

    // 0x180b37c3b: sete dil
    rdi = t9;

    // 0x180b37c3f: and edi, edx
    rdi = t10;

    // 0x180b37c41: add edi, esi
    rdi = t11;

    // 0x180b37c43: shl rdi, 0x30
    rdi = t12;

    // 0x180b37c51: and r8, rax
    r8 = t13;

    // 0x180b37c54: or r8, rdi
    r8 = t14;

    // 0x180b37c57: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b37c71: mov r15, rcx
    r15 = v2955;

    // 0x180b37c8d: mov rax, rcx
    rax = v2987;

    // 0x180b37cc5: or r10, rax
    r10 = v2989;

    // 0x180b37ccf: sub r9, r8
    r9 = t15;

    // 0x180b37cdc: mov rax, rbx
    rax = v2792;

    // 0x180b37cdf: xor rbx, r11
    rbx = t16;

    // 0x180b37ce2: imul rbx, r11
    rbx = t17;

    // 0x180b37ce6: mov rcx, rbx
    rcx = v3085;

    // 0x180b37ce9: shr rcx, 0x3c
    rcx = t18;

    // 0x180b37ced: mov rdi, rbx
    rdi = v3085;

    // 0x180b37cf0: shr rdi, 0x20
    rdi = t19;

    // 0x180b37cf4: shr rdi, cl
    rdi = t20;

    // 0x180b37cf7: imul r9, r10
    r9 = v3066;

    // 0x180b37cfb: xor rdi, rbx
    rdi = t21;

    // 0x180b37cfe: imul rdi, r11
    rdi = t22;

    // 0x180b37d0c: mov r11, rax
    r11 = v3076;

    // 0x180b37d0f: xor r11, r10
    r11 = t23;

    // 0x180b37d12: imul r11, r10
    r11 = t24;

    // 0x180b37d16: mov rcx, r11
    rcx = v3140;

    // 0x180b37d19: shr rcx, 0x3c
    rcx = t25;

    // 0x180b37d1d: mov rbx, r11
    rbx = v3140;

    // 0x180b37d20: shr rbx, 0x20
    rbx = t26;

    // 0x180b37d24: shr rbx, cl
    rbx = t27;

    // 0x180b37d27: xor rbx, r11
    rbx = t28;

    // 0x180b37d2a: imul rbx, r10
    rbx = t29;

    // 0x180b37d2e: xor rbx, rdi
    rbx = t30;

    // 0x180b37d3b: xor r10, rbx
    r10 = t31;

    // 0x180b37d48: mov rbx, rax
    rbx = v3076;

    // 0x180b37d4b: xor rbx, r11
    rbx = t32;

    // 0x180b37d4e: imul rbx, r11
    rbx = t33;

    // 0x180b37d52: mov rcx, rbx
    rcx = v3207;

    // 0x180b37d55: shr rcx, 0x3c
    rcx = t34;

    // 0x180b37d59: mov r14, rbx
    r14 = v3207;

    // 0x180b37d5c: shr r14, 0x20
    r14 = t35;

    // 0x180b37d60: shr r14, cl
    r14 = t36;

    // 0x180b37d63: xor r14, rbx
    r14 = t37;

    // 0x180b37d66: imul r14, r11
    r14 = t38;

    // 0x180b37d6a: xor r14, rdi
    r14 = t39;

    // 0x180b37d77: xor rcx, r14
    rcx = t40;

    // 0x180b37d7c: or rcx, r10
    rcx = t41;

    // 0x180b37d7f: sete bl
    rbx = t42;

    // 0x180b37d8c: mov r11, rax
    r11 = v3076;

    // 0x180b37d8f: mov rsi, rax
    rsi = v3076;

    // 0x180b37d96: xor r11, r10
    r11 = t43;

    // 0x180b37d99: imul r11, r10
    r11 = t44;

    // 0x180b37d9d: mov rcx, r11
    rcx = v3303;

    // 0x180b37da0: shr rcx, 0x3c
    rcx = t45;

    // 0x180b37da4: mov r14, r11
    r14 = v3303;

    // 0x180b37da7: shr r14, 0x20
    r14 = t46;

    // 0x180b37dab: shr r14, cl
    r14 = t47;

    // 0x180b37dae: xor r14, r11
    r14 = t48;

    // 0x180b37db1: imul r14, r10
    r14 = t49;

    // 0x180b37db5: xor r14, rdi
    r14 = t50;

    // 0x180b37dca: sete cl
    rcx = t51;

    // 0x180b37dcd: and ecx, ebx
    rcx = t52;

    // 0x180b37dcf: mov rdx, rcx
    rdx = v3365;

    // 0x180b37de6: imul rax, rsi
    rax = t53;

    // 0x180b37df8: imul rcx, rdx
    rcx = t54;

    // 0x180b37dfc: add rcx, qword ptr [r12 + 0x50]
    rcx = t55;

    // 0x180b37e08: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180b37e0d: add rcx, rax
    rcx = t56;

    // 0x180b37e1e: mov rsi, r13
    rsi = v2936;

    // 0x180b37e38: mov rdx, r11
    rdx = v3483;

    // 0x180b37e42: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x180b37e4d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b37e59: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b37e62: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b37e6e: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b37e7a: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180b37e82: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b37ea0: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180b37eaf: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180b37edc: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180b37eeb: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180b37f2a: mov rax, r11
    rax = v3563;

    // 0x180b37f30: mov r9, r8
    r9 = v3712;

    // 0x180b37f43: mov r9, r15
    r9 = v2957;

    // 0x180b37f46: or r9, rdx
    r9 = v3485;

    // 0x180b37f50: add rcx, r10
    rcx = v3753;

    // 0x180b37f60: mov r10, r8
    r10 = v3712;

    // 0x180b37f7a: add r11, rbx
    r11 = v3802;

    // 0x180b37f8a: mov rbx, r8
    rbx = v3712;

    // 0x180b37fa4: add r10, r14
    r10 = v3851;

    // 0x180b37fd8: mov r13, r14
    r13 = v3907;

    // 0x180b3801f: mov rdx, r13
    rdx = v3915;

    // 0x180b38051: mov r15, r8
    r15 = v3712;

    // 0x180b3806b: add r11, r12
    r11 = v4058;

    // 0x180b38096: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3591;

    // 0x180b380d4: add rcx, r10
    rcx = v4167;

    // 0x180b380f6: mov r11, qword ptr [rbp - 0x10]
    r11 = v2987;

    // 0x180b380fa: imul rdx, r11
    rdx = v4200;

    // 0x180b3810b: mov rcx, rax
    rcx = v3710;

    // 0x180b38127: mov rax, qword ptr [rbp - 0x98]
    rax = v3483;

    // 0x180b38160: mov r13, rsi
    r13 = v3457;

    // 0x180b38166: mov r12, qword ptr [rbp - 0x20]
    r12 = v3019;

    // 0x180b3816a: imul r9, r12
    r9 = v4294;

    // 0x180b38181: imul rcx, r11
    rcx = v4337;

    // 0x180b3818f: mov r8, rdx
    r8 = v4273;

    // 0x180b381b6: add r9, r8
    r9 = v4419;

    // 0x180b381bd: mov rdx, rax
    rdx = v4267;

    // 0x180b381c4: mov rcx, rax
    rcx = v4441;

    // 0x180b381e7: add r10, rcx
    r10 = v4495;

    // 0x180b381f4: mov r9, qword ptr [rbp - 0x28]
    r9 = v3076;

    // 0x180b381f8: xor r9, r8
    r9 = t57;

    // 0x180b381fb: imul r9, r8
    r9 = t58;

    // 0x180b381ff: mov rcx, r9
    rcx = v4522;

    // 0x180b38202: shr rcx, 0x3c
    rcx = t59;

    // 0x180b38206: mov r11, r9
    r11 = v4522;

    // 0x180b38209: shr r11, 0x20
    r11 = t60;

    // 0x180b3820d: shr r11, cl
    r11 = t61;

    // 0x180b38210: xor r11, r9
    r11 = t62;

    // 0x180b38213: imul r11, r8
    r11 = t63;

    // 0x180b38217: xor r11, rdi
    r11 = t64;

    // 0x180b38224: add rdi, r11
    rdi = t65;

    // 0x180b38231: mov rbx, rax
    rbx = v4441;

    // 0x180b38234: xor rbx, r11
    rbx = v4579;

    // 0x180b3823b: mov rcx, rbx
    rcx = v4590;

    // 0x180b38242: mov r9, rbx
    r9 = v4590;

    // 0x180b38256: mov r15, rax
    r15 = v4441;

    // 0x180b38259: mov rsi, rax
    rsi = v4441;

    // 0x180b3825c: xor r15, r14
    r15 = v4619;

    // 0x180b38263: mov rcx, r15
    rcx = v4632;

    // 0x180b3826a: mov r8, r15
    r8 = v4632;

    // 0x180b3829c: mov rbx, rax
    rbx = v4441;

    // 0x180b3829f: xor rbx, r9
    rbx = v4699;

    // 0x180b382a6: mov rcx, rbx
    rcx = v4710;

    // 0x180b382ad: mov r14, rbx
    r14 = v4710;

    // 0x180b382d2: mov r15, rdx
    r15 = v4439;

    // 0x180b382d5: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t66;

    // 0x180b382dd: mov rdx, r12
    rdx = v4321;

    // 0x180b382ef: sub r9, rdi
    r9 = t67;

    // 0x180b382fc: imul r9, rax
    r9 = v4789;

    // 0x180b38312: mov r11, rsi
    r11 = v4623;

    // 0x180b38315: xor r11, rax
    r11 = v4830;

    // 0x180b3831c: mov rcx, r11
    rcx = v4841;

    // 0x180b38323: mov r14, r11
    r14 = v4841;

    // 0x180b38351: mov rbx, rcx
    rbx = v4904;

    // 0x180b38365: mov r11, rsi
    r11 = v4623;

    // 0x180b38368: xor r11, rax
    r11 = v4924;

    // 0x180b3836f: mov rcx, r11
    rcx = v4935;

    // 0x180b38376: mov rdx, r11
    rdx = v4935;

    // 0x180b38391: add r9, rdi
    r9 = t68;

    // 0x180b38394: mov rcx, rdx
    rcx = v4975;

    // 0x180b38397: sub rcx, r9
    rcx = t69;

    // 0x180b383a4: add r12, rcx
    r12 = t70;

    // 0x180b383b1: mov r11, rsi
    r11 = v4623;

    // 0x180b383b4: xor r11, r8
    r11 = v5021;

    // 0x180b383bb: mov rcx, r11
    rcx = v5032;

    // 0x180b383c2: mov rdi, r11
    rdi = v5032;

    // 0x180b383d0: add r12, r9
    r12 = v4993;

    // 0x180b383e4: mov r11, rsi
    r11 = v4623;

    // 0x180b383e7: xor r11, r8
    r11 = v5084;

    // 0x180b383ee: mov rcx, r11
    rcx = v5095;

    // 0x180b383f5: mov r9, r11
    r9 = v5095;

    // 0x180b38413: mov r11, rsi
    r11 = v4623;

    // 0x180b38416: xor r11, r8
    r11 = v5142;

    // 0x180b3841d: mov rcx, r11
    rcx = v5153;

    // 0x180b38424: mov rbx, r11
    rbx = v5153;

    // 0x180b38452: mov rax, qword ptr [rbp - 0x10]
    rax = v2987;

    // 0x180b38458: mov r8, r13
    r8 = v4311;

    // 0x180b38468: sub r13, r12
    r13 = t71;

    // 0x180b38475: imul r13, rdx
    r13 = v5233;

    // 0x180b3848f: mov rdi, rsi
    rdi = v4623;

    // 0x180b38492: xor rdi, rdx
    rdi = v5274;

    // 0x180b38499: mov rcx, rdi
    rcx = v5296;

    // 0x180b384a0: mov r11, rdi
    r11 = v5296;

    // 0x180b384d2: mov r10, rdx
    r10 = v5364;

    // 0x180b384df: xor rsi, rdx
    rsi = v5368;

    // 0x180b384e6: mov rcx, rsi
    rcx = v5377;

    // 0x180b384ed: mov r11, rsi
    r11 = v5377;

    // 0x180b384fd: mov rax, r10
    rax = v5408;

    // 0x180b38515: mov r9, r11
    r9 = v5439;

    // 0x180b38518: sub r9, r12
    r9 = t72;

    // 0x180b3851b: sub r9, r13
    r9 = t73;

    // 0x180b38528: mov r11, rdi
    r11 = v5362;

    // 0x180b3852b: xor r11, r10
    r11 = v5475;

    // 0x180b38532: mov rcx, r11
    rcx = v5486;

    // 0x180b38539: mov rsi, r11
    rsi = v5486;

    // 0x180b3854d: add rdx, r9
    rdx = t74;

    // 0x180b38561: mov r10, rdi
    r10 = v5362;

    // 0x180b38564: xor r10, r9
    r10 = v5536;

    // 0x180b3856b: mov rcx, r10
    rcx = v5547;

    // 0x180b38572: mov r11, r10
    r11 = v5547;

    // 0x180b38587: mov rcx, r8
    rcx = v5222;

    // 0x180b38598: lea r8, [rdx + r13]
    r8 = v5254;

    // 0x180b3859c: add r8, r12
    r8 = t75;

    // 0x180b385a9: sub r9, r8
    r9 = t76;

    // 0x180b385d7: mov r11, rdi
    r11 = v5362;

    // 0x180b385da: xor r11, r10
    r11 = v5684;

    // 0x180b385e1: mov rcx, r11
    rcx = v5695;

    // 0x180b385e8: mov r14, r11
    r14 = v5695;

    // 0x180b3861f: mov r11, rdi
    r11 = v5362;

    // 0x180b38622: xor r11, r10
    r11 = v5772;

    // 0x180b38629: mov rcx, r11
    rcx = v5783;

    // 0x180b38630: mov r14, r11
    r14 = v5783;

    // 0x180b3866e: mov r14, rdi
    r14 = v5362;

    // 0x180b38671: xor r14, r11
    r14 = v5874;

    // 0x180b38678: mov rcx, r14
    rcx = v5885;

    // 0x180b3867f: mov r15, r14
    r15 = v5885;

    // 0x180b38693: sub r15, r12
    r15 = t77;

    // 0x180b38696: sub r15, r13
    r15 = t78;

    // 0x180b38699: sub r15, rdx
    r15 = v5940;

    // 0x180b3869c: sub r15, r9
    r15 = v5948;

    // 0x180b386a9: add rax, r15
    rax = t79;

    // 0x180b386ac: add r8, qword ptr [rbp - 0xd0]
    r8 = t80;

    // 0x180b386b3: add r8, r9
    r8 = v5974;

    // 0x180b386c0: mov r9, rcx
    r9 = v5992;

    // 0x180b386c3: add r8, rax
    r8 = v5982;

    // 0x180b386db: mov r15, qword ptr [rbp - 0x150]
    r15 = v3511;

    // 0x180b386e2: imul rcx, r15
    rcx = t81;

    // 0x180b386f8: mov r10, qword ptr [rbp - 0x40]
    r10 = v3044;

    // 0x180b386fc: or r10, rdx
    r10 = v6047;

    // 0x180b386ff: mov rbx, r10
    rbx = v6067;

    // 0x180b38702: mov r13, qword ptr [rbp - 0x88]
    r13 = v5241;

    // 0x180b38709: or rbx, r13
    rbx = v6076;

    // 0x180b3870c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4904;

    // 0x180b38713: or rbx, rdx
    rbx = v6078;

    // 0x180b3871d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5408;

    // 0x180b38721: or rbx, r8
    rbx = v6087;

    // 0x180b38724: mov r11, rbx
    r11 = v6107;

    // 0x180b38727: imul r11, r15
    r11 = v6028;

    // 0x180b38735: imul rsi, r11
    rsi = t82;

    // 0x180b38739: add rsi, rcx
    rsi = t83;

    // 0x180b3873c: imul r11, rax
    r11 = t84;

    // 0x180b3874a: imul rax, r15
    rax = t85;

    // 0x180b3874e: add r11, rax
    r11 = t86;

    // 0x180b38751: mov rax, r9
    rax = v6003;

    // 0x180b38754: mov r12, r9
    r12 = v6003;

    // 0x180b38757: mov r9, qword ptr [rbp - 0x20]
    r9 = v5644;

    // 0x180b3875b: or rax, r9
    rax = v6156;

    // 0x180b38766: add r11, rsi
    r11 = v6126;

    // 0x180b38770: mov r11, qword ptr [rbp - 0x30]
    r11 = v3524;

    // 0x180b38774: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4623;

    // 0x180b38778: sub r11, rsi
    r11 = v6199;

    // 0x180b3877b: or r10, rdx
    r10 = v6085;

    // 0x180b3877e: mov rcx, r10
    rcx = v6211;

    // 0x180b387b2: sub rax, rsi
    rax = v6254;

    // 0x180b387b5: sub rax, rcx
    rax = v6273;

    // 0x180b387b8: imul rax, r13
    rax = v6281;

    // 0x180b387bc: mov rdx, r13
    rdx = v6076;

    // 0x180b387bf: add rax, rcx
    rax = v6289;

    // 0x180b387c2: or r8, r9
    r8 = v6156;

    // 0x180b387c5: mov r14, r8
    r14 = v6303;

    // 0x180b387cc: sub r11, rax
    r11 = t87;

    // 0x180b387cf: add rax, rsi
    rax = v6295;

    // 0x180b387dc: mov r9, rdi
    r9 = v5362;

    // 0x180b387df: xor r9, r8
    r9 = v6339;

    // 0x180b387e6: mov rcx, r9
    rcx = v6350;

    // 0x180b387ed: mov rsi, r9
    rsi = v6350;

    // 0x180b387fb: add r11, rax
    r11 = v6331;

    // 0x180b3880f: xor rdi, rax
    rdi = v6402;

    // 0x180b38816: mov rcx, rdi
    rcx = v6411;

    // 0x180b3881d: mov r8, rdi
    r8 = v6411;

    // 0x180b38854: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3604;

    // 0x180b3885b: mov r8, rsi
    r8 = v6494;

    // 0x180b38868: and r8, r9
    r8 = t88;

    // 0x180b3886b: mov rdi, rax
    rdi = v6469;

    // 0x180b38871: lea r14, [rax + rsi]
    r14 = t89;

    // 0x180b3887c: and r14, r9
    r14 = t90;

    // 0x180b38886: mov r9, rsi
    r9 = v6494;

    // 0x180b38889: shr r9, 0x23
    r9 = t91;

    // 0x180b38894: mov rsi, rax
    rsi = v6469;

    // 0x180b388a1: adc r13d, r9d
    r13 = t92;

    // 0x180b388ab: shl r13, 0x23
    r13 = t93;

    // 0x180b388af: or r13, r14
    r13 = t94;

    // 0x180b388b9: shr r13, cl
    r13 = t95;

    // 0x180b388bc: sub r13, r11
    r13 = t96;

    // 0x180b388bf: mov r9, r12
    r9 = v6154;

    // 0x180b388c6: add r13, r11
    r13 = v6383;

    // 0x180b388c9: mov r12, r10
    r12 = v6211;

    // 0x180b388cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v3436;

    // 0x180b388d4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3394;

    // 0x180b388d8: sub rcx, r12
    rcx = v6668;

    // 0x180b388db: mov r14, qword ptr [rbp - 0x160]
    r14 = v4112;

    // 0x180b388e2: add r14, rcx
    r14 = v6670;

    // 0x180b388e5: imul r14, rdx
    r14 = v6680;

    // 0x180b388e9: sub r11, r12
    r11 = v6662;

    // 0x180b388ec: sub r11, r14
    r11 = t97;

    // 0x180b388f9: imul r8, r15
    r8 = t98;

    // 0x180b388fd: add r8, rcx
    r8 = t99;

    // 0x180b3890d: imul rcx, qword ptr [rbp - 0x28]
    rcx = t100;

    // 0x180b38916: sub r8, r14
    r8 = t101;

    // 0x180b38919: add r12, rcx
    r12 = v6731;

    // 0x180b3891c: add r12, r14
    r12 = t102;

    // 0x180b3891f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6303;

    // 0x180b38927: sub r8, r11
    r8 = v6746;

    // 0x180b3892a: add r12, r11
    r12 = v6762;

    // 0x180b38931: add r12, r8
    r12 = v6784;

    // 0x180b38934: mov r14, qword ptr [rbp - 0x48]
    r14 = v3537;

    // 0x180b38938: mov r15, qword ptr [rbp - 0x170]
    r15 = v3695;

    // 0x180b3893f: sub r14, r15
    r14 = v6804;

    // 0x180b38946: add r15, r10
    r15 = v6816;

    // 0x180b38949: mov r8, qword ptr [rbp - 0x58]
    r8 = v4623;

    // 0x180b3894d: mov r11, r8
    r11 = v6828;

    // 0x180b38950: sub r11, r15
    r11 = v6830;

    // 0x180b38957: add r10, r11
    r10 = v6840;

    // 0x180b3895a: sub r14, r10
    r14 = v6808;

    // 0x180b38961: add rax, r8
    rax = v6469;

    // 0x180b3897a: add r11, r15
    r11 = v6820;

    // 0x180b38981: sub rax, r11
    rax = v6874;

    // 0x180b38984: add rax, rsi
    rax = v6912;

    // 0x180b38987: sub rax, r14
    rax = v6920;

    // 0x180b3898a: add r11, r14
    r11 = v6860;

    // 0x180b38998: add r11, rax
    r11 = v6955;

    // 0x180b389a5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3550;

    // 0x180b389a9: imul rax, rsi
    rax = t103;

    // 0x180b389ad: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3878;

    // 0x180b389b4: lea r14, [rdi + rsi]
    r14 = t104;

    // 0x180b389b8: add rax, rdi
    rax = t105;

    // 0x180b389bb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3710;

    // 0x180b389bf: sub r14, rcx
    r14 = t106;

    // 0x180b389c2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6047;

    // 0x180b389c6: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2955;

    // 0x180b389d1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5408;

    // 0x180b389d5: or rsi, rdx
    rsi = v6999;

    // 0x180b389e0: sub rax, rcx
    rax = t107;

    // 0x180b389e3: sub rax, r14
    rax = v7041;

    // 0x180b389eb: mov r10, qword ptr [rbp - 0x70]
    r10 = v3915;

    // 0x180b389ef: add r14, r10
    r14 = v7061;

    // 0x180b389f2: add r14, rax
    r14 = v7063;

    // 0x180b389f5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3076;

    // 0x180b389f9: imul rbx, rdi
    rbx = v7079;

    // 0x180b389fd: mov rax, rbx
    rax = v7081;

    // 0x180b38a0a: imul rbx, rcx
    rbx = t108;

    // 0x180b38a1c: add rcx, qword ptr [rbp - 0x78]
    rcx = t109;

    // 0x180b38a2a: add rsi, rcx
    rsi = t110;

    // 0x180b38a37: imul rax, r8
    rax = t111;

    // 0x180b38a3b: mov rcx, rdi
    rcx = v7079;

    // 0x180b38a3e: imul rcx, r8
    rcx = t112;

    // 0x180b38a42: add rsi, rbx
    rsi = t113;

    // 0x180b38a45: add rcx, rbx
    rcx = t114;

    // 0x180b38a48: add rax, qword ptr [rbp - 0x38]
    rax = t115;

    // 0x180b38a51: add rax, rsi
    rax = v7148;

    // 0x180b38a54: sub rcx, rsi
    rcx = v7140;

    // 0x180b38a5b: mov r8, rcx
    r8 = v7176;

    // 0x180b38a68: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4185;

    // 0x180b38a6f: mov rdi, rbx
    rdi = v7184;

    // 0x180b38a72: xor rdi, rdx
    rdi = v7182;

    // 0x180b38a79: mov rcx, rdi
    rcx = v7195;

    // 0x180b38a80: mov rsi, rdi
    rsi = v7195;

    // 0x180b38a8a: add r8, rax
    r8 = v7160;

    // 0x180b38aa2: mov rdi, rbx
    rdi = v7184;

    // 0x180b38aa5: xor rdi, rdx
    rdi = v7254;

    // 0x180b38aac: mov rcx, rdi
    rcx = v7265;

    // 0x180b38ab3: mov rax, rdi
    rax = v7265;

    // 0x180b38ade: mov r8, rbx
    r8 = v7184;

    // 0x180b38ae1: xor r8, rdi
    r8 = v7321;

    // 0x180b38ae8: mov rcx, r8
    rcx = v7332;

    // 0x180b38aef: mov rsi, r8
    rsi = v7332;

    // 0x180b38b0d: mov r8, rbx
    r8 = v7184;

    // 0x180b38b10: xor r8, rdi
    r8 = v7379;

    // 0x180b38b17: mov rcx, r8
    rcx = v7390;

    // 0x180b38b1e: mov r9, r8
    r9 = v7390;

    // 0x180b38b4f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4273;

    // 0x180b38b56: mov r9, rdx
    r9 = v7462;

    // 0x180b38b5c: sub r10, rdx
    r10 = v7061;

    // 0x180b38b6a: mov rcx, rbx
    rcx = v7184;

    // 0x180b38b6d: mov r8, rbx
    r8 = v7184;

    // 0x180b38b74: mov r10, rbx
    r10 = v7184;

    // 0x180b38b7b: mov rax, rbx
    rax = v7184;

    // 0x180b38bdf: mov rax, qword ptr [rbp - 0x120]
    rax = v6005;

    // 0x180b38be6: lea rax, [rcx + rax + 0x10e76]
    rax = t116;

    // 0x180b38bee: mov rcx, qword ptr [rbp - 0x188]
    rcx = v2673;

    // 0x180b38bf8: mov rax, qword ptr [rbp - 0x108]
    rax = v6180;

    // 0x180b38c12: mov r12, rcx
    r12 = v7721;

    // 0x180b38c20: seta al
    rax = t117;

    // 0x180b38c59: imul rax, qword ptr [rbp - 0x70]
    rax = v7474;

    // 0x180b38c5e: mov r8, qword ptr [rbp - 0x198]
    r8 = v3578;

    // 0x180b38c65: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6516;

    // 0x180b38c6c: lea rdx, [rcx + r8]
    rdx = t118;

    // 0x180b38c70: or rcx, r8
    rcx = t119;

    // 0x180b38c73: mov rsi, rdx
    rsi = v7933;

    // 0x180b38c76: sub rdx, rcx
    rdx = t120;

    // 0x180b38c79: mov r15, qword ptr [rbp - 0x30]
    r15 = v6303;

    // 0x180b38c7d: mov r13, qword ptr [rbp - 0x18]
    r13 = v6999;

    // 0x180b38c81: or r13, r15
    r13 = v7952;

    // 0x180b38c84: mov rcx, r9
    rcx = v7466;

    // 0x180b38c8a: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3565;

    // 0x180b38c91: add r10, rcx
    r10 = t121;

    // 0x180b38ca2: and rsi, r11
    rsi = t122;

    // 0x180b38ca5: mov rdi, r8
    rdi = v7929;

    // 0x180b38cac: mov r14, qword ptr [rbp - 0x100]
    r14 = v6587;

    // 0x180b38cb3: mov ebx, r14d
    rbx = t92;

    // 0x180b38cb6: or ebx, edi
    rbx = t123;

    // 0x180b38cbf: adc r14d, edi
    r14 = t124;

    // 0x180b38cc2: and rdx, r11
    rdx = t125;

    // 0x180b38cc8: sbb r14d, ebx
    r14 = t126;

    // 0x180b38ccb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7224;

    // 0x180b38cd7: sub rcx, r10
    rcx = v7965;

    // 0x180b38cda: add rcx, rdx
    rcx = t127;

    // 0x180b38cdd: shl r14, 0x23
    r14 = t128;

    // 0x180b38ce1: add rcx, r14
    rcx = t129;

    // 0x180b38ce4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4273;

    // 0x180b38ceb: add rax, r14
    rax = v7925;

    // 0x180b38cee: add rax, r10
    rax = v8104;

    // 0x180b38cf1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6646;

    // 0x180b38cfc: add rax, rcx
    rax = v8112;

    // 0x180b38cff: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3604;

    // 0x180b38d06: lea rcx, [rdi + 0x20]
    rcx = t130;

    // 0x180b38d0a: and rcx, r11
    rcx = t131;

    // 0x180b38d0d: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v2794;

    // 0x180b38d14: sub rdx, r14
    rdx = v8145;

    // 0x180b38d17: mov r11, qword ptr [rbp - 0x50]
    r11 = v7019;

    // 0x180b38d23: mov r10, qword ptr [rbp - 0x110]
    r10 = v6549;

    // 0x180b38d2a: adc r10d, 0
    r10 = t132;

    // 0x180b38d36: shl r10, 0x23
    r10 = t133;

    // 0x180b38d3a: or r10, rcx
    r10 = t134;

    // 0x180b38d47: imul rax, r10
    rax = t135;

    // 0x180b38d4b: sub r9, rdx
    r9 = v7466;

    // 0x180b38d4e: add rax, r9
    rax = v8207;

    // 0x180b38d51: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5644;

    // 0x180b38d59: sub r9, rax
    r9 = v8211;

    // 0x180b38d5c: add r9, qword ptr [rbp - 0x118]
    r9 = v6613;

    // 0x180b38d63: add rdx, r14
    rdx = v8102;

    // 0x180b38d66: add rdx, rax
    rdx = v8229;

    // 0x180b38d6d: add rdx, r9
    rdx = v8265;

    // 0x180b38d78: mov rax, qword ptr [rbp - 0x78]
    rax = v3394;

    // 0x180b38d7c: add rax, r8
    rax = t136;

    // 0x180b38d7f: mov rdx, r15
    rdx = v7952;

    // 0x180b38d82: or rdx, qword ptr [rbp - 0x130]
    rdx = v6087;

    // 0x180b38d89: or rdx, rsi
    rdx = v8300;

    // 0x180b38d8c: mov r9, rsi
    r9 = v8120;

    // 0x180b38d8f: imul rdx, rax
    rdx = v8290;

    // 0x180b38d93: add rdx, qword ptr [rbp - 0x38]
    rdx = t137;

    // 0x180b38d9f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3591;

    // 0x180b38da6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4185;

    // 0x180b38dad: sub rcx, rax
    rcx = v8339;

    // 0x180b38db4: add rcx, rax
    rcx = v8341;

    // 0x180b38dc1: mov rdx, r14
    rdx = v8102;

    // 0x180b38dc8: sub rax, rcx
    rax = v8367;

    // 0x180b38dcf: sub rdx, rcx
    rdx = v8365;

    // 0x180b38dd2: sub rdx, rax
    rdx = v8383;

    // 0x180b38dd5: add rax, rcx
    rax = v8355;

    // 0x180b38ddc: add rax, rdx
    rax = v8407;

    // 0x180b38de7: mov rax, rdi
    rax = v8134;

    // 0x180b38dea: sub rax, qword ptr [rbp - 0x68]
    rax = t138;

    // 0x180b38dee: sub rax, qword ptr [rbp - 0x128]
    rax = t139;

    // 0x180b38df5: mov rcx, rax
    rcx = v8440;

    // 0x180b38e02: add rax, rcx
    rax = t140;

    // 0x180b38e05: mov r15, r13
    r15 = v7956;

    // 0x180b38e08: or r15, rsi
    r15 = v8120;

    // 0x180b38e0f: add r15, qword ptr [rbp - 0x138]
    r15 = v6254;

    // 0x180b38e20: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3630;

    // 0x180b38e27: sub r8, rcx
    r8 = v8485;

    // 0x180b38e2f: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3617;

    // 0x180b38e36: sbb rdx, rsi
    rdx = v8497;

    // 0x180b38e39: mov rax, qword ptr [rbp - 0x140]
    rax = v6034;

    // 0x180b38e4c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3483;

    // 0x180b38e53: mov r10, qword ptr [rbp - 0x60]
    r10 = v5222;

    // 0x180b38e5a: or r10, rax
    r10 = v8518;

    // 0x180b38e5d: mov r11, r10
    r11 = v8536;

    // 0x180b38e6c: mov r10, qword ptr [rbp - 0x158]
    r10 = v5759;

    // 0x180b38e76: mov r14, qword ptr [rbp - 0x10]
    r14 = v5408;

    // 0x180b38e7a: or r11, r14
    r11 = v8572;

    // 0x180b38e7d: or r10, r11
    r10 = v8574;

    // 0x180b38e84: mov rdi, rdx
    rdi = v8588;

    // 0x180b38e87: mov rax, r10
    rax = v8581;

    // 0x180b38e8d: add rdx, rdi
    rdx = v8592;

    // 0x180b38e90: add rax, rcx
    rax = v8483;

    // 0x180b38eae: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4623;

    // 0x180b38eb2: mov rax, rdx
    rax = v8658;

    // 0x180b38eb5: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3643;

    // 0x180b38ebc: sub rax, rcx
    rax = v8660;

    // 0x180b38ebf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6158;

    // 0x180b38ec7: add rax, rcx
    rax = v8662;

    // 0x180b38ed2: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3656;

    // 0x180b38ed9: sub rdx, rax
    rdx = t141;

    // 0x180b38ee0: add rdx, rax
    rdx = v8697;

    // 0x180b38ef5: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3682;

    // 0x180b38efc: sub rdx, rcx
    rdx = v8734;

    // 0x180b38f04: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3669;

    // 0x180b38f0b: sbb rax, rsi
    rax = v8746;

    // 0x180b38f12: mov rdi, rax
    rdi = v8756;

    // 0x180b38f15: mov rax, r10
    rax = v8581;

    // 0x180b38f1b: add rdx, rdi
    rdx = v8760;

    // 0x180b38f1e: add rax, rcx
    rax = v8732;

    // 0x180b38f45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4904;

    // 0x180b38f50: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5439;

    // 0x180b38f57: sub rdx, rax
    rdx = v8831;

    // 0x180b38f6b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3498;

    // 0x180b38f72: add rax, rsi
    rax = v8855;

    // 0x180b38f75: add rax, rcx
    rax = v8857;

    // 0x180b38f96: add rdx, rcx
    rdx = v8885;

    // 0x180b38fe4: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t142;

    // 0x180b38ff6: add rax, rcx
    rax = t143;

    // 0x180b38ff9: imul rax, qword ptr [rbp - 0x190]
    rax = v8971;

    // 0x180b39001: sub rcx, rax
    rcx = t144;

    // 0x180b3900e: add r10, rcx
    r10 = t145;

    // 0x180b39015: sub rcx, r10
    rcx = v8983;

    // 0x180b39022: add rdx, rcx
    rdx = t146;

    // 0x180b39025: imul rdx, qword ptr [rbp - 0x88]
    rdx = v9015;

    // 0x180b3902d: sub rcx, rdx
    rcx = t147;

    // 0x180b3903a: add rsi, rcx
    rsi = t148;

    // 0x180b39041: sub rcx, rsi
    rcx = v9027;

    // 0x180b3904e: add rdi, rcx
    rdi = t149;

    // 0x180b39055: sub rcx, rdi
    rcx = v9049;

    // 0x180b39062: add r8, rcx
    r8 = t150;

    // 0x180b39069: add rax, qword ptr [rbp - 0x1e0]
    rax = t151;

    // 0x180b39070: add rax, r10
    rax = v9093;

    // 0x180b39073: add rax, rdx
    rax = t152;

    // 0x180b39076: add rax, rsi
    rax = v9109;

    // 0x180b39079: add rax, qword ptr [r12]
    rax = t153;

    // 0x180b3907d: add rax, rdi
    rax = v9125;

    // 0x180b3908a: add rcx, rax
    rcx = t154;

    // 0x180b3908d: add rcx, r8
    rcx = v9143;

    // 0x180b39097: pop rbp
    rbp = v2057;

    // 0x1803cb775: mov rsp, r12
    rsp = v7780;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7734;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6652;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6796;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6959;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7071;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8058;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8126;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8269;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8320;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8411;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8473;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8678;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8711;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180006dfe: mov rsi, r8
    rsi = v9191;

    // 0x180006e01: mov r10, rdx
    r10 = v9201;

    // 0x180006e04: mov r11, rcx
    r11 = v9199;

    // 0x180006e25: mov r8, r10
    r8 = v9369;

    // 0x180006e2c: mov r14, r8
    r14 = v9381;

    // 0x180006e33: mov rcx, r8
    rcx = v9381;

    // 0x180006e3d: xor r14, r8
    r14 = v9403;

    // 0x180006e44: xor r14, r10
    r14 = v9417;

    // 0x180006e4f: mov rcx, r15
    rcx = v9430;

    // 0x180006e52: sub rcx, r12
    rcx = v9432;

    // 0x180006e55: lea rbp, [r12 + r11]
    rbp = v9371;

    // 0x18000700a: xor r14, rax
    r14 = v9373;

    // 0x18000700d: mov rdi, rsi
    rdi = v9367;

    // 0x180007018: add r12, rdi
    r12 = v9475;

    // 0x18000701b: mov rcx, r12
    rcx = v9486;

    // 0x18000701e: mov rdx, r9
    rdx = v9213;

    // 0x180007021: mov r8, r11
    r8 = v9371;

    // 0x180291f30: mov rax, rcx
    rax = v9494;

    // 0x180007060: mov rax, rsi
    rax = v9367;

    // 0x180007067: pop rbx
    rbx = v9219;

    // 0x180007068: pop rbp
    rbp = v9241;

    // 0x180007069: pop rdi
    rdi = v9185;

    // 0x18000706a: pop rsi
    rsi = v9227;

    // 0x18000706b: pop r12
    r12 = v9221;

    // 0x18000706d: pop r13
    r13 = v9231;

    // 0x18000706f: pop r14
    r14 = v9211;

    // 0x180007071: pop r15
    r15 = v9207;

    // 0x180390143: pop rax
    rax = v9544;

    // 0x18039025e: pop rbx
    rbx = v9554;

    // 0x18039025f: pop rax
    rax = v9643;

    // 0x1803901b4: pop rax
    rax = v9770;

    // 0x1814296a2: mov rax, qword ptr [r12]
    rax = v10197;

    // 0x1806c8972: mov rbp, rsp
    rbp = v10290;

    // 0x1806c897c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v9918;

    // 0x1806c8984: mov r9, qword ptr [r12 + 0x120]
    r9 = v9563;

    // 0x1806c898c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v10251;

    // 0x1806c89da: mov rcx, r11
    rcx = v10389;

    // 0x1806c89f8: add r8, rdx
    r8 = v10432;

    // 0x1806c8a26: mov rsi, r9
    rsi = v10314;

    // 0x1806c8a3a: add r10, r8
    r10 = v10495;

    // 0x1806c8a41: mov rdx, r9
    rdx = v10314;

    // 0x1806c8a57: mov r15, r9
    r15 = v10314;

    // 0x1806c8a5a: xor r15, r14
    r15 = v10536;

    // 0x1806c8a61: mov rcx, r15
    rcx = v10547;

    // 0x1806c8a68: mov r9, r15
    r9 = v10547;

    // 0x1806c8a86: mov r14, rsi
    r14 = v10487;

    // 0x1806c8a89: xor r14, r10
    r14 = v10594;

    // 0x1806c8a90: mov rcx, r14
    rcx = v10605;

    // 0x1806c8a97: mov r15, r14
    r15 = v10605;

    // 0x1806c8ac9: mov r12, rsi
    r12 = v10487;

    // 0x1806c8acc: xor r12, r15
    r12 = v10661;

    // 0x1806c8ad3: mov rcx, r12
    rcx = v10683;

    // 0x1806c8ada: mov r14, r12
    r14 = v10683;

    // 0x1806c8af8: mov r12, rsi
    r12 = v10487;

    // 0x1806c8afb: xor r12, r15
    r12 = v10730;

    // 0x1806c8b02: mov rcx, r12
    rcx = v10741;

    // 0x1806c8b09: mov r13, r12
    r13 = v10741;

    // 0x1806c8b4e: mov r9, qword ptr [rbp - 8]
    r9 = v10316;

    // 0x1806c8b6c: add r14, rcx
    r14 = v10862;

    // 0x1806c8b99: add rax, rsi
    rax = v10924;

    // 0x1806c8bb7: mov r12, rsi
    r12 = v10487;

    // 0x1806c8bba: xor r12, rax
    r12 = v10969;

    // 0x1806c8bc1: mov rcx, r12
    rcx = v10980;

    // 0x1806c8bc8: mov r15, r12
    r15 = v10980;

    // 0x1806c8bdc: mov r13, rsi
    r13 = v10487;

    // 0x1806c8bdf: xor r13, rdi
    r13 = v11009;

    // 0x1806c8be6: mov rcx, r13
    rcx = v11020;

    // 0x1806c8bed: mov r14, r13
    r14 = v11020;

    // 0x1806c8c29: mov r12, rsi
    r12 = v10487;

    // 0x1806c8c2c: xor r12, rdi
    r12 = v11094;

    // 0x1806c8c33: mov rcx, r12
    rcx = v11116;

    // 0x1806c8c3a: mov r15, r12
    r15 = v11116;

    // 0x1806c8c58: xor rsi, rdi
    rsi = v11163;

    // 0x1806c8c5f: mov rcx, rsi
    rcx = v11172;

    // 0x1806c8c66: mov r13, rsi
    r13 = v11172;

    // 0x1806c8cae: mov rdx, r8
    rdx = v11265;

    // 0x1806c8cb1: mov rsi, r8
    rsi = v11265;

    // 0x1806c8cbb: imul rdx, rax
    rdx = v11267;

    // 0x1806c8cbf: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10193;

    // 0x1806c8cdb: mov rdx, qword ptr [rbp - 8]
    rdx = v10316;

    // 0x1806c8ce2: mov rax, qword ptr [r9 + 0xf0]
    rax = v9767;

    // 0x1806c8cf0: add rbx, rax
    rbx = v11313;

    // 0x1806c8d17: mov rax, qword ptr [rbp - 0x18]
    rax = v10942;

    // 0x1806c8d2b: imul r11, r8
    r11 = v11353;

    // 0x1806c8d37: mov rdi, qword ptr [r9 + 0x170]
    rdi = v9931;

    // 0x1806c8d4c: mov r8, rdi
    r8 = v11456;

    // 0x1806c8d4f: or r8, rcx
    r8 = v11463;

    // 0x1806c8d52: add rcx, rdi
    rcx = v11463;

    // 0x1806c8d55: mov r15, rcx
    r15 = v11474;

    // 0x1806c8d5b: mov rdx, qword ptr [r9 + 0x178]
    rdx = v9557;

    // 0x1806c8d73: mov r12, rdx
    r12 = v11492;

    // 0x1806c8d76: and r12, rax
    r12 = t155;

    // 0x1806c8d79: mov r13, rdx
    r13 = v11492;

    // 0x1806c8d7c: shr r13, 0x22
    r13 = t156;

    // 0x1806c8d8a: lea r14, [r15 + rdx]
    r14 = v11492;

    // 0x1806c8d8e: and r14, rax
    r14 = t157;

    // 0x1806c8d94: adc r8d, r13d
    r8 = t158;

    // 0x1806c8d9a: mov r12, rax
    r12 = v11505;

    // 0x1806c8da0: sbb r8d, 0
    r8 = t158;

    // 0x1806c8da4: mov rcx, qword ptr [r9]
    rcx = v10230;

    // 0x1806c8dae: mov rax, qword ptr [r9 + 8]
    rax = v9560;

    // 0x1806c8db6: mov rax, qword ptr [r9 + 0x38]
    rax = v9498;

    // 0x1806c8dc1: mov rax, qword ptr [r9 + 0x78]
    rax = v9494;

    // 0x1806c8dcc: mov r15, qword ptr [r9 + 0x80]
    r15 = v9496;

    // 0x1806c8dda: mov rcx, qword ptr [r9 + 0x88]
    rcx = v9371;

    // 0x1806c8de5: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v9575;

    // 0x1806c8dec: mov rdx, qword ptr [r9 + 0xb8]
    rdx = v9572;

    // 0x1806c8dfa: mov rdx, qword ptr [r9 + 0xc8]
    rdx = v9528;

    // 0x1806c8e08: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v9566;

    // 0x1806c8e16: mov rax, qword ptr [r9 + 0x190]
    rax = v9514;

    // 0x1806c8e2e: mov rax, qword ptr [rbp - 0x10]
    rax = v10440;

    // 0x1806c8e3d: shl r8, 0x22
    r8 = t159;

    // 0x1806c8e41: add r14, r10
    r14 = t160;

    // 0x1806c8e44: add r14, r8
    r14 = t161;

    // 0x1806c8e47: sub r14, r11
    r14 = t162;

    // 0x1806c8e4a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10385;

    // 0x1806c8e70: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10870;

    // 0x1806c8e8c: sub r10, r14
    r10 = v11825;

    // 0x1806c8e8f: add r11, r14
    r11 = v11833;

    // 0x1806c8e92: mov r8, rsi
    r8 = v11796;

    // 0x1806c8e99: add r11, r10
    r11 = v11849;

    // 0x1806c8ea6: mov rax, qword ptr [rax + r11]
    rax = v3617;

    // 0x1806c8eb1: mov rsi, rax
    rsi = v11873;

    // 0x1806c8ebb: mov rsi, rax
    rsi = v11873;

    // 0x1806c8edd: or rax, rdi
    rax = v11928;

    // 0x1806c8ee0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10344;

    // 0x1806c8ee7: or rdi, r8
    rdi = v11967;

    // 0x1806c8eea: mov rbx, r8
    rbx = v11857;

    // 0x1806c8ef1: mov rsi, r9
    rsi = v11815;

    // 0x1806c8ef7: imul r9, rdi
    r9 = v11991;

    // 0x1806c8f05: mov rdi, rcx
    rdi = v11671;

    // 0x1806c8f1d: mov r8, r11
    r8 = v12016;

    // 0x1806c8f35: mov r10, r11
    r10 = v12016;

    // 0x1806c8f50: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11443;

    // 0x1806c8f67: mov rdi, rcx
    rdi = v12128;

    // 0x1806c8fa0: mov rsi, r11
    rsi = v12195;

    // 0x1806c9070: mov r10, r13
    r10 = v12126;

    // 0x1806c907a: mov rcx, r10
    rcx = v12560;

    // 0x1806c9081: mov r11, r10
    r11 = v12560;

    // 0x1806c909c: mov rbx, r13
    rbx = v12126;

    // 0x1806c90a6: mov rcx, rbx
    rcx = v12611;

    // 0x1806c90ad: mov r10, rbx
    r10 = v12611;

    // 0x1806c90cb: mov rbx, r13
    rbx = v12126;

    // 0x1806c90d5: mov rcx, rbx
    rcx = v12669;

    // 0x1806c90dc: mov r14, rbx
    r14 = v12669;

    // 0x1806c9117: mov rbx, r13
    rbx = v12126;

    // 0x1806c9121: mov rcx, rbx
    rcx = v12752;

    // 0x1806c9128: mov r14, rbx
    r14 = v12752;

    // 0x1806c912f: shr r14, cl
    r14 = v12767;

    // 0x1806c9153: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11265;

    // 0x1806c915a: mov r8, rsi
    r8 = v12810;

    // 0x1806c915d: imul r8, rdi
    r8 = v12808;

    // 0x1806c916b: movzx r13d, byte ptr [r9 + rax]
    r13 = t163;

    // 0x1806c917e: mov rax, r13
    rax = v12844;

    // 0x1806c9181: xor rax, r9
    rax = t164;

    // 0x1806c9184: imul rax, r9
    rax = t165;

    // 0x1806c9188: mov rcx, rax
    rcx = v12859;

    // 0x1806c918b: shr rcx, 0x3c
    rcx = t166;

    // 0x1806c918f: mov r11, rax
    r11 = v12859;

    // 0x1806c9192: shr r11, 0x20
    r11 = t167;

    // 0x1806c9196: shr r11, cl
    r11 = t168;

    // 0x1806c9199: xor r11, rax
    r11 = t169;

    // 0x1806c91a6: mov rbx, r13
    rbx = v12844;

    // 0x1806c91a9: xor rbx, rdi
    rbx = t170;

    // 0x1806c91ac: imul rbx, rdi
    rbx = t171;

    // 0x1806c91b0: mov rcx, rbx
    rcx = v12906;

    // 0x1806c91b3: shr rcx, 0x3c
    rcx = t172;

    // 0x1806c91b7: mov rax, rbx
    rax = v12906;

    // 0x1806c91ba: shr rax, 0x20
    rax = t173;

    // 0x1806c91be: shr rax, cl
    rax = t174;

    // 0x1806c91c1: imul r11, r9
    r11 = t175;

    // 0x1806c91c5: xor rax, rbx
    rax = t176;

    // 0x1806c91c8: imul rax, rdi
    rax = t177;

    // 0x1806c91cc: mov r8, rdx
    r8 = v11773;

    // 0x1806c91eb: imul rdi, rsi
    rdi = v12974;

    // 0x1806c9200: mov rdx, rcx
    rdx = v12996;

    // 0x1806c9207: xor r11, rax
    r11 = t178;

    // 0x1806c9216: xor rbx, r11
    rbx = t179;

    // 0x1806c9219: setne cl
    rcx = t180;

    // 0x1806c922d: mov r11, r13
    r11 = v12844;

    // 0x1806c9230: xor r11, r9
    r11 = t181;

    // 0x1806c9233: imul r11, r9
    r11 = t182;

    // 0x1806c9237: mov rcx, r11
    rcx = v13060;

    // 0x1806c923a: shr rcx, 0x3c
    rcx = t183;

    // 0x1806c923e: mov r14, r11
    r14 = v13060;

    // 0x1806c9241: shr r14, 0x20
    r14 = t184;

    // 0x1806c9245: shr r14, cl
    r14 = t185;

    // 0x1806c9248: xor r14, r11
    r14 = t186;

    // 0x1806c924b: imul r14, r9
    r14 = t187;

    // 0x1806c924f: xor r14, rax
    r14 = t188;

    // 0x1806c925e: xor rcx, r14
    rcx = t189;

    // 0x1806c9261: setne sil
    rsi = t190;

    // 0x1806c926c: or rcx, rbx
    rcx = t191;

    // 0x1806c926f: sete bl
    rbx = t192;

    // 0x1806c927c: mov r11, r13
    r11 = v12844;

    // 0x1806c927f: xor r11, r9
    r11 = t193;

    // 0x1806c9282: imul r11, r9
    r11 = t194;

    // 0x1806c9286: mov rcx, r11
    rcx = v13156;

    // 0x1806c9289: shr rcx, 0x3c
    rcx = t195;

    // 0x1806c928d: mov r14, r11
    r14 = v13156;

    // 0x1806c9290: shr r14, 0x20
    r14 = t196;

    // 0x1806c9294: shr r14, cl
    r14 = t197;

    // 0x1806c9297: xor r14, r11
    r14 = t198;

    // 0x1806c929a: imul r14, r9
    r14 = t199;

    // 0x1806c92a1: xor r14, rax
    r14 = t200;

    // 0x1806c92b6: setne sil
    rsi = t201;

    // 0x1806c92c1: sete r9b
    r9 = t202;

    // 0x1806c92c5: mov r10, r9
    r10 = v13247;

    // 0x1806c92d6: mov r11, r13
    r11 = v12844;

    // 0x1806c92d9: xor r11, r9
    r11 = t203;

    // 0x1806c92dc: imul r11, r9
    r11 = t204;

    // 0x1806c92e0: mov rcx, r11
    rcx = v13264;

    // 0x1806c92e3: shr rcx, 0x3c
    rcx = t205;

    // 0x1806c92e7: mov rbx, r11
    rbx = v13264;

    // 0x1806c92ea: shr rbx, 0x20
    rbx = t206;

    // 0x1806c92ee: shr rbx, cl
    rbx = t207;

    // 0x1806c92fb: xor rbx, r11
    rbx = t208;

    // 0x1806c92fe: imul rbx, r9
    rbx = t209;

    // 0x1806c9302: xor rbx, rax
    rbx = t210;

    // 0x1806c9305: sub rdi, rdx
    rdi = v12982;

    // 0x1806c9315: add rsi, rbx
    rsi = t211;

    // 0x1806c931c: mov rax, rdi
    rax = v13329;

    // 0x1806c931f: sub rax, rsi
    rax = v13359;

    // 0x1806c934b: mov rax, r10
    rax = v13381;

    // 0x1806c9355: mov rcx, rax
    rcx = v13396;

    // 0x1806c935c: mov rbx, rax
    rbx = v13396;

    // 0x1806c9363: shr rbx, cl
    rbx = v13411;

    // 0x1806c9373: mov r12, r10
    r12 = v13381;

    // 0x1806c937d: mov rcx, r12
    rcx = v13443;

    // 0x1806c9384: mov r15, r12
    r15 = v13443;

    // 0x1806c93a6: mov r14, r10
    r14 = v13381;

    // 0x1806c93b0: mov rcx, r14
    rcx = v13505;

    // 0x1806c93b7: mov r12, r14
    r12 = v13505;

    // 0x1806c93e5: mov rdx, qword ptr [rbp - 8]
    rdx = v10316;

    // 0x1806c93e9: mov r8, qword ptr [rbp - 0x20]
    r8 = v11857;

    // 0x1806c9409: mov r15, r10
    r15 = v13381;

    // 0x1806c9413: mov rcx, r15
    rcx = v13616;

    // 0x1806c941a: mov r12, r15
    r12 = v13616;

    // 0x1806c9443: mov r8, rcx
    r8 = v13687;

    // 0x1806c9450: mov r15, r10
    r15 = v13381;

    // 0x1806c945a: mov rcx, r15
    rcx = v13702;

    // 0x1806c9461: mov rdx, r15
    rdx = v13702;

    // 0x1806c948b: sub rax, rsi
    rax = v13780;

    // 0x1806c948e: sub rax, r11
    rax = v13782;

    // 0x1806c94a2: mov r8, qword ptr [rbp - 0x40]
    r8 = v12016;

    // 0x1806c94a6: mov rax, r8
    rax = v13812;

    // 0x1806c94b9: mov rcx, r10
    rcx = v13381;

    // 0x1806c94ea: mov rax, r10
    rax = v13904;

    // 0x1806c94f4: mov rcx, rax
    rcx = v13922;

    // 0x1806c94fb: mov r15, rax
    r15 = v13922;

    // 0x1806c950f: mov r9, r10
    r9 = v13904;

    // 0x1806c9519: mov rcx, r9
    rcx = v13962;

    // 0x1806c9520: mov r14, r9
    r14 = v13962;

    // 0x1806c9552: mov r9, r10
    r9 = v13904;

    // 0x1806c955c: mov rcx, r9
    rcx = v14040;

    // 0x1806c9563: mov r15, r9
    r15 = v14040;

    // 0x1806c9597: mov r9, r10
    r9 = v13904;

    // 0x1806c95a1: mov rcx, r9
    rcx = v14123;

    // 0x1806c95a8: mov r15, r9
    r15 = v14123;

    // 0x1806c95d6: mov r15, rcx
    r15 = v14186;

    // 0x1806c95e3: mov rdx, r10
    rdx = v13904;

    // 0x1806c95ed: mov rcx, rdx
    rcx = v14206;

    // 0x1806c95f4: mov r9, rdx
    r9 = v14206;

    // 0x1806c9612: sub rdi, rsi
    rdi = v14264;

    // 0x1806c9615: sub rdi, r11
    rdi = v14272;

    // 0x1806c9618: sub rdi, rbx
    rdi = v14280;

    // 0x1806c9628: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12814;

    // 0x1806c9633: add rcx, qword ptr [rbp - 0x50]
    rcx = v14308;

    // 0x1806c9637: add rcx, rsi
    rcx = v14316;

    // 0x1806c963a: add rcx, r11
    rcx = v14324;

    // 0x1806c963d: add rcx, rbx
    rcx = v14332;

    // 0x1806c9640: mov r9, r15
    r9 = v14193;

    // 0x1806c964b: add rcx, rax
    rcx = v14340;

    // 0x1806c9658: mov rsi, qword ptr [rbp - 0x98]
    rsi = v11873;

    // 0x1806c9679: mov r11, rsi
    r11 = v14386;

    // 0x1806c967e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11606;

    // 0x1806c9682: mov rax, qword ptr [rbp - 0x48]
    rax = v11802;

    // 0x1806c9686: sub rbx, rax
    rbx = v14441;

    // 0x1806c968d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13733;

    // 0x1806c9691: or rdx, qword ptr [rbp - 0x30]
    rdx = v13574;

    // 0x1806c9699: mov rsi, rdx
    rsi = v14466;

    // 0x1806c969c: mov r15, qword ptr [rbp - 0xc8]
    r15 = v12952;

    // 0x1806c96a3: or rsi, r15
    rsi = v14486;

    // 0x1806c96a6: or rsi, r9
    rsi = v14348;

    // 0x1806c96a9: mov r12, qword ptr [rbp - 0x90]
    r12 = v13293;

    // 0x1806c96b0: or rsi, r12
    rsi = v14502;

    // 0x1806c96be: add rsi, rax
    rsi = v14443;

    // 0x1806c96dc: mov rdi, rax
    rdi = v14581;

    // 0x1806c96e3: or rcx, rdi
    rcx = v14591;

    // 0x1806c9723: mov r9, r11
    r9 = v14432;

    // 0x1806c9726: xor r9, rdi
    r9 = v14686;

    // 0x1806c972d: mov rcx, r9
    rcx = v14697;

    // 0x1806c9734: mov rsi, r9
    rsi = v14697;

    // 0x1806c9742: or rdx, rax
    rdx = v14726;

    // 0x1806c9756: mov r9, r11
    r9 = v14432;

    // 0x1806c9759: xor r9, rdi
    r9 = v14751;

    // 0x1806c9760: mov rcx, r9
    rcx = v14762;

    // 0x1806c9767: mov rax, r9
    rax = v14762;

    // 0x1806c9785: mov r9, r11
    r9 = v14432;

    // 0x1806c9788: mov r8, r11
    r8 = v14432;

    // 0x1806c978b: xor r9, rdi
    r9 = v14809;

    // 0x1806c9792: mov rcx, r9
    rcx = v14822;

    // 0x1806c9799: mov r11, r9
    r11 = v14822;

    // 0x1806c97d4: mov r9, r8
    r9 = v14813;

    // 0x1806c97d7: xor r9, rdi
    r9 = v14894;

    // 0x1806c97de: mov rcx, r9
    rcx = v14905;

    // 0x1806c97e5: mov r11, r9
    r11 = v14905;

    // 0x1806c9817: mov r11, qword ptr [rbp - 8]
    r11 = v10316;

    // 0x1806c982a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v11320;

    // 0x1806c9834: sub rsi, rdx
    rsi = v15007;

    // 0x1806c9842: add rsi, rdx
    rsi = v14733;

    // 0x1806c984f: mov rdi, r13
    rdi = v12844;

    // 0x1806c9852: xor rdi, rax
    rdi = t212;

    // 0x1806c9855: imul rdi, rax
    rdi = t213;

    // 0x1806c9859: mov rcx, rdi
    rcx = v15056;

    // 0x1806c985c: shr rcx, 0x3c
    rcx = t214;

    // 0x1806c9860: mov rdx, rdi
    rdx = v15056;

    // 0x1806c9863: shr rdx, 0x20
    rdx = t215;

    // 0x1806c9867: shr rdx, cl
    rdx = t216;

    // 0x1806c986a: xor rdx, rdi
    rdx = t217;

    // 0x1806c986d: imul rdx, rax
    rdx = t218;

    // 0x1806c987b: xor r13, rax
    r13 = t219;

    // 0x1806c987e: imul r13, rax
    r13 = t220;

    // 0x1806c9882: mov rcx, r13
    rcx = v15105;

    // 0x1806c9885: shr rcx, 0x3c
    rcx = t221;

    // 0x1806c9889: mov rdi, r13
    rdi = v15105;

    // 0x1806c988c: shr rdi, 0x20
    rdi = t222;

    // 0x1806c9890: shr rdi, cl
    rdi = t223;

    // 0x1806c9893: xor rdi, r13
    rdi = t224;

    // 0x1806c9896: imul rdi, rax
    rdi = t225;

    // 0x1806c989a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11265;

    // 0x1806c98a1: or r8, r15
    r8 = v15145;

    // 0x1806c98a4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11619;

    // 0x1806c98ab: sub rcx, rsi
    rcx = v15154;

    // 0x1806c98ae: mov rax, rcx
    rax = v15156;

    // 0x1806c98b1: mov rbx, rcx
    rbx = v15156;

    // 0x1806c98b4: imul rax, r8
    rax = v15164;

    // 0x1806c98b8: mov r15, r8
    r15 = v15147;

    // 0x1806c98bb: mov ecx, edx
    rcx = t226;

    // 0x1806c98bd: xor ecx, edi
    rcx = t227;

    // 0x1806c98bf: xor cl, 0x92
    rcx = t228;

    // 0x1806c98c2: add cl, 0xdb
    rcx = t229;

    // 0x1806c98c5: mov r8, r9
    r8 = v15005;

    // 0x1806c98cb: sub r8, rsi
    r8 = v15202;

    // 0x1806c98ce: lea rcx, [rsi + rax]
    rcx = v15168;

    // 0x1806c98d2: sub r8, rax
    r8 = t230;

    // 0x1806c98d5: mov rsi, rbx
    rsi = v15166;

    // 0x1806c98db: mov r9, r12
    r9 = v14502;

    // 0x1806c98e2: add rcx, r8
    rcx = v15217;

    // 0x1806c98e5: sub rsi, r8
    rsi = v15229;

    // 0x1806c98e8: mov r12, qword ptr [rbp - 0x20]
    r12 = v14193;

    // 0x1806c98ec: mov rax, r12
    rax = v15259;

    // 0x1806c98ef: or rax, qword ptr [rbp - 0x50]
    rax = v14466;

    // 0x1806c98f7: mov rbx, rax
    rbx = v15263;

    // 0x1806c9901: add rsi, rcx
    rsi = v15243;

    // 0x1806c990b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11632;

    // 0x1806c9912: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11802;

    // 0x1806c9916: sub rcx, rsi
    rcx = v15306;

    // 0x1806c9919: mov rax, r15
    rax = v15172;

    // 0x1806c9923: imul rax, rcx
    rax = v15310;

    // 0x1806c9927: add rsi, rax
    rsi = v15331;

    // 0x1806c992a: mov r8, rsi
    r8 = v15335;

    // 0x1806c992d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14445;

    // 0x1806c9931: sub rsi, rax
    rsi = t231;

    // 0x1806c993b: mov r13, r9
    r13 = v15237;

    // 0x1806c993e: add r8, rsi
    r8 = v15343;

    // 0x1806c9941: sub rcx, rsi
    rcx = v15355;

    // 0x1806c9948: add rcx, r8
    rcx = v15369;

    // 0x1806c995f: mov rax, qword ptr [rbp - 0x80]
    rax = v10906;

    // 0x1806c9973: xor rdi, rdx
    rdi = t232;

    // 0x1806c9980: xor rax, rdi
    rax = t233;

    // 0x1806c998d: add r8, rax
    r8 = t234;

    // 0x1806c9990: mov rax, qword ptr [rbp - 0x98]
    rax = v11873;

    // 0x1806c9997: lea rcx, [r8 + rax]
    rcx = v15455;

    // 0x1806c99a5: and rcx, rax
    rcx = t235;

    // 0x1806c99a8: imul rbx, r14
    rbx = v15429;

    // 0x1806c99b6: mov rax, rdi
    rax = v15480;

    // 0x1806c99c0: mov rdx, rax
    rdx = v15484;

    // 0x1806c99c3: mov rax, qword ptr [rbp - 0xe0]
    rax = v10487;

    // 0x1806c99ca: sub rdx, rax
    rdx = v15503;

    // 0x1806c99cd: mov r9, qword ptr [rbp - 0x128]
    r9 = v11645;

    // 0x1806c99d7: mov r11, rdx
    r11 = v15507;

    // 0x1806c99e1: imul r9, r15
    r9 = v15538;

    // 0x1806c99e5: shr r8, 0x22
    r8 = t236;

    // 0x1806c99ed: adc r8d, dword ptr [rbp - 0x138]
    r8 = t237;

    // 0x1806c99f4: lea rdx, [rsi + rax]
    rdx = v15410;

    // 0x1806c99fe: shl r8, 0x22
    r8 = t238;

    // 0x1806c9a02: add rcx, rdi
    rcx = t239;

    // 0x1806c9a05: sub rcx, r9
    rcx = t240;

    // 0x1806c9a08: add rcx, r8
    rcx = t241;

    // 0x1806c9a0b: mov r8, qword ptr [rbp - 0x40]
    r8 = v12016;

    // 0x1806c9a2b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12069;

    // 0x1806c9a39: mov rax, rsi
    rax = v15665;

    // 0x1806c9a61: mov rax, r8
    rax = v15623;

    // 0x1806c9a73: sub rsi, rcx
    rsi = v15709;

    // 0x1806c9a76: sub rax, rcx
    rax = v15735;

    // 0x1806c9a79: add rbx, rcx
    rbx = v15751;

    // 0x1806c9a81: sub rax, rsi
    rax = v15767;

    // 0x1806c9a84: add rbx, rsi
    rbx = v15775;

    // 0x1806c9a87: mov rdx, r12
    rdx = v15259;

    // 0x1806c9a8a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13733;

    // 0x1806c9a8e: or rdx, rcx
    rdx = v15805;

    // 0x1806c9a99: add rbx, rax
    rbx = v15795;

    // 0x1806c9aa0: mov rax, rcx
    rax = v15805;

    // 0x1806c9aa3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11658;

    // 0x1806c9ab9: mov rdx, rax
    rdx = v15852;

    // 0x1806c9aca: add rdx, rcx
    rdx = v15850;

    // 0x1806c9ad1: sub rsi, rcx
    rsi = t242;

    // 0x1806c9ae2: mov rax, r10
    rax = v13904;

    // 0x1806c9aec: mov rcx, rax
    rcx = v15919;

    // 0x1806c9af3: mov rsi, rax
    rsi = v15919;

    // 0x1806c9b11: mov rcx, r10
    rcx = v15964;

    // 0x1806c9b18: mov rdx, r10
    rdx = v15964;

    // 0x1806c9b2d: mov r13, rdx
    r13 = v16004;

    // 0x1806c9b4f: mov rcx, rax
    rcx = v16035;

    // 0x1806c9b62: mov rsi, rax
    rsi = v16035;

    // 0x1806c9c8f: mov r9, qword ptr [rbp - 0x88]
    r9 = v12203;

    // 0x1806c9ca9: mov r8, qword ptr [rbp - 0x18]
    r8 = v16209;

    // 0x1806c9ce7: add rcx, qword ptr [rbp - 0x78]
    rcx = t243;

    // 0x1806c9cf0: add rcx, qword ptr [rbp - 0x60]
    rcx = v15870;

    // 0x1806c9cfb: mov r13, qword ptr [rbp - 8]
    r13 = v10316;

    // 0x1806c9d0d: mov r15, qword ptr [rbp - 0xd8]
    r15 = v11443;

    // 0x1806c9dce: mov rax, qword ptr [rbp - 0x10]
    rax = v14365;

    // 0x1806c9dde: mov r12, qword ptr [rbp - 0xf0]
    r12 = v10193;

    // 0x1806c9de9: mov rax, qword ptr [rbp - 0x120]
    rax = v14526;

    // 0x1806c9df5: mov rax, qword ptr [rbp - 0xa0]
    rax = v15287;

    // 0x1806c9e01: mov rax, qword ptr [rbp - 0xa8]
    rax = v15389;

    // 0x1806c9e24: mov rax, qword ptr [rbp - 0x40]
    rax = v15829;

    // 0x1806c9e30: mov rax, qword ptr [rbp - 0x88]
    rax = v16703;

    // 0x1806c9e4d: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11673;

    // 0x1806c9e54: sub rcx, rdi
    rcx = t244;

    // 0x1806c9e57: mov r14, qword ptr [rbp - 0xc8]
    r14 = v12952;

    // 0x1806c9e65: sub rdx, rdi
    rdx = t245;

    // 0x1806c9e68: sub rdx, rcx
    rdx = v17200;

    // 0x1806c9e6b: mov r10, qword ptr [rbp - 0x90]
    r10 = v13293;

    // 0x1806c9e76: add rdx, rcx
    rdx = v17194;

    // 0x1806c9e79: add rdi, rdx
    rdi = v17182;

    // 0x1806c9e7f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v15263;

    // 0x1806c9e8a: add rdx, rdi
    rdx = v17230;

    // 0x1806c9e95: mov r8, r13
    r8 = v16722;

    // 0x1806c9ea0: mov r13, qword ptr [rbp - 0x98]
    r13 = v11873;

    // 0x1806c9ea7: mov rdi, r13
    rdi = v17288;

    // 0x1806c9eb0: mov r9, qword ptr [rbp - 0xd0]
    r9 = v11320;

    // 0x1806c9eb7: mov rdx, r9
    rdx = v17301;

    // 0x1806c9ebd: sub rdx, rdi
    rdx = v17305;

    // 0x1806c9ec0: mov rax, qword ptr [rbp - 0x110]
    rax = v14979;

    // 0x1806c9ecb: add rdx, rdi
    rdx = v17294;

    // 0x1806c9ece: mov r11, qword ptr [rbp - 0x180]
    r11 = v11699;

    // 0x1806c9ed5: mov rcx, r11
    rcx = v17334;

    // 0x1806c9edb: mov r8, r9
    r8 = v17301;

    // 0x1806c9ede: mov r9, qword ptr [rbp - 0x188]
    r9 = v11686;

    // 0x1806c9ee5: sub r9, rdx
    r9 = v17347;

    // 0x1806c9ee8: mov rsi, qword ptr [rbp - 0x118]
    rsi = v15172;

    // 0x1806c9eef: imul rsi, r9
    rsi = v17349;

    // 0x1806c9ef3: sub rcx, rdx
    rcx = v17338;

    // 0x1806c9efc: lea rdi, [rdx + rsi]
    rdi = v17359;

    // 0x1806c9f04: add rdi, rcx
    rdi = v17387;

    // 0x1806c9f07: sub r9, rcx
    r9 = v17379;

    // 0x1806c9f0e: add r9, rdi
    r9 = v17393;

    // 0x1806c9f35: mov rcx, r8
    rcx = v17345;

    // 0x1806c9f3c: sub rcx, rdx
    rcx = v17446;

    // 0x1806c9f3f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11265;

    // 0x1806c9f46: or rax, r8
    rax = v17320;

    // 0x1806c9f49: imul rsi, r8
    rsi = v17436;

    // 0x1806c9f55: sub rdi, rdx
    rdi = v17448;

    // 0x1806c9f58: add rdx, r8
    rdx = v17484;

    // 0x1806c9f5b: sub rdi, r8
    rdi = v17488;

    // 0x1806c9f5e: sub rcx, r8
    rcx = v17452;

    // 0x1806c9f61: mov rbx, r14
    rbx = v17192;

    // 0x1806c9f68: add rdx, rdi
    rdx = v17522;

    // 0x1806c9f6b: sub rcx, rdi
    rcx = v17512;

    // 0x1806c9f74: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10487;

    // 0x1806c9f7b: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v11492;

    // 0x1806c9f82: sub r8, r10
    r8 = t246;

    // 0x1806c9f89: lea rdi, [r8 + r10]
    rdi = v17553;

    // 0x1806c9f8d: mov r9, r8
    r9 = v17563;

    // 0x1806c9f9a: imul r8, rdi
    r8 = t247;

    // 0x1806c9f9e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v15507;

    // 0x1806c9fa2: add r8, rdi
    r8 = t248;

    // 0x1806c9fa5: add rdi, r10
    rdi = t249;

    // 0x1806c9fa8: add rdi, r9
    rdi = v17587;

    // 0x1806c9fab: mov rsi, rax
    rsi = v17462;

    // 0x1806c9fae: mov rax, qword ptr [rbp - 0x38]
    rax = v15484;

    // 0x1806c9fb2: imul rsi, rax
    rsi = v17605;

    // 0x1806c9fb6: sub r8, rsi
    r8 = t250;

    // 0x1806c9fbd: sub rdi, rsi
    rdi = t251;

    // 0x1806c9fc0: sub rdi, r8
    rdi = v17623;

    // 0x1806c9fc3: mov r14, qword ptr [rbp - 0x90]
    r14 = v13293;

    // 0x1806c9fd1: sub rax, r8
    rax = v17645;

    // 0x1806c9fd4: sub rax, rdi
    rax = v17653;

    // 0x1806c9fd7: mov r9, rdi
    r9 = v17641;

    // 0x1806c9fda: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15263;

    // 0x1806c9fe5: or rdi, r14
    rdi = v17639;

    // 0x1806c9fec: add rcx, rdx
    rcx = v17526;

    // 0x1806c9ff7: mov rcx, r11
    rcx = v17334;

    // 0x1806c9ffa: mov rdx, qword ptr [rbp - 0x198]
    rdx = v11729;

    // 0x1806ca001: sub rcx, rdx
    rcx = v17707;

    // 0x1806ca00c: add rcx, rdx
    rcx = v17709;

    // 0x1806ca01b: add rsi, r8
    rsi = v17619;

    // 0x1806ca01e: add rsi, r9
    rsi = v17669;

    // 0x1806ca021: add rsi, rax
    rsi = v17673;

    // 0x1806ca02c: mov rcx, qword ptr [rbp - 0x160]
    rcx = v13234;

    // 0x1806ca033: or rcx, qword ptr [rbp - 0x170]
    rcx = t252;

    // 0x1806ca03a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14466;

    // 0x1806ca03e: or rdx, qword ptr [rbp - 0x100]
    rdx = v10344;

    // 0x1806ca045: or rdx, qword ptr [rbp - 0x168]
    rdx = t253;

    // 0x1806ca04c: or rdx, rcx
    rdx = t254;

    // 0x1806ca04f: mov rcx, r13
    rcx = v17288;

    // 0x1806ca052: sub r10, r13
    r10 = v17553;

    // 0x1806ca055: mov r11, qword ptr [rbp - 0x20]
    r11 = v14193;

    // 0x1806ca059: or rdx, r11
    rdx = v17810;

    // 0x1806ca05c: imul rdx, r10
    rdx = t255;

    // 0x1806ca060: add rdx, r13
    rdx = v17836;

    // 0x1806ca063: mov r13, rdx
    r13 = v17840;

    // 0x1806ca069: mov rdx, r14
    rdx = v17639;

    // 0x1806ca06c: or rdx, rbx
    rdx = v17520;

    // 0x1806ca093: lea r8, [rdx + r15]
    r8 = v16743;

    // 0x1806ca097: sub rdi, rdx
    rdi = v17879;

    // 0x1806ca09d: mov r10, qword ptr [rbp - 0x30]
    r10 = v13574;

    // 0x1806ca0a5: add r8, rcx
    r8 = v17883;

    // 0x1806ca0a8: sub rdi, rcx
    rdi = v17885;

    // 0x1806ca0ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13733;

    // 0x1806ca0b3: add rdi, r8
    rdi = v17907;

    // 0x1806ca0cc: add rcx, rdi
    rcx = v17929;

    // 0x1806ca0e9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11712;

    // 0x1806ca0f4: mov rax, qword ptr [rbp - 0x58]
    rax = v15807;

    // 0x1806ca0fc: add rcx, rdx
    rcx = v17987;

    // 0x1806ca111: mov r8, qword ptr [rbp - 0xf8]
    r8 = v11593;

    // 0x1806ca129: sub rdx, rcx
    rdx = v18034;

    // 0x1806ca130: add rcx, r8
    rcx = v18020;

    // 0x1806ca133: add rcx, rdx
    rcx = v18048;

    // 0x1806ca154: add rdi, rdx
    rdi = v18076;

    // 0x1806ca184: mov rdi, r8
    rdi = v18020;

    // 0x1806ca187: sub rdi, rcx
    rdi = v18139;

    // 0x1806ca1ac: add rdi, rcx
    rdi = v18171;

    // 0x1806ca1af: add rdi, r8
    rdi = v18173;

    // 0x1806ca1de: mov rdi, qword ptr [rbp - 8]
    rdi = v17469;

    // 0x1806ca1e9: sub rdi, rcx
    rdi = v18226;

    // 0x1806ca1fd: sub rdi, rdx
    rdi = v18240;

    // 0x1806ca211: sub rdi, rsi
    rdi = v18262;

    // 0x1806ca214: mov r8, rdi
    r8 = v18284;

    // 0x1806ca228: add rcx, qword ptr [rbp - 0x1a8]
    rcx = v11290;

    // 0x1806ca22f: add rcx, rdx
    rcx = v18308;

    // 0x1806ca232: add rcx, rsi
    rcx = v18316;

    // 0x1806ca235: add rcx, rdi
    rcx = v18324;

    // 0x1806ca250: pop rbp
    rbp = v9557;

    // 0x180ab5c19: mov rbp, rsp
    rbp = v18371;

    // 0x180ab5c1c: sub rsp, 0x178
    rsp = 0x7fff001fecb8;

    // 0x180ab5c23: mov rax, qword ptr [r12]
    rax = v17039;

    // 0x180ab5c2e: mov rax, qword ptr [r12 + 8]
    rax = v17065;

    // 0x180ab5c3a: mov rax, qword ptr [r12 + 0x38]
    rax = v17078;

    // 0x180ab5c43: mov rax, qword ptr [r12 + 0x50]
    rax = v9754;

    // 0x180ab5c4f: mov rax, qword ptr [r12 + 0x78]
    rax = v17091;

    // 0x180ab5c5b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v9918;

    // 0x180ab5c63: mov r15, qword ptr [r12 + 0x198]
    r15 = v18088;

    // 0x180ab5c8a: mov r8, rdx
    r8 = v18488;

    // 0x180ab5c97: mov rdx, rcx
    rdx = v18494;

    // 0x180ab5cb1: add rax, rsi
    rax = v18526;

    // 0x180ab5cce: mov rdx, qword ptr [r12 + 0x80]
    rdx = v17150;

    // 0x180ab5cdd: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v17413;

    // 0x180ab5cec: mov rdx, qword ptr [r12 + 0x138]
    rdx = v9569;

    // 0x180ab5cfb: mov rdx, qword ptr [r12 + 0x170]
    rdx = v17955;

    // 0x180ab5d0a: mov rdx, qword ptr [r12 + 0x178]
    rdx = v17848;

    // 0x180ab5d4f: add rax, rdx
    rax = v18681;

    // 0x180ab5da8: mov rsi, r9
    rsi = v18458;

    // 0x180ab5db2: add rax, rdx
    rax = v18782;

    // 0x180ab5dbf: mov r13, qword ptr [rcx + rax]
    r13 = v4085;

    // 0x180ab5de5: mov rax, r9
    rax = v18835;

    // 0x180ab5e06: mov rax, r13
    rax = v18800;

    // 0x180ab5e10: mov rcx, rax
    rcx = v18885;

    // 0x180ab5e17: mov rdx, rax
    rdx = v18885;

    // 0x180ab5e2e: mov r8, r13
    r8 = v18800;

    // 0x180ab5e38: mov rcx, r8
    rcx = v18932;

    // 0x180ab5e3f: mov rax, r8
    rax = v18932;

    // 0x180ab5e61: mov rdi, r13
    rdi = v18800;

    // 0x180ab5e6b: mov rcx, rdi
    rcx = v18994;

    // 0x180ab5e72: mov r8, rdi
    r8 = v18994;

    // 0x180ab5ead: mov rdi, r13
    rdi = v18800;

    // 0x180ab5eb7: mov rcx, rdi
    rcx = v19077;

    // 0x180ab5ebe: mov r8, rdi
    r8 = v19077;

    // 0x180ab5ee6: mov rax, r13
    rax = v18800;

    // 0x180ab5eed: mov rsi, rax
    rsi = v19146;

    // 0x180ab5ef7: mov rax, r13
    rax = v18800;

    // 0x180ab5f05: mov rcx, rax
    rcx = v19168;

    // 0x180ab5f85: mov r11, r13
    r11 = v18800;

    // 0x180ab5fbe: mov rdx, r13
    rdx = v18800;

    // 0x180ab5fc8: mov rcx, rdx
    rcx = v19515;

    // 0x180ab5fcf: mov r8, rdx
    r8 = v19515;

    // 0x180ab5fe3: mov r15, r13
    r15 = v18800;

    // 0x180ab5fed: mov rcx, r15
    rcx = v19555;

    // 0x180ab5ff8: mov r12, r15
    r12 = v19555;

    // 0x180ab6010: mov rax, r12
    rax = v19613;

    // 0x180ab602d: mov rdi, r13
    rdi = v18800;

    // 0x180ab6037: mov rcx, rdi
    rcx = v19646;

    // 0x180ab603e: mov rax, rdi
    rax = v19646;

    // 0x180ab6052: mov rsi, r13
    rsi = v18800;

    // 0x180ab605c: mov rcx, rsi
    rcx = v19686;

    // 0x180ab6063: mov rdx, rsi
    rdx = v19686;

    // 0x180ab60bc: mov r9, qword ptr [rbp - 0x68]
    r9 = v18855;

    // 0x180ab60c0: imul r9, rdx
    r9 = v19821;

    // 0x180ab60ca: mov rcx, r13
    rcx = v18800;

    // 0x180ab60d1: mov r8, rcx
    r8 = v19838;

    // 0x180ab60db: mov rcx, r13
    rcx = v18800;

    // 0x180ab60e2: mov rdx, rcx
    rdx = v19860;

    // 0x180ab6157: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19485;

    // 0x180ab615b: imul rdx, rax
    rdx = v20119;

    // 0x180ab615f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18804;

    // 0x180ab6185: add rcx, rax
    rcx = v20169;

    // 0x180ab6192: mov r8, qword ptr [rax + rcx]
    r8 = v12952;

    // 0x180ab61a7: mov rsi, r8
    rsi = v20191;

    // 0x180ab61d6: mov rax, r8
    rax = v20191;

    // 0x180ab6207: mov rdi, r13
    rdi = v18800;

    // 0x180ab6211: mov rcx, rdi
    rcx = v20357;

    // 0x180ab6218: mov rax, rdi
    rax = v20357;

    // 0x180ab6239: mov rsi, r13
    rsi = v18800;

    // 0x180ab6243: mov rcx, rsi
    rcx = v20422;

    // 0x180ab624a: mov rdi, rsi
    rdi = v20422;

    // 0x180ab6285: mov rsi, r13
    rsi = v18800;

    // 0x180ab628f: mov rcx, rsi
    rcx = v20505;

    // 0x180ab6296: mov rdi, rsi
    rdi = v20505;

    // 0x180ab630d: mov r11, rdx
    r11 = v20687;

    // 0x180ab631c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v19168;

    // 0x180ab6332: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v19146;

    // 0x180ab6366: mov r12, qword ptr [rbp - 0x48]
    r12 = v19808;

    // 0x180ab636d: imul r12, rax
    r12 = v20563;

    // 0x180ab6391: mov rcx, r8
    rcx = v20191;

    // 0x180ab6394: mov r14, r8
    r14 = v20191;

    // 0x180ab63a1: mov rsi, rcx
    rsi = v20910;

    // 0x180ab63cb: mov rsi, r14
    rsi = v20897;

    // 0x180ab63ff: mov rax, r13
    rax = v18800;

    // 0x180ab6409: mov rcx, rax
    rcx = v21074;

    // 0x180ab6410: mov rsi, rax
    rsi = v21074;

    // 0x180ab6427: mov r14, r13
    r14 = v18800;

    // 0x180ab6431: mov rcx, r14
    rcx = v21121;

    // 0x180ab6438: mov rax, r14
    rax = v21121;

    // 0x180ab645a: mov r10, r13
    r10 = v18800;

    // 0x180ab6464: mov rcx, r10
    rcx = v21183;

    // 0x180ab646b: mov r14, r10
    r14 = v21183;

    // 0x180ab64a6: mov r10, r13
    r10 = v18800;

    // 0x180ab64b0: mov rcx, r10
    rcx = v21266;

    // 0x180ab64b7: mov r14, r10
    r14 = v21266;

    // 0x180ab6529: mov rdx, qword ptr [rbp - 0x68]
    rdx = v19860;

    // 0x180ab6574: imul r11, r10
    r11 = v21324;

    // 0x180ab6578: add r11, rdi
    r11 = v21590;

    // 0x180ab6585: mov r8, r13
    r8 = v18800;

    // 0x180ab658f: mov rcx, r8
    rcx = v21613;

    // 0x180ab6596: mov rsi, r8
    rsi = v21613;

    // 0x180ab65ad: mov r9, r13
    r9 = v18800;

    // 0x180ab65b7: mov rcx, r9
    rcx = v21660;

    // 0x180ab65be: mov rax, r9
    rax = v21660;

    // 0x180ab65dd: mov r8, r13
    r8 = v18800;

    // 0x180ab65e7: mov rcx, r8
    rcx = v21715;

    // 0x180ab65ee: mov r9, r8
    r9 = v21715;

    // 0x180ab660f: mov r15, rcx
    r15 = v21764;

    // 0x180ab6623: mov r8, r13
    r8 = v18800;

    // 0x180ab6631: mov rcx, r8
    rcx = v21806;

    // 0x180ab6638: mov r9, r8
    r9 = v21806;

    // 0x180ab664c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18490;

    // 0x180ab6654: mov rcx, rax
    rcx = v21700;

    // 0x180ab6665: mov rax, rcx
    rax = v21862;

    // 0x180ab666b: mov r12, rax
    r12 = v21899;

    // 0x180ab66ac: mov rcx, r13
    rcx = v21975;

    // 0x180ab66b3: mov rbx, r13
    rbx = v21975;

    // 0x180ab66ef: mov rdi, qword ptr [rbp - 0x98]
    rdi = v18600;

    // 0x180ab66f6: mov r10, rdi
    r10 = v22060;

    // 0x180ab6700: mov rcx, r10
    rcx = v22071;

    // 0x180ab6707: mov rsi, r10
    rsi = v22071;

    // 0x180ab671e: mov r15, rdi
    r15 = v22060;

    // 0x180ab6728: mov rcx, r15
    rcx = v22118;

    // 0x180ab672f: mov r10, r15
    r10 = v22118;

    // 0x180ab6751: mov rbx, rdi
    rbx = v22060;

    // 0x180ab675b: mov rcx, rbx
    rcx = v22180;

    // 0x180ab6762: mov r15, rbx
    r15 = v22180;

    // 0x180ab6790: mov rax, qword ptr [rbp - 8]
    rax = v20829;

    // 0x180ab67a0: imul r14, rax
    r14 = v21922;

    // 0x180ab67b4: imul r10, qword ptr [rbp - 0x48]
    r10 = v22283;

    // 0x180ab67b9: mov rax, qword ptr [rbp - 0xc0]
    rax = v18460;

    // 0x180ab67ec: mov rax, rdi
    rax = v22060;

    // 0x180ab67f6: mov rcx, rax
    rcx = v22351;

    // 0x180ab67fd: mov rbx, rax
    rbx = v22351;

    // 0x180ab680e: mov r9, rdx
    r9 = v21854;

    // 0x180ab6826: mov rax, qword ptr [rbp - 0x30]
    rax = v20386;

    // 0x180ab682a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20851;

    // 0x180ab6832: mov rbx, qword ptr [r11 + rax]
    rbx = v12952;

    // 0x180ab6839: mov r11, rcx
    r11 = v22432;

    // 0x180ab6846: mov rdx, rdi
    rdx = v22060;

    // 0x180ab6850: mov rcx, rdx
    rcx = v22447;

    // 0x180ab6857: mov rdi, rdx
    rdi = v22447;

    // 0x180ab687d: mov rcx, rdi
    rcx = v22503;

    // 0x180ab6886: sub rcx, r13
    rcx = v22532;

    // 0x180ab6896: mov rcx, r9
    rcx = v22391;

    // 0x180ab689f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20106;

    // 0x180ab68b1: sub r12, r13
    r12 = v22315;

    // 0x180ab68b4: sub r12, rax
    r12 = v22595;

    // 0x180ab68be: mov rsi, rcx
    rsi = v22593;

    // 0x180ab68c5: sub r12, r15
    r12 = v22603;

    // 0x180ab68df: add r14, r13
    r14 = v22662;

    // 0x180ab68e2: add r14, rax
    r14 = v22670;

    // 0x180ab68e5: add r14, r15
    r14 = v22678;

    // 0x180ab6900: add rax, rcx
    rax = v22696;

    // 0x180ab6907: or r11, qword ptr [rbp - 0x40]
    r11 = v22297;

    // 0x180ab690b: or r11, rsi
    r11 = v22623;

    // 0x180ab6915: mov rcx, r11
    rcx = v22747;

    // 0x180ab6918: or rcx, rdx
    rcx = v22704;

    // 0x180ab692c: mov rax, qword ptr [rbp - 0xa8]
    rax = v18406;

    // 0x180ab6937: mov rdx, r12
    rdx = v22789;

    // 0x180ab693e: add rdx, rax
    rdx = v22787;

    // 0x180ab694e: mov rdx, rbx
    rdx = v22430;

    // 0x180ab6990: mov rcx, r8
    rcx = v22918;

    // 0x180ab6997: or r13, rcx
    r13 = v22928;

    // 0x180ab69cf: or r13, rcx
    r13 = v23031;

    // 0x180ab69d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20191;

    // 0x180ab6a1a: mov r8, rdx
    r8 = v23145;

    // 0x180ab6a21: or r10, r8
    r10 = v23155;

    // 0x180ab6a55: or r10, r8
    r10 = v23253;

    // 0x180ab6a58: sub r10, r13
    r10 = v23267;

    // 0x180ab6a5d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v22024;

    // 0x180ab6a6e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21953;

    // 0x180ab6a74: or rcx, qword ptr [rbp - 8]
    rcx = v20829;

    // 0x180ab6a80: add r10, r13
    r10 = v23047;

    // 0x180ab6a83: mov r13, qword ptr [rbp - 0x80]
    r13 = v18419;

    // 0x180ab6a87: sub r13, r10
    r13 = v23339;

    // 0x180ab6a8e: imul r13, qword ptr [rbp - 0x48]
    r13 = v23341;

    // 0x180ab6ab8: mov rcx, rax
    rcx = v23418;

    // 0x180ab6abf: or r11, rcx
    r11 = v23428;

    // 0x180ab6ac2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v22430;

    // 0x180ab6af2: movabs rsi, 0xfffffffffffff
    rsi = 0xfffffffffffff;

    // 0x180ab6aff: sub r11, r10
    r11 = v23537;

    // 0x180ab6b02: add r11, rcx
    r11 = v23528;

    // 0x180ab6b05: sub r11, r13
    r11 = t256;

    // 0x180ab6b08: imul r11, qword ptr [rbp - 0x40]
    r11 = 0x0;

    // 0x180ab6b0d: mov rax, qword ptr [rbp - 0x10]
    rax = v22593;

    // 0x180ab6b11: or rax, qword ptr [rbp - 0x30]
    rax = v22478;

    // 0x180ab6b3d: mov rcx, rax
    rcx = v23644;

    // 0x180ab6b44: or r9, rcx
    r9 = v23654;

    // 0x180ab6b47: mov rcx, qword ptr [rbp - 0x100]
    rcx = v20910;

    // 0x180ab6b51: add edi, ecx
    rdi = 0x0;

    // 0x180ab6b53: mov r8, rcx
    r8 = v23670;

    // 0x180ab6b6e: mov r15, qword ptr [rbp - 0x78]
    r15 = v17052;

    // 0x180ab6b72: mov rcx, qword ptr [rbp - 0x50]
    rcx = v22721;

    // 0x180ab6b79: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v22799;

    // 0x180ab6b91: mov rbx, rsi
    rbx = v23535;

    // 0x180ab6b94: sub r9, r10
    r9 = v23796;

    // 0x180ab6b97: add r9, rax
    r9 = v23789;

    // 0x180ab6b9a: sub r9, r13
    r9 = t256;

    // 0x180ab6b9d: lea rax, [r11 + r13]
    rax = v23360;

    // 0x180ab6ba1: sub r9, r11
    r9 = v23821;

    // 0x180ab6ba4: lea rcx, [rax + r10]
    rcx = v23829;

    // 0x180ab6ba8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v23341;

    // 0x180ab6bac: sub rdx, rax
    rdx = t257;

    // 0x180ab6baf: mov r8, qword ptr [rbp - 8]
    r8 = v23574;

    // 0x180ab6bb7: add rcx, r9
    rcx = v23839;

    // 0x180ab6bba: sub rdx, r9
    rdx = v23843;

    // 0x180ab6bbd: mov r14, qword ptr [rbp - 0x20]
    r14 = v22704;

    // 0x180ab6bc5: add rdx, rcx
    rdx = v23857;

    // 0x180ab6bcc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v18445;

    // 0x180ab6bd3: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v18406;

    // 0x180ab6bda: sub rcx, rdx
    rcx = v23898;

    // 0x180ab6bdd: mov r9, qword ptr [rbp - 0x48]
    r9 = v19808;

    // 0x180ab6be1: mov rax, r9
    rax = v23910;

    // 0x180ab6be4: imul rax, rcx
    rax = v23902;

    // 0x180ab6bf3: add rdx, rax
    rdx = v23914;

    // 0x180ab6bf9: add rdx, r12
    rdx = v23930;

    // 0x180ab6bfc: sub rcx, r12
    rcx = v23938;

    // 0x180ab6c03: add rcx, rdx
    rcx = v23946;

    // 0x180ab6c0a: mov rax, qword ptr [rbp - 0x70]
    rax = v18800;

    // 0x180ab6c0e: lea r13d, [rax + 0x28]
    r13 = 0x37;

    // 0x180ab6c18: and r12d, r13d
    r12 = 0x37;

    // 0x180ab6c21: setb al
    rax = 0x0;

    // 0x180ab6c24: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v19168;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t265;
    *(uint8_t*)0x7fff001fee7e = t266;
    *(uint8_t*)0x7fff001fee7d = t267;
    *(uint8_t*)0x7fff001fee7c = t268;
    *(uint8_t*)0x7fff001fee7b = t269;
    *(uint8_t*)0x7fff001fee7a = t270;
    *(uint8_t*)0x7fff001fee79 = t271;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t286;
    *(uint8_t*)0x7fff001feec6 = t287;
    *(uint8_t*)0x7fff001feec5 = t288;
    *(uint8_t*)0x7fff001feec4 = t289;
    *(uint8_t*)0x7fff001feec3 = t290;
    *(uint8_t*)0x7fff001feec2 = t291;
    *(uint8_t*)0x7fff001feec1 = t292;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t293;
    *(uint8_t*)0x7fff001feee6 = t294;
    *(uint8_t*)0x7fff001feee5 = t295;
    *(uint8_t*)0x7fff001feee4 = t296;
    *(uint8_t*)0x7fff001feee3 = t297;
    *(uint8_t*)0x7fff001feee2 = t298;
    *(uint8_t*)0x7fff001feee1 = t299;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t300;
    *(uint8_t*)0x7fff001feefe = t301;
    *(uint8_t*)0x7fff001feefd = t302;
    *(uint8_t*)0x7fff001feefc = t303;
    *(uint8_t*)0x7fff001feefb = t304;
    *(uint8_t*)0x7fff001feefa = t305;
    *(uint8_t*)0x7fff001feef9 = t306;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t307;
    *(uint8_t*)0x7fff001fef0e = t308;
    *(uint8_t*)0x7fff001fef0d = t309;
    *(uint8_t*)0x7fff001fef0c = t310;
    *(uint8_t*)0x7fff001fef0b = t311;
    *(uint8_t*)0x7fff001fef0a = t312;
    *(uint8_t*)0x7fff001fef09 = t313;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t328;
    *(uint8_t*)0x7fff001fef7e = t329;
    *(uint8_t*)0x7fff001fef7d = t330;
    *(uint8_t*)0x7fff001fef7c = t331;
    *(uint8_t*)0x7fff001fef7b = t332;
    *(uint8_t*)0x7fff001fef7a = t333;
    *(uint8_t*)0x7fff001fef79 = t334;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t335;
    *(uint8_t*)0x7fff001fefbe = t336;
    *(uint8_t*)0x7fff001fefbd = t337;
    *(uint8_t*)0x7fff001fefbc = t338;
    *(uint8_t*)0x7fff001fefbb = t339;
    *(uint8_t*)0x7fff001fefba = t340;
    *(uint8_t*)0x7fff001fefb9 = t341;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c947d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18103cf08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18103cf19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b37be4: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b37bff: lea eax, [rdx + 0x40]
    *(bytes<0>*)<sym> = t342;

    // 0x180b37c02: and eax, 0xffffff
    *(bytes<0>*)<sym> = t343;

    // 0x180b37c0d: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t344;
    *(uint8_t*)0x7fff001fec5e = t345;
    *(uint8_t*)0x7fff001fec5d = t346;
    *(uint8_t*)0x7fff001fec5c = t347;
    *(uint8_t*)0x7fff001fec5b = t348;
    *(uint8_t*)0x7fff001fec5a = t349;
    *(uint8_t*)0x7fff001fec59 = t350;
    *(uint64_t*)0x7fff001fec58 = v2794;

    // 0x180b37c1a: cmp eax, 0x40
    *(bytes<0>*)<sym> = t351;

    // 0x180b37c20: add ecx, edx
    *(bytes<0>*)<sym> = t352;

    // 0x180b37c35: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t353;

    // 0x180b37c3f: and edi, edx
    *(bytes<0>*)<sym> = t354;

    // 0x180b37c41: add edi, esi
    *(bytes<0>*)<sym> = t355;

    // 0x180b37c6b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x10d6dd7b75456df9;

    // 0x180b37c74: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2955;

    // 0x180b37c87: cmp r13, rax
    *(bytes<0>*)<sym> = 0x10d6dd7b75456dfa;

    // 0x180b37c90: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2987;

    // 0x180b37ca0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x26d94ce0b5885484;

    // 0x180b37ca6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3019;

    // 0x180b37cb4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x26d94ce0b5885483;

    // 0x180b37cc1: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3044;

    // 0x180b37d92: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v3076;

    // 0x180b37dc2: cmp r14, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x180b37dcd: and ecx, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x180b37dd2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t365;
    *(uint8_t*)0x7fff001fed7e = t366;
    *(uint8_t*)0x7fff001fed7d = t367;
    *(uint8_t*)0x7fff001fed7c = t368;
    *(uint8_t*)0x7fff001fed7b = t369;
    *(uint8_t*)0x7fff001fed7a = t370;
    *(uint8_t*)0x7fff001fed79 = t371;
    *(uint64_t*)0x7fff001fed78 = v3365;

    // 0x180b37dea: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v3394;

    // 0x180b37e01: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t379;
    *(uint8_t*)0x7fff001fec56 = t380;
    *(uint8_t*)0x7fff001fec55 = t381;
    *(uint8_t*)0x7fff001fec54 = t382;
    *(uint8_t*)0x7fff001fec53 = t383;
    *(uint8_t*)0x7fff001fec52 = t384;
    *(uint8_t*)0x7fff001fec51 = t385;
    *(uint64_t*)0x7fff001fec50 = v3415;

    // 0x180b37e10: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v3436;

    // 0x180b37e31: cmp r13, r10
    *(bytes<0>*)<sym> = 0xfd7c5e3a6b730876;

    // 0x180b37e3b: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3483;

    // 0x180b37e46: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3498;

    // 0x180b37e52: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t393;
    *(uint8_t*)0x7fff001fece6 = t394;
    *(uint8_t*)0x7fff001fece5 = t395;
    *(uint8_t*)0x7fff001fece4 = t396;
    *(uint8_t*)0x7fff001fece3 = t397;
    *(uint8_t*)0x7fff001fece2 = t398;
    *(uint8_t*)0x7fff001fece1 = t399;
    *(uint64_t*)0x7fff001fece0 = v3511;

    // 0x180b37e5e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t400;
    *(uint8_t*)0x7fff001fee06 = t401;
    *(uint8_t*)0x7fff001fee05 = t402;
    *(uint8_t*)0x7fff001fee04 = t403;
    *(uint8_t*)0x7fff001fee03 = t404;
    *(uint8_t*)0x7fff001fee02 = t405;
    *(uint8_t*)0x7fff001fee01 = t406;
    *(uint64_t*)0x7fff001fee00 = v3524;

    // 0x180b37e6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v3537;

    // 0x180b37e76: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t414;
    *(uint8_t*)0x7fff001fede6 = t415;
    *(uint8_t*)0x7fff001fede5 = t416;
    *(uint8_t*)0x7fff001fede4 = t417;
    *(uint8_t*)0x7fff001fede3 = t418;
    *(uint8_t*)0x7fff001fede2 = t419;
    *(uint8_t*)0x7fff001fede1 = t420;
    *(uint64_t*)0x7fff001fede0 = v3550;

    // 0x180b37e8a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t421;
    *(uint8_t*)0x7fff001fec96 = t422;
    *(uint8_t*)0x7fff001fec95 = t423;
    *(uint8_t*)0x7fff001fec94 = t424;
    *(uint8_t*)0x7fff001fec93 = t425;
    *(uint8_t*)0x7fff001fec92 = t426;
    *(uint8_t*)0x7fff001fec91 = t427;
    *(uint64_t*)0x7fff001fec90 = v3565;

    // 0x180b37e99: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v3578;

    // 0x180b37ea8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t428;
    *(uint8_t*)0x7fff001fed76 = t429;
    *(uint8_t*)0x7fff001fed75 = t430;
    *(uint8_t*)0x7fff001fed74 = t431;
    *(uint8_t*)0x7fff001fed73 = t432;
    *(uint8_t*)0x7fff001fed72 = t433;
    *(uint8_t*)0x7fff001fed71 = t434;
    *(uint64_t*)0x7fff001fed70 = v3591;

    // 0x180b37eb7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t435;
    *(uint8_t*)0x7fff001fed96 = t436;
    *(uint8_t*)0x7fff001fed95 = t437;
    *(uint8_t*)0x7fff001fed94 = t438;
    *(uint8_t*)0x7fff001fed93 = t439;
    *(uint8_t*)0x7fff001fed92 = t440;
    *(uint8_t*)0x7fff001fed91 = t441;
    *(uint64_t*)0x7fff001fed90 = v3604;

    // 0x180b37ec6: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3617;

    // 0x180b37ed5: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v3630;

    // 0x180b37ee4: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3643;

    // 0x180b37ef3: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = t442;
    *(uint8_t*)0x7fff001fec76 = t443;
    *(uint8_t*)0x7fff001fec75 = t444;
    *(uint8_t*)0x7fff001fec74 = t445;
    *(uint8_t*)0x7fff001fec73 = t446;
    *(uint8_t*)0x7fff001fec72 = t447;
    *(uint8_t*)0x7fff001fec71 = t448;
    *(uint64_t*)0x7fff001fec70 = v3656;

    // 0x180b37f02: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3669;

    // 0x180b37f11: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3682;

    // 0x180b37f1c: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3695;

    // 0x180b37fc1: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3878;

    // 0x180b38004: movdqu xmmword ptr [r14 + r10], xmm1
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x180b3800a: mov qword ptr [rbp - 0x188], r12
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x180b38019: movdqu xmmword ptr [r12 + r13], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x180b38022: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3915;

    // 0x180b38040: mov qword ptr [r15 + r11], r13
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v4006;

    // 0x180b38092: mov qword ptr [r15 + r11], r12
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v4085;

    // 0x180b3809d: mov byte ptr [rbx + rcx], r11b
    *(uint8_t*)0x7fff001ff080 = t449;
    *(uint8_t*)0x7fff001ff080 = t449;

    // 0x180b380a5: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4112;

    // 0x180b380cd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3710;

    // 0x180b380e5: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4185;

    // 0x180b38188: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4273;

    // 0x180b381a7: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b381cb: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4445;

    // 0x180b381d9: cmp r10, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b382f5: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v4797;

    // 0x180b38341: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9d039dcd18684cc5;

    // 0x180b38354: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4904;

    // 0x180b3838a: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v4975;

    // 0x180b3846e: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5241;

    // 0x180b3848b: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4623;

    // 0x180b384c0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xda8ced08273b4dd6;

    // 0x180b38500: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5408;

    // 0x180b3850e: mov qword ptr [rbp - 0x178], r11
    *(uint64_t*)0x7fff001fecb8 = v5439;

    // 0x180b3858a: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5222;

    // 0x180b385af: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5644;

    // 0x180b385c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38608: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b3860e: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v5759;

    // 0x180b38659: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38661: mov dword ptr [rbp - 0x7c], eax
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x180b386c6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t450;
    *(uint8_t*)0x7fff001fed16 = t451;
    *(uint8_t*)0x7fff001fed15 = t452;
    *(uint8_t*)0x7fff001fed14 = t453;
    *(uint8_t*)0x7fff001fed13 = t454;
    *(uint8_t*)0x7fff001fed12 = t455;
    *(uint8_t*)0x7fff001fed11 = t456;
    *(uint64_t*)0x7fff001fed10 = v6005;

    // 0x180b386ea: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v6034;

    // 0x180b386f4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6047;

    // 0x180b38716: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6087;

    // 0x180b3875e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6158;

    // 0x180b38769: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t461;
    *(uint8_t*)0x7fff001fed2a = t462;
    *(uint8_t*)0x7fff001fed29 = t463;
    *(uint64_t*)0x7fff001fed28 = v6180;

    // 0x180b38793: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v6226;

    // 0x180b387ab: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6254;

    // 0x180b387c8: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6303;

    // 0x180b38875: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t464;
    *(uint8_t*)0x7fff001fed46 = t465;
    *(uint8_t*)0x7fff001fed45 = t466;
    *(uint8_t*)0x7fff001fed44 = t467;
    *(uint8_t*)0x7fff001fed43 = t468;
    *(uint8_t*)0x7fff001fed42 = t469;
    *(uint8_t*)0x7fff001fed41 = t470;
    *(uint64_t*)0x7fff001fed40 = v6516;

    // 0x180b3887f: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t471;
    *(uint8_t*)0x7fff001fed3e = t472;
    *(uint8_t*)0x7fff001fed3d = t473;
    *(uint8_t*)0x7fff001fed3c = t474;
    *(uint8_t*)0x7fff001fed3b = t475;
    *(uint8_t*)0x7fff001fed3a = t476;
    *(uint8_t*)0x7fff001fed39 = t477;
    *(uint64_t*)0x7fff001fed38 = v6529;

    // 0x180b3888d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t478;
    *(uint8_t*)0x7fff001fed26 = t479;
    *(uint8_t*)0x7fff001fed25 = t480;
    *(uint8_t*)0x7fff001fed24 = t481;
    *(uint8_t*)0x7fff001fed23 = t482;
    *(uint8_t*)0x7fff001fed22 = t483;
    *(uint8_t*)0x7fff001fed21 = t484;
    *(uint64_t*)0x7fff001fed20 = v6549;

    // 0x180b3889b: cmp r14, r8
    *(bytes<0>*)<sym> = t485;

    // 0x180b388a1: adc r13d, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x180b388a4: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t487;
    *(uint8_t*)0x7fff001fed36 = t488;
    *(uint8_t*)0x7fff001fed35 = t489;
    *(uint8_t*)0x7fff001fed34 = t490;
    *(uint8_t*)0x7fff001fed33 = t491;
    *(uint8_t*)0x7fff001fed32 = t492;
    *(uint8_t*)0x7fff001fed31 = t493;
    *(uint64_t*)0x7fff001fed30 = v6587;

    // 0x180b388b2: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t494;
    *(uint8_t*)0x7fff001fed1e = t495;
    *(uint8_t*)0x7fff001fed1d = t496;
    *(uint8_t*)0x7fff001fed1c = t497;
    *(uint8_t*)0x7fff001fed1b = t498;
    *(uint8_t*)0x7fff001fed1a = t499;
    *(uint8_t*)0x7fff001fed19 = t500;
    *(uint64_t*)0x7fff001fed18 = v6613;

    // 0x180b38912: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v6731;

    // 0x180b38971: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b3898d: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v6646;

    // 0x180b389cd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6999;

    // 0x180b389d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7019;

    // 0x180b38a8d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t508;
    *(uint8_t*)0x7fff001fee0e = t509;
    *(uint8_t*)0x7fff001fee0d = t510;
    *(uint8_t*)0x7fff001fee0c = t511;
    *(uint8_t*)0x7fff001fee0b = t512;
    *(uint8_t*)0x7fff001fee0a = t513;
    *(uint8_t*)0x7fff001fee09 = t514;
    *(uint64_t*)0x7fff001fee08 = v7224;

    // 0x180b38b5f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v7474;

    // 0x180b38b9b: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38ba9: cmp esi, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b38bb7: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38bd3: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38bf5: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t515;
    *(uint8_t*)0x7fff001fee46 = t516;
    *(uint8_t*)0x7fff001fee45 = t517;
    *(uint8_t*)0x7fff001fee44 = t518;
    *(uint8_t*)0x7fff001fee43 = t519;
    *(uint8_t*)0x7fff001fee42 = t520;
    *(uint8_t*)0x7fff001fee41 = t521;
    *(uint64_t*)0x7fff001fee40 = v7719;

    // 0x180b38bff: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t522;
    *(uint8_t*)0x7fff001fee4e = t523;
    *(uint8_t*)0x7fff001fee4d = t524;
    *(uint8_t*)0x7fff001fee4c = t525;
    *(uint8_t*)0x7fff001fee4b = t526;
    *(uint8_t*)0x7fff001fee4a = t527;
    *(uint8_t*)0x7fff001fee49 = t528;
    *(uint64_t*)0x7fff001fee48 = v7734;

    // 0x180b38c03: mov qword ptr [rcx + 0x38], r13
    *(uint64_t*)0x7fff001fee78 = v6652;

    // 0x180b38c07: mov qword ptr [rcx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v6796;

    // 0x180b38c0b: mov qword ptr [rcx + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v6959;

    // 0x180b38c1d: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38c23: mov qword ptr [rcx + 0xa0], r14
    *(uint64_t*)0x7fff001feee0 = v7071;

    // 0x180b38c30: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b38cb6: or ebx, edi
    *(bytes<0>*)<sym> = t536;

    // 0x180b38cb8: cmp rsi, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t537;

    // 0x180b38cbf: adc r14d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x180b38cc5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t539;

    // 0x180b38cc8: sbb r14d, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x180b38ccf: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t541;
    *(uint8_t*)0x7fff001feefe = t542;
    *(uint8_t*)0x7fff001feefd = t543;
    *(uint8_t*)0x7fff001feefc = t544;
    *(uint8_t*)0x7fff001feefb = t545;
    *(uint8_t*)0x7fff001feefa = t546;
    *(uint8_t*)0x7fff001feef9 = t547;
    *(uint64_t*)0x7fff001feef8 = v8058;

    // 0x180b38d1f: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t548;

    // 0x180b38d2a: adc r10d, 0
    *(bytes<0>*)<sym> = t549;

    // 0x180b38d2e: mov qword ptr [r12 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v8126;

    // 0x180b38d70: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v8269;

    // 0x180b38d97: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t550;
    *(uint8_t*)0x7fff001fef3e = t551;
    *(uint8_t*)0x7fff001fef3d = t552;
    *(uint8_t*)0x7fff001fef3c = t553;
    *(uint8_t*)0x7fff001fef3b = t554;
    *(uint8_t*)0x7fff001fef3a = t555;
    *(uint8_t*)0x7fff001fef39 = t556;
    *(uint64_t*)0x7fff001fef38 = v8320;

    // 0x180b38ddf: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v8411;

    // 0x180b38e96: mov qword ptr [r12 + 0x138], r15
    *(uint64_t*)0x7fff001fef78 = v8473;

    // 0x180b38e9e: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8609;

    // 0x180b38ea6: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v8617;

    // 0x180b38eca: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8678;

    // 0x180b38ee3: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t557;
    *(uint8_t*)0x7fff001fefbe = t558;
    *(uint8_t*)0x7fff001fefbd = t559;
    *(uint8_t*)0x7fff001fefbc = t560;
    *(uint8_t*)0x7fff001fefbb = t561;
    *(uint8_t*)0x7fff001fefba = t562;
    *(uint8_t*)0x7fff001fefb9 = t563;
    *(uint64_t*)0x7fff001fefb8 = v8711;

    // 0x180b38f24: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8777;

    // 0x180b38f2c: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8785;

    // 0x180b38f99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8897;

    // 0x180b38fab: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8916;

    // 0x180b38fbd: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8929;

    // 0x180b38fd2: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8944;

    // 0x1803cb785: call 0x180006dee
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x1803cb78a;

    // 0x180006dee: push r15
    *(uint64_t*)0x7fff001feff0 = v9207;

    // 0x180006df0: push r14
    *(uint8_t*)0x7fff001fefef = t564;
    *(uint8_t*)0x7fff001fefee = t565;
    *(uint8_t*)0x7fff001fefed = t566;
    *(uint8_t*)0x7fff001fefec = t567;
    *(uint8_t*)0x7fff001fefeb = t568;
    *(uint8_t*)0x7fff001fefea = t569;
    *(uint8_t*)0x7fff001fefe9 = t570;
    *(uint64_t*)0x7fff001fefe8 = v9211;

    // 0x180006df2: push r13
    *(uint64_t*)0x7fff001fefe0 = v9231;

    // 0x180006df4: push r12
    *(uint8_t*)0x7fff001fefdf = t571;
    *(uint8_t*)0x7fff001fefde = t572;
    *(uint8_t*)0x7fff001fefdd = t573;
    *(uint8_t*)0x7fff001fefdc = t574;
    *(uint8_t*)0x7fff001fefdb = t575;
    *(uint8_t*)0x7fff001fefda = t576;
    *(uint8_t*)0x7fff001fefd9 = t577;
    *(uint64_t*)0x7fff001fefd8 = v9221;

    // 0x180006df6: push rsi
    *(uint64_t*)0x7fff001fefd0 = v9227;

    // 0x180006df7: push rdi
    *(uint8_t*)0x7fff001fefcf = t578;
    *(uint8_t*)0x7fff001fefce = t579;
    *(uint8_t*)0x7fff001fefcd = t580;
    *(uint8_t*)0x7fff001fefcc = t581;
    *(uint8_t*)0x7fff001fefcb = t582;
    *(uint8_t*)0x7fff001fefca = t583;
    *(uint8_t*)0x7fff001fefc9 = t584;
    *(uint64_t*)0x7fff001fefc8 = v9185;

    // 0x180006df8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t585;
    *(uint8_t*)0x7fff001fefc6 = t586;
    *(uint8_t*)0x7fff001fefc5 = t587;
    *(uint8_t*)0x7fff001fefc4 = t588;
    *(uint8_t*)0x7fff001fefc3 = t589;
    *(uint8_t*)0x7fff001fefc2 = t590;
    *(uint8_t*)0x7fff001fefc1 = t591;
    *(uint64_t*)0x7fff001fefc0 = v9241;

    // 0x180006df9: push rbx
    *(uint64_t*)0x7fff001fefb8 = v9219;

    // 0x180006e59: cmp r11, rcx
    *(bytes<0>*)<sym> = v9371;

    // 0x180007002: mov qword ptr [rsi + 0x10], rbp
    *(uint8_t*)0x7fff001ff0b7 = t592;
    *(uint8_t*)0x7fff001ff0b6 = t593;
    *(uint8_t*)0x7fff001ff0b5 = t594;
    *(uint8_t*)0x7fff001ff0b4 = t595;
    *(uint8_t*)0x7fff001ff0b3 = t596;
    *(uint8_t*)0x7fff001ff0b2 = t597;
    *(uint8_t*)0x7fff001ff0b1 = t598;
    *(uint64_t*)0x7fff001ff0b0 = v9442;

    // 0x180007010: cmp r15, r14
    *(bytes<0>*)<sym> = 0xb61deca456c79293;

    // 0x180007024: call 0x180291f30
    *(uint64_t*)0x7fff001fef68 = 0x180007029;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t599;

    // 0x180007029: mov byte ptr [rdi + rbp], 0
    *(uint8_t*)0x7fff001ff0a0 = 0x0;

    // 0x1803cb792: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x1803cb797;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v9560;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9544;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9629;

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
    *(uint8_t*)0x7fff001fee7f = t607;
    *(uint8_t*)0x7fff001fee7e = t608;
    *(uint8_t*)0x7fff001fee7d = t609;
    *(uint8_t*)0x7fff001fee7c = t610;
    *(uint8_t*)0x7fff001fee7b = t611;
    *(uint8_t*)0x7fff001fee7a = t612;
    *(uint8_t*)0x7fff001fee79 = t613;
    *(uint64_t*)0x7fff001fee78 = v9498;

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
    *(uint64_t*)0x7fff001fee28 = v9643;

    // 0x180390248: push rbx
    *(uint64_t*)0x7fff001fee20 = v9554;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9754;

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
    *(uint64_t*)0x7fff001feeb8 = v9494;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v9496;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
    *(uint64_t*)0x7fff001feec8 = v9371;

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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf1;
    *(uint64_t*)0x7fff001feee0 = v9575;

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
    *(uint8_t*)0x7fff001feeff = t621;
    *(uint8_t*)0x7fff001feefe = t622;
    *(uint8_t*)0x7fff001feefd = t623;
    *(uint8_t*)0x7fff001feefc = t624;
    *(uint8_t*)0x7fff001feefb = t625;
    *(uint8_t*)0x7fff001feefa = t626;
    *(uint8_t*)0x7fff001feef9 = t627;
    *(uint64_t*)0x7fff001feef8 = v9572;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9770;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9918;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9528;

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
    *(uint64_t*)0x7fff001fef30 = v9767;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t628;
    *(uint8_t*)0x7fff001fef3e = t629;
    *(uint8_t*)0x7fff001fef3d = t630;
    *(uint8_t*)0x7fff001fef3c = t631;
    *(uint8_t*)0x7fff001fef3b = t632;
    *(uint8_t*)0x7fff001fef3a = t633;
    *(uint8_t*)0x7fff001fef39 = t634;
    *(uint64_t*)0x7fff001fef38 = v9566;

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
    *(uint64_t*)0x7fff001fef60 = v9563;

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
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x7f;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x1f;
    *(uint8_t*)0x7fff001fef79 = 0xf0;
    *(uint64_t*)0x7fff001fef78 = v9569;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v9931;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t635;
    *(uint8_t*)0x7fff001fefbe = t636;
    *(uint8_t*)0x7fff001fefbd = t637;
    *(uint8_t*)0x7fff001fefbc = t638;
    *(uint8_t*)0x7fff001fefbb = t639;
    *(uint8_t*)0x7fff001fefba = t640;
    *(uint8_t*)0x7fff001fefb9 = t641;
    *(uint64_t*)0x7fff001fefb8 = v9557;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9514;

    // 0x1803cb7a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10197;

    // 0x1814296b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10230;

    // 0x1814296c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10251;

    // 0x1806c8971: push rbp
    *(uint8_t*)0x7fff001fee37 = t635;
    *(uint8_t*)0x7fff001fee36 = t636;
    *(uint8_t*)0x7fff001fee35 = t637;
    *(uint8_t*)0x7fff001fee34 = t638;
    *(uint8_t*)0x7fff001fee33 = t639;
    *(uint8_t*)0x7fff001fee32 = t640;
    *(uint8_t*)0x7fff001fee31 = t641;
    *(uint64_t*)0x7fff001fee30 = v9557;

    // 0x1806c89ad: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xea84ee9303247627;

    // 0x1806c89b3: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v10344;

    // 0x1806c89c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xea84ee9303247628;

    // 0x1806c89c9: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10316;

    // 0x1806c89f1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10385;

    // 0x1806c89fb: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10440;

    // 0x1806c8ac2: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v10193;

    // 0x1806c8b6f: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v10870;

    // 0x1806c8b8b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v10906;

    // 0x1806c8ba3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10942;

    // 0x1806c8c22: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v10487;

    // 0x1806c8cb4: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v11265;

    // 0x1806c8cca: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x28;
    *(uint8_t*)0x7fff001fec8e = 0x28;
    *(uint8_t*)0x7fff001fec8d = 0x31;
    *(uint8_t*)0x7fff001fec8c = 0xa1;
    *(uint8_t*)0x7fff001fec8b = 0x8e;
    *(uint8_t*)0x7fff001fec8a = 0xc6;
    *(uint8_t*)0x7fff001fec89 = 0x3e;
    *(uint64_t*)0x7fff001fec88 = v11290;

    // 0x1806c8ce9: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v11320;

    // 0x1806c8d1f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11393;

    // 0x1806c8d3e: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v11443;

    // 0x1806c8d62: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t642;
    *(uint8_t*)0x7fff001fec96 = t643;
    *(uint8_t*)0x7fff001fec95 = t644;
    *(uint8_t*)0x7fff001fec94 = t645;
    *(uint8_t*)0x7fff001fec93 = t646;
    *(uint8_t*)0x7fff001fec92 = t647;
    *(uint8_t*)0x7fff001fec91 = t648;
    *(uint64_t*)0x7fff001fec90 = v11492;

    // 0x1806c8d83: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffff00000010;

    // 0x1806c8d91: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c8d94: adc r8d, r13d
    *(bytes<0>*)<sym> = t649;

    // 0x1806c8d9d: cmp rcx, r15
    *(bytes<0>*)<sym> = v11474;

    // 0x1806c8da7: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v11593;

    // 0x1806c8db2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t650;
    *(uint8_t*)0x7fff001fedfe = t651;
    *(uint8_t*)0x7fff001fedfd = t652;
    *(uint8_t*)0x7fff001fedfc = t653;
    *(uint8_t*)0x7fff001fedfb = t654;
    *(uint8_t*)0x7fff001fedfa = t655;
    *(uint8_t*)0x7fff001fedf9 = t656;
    *(uint64_t*)0x7fff001fedf8 = v11606;

    // 0x1806c8dba: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t657;
    *(uint8_t*)0x7fff001fed96 = t658;
    *(uint8_t*)0x7fff001fed95 = t659;
    *(uint8_t*)0x7fff001fed94 = t660;
    *(uint8_t*)0x7fff001fed93 = t661;
    *(uint8_t*)0x7fff001fed92 = t662;
    *(uint8_t*)0x7fff001fed91 = t663;
    *(uint64_t*)0x7fff001fed90 = v11619;

    // 0x1806c8dc5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v11632;

    // 0x1806c8dd3: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v11645;

    // 0x1806c8de1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v11658;

    // 0x1806c8df3: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t671;
    *(uint8_t*)0x7fff001fecbe = t672;
    *(uint8_t*)0x7fff001fecbd = t673;
    *(uint8_t*)0x7fff001fecbc = t674;
    *(uint8_t*)0x7fff001fecbb = t675;
    *(uint8_t*)0x7fff001fecba = t676;
    *(uint8_t*)0x7fff001fecb9 = t677;
    *(uint64_t*)0x7fff001fecb8 = v11673;

    // 0x1806c8e01: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x80;
    *(uint8_t*)0x7fff001fecaa = 0x29;
    *(uint8_t*)0x7fff001feca9 = 0x1f;
    *(uint64_t*)0x7fff001feca8 = v11686;

    // 0x1806c8e0f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t678;
    *(uint8_t*)0x7fff001fecb6 = t679;
    *(uint8_t*)0x7fff001fecb5 = t680;
    *(uint8_t*)0x7fff001fecb4 = t681;
    *(uint8_t*)0x7fff001fecb3 = t682;
    *(uint8_t*)0x7fff001fecb2 = t683;
    *(uint8_t*)0x7fff001fecb1 = t684;
    *(uint64_t*)0x7fff001fecb0 = v11699;

    // 0x1806c8e1d: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11712;

    // 0x1806c8e36: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11729;

    // 0x1806c8e5e: cmp qword ptr [rbp - 8], rax
    *(bytes<0>*)<sym> = 0xca4ca27068bd7e96;

    // 0x1806c8e78: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11802;

    // 0x1806c8eaa: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v11873;

    // 0x1806c8eb7: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v11888;

    // 0x1806c8ec2: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v11908;

    // 0x1806c8ed0: cmp rdi, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c8eed: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v11857;

    // 0x1806c8f19: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v12016;

    // 0x1806c8f23: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v12033;

    // 0x1806c8f3c: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v12069;

    // 0x1806c8f40: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffff734657ac0;

    // 0x1806c8f5e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12128;

    // 0x1806c8f6d: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v12147;

    // 0x1806c8f79: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12167;

    // 0x1806c8f99: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v12203;

    // 0x1806c8fbb: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x127;

    // 0x1806c8fe7: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1806c8ff2: cmp r14b, 5
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1806c8ff9: cmp r14b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806c901b: test r10b, r10b
    *(bytes<0>*)<sym> = 0x2;

    // 0x1806c9025: cmp dil, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x1806c9030: cmp r12b, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1806c9037: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x1806c9044: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x6e;
    *(uint8_t*)0x7fff001feca2 = 0x28;
    *(uint8_t*)0x7fff001feca1 = 0xed;
    *(uint64_t*)0x7fff001feca0 = v12474;

    // 0x1806c9060: mov dword ptr [rbp - 0xb4], esi
    *(uint32_t*)0x7fff001fed7c = 0xdc51d;

    // 0x1806c9161: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v12814;

    // 0x1806c916b: movzx r13d, byte ptr [r9 + rax]
    *(bytes<0>*)<sym> = t685;

    // 0x1806c91d2: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12952;

    // 0x1806c9203: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12996;

    // 0x1806c921c: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v13036;

    // 0x1806c9265: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v13123;

    // 0x1806c92b3: cmp r14, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x1806c92ba: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v13234;

    // 0x1806c92f4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13293;

    // 0x1806c93f0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v13574;

    // 0x1806c943d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc81bc4c314edd49f;

    // 0x1806c9472: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v13733;

    // 0x1806c9480: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v13762;

    // 0x1806c94c3: cmp rax, 1
    *(bytes<0>*)<sym> = 0x8cb9a853f;

    // 0x1806c94d2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffc80000000;

    // 0x1806c95c6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8738466925229a9a;

    // 0x1806c9608: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v14246;

    // 0x1806c9643: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v14193;

    // 0x1806c964e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14365;

    // 0x1806c9689: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t687;
    *(uint8_t*)0x7fff001fedfe = t688;
    *(uint8_t*)0x7fff001fedfd = t689;
    *(uint8_t*)0x7fff001fedfc = t690;
    *(uint8_t*)0x7fff001fedfb = t691;
    *(uint8_t*)0x7fff001fedfa = t692;
    *(uint8_t*)0x7fff001fedf9 = t693;
    *(uint64_t*)0x7fff001fedf8 = v14445;

    // 0x1806c9695: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v14466;

    // 0x1806c96b3: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v14504;

    // 0x1806c96c1: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v14526;

    // 0x1806c96ca: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c96d3: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806c96f7: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c983b: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v14979;

    // 0x1806c98bb: mov ecx, edx
    *(bytes<0>*)<sym> = t694;

    // 0x1806c98bd: xor ecx, edi
    *(bytes<0>*)<sym> = t695;

    // 0x1806c98fa: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v15263;

    // 0x1806c9904: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t696;
    *(uint8_t*)0x7fff001fed96 = t697;
    *(uint8_t*)0x7fff001fed95 = t698;
    *(uint8_t*)0x7fff001fed94 = t699;
    *(uint8_t*)0x7fff001fed93 = t700;
    *(uint8_t*)0x7fff001fed92 = t701;
    *(uint8_t*)0x7fff001fed91 = t702;
    *(uint64_t*)0x7fff001fed90 = v15287;

    // 0x1806c991c: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v15172;

    // 0x1806c994b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v15389;

    // 0x1806c99bc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15484;

    // 0x1806c99da: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v15507;

    // 0x1806c99e9: cmp rcx, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v15469;

    // 0x1806c99ed: adc r8d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t703;

    // 0x1806c9a24: cmp rax, qword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806c9a5a: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v15690;

    // 0x1806c9a91: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v15807;

    // 0x1806c9a9c: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v15829;

    // 0x1806c9acd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t704;
    *(uint8_t*)0x7fff001fedd6 = t705;
    *(uint8_t*)0x7fff001fedd5 = t706;
    *(uint8_t*)0x7fff001fedd4 = t707;
    *(uint8_t*)0x7fff001fedd3 = t708;
    *(uint8_t*)0x7fff001fedd2 = t709;
    *(uint8_t*)0x7fff001fedd1 = t710;
    *(uint64_t*)0x7fff001fedd0 = v15870;

    // 0x1806c9ad4: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t711;
    *(uint8_t*)0x7fff001fedbe = t712;
    *(uint8_t*)0x7fff001fedbd = t713;
    *(uint8_t*)0x7fff001fedbc = t714;
    *(uint8_t*)0x7fff001fedbb = t715;
    *(uint8_t*)0x7fff001fedba = t716;
    *(uint8_t*)0x7fff001fedb9 = t717;
    *(uint64_t*)0x7fff001fedb8 = v15889;

    // 0x1806c9b9f: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x49c5;

    // 0x1806c9bbc: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffe9520;

    // 0x1806c9bc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16209;

    // 0x1806c9c01: cmp dl, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x1806c9c07: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806c9c2f: cmp sil, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x1806c9c50: cmp dl, r9b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1806c9c57: test r11b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1806c9c64: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c9c6a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c9c81: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1806c9ca1: test al, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1806c9cb5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v16591;

    // 0x1806c9cf4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t718;
    *(uint8_t*)0x7fff001fedae = t719;
    *(uint8_t*)0x7fff001fedad = t720;
    *(uint8_t*)0x7fff001fedac = t721;
    *(uint8_t*)0x7fff001fedab = t722;
    *(uint8_t*)0x7fff001fedaa = t723;
    *(uint8_t*)0x7fff001feda9 = t724;
    *(uint64_t*)0x7fff001feda8 = v16703;

    // 0x1806c9d39: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806c9d68: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3;

    // 0x1806c9d80: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c9dac: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3fe;

    // 0x1806c9dc1: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c9dda: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17039;

    // 0x1806c9de5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v17039;

    // 0x1806c9df0: mov qword ptr [r12 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v17065;

    // 0x1806c9dfc: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t725;
    *(uint8_t*)0x7fff001fee7e = t726;
    *(uint8_t*)0x7fff001fee7d = t727;
    *(uint8_t*)0x7fff001fee7c = t728;
    *(uint8_t*)0x7fff001fee7b = t729;
    *(uint8_t*)0x7fff001fee7a = t730;
    *(uint8_t*)0x7fff001fee79 = t731;
    *(uint64_t*)0x7fff001fee78 = v17078;

    // 0x1806c9e08: mov qword ptr [r12 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v17091;

    // 0x1806c9e28: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf1;
    *(uint64_t*)0x7fff001feec0 = v17150;

    // 0x1806c9e37: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t732;
    *(uint8_t*)0x7fff001feece = t733;
    *(uint8_t*)0x7fff001feecd = t734;
    *(uint8_t*)0x7fff001feecc = t735;
    *(uint8_t*)0x7fff001feecb = t736;
    *(uint8_t*)0x7fff001feeca = t737;
    *(uint8_t*)0x7fff001feec9 = t738;
    *(uint64_t*)0x7fff001feec8 = v17163;

    // 0x1806c9e8d: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t739;
    *(uint8_t*)0x7fff001feefe = t740;
    *(uint8_t*)0x7fff001feefd = t741;
    *(uint8_t*)0x7fff001feefc = t742;
    *(uint8_t*)0x7fff001feefb = t743;
    *(uint8_t*)0x7fff001feefa = t744;
    *(uint8_t*)0x7fff001feef9 = t745;
    *(uint64_t*)0x7fff001feef8 = v17252;

    // 0x1806c9f11: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v17413;

    // 0x1806c9f4d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v17469;

    // 0x1806c9fef: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17688;

    // 0x1806ca00f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v17723;

    // 0x1806ca024: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v17766;

    // 0x1806ca0cf: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v17955;

    // 0x1806ca0d7: mov qword ptr [r12 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t746;
    *(uint8_t*)0x7fff001fefbe = t747;
    *(uint8_t*)0x7fff001fefbd = t748;
    *(uint8_t*)0x7fff001fefbc = t749;
    *(uint8_t*)0x7fff001fefbb = t750;
    *(uint8_t*)0x7fff001fefba = t751;
    *(uint8_t*)0x7fff001fefb9 = t752;
    *(uint64_t*)0x7fff001fefb8 = v17848;

    // 0x1806ca0ff: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v17999;

    // 0x1806ca157: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x43;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0x81;
    *(uint8_t*)0x7fff001fefdc = 0x43;
    *(uint8_t*)0x7fff001fefdb = 0x4;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0xe8;
    *(uint64_t*)0x7fff001fefd8 = v18088;

    // 0x1806ca1b2: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x72;
    *(uint8_t*)0x7fff001fefe6 = 0xc2;
    *(uint8_t*)0x7fff001fefe5 = 0xde;
    *(uint8_t*)0x7fff001fefe4 = 0xba;
    *(uint8_t*)0x7fff001fefe3 = 0x8a;
    *(uint8_t*)0x7fff001fefe2 = 0x95;
    *(uint8_t*)0x7fff001fefe1 = 0x64;
    *(uint64_t*)0x7fff001fefe0 = v18181;

    // 0x1806ca1c4: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x5f;
    *(uint8_t*)0x7fff001fefee = 0x28;
    *(uint8_t*)0x7fff001fefed = 0xd9;
    *(uint8_t*)0x7fff001fefec = 0x81;
    *(uint8_t*)0x7fff001fefeb = 0xd8;
    *(uint8_t*)0x7fff001fefea = 0x50;
    *(uint8_t*)0x7fff001fefe9 = 0x73;
    *(uint64_t*)0x7fff001fefe8 = v18200;

    // 0x1806ca1cc: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x77;
    *(uint8_t*)0x7fff001feff6 = 0x19;
    *(uint8_t*)0x7fff001feff5 = 0x41;
    *(uint8_t*)0x7fff001feff4 = 0x5f;
    *(uint8_t*)0x7fff001feff3 = 0x5a;
    *(uint8_t*)0x7fff001feff2 = 0x95;
    *(uint8_t*)0x7fff001feff1 = 0x6e;
    *(uint64_t*)0x7fff001feff0 = v18131;

    // 0x180ab5c18: push rbp
    *(uint8_t*)0x7fff001fee37 = t753;
    *(uint8_t*)0x7fff001fee36 = t754;
    *(uint8_t*)0x7fff001fee35 = t755;
    *(uint8_t*)0x7fff001fee34 = t756;
    *(uint8_t*)0x7fff001fee33 = t757;
    *(uint8_t*)0x7fff001fee32 = t758;
    *(uint8_t*)0x7fff001fee31 = t759;
    *(uint64_t*)0x7fff001fee30 = v18366;

    // 0x180ab5c27: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v18393;

    // 0x180ab5c33: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18406;

    // 0x180ab5c3f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t760;
    *(uint8_t*)0x7fff001fedb6 = t761;
    *(uint8_t*)0x7fff001fedb5 = t762;
    *(uint8_t*)0x7fff001fedb4 = t763;
    *(uint8_t*)0x7fff001fedb3 = t764;
    *(uint8_t*)0x7fff001fedb2 = t765;
    *(uint8_t*)0x7fff001fedb1 = t766;
    *(uint64_t*)0x7fff001fedb0 = v18419;

    // 0x180ab5c48: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v18432;

    // 0x180ab5c54: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v18445;

    // 0x180ab5c84: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3eb34027de5bafe;

    // 0x180ab5cd6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf1;
    *(uint64_t*)0x7fff001fece0 = v18561;

    // 0x180ab5ce5: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0x29;
    *(uint8_t*)0x7fff001fecd9 = 0x1f;
    *(uint64_t*)0x7fff001fecd8 = v18574;

    // 0x180ab5cf4: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v18587;

    // 0x180ab5d03: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v18600;

    // 0x180ab5d12: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t767;
    *(uint8_t*)0x7fff001fecce = t768;
    *(uint8_t*)0x7fff001feccd = t769;
    *(uint8_t*)0x7fff001feccc = t770;
    *(uint8_t*)0x7fff001feccb = t771;
    *(uint8_t*)0x7fff001fecca = t772;
    *(uint8_t*)0x7fff001fecc9 = t773;
    *(uint64_t*)0x7fff001fecc8 = v18613;

    // 0x180ab5d23: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v18553;

    // 0x180ab5d44: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v18490;

    // 0x180ab5d76: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v18708;

    // 0x180ab5dab: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v18458;

    // 0x180ab5dd0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v18804;

    // 0x180ab5dd4: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x43;
    *(uint8_t*)0x7fff001fed76 = 0x89;
    *(uint8_t*)0x7fff001fed75 = 0x81;
    *(uint8_t*)0x7fff001fed74 = 0x43;
    *(uint8_t*)0x7fff001fed73 = 0x4;
    *(uint8_t*)0x7fff001fed72 = 0x25;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v18460;

    // 0x180ab5df8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v18855;

    // 0x180ab5ef0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19146;

    // 0x180ab5f08: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19168;

    // 0x180ab5f11: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180ab5f19: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0xf;

    // 0x180ab5f28: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedd0 = 0xfffff1;

    // 0x180ab5f34: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180ab5f40: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0xffffff;

    // 0x180ab5f5b: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x180ab5f62: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x180ab5f6e: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab5fb0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19485;

    // 0x180ab5ff4: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v17052;

    // 0x180ab60b8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19808;

    // 0x180ab60d4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19838;

    // 0x180ab60e5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19860;

    // 0x180ab60fc: test esi, esi
    *(bytes<0>*)<sym> = 0x3fffff1;

    // 0x180ab6106: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180ab610f: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xfc000010;

    // 0x180ab611d: test edx, edx
    *(bytes<0>*)<sym> = 0x3ffffff;

    // 0x180ab612d: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x180ab6153: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20106;

    // 0x180ab61b0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20215;

    // 0x180ab61c0: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xff000008;

    // 0x180ab61dd: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x180ab62c1: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v20386;

    // 0x180ab62de: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0xff000fff;

    // 0x180ab62f0: cmp edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x180ab6312: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20693;

    // 0x180ab6319: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ab6326: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20721;

    // 0x180ab632f: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6340: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20765;

    // 0x180ab6362: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v20829;

    // 0x180ab6371: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v20851;

    // 0x180ab6382: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180ab6397: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20191;

    // 0x180ab63a4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20910;

    // 0x180ab63af: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfc000008;

    // 0x180ab63d2: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x180ab64f5: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x180ab6505: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab651e: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21437;

    // 0x180ab6531: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21459;

    // 0x180ab653a: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab654c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21495;

    // 0x180ab6568: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x180ab6612: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xec;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0x6f;
    *(uint8_t*)0x7fff001fed4c = 0x2f;
    *(uint8_t*)0x7fff001fed4b = 0x90;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xa5;
    *(uint64_t*)0x7fff001fed48 = v21764;

    // 0x180ab6626: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18800;

    // 0x180ab665a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xf1;
    *(uint8_t*)0x7fff001fedfe = 0xf3;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0x59;
    *(uint8_t*)0x7fff001fedfb = 0xe5;
    *(uint8_t*)0x7fff001fedfa = 0x2b;
    *(uint8_t*)0x7fff001fedf9 = 0x53;
    *(uint64_t*)0x7fff001fedf8 = v21862;

    // 0x180ab665e: add qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x19;
    *(uint8_t*)0x7fff001fedae = 0x8e;
    *(uint8_t*)0x7fff001fedad = 0xcc;
    *(uint8_t*)0x7fff001fedac = 0xd1;
    *(uint8_t*)0x7fff001fedab = 0xeb;
    *(uint8_t*)0x7fff001fedaa = 0x42;
    *(uint8_t*)0x7fff001feda9 = 0xcb;
    *(uint64_t*)0x7fff001feda8 = 0x198eccd1eb42cb44;

    // 0x180ab666e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xe;
    *(uint8_t*)0x7fff001fed2e = 0xc;
    *(uint8_t*)0x7fff001fed2d = 0x5d;
    *(uint8_t*)0x7fff001fed2c = 0xa6;
    *(uint8_t*)0x7fff001fed2b = 0x1a;
    *(uint8_t*)0x7fff001fed2a = 0xd4;
    *(uint8_t*)0x7fff001fed29 = 0xac;
    *(uint64_t*)0x7fff001fed28 = v21899;

    // 0x180ab6697: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v21953;

    // 0x180ab66d4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x54;
    *(uint8_t*)0x7fff001fed56 = 0xb1;
    *(uint8_t*)0x7fff001fed55 = 0x74;
    *(uint8_t*)0x7fff001fed54 = 0xb4;
    *(uint8_t*)0x7fff001fed53 = 0x57;
    *(uint8_t*)0x7fff001fed52 = 0x71;
    *(uint8_t*)0x7fff001fed51 = 0xc2;
    *(uint64_t*)0x7fff001fed50 = v22024;

    // 0x180ab679c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22256;

    // 0x180ab67c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22297;

    // 0x180ab6823: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6b8100872e6d3b98;

    // 0x180ab6876: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xd7;
    *(uint8_t*)0x7fff001fed3e = 0x5e;
    *(uint8_t*)0x7fff001fed3d = 0x3b;
    *(uint8_t*)0x7fff001fed3c = 0x8b;
    *(uint8_t*)0x7fff001fed3b = 0xe4;
    *(uint8_t*)0x7fff001fed3a = 0xc4;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v22503;

    // 0x180ab68a5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22478;

    // 0x180ab68c1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22593;

    // 0x180ab68f8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22704;

    // 0x180ab6903: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xc8;
    *(uint8_t*)0x7fff001fede6 = 0x2c;
    *(uint8_t*)0x7fff001fede5 = 0x53;
    *(uint8_t*)0x7fff001fede4 = 0xf3;
    *(uint8_t*)0x7fff001fede3 = 0x6;
    *(uint8_t*)0x7fff001fede2 = 0x3d;
    *(uint8_t*)0x7fff001fede1 = 0x98;
    *(uint64_t*)0x7fff001fede0 = v22721;

    // 0x180ab690e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22747;

    // 0x180ab691b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22767;

    // 0x180ab6941: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22799;

    // 0x180ab6970: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22430;

    // 0x180ab697c: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6984: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ab69aa: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6a09: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6a10: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ab6a3b: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6a78: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23309;

    // 0x180ab6a8a: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t774;
    *(uint8_t*)0x7fff001fedb6 = t775;
    *(uint8_t*)0x7fff001fedb5 = t776;
    *(uint8_t*)0x7fff001fedb4 = t777;
    *(uint8_t*)0x7fff001fedb3 = t778;
    *(uint8_t*)0x7fff001fedb2 = t779;
    *(uint8_t*)0x7fff001fedb1 = t780;
    *(uint64_t*)0x7fff001fedb0 = v23341;

    // 0x180ab6aa4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6aac: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ab6ad6: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6b15: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23574;

    // 0x180ab6b26: cmp dword ptr [rbp - 0x8c], r14d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ab6b33: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ab6b58: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6b6b: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab6b76: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0x53;
    *(uint8_t*)0x7fff001fee44 = 0xf3;
    *(uint8_t*)0x7fff001fee43 = 0x6;
    *(uint8_t*)0x7fff001fee42 = 0x3d;
    *(uint8_t*)0x7fff001fee41 = 0x98;
    *(uint64_t*)0x7fff001fee40 = v23747;

    // 0x180ab6b80: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v23760;

    // 0x180ab6bc8: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t781;
    *(uint8_t*)0x7fff001fee7e = t782;
    *(uint8_t*)0x7fff001fee7d = t783;
    *(uint8_t*)0x7fff001fee7c = t784;
    *(uint8_t*)0x7fff001fee7b = t785;
    *(uint8_t*)0x7fff001fee7a = t786;
    *(uint8_t*)0x7fff001fee79 = t787;
    *(uint64_t*)0x7fff001fee78 = v23879;

    // 0x180ab6c06: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v23966;

    // 0x180ab6c1d: cmp r12d, 0x28
    *(bytes<0>*)<sym> = 0xf;
```
