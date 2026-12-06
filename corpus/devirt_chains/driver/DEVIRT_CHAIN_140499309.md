# Devirtualized pseudocode — chain driver_140499309

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140499309` |
| seed | `0x583f421f9c32dfad` |
| insns_emulated | `3705` |
| expected_insns | `775` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 773 |
| raw mem_writes | 6731 |
| stmts after lifting | 1926 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 480 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c32
```

## CSE common sub-expressions

```
    t1 = (v2930 + v2794)
    t2 = zext<?>(v2944)
    t3 = zext<?>(v2952)
    t4 = zext<?>(v2955)
    t5 = (v2963 >> 0x1a)
    t6 = zext<?>(v2983)
    t7 = zext<?>(v2986)
    t8 = zext<?>(v3002)
    t9 = zext<?>(v3011)
   t10 = (v3003 << 0x1a)
   t11 = (v2956 | v3019)
   t12 = (v3033 >> 0x34)
   t13 = concat(extract<63:16>(v3035), (extract<15:0>(v3035) + zext<?>(v3044)))
   t14 = (v3192 & v3026)
   t15 = zext<?>(v3202)
   t16 = (v3203 << 0x34)
   t17 = (v3194 | v3205)
   t18 = (v3219 - v3212)
   t19 = (v3444 - v2932)
   t20 = (v3454 - v3373)
   t21 = (v3464 + v3456)
   t22 = (v3373 + v2932)
   t23 = (v3446 - v3520)
   t24 = (v3535 + v3527)
   t25 = (v3520 + v2932)
   t26 = zext<?>(v3731)
   t27 = zext<?>(v3734)
   t28 = zext<?>(v3742)
   t29 = zext<?>(v3745)
   t30 = (v3753 >> 0x1f)
   t31 = zext<?>(v3764)
   t32 = zext<?>(v3767)
   t33 = zext<?>(v3783)
   t34 = zext<?>(v3792)
   t35 = (v3784 << 0x1f)
   t36 = (v3746 | v3800)
   t37 = (v3814 >> 0x3e)
   t38 = concat(extract<63:8>(v3816), (extract<7:0>(v3816) + zext<?>(v3825)))
   t39 = (v3839 & v3807)
   t40 = zext<?>(v3849)
   t41 = (v3850 << 0x3e)
   t42 = (v3841 - v3695)
   t43 = (v3859 + v3852)
   t44 = (v3100 - v3576)
   t45 = (v3884 - v3877)
   t46 = (v3900 + v3892)
   t47 = (v3946 ^ v3942)
   t48 = (v3948 * v3942)
   t49 = (v3959 >> 0x3c)
   t50 = (v3968 >> 0x20)
   t51 = (v3970 >> (zext<64>(extract<7:0>(v3961)) & 0x3f))
   t52 = (v3977 ^ v3955)
   t53 = (v3755 ^ v3991)
   t54 = (v3993 * v3991)
   t55 = (v4004 >> 0x3c)
   t56 = (v4013 >> 0x20)
   t57 = (v4015 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
   t58 = (v3984 * v3942)
   t59 = (v4022 ^ v4000)
   t60 = (v4033 * v3991)
   t61 = (v4040 ^ v4029)
   t62 = (v4053 ^ v4051)
   t63 = (v4055 * v4051)
   t64 = (v4066 >> 0x3c)
   t65 = (v4075 >> 0x20)
   t66 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t67 = (v4091 ^ v4044)
   t68 = (v4084 ^ v4062)
   t69 = (v4100 * v4051)
   t70 = (v4107 ^ v4029)
   t71 = (v4118 ^ v4111)
   t72 = (v3867 - v3723)
   t73 = (v4120 | v4093)
   t74 = concat(0x0, ((v4151 == 1) ? 0x1 : 0x0))
   t75 = (v4157 ^ v4155)
   t76 = (v4159 * v4155)
   t77 = (v4170 >> 0x3c)
   t78 = (v4179 >> 0x20)
   t79 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t80 = (v4188 ^ v4166)
   t81 = (v4195 * v4155)
   t82 = (v4202 ^ v4029)
   t83 = concat(0x0, ((v4221 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4246)
   t85 = (v4254 * v4269)
   t86 = (v4288 * v4269)
   t87 = (v4301 * v4299)
   t88 = (v4295 + v4303)
   t89 = (v4370 ^ v4368)
   t90 = (v4372 * v4368)
   t91 = (v4383 >> 0x3c)
   t92 = (v4392 >> 0x20)
   t93 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t94 = (v4401 ^ v4379)
   t95 = (v4415 * v4368)
   t96 = (v4459 ^ v4029)
   t97 = (v4628 + v4463)
   t98 = (v4630 * v4256)
   t99 = (v4666 - v4638)
  t100 = (v4676 + v4638)
  t101 = (v4848 - v4855)
  t102 = (v4913 + v4863)
  t103 = (v4927 - v4855)
  t104 = (v5275 - v4855)
  t105 = (v5306 + v5298)
  t106 = (v4855 + v3061)
  t107 = (v5340 + v5332)
  t108 = (v5494 - v5496)
  t109 = zext<?>(v5604)
  t110 = zext<?>(v5612)
  t111 = zext<?>(v5636)
  t112 = (v5669 >> 0x19)
  t113 = zext<?>(v5678)
  t114 = zext<?>(v5681)
  t115 = concat(0x0, (((~(v5698) & ~(v5702)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((~(v5715) & ~(v5719)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5723)
  t118 = zext<?>(v5734)
  t119 = zext<?>(v5742)
  t120 = zext<?>(v5751)
  t121 = zext<?>(v5760)
  t122 = (v5752 << 0x19)
  t123 = (v5602 >> 0x32)
  t124 = zext<?>(v5798)
  t125 = concat(0x0, (((~(v5815) & ~(v5819)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5823)
  t127 = concat(0x0, ((v5844 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5848)
  t129 = zext<?>(v5856)
  t130 = concat(0x0, (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5946)
  t132 = zext<?>(v5955)
  t133 = concat(0x0, ((v5976 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5980)
  t135 = zext<?>(v5988)
  t136 = zext<?>(v5996)
  t137 = zext<?>(v6005)
  t138 = zext<?>(v6014)
  t139 = zext<?>(v6023)
  t140 = (v6032 & v5775)
  t141 = (v6024 << 0x32)
  t142 = (v6034 | v6041)
  t143 = (v6064 * v6066)
  t144 = (v6066 - v6048)
  t145 = (v6068 - v6048)
  t146 = (v6130 + v4463)
  t147 = (v6132 * v6140)
  t148 = (v6146 * v6140)
  t149 = (v6152 * v6140)
  t150 = (v6198 + v6154)
  t151 = (v6154 - v6210)
  t152 = (v6214 + v6222)
  t153 = (v6249 + v6241)
  t154 = (v6265 + v6222)
  t155 = (v6425 * v6432)
  t156 = (v6440 * v6442)
  t157 = (v6444 + v6438)
  t158 = (v6432 * v6442)
  t159 = (v6469 + v4303)
  t160 = (v6448 + v6458)
  t161 = (v6473 - v6458)
  t162 = (v6520 - v6142)
  t163 = (v6142 + v3061)
  t164 = (v6542 + v6534)
  t165 = (v6148 + v3102)
  t166 = (v6571 + v6210)
  t167 = (v6611 + v6603)
  t168 = (v6613 + v5356)
  t169 = (v6797 * v6795)
  t170 = (v6803 >> 0x20)
  t171 = (v6812 >> 0x3c)
  t172 = (v6805 >> (zext<64>(extract<7:0>(v6814)) & 0x3f))
  t173 = (v6821 ^ v6799)
  t174 = (v6830 * v6795)
  t175 = (v6837 ^ v6791)
  t176 = (v6862 * v6841)
  t177 = -(v6864)
  t178 = (v6880 * v6841)
  t179 = (v6886 ^ v6791)
  t180 = (v6888 ^ v6882)
  t181 = (v6902 * v6841)
  t182 = (v6908 - v6904)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2794)
  t268 = extract<55:48>(v2794)
  t269 = extract<47:40>(v2794)
  t270 = extract<39:32>(v2794)
  t271 = extract<31:24>(v2794)
  t272 = extract<23:16>(v2794)
  t273 = extract<15:8>(v2794)
  t274 = (extract<31:0>(v2792) & 0x3ffffff)
  t275 = extract<31:0>((0x1c + v2942))
  t276 = (v2952 & 0x3ffffff)
  t277 = extract<63:56>(v2942)
  t278 = extract<55:48>(v2942)
  t279 = extract<47:40>(v2942)
  t280 = extract<39:32>(v2942)
  t281 = extract<31:24>(v2942)
  t282 = extract<23:16>(v2942)
  t283 = extract<15:8>(v2942)
  t284 = extract<31:0>(v2976)
  t285 = (v2983 & 0x3ffffff)
  t286 = (v2955 - v2944)
  t287 = (extract<31:0>(v2976) + zext<?>(v2996))
  t288 = (0x3ffffff & v3002)
  t289 = (v3011 - v2986)
  t290 = extract<63:56>(v3074)
  t291 = extract<55:48>(v3074)
  t292 = extract<47:40>(v3074)
  t293 = extract<39:32>(v3074)
  t294 = extract<31:24>(v3074)
  t295 = extract<23:16>(v3074)
  t296 = extract<15:8>(v3074)
  t297 = extract<63:56>(v3115)
  t298 = extract<55:48>(v3115)
  t299 = extract<47:40>(v3115)
  t300 = extract<39:32>(v3115)
  t301 = extract<31:24>(v3115)
  t302 = extract<23:16>(v3115)
  t303 = extract<15:8>(v3115)
  t304 = extract<63:56>(v3141)
  t305 = extract<55:48>(v3141)
  t306 = extract<47:40>(v3141)
  t307 = extract<39:32>(v3141)
  t308 = extract<31:24>(v3141)
  t309 = extract<23:16>(v3141)
  t310 = extract<15:8>(v3141)
  t311 = extract<63:56>(v3154)
  t312 = extract<55:48>(v3154)
  t313 = extract<47:40>(v3154)
  t314 = extract<39:32>(v3154)
  t315 = extract<31:24>(v3154)
  t316 = extract<23:16>(v3154)
  t317 = extract<15:8>(v3154)
  t318 = extract<63:56>(v3167)
  t319 = extract<55:48>(v3167)
  t320 = extract<47:40>(v3167)
  t321 = extract<39:32>(v3167)
  t322 = extract<31:24>(v3167)
  t323 = extract<23:16>(v3167)
  t324 = extract<15:8>(v3167)
  t325 = (extract<15:0>(v3035) + zext<?>(v3044))
  t326 = zext<?>(v3201)
  t327 = extract<31:0>(v3729)
  t328 = (v3731 & 0x7fffffff)
  t329 = extract<31:0>((0x30 + v3729))
  t330 = (v3742 & 0x7fffffff)
  t331 = extract<31:0>(v3757)
  t332 = (v3764 & 0x7fffffff)
  t333 = (v3745 - v3734)
  t334 = (extract<31:0>(v3757) + zext<?>(v3777))
  t335 = (0x7fffffff & v3783)
  t336 = (v3792 - v3767)
  t337 = (extract<7:0>(v3816) + zext<?>(v3825))
  t338 = zext<?>(v3848)
  t339 = (v4206 - v4213)
  t340 = (extract<31:0>(v4244) & extract<31:0>(v4153))
  t341 = extract<63:56>(v4247)
  t342 = extract<55:48>(v4247)
  t343 = extract<47:40>(v4247)
  t344 = extract<39:32>(v4247)
  t345 = extract<31:24>(v4246)
  t346 = extract<23:16>(v4246)
  t347 = extract<15:8>(v4246)
  t348 = extract<63:56>(v4271)
  t349 = extract<55:48>(v4271)
  t350 = extract<47:40>(v4271)
  t351 = extract<39:32>(v4271)
  t352 = extract<31:24>(v4271)
  t353 = extract<23:16>(v4271)
  t354 = extract<15:8>(v4271)
  t355 = extract<63:56>(v4303)
  t356 = extract<55:48>(v4303)
  t357 = extract<47:40>(v4303)
  t358 = extract<39:32>(v4303)
  t359 = extract<31:24>(v4303)
  t360 = extract<23:16>(v4303)
  t361 = extract<15:8>(v4303)
  t362 = extract<63:56>(v4328)
  t363 = extract<55:48>(v4328)
  t364 = extract<47:40>(v4328)
  t365 = extract<39:32>(v4328)
  t366 = extract<31:24>(v4328)
  t367 = extract<23:16>(v4328)
  t368 = extract<15:8>(v4328)
  t369 = extract<63:56>(v4463)
  t370 = extract<55:48>(v4463)
  t371 = extract<47:40>(v4463)
  t372 = extract<39:32>(v4463)
  t373 = extract<31:24>(v4463)
  t374 = extract<23:16>(v4463)
  t375 = extract<15:8>(v4463)
  t376 = extract<63:56>(v5356)
  t377 = extract<55:48>(v5356)
  t378 = extract<47:40>(v5356)
  t379 = extract<39:32>(v5356)
  t380 = extract<31:24>(v5356)
  t381 = extract<23:16>(v5356)
  t382 = extract<15:8>(v5356)
  t383 = extract<63:56>(v5510)
  t384 = extract<55:48>(v5510)
  t385 = extract<47:40>(v5510)
  t386 = extract<39:32>(v5510)
  t387 = extract<31:24>(v5510)
  t388 = extract<23:16>(v5510)
  t389 = extract<15:8>(v5510)
  t390 = extract<31:0>(v5602)
  t391 = (v5612 & 0x1ffffff)
  t392 = extract<31:0>(v5671)
  t393 = -(v5636)
  t394 = (v5678 + extract<31:0>(v5704))
  t395 = (v5723 & 0x1ffffff)
  t396 = (v5723 - v5681)
  t397 = (v5742 - extract<31:0>(v5721))
  t398 = (0x1ffffff & v5751)
  t399 = extract<31:0>(v5782)
  t400 = -(v5734)
  t401 = (extract<31:0>(v5671) + extract<31:0>(v5704))
  t402 = (v5823 & 0x1ffffff)
  t403 = (extract<31:0>(v5846) & extract<31:0>(v5704))
  t404 = (v5848 | extract<31:0>(v5821))
  t405 = (v5760 - v5734)
  t406 = extract<63:56>(v5881)
  t407 = extract<55:48>(v5881)
  t408 = extract<47:40>(v5881)
  t409 = extract<39:32>(v5881)
  t410 = extract<31:24>(v5881)
  t411 = extract<23:16>(v5881)
  t412 = extract<15:8>(v5881)
  t413 = extract<63:56>(v5907)
  t414 = extract<55:48>(v5907)
  t415 = extract<47:40>(v5907)
  t416 = extract<39:32>(v5907)
  t417 = extract<31:24>(v5907)
  t418 = extract<23:16>(v5907)
  t419 = extract<15:8>(v5907)
  t420 = extract<63:56>(v5596)
  t421 = extract<55:48>(v5596)
  t422 = extract<47:40>(v5596)
  t423 = extract<39:32>(v5596)
  t424 = extract<31:24>(v5596)
  t425 = extract<23:16>(v5596)
  t426 = extract<15:8>(v5596)
  t427 = (v5681 + extract<31:0>(v5721))
  t428 = -(v5946)
  t429 = (v5955 & 0x1ffffff)
  t430 = (extract<31:0>(v5978) & extract<31:0>(v5721))
  t431 = (v5980 | extract<31:0>(v5933))
  t432 = (v5988 + v5798)
  t433 = (v6005 + v5856)
  t434 = (v6014 - v5996)
  t435 = extract<63:56>(v6092)
  t436 = extract<55:48>(v6092)
  t437 = extract<47:40>(v6092)
  t438 = extract<39:32>(v6092)
  t439 = extract<31:24>(v6092)
  t440 = extract<23:16>(v6092)
  t441 = extract<15:8>(v6092)
  t442 = extract<63:56>(v6111)
  t443 = extract<55:48>(v6111)
  t444 = extract<47:40>(v6111)
  t445 = extract<39:32>(v6111)
  t446 = extract<31:24>(v6111)
  t447 = extract<23:16>(v6111)
  t448 = extract<15:8>(v6111)
  t449 = extract<63:56>(v6347)
  t450 = extract<55:48>(v6347)
  t451 = extract<47:40>(v6347)
  t452 = extract<39:32>(v6347)
  t453 = extract<31:24>(v6347)
  t454 = extract<23:16>(v6347)
  t455 = extract<15:8>(v6347)
  t456 = extract<63:56>(v6501)
  t457 = extract<55:48>(v6501)
  t458 = extract<47:40>(v6501)
  t459 = extract<39:32>(v6501)
  t460 = extract<31:24>(v6501)
  t461 = extract<23:16>(v6501)
  t462 = extract<15:8>(v6501)
  t463 = extract<63:56>(v6552)
  t464 = extract<55:48>(v6552)
  t465 = extract<47:40>(v6552)
  t466 = extract<39:32>(v6552)
  t467 = extract<31:24>(v6552)
  t468 = extract<23:16>(v6552)
  t469 = extract<15:8>(v6552)
  t470 = extract<63:56>(v6669)
  t471 = extract<55:48>(v6669)
  t472 = extract<47:40>(v6669)
  t473 = extract<39:32>(v6669)
  t474 = extract<31:24>(v6669)
  t475 = extract<23:16>(v6669)
  t476 = extract<15:8>(v6669)
  t477 = extract<63:56>(v6677)
  t478 = extract<55:48>(v6677)
  t479 = extract<47:40>(v6677)
  t480 = extract<39:32>(v6677)
  t481 = extract<31:24>(v6677)
  t482 = extract<23:16>(v6677)
  t483 = extract<15:8>(v6677)
  t484 = extract<63:56>(v6709)
  t485 = extract<55:48>(v6709)
  t486 = extract<47:40>(v6709)
  t487 = extract<39:32>(v6709)
  t488 = extract<31:24>(v6709)
  t489 = extract<23:16>(v6709)
  t490 = extract<15:8>(v6709)
  t491 = extract<63:56>(v6707)
  t492 = extract<55:48>(v6707)
  t493 = extract<47:40>(v6707)
  t494 = extract<39:32>(v6707)
  t495 = extract<31:24>(v6707)
  t496 = extract<23:16>(v6707)
  t497 = extract<15:8>(v6707)
  t498 = extract<7:0>(v6855)
  t499 = (0x2 * extract<7:0>(v6855))
  t500 = (0x3 * extract<7:0>(v6855))
  t501 = (0x4 * extract<7:0>(v6855))
  t502 = (0x5 * extract<7:0>(v6855))
  t503 = (0x6 * extract<7:0>(v6855))
  t504 = (0x7 * extract<7:0>(v6855))
  t505 = (0x8 * extract<7:0>(v6855))
  t506 = (0x9 * extract<7:0>(v6855))
  t507 = (0xa * extract<7:0>(v6855))
  t508 = (0xb * extract<7:0>(v6855))
  t509 = (0xc * extract<7:0>(v6855))
  t510 = (0xd * extract<7:0>(v6855))
  t511 = (0xe * extract<7:0>(v6855))
  t512 = (0xf * extract<7:0>(v6855))
  t513 = (0x10 * extract<7:0>(v6855))
  t514 = (0x11 * extract<7:0>(v6855))
  t515 = (0x12 * extract<7:0>(v6855))
  t516 = (0x13 * extract<7:0>(v6855))
  t517 = (0x14 * extract<7:0>(v6855))
  t518 = (0x15 * extract<7:0>(v6855))
  t519 = (0x16 * extract<7:0>(v6855))
  t520 = (0x17 * extract<7:0>(v6855))
  t521 = (0x18 * extract<7:0>(v6855))
  t522 = (0x19 * extract<7:0>(v6855))
  t523 = (0x1a * extract<7:0>(v6855))
  t524 = (0x1b * extract<7:0>(v6855))
  t525 = (0x1c * extract<7:0>(v6855))
  t526 = (0x1d * extract<7:0>(v6855))
  t527 = (0x1e * extract<7:0>(v6855))
  t528 = (0x1f * extract<7:0>(v6855))
  t529 = (0x20 * extract<7:0>(v6855))
  t530 = (0x21 * extract<7:0>(v6855))
  t531 = (0x22 * extract<7:0>(v6855))
  t532 = (0x23 * extract<7:0>(v6855))
  t533 = (0x24 * extract<7:0>(v6855))
  t534 = (0x25 * extract<7:0>(v6855))
  t535 = (0x26 * extract<7:0>(v6855))
  t536 = (0x27 * extract<7:0>(v6855))
  t537 = (0x28 * extract<7:0>(v6855))
  t538 = (0x29 * extract<7:0>(v6855))
  t539 = (0x2a * extract<7:0>(v6855))
  t540 = (0x2b * extract<7:0>(v6855))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140061176: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142140584: mov rbp, rsp
    rbp = v2770;

    // 0x14214058e: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142140593: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x14214059f: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1421405a7: mov r10, r12
    r10 = v2673;

    // 0x1421405aa: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1421405e7: mov rdi, rdx
    rdi = v2869;

    // 0x1421405f4: mov rcx, rdx
    rcx = v2881;

    // 0x1421405f7: mov r13, rdx
    r13 = v2881;

    // 0x14214060a: imul rdx, rdi
    rdx = v2897;

    // 0x14214060e: mov r14, rdi
    r14 = v2871;

    // 0x142140618: mov r11, qword ptr [r10 + 0x158]
    r11 = v2059;

    // 0x14214061f: add r11, r8
    r11 = t1;

    // 0x142140627: mov rax, rsi
    rax = v2792;

    // 0x14214062a: and esi, ecx
    rsi = t2;

    // 0x14214062c: lea edi, [rax + 0x1c]
    rdi = t3;

    // 0x14214062f: and edi, ecx
    rdi = t4;

    // 0x142140631: mov r8, rax
    r8 = v2942;

    // 0x142140638: shr r8, 0x1a
    r8 = t5;

    // 0x14214063c: mov r9d, r8d
    r9 = t6;

    // 0x14214063f: and r9d, ecx
    r9 = t7;

    // 0x142140644: adc r8d, 0
    r8 = t8;

    // 0x142140648: and ecx, r8d
    rcx = t9;

    // 0x14214064b: shl r8, 0x1a
    r8 = t10;

    // 0x14214064f: or rdi, r8
    rdi = t11;

    // 0x142140652: mov r8, rax
    r8 = v2942;

    // 0x142140655: shr r8, 0x34
    r8 = t12;

    // 0x142140660: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x142140667: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x142140677: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x14214067b: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x142140686: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x142140694: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x14214069f: mov rax, qword ptr [r10 + 0xf8]
    rax = v2053;

    // 0x1421406ad: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x1421406bb: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x1421406d3: adc r8w, 0
    r8 = t13;

    // 0x1421406e2: and rdx, rdi
    rdx = t14;

    // 0x1421406e5: movzx edi, r8w
    rdi = t15;

    // 0x1421406e9: shl rdi, 0x34
    rdi = t16;

    // 0x1421406ed: or rdx, rdi
    rdx = t17;

    // 0x1421406f0: mov rdi, r13
    rdi = v2885;

    // 0x1421406f3: sub rdi, rdx
    rdi = t18;

    // 0x1421406f6: imul rdi, r14
    rdi = v3221;

    // 0x142140780: mov r15, r12
    r15 = v2811;

    // 0x142140786: mov r8, rdx
    r8 = v3429;

    // 0x14214078d: mov rax, r13
    rax = v2885;

    // 0x142140790: sub rax, r11
    rax = t19;

    // 0x142140793: mov rdx, rax
    rdx = v3446;

    // 0x142140796: sub rdx, rsi
    rdx = t20;

    // 0x1421407a3: add rdi, rdx
    rdi = t21;

    // 0x1421407a6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2839;

    // 0x1421407aa: or rdx, r8
    rdx = v3431;

    // 0x1421407b1: add rsi, r11
    rsi = t22;

    // 0x1421407b4: add rsi, rdi
    rsi = v3487;

    // 0x1421407c1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3128;

    // 0x1421407d6: sub rax, r12
    rax = t23;

    // 0x1421407e3: add rsi, rax
    rsi = t24;

    // 0x1421407e6: add r12, r11
    r12 = t25;

    // 0x1421407ed: add r12, rsi
    r12 = v3545;

    // 0x1421407fd: mov rax, r13
    rax = v2885;

    // 0x142140800: mov r14, qword ptr [rbp - 0x60]
    r14 = v3102;

    // 0x142140807: mov rsi, rax
    rsi = v3578;

    // 0x142140821: add r9, r8
    r9 = v3610;

    // 0x142140848: add r10, rsi
    r10 = v3657;

    // 0x142140858: mov rdi, r15
    rdi = v3427;

    // 0x14214085f: mov r8, r13
    r8 = v2885;

    // 0x142140875: imul r13, qword ptr [rbp - 8]
    r13 = v3715;

    // 0x14214087f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2794;

    // 0x142140883: mov esi, ebx
    rsi = t26;

    // 0x142140885: and esi, edx
    rsi = t27;

    // 0x142140887: lea eax, [rbx + 0x30]
    rax = t28;

    // 0x14214088a: and eax, edx
    rax = t29;

    // 0x14214088c: mov r11, rbx
    r11 = v3729;

    // 0x14214088f: mov r15, rbx
    r15 = v3729;

    // 0x142140892: shr r11, 0x1f
    r11 = t30;

    // 0x142140896: mov ebx, r11d
    rbx = t31;

    // 0x142140899: and ebx, edx
    rbx = t32;

    // 0x14214089d: adc r11d, 0
    r11 = t33;

    // 0x1421408a1: and edx, r11d
    rdx = t34;

    // 0x1421408a4: shl r11, 0x1f
    r11 = t35;

    // 0x1421408a8: or rax, r11
    rax = t36;

    // 0x1421408ab: mov rsi, r15
    rsi = v3755;

    // 0x1421408ae: shr rsi, 0x3e
    rsi = t37;

    // 0x1421408b4: adc sil, 0
    rsi = t38;

    // 0x1421408c2: and rdx, rax
    rdx = t39;

    // 0x1421408c5: movzx eax, sil
    rax = t40;

    // 0x1421408c9: shl rax, 0x3e
    rax = t41;

    // 0x1421408cd: sub rdx, r8
    rdx = t42;

    // 0x1421408d0: add rdx, rax
    rdx = t43;

    // 0x1421408e0: sub rcx, r14
    rcx = t44;

    // 0x1421408e3: sub rcx, rax
    rcx = t45;

    // 0x1421408f0: add r11, rcx
    r11 = t46;

    // 0x142140903: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3429;

    // 0x14214090b: add r8, r11
    r8 = v3920;

    // 0x142140918: mov rsi, r15
    rsi = v3755;

    // 0x14214091b: mov rbx, r15
    rbx = v3755;

    // 0x14214091e: xor rbx, r11
    rbx = t47;

    // 0x142140921: imul rbx, r11
    rbx = t48;

    // 0x142140925: mov rcx, rbx
    rcx = v3955;

    // 0x142140928: shr rcx, 0x3c
    rcx = t49;

    // 0x14214092c: mov rax, rbx
    rax = v3955;

    // 0x14214092f: shr rax, 0x20
    rax = t50;

    // 0x142140933: shr rax, cl
    rax = t51;

    // 0x142140936: xor rax, rbx
    rax = t52;

    // 0x142140943: xor r15, rbx
    r15 = t53;

    // 0x142140946: imul r15, rbx
    r15 = t54;

    // 0x14214094a: mov rcx, r15
    rcx = v4000;

    // 0x14214094d: shr rcx, 0x3c
    rcx = t55;

    // 0x142140951: mov r14, r15
    r14 = v4000;

    // 0x142140954: shr r14, 0x20
    r14 = t56;

    // 0x142140958: shr r14, cl
    r14 = t57;

    // 0x14214095b: imul rax, r11
    rax = t58;

    // 0x14214095f: xor r14, r15
    r14 = t59;

    // 0x142140962: imul r14, rbx
    r14 = t60;

    // 0x142140966: xor r14, rax
    r14 = t61;

    // 0x142140973: mov rbx, rsi
    rbx = v3944;

    // 0x142140976: xor rbx, r11
    rbx = t62;

    // 0x142140979: imul rbx, r11
    rbx = t63;

    // 0x14214097d: mov rcx, rbx
    rcx = v4062;

    // 0x142140980: shr rcx, 0x3c
    rcx = t64;

    // 0x142140984: mov r15, rbx
    r15 = v4062;

    // 0x142140987: shr r15, 0x20
    r15 = t65;

    // 0x14214098b: shr r15, cl
    r15 = t66;

    // 0x142140998: xor rcx, r14
    rcx = t67;

    // 0x14214099b: xor r15, rbx
    r15 = t68;

    // 0x14214099e: imul r15, r11
    r15 = t69;

    // 0x1421409a2: xor r15, rax
    r15 = t70;

    // 0x1421409af: xor rbx, r15
    rbx = t71;

    // 0x1421409b2: sub rdx, r13
    rdx = t72;

    // 0x1421409bc: or rbx, rcx
    rbx = t73;

    // 0x1421409bf: sete r11b
    r11 = t74;

    // 0x1421409cd: mov r14, rsi
    r14 = v3944;

    // 0x1421409d0: xor r14, rbx
    r14 = t75;

    // 0x1421409d3: imul r14, rbx
    r14 = t76;

    // 0x1421409d7: mov rcx, r14
    rcx = v4166;

    // 0x1421409da: shr rcx, 0x3c
    rcx = t77;

    // 0x1421409de: mov r15, r14
    r15 = v4166;

    // 0x1421409e1: shr r15, 0x20
    r15 = t78;

    // 0x1421409e5: shr r15, cl
    r15 = t79;

    // 0x1421409e8: xor r15, r14
    r15 = t80;

    // 0x1421409eb: imul r15, rbx
    r15 = t81;

    // 0x1421409ef: xor r15, rax
    r15 = t82;

    // 0x142140a24: sete cl
    rcx = t83;

    // 0x142140a27: and ecx, r11d
    rcx = t84;

    // 0x142140a2a: mov r9, rcx
    r9 = v4247;

    // 0x142140a2d: mov rbx, rcx
    rbx = v4247;

    // 0x142140a37: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3167;

    // 0x142140a3b: imul r9, rcx
    r9 = t85;

    // 0x142140a53: imul rdi, rcx
    rdi = t86;

    // 0x142140a61: mov rcx, r9
    rcx = v4271;

    // 0x142140a64: imul rcx, r11
    rcx = t87;

    // 0x142140a6f: add rdi, rcx
    rdi = t88;

    // 0x142140a7c: add rdi, qword ptr [rcx + r10]
    rdi = v4318;

    // 0x142140a9f: mov rdx, rsi
    rdx = v3944;

    // 0x142140aa2: xor rdx, rdi
    rdx = t89;

    // 0x142140aa5: imul rdx, rdi
    rdx = t90;

    // 0x142140aa9: mov rcx, rdx
    rcx = v4379;

    // 0x142140aac: shr rcx, 0x3c
    rcx = t91;

    // 0x142140ab0: mov rsi, rdx
    rsi = v4379;

    // 0x142140ab3: shr rsi, 0x20
    rsi = t92;

    // 0x142140ab7: shr rsi, cl
    rsi = t93;

    // 0x142140aba: xor rsi, rdx
    rsi = t94;

    // 0x142140abd: mov r10, rsi
    r10 = v4408;

    // 0x142140aca: mov r9, qword ptr [rbp - 0x30]
    r9 = v3128;

    // 0x142140ace: mov r8, r9
    r8 = v4419;

    // 0x142140ad1: xor r8, rdx
    r8 = v4417;

    // 0x142140ad8: mov rcx, r8
    rcx = v4430;

    // 0x142140adf: mov rsi, r8
    rsi = v4430;

    // 0x142140ae9: imul r10, rdi
    r10 = t95;

    // 0x142140aed: xor r10, rax
    r10 = t96;

    // 0x142140b08: mov rdi, r9
    rdi = v4419;

    // 0x142140b0b: xor rdi, rdx
    rdi = v4492;

    // 0x142140b12: mov rcx, rdi
    rcx = v4503;

    // 0x142140b19: mov rax, rdi
    rax = v4503;

    // 0x142140b37: mov rdi, r9
    rdi = v4419;

    // 0x142140b3a: mov r11, r9
    r11 = v4419;

    // 0x142140b3d: xor rdi, rdx
    rdi = v4550;

    // 0x142140b44: mov rcx, rdi
    rcx = v4563;

    // 0x142140b4b: mov r8, rdi
    r8 = v4563;

    // 0x142140b83: add rax, r10
    rax = t97;

    // 0x142140b86: imul rax, rbx
    rax = t98;

    // 0x142140b8a: mov r12, qword ptr [rbp - 0x70]
    r12 = v3427;

    // 0x142140b91: mov rbx, qword ptr [rbp - 8]
    rbx = v2871;

    // 0x142140ba8: sub r8, rax
    r8 = t99;

    // 0x142140bab: imul r8, rdi
    r8 = v4668;

    // 0x142140bbf: xor r9, rdi
    r9 = v4689;

    // 0x142140bc6: mov rcx, r9
    rcx = v4698;

    // 0x142140bcd: mov r10, r9
    r10 = v4698;

    // 0x142140bf5: mov r9, rdx
    r9 = v4769;

    // 0x142140c02: mov rdi, r11
    rdi = v4554;

    // 0x142140c05: mov r14, r11
    r14 = v4554;

    // 0x142140c08: xor rdi, rdx
    rdi = v4773;

    // 0x142140c0f: mov rcx, rdi
    rcx = v4786;

    // 0x142140c16: mov r10, rdi
    r10 = v4786;

    // 0x142140c26: mov r11, r9
    r11 = v4817;

    // 0x142140c37: add r8, rax
    r8 = t100;

    // 0x142140c3a: sub r10, r8
    r10 = t101;

    // 0x142140c47: mov rbx, r14
    rbx = v4777;

    // 0x142140c4a: mov r9, r14
    r9 = v4777;

    // 0x142140c4d: xor r9, rdi
    r9 = v4871;

    // 0x142140c54: mov rcx, r9
    rcx = v4884;

    // 0x142140c5b: mov rdx, r9
    rdx = v4884;

    // 0x142140c6f: add rax, r10
    rax = t102;

    // 0x142140c80: sub rsi, r8
    rsi = t103;

    // 0x142140c83: sub rsi, rax
    rsi = v4929;

    // 0x142140c97: mov r9, r14
    r9 = v4777;

    // 0x142140c9a: xor r9, rdi
    r9 = v4956;

    // 0x142140ca1: mov rcx, r9
    rcx = v4967;

    // 0x142140ca8: mov r10, r9
    r10 = v4967;

    // 0x142140cd3: mov r9, r14
    r9 = v4777;

    // 0x142140cd6: xor r9, rdx
    r9 = v5023;

    // 0x142140cdd: mov rcx, r9
    rcx = v5034;

    // 0x142140ce4: mov r11, r9
    r11 = v5034;

    // 0x142140d05: mov r14, r12
    r14 = v4642;

    // 0x142140d0b: mov r9, qword ptr [rbp - 0x10]
    r9 = v3429;

    // 0x142140d31: mov r9, rbx
    r9 = v4873;

    // 0x142140d34: xor r9, rdi
    r9 = v5136;

    // 0x142140d3b: mov rcx, r9
    rcx = v5147;

    // 0x142140d42: mov r11, r9
    r11 = v5147;

    // 0x142140d49: shr r11, cl
    r11 = v5162;

    // 0x142140d69: mov r13, rdi
    r13 = v5211;

    // 0x142140d76: mov r9, rbx
    r9 = v4873;

    // 0x142140d79: xor r9, rdi
    r9 = v5215;

    // 0x142140d80: mov rcx, r9
    rcx = v5226;

    // 0x142140d87: mov r11, r9
    r11 = v5226;

    // 0x142140da1: sub r11, r8
    r11 = t104;

    // 0x142140da4: sub r11, rax
    r11 = v5282;

    // 0x142140da7: sub r11, rsi
    r11 = v5290;

    // 0x142140db4: add rcx, r11
    rcx = t105;

    // 0x142140db7: add r8, qword ptr [rbp - 0x68]
    r8 = t106;

    // 0x142140dbb: add r8, rax
    r8 = v5316;

    // 0x142140dbe: add r8, rsi
    r8 = v5324;

    // 0x142140dcb: add rax, r8
    rax = t107;

    // 0x142140dd2: mov r8, r13
    r8 = v5257;

    // 0x142140dd5: add rax, rcx
    rax = v5342;

    // 0x142140ddc: mov rcx, r14
    rcx = v5090;

    // 0x142140de7: mov rdx, r15
    rdx = v4240;

    // 0x142140def: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3074;

    // 0x142140df3: sub rdi, rdx
    rdi = v5405;

    // 0x142140dfc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2839;

    // 0x142140e00: or rsi, rax
    rsi = v5417;

    // 0x142140e03: mov rcx, rsi
    rcx = v5426;

    // 0x142140e06: mov r13, rsi
    r13 = v5426;

    // 0x142140e09: or rcx, r12
    rcx = v5103;

    // 0x142140e0c: or rcx, r8
    rcx = v5354;

    // 0x142140e13: or rcx, qword ptr [rbp - 8]
    rcx = v4817;

    // 0x142140e17: mov rsi, rdi
    rsi = v5407;

    // 0x142140e1e: add rsi, rdx
    rsi = v5396;

    // 0x142140e25: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2942;

    // 0x142140e29: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3154;

    // 0x142140e30: sub rdx, rsi
    rdx = t108;

    // 0x142140e37: add rdx, rsi
    rdx = v5496;

    // 0x142140e3e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3087;

    // 0x142140e42: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4225;

    // 0x142140e46: sub rdx, rsi
    rdx = v5529;

    // 0x142140e4d: add rdx, rsi
    rdx = v5531;

    // 0x142140e54: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3397;

    // 0x142140e5b: or rcx, rax
    rcx = v5564;

    // 0x142140e5e: or rcx, r8
    rcx = v5566;

    // 0x142140e6b: imul rax, rcx
    rax = v5580;

    // 0x142140e7c: imul r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x142140e84: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3141;

    // 0x142140e8b: or eax, r11d
    rax = t109;

    // 0x142140e8e: lea esi, [r15 + r11]
    rsi = t110;

    // 0x142140e92: mov edx, esi
    rdx = t110;

    // 0x142140ea0: and edx, ebx
    rdx = t111;

    // 0x142140ea4: mov r8, r15
    r8 = v4240;

    // 0x142140eb1: mov rax, r11
    rax = v5602;

    // 0x142140eb4: shr rax, 0x19
    rax = t112;

    // 0x142140eb8: lea r12d, [r8 + rax]
    r12 = t113;

    // 0x142140ebc: or r8d, eax
    r8 = t114;

    // 0x142140ec3: seta cl
    rcx = t115;

    // 0x142140ecb: seta r10b
    r10 = t116;

    // 0x142140ecf: add r12d, ecx
    r12 = t117;

    // 0x142140ed2: mov edx, r12d
    rdx = t117;

    // 0x142140ed5: and edx, ebx
    rdx = t118;

    // 0x142140ed7: sub r12d, r8d
    r12 = t119;

    // 0x142140eda: sub r12d, r10d
    r12 = t120;

    // 0x142140edd: and ebx, r12d
    rbx = t121;

    // 0x142140ee0: shl r12, 0x19
    r12 = t122;

    // 0x142140ee4: or rsi, r12
    rsi = v5768;

    // 0x142140ee7: shr r11, 0x32
    r11 = t123;

    // 0x142140ef2: or edi, r11d
    rdi = t124;

    // 0x142140efb: seta r12b
    r12 = t125;

    // 0x142140eff: add eax, ecx
    rax = t126;

    // 0x142140f09: sete r9b
    r9 = t127;

    // 0x142140f0d: and r9d, ecx
    r9 = t128;

    // 0x142140f10: or r9d, r12d
    r9 = t129;

    // 0x142140f17: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2809;

    // 0x142140f1b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5356;

    // 0x142140f22: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5475;

    // 0x142140f2a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5510;

    // 0x142140f32: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5545;

    // 0x142140f3a: seta al
    rax = t130;

    // 0x142140f44: add r8d, r10d
    r8 = t131;

    // 0x142140f47: neg r8d
    r8 = t132;

    // 0x142140f53: sete cl
    rcx = t133;

    // 0x142140f56: and ecx, r10d
    rcx = t134;

    // 0x142140f59: or ecx, eax
    rcx = t135;

    // 0x142140f5b: add ecx, edi
    rcx = t136;

    // 0x142140f5d: add r15d, r11d
    r15 = t137;

    // 0x142140f60: add r15d, r9d
    r15 = t138;

    // 0x142140f63: sub r15d, ecx
    r15 = t139;

    // 0x142140f70: and rax, rsi
    rax = t140;

    // 0x142140f73: shl r15, 0x32
    r15 = t141;

    // 0x142140f77: or rax, r15
    rax = t142;

    // 0x142140f7a: mov r12, qword ptr [rbp - 8]
    r12 = v4817;

    // 0x142140f7e: or r13, r12
    r13 = v6055;

    // 0x142140f8b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3115;

    // 0x142140f92: imul rcx, rdx
    rcx = t143;

    // 0x142140f96: sub rdx, rax
    rdx = t144;

    // 0x142140f9d: sub rcx, rax
    rcx = t145;

    // 0x142140fa0: add rax, rdx
    rax = v6048;

    // 0x142140fa7: sub rcx, rdx
    rcx = v6084;

    // 0x142140fb8: add r8, qword ptr [rbp - 0x88]
    r8 = t146;

    // 0x142140fbf: mov r11, qword ptr [rbp - 0x90]
    r11 = v4247;

    // 0x142140fc6: imul r8, r11
    r8 = t147;

    // 0x142140fd4: imul rdx, r11
    rdx = t148;

    // 0x142140fe2: imul r9, r11
    r9 = t149;

    // 0x142140fe6: mov r14, qword ptr [rbp - 0x30]
    r14 = v3128;

    // 0x14214100a: add rax, rsi
    rax = v6172;

    // 0x14214101b: add r13, rsi
    r13 = v6172;

    // 0x142141028: add r10, r9
    r10 = t150;

    // 0x14214102b: mov r15, qword ptr [rbp - 0x98]
    r15 = v4648;

    // 0x142141032: imul r10, r15
    r10 = v6200;

    // 0x142141036: sub r9, r10
    r9 = t151;

    // 0x142141043: lea rcx, [r9 + rdi]
    rcx = t152;

    // 0x14214104f: sub r9, rcx
    r9 = v6214;

    // 0x14214105c: add rbx, r9
    rbx = t153;

    // 0x14214105f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5103;

    // 0x142141067: sub r9, rbx
    r9 = v6241;

    // 0x14214106a: add r9, rdi
    r9 = t154;

    // 0x14214106d: mov rdi, r12
    rdi = v6055;

    // 0x142141070: or rdi, r15
    rdi = v6208;

    // 0x142141073: mov r12, r15
    r12 = v6208;

    // 0x14214107a: sub r13, rdi
    r13 = v6190;

    // 0x142141081: sub rax, rdi
    rax = v6176;

    // 0x142141084: sub rax, r13
    rax = v6308;

    // 0x142141087: mov r15, qword ptr [rbp - 0x78]
    r15 = v5354;

    // 0x142141093: or r15, rcx
    r15 = v6259;

    // 0x142141096: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6111;

    // 0x14214109e: add rcx, qword ptr [rbp - 0x28]
    rcx = v6092;

    // 0x1421410a2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2809;

    // 0x1421410c9: add r14, rcx
    r14 = v6370;

    // 0x1421410cc: add r14, rdi
    r14 = v6292;

    // 0x1421410cf: add r14, r13
    r14 = v6304;

    // 0x1421410d2: add rax, r14
    rax = v6396;

    // 0x1421410e9: mov rax, qword ptr [rbp - 0x48]
    rax = v3167;

    // 0x1421410ed: imul rcx, rax
    rcx = t155;

    // 0x1421410f1: mov r11, rcx
    r11 = v6434;

    // 0x1421410f4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4271;

    // 0x142141105: imul rcx, rdi
    rcx = t156;

    // 0x142141109: add rcx, r11
    rcx = t157;

    // 0x14214110c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4328;

    // 0x142141113: imul r11, r12
    r11 = v6456;

    // 0x142141117: or r15, qword ptr [rbp - 8]
    r15 = v4817;

    // 0x14214111b: imul rax, rdi
    rax = t158;

    // 0x14214111f: add rax, qword ptr [rbp - 0xb8]
    rax = t159;

    // 0x142141126: add rcx, r11
    rcx = t160;

    // 0x142141129: sub rax, r11
    rax = t161;

    // 0x142141130: add rax, rcx
    rax = v6481;

    // 0x142141144: sub rax, r8
    rax = t162;

    // 0x14214114c: add r8, qword ptr [rbp - 0x68]
    r8 = t163;

    // 0x14214115a: add rcx, r8
    rcx = t164;

    // 0x14214115d: add rcx, rax
    rcx = v6544;

    // 0x142141167: add rdx, qword ptr [rbp - 0x60]
    rdx = t165;

    // 0x14214116b: add rdx, r10
    rdx = t166;

    // 0x14214116e: add rdx, qword ptr [rbp - 0x18]
    rdx = v6579;

    // 0x142141172: add rdx, rbx
    rdx = v6587;

    // 0x142141175: add rdx, r9
    rdx = v6595;

    // 0x142141182: add rax, rdx
    rax = t167;

    // 0x142141185: add rax, qword ptr [rbp - 0x10]
    rax = t168;

    // 0x142141189: mov r12, rsi
    r12 = v6355;

    // 0x142141193: pop rbp
    rbp = v2057;

    // 0x1403c4d35: mov rsp, r12
    rsp = v6629;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5894;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5907;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5920;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5596;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6347;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6404;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6501;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6663;

    // 0x14014ff7b: mov rax, rcx
    rax = v6657;

    // 0x14014ff88: mov r10, rsi
    r10 = v6791;

    // 0x14014ff8b: imul r10, r8
    r10 = t169;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6799;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t170;

    // 0x14014ff96: mov rcx, r10
    rcx = v6799;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t171;

    // 0x14014ff9d: shr rbx, cl
    rbx = t172;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6713;

    // 0x14014ffa3: xor rbx, r10
    rbx = t173;

    // 0x14014ffa6: imul rbx, r8
    rbx = t174;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t175;

    // 0x14014ffb1: or rax, r9
    rax = v6687;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t176;

    // 0x14014ffc9: neg rcx
    rcx = t177;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t178;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t179;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t180;

    // 0x14014fff8: imul rdx, rbx
    rdx = t181;

    // 0x140150003: sub r9, rdx
    r9 = t182;

    // 0x140150006: mov rdx, rax
    rdx = v6855;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x140499320: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140061187: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140061198: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142140583: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14214059b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t267;
    *(uint8_t*)0x7fff001fedf6 = t268;
    *(uint8_t*)0x7fff001fedf5 = t269;
    *(uint8_t*)0x7fff001fedf4 = t270;
    *(uint8_t*)0x7fff001fedf3 = t271;
    *(uint8_t*)0x7fff001fedf2 = t272;
    *(uint8_t*)0x7fff001fedf1 = t273;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x1421405cb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5fbeb113f1e9f83;

    // 0x1421405d1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2839;

    // 0x1421405e1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5fbeb113f1e9f84;

    // 0x142140611: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2871;

    // 0x14214062a: and esi, ecx
    *(bytes<0>*)<sym> = t274;

    // 0x14214062c: lea edi, [rax + 0x1c]
    *(bytes<0>*)<sym> = t275;

    // 0x14214062f: and edi, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x142140634: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t277;
    *(uint8_t*)0x7fff001fee16 = t278;
    *(uint8_t*)0x7fff001fee15 = t279;
    *(uint8_t*)0x7fff001fee14 = t280;
    *(uint8_t*)0x7fff001fee13 = t281;
    *(uint8_t*)0x7fff001fee12 = t282;
    *(uint8_t*)0x7fff001fee11 = t283;
    *(uint64_t*)0x7fff001fee10 = v2942;

    // 0x14214063c: mov r9d, r8d
    *(bytes<0>*)<sym> = t284;

    // 0x14214063f: and r9d, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x142140642: cmp edi, esi
    *(bytes<0>*)<sym> = t286;

    // 0x142140644: adc r8d, 0
    *(bytes<0>*)<sym> = t287;

    // 0x142140648: and ecx, r8d
    *(bytes<0>*)<sym> = t288;

    // 0x142140659: cmp ecx, r9d
    *(bytes<0>*)<sym> = t289;

    // 0x14214065c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x142140663: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x13;
    *(uint8_t*)0x7fff001fedce = 0xda;
    *(uint8_t*)0x7fff001fedcd = 0x3b;
    *(uint8_t*)0x7fff001fedcc = 0x3a;
    *(uint8_t*)0x7fff001fedcb = 0xdd;
    *(uint8_t*)0x7fff001fedca = 0x26;
    *(uint8_t*)0x7fff001fedc9 = 0xd6;
    *(uint64_t*)0x7fff001fedc8 = v3061;

    // 0x14214066b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t290;
    *(uint8_t*)0x7fff001fee1e = t291;
    *(uint8_t*)0x7fff001fee1d = t292;
    *(uint8_t*)0x7fff001fee1c = t293;
    *(uint8_t*)0x7fff001fee1b = t294;
    *(uint8_t*)0x7fff001fee1a = t295;
    *(uint8_t*)0x7fff001fee19 = t296;
    *(uint64_t*)0x7fff001fee18 = v3074;

    // 0x142140673: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3087;

    // 0x142140682: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3102;

    // 0x14214068d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t297;
    *(uint8_t*)0x7fff001fed66 = t298;
    *(uint8_t*)0x7fff001fed65 = t299;
    *(uint8_t*)0x7fff001fed64 = t300;
    *(uint8_t*)0x7fff001fed63 = t301;
    *(uint8_t*)0x7fff001fed62 = t302;
    *(uint8_t*)0x7fff001fed61 = t303;
    *(uint64_t*)0x7fff001fed60 = v3115;

    // 0x14214069b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3128;

    // 0x1421406a6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t304;
    *(uint8_t*)0x7fff001fed6e = t305;
    *(uint8_t*)0x7fff001fed6d = t306;
    *(uint8_t*)0x7fff001fed6c = t307;
    *(uint8_t*)0x7fff001fed6b = t308;
    *(uint8_t*)0x7fff001fed6a = t309;
    *(uint8_t*)0x7fff001fed69 = t310;
    *(uint64_t*)0x7fff001fed68 = v3141;

    // 0x1421406b4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t311;
    *(uint8_t*)0x7fff001fed76 = t312;
    *(uint8_t*)0x7fff001fed75 = t313;
    *(uint8_t*)0x7fff001fed74 = t314;
    *(uint8_t*)0x7fff001fed73 = t315;
    *(uint8_t*)0x7fff001fed72 = t316;
    *(uint8_t*)0x7fff001fed71 = t317;
    *(uint64_t*)0x7fff001fed70 = v3154;

    // 0x1421406c2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t318;
    *(uint8_t*)0x7fff001fedee = t319;
    *(uint8_t*)0x7fff001feded = t320;
    *(uint8_t*)0x7fff001fedec = t321;
    *(uint8_t*)0x7fff001fedeb = t322;
    *(uint8_t*)0x7fff001fedea = t323;
    *(uint8_t*)0x7fff001fede9 = t324;
    *(uint64_t*)0x7fff001fede8 = v3167;

    // 0x1421406e5: movzx edi, r8w
    *(bytes<0>*)<sym> = t325;
    *(bytes<0>*)<sym> = t326;

    // 0x14214072e: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142140736: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142140747: mov dword ptr [rdi + rdx], r8d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142140764: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf1bd2c2eb9cc48ef;

    // 0x14214076a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3397;

    // 0x14214077d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf1bd2c2eb9cc48f0;

    // 0x142140789: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3429;

    // 0x1421407c5: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v3505;

    // 0x14214085b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x9a;
    *(uint8_t*)0x7fff001fedc6 = 0xe3;
    *(uint8_t*)0x7fff001fedc5 = 0x6f;
    *(uint8_t*)0x7fff001fedc4 = 0xa2;
    *(uint8_t*)0x7fff001fedc3 = 0xe2;
    *(uint8_t*)0x7fff001fedc2 = 0xb9;
    *(uint8_t*)0x7fff001fedc1 = 0x85;
    *(uint64_t*)0x7fff001fedc0 = v3427;

    // 0x142140883: mov esi, ebx
    *(bytes<0>*)<sym> = t327;

    // 0x142140885: and esi, edx
    *(bytes<0>*)<sym> = t328;

    // 0x142140887: lea eax, [rbx + 0x30]
    *(bytes<0>*)<sym> = t329;

    // 0x14214088a: and eax, edx
    *(bytes<0>*)<sym> = t330;

    // 0x142140896: mov ebx, r11d
    *(bytes<0>*)<sym> = t331;

    // 0x142140899: and ebx, edx
    *(bytes<0>*)<sym> = t332;

    // 0x14214089b: cmp eax, esi
    *(bytes<0>*)<sym> = t333;

    // 0x14214089d: adc r11d, 0
    *(bytes<0>*)<sym> = t334;

    // 0x1421408a1: and edx, r11d
    *(bytes<0>*)<sym> = t335;

    // 0x1421408b2: cmp edx, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x1421408c5: movzx eax, sil
    *(bytes<0>*)<sym> = t337;
    *(bytes<0>*)<sym> = t338;

    // 0x1421409fc: cmp r15, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x142140a0d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4225;

    // 0x142140a27: and ecx, r11d
    *(bytes<0>*)<sym> = t340;

    // 0x142140a30: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t341;
    *(uint8_t*)0x7fff001feda6 = t342;
    *(uint8_t*)0x7fff001feda5 = t343;
    *(uint8_t*)0x7fff001feda4 = t344;
    *(uint8_t*)0x7fff001feda3 = t345;
    *(uint8_t*)0x7fff001feda2 = t346;
    *(uint8_t*)0x7fff001feda1 = t347;
    *(uint64_t*)0x7fff001feda0 = v4247;

    // 0x142140a3f: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t348;
    *(uint8_t*)0x7fff001fed86 = t349;
    *(uint8_t*)0x7fff001fed85 = t350;
    *(uint8_t*)0x7fff001fed84 = t351;
    *(uint8_t*)0x7fff001fed83 = t352;
    *(uint8_t*)0x7fff001fed82 = t353;
    *(uint8_t*)0x7fff001fed81 = t354;
    *(uint64_t*)0x7fff001fed80 = v4271;

    // 0x142140a68: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t355;
    *(uint8_t*)0x7fff001fed7e = t356;
    *(uint8_t*)0x7fff001fed7d = t357;
    *(uint8_t*)0x7fff001fed7c = t358;
    *(uint8_t*)0x7fff001fed7b = t359;
    *(uint8_t*)0x7fff001fed7a = t360;
    *(uint8_t*)0x7fff001fed79 = t361;
    *(uint64_t*)0x7fff001fed78 = v4303;

    // 0x142140a80: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t362;
    *(uint8_t*)0x7fff001fed8e = t363;
    *(uint8_t*)0x7fff001fed8d = t364;
    *(uint8_t*)0x7fff001fed8c = t365;
    *(uint8_t*)0x7fff001fed8b = t366;
    *(uint8_t*)0x7fff001fed8a = t367;
    *(uint8_t*)0x7fff001fed89 = t368;
    *(uint64_t*)0x7fff001fed88 = v4328;

    // 0x142140a91: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3934;

    // 0x142140af0: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t369;
    *(uint8_t*)0x7fff001fedae = t370;
    *(uint8_t*)0x7fff001fedad = t371;
    *(uint8_t*)0x7fff001fedac = t372;
    *(uint8_t*)0x7fff001fedab = t373;
    *(uint8_t*)0x7fff001fedaa = t374;
    *(uint8_t*)0x7fff001feda9 = t375;
    *(uint64_t*)0x7fff001feda8 = v4463;

    // 0x142140b97: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4648;

    // 0x142140bef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf8f37cc9c366c5a;

    // 0x142140c29: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4817;

    // 0x142140d1a: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5103;

    // 0x142140d62: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcae8d9fbc97cebaa;

    // 0x142140dd8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v5356;

    // 0x142140e0f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5354;

    // 0x142140e21: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5475;

    // 0x142140e3a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t383;
    *(uint8_t*)0x7fff001fee16 = t384;
    *(uint8_t*)0x7fff001fee15 = t385;
    *(uint8_t*)0x7fff001fee14 = t386;
    *(uint8_t*)0x7fff001fee13 = t387;
    *(uint8_t*)0x7fff001fee12 = t388;
    *(uint8_t*)0x7fff001fee11 = t389;
    *(uint64_t*)0x7fff001fee10 = v5510;

    // 0x142140e50: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5545;

    // 0x142140e8b: or eax, r11d
    *(bytes<0>*)<sym> = t390;

    // 0x142140e8e: lea esi, [r15 + r11]
    *(bytes<0>*)<sym> = t390;

    // 0x142140ea0: and edx, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x142140eb8: lea r12d, [r8 + rax]
    *(bytes<0>*)<sym> = t392;

    // 0x142140ebc: or r8d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x142140ec1: cmp edi, edx
    *(bytes<0>*)<sym> = t393;

    // 0x142140ec9: cmp esi, edx
    *(bytes<0>*)<sym> = t393;

    // 0x142140ecf: add r12d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x142140ed5: and edx, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x142140ed7: sub r12d, r8d
    *(bytes<0>*)<sym> = t396;

    // 0x142140eda: sub r12d, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x142140edd: and ebx, r12d
    *(bytes<0>*)<sym> = t398;

    // 0x142140ef2: or edi, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x142140ef8: cmp r9d, edx
    *(bytes<0>*)<sym> = t400;

    // 0x142140eff: add eax, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x142140f04: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t402;

    // 0x142140f0d: and r9d, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x142140f10: or r9d, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x142140f15: cmp ebx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x142140f1f: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t406;
    *(uint8_t*)0x7fff001fee46 = t407;
    *(uint8_t*)0x7fff001fee45 = t408;
    *(uint8_t*)0x7fff001fee44 = t409;
    *(uint8_t*)0x7fff001fee43 = t410;
    *(uint8_t*)0x7fff001fee42 = t411;
    *(uint8_t*)0x7fff001fee41 = t412;
    *(uint64_t*)0x7fff001fee40 = v5881;

    // 0x142140f26: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5894;

    // 0x142140f2e: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v5907;

    // 0x142140f36: mov qword ptr [rdx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v5920;

    // 0x142140f3d: mov qword ptr [rdx + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v5596;

    // 0x142140f44: add r8d, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x142140f47: neg r8d
    *(bytes<0>*)<sym> = t428;

    // 0x142140f4c: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t429;

    // 0x142140f56: and ecx, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x142140f59: or ecx, eax
    *(bytes<0>*)<sym> = t431;

    // 0x142140f5b: add ecx, edi
    *(bytes<0>*)<sym> = t432;

    // 0x142140f5d: add r15d, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x142140f60: add r15d, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x142140f63: sub r15d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x142140fa3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v6092;

    // 0x142140faa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t442;
    *(uint8_t*)0x7fff001fee16 = t443;
    *(uint8_t*)0x7fff001fee15 = t444;
    *(uint8_t*)0x7fff001fee14 = t445;
    *(uint8_t*)0x7fff001fee13 = t446;
    *(uint8_t*)0x7fff001fee12 = t447;
    *(uint8_t*)0x7fff001fee11 = t448;
    *(uint64_t*)0x7fff001fee10 = v6111;

    // 0x14214104b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6226;

    // 0x1421410a6: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v6347;

    // 0x1421410d5: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6404;

    // 0x142141133: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
    *(uint64_t*)0x7fff001fefb0 = v6501;

    // 0x142141160: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t463;
    *(uint8_t*)0x7fff001fefde = t464;
    *(uint8_t*)0x7fff001fefdd = t465;
    *(uint8_t*)0x7fff001fefdc = t466;
    *(uint8_t*)0x7fff001fefdb = t467;
    *(uint8_t*)0x7fff001fefda = t468;
    *(uint8_t*)0x7fff001fefd9 = t469;
    *(uint64_t*)0x7fff001fefd8 = v6552;

    // 0x1403c4d38: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4d3d;

    // 0x1403c4d45: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4d49;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t470;
    *(uint8_t*)0x7fff001feff6 = t471;
    *(uint8_t*)0x7fff001feff5 = t472;
    *(uint8_t*)0x7fff001feff4 = t473;
    *(uint8_t*)0x7fff001feff3 = t474;
    *(uint8_t*)0x7fff001feff2 = t475;
    *(uint8_t*)0x7fff001feff1 = t476;
    *(uint64_t*)0x7fff001feff0 = v6669;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t477;
    *(uint8_t*)0x7fff001fefee = t478;
    *(uint8_t*)0x7fff001fefed = t479;
    *(uint8_t*)0x7fff001fefec = t480;
    *(uint8_t*)0x7fff001fefeb = t481;
    *(uint8_t*)0x7fff001fefea = t482;
    *(uint8_t*)0x7fff001fefe9 = t483;
    *(uint64_t*)0x7fff001fefe8 = v6677;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t484;
    *(uint8_t*)0x7fff001fefe6 = t485;
    *(uint8_t*)0x7fff001fefe5 = t486;
    *(uint8_t*)0x7fff001fefe4 = t487;
    *(uint8_t*)0x7fff001fefe3 = t488;
    *(uint8_t*)0x7fff001fefe2 = t489;
    *(uint8_t*)0x7fff001fefe1 = t490;
    *(uint64_t*)0x7fff001fefe0 = v6709;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t491;
    *(uint8_t*)0x7fff001fefde = t492;
    *(uint8_t*)0x7fff001fefdd = t493;
    *(uint8_t*)0x7fff001fefdc = t494;
    *(uint8_t*)0x7fff001fefdb = t495;
    *(uint8_t*)0x7fff001fefda = t496;
    *(uint8_t*)0x7fff001fefd9 = t497;
    *(uint64_t*)0x7fff001fefd8 = v6707;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;
```
