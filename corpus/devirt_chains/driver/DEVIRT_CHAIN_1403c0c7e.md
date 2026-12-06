# Devirtualized pseudocode — chain driver_1403c0c7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c0c7e` |
| seed | `0x3c280685ef771f2e` |
| insns_emulated | `4000` |
| expected_insns | `17335` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14240a52b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3695 |
| raw mem_writes | 2309 |
| stmts after lifting | 6003 |
| constant-only writes before fold | 3998 |
| constant-only writes after fold  | 3998 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 2849 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xcb86c0264983ccbf
   rcx = 0xebfc05e72eea3137
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001feb00
   rip = 0x14240a533
```

## CSE common sub-expressions

```
    t1 = (v2881 * v2807)
    t2 = (v2894 * v2794)
    t3 = (v2901 - v2916)
    t4 = (v2918 + v2888)
    t5 = zext<?>(v2951)
    t6 = zext<?>(v2956)
    t7 = (v2964 >> 0x18)
    t8 = concat(0x0, ((v3004 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3012)
   t10 = (v3021 << 0x18)
   t11 = (v2957 | v3023)
   t12 = (v3037 >> 0x30)
   t13 = concat(0x0, ((v3071 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3075)
   t15 = zext<?>(v3083)
   t16 = (v3084 << 0x30)
   t17 = zext<?>(v3112)
   t18 = (v3119 ^ v3117)
   t19 = (v3123 * v3117)
   t20 = (v3134 >> 0x3c)
   t21 = (v3143 >> 0x20)
   t22 = (v3145 >> (zext<64>(extract<7:0>(v3136)) & 0x3f))
   t23 = (v3030 & v3159)
   t24 = (v3161 | v3092)
   t25 = (v3152 ^ v3130)
   t26 = (v3175 * v3117)
   t27 = (v3188 ^ v3186)
   t28 = (v3190 * v3186)
   t29 = (v3201 >> 0x3c)
   t30 = (v3210 >> 0x20)
   t31 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t32 = (v3219 ^ v3197)
   t33 = (v3226 * v3186)
   t34 = (v3237 - v3168)
   t35 = (v3168 - v2916)
   t36 = (v3182 ^ v3233)
   t37 = (v3275 ^ v3266)
   t38 = concat(0x0, ((v3289 == 1) ? 0x1 : 0x0))
   t39 = (v3302 ^ v3300)
   t40 = (v3317 * v3300)
   t41 = (v3328 >> 0x3c)
   t42 = (v3337 >> 0x20)
   t43 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t44 = (v3346 ^ v3324)
   t45 = (v3353 * v3300)
   t46 = (v3360 ^ v3273)
   t47 = (v3384 ^ v3377)
   t48 = concat(0x0, ((v3398 == 1) ? 0x1 : 0x0))
   t49 = (v3393 | v3284)
   t50 = concat(extract<63:8>(v3273), ((v3414 == 0) ? 0x1 : 0x0))
   t51 = (v3420 ^ v3418)
   t52 = (v3422 * v3418)
   t53 = (v3433 >> 0x3c)
   t54 = (v3442 >> 0x20)
   t55 = (v3444 >> (zext<64>(extract<7:0>(v3435)) & 0x3f))
   t56 = (v3451 ^ v3429)
   t57 = (v3458 * v3418)
   t58 = (v3465 ^ v3364)
   t59 = concat(0x0, ((v3491 == 1) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v3304), ((v3491 == 0) ? 0x1 : 0x0))
   t61 = concat(extract<63:8>(v3304), (((v3491 == 0) ? 0x1 : 0x0) | ((v3414 == 0) ? 0x1 : 0x0)))
   t62 = zext<?>(v4421)
   t63 = (v4402 | v4422)
   t64 = (v4442 * v4435)
   t65 = (v4444 + v3258)
   t66 = (v4456 * v2794)
   t67 = (v4458 + v4462)
   t68 = (v4472 * v2807)
   t69 = (v4474 + v4464)
   t70 = (v4497 - v4490)
   t71 = (v4507 + v4499)
   t72 = (v4490 + v4517)
   t73 = (v4527 + v4519)
   t74 = (v4509 * v4435)
   t75 = (v4529 + v4537)
   t76 = zext<?>(v4553)
   t77 = zext<?>(v4568)
   t78 = concat(0x0, ((v4585 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4595)
   t80 = (v4604 << 0x18)
   t81 = (v4569 | v4606)
   t82 = concat(0x0, ((v4632 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4636)
   t84 = zext<?>(v4644)
   t85 = (v4645 << 0x30)
   t86 = (v4613 & v4660)
   t87 = (v4662 | v4653)
   t88 = (v4676 - v4669)
   t89 = (v4669 - v4688)
   t90 = (v4680 * v4435)
   t91 = (v4698 + v4690)
   t92 = (v4478 - v4712)
   t93 = (v4727 + v4719)
   t94 = (v4729 * v4435)
   t95 = (v4712 + v4517)
   t96 = (v4749 + v4741)
   t97 = (v4751 + v4737)
   t98 = (v4803 ^ v4799)
   t99 = (v4805 * v4799)
  t100 = (v4816 >> 0x3c)
  t101 = (v4825 >> 0x20)
  t102 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
  t103 = (v4834 ^ v4812)
  t104 = (v4870 * v4799)
  t105 = (v4883 ^ v4881)
  t106 = (v4885 * v4881)
  t107 = (v4896 >> 0x3c)
  t108 = (v4905 >> 0x20)
  t109 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
  t110 = (v4914 ^ v4892)
  t111 = (v4921 * v4881)
  t112 = (v4877 ^ v4928)
  t113 = (v4943 ^ v4941)
  t114 = (v4945 * v4941)
  t115 = (v4956 >> 0x3c)
  t116 = (v4965 >> 0x20)
  t117 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t118 = (v4981 ^ v4932)
  t119 = (v4974 ^ v4952)
  t120 = (v4990 * v4941)
  t121 = (v4997 ^ v4939)
  t122 = (v5021 ^ v5001)
  t123 = (v5023 | v4983)
  t124 = concat(0x0, ((v5071 == 1) ? 0x1 : 0x0))
  t125 = (v4801 ^ v5082)
  t126 = (v5084 * v5082)
  t127 = (v5095 >> 0x3c)
  t128 = (v5104 >> 0x20)
  t129 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
  t130 = (v5113 ^ v5091)
  t131 = (v5120 * v5082)
  t132 = (v5127 ^ v5008)
  t133 = concat(0x0, ((v5146 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5159)
  t135 = zext<?>(v5162)
  t136 = zext<?>(v5172)
  t137 = zext<?>(v5217)
  t138 = zext<?>(v5220)
  t139 = zext<?>(v5235)
  t140 = zext<?>(v5254)
  t141 = zext<?>(v5264)
  t142 = zext<?>(v5272)
  t143 = (v5383 & v5485)
  t144 = (v5494 & v5559)
  t145 = (v5568 & v5746)
  t146 = (v5755 & v5803)
  t147 = (v5812 & v6017)
  t148 = (v6026 & v6083)
  t149 = (v6092 & v6283)
  t150 = (v6301 ^ v6299)
  t151 = (v6303 * v6299)
  t152 = (v6314 >> 0x3c)
  t153 = (v6323 >> 0x20)
  t154 = (v6325 >> (zext<64>(extract<7:0>(v6316)) & 0x3f))
  t155 = (v6332 ^ v6310)
  t156 = (v6339 * v6299)
  t157 = (v6352 ^ v6350)
  t158 = (v6354 * v6350)
  t159 = (v6365 >> 0x3c)
  t160 = (v6374 >> 0x20)
  t161 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t162 = (v6383 ^ v6361)
  t163 = (v6390 * v6350)
  t164 = (v6346 ^ v6397)
  t165 = concat(0x0, ((v6423 == 1) ? 0x1 : 0x0))
  t166 = (v6429 ^ v6427)
  t167 = (v6442 * v6427)
  t168 = (v6453 >> 0x3c)
  t169 = (v6462 >> 0x20)
  t170 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
  t171 = (v6471 ^ v6449)
  t172 = (v6478 * v6427)
  t173 = (v6485 ^ v6397)
  t174 = concat(0x0, ((v6515 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6521)
  t176 = (v6540 ^ v6538)
  t177 = (v6542 * v6538)
  t178 = (v6553 >> 0x3c)
  t179 = (v6562 >> 0x20)
  t180 = (v6564 >> (zext<64>(extract<7:0>(v6555)) & 0x3f))
  t181 = (v6571 ^ v6549)
  t182 = (v6578 * v6538)
  t183 = (v6585 ^ v6397)
  t184 = concat(0x0, ((v6604 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6617)
  t186 = zext<?>(v8156)
  t187 = zext<?>(v10002)
  t188 = zext<?>(v10028)
  t189 = zext<?>(v10045)
  t190 = zext<?>(v10053)
  t191 = (v10077 * v4851)
  t192 = (v10084 + v5040)
  t193 = (v10113 ^ v10109)
  t194 = (v10115 * v10109)
  t195 = (v10126 >> 0x3c)
  t196 = (v10135 >> 0x20)
  t197 = (v10137 >> (zext<64>(extract<7:0>(v10128)) & 0x3f))
  t198 = (v10144 ^ v10122)
  t199 = (v10172 * v10109)
  t200 = (v10185 ^ v10183)
  t201 = (v10187 * v10183)
  t202 = (v10198 >> 0x3c)
  t203 = (v10207 >> 0x20)
  t204 = (v10209 >> (zext<64>(extract<7:0>(v10200)) & 0x3f))
  t205 = (v10216 ^ v10194)
  t206 = (v10223 * v10183)
  t207 = (v10179 ^ v10230)
  t208 = (v10243 ^ v10241)
  t209 = (v10247 * v10241)
  t210 = (v10258 >> 0x3c)
  t211 = (v10267 >> 0x20)
  t212 = (v10269 >> (zext<64>(extract<7:0>(v10260)) & 0x3f))
  t213 = (v10283 + v10234)
  t214 = (v10276 ^ v10254)
  t215 = (v10293 * v10241)
  t216 = (v10300 ^ v10230)
  t217 = (v10313 ^ v10311)
  t218 = (v10315 * v10311)
  t219 = (v10326 >> 0x3c)
  t220 = (v10335 >> 0x20)
  t221 = (v10337 >> (zext<64>(extract<7:0>(v10328)) & 0x3f))
  t222 = (v10351 ^ v10304)
  t223 = (v10344 ^ v10322)
  t224 = (v10360 * v10311)
  t225 = (v10367 ^ v10230)
  t226 = (v10378 ^ v10371)
  t227 = (v10380 | v10353)
  t228 = concat(0x0, ((v10416 == 1) ? 0x1 : 0x0))
  t229 = (v10422 ^ v10420)
  t230 = (v10424 * v10420)
  t231 = (v10435 >> 0x3c)
  t232 = (v10444 >> 0x20)
  t233 = (v10446 >> (zext<64>(extract<7:0>(v10437)) & 0x3f))
  t234 = (v10453 ^ v10431)
  t235 = (v10460 * v10420)
  t236 = (v10467 ^ v10230)
  t237 = concat(0x0, ((v10486 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v10492)
  t239 = (v10493 * v10285)
  t240 = (v10508 ^ v10506)
  t241 = (v10510 * v10506)
  t242 = (v10521 >> 0x3c)
  t243 = (v10530 >> 0x20)
  t244 = (v10532 >> (zext<64>(extract<7:0>(v10523)) & 0x3f))
  t245 = (v10539 ^ v10517)
  t246 = (v10546 * v10506)
  t247 = (v10553 ^ v4939)
  t248 = (v10681 - v10504)
  t249 = (v10694 + 0xdab46)
  t250 = (v10564 - v10504)
  t251 = (v10776 + v10768)
  t252 = (v11139 - v11137)
  t253 = (v11149 + v11141)
  t254 = (v11161 ^ v11159)
  t255 = (v11163 * v11159)
  t256 = (v11174 >> 0x3c)
  t257 = (v11183 >> 0x20)
  t258 = (v11185 >> (zext<64>(extract<7:0>(v11176)) & 0x3f))
  t259 = (v11192 ^ v11170)
  t260 = (v11226 * v11159)
  t261 = (v11233 ^ v3273)
  t262 = (v11248 - v11137)
  t263 = (v11279 + v11271)
  t264 = (v11293 + v10747)
  t265 = (v11342 ^ v11340)
  t266 = (v11344 * v11340)
  t267 = (v11355 >> 0x3c)
  t268 = (v11364 >> 0x20)
  t269 = (v11366 >> (zext<64>(extract<7:0>(v11357)) & 0x3f))
  t270 = (v11380 + v11332)
  t271 = (v11373 ^ v11351)
  t272 = (v11390 * v11340)
  t273 = (v11397 ^ v6397)
  t274 = (v11593 - v11585)
  t275 = (v11603 + v11595)
  t276 = (v11715 - v11585)
  t277 = (v11605 + v11700)
  t278 = (v11756 + v11748)
  t279 = (v11827 + v11812)
  t280 = (v11859 + v11851)
  t281 = (v11869 + v11871)
  t282 = zext<?>(v11964)
  t283 = concat(extract<63:8>(v11965), (((v5146 == 1) ? 0x1 : 0x0) & v5079))
  t284 = zext<?>(v11975)
  t285 = zext<?>(v12118)
  t286 = zext<?>(v12121)
  t287 = zext<?>(v19069)
  t288 = zext<?>(v19077)
  t289 = (v19484 ^ v19480)
  t290 = (v19486 * v19480)
  t291 = (v19497 >> 0x3c)
  t292 = (v19506 >> 0x20)
  t293 = (v19508 >> (zext<64>(extract<7:0>(v19499)) & 0x3f))
  t294 = (v19522 * v19532)
  t295 = (v19515 ^ v19493)
  t296 = (v19538 * v19480)
  t297 = (v19482 ^ v19549)
  t298 = (v19551 * v19549)
  t299 = (v19562 >> 0x3c)
  t300 = (v19571 >> 0x20)
  t301 = (v19573 >> (zext<64>(extract<7:0>(v19564)) & 0x3f))
  t302 = (v19580 ^ v19558)
  t303 = (v19587 * v19549)
  t304 = (v19594 ^ v19545)
  t305 = (v19619 ^ v19598)
  t306 = (v19628 + v19611)
  t307 = (v19630 + v19621)
  t308 = concat(extract<63:8>(v19886), (v4420 | 0x1))
  t309 = zext<?>(v19896)
  t310 = (v19991 * v19993)
  t311 = (v20022 ^ v19598)
  t312 = (v20041 + v20033)
  t313 = (0xfffffffffff254ba + (v21541 + v21543))
  t314 = (v22459 * v22461)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<63:56>(v2794)
  t400 = extract<55:48>(v2794)
  t401 = extract<47:40>(v2794)
  t402 = extract<39:32>(v2794)
  t403 = extract<31:24>(v2794)
  t404 = extract<23:16>(v2794)
  t405 = extract<15:8>(v2794)
  t406 = extract<63:56>(v2807)
  t407 = extract<55:48>(v2807)
  t408 = extract<47:40>(v2807)
  t409 = extract<39:32>(v2807)
  t410 = extract<31:24>(v2807)
  t411 = extract<23:16>(v2807)
  t412 = extract<15:8>(v2807)
  t413 = extract<63:56>(v2901)
  t414 = extract<55:48>(v2901)
  t415 = extract<47:40>(v2901)
  t416 = extract<39:32>(v2901)
  t417 = extract<31:24>(v2901)
  t418 = extract<23:16>(v2901)
  t419 = extract<15:8>(v2901)
  t420 = extract<63:56>(v2926)
  t421 = extract<55:48>(v2926)
  t422 = extract<47:40>(v2926)
  t423 = extract<39:32>(v2926)
  t424 = extract<31:24>(v2926)
  t425 = extract<23:16>(v2926)
  t426 = extract<15:8>(v2926)
  t427 = extract<31:0>((v2792 + v2949))
  t428 = (v2951 & 0xffffff)
  t429 = extract<63:56>(v2792)
  t430 = extract<55:48>(v2792)
  t431 = extract<47:40>(v2792)
  t432 = extract<39:32>(v2792)
  t433 = extract<31:24>(v2792)
  t434 = extract<23:16>(v2792)
  t435 = extract<15:8>(v2792)
  t436 = extract<63:56>(v2977)
  t437 = extract<55:48>(v2977)
  t438 = extract<47:40>(v2977)
  t439 = extract<39:32>(v2977)
  t440 = extract<31:24>(v2977)
  t441 = extract<23:16>(v2977)
  t442 = extract<15:8>(v2977)
  t443 = (v2956 - 0x10c)
  t444 = (extract<31:0>(v2977) + extract<31:0>(v3010))
  t445 = extract<63:56>(v3039)
  t446 = extract<55:48>(v3039)
  t447 = extract<47:40>(v3039)
  t448 = extract<39:32>(v3039)
  t449 = extract<31:24>(v3039)
  t450 = extract<23:16>(v3039)
  t451 = extract<15:8>(v3039)
  t452 = (v3012 & 0xffffff)
  t453 = (extract<31:0>(v3073) & extract<31:0>(v3010))
  t454 = (v3075 + extract<31:0>(v3046))
  t455 = extract<63:56>(v3099)
  t456 = extract<55:48>(v3099)
  t457 = extract<47:40>(v3099)
  t458 = extract<39:32>(v3099)
  t459 = extract<31:24>(v3099)
  t460 = extract<23:16>(v3099)
  t461 = extract<15:8>(v3099)
  t462 = (extract<31:0>(v3099) * 0xa4303271)
  t463 = extract<63:56>(v3239)
  t464 = extract<55:48>(v3239)
  t465 = extract<47:40>(v3239)
  t466 = extract<39:32>(v3239)
  t467 = extract<31:24>(v3239)
  t468 = extract<23:16>(v3239)
  t469 = extract<15:8>(v3239)
  t470 = extract<31:0>(v3291)
  t471 = extract<63:56>(v3121)
  t472 = extract<55:48>(v3121)
  t473 = extract<47:40>(v3121)
  t474 = extract<39:32>(v3121)
  t475 = extract<31:24>(v3112)
  t476 = extract<23:16>(v3112)
  t477 = extract<15:8>(v3112)
  t478 = extract<63:56>(v3273)
  t479 = extract<55:48>(v3273)
  t480 = extract<47:40>(v3273)
  t481 = extract<39:32>(v3273)
  t482 = extract<31:24>(v3273)
  t483 = extract<23:16>(v3273)
  t484 = extract<15:8>(v3273)
  t485 = extract<31:0>(v3400)
  t486 = (v3469 - v3476)
  t487 = extract<31:0>(v3638)
  t488 = (((v3491 == 0) ? 0x1 : 0x0) | ((v3414 == 0) ? 0x1 : 0x0))
  t489 = zext<?>(v4420)
  t490 = extract<63:56>(v4422)
  t491 = extract<55:48>(v4422)
  t492 = extract<47:40>(v4422)
  t493 = extract<39:32>(v4422)
  t494 = extract<31:24>(v4421)
  t495 = extract<23:16>(v4421)
  t496 = extract<15:8>(v4421)
  t497 = extract<31:0>((v4551 + v4549))
  t498 = (v4553 & 0xffffff)
  t499 = (v4568 - 0x11c)
  t500 = (extract<31:0>(v4593) + extract<31:0>(v4591))
  t501 = (v4595 & 0xffffff)
  t502 = (extract<31:0>(v4634) & extract<31:0>(v4591))
  t503 = (v4636 + extract<31:0>(v3039))
  t504 = extract<63:56>(v4939)
  t505 = extract<55:48>(v4939)
  t506 = extract<47:40>(v4939)
  t507 = extract<39:32>(v4939)
  t508 = extract<31:24>(v4939)
  t509 = extract<23:16>(v4939)
  t510 = extract<15:8>(v4939)
  t511 = extract<31:0>(v5073)
  t512 = (v5131 - v5138)
  t513 = extract<31:0>(v5150)
  t514 = (v5159 & extract<31:0>(v5150))
  t515 = (0x1 & v5162)
  t516 = extract<31:24>(v5172)
  t517 = extract<23:16>(v5172)
  t518 = extract<15:8>(v5172)
  t519 = extract<63:56>(v5163)
  t520 = extract<55:48>(v5163)
  t521 = extract<47:40>(v5163)
  t522 = extract<39:32>(v5163)
  t523 = extract<31:24>(v5162)
  t524 = extract<23:16>(v5162)
  t525 = extract<15:8>(v5162)
  t526 = (v5217 & extract<31:0>(v3400))
  t527 = extract<31:24>(v5220)
  t528 = extract<23:16>(v5220)
  t529 = extract<15:8>(v5220)
  t530 = (v5220 & extract<31:0>(v3291))
  t531 = extract<63:56>(v5236)
  t532 = extract<55:48>(v5236)
  t533 = extract<47:40>(v5236)
  t534 = extract<39:32>(v5236)
  t535 = extract<31:24>(v5235)
  t536 = extract<23:16>(v5235)
  t537 = extract<15:8>(v5235)
  t538 = (v5235 & v5162)
  t539 = (v4421 & v5162)
  t540 = (v5264 | v5254)
  t541 = extract<31:24>(v5272)
  t542 = extract<23:16>(v5272)
  t543 = extract<15:8>(v5272)
  t544 = (v6401 - v6408)
  t545 = extract<63:56>(v6292)
  t546 = extract<55:48>(v6292)
  t547 = extract<47:40>(v6292)
  t548 = extract<39:32>(v6292)
  t549 = extract<31:24>(v6292)
  t550 = extract<23:16>(v6292)
  t551 = extract<15:8>(v6292)
  t552 = extract<63:56>(v6397)
  t553 = extract<55:48>(v6397)
  t554 = extract<47:40>(v6397)
  t555 = extract<39:32>(v6397)
  t556 = extract<31:24>(v6397)
  t557 = extract<23:16>(v6397)
  t558 = extract<15:8>(v6397)
  t559 = (v6489 - v6507)
  t560 = (extract<31:0>(v6519) & extract<31:0>(v6425))
  t561 = extract<31:24>(v6521)
  t562 = extract<23:16>(v6521)
  t563 = extract<15:8>(v6521)
  t564 = extract<7:0>(v6521)
  t565 = (v6589 - v6596)
  t566 = ((v6604 == 1) ? 0x1 : 0x0)
  t567 = extract<31:0>(v6608)
  t568 = (v6521 & extract<31:0>(v6608))
  t569 = extract<31:24>(v6617)
  t570 = extract<23:16>(v6617)
  t571 = extract<15:8>(v6617)
  t572 = (v6617 & 0x1)
  t573 = (0x1 & v8156)
  t574 = (v10002 & 0x1)
  t575 = extract<31:24>(v10028)
  t576 = extract<23:16>(v10028)
  t577 = extract<15:8>(v10028)
  t578 = (v10028 & 0x1)
  t579 = (v10045 | v5272)
  t580 = (v10471 - v10478)
  t581 = (extract<31:0>(v10490) & extract<31:0>(v10418))
  t582 = extract<63:56>(v10504)
  t583 = extract<55:48>(v10504)
  t584 = extract<47:40>(v10504)
  t585 = extract<39:32>(v10504)
  t586 = extract<31:24>(v10504)
  t587 = extract<23:16>(v10504)
  t588 = extract<15:8>(v10504)
  t589 = extract<63:56>(v10747)
  t590 = extract<55:48>(v10747)
  t591 = extract<47:40>(v10747)
  t592 = extract<39:32>(v10747)
  t593 = extract<31:24>(v10747)
  t594 = extract<23:16>(v10747)
  t595 = extract<15:8>(v10747)
  t596 = extract<63:56>(v11237)
  t597 = extract<55:48>(v11237)
  t598 = extract<47:40>(v11237)
  t599 = extract<39:32>(v11237)
  t600 = extract<31:24>(v11237)
  t601 = extract<23:16>(v11237)
  t602 = extract<15:8>(v11237)
  t603 = extract<63:56>(v11297)
  t604 = extract<55:48>(v11297)
  t605 = extract<47:40>(v11297)
  t606 = extract<39:32>(v11297)
  t607 = extract<31:24>(v11297)
  t608 = extract<23:16>(v11297)
  t609 = extract<15:8>(v11297)
  t610 = extract<63:56>(v11401)
  t611 = extract<55:48>(v11401)
  t612 = extract<47:40>(v11401)
  t613 = extract<39:32>(v11401)
  t614 = extract<31:24>(v11401)
  t615 = extract<23:16>(v11401)
  t616 = extract<15:8>(v11401)
  t617 = extract<63:56>(v11945)
  t618 = extract<55:48>(v11945)
  t619 = extract<47:40>(v11945)
  t620 = extract<39:32>(v11945)
  t621 = extract<31:24>(v11945)
  t622 = extract<23:16>(v11945)
  t623 = extract<15:8>(v11945)
  t624 = (((v5146 == 1) ? 0x1 : 0x0) & v5079)
  t625 = zext<?>(v11974)
  t626 = (v12118 & extract<31:0>(v3291))
  t627 = extract<31:24>(v12121)
  t628 = extract<23:16>(v12121)
  t629 = extract<15:8>(v12121)
  t630 = (v12121 & extract<31:0>(v3400))
  t631 = (v4420 | 0x1)
  t632 = zext<?>(v19895)
  t633 = extract<63:56>(v20003)
  t634 = extract<55:48>(v20003)
  t635 = extract<47:40>(v20003)
  t636 = extract<39:32>(v20003)
  t637 = extract<31:24>(v20003)
  t638 = extract<23:16>(v20003)
  t639 = extract<15:8>(v20003)
  t640 = extract<63:56>(v21545)
  t641 = extract<55:48>(v21545)
  t642 = extract<47:40>(v21545)
  t643 = extract<39:32>(v21545)
  t644 = extract<31:24>(v21545)
  t645 = extract<23:16>(v21545)
  t646 = extract<15:8>(v21545)
  t647 = extract<63:56>(v19842)
  t648 = extract<55:48>(v19842)
  t649 = extract<47:40>(v19842)
  t650 = extract<39:32>(v19842)
  t651 = extract<31:24>(v19842)
  t652 = extract<23:16>(v19842)
  t653 = extract<15:8>(v19842)
  t654 = extract<63:56>(v21621)
  t655 = extract<55:48>(v21621)
  t656 = extract<47:40>(v21621)
  t657 = extract<39:32>(v21621)
  t658 = extract<31:24>(v21621)
  t659 = extract<23:16>(v21621)
  t660 = extract<15:8>(v21621)
  t661 = extract<63:56>(v22471)
  t662 = extract<55:48>(v22471)
  t663 = extract<47:40>(v22471)
  t664 = extract<39:32>(v22471)
  t665 = extract<31:24>(v22471)
  t666 = extract<23:16>(v22471)
  t667 = extract<15:8>(v22471)
  t668 = extract<63:56>(v23091)
  t669 = extract<55:48>(v23091)
  t670 = extract<47:40>(v23091)
  t671 = extract<39:32>(v23091)
  t672 = extract<31:24>(v23091)
  t673 = extract<23:16>(v23091)
  t674 = extract<15:8>(v23091)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401922a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142406560: mov rbp, rsp
    rbp = v2770;

    // 0x142406563: sub rsp, 0x330
    rsp = 0x7fff001feb00;

    // 0x14240656a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14240656f: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142406578: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142406587: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1424065ba: mov r10, rdi
    r10 = v2864;

    // 0x1424065ce: imul rax, rdx
    rax = t1;

    // 0x1424065df: imul rcx, rsi
    rcx = t2;

    // 0x1424065f1: sub rcx, rdi
    rcx = t3;

    // 0x1424065f4: add rcx, rax
    rcx = t4;

    // 0x142406604: lea r9d, [r8 + rax]
    r9 = t5;

    // 0x14240660d: and r9d, ecx
    r9 = t6;

    // 0x142406610: mov rdx, r8
    rdx = v2792;

    // 0x142406617: shr rdx, 0x18
    rdx = t7;

    // 0x142406624: setb cl
    rcx = t8;

    // 0x142406627: add edx, ecx
    rdx = t9;

    // 0x142406629: mov rax, rdx
    rax = v3013;

    // 0x14240662c: shl rax, 0x18
    rax = t10;

    // 0x142406630: or r9, rax
    r9 = t11;

    // 0x142406633: mov rax, r8
    rax = v2792;

    // 0x142406636: shr rax, 0x30
    rax = t12;

    // 0x14240663a: mov rsi, rax
    rsi = v3039;

    // 0x142406649: sete al
    rax = t13;

    // 0x14240664c: and eax, ecx
    rax = t14;

    // 0x14240664e: add eax, esi
    rax = t15;

    // 0x142406650: shl rax, 0x30
    rax = t16;

    // 0x142406654: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142406663: imul ecx, ecx, 0xa4303271
    rcx = t17;

    // 0x142406673: mov rsi, rcx
    rsi = v3113;

    // 0x142406676: mov r8, rcx
    r8 = v3113;

    // 0x142406679: xor rsi, rdx
    rsi = t18;

    // 0x14240667c: imul rsi, rdx
    rsi = t19;

    // 0x142406680: mov rcx, rsi
    rcx = v3130;

    // 0x142406683: shr rcx, 0x3c
    rcx = t20;

    // 0x142406687: mov r11, rsi
    r11 = v3130;

    // 0x14240668a: shr r11, 0x20
    r11 = t21;

    // 0x14240668e: shr r11, cl
    r11 = t22;

    // 0x14240669b: and r9, rcx
    r9 = t23;

    // 0x14240669e: or r9, rax
    r9 = t24;

    // 0x1424066a1: xor r11, rsi
    r11 = t25;

    // 0x1424066a4: imul r11, rdx
    r11 = t26;

    // 0x1424066b2: mov rdx, r8
    rdx = v3121;

    // 0x1424066b5: xor rdx, rax
    rdx = t27;

    // 0x1424066b8: imul rdx, rax
    rdx = t28;

    // 0x1424066bc: mov rcx, rdx
    rcx = v3197;

    // 0x1424066bf: shr rcx, 0x3c
    rcx = t29;

    // 0x1424066c3: mov rsi, rdx
    rsi = v3197;

    // 0x1424066c6: shr rsi, 0x20
    rsi = t30;

    // 0x1424066ca: shr rsi, cl
    rsi = t31;

    // 0x1424066cd: xor rsi, rdx
    rsi = t32;

    // 0x1424066d0: imul rsi, rax
    rsi = t33;

    // 0x1424066db: sub rax, r9
    rax = t34;

    // 0x1424066e5: sub r9, rdi
    r9 = t35;

    // 0x1424066e8: xor r11, rsi
    r11 = t36;

    // 0x1424066eb: mov rbx, rsi
    rbx = v3233;

    // 0x1424066fa: xor rax, r11
    rax = t37;

    // 0x1424066fd: sete cl
    rcx = t38;

    // 0x14240670d: mov rsi, r8
    rsi = v3121;

    // 0x142406710: mov r14, r8
    r14 = v3121;

    // 0x14240671a: xor rsi, rdx
    rsi = t39;

    // 0x14240671d: imul rsi, rdx
    rsi = t40;

    // 0x142406721: mov rcx, rsi
    rcx = v3324;

    // 0x142406724: shr rcx, 0x3c
    rcx = t41;

    // 0x142406728: mov r11, rsi
    r11 = v3324;

    // 0x14240672b: shr r11, 0x20
    r11 = t42;

    // 0x14240672f: shr r11, cl
    r11 = t43;

    // 0x142406732: xor r11, rsi
    r11 = t44;

    // 0x142406735: imul r11, rdx
    r11 = t45;

    // 0x142406739: mov r8, rbx
    r8 = v3273;

    // 0x142406743: xor r11, rbx
    r11 = t46;

    // 0x142406752: xor rcx, r11
    rcx = t47;

    // 0x142406755: sete dl
    rdx = t48;

    // 0x14240675b: or rcx, rax
    rcx = t49;

    // 0x14240675e: setne bl
    rbx = t50;

    // 0x14240676b: mov rdx, r14
    rdx = v3304;

    // 0x14240676e: xor rdx, rax
    rdx = t51;

    // 0x142406771: imul rdx, rax
    rdx = t52;

    // 0x142406775: mov rcx, rdx
    rcx = v3429;

    // 0x142406778: shr rcx, 0x3c
    rcx = t53;

    // 0x14240677c: mov rsi, rdx
    rsi = v3429;

    // 0x14240677f: shr rsi, 0x20
    rsi = t54;

    // 0x142406783: shr rsi, cl
    rsi = t55;

    // 0x142406786: xor rsi, rdx
    rsi = t56;

    // 0x142406789: imul rsi, rax
    rsi = t57;

    // 0x14240678d: xor rsi, r8
    rsi = t58;

    // 0x14240679f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424067c2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1424067d1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1424067e0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14240683e: sete dl
    rdx = t59;

    // 0x142406844: setne r14b
    r14 = t60;

    // 0x14240685e: mov rsi, rax
    rsi = v3651;

    // 0x142406867: or r14b, bl
    r14 = t61;

    // 0x142406944: mov rsi, r8
    rsi = v4032;

    // 0x142406947: xor rsi, rdx
    rsi = v4039;

    // 0x14240694e: mov rcx, rsi
    rcx = v4050;

    // 0x142406955: mov rax, rsi
    rax = v4050;

    // 0x14240696c: mov r10, r8
    r10 = v4032;

    // 0x14240696f: mov r11, r8
    r11 = v4032;

    // 0x142406972: xor r10, rsi
    r10 = v4086;

    // 0x142406979: mov rcx, r10
    rcx = v4099;

    // 0x142406980: mov r8, r10
    r8 = v4099;

    // 0x1424069c0: mov rdx, r11
    rdx = v4090;

    // 0x1424069ca: xor rdx, rax
    rdx = v4188;

    // 0x1424069d1: mov rcx, rdx
    rcx = v4210;

    // 0x1424069d8: mov rsi, rdx
    rsi = v4210;

    // 0x1424069ec: mov r15, r8
    r15 = v4139;

    // 0x142406a22: mov rdx, r11
    rdx = v4090;

    // 0x142406a25: xor rdx, rax
    rdx = v4308;

    // 0x142406a2c: mov rcx, rdx
    rcx = v4319;

    // 0x142406a33: mov rsi, rdx
    rsi = v4319;

    // 0x142406a6b: mov rcx, rdx
    rcx = v4361;

    // 0x142406a77: movzx eax, r14b
    rax = t62;

    // 0x142406a82: or rcx, rax
    rcx = t63;

    // 0x142406a85: mov r12, qword ptr [rbp - 0x120]
    r12 = v3239;

    // 0x142406a8c: imul r12, rcx
    r12 = t64;

    // 0x142406a90: add r12, r9
    r12 = t65;

    // 0x142406a9d: imul rax, qword ptr [rbp - 0x30]
    rax = t66;

    // 0x142406aa9: add rax, rdi
    rax = t67;

    // 0x142406ab6: imul r14, qword ptr [rbp - 0x130]
    r14 = t68;

    // 0x142406abe: add r14, rax
    r14 = t69;

    // 0x142406acb: mov r9, qword ptr [rbp - 0x138]
    r9 = v2820;

    // 0x142406ad5: mov rdx, r14
    rdx = v4478;

    // 0x142406ad8: sub rdx, rax
    rdx = t70;

    // 0x142406ae5: add rsi, rdx
    rsi = t71;

    // 0x142406ae8: mov r11, qword ptr [rbp - 0x18]
    r11 = v2926;

    // 0x142406aec: add rax, r11
    rax = t72;

    // 0x142406af9: add rbx, rax
    rbx = t73;

    // 0x142406afc: imul rsi, rcx
    rsi = t74;

    // 0x142406b00: add rbx, rsi
    rbx = t75;

    // 0x142406b08: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x142406b0c: lea r15d, [rdx + rax]
    r15 = t76;

    // 0x142406b10: mov r13, qword ptr [rbp - 0x50]
    r13 = v2864;

    // 0x142406b21: and r15d, edx
    r15 = t77;

    // 0x142406b29: setb dl
    rdx = t78;

    // 0x142406b2c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2977;

    // 0x142406b30: add esi, edx
    rsi = t79;

    // 0x142406b32: mov rax, rsi
    rax = v4596;

    // 0x142406b35: shl rax, 0x18
    rax = t80;

    // 0x142406b39: or r15, rax
    r15 = t81;

    // 0x142406b44: sete al
    rax = t82;

    // 0x142406b47: and eax, edx
    rax = t83;

    // 0x142406b49: add eax, dword ptr [rbp - 0x40]
    rax = t84;

    // 0x142406b4c: shl rax, 0x30
    rax = t85;

    // 0x142406b5a: and r15, rdx
    r15 = t86;

    // 0x142406b5d: or r15, rax
    r15 = t87;

    // 0x142406b60: mov r10, rdi
    r10 = v4462;

    // 0x142406b63: mov r8, rdi
    r8 = v4462;

    // 0x142406b66: sub r10, r15
    r10 = t88;

    // 0x142406b70: sub r15, rax
    r15 = t89;

    // 0x142406b73: imul r10, rcx
    r10 = t90;

    // 0x142406b77: add r10, r15
    r10 = t91;

    // 0x142406b87: sub r14, rax
    r14 = t92;

    // 0x142406b94: add rdi, r14
    rdi = t93;

    // 0x142406b97: imul rdi, rcx
    rdi = t94;

    // 0x142406b9b: add rax, r11
    rax = t95;

    // 0x142406ba8: add r11, rax
    r11 = t96;

    // 0x142406bab: add r11, rdi
    r11 = t97;

    // 0x142406be7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2901;

    // 0x142406bee: mov r15, rdx
    r15 = v4801;

    // 0x142406bf1: xor r15, r14
    r15 = t98;

    // 0x142406bf4: imul r15, r14
    r15 = t99;

    // 0x142406bf8: mov rcx, r15
    rcx = v4812;

    // 0x142406bfb: shr rcx, 0x3c
    rcx = t100;

    // 0x142406bff: mov rdi, r15
    rdi = v4812;

    // 0x142406c02: shr rdi, 0x20
    rdi = t101;

    // 0x142406c06: shr rdi, cl
    rdi = t102;

    // 0x142406c0c: mov r9, r8
    r9 = v4678;

    // 0x142406c19: xor rdi, r15
    rdi = t103;

    // 0x142406c1c: imul rdi, r14
    rdi = t104;

    // 0x142406c2a: mov r14, rdx
    r14 = v4801;

    // 0x142406c2d: xor r14, rax
    r14 = t105;

    // 0x142406c30: imul r14, rax
    r14 = t106;

    // 0x142406c34: mov rcx, r14
    rcx = v4892;

    // 0x142406c37: shr rcx, 0x3c
    rcx = t107;

    // 0x142406c3b: mov r15, r14
    r15 = v4892;

    // 0x142406c3e: shr r15, 0x20
    r15 = t108;

    // 0x142406c42: shr r15, cl
    r15 = t109;

    // 0x142406c45: xor r15, r14
    r15 = t110;

    // 0x142406c48: imul r15, rax
    r15 = t111;

    // 0x142406c4c: xor rdi, r15
    rdi = t112;

    // 0x142406c4f: mov rax, r15
    rax = v4928;

    // 0x142406c5c: mov r14, rdx
    r14 = v4801;

    // 0x142406c5f: xor r14, r8
    r14 = t113;

    // 0x142406c62: imul r14, r8
    r14 = t114;

    // 0x142406c66: mov rcx, r14
    rcx = v4952;

    // 0x142406c69: shr rcx, 0x3c
    rcx = t115;

    // 0x142406c6d: mov r15, r14
    r15 = v4952;

    // 0x142406c70: shr r15, 0x20
    r15 = t116;

    // 0x142406c74: shr r15, cl
    r15 = t117;

    // 0x142406c81: xor rcx, rdi
    rcx = t118;

    // 0x142406c84: xor r15, r14
    r15 = t119;

    // 0x142406c87: imul r15, r8
    r15 = t120;

    // 0x142406c8b: xor r15, rax
    r15 = t121;

    // 0x142406c8e: mov r8, rax
    r8 = v4939;

    // 0x142406ca2: xor rax, r15
    rax = t122;

    // 0x142406cc0: or rax, rcx
    rax = t123;

    // 0x142406cc3: sete dil
    rdi = t124;

    // 0x142406cd7: xor rdx, rax
    rdx = t125;

    // 0x142406cda: imul rdx, rax
    rdx = t126;

    // 0x142406cde: mov rcx, rdx
    rcx = v5091;

    // 0x142406ce1: shr rcx, 0x3c
    rcx = t127;

    // 0x142406ce5: mov r14, rdx
    r14 = v5091;

    // 0x142406ce8: shr r14, 0x20
    r14 = t128;

    // 0x142406cec: shr r14, cl
    r14 = t129;

    // 0x142406cef: xor r14, rdx
    r14 = t130;

    // 0x142406cf2: imul r14, rax
    r14 = t131;

    // 0x142406cf6: xor r14, r8
    r14 = t132;

    // 0x142406d0b: sete cl
    rcx = t133;

    // 0x142406d14: mov eax, edi
    rax = t134;

    // 0x142406d16: and eax, ecx
    rax = t135;

    // 0x142406d18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4402;

    // 0x142406d1f: and ecx, eax
    rcx = t136;

    // 0x142406d27: mov rcx, rax
    rcx = v5163;

    // 0x142406d2e: mov rax, qword ptr [rbp - 0x110]
    rax = v4279;

    // 0x142406d35: or rax, qword ptr [rbp - 0x10]
    rax = v4159;

    // 0x142406d44: mov rdx, rsi
    rdx = v5038;

    // 0x142406d4a: mov eax, dword ptr [rbp - 0x38]
    rax = t137;

    // 0x142406d4d: and eax, dword ptr [rbp - 0x80]
    rax = t138;

    // 0x142406d56: and eax, dword ptr [rbp - 0x28]
    rax = t139;

    // 0x142406d5d: and eax, ecx
    rax = t140;

    // 0x142406d5f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4422;

    // 0x142406d66: and esi, ecx
    rsi = t141;

    // 0x142406d68: or esi, eax
    rsi = t142;

    // 0x142406d83: mov r8, rcx
    r8 = v5298;

    // 0x142406daa: mov r9, rdi
    r9 = v5372;

    // 0x142406db1: add r9, qword ptr [rbp - 0x88]
    r9 = v3121;

    // 0x142406df1: and r9, rcx
    r9 = t143;

    // 0x142406df4: or r9, rax
    r9 = v5487;

    // 0x142406dfe: mov r15, rax
    r15 = v5501;

    // 0x142406e16: mov rdx, rsi
    rdx = v5535;

    // 0x142406e19: mov r8, rsi
    r8 = v5535;

    // 0x142406e31: and r9, rsi
    r9 = t144;

    // 0x142406e34: or r9, rdx
    r9 = v5561;

    // 0x142406e37: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x142406e3c: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x142406eb1: and r9, rcx
    r9 = t145;

    // 0x142406eb4: or r9, rax
    r9 = v5748;

    // 0x142406eb7: mov rdx, r15
    rdx = v5505;

    // 0x142406ebe: mov rax, r12
    rax = v5514;

    // 0x142406ecc: mov rdx, rdi
    rdx = v5790;

    // 0x142406ecf: mov r8, rdi
    r8 = v5790;

    // 0x142406ee0: and r9, rsi
    r9 = t146;

    // 0x142406ee3: or r9, rdx
    r9 = v5805;

    // 0x142406ee6: mov rdx, r13
    rdx = v5579;

    // 0x142406ef4: mov rdx, r14
    rdx = v5604;

    // 0x142406f06: mov rdx, r13
    rdx = v5579;

    // 0x142406f11: mov rdx, r15
    rdx = v5505;

    // 0x142406f18: mov rsi, r14
    rsi = v5604;

    // 0x142406f26: mov rdi, r12
    rdi = v5514;

    // 0x142406f5e: and r9, rcx
    r9 = t147;

    // 0x142406f61: or r9, rax
    r9 = v6019;

    // 0x142406f64: mov rcx, r12
    rcx = v5514;

    // 0x142406f6f: mov rax, r15
    rax = v5505;

    // 0x142406f7b: mov rcx, rdx
    rcx = v6070;

    // 0x142406f7e: mov rdi, rdx
    rdi = v6070;

    // 0x142406f8f: and r9, rdx
    r9 = t148;

    // 0x142406f92: or r9, rcx
    r9 = v6085;

    // 0x142406f95: mov rcx, r14
    rcx = v5604;

    // 0x142406fa3: mov rcx, r13
    rcx = v5579;

    // 0x142406fb5: mov rcx, r12
    rcx = v5514;

    // 0x142406fc0: mov r11, r14
    r11 = v5604;

    // 0x142406fc7: mov rdx, r15
    rdx = v5505;

    // 0x142406fce: mov rsi, r13
    rsi = v5579;

    // 0x142407010: and r9, rcx
    r9 = t149;

    // 0x142407013: or r9, rax
    r9 = v6285;

    // 0x142407020: mov rdi, r9
    rdi = v6292;

    // 0x142407023: xor rdi, rdx
    rdi = t150;

    // 0x142407026: imul rdi, rdx
    rdi = t151;

    // 0x14240702a: mov rcx, rdi
    rcx = v6310;

    // 0x14240702d: shr rcx, 0x3c
    rcx = t152;

    // 0x142407031: mov rax, rdi
    rax = v6310;

    // 0x142407034: shr rax, 0x20
    rax = t153;

    // 0x142407038: shr rax, cl
    rax = t154;

    // 0x14240703b: xor rax, rdi
    rax = t155;

    // 0x14240703e: imul rax, rdx
    rax = t156;

    // 0x14240704c: mov rdi, r9
    rdi = v6292;

    // 0x14240704f: xor rdi, rdx
    rdi = t157;

    // 0x142407052: imul rdi, rdx
    rdi = t158;

    // 0x142407056: mov rcx, rdi
    rcx = v6361;

    // 0x142407059: shr rcx, 0x3c
    rcx = t159;

    // 0x14240705d: mov rsi, rdi
    rsi = v6361;

    // 0x142407060: shr rsi, 0x20
    rsi = t160;

    // 0x142407064: shr rsi, cl
    rsi = t161;

    // 0x142407067: xor rsi, rdi
    rsi = t162;

    // 0x14240706a: imul rsi, rdx
    rsi = t163;

    // 0x14240706e: xor rax, rsi
    rax = t164;

    // 0x142407080: sete dl
    rdx = t165;

    // 0x14240708d: mov rdi, r9
    rdi = v6292;

    // 0x142407097: xor rdi, rax
    rdi = t166;

    // 0x14240709a: imul rdi, rax
    rdi = t167;

    // 0x14240709e: mov rcx, rdi
    rcx = v6449;

    // 0x1424070a1: shr rcx, 0x3c
    rcx = t168;

    // 0x1424070a5: mov r15, rdi
    r15 = v6449;

    // 0x1424070a8: shr r15, 0x20
    r15 = t169;

    // 0x1424070ac: shr r15, cl
    r15 = t170;

    // 0x1424070af: xor r15, rdi
    r15 = t171;

    // 0x1424070b2: imul r15, rax
    r15 = t172;

    // 0x1424070b6: xor r15, rsi
    r15 = t173;

    // 0x1424070d2: sete al
    rax = t174;

    // 0x1424070d5: and eax, edx
    rax = t175;

    // 0x1424070d7: mov r8d, eax
    r8 = t175;

    // 0x1424070ea: mov rdx, r9
    rdx = v6292;

    // 0x1424070ed: xor rdx, rax
    rdx = t176;

    // 0x1424070f0: imul rdx, rax
    rdx = t177;

    // 0x1424070f4: mov rcx, rdx
    rcx = v6549;

    // 0x1424070f7: shr rcx, 0x3c
    rcx = t178;

    // 0x1424070fb: mov rdi, rdx
    rdi = v6549;

    // 0x1424070fe: shr rdi, 0x20
    rdi = t179;

    // 0x142407102: shr rdi, cl
    rdi = t180;

    // 0x142407105: xor rdi, rdx
    rdi = t181;

    // 0x142407108: imul rdi, rax
    rdi = t182;

    // 0x14240710c: xor rdi, rsi
    rdi = t183;

    // 0x142407121: sete al
    rax = t184;

    // 0x14240712a: and r8d, eax
    r8 = t185;

    // 0x142407134: mov r8, r13
    r8 = v5579;

    // 0x142407140: mov r13, qword ptr [rbp - 0x18]
    r13 = v5505;

    // 0x142407156: mov rdi, r12
    rdi = v5514;

    // 0x142407170: mov rcx, r8
    rcx = v6632;

    // 0x14240717e: mov rcx, r13
    rcx = v6650;

    // 0x142407181: mov rsi, r13
    rsi = v6650;

    // 0x142407188: mov r9, r14
    r9 = v5604;

    // 0x1424071b7: mov rdi, r14
    rdi = v5604;

    // 0x1424071be: mov r15, r8
    r15 = v6632;

    // 0x1424071e7: mov rax, r14
    rax = v5604;

    // 0x1424071ee: mov r12, r8
    r12 = v6632;

    // 0x14240726d: mov rcx, rsi
    rcx = v6753;

    // 0x142407270: mov r10, rsi
    r10 = v6753;

    // 0x142407277: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5514;

    // 0x14240727b: mov r12, rdx
    r12 = v7179;

    // 0x14240729c: mov r10, r8
    r10 = v6632;

    // 0x1424072ab: mov rbx, r14
    rbx = v5604;

    // 0x1424072bd: mov rax, rcx
    rax = v7168;

    // 0x1424072c4: mov r15, r14
    r15 = v5604;

    // 0x1424072f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6121;

    // 0x1424072fe: mov rax, qword ptr [rbp - 0xc0]
    rax = v6101;

    // 0x14240730a: mov rax, rcx
    rax = v7408;

    // 0x142407311: or r13, rax
    r13 = v7412;

    // 0x142407314: mov rax, rdx
    rax = v7396;

    // 0x142407354: or r13, rax
    r13 = v7514;

    // 0x142407357: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6632;

    // 0x14240736e: mov rcx, r12
    rcx = v7567;

    // 0x142407382: or r13, rcx
    r13 = v7571;

    // 0x1424073cc: or r13, rax
    r13 = v7705;

    // 0x1424073d6: mov rax, rcx
    rax = v7736;

    // 0x1424073ea: or r13, rax
    r13 = v7740;

    // 0x142407428: or r13, rax
    r13 = v7849;

    // 0x142407439: mov rax, rcx
    rax = v7884;

    // 0x14240744d: or r13, rax
    r13 = v7888;

    // 0x14240748f: or r13, rax
    r13 = v7999;

    // 0x14240749c: mov r8, r13
    r8 = v8015;

    // 0x14240749f: xor r8, rdx
    r8 = v8022;

    // 0x1424074a6: mov rcx, r8
    rcx = v8033;

    // 0x1424074ad: mov rax, r8
    rax = v8033;

    // 0x1424074c4: mov r9, r13
    r9 = v8015;

    // 0x1424074c7: xor r9, r8
    r9 = v8069;

    // 0x1424074ce: mov rcx, r9
    rcx = v8080;

    // 0x1424074d5: mov rsi, r9
    rsi = v8080;

    // 0x1424074ed: mov r15, rsi
    r15 = v8120;

    // 0x142407508: mov r12d, dword ptr [rbp - 0xe0]
    r12 = t185;

    // 0x14240750f: and r12d, eax
    r12 = t186;

    // 0x142407512: mov r8, qword ptr [rbp - 0x110]
    r8 = v5298;

    // 0x142407534: mov r9, r8
    r9 = v8164;

    // 0x142407620: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6632;

    // 0x142407638: mov rsi, rdi
    rsi = v8651;

    // 0x142407678: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v5848;

    // 0x142407681: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5821;

    // 0x14240768b: mov rdx, rsi
    rdx = v8821;

    // 0x142407692: or rax, rdx
    rax = v8825;

    // 0x142407698: mov rdx, rdi
    rdx = v8811;

    // 0x1424076ae: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5912;

    // 0x1424076c1: mov rdx, rcx
    rdx = v8915;

    // 0x1424076df: or rax, rcx
    rax = v8947;

    // 0x1424076e2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5505;

    // 0x1424076e6: mov rdx, rsi
    rdx = v8961;

    // 0x1424076ed: mov r8, qword ptr [rbp - 0x20]
    r8 = v5514;

    // 0x1424076f1: mov rcx, r8
    rcx = v8972;

    // 0x1424076ff: mov rdx, rdi
    rdx = v8993;

    // 0x142407713: or rax, rdx
    rax = v8997;

    // 0x14240771e: mov rdx, rsi
    rdx = v8961;

    // 0x142407721: mov r9, rsi
    r9 = v8961;

    // 0x142407728: mov rsi, r8
    rsi = v8972;

    // 0x142407764: or rax, rcx
    rax = v9142;

    // 0x14240776d: mov rdi, r8
    rdi = v8972;

    // 0x14240777a: mov rdx, rsi
    rdx = v9184;

    // 0x14240777d: mov r8, rsi
    r8 = v9184;

    // 0x14240778e: or rax, rdx
    rax = v9201;

    // 0x1424077d0: or rax, rcx
    rax = v9330;

    // 0x1424077d5: mov rsi, r9
    rsi = v9044;

    // 0x1424077de: mov rcx, rdx
    rcx = v9356;

    // 0x1424077ef: or rax, rcx
    rax = v9371;

    // 0x142407807: mov rdx, rdi
    rdx = v9409;

    // 0x142407831: or rax, rcx
    rax = v9498;

    // 0x14240783e: mov r8, rax
    r8 = v9505;

    // 0x142407841: xor r8, rdx
    r8 = v9512;

    // 0x142407848: mov rcx, r8
    rcx = v9523;

    // 0x14240784f: mov rsi, r8
    rsi = v9523;

    // 0x142407866: mov r10, rax
    r10 = v9505;

    // 0x142407869: xor r10, r9
    r10 = v9559;

    // 0x142407870: mov rcx, r10
    rcx = v9570;

    // 0x142407877: mov rdi, r10
    rdi = v9570;

    // 0x1424078ab: mov r9, r13
    r9 = v8015;

    // 0x1424078ae: xor r9, rsi
    r9 = v9640;

    // 0x1424078b5: mov rcx, r9
    rcx = v9651;

    // 0x1424078bc: mov r10, r9
    r10 = v9651;

    // 0x1424078fc: mov r9, r13
    r9 = v8015;

    // 0x1424078ff: xor r9, rsi
    r9 = v9737;

    // 0x142407906: mov rcx, r9
    rcx = v9748;

    // 0x14240790d: mov r10, r9
    r10 = v9748;

    // 0x142407947: mov r9, rax
    r9 = v9505;

    // 0x14240794a: xor r9, rsi
    r9 = v9823;

    // 0x142407951: mov rcx, r9
    rcx = v9834;

    // 0x142407958: mov r10, r9
    r10 = v9834;

    // 0x142407991: mov r9, rax
    r9 = v9505;

    // 0x142407994: xor r9, rsi
    r9 = v9911;

    // 0x14240799b: mov rcx, r9
    rcx = v9922;

    // 0x1424079a2: mov r10, r9
    r10 = v9922;

    // 0x1424079cf: and ebx, r12d
    rbx = t187;

    // 0x1424079d9: and ebx, r11d
    rbx = t188;

    // 0x1424079df: mov ecx, ebx
    rcx = t188;

    // 0x1424079e1: and ecx, esi
    rcx = t189;

    // 0x1424079e3: or ecx, dword ptr [rbp - 0x1f0]
    rcx = t190;

    // 0x1424079f5: or ecx, dword ptr [rbp - 0x220]
    rcx = t136;

    // 0x1424079fb: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t191;

    // 0x142407a03: add rcx, qword ptr [rbp - 0xe8]
    rcx = t192;

    // 0x142407a0a: mov r10, rcx
    r10 = v10088;

    // 0x142407a17: mov r8, qword ptr [rbp - 0x138]
    r8 = v2820;

    // 0x142407a2b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x142407a2f: mov r9, rbx
    r9 = v10111;

    // 0x142407a32: xor r9, rsi
    r9 = t193;

    // 0x142407a35: imul r9, rsi
    r9 = t194;

    // 0x142407a39: mov rcx, r9
    rcx = v10122;

    // 0x142407a3c: shr rcx, 0x3c
    rcx = t195;

    // 0x142407a40: mov r11, r9
    r11 = v10122;

    // 0x142407a43: shr r11, 0x20
    r11 = t196;

    // 0x142407a47: shr r11, cl
    r11 = t197;

    // 0x142407a5e: xor r11, r9
    r11 = t198;

    // 0x142407a61: imul r11, rsi
    r11 = t199;

    // 0x142407a6f: mov r9, rbx
    r9 = v10111;

    // 0x142407a72: xor r9, rsi
    r9 = t200;

    // 0x142407a75: imul r9, rsi
    r9 = t201;

    // 0x142407a79: mov rcx, r9
    rcx = v10194;

    // 0x142407a7c: shr rcx, 0x3c
    rcx = t202;

    // 0x142407a80: mov rdx, r9
    rdx = v10194;

    // 0x142407a83: shr rdx, 0x20
    rdx = t203;

    // 0x142407a87: shr rdx, cl
    rdx = t204;

    // 0x142407a8a: xor rdx, r9
    rdx = t205;

    // 0x142407a8d: imul rdx, rsi
    rdx = t206;

    // 0x142407a91: xor r11, rdx
    r11 = t207;

    // 0x142407a9e: mov r14, rbx
    r14 = v10111;

    // 0x142407aa1: mov r15, rbx
    r15 = v10111;

    // 0x142407aa4: xor r14, r9
    r14 = t208;

    // 0x142407aa7: imul r14, r9
    r14 = t209;

    // 0x142407aab: mov rcx, r14
    rcx = v10254;

    // 0x142407aae: shr rcx, 0x3c
    rcx = t210;

    // 0x142407ab2: mov rbx, r14
    rbx = v10254;

    // 0x142407ab5: shr rbx, 0x20
    rbx = t211;

    // 0x142407ab9: shr rbx, cl
    rbx = t212;

    // 0x142407ac6: add rsi, r11
    rsi = t213;

    // 0x142407ac9: xor rbx, r14
    rbx = t214;

    // 0x142407acc: imul rbx, r9
    rbx = t215;

    // 0x142407ad0: xor rbx, rdx
    rbx = t216;

    // 0x142407add: mov r11, r15
    r11 = v10245;

    // 0x142407ae0: xor r11, r9
    r11 = t217;

    // 0x142407ae3: imul r11, r9
    r11 = t218;

    // 0x142407ae7: mov rcx, r11
    rcx = v10322;

    // 0x142407aea: shr rcx, 0x3c
    rcx = t219;

    // 0x142407aee: mov r14, r11
    r14 = v10322;

    // 0x142407af1: shr r14, 0x20
    r14 = t220;

    // 0x142407af5: shr r14, cl
    r14 = t221;

    // 0x142407b02: xor rcx, rbx
    rcx = t222;

    // 0x142407b05: xor r14, r11
    r14 = t223;

    // 0x142407b08: imul r14, r9
    r14 = t224;

    // 0x142407b0c: xor r14, rdx
    r14 = t225;

    // 0x142407b19: xor r9, r14
    r9 = t226;

    // 0x142407b1c: mov r12, qword ptr [rbp - 0x50]
    r12 = v2864;

    // 0x142407b2d: or r9, rcx
    r9 = t227;

    // 0x142407b30: sete bl
    rbx = t228;

    // 0x142407b3d: mov r11, r15
    r11 = v10245;

    // 0x142407b40: xor r11, r9
    r11 = t229;

    // 0x142407b43: imul r11, r9
    r11 = t230;

    // 0x142407b47: mov rcx, r11
    rcx = v10431;

    // 0x142407b4a: shr rcx, 0x3c
    rcx = t231;

    // 0x142407b4e: mov r14, r11
    r14 = v10431;

    // 0x142407b51: shr r14, 0x20
    r14 = t232;

    // 0x142407b55: shr r14, cl
    r14 = t233;

    // 0x142407b58: xor r14, r11
    r14 = t234;

    // 0x142407b5b: imul r14, r9
    r14 = t235;

    // 0x142407b5f: xor r14, rdx
    r14 = t236;

    // 0x142407b74: sete cl
    rcx = t237;

    // 0x142407b77: and ecx, ebx
    rcx = t238;

    // 0x142407b79: imul rcx, rsi
    rcx = t239;

    // 0x142407b7d: mov r14, rcx
    r14 = v10500;

    // 0x142407b8a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2901;

    // 0x142407b91: xor rsi, rdx
    rsi = t240;

    // 0x142407b94: imul rsi, rdx
    rsi = t241;

    // 0x142407b98: mov rcx, rsi
    rcx = v10517;

    // 0x142407b9b: shr rcx, 0x3c
    rcx = t242;

    // 0x142407b9f: mov r9, rsi
    r9 = v10517;

    // 0x142407ba2: shr r9, 0x20
    r9 = t243;

    // 0x142407ba6: shr r9, cl
    r9 = t244;

    // 0x142407ba9: xor r9, rsi
    r9 = t245;

    // 0x142407bac: imul r9, rdx
    r9 = t246;

    // 0x142407bb0: xor r9, qword ptr [rbp - 0x108]
    r9 = t247;

    // 0x142407bb7: mov r15, r9
    r15 = v10557;

    // 0x142407bc4: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3636;

    // 0x142407bcb: mov rdx, rdi
    rdx = v10568;

    // 0x142407bce: xor rdx, r11
    rdx = v10566;

    // 0x142407bd5: mov rcx, rdx
    rcx = v10579;

    // 0x142407bdc: mov rsi, rdx
    rsi = v10579;

    // 0x142407bf3: mov rbx, rdi
    rbx = v10568;

    // 0x142407bf6: xor rbx, r9
    rbx = v10615;

    // 0x142407bfd: mov rcx, rbx
    rcx = v10626;

    // 0x142407c04: mov rdx, rbx
    rdx = v10626;

    // 0x142407c19: mov r10, r12
    r10 = v10387;

    // 0x142407c30: sub rbx, r14
    rbx = t248;

    // 0x142407c33: add rbx, 0xdab46
    rbx = t249;

    // 0x142407c48: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5163;

    // 0x142407c53: sub r15, r14
    r15 = t250;

    // 0x142407c5d: mov r14, r15
    r14 = v10747;

    // 0x142407c60: sub r14, rbx
    r14 = v10766;

    // 0x142407c6d: add r8, r14
    r8 = t251;

    // 0x142407cad: mov r9, rdi
    r9 = v10568;

    // 0x142407cb0: xor r9, rdx
    r9 = v10846;

    // 0x142407cb7: mov rcx, r9
    rcx = v10857;

    // 0x142407cbe: mov r11, r9
    r11 = v10857;

    // 0x142407cfd: mov r11, rdi
    r11 = v10568;

    // 0x142407d00: xor r11, r9
    r11 = v10942;

    // 0x142407d07: mov rcx, r11
    rcx = v10953;

    // 0x142407d0e: mov r12, r11
    r12 = v10953;

    // 0x142407d4f: mov r9, rcx
    r9 = v11040;

    // 0x142407d63: xor rdi, rdx
    rdi = v11060;

    // 0x142407d6a: mov rcx, rdi
    rcx = v11069;

    // 0x142407d71: mov r12, rdi
    r12 = v11069;

    // 0x142407d8c: add rbx, r8
    rbx = v10786;

    // 0x142407d8f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10504;

    // 0x142407d93: lea r11, [rbx + rcx]
    r11 = v11135;

    // 0x142407d97: mov rcx, r12
    rcx = v11109;

    // 0x142407d9a: sub rcx, r11
    rcx = t252;

    // 0x142407da7: add rdi, rcx
    rdi = t253;

    // 0x142407db4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3121;

    // 0x142407dbb: xor rdx, r12
    rdx = t254;

    // 0x142407dbe: imul rdx, r12
    rdx = t255;

    // 0x142407dc2: mov rcx, rdx
    rcx = v11170;

    // 0x142407dc5: shr rcx, 0x3c
    rcx = t256;

    // 0x142407dc9: mov r8, rdx
    r8 = v11170;

    // 0x142407dcc: shr r8, 0x20
    r8 = t257;

    // 0x142407dd0: shr r8, cl
    r8 = t258;

    // 0x142407de6: xor r8, rdx
    r8 = t259;

    // 0x142407de9: imul r8, r12
    r8 = t260;

    // 0x142407ded: xor r8, qword ptr [rbp - 0xc8]
    r8 = t261;

    // 0x142407df8: mov rcx, r8
    rcx = v11237;

    // 0x142407dfb: mov r9, r8
    r9 = v11237;

    // 0x142407e05: sub rcx, r11
    rcx = t262;

    // 0x142407e08: sub rcx, rdi
    rcx = v11263;

    // 0x142407e15: add r12, rcx
    r12 = t263;

    // 0x142407e1f: add r9, qword ptr [rbp - 0x108]
    r9 = t264;

    // 0x142407e2d: sub r9, rbx
    r9 = v11297;

    // 0x142407e30: sub r9, rdi
    r9 = v11316;

    // 0x142407e33: sub r9, r12
    r9 = v11324;

    // 0x142407e40: mov rdx, qword ptr [rbp - 0x200]
    rdx = v6292;

    // 0x142407e47: xor rdx, r8
    rdx = t265;

    // 0x142407e4a: imul rdx, r8
    rdx = t266;

    // 0x142407e4e: mov rcx, rdx
    rcx = v11351;

    // 0x142407e51: shr rcx, 0x3c
    rcx = t267;

    // 0x142407e55: mov r10, rdx
    r10 = v11351;

    // 0x142407e58: shr r10, 0x20
    r10 = t268;

    // 0x142407e5c: shr r10, cl
    r10 = t269;

    // 0x142407e69: add rsi, r9
    rsi = t270;

    // 0x142407e6c: xor r10, rdx
    r10 = t271;

    // 0x142407e6f: imul r10, r8
    r10 = t272;

    // 0x142407e73: xor r10, qword ptr [rbp - 0x228]
    r10 = t273;

    // 0x142407e8b: xor rax, r8
    rax = v11419;

    // 0x142407e92: mov rcx, rax
    rcx = v11428;

    // 0x142407e99: mov r9, rax
    r9 = v11428;

    // 0x142407eb4: xor r13, rax
    r13 = v11468;

    // 0x142407ebb: mov rcx, r13
    rcx = v11477;

    // 0x142407ec2: mov r8, r13
    r8 = v11477;

    // 0x142407ee7: add r12, rdi
    r12 = v11244;

    // 0x142407eea: mov rax, qword ptr [rbp - 0x48]
    rax = v5236;

    // 0x142407eee: mov r9, qword ptr [rbp - 0x40]
    r9 = v10729;

    // 0x142407efd: add r11, r12
    r11 = v11137;

    // 0x142407f00: add r11, rsi
    r11 = v11577;

    // 0x142407f03: mov rcx, r10
    rcx = v11401;

    // 0x142407f06: sub rcx, r11
    rcx = t274;

    // 0x142407f13: add rax, rcx
    rax = t275;

    // 0x142407f20: mov r10, qword ptr [rbp - 0x208]
    r10 = v4090;

    // 0x142407f27: xor r10, rdx
    r10 = v11613;

    // 0x142407f2e: mov rcx, r10
    rcx = v11624;

    // 0x142407f35: mov rdi, r10
    rdi = v11624;

    // 0x142407f3f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2864;

    // 0x142407f6b: mov rdx, rdi
    rdx = v11693;

    // 0x142407f75: sub rdx, r11
    rdx = t276;

    // 0x142407f78: add rax, r8
    rax = t277;

    // 0x142407f7f: sub rdx, rax
    rdx = v11728;

    // 0x142407f8c: add rcx, rdx
    rcx = t278;

    // 0x142407f8f: sub r14, r12
    r14 = v10768;

    // 0x142407f92: sub r14, qword ptr [rbp - 0x158]
    r14 = v11766;

    // 0x142407f99: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4402;

    // 0x142407fa6: mov r11, r13
    r11 = v11653;

    // 0x142407fb1: mov rdx, rdi
    rdx = v11693;

    // 0x142407fbe: sub r14, rsi
    r14 = v11774;

    // 0x142407fc1: add r14, rdx
    r14 = t279;

    // 0x142407fc4: sub r14, rax
    r14 = v11835;

    // 0x142407fc7: sub r14, rcx
    r14 = v11843;

    // 0x142407fd4: add rdx, r14
    rdx = t280;

    // 0x142407fd7: mov rdi, qword ptr [rbp - 0x240]
    rdi = v3493;

    // 0x142407fde: mov r8, qword ptr [rbp - 0x20]
    r8 = v10504;

    // 0x142407fe2: add rdi, r8
    rdi = t281;

    // 0x142407fe5: add rbx, rdi
    rbx = v11873;

    // 0x142407fe8: add rbx, r12
    rbx = v11881;

    // 0x142407feb: add rbx, rsi
    rbx = v11889;

    // 0x142407fee: add rbx, rax
    rbx = v11897;

    // 0x142407ff1: add rbx, rcx
    rbx = v11905;

    // 0x142407ff4: mov rax, r10
    rax = v11782;

    // 0x142408005: add rbx, rdx
    rbx = v11913;

    // 0x14240800f: mov eax, dword ptr [rbp - 0x168]
    rax = t282;

    // 0x142408015: and al, byte ptr [rbp - 0x188]
    rax = t283;

    // 0x14240801b: movzx eax, al
    rax = t284;

    // 0x142408021: mov rcx, rax
    rcx = v11978;

    // 0x142408024: mov rdi, rax
    rdi = v11978;

    // 0x14240802e: mov rsi, qword ptr [rbp - 0x280]
    rsi = v3506;

    // 0x142408043: mov rax, rcx
    rax = v12002;

    // 0x142408053: mov r8, rcx
    r8 = v12002;

    // 0x14240805a: add rdx, r8
    rdx = v12019;

    // 0x14240805d: mov rbx, rdi
    rbx = v11987;

    // 0x142408060: mov r8, qword ptr [rbp - 0x90]
    r8 = v3519;

    // 0x14240806b: mov rdi, rbx
    rdi = v12035;

    // 0x142408072: add rdi, rdx
    rdi = v12023;

    // 0x142408075: add rax, rsi
    rax = v12000;

    // 0x14240807f: mov r9, rsi
    r9 = v12000;

    // 0x142408093: mov rax, r13
    rax = v11653;

    // 0x1424080a1: mov edx, dword ptr [rbp - 0x38]
    rdx = t285;

    // 0x1424080a4: and edx, dword ptr [rbp - 0x28]
    rdx = t286;

    // 0x1424080ce: mov rax, rcx
    rax = v12002;

    // 0x1424080db: add rdx, rsi
    rdx = v12170;

    // 0x1424080e2: add rbx, rdx
    rbx = v12194;

    // 0x1424080ec: sub rax, r9
    rax = v12178;

    // 0x1424080f6: sbb rbx, r8
    rbx = v12206;

    // 0x14240810a: mov rax, qword ptr [rbp - 0xe0]
    rax = v8346;

    // 0x142408111: mov rdi, rax
    rdi = v12265;

    // 0x142408114: xor rdi, rdx
    rdi = v12263;

    // 0x14240811b: mov rcx, rdi
    rcx = v12276;

    // 0x142408122: mov rsi, rdi
    rsi = v12276;

    // 0x142408136: mov r9, rax
    r9 = v12265;

    // 0x142408139: mov r10, rax
    r10 = v12265;

    // 0x14240813c: xor r9, r8
    r9 = v12305;

    // 0x142408143: mov rcx, r9
    rcx = v12318;

    // 0x14240814a: mov rax, r9
    rax = v12318;

    // 0x14240817c: mov rdi, r10
    rdi = v12309;

    // 0x14240817f: xor rdi, rsi
    rdi = v12385;

    // 0x142408186: mov rcx, rdi
    rcx = v12396;

    // 0x14240818d: mov r8, rdi
    r8 = v12396;

    // 0x1424081b8: mov r8, r10
    r8 = v12309;

    // 0x1424081bb: xor r8, rdi
    r8 = v12452;

    // 0x1424081c2: mov rcx, r8
    rcx = v12463;

    // 0x1424081c9: mov r9, r8
    r9 = v12463;

    // 0x1424081d3: or rsi, rdx
    rsi = v12378;

    // 0x1424081ed: or rax, rsi
    rax = v12492;

    // 0x14240820f: mov rdi, rcx
    rdi = v12552;

    // 0x142408212: mov r10, rcx
    r10 = v12552;

    // 0x142408215: xor rdi, rsi
    rdi = v12554;

    // 0x14240821c: mov rcx, rdi
    rcx = v12567;

    // 0x142408223: mov rdx, rdi
    rdx = v12567;

    // 0x14240823a: mov r9, r10
    r9 = v12558;

    // 0x14240823d: xor r9, r8
    r9 = v12603;

    // 0x142408244: mov rcx, r9
    rcx = v12614;

    // 0x14240824b: mov rdi, r9
    rdi = v12614;

    // 0x14240826d: mov r8, r10
    r8 = v12558;

    // 0x142408277: xor r8, rsi
    r8 = v12665;

    // 0x14240827e: mov rcx, r8
    rcx = v12687;

    // 0x142408285: mov r9, r8
    r9 = v12687;

    // 0x14240828c: shr r9, cl
    r9 = v12702;

    // 0x1424082b3: or rsi, rcx
    rsi = v12718;

    // 0x1424082c0: mov r8, r10
    r8 = v12558;

    // 0x1424082c3: xor r8, rdi
    r8 = v12759;

    // 0x1424082ca: mov rcx, r8
    rcx = v12770;

    // 0x1424082d1: mov r9, r8
    r9 = v12770;

    // 0x1424082f6: or rcx, rsi
    rcx = v12752;

    // 0x142408304: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5465;

    // 0x142408321: mov rdi, rcx
    rdi = v12884;

    // 0x142408324: mov r10, rcx
    r10 = v12884;

    // 0x142408327: xor rdi, rsi
    rdi = v12886;

    // 0x14240832e: mov rcx, rdi
    rcx = v12899;

    // 0x142408335: mov rdx, rdi
    rdx = v12899;

    // 0x14240834c: mov r9, r10
    r9 = v12890;

    // 0x14240834f: xor r9, r8
    r9 = v12935;

    // 0x142408356: mov rcx, r9
    rcx = v12946;

    // 0x14240835d: mov rdi, r9
    rdi = v12946;

    // 0x14240837f: mov r8, r10
    r8 = v12890;

    // 0x142408389: xor r8, rsi
    r8 = v12997;

    // 0x142408390: mov rcx, r8
    rcx = v13019;

    // 0x142408397: mov r9, r8
    r9 = v13019;

    // 0x1424083c5: or rsi, rcx
    rsi = v13050;

    // 0x1424083d2: mov r8, r10
    r8 = v12890;

    // 0x1424083d5: xor r8, rdi
    r8 = v13091;

    // 0x1424083dc: mov rcx, r8
    rcx = v13102;

    // 0x1424083e3: mov r9, r8
    r9 = v13102;

    // 0x142408406: or rcx, rsi
    rcx = v13084;

    // 0x142408431: mov r8, rcx
    r8 = v13200;

    // 0x142408434: mov r9, rcx
    r9 = v13200;

    // 0x142408437: xor r8, rdi
    r8 = v13202;

    // 0x14240843e: mov rcx, r8
    rcx = v13215;

    // 0x142408445: mov rsi, r8
    rsi = v13215;

    // 0x142408465: mov r8, r9
    r8 = v13206;

    // 0x142408468: xor r8, rdi
    r8 = v13270;

    // 0x14240846f: mov rcx, r8
    rcx = v13281;

    // 0x142408476: mov rdx, r8
    rdx = v13281;

    // 0x142408494: mov r8, r9
    r8 = v13206;

    // 0x142408497: mov r10, r9
    r10 = v13206;

    // 0x1424084a1: xor r8, rdi
    r8 = v13328;

    // 0x1424084a8: mov rcx, r8
    rcx = v13352;

    // 0x1424084af: mov r9, r8
    r9 = v13352;

    // 0x1424084dd: or rsi, rcx
    rsi = v13383;

    // 0x1424084ea: mov r8, r10
    r8 = v13332;

    // 0x1424084ed: xor r8, rdi
    r8 = v13424;

    // 0x1424084f4: mov rcx, r8
    rcx = v13435;

    // 0x1424084fb: mov r9, r8
    r9 = v13435;

    // 0x14240851e: or rcx, rsi
    rcx = v13417;

    // 0x14240853f: mov rax, qword ptr [rbp - 0xf0]
    rax = v9485;

    // 0x142408559: mov r8, rax
    r8 = v13557;

    // 0x14240855c: xor r8, rdi
    r8 = v13559;

    // 0x142408563: mov rcx, r8
    rcx = v13570;

    // 0x14240856a: mov rdx, r8
    rdx = v13570;

    // 0x14240857e: mov r10, rax
    r10 = v13557;

    // 0x142408581: xor r10, r9
    r10 = v13599;

    // 0x142408588: mov rcx, r10
    rcx = v13610;

    // 0x14240858f: mov r11, r10
    r11 = v13610;

    // 0x1424085c1: mov r9, rax
    r9 = v13557;

    // 0x1424085c4: xor r9, r8
    r9 = v13677;

    // 0x1424085cb: mov rcx, r9
    rcx = v13688;

    // 0x1424085d2: mov r10, r9
    r10 = v13688;

    // 0x1424085f3: or r8, rdi
    r8 = v13670;

    // 0x142408600: xor rax, rdi
    rax = v13751;

    // 0x142408607: mov rcx, rax
    rcx = v13760;

    // 0x14240860e: mov r9, rax
    r9 = v13760;

    // 0x14240862f: or rax, r8
    rax = v13744;

    // 0x142408635: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9317;

    // 0x14240864c: mov r9, rdx
    r9 = v13842;

    // 0x14240864f: xor r9, r8
    r9 = v13844;

    // 0x142408656: mov rcx, r9
    rcx = v13855;

    // 0x14240865d: mov rdi, r9
    rdi = v13855;

    // 0x142408674: mov r11, rdx
    r11 = v13842;

    // 0x142408677: xor r11, r10
    r11 = v13891;

    // 0x14240867e: mov rcx, r11
    rcx = v13902;

    // 0x142408685: mov r9, r11
    r9 = v13902;

    // 0x1424086a7: mov r10, rdx
    r10 = v13842;

    // 0x1424086aa: xor r10, r8
    r10 = v13953;

    // 0x1424086b1: mov rcx, r10
    rcx = v13964;

    // 0x1424086b8: mov r11, r10
    r11 = v13964;

    // 0x1424086e6: or r8, rcx
    r8 = v13995;

    // 0x1424086f3: xor rdx, r9
    rdx = v14036;

    // 0x1424086fa: mov rcx, rdx
    rcx = v14045;

    // 0x142408701: mov r10, rdx
    r10 = v14045;

    // 0x142408708: shr r10, cl
    r10 = v14060;

    // 0x142408726: or rcx, r8
    rcx = v14029;

    // 0x142408736: mov rax, qword ptr [rbp - 0x120]
    rax = v5726;

    // 0x142408753: mov rdx, rax
    rdx = v14159;

    // 0x142408756: xor rdx, r8
    rdx = v14161;

    // 0x14240875d: mov rcx, rdx
    rcx = v14172;

    // 0x142408764: mov rdi, rdx
    rdi = v14172;

    // 0x14240877b: mov r10, rax
    r10 = v14159;

    // 0x14240877e: xor r10, r9
    r10 = v14208;

    // 0x142408785: mov rcx, r10
    rcx = v14219;

    // 0x14240878c: mov rdx, r10
    rdx = v14219;

    // 0x1424087ae: mov r9, rax
    r9 = v14159;

    // 0x1424087b1: xor r9, r8
    r9 = v14270;

    // 0x1424087b8: mov rcx, r9
    rcx = v14281;

    // 0x1424087bf: mov r10, r9
    r10 = v14281;

    // 0x1424087ed: or rdi, rcx
    rdi = v14312;

    // 0x1424087fa: xor rax, r8
    rax = v14353;

    // 0x142408801: mov rcx, rax
    rcx = v14362;

    // 0x142408808: mov r9, rax
    r9 = v14362;

    // 0x14240882b: or rax, rdi
    rax = v14346;

    // 0x14240883e: mov r11, qword ptr [rbp - 0x2b8]
    r11 = v6906;

    // 0x142408845: mov rdi, r11
    rdi = v14443;

    // 0x142408848: xor rdi, rax
    rdi = v14441;

    // 0x14240884f: mov rcx, rdi
    rcx = v14454;

    // 0x142408856: mov rdx, rdi
    rdx = v14454;

    // 0x142408877: mov r8, r11
    r8 = v14443;

    // 0x14240887a: xor r8, rdi
    r8 = v14509;

    // 0x142408881: mov rcx, r8
    rcx = v14520;

    // 0x142408888: mov rax, r8
    rax = v14520;

    // 0x1424088a6: mov r9, r11
    r9 = v14443;

    // 0x1424088a9: xor r9, r8
    r9 = v14567;

    // 0x1424088b0: mov rcx, r9
    rcx = v14578;

    // 0x1424088b7: mov rdi, r9
    rdi = v14578;

    // 0x1424088e2: mov r9, r11
    r9 = v14443;

    // 0x1424088e5: xor r9, rdx
    r9 = v14634;

    // 0x1424088ec: mov rcx, r9
    rcx = v14645;

    // 0x1424088f3: mov r8, r9
    r8 = v14645;

    // 0x14240890a: or rcx, r10
    rcx = v14609;

    // 0x142408926: or rax, rcx
    rax = v14683;

    // 0x142408935: mov rax, qword ptr [rbp - 0x178]
    rax = v5997;

    // 0x142408952: mov r9, rax
    r9 = v14772;

    // 0x142408955: xor r9, r8
    r9 = v14774;

    // 0x14240895c: mov rcx, r9
    rcx = v14785;

    // 0x142408963: mov rdi, r9
    rdi = v14785;

    // 0x142408977: mov r11, rax
    r11 = v14772;

    // 0x14240897a: xor r11, r10
    r11 = v14814;

    // 0x142408981: mov rcx, r11
    rcx = v14825;

    // 0x142408988: mov rdx, r11
    rdx = v14825;

    // 0x1424089ba: mov r9, rax
    r9 = v14772;

    // 0x1424089bd: xor r9, rdi
    r9 = v14892;

    // 0x1424089c4: mov rcx, r9
    rcx = v14903;

    // 0x1424089cb: mov r10, r9
    r10 = v14903;

    // 0x1424089ec: or rdi, r8
    rdi = v14885;

    // 0x1424089f9: xor rax, r8
    rax = v14966;

    // 0x142408a00: mov rcx, rax
    rcx = v14975;

    // 0x142408a07: mov r9, rax
    r9 = v14975;

    // 0x142408a28: or rax, rdi
    rax = v14959;

    // 0x142408a42: mov rax, qword ptr [rbp - 0x2a8]
    rax = v9129;

    // 0x142408a5f: mov rdx, rax
    rdx = v15088;

    // 0x142408a62: xor rdx, r8
    rdx = v15090;

    // 0x142408a69: mov rcx, rdx
    rcx = v15101;

    // 0x142408a70: mov rdi, rdx
    rdi = v15101;

    // 0x142408a87: mov r10, rax
    r10 = v15088;

    // 0x142408a8a: xor r10, r9
    r10 = v15137;

    // 0x142408a91: mov rcx, r10
    rcx = v15148;

    // 0x142408a98: mov rdx, r10
    rdx = v15148;

    // 0x142408aba: mov r9, rax
    r9 = v15088;

    // 0x142408abd: xor r9, r8
    r9 = v15199;

    // 0x142408ac4: mov rcx, r9
    rcx = v15210;

    // 0x142408acb: mov r10, r9
    r10 = v15210;

    // 0x142408af9: or rdi, rcx
    rdi = v15241;

    // 0x142408b06: xor rax, r8
    rax = v15282;

    // 0x142408b0d: mov rcx, rax
    rcx = v15291;

    // 0x142408b14: mov r9, rax
    r9 = v15291;

    // 0x142408b35: or rax, rdi
    rax = v15275;

    // 0x142408b56: and r13, rcx
    r13 = v15380;

    // 0x142408b72: mov rdx, rax
    rdx = v15413;

    // 0x142408b75: xor rdx, r8
    rdx = v15415;

    // 0x142408b7c: mov rcx, rdx
    rcx = v15426;

    // 0x142408b83: mov rdi, rdx
    rdi = v15426;

    // 0x142408b9a: mov r10, rax
    r10 = v15413;

    // 0x142408b9d: xor r10, r9
    r10 = v15462;

    // 0x142408ba4: mov rcx, r10
    rcx = v15473;

    // 0x142408bab: mov rdx, r10
    rdx = v15473;

    // 0x142408bcd: mov r9, rax
    r9 = v15413;

    // 0x142408bd0: xor r9, r8
    r9 = v15524;

    // 0x142408bd7: mov rcx, r9
    rcx = v15535;

    // 0x142408bde: mov r10, r9
    r10 = v15535;

    // 0x142408c0c: or rdi, rcx
    rdi = v15566;

    // 0x142408c19: xor rax, r8
    rax = v15607;

    // 0x142408c20: mov rcx, rax
    rcx = v15616;

    // 0x142408c27: mov r9, rax
    r9 = v15616;

    // 0x142408c48: or rax, rdi
    rax = v15600;

    // 0x142408c66: and r13, rcx
    r13 = v15705;

    // 0x142408c6c: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6263;

    // 0x142408c89: mov rdx, rax
    rdx = v15738;

    // 0x142408c8c: xor rdx, r8
    rdx = v15740;

    // 0x142408c93: mov rcx, rdx
    rcx = v15751;

    // 0x142408c9a: mov rdi, rdx
    rdi = v15751;

    // 0x142408cb1: mov r10, rax
    r10 = v15738;

    // 0x142408cb4: xor r10, r9
    r10 = v15787;

    // 0x142408cbb: mov rcx, r10
    rcx = v15798;

    // 0x142408cc2: mov rdx, r10
    rdx = v15798;

    // 0x142408ce4: mov r9, rax
    r9 = v15738;

    // 0x142408ce7: xor r9, r8
    r9 = v15849;

    // 0x142408cee: mov rcx, r9
    rcx = v15860;

    // 0x142408cf5: mov r10, r9
    r10 = v15860;

    // 0x142408d23: or rdi, rcx
    rdi = v15891;

    // 0x142408d30: xor rax, r8
    rax = v15932;

    // 0x142408d37: mov rcx, rax
    rcx = v15941;

    // 0x142408d3e: mov r9, rax
    r9 = v15941;

    // 0x142408d5f: or rax, rdi
    rax = v15925;

    // 0x142408d81: and r13, rcx
    r13 = v16034;

    // 0x142408d95: mov rdx, r12
    rdx = v16050;

    // 0x142408db7: mov rdi, rsi
    rdi = v16097;

    // 0x142408dba: xor rdi, r9
    rdi = v16099;

    // 0x142408dc1: mov rcx, rdi
    rcx = v16110;

    // 0x142408dc8: mov r8, rdi
    r8 = v16110;

    // 0x142408ddf: mov r11, rsi
    r11 = v16097;

    // 0x142408de2: xor r11, r10
    r11 = v16146;

    // 0x142408de9: mov rcx, r11
    rcx = v16157;

    // 0x142408df0: mov rdi, r11
    rdi = v16157;

    // 0x142408e12: mov r10, rsi
    r10 = v16097;

    // 0x142408e15: xor r10, r9
    r10 = v16208;

    // 0x142408e1c: mov rcx, r10
    rcx = v16219;

    // 0x142408e23: mov r11, r10
    r11 = v16219;

    // 0x142408e51: or r8, rcx
    r8 = v16250;

    // 0x142408e5e: xor rsi, r9
    rsi = v16291;

    // 0x142408e65: mov rcx, rsi
    rcx = v16300;

    // 0x142408e6c: mov r10, rsi
    r10 = v16300;

    // 0x142408e97: and r13, rsi
    r13 = v16356;

    // 0x142408ea1: or rcx, r8
    rcx = v16284;

    // 0x142408ebd: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v7692;

    // 0x142408edb: mov r11, r8
    r11 = v16443;

    // 0x142408ede: xor r11, r10
    r11 = v16445;

    // 0x142408ee5: mov rcx, r11
    rcx = v16456;

    // 0x142408eec: mov r9, r11
    r9 = v16456;

    // 0x142408f00: mov r14, r8
    r14 = v16443;

    // 0x142408f03: xor r14, rbx
    r14 = v16485;

    // 0x142408f0a: mov rcx, r14
    rcx = v16496;

    // 0x142408f11: mov r15, r14
    r15 = v16496;

    // 0x142408f43: mov rbx, r8
    rbx = v16443;

    // 0x142408f46: xor rbx, r10
    rbx = v16563;

    // 0x142408f4d: mov rcx, rbx
    rcx = v16574;

    // 0x142408f54: mov r14, rbx
    r14 = v16574;

    // 0x142408f75: or r10, r11
    r10 = v16556;

    // 0x142408f82: xor r8, r11
    r8 = v16637;

    // 0x142408f89: mov rcx, r8
    rcx = v16646;

    // 0x142408f90: mov rbx, r8
    rbx = v16646;

    // 0x142408fbd: or rcx, r10
    rcx = v16630;

    // 0x142408fe9: mov r11, r8
    r11 = v16773;

    // 0x142408fec: xor r11, r10
    r11 = v16775;

    // 0x142408ff3: mov rcx, r11
    rcx = v16786;

    // 0x142408ffa: mov r9, r11
    r9 = v16786;

    // 0x142409017: mov r11, r8
    r11 = v16773;

    // 0x14240901a: xor r11, r10
    r11 = v16834;

    // 0x142409021: mov rcx, r11
    rcx = v16845;

    // 0x142409028: mov rbx, r11
    rbx = v16845;

    // 0x142409053: mov rbx, r8
    rbx = v16773;

    // 0x142409056: xor rbx, r11
    rbx = v16901;

    // 0x14240905d: mov rcx, rbx
    rcx = v16912;

    // 0x142409064: mov r14, rbx
    r14 = v16912;

    // 0x14240908f: xor r8, rbx
    r8 = v16968;

    // 0x142409096: mov rcx, r8
    rcx = v16977;

    // 0x14240909d: mov r14, r8
    r14 = v16977;

    // 0x1424090a7: or r11, r10
    r11 = v16894;

    // 0x1424090c1: or rcx, r11
    rcx = v17006;

    // 0x1424090da: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v7986;

    // 0x1424090f8: mov r11, r8
    r11 = v17097;

    // 0x1424090fb: xor r11, r10
    r11 = v17099;

    // 0x142409102: mov rcx, r11
    rcx = v17110;

    // 0x142409109: mov r9, r11
    r9 = v17110;

    // 0x14240911d: mov r14, r8
    r14 = v17097;

    // 0x142409120: xor r14, rbx
    r14 = v17139;

    // 0x142409127: mov rcx, r14
    rcx = v17150;

    // 0x14240912e: mov r15, r14
    r15 = v17150;

    // 0x142409160: mov rbx, r8
    rbx = v17097;

    // 0x142409163: xor rbx, r10
    rbx = v17217;

    // 0x14240916a: mov rcx, rbx
    rcx = v17228;

    // 0x142409171: mov r14, rbx
    r14 = v17228;

    // 0x142409192: or r10, r11
    r10 = v17210;

    // 0x14240919f: xor r8, r11
    r8 = v17291;

    // 0x1424091a6: mov rcx, r8
    rcx = v17300;

    // 0x1424091ad: mov rbx, r8
    rbx = v17300;

    // 0x1424091ce: or rcx, r10
    rcx = v17284;

    // 0x1424091ed: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v8934;

    // 0x14240920b: mov r11, r8
    r11 = v17415;

    // 0x14240920e: xor r11, r10
    r11 = v17417;

    // 0x142409215: mov rcx, r11
    rcx = v17428;

    // 0x14240921c: mov r9, r11
    r9 = v17428;

    // 0x142409233: mov r14, r8
    r14 = v17415;

    // 0x142409236: xor r14, rbx
    r14 = v17464;

    // 0x14240923d: mov rcx, r14
    rcx = v17475;

    // 0x142409244: mov r11, r14
    r11 = v17475;

    // 0x142409266: mov rbx, r8
    rbx = v17415;

    // 0x142409269: xor rbx, r10
    rbx = v17526;

    // 0x142409270: mov rcx, rbx
    rcx = v17537;

    // 0x142409277: mov r14, rbx
    r14 = v17537;

    // 0x1424092a5: or r10, rcx
    r10 = v17568;

    // 0x1424092b2: xor r8, r11
    r8 = v17609;

    // 0x1424092b9: mov rcx, r8
    rcx = v17618;

    // 0x1424092c0: mov rbx, r8
    rbx = v17618;

    // 0x1424092e8: or rcx, r10
    rcx = v17602;

    // 0x1424092f8: and r8, rdi
    r8 = v17705;

    // 0x14240930a: mov r9, rax
    r9 = v17703;

    // 0x142409325: mov rbx, rdi
    rbx = v17751;

    // 0x142409328: xor rbx, r10
    rbx = v17753;

    // 0x14240932f: mov rcx, rbx
    rcx = v17764;

    // 0x142409336: mov r11, rbx
    r11 = v17764;

    // 0x142409354: mov rbx, rdi
    rbx = v17751;

    // 0x142409357: xor rbx, r10
    rbx = v17812;

    // 0x14240935e: mov rcx, rbx
    rcx = v17823;

    // 0x142409365: mov r9, rbx
    r9 = v17823;

    // 0x14240936c: shr r9, cl
    r9 = v17838;

    // 0x142409390: mov rbx, rdi
    rbx = v17751;

    // 0x142409393: xor rbx, r11
    rbx = v17879;

    // 0x14240939a: mov rcx, rbx
    rcx = v17890;

    // 0x1424093a1: mov r14, rbx
    r14 = v17890;

    // 0x1424093cc: xor rdi, rbx
    rdi = v17946;

    // 0x1424093d3: mov rcx, rdi
    rcx = v17955;

    // 0x1424093da: mov r14, rdi
    r14 = v17955;

    // 0x1424093e4: or r11, r10
    r11 = v17872;

    // 0x142409407: or rcx, r11
    rcx = v17984;

    // 0x14240941c: and r9, r8
    r9 = v18048;

    // 0x14240941f: mov rcx, rax
    rcx = v18046;

    // 0x142409430: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v7836;

    // 0x14240944d: mov r11, rdi
    r11 = v18102;

    // 0x142409450: xor r11, r10
    r11 = v18104;

    // 0x142409457: mov rcx, r11
    rcx = v18115;

    // 0x14240945e: mov r8, r11
    r8 = v18115;

    // 0x142409475: mov r14, rdi
    r14 = v18102;

    // 0x142409478: xor r14, rbx
    r14 = v18151;

    // 0x14240947f: mov rcx, r14
    rcx = v18162;

    // 0x142409486: mov r11, r14
    r11 = v18162;

    // 0x1424094a8: mov rbx, rdi
    rbx = v18102;

    // 0x1424094ab: xor rbx, r10
    rbx = v18213;

    // 0x1424094b2: mov rcx, rbx
    rcx = v18224;

    // 0x1424094b9: mov r14, rbx
    r14 = v18224;

    // 0x1424094e7: or r10, rcx
    r10 = v18255;

    // 0x1424094f4: xor rdi, r11
    rdi = v18296;

    // 0x1424094fb: mov rcx, rdi
    rcx = v18305;

    // 0x142409502: mov rbx, rdi
    rbx = v18305;

    // 0x14240952e: or rcx, r10
    rcx = v18289;

    // 0x14240953e: and rdi, r9
    rdi = v18396;

    // 0x142409541: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7501;

    // 0x142409551: mov r10, rax
    r10 = v18394;

    // 0x14240956d: mov rbx, r8
    rbx = v18442;

    // 0x142409570: xor rbx, r11
    rbx = v18444;

    // 0x142409577: mov rcx, rbx
    rcx = v18455;

    // 0x14240957e: mov r9, rbx
    r9 = v18455;

    // 0x14240959c: mov r11, r8
    r11 = v18442;

    // 0x14240959f: xor r11, r10
    r11 = v18503;

    // 0x1424095a6: mov rcx, r11
    rcx = v18514;

    // 0x1424095ad: mov rbx, r11
    rbx = v18514;

    // 0x1424095d8: mov rbx, r8
    rbx = v18442;

    // 0x1424095db: xor rbx, r11
    rbx = v18570;

    // 0x1424095e2: mov rcx, rbx
    rcx = v18581;

    // 0x1424095e9: mov r14, rbx
    r14 = v18581;

    // 0x142409614: xor r8, r11
    r8 = v18637;

    // 0x14240961b: mov rcx, r8
    rcx = v18646;

    // 0x142409622: mov r14, r8
    r14 = v18646;

    // 0x14240962c: or rbx, r10
    rbx = v18563;

    // 0x14240964f: or rcx, rbx
    rcx = v18675;

    // 0x142409666: and r8, rdi
    r8 = v18739;

    // 0x142409669: mov rcx, r9
    rcx = v18737;

    // 0x142409676: mov r11, r9
    r11 = v18737;

    // 0x142409689: mov r10, r8
    r10 = v18757;

    // 0x14240968c: and r10, rsi
    r10 = v16356;

    // 0x142409698: and r12, rsi
    r12 = v16072;

    // 0x1424096ac: mov rbx, rcx
    rbx = v18851;

    // 0x1424096af: mov rdx, rcx
    rdx = v18851;

    // 0x1424096b9: and rbx, rsi
    rbx = v16356;

    // 0x1424096c3: and rax, rsi
    rax = v16356;

    // 0x142409713: mov rax, rcx
    rax = v18870;

    // 0x142409723: mov r10, qword ptr [rbp - 0x150]
    r10 = v12225;

    // 0x14240972a: add rax, r10
    rax = v18992;

    // 0x14240972d: mov r11, qword ptr [rbp - 0x148]
    r11 = v12244;

    // 0x142409734: adc rdi, r11
    rdi = v19009;

    // 0x142409737: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12150;

    // 0x142409743: mov r8, qword ptr [rbp - 0x158]
    r8 = v12053;

    // 0x14240974a: add r8, rax
    r8 = v19043;

    // 0x14240974d: mov r9, qword ptr [rbp - 0x2c0]
    r9 = v12074;

    // 0x142409757: mov r15d, dword ptr [rbp - 0x38]
    r15 = t286;

    // 0x14240975b: and r15d, dword ptr [rbp - 0x80]
    r15 = t287;

    // 0x14240975f: mov edx, dword ptr [rbp - 0x264]
    rdx = t288;

    // 0x142409765: mov r14, qword ptr [rbp - 0x50]
    r14 = v2864;

    // 0x142409783: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10010;

    // 0x14240978c: mov r12, qword ptr [rbp - 0xc8]
    r12 = v11978;

    // 0x142409793: mov ebx, r15d
    rbx = t287;

    // 0x14240979f: add rcx, r10
    rcx = v18870;

    // 0x1424097a2: adc rsi, r11
    rsi = v18975;

    // 0x1424097a5: sub rcx, rax
    rcx = v19164;

    // 0x1424097a8: sbb rsi, rdi
    rsi = v19172;

    // 0x1424097b3: add r8, rcx
    r8 = v19200;

    // 0x1424097d1: mov r11, qword ptr [rbp - 0x160]
    r11 = v12178;

    // 0x1424097d8: sub r11, rax
    r11 = v19245;

    // 0x1424097db: mov rax, qword ptr [rbp - 0x168]
    rax = v12206;

    // 0x1424097e2: sbb rax, rdi
    rax = v19255;

    // 0x1424097e5: sub r11, rcx
    r11 = v19247;

    // 0x1424097e8: sbb rax, rsi
    rax = v19257;

    // 0x1424097eb: mov rcx, rax
    rcx = v19273;

    // 0x1424097ee: mov r10, rax
    r10 = v19273;

    // 0x1424097f1: mov rax, r14
    rax = v19238;

    // 0x1424097fc: mov rsi, r11
    rsi = v19265;

    // 0x1424097ff: mov r14, r11
    r14 = v19265;

    // 0x142409806: add r8, rsi
    r8 = v19306;

    // 0x142409813: mov rbx, rax
    rbx = v19335;

    // 0x142409816: mov rax, qword ptr [rbp - 0x280]
    rax = v3506;

    // 0x142409838: add rdx, r11
    rdx = v19348;

    // 0x14240983b: mov r11, qword ptr [rbp - 0x90]
    r11 = v3519;

    // 0x142409846: add r11, rdx
    r11 = v19359;

    // 0x142409849: add rax, r14
    rax = v19304;

    // 0x14240984f: sub rax, rsi
    rax = v19381;

    // 0x142409852: sbb r11, rcx
    r11 = v19389;

    // 0x142409861: add rax, r8
    rax = v19310;

    // 0x14240987c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10710;

    // 0x142409883: mov rsi, r11
    rsi = v19472;

    // 0x142409894: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2901;

    // 0x14240989b: mov r8, r9
    r8 = v19482;

    // 0x14240989e: xor r8, rax
    r8 = t289;

    // 0x1424098a1: imul r8, rax
    r8 = t290;

    // 0x1424098a5: mov rcx, r8
    rcx = v19493;

    // 0x1424098a8: shr rcx, 0x3c
    rcx = t291;

    // 0x1424098ac: mov rdi, r8
    rdi = v19493;

    // 0x1424098af: shr rdi, 0x20
    rdi = t292;

    // 0x1424098b3: shr rdi, cl
    rdi = t293;

    // 0x1424098b6: mov r10, qword ptr [rbp - 0x30]
    r10 = v2794;

    // 0x1424098ba: add rsi, r10
    rsi = v19522;

    // 0x1424098c7: imul r10, rcx
    r10 = t294;

    // 0x1424098cb: xor rdi, r8
    rdi = t295;

    // 0x1424098ce: imul rdi, rax
    rdi = t296;

    // 0x1424098dc: xor r9, r8
    r9 = t297;

    // 0x1424098df: imul r9, r8
    r9 = t298;

    // 0x1424098e3: mov rcx, r9
    rcx = v19558;

    // 0x1424098e6: shr rcx, 0x3c
    rcx = t299;

    // 0x1424098ea: mov rax, r9
    rax = v19558;

    // 0x1424098ed: shr rax, 0x20
    rax = t300;

    // 0x1424098f1: shr rax, cl
    rax = t301;

    // 0x1424098f4: xor rax, r9
    rax = t302;

    // 0x1424098f7: imul rax, r8
    rax = t303;

    // 0x1424098fb: xor rax, rdi
    rax = t304;

    // 0x14240990c: add r10, rcx
    r10 = v19534;

    // 0x142409919: xor rdi, rax
    rdi = t305;

    // 0x142409926: add r8, r10
    r8 = t306;

    // 0x142409929: add r8, rdi
    r8 = t307;

    // 0x14240992c: mov r9, r8
    r9 = v19638;

    // 0x14240992f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10729;

    // 0x142409937: sub rcx, r9
    rcx = v19607;

    // 0x14240993a: add rcx, rdx
    rcx = v19470;

    // 0x14240993d: add rsi, r9
    rsi = v19524;

    // 0x142409940: mov r11, qword ptr [rbp - 0xf8]
    r11 = v11040;

    // 0x142409947: or r11, qword ptr [rbp - 0x100]
    r11 = v11208;

    // 0x142409956: add r9, r11
    r9 = v19698;

    // 0x142409959: sub r8, r9
    r8 = v19638;

    // 0x14240995c: sub r10, r9
    r10 = v19611;

    // 0x14240995f: mov r9, qword ptr [rbp - 0x48]
    r9 = v11555;

    // 0x142409963: mov rdx, r9
    rdx = v19726;

    // 0x14240996a: sub rcx, rdx
    rcx = v19662;

    // 0x14240996d: sub rcx, r11
    rcx = v19734;

    // 0x142409970: add r11, rsi
    r11 = v19670;

    // 0x142409973: mov rsi, r10
    rsi = v19718;

    // 0x142409976: sub rsi, rdx
    rsi = v19758;

    // 0x142409979: sub r8, rdx
    r8 = v19710;

    // 0x14240997c: add r11, rdx
    r11 = v19750;

    // 0x14240997f: mov r10, qword ptr [rbp - 0x88]
    r10 = v11664;

    // 0x14240998a: sub rcx, rsi
    rcx = v19742;

    // 0x14240998d: sub r8, rsi
    r8 = v19768;

    // 0x142409990: add r11, rsi
    r11 = v19776;

    // 0x142409993: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11786;

    // 0x14240999b: sub r8, rcx
    r8 = v19798;

    // 0x14240999e: add r11, rcx
    r11 = v19806;

    // 0x1424099a1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11923;

    // 0x1424099ac: add r11, r8
    r11 = v19828;

    // 0x1424099af: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v11002;

    // 0x1424099d3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4422;

    // 0x1424099da: or sil, dl
    rsi = t308;

    // 0x1424099dd: movzx edx, sil
    rdx = t309;

    // 0x1424099e3: mov r15, rdi
    r15 = v19648;

    // 0x142409a06: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3532;

    // 0x142409a1c: add rdx, rsi
    rdx = v19951;

    // 0x142409a30: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2807;

    // 0x142409a37: imul rdx, rsi
    rdx = t310;

    // 0x142409a3f: add rdx, rsi
    rdx = v19993;

    // 0x142409a53: xor rdx, rax
    rdx = t311;

    // 0x142409a56: mov rsi, qword ptr [rbp - 0x308]
    rsi = v3558;

    // 0x142409a5d: sub rdx, rsi
    rdx = v20024;

    // 0x142409a6a: add r8, rdx
    r8 = t312;

    // 0x142409a6d: mov rax, qword ptr [rbp - 0x138]
    rax = v2820;

    // 0x142409a78: mov rdi, qword ptr [rbp - 0x300]
    rdi = v3666;

    // 0x142409a86: sub rdi, rsi
    rdi = v20070;

    // 0x142409a8c: add rdi, rax
    rdi = v20085;

    // 0x142409a93: sub rdi, rcx
    rdi = v20087;

    // 0x142409a9a: sub r8, rcx
    r8 = v20043;

    // 0x142409aa1: sub r8, rdi
    r8 = v20111;

    // 0x142409aa4: mov rcx, rsi
    rcx = v20031;

    // 0x142409aa7: add rcx, rax
    rcx = v20119;

    // 0x142409ab1: add rcx, rax
    rcx = v20147;

    // 0x142409ab4: sub r8, rax
    r8 = v20121;

    // 0x142409abb: add r8, rcx
    r8 = v20151;

    // 0x142409ac5: mov rbx, qword ptr [rbp - 0x1e8]
    rbx = v9356;

    // 0x142409ad5: mov rax, qword ptr [rbp - 0xf0]
    rax = v9485;

    // 0x142409af9: mov rsi, rbx
    rsi = v20234;

    // 0x142409afc: xor rsi, rdx
    rsi = v20241;

    // 0x142409b03: mov rcx, rsi
    rcx = v20252;

    // 0x142409b0a: mov rax, rsi
    rax = v20252;

    // 0x142409b1e: mov r9, rbx
    r9 = v20234;

    // 0x142409b21: xor r9, r8
    r9 = v20281;

    // 0x142409b28: mov rcx, r9
    rcx = v20292;

    // 0x142409b2f: mov r10, r9
    r10 = v20292;

    // 0x142409b61: mov r8, rbx
    r8 = v20234;

    // 0x142409b64: xor r8, rdx
    r8 = v20359;

    // 0x142409b6b: mov rcx, r8
    rcx = v20370;

    // 0x142409b72: mov r9, r8
    r9 = v20370;

    // 0x142409b93: or rdx, rsi
    rdx = v20352;

    // 0x142409ba0: xor rbx, rsi
    rbx = v20433;

    // 0x142409ba7: mov rcx, rbx
    rcx = v20442;

    // 0x142409bae: mov r8, rbx
    r8 = v20442;

    // 0x142409bcf: mov r10, r15
    r10 = v19906;

    // 0x142409bd2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3571;

    // 0x142409bf9: add r10, rcx
    r10 = v20500;

    // 0x142409bfc: mov r9, r14
    r9 = v20508;

    // 0x142409bff: sub r9, rcx
    r9 = v20526;

    // 0x142409c02: or rax, rdx
    rax = v20426;

    // 0x142409c09: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v9184;

    // 0x142409c1b: mov rax, qword ptr [rbp - 0x78]
    rax = v9317;

    // 0x142409c40: mov rax, r8
    rax = v20591;

    // 0x142409c43: xor rax, r15
    rax = v20598;

    // 0x142409c4a: mov rcx, rax
    rcx = v20609;

    // 0x142409c51: mov rdx, rax
    rdx = v20609;

    // 0x142409c68: mov rbx, r8
    rbx = v20591;

    // 0x142409c6b: xor rbx, rsi
    rbx = v20645;

    // 0x142409c72: mov rcx, rbx
    rcx = v20656;

    // 0x142409c79: mov rax, rbx
    rax = v20656;

    // 0x142409c9b: mov rbx, r8
    rbx = v20591;

    // 0x142409c9e: xor rbx, rsi
    rbx = v20707;

    // 0x142409ca5: mov rcx, rbx
    rcx = v20718;

    // 0x142409cac: mov r15, rbx
    r15 = v20718;

    // 0x142409cda: or rdx, rcx
    rdx = v20749;

    // 0x142409ce7: xor r8, rsi
    r8 = v20790;

    // 0x142409cee: mov rcx, r8
    rcx = v20799;

    // 0x142409cf5: mov rbx, r8
    rbx = v20799;

    // 0x142409d16: or rax, rdx
    rax = v20783;

    // 0x142409d1d: mov r8, qword ptr [rbp - 0x2f8]
    r8 = v5535;

    // 0x142409d2f: mov rax, qword ptr [rbp - 0x120]
    rax = v5726;

    // 0x142409d52: mov rsi, r8
    rsi = v20906;

    // 0x142409d55: xor rsi, rax
    rsi = v20913;

    // 0x142409d5c: mov rcx, rsi
    rcx = v20924;

    // 0x142409d63: mov rdx, rsi
    rdx = v20924;

    // 0x142409d74: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v10153;

    // 0x142409d7b: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v10389;

    // 0x142409d97: mov rbx, r8
    rbx = v20906;

    // 0x142409d9a: xor rbx, rsi
    rbx = v20981;

    // 0x142409da1: mov rcx, rbx
    rcx = v20992;

    // 0x142409da8: mov rax, rbx
    rax = v20992;

    // 0x142409dc6: mov rbx, r8
    rbx = v20906;

    // 0x142409dc9: xor rbx, rdi
    rbx = v21039;

    // 0x142409dd0: mov rcx, rbx
    rcx = v21050;

    // 0x142409dd7: mov r12, rbx
    r12 = v21050;

    // 0x142409e02: xor r8, rdx
    r8 = v21106;

    // 0x142409e09: mov rcx, r8
    rcx = v21115;

    // 0x142409e10: mov rdi, r8
    rdi = v21115;

    // 0x142409e27: or rcx, rsi
    rcx = v21081;

    // 0x142409e48: or rax, rcx
    rax = v21153;

    // 0x142409e84: mov rax, rdx
    rax = v21254;

    // 0x142409e87: xor rax, r8
    rax = v21263;

    // 0x142409e8e: mov rcx, rax
    rcx = v21274;

    // 0x142409e95: mov rsi, rax
    rsi = v21274;

    // 0x142409eac: mov r12, rdx
    r12 = v21254;

    // 0x142409eaf: xor r12, rdi
    r12 = v21310;

    // 0x142409eb6: mov rcx, r12
    rcx = v21321;

    // 0x142409ebd: mov rax, r12
    rax = v21321;

    // 0x142409edf: mov r8, rdx
    r8 = v21254;

    // 0x142409ee2: xor r8, rdi
    r8 = v21372;

    // 0x142409ee9: mov rcx, r8
    rcx = v21383;

    // 0x142409ef0: mov r12, r8
    r12 = v21383;

    // 0x142409f1e: or rax, rcx
    rax = v21414;

    // 0x142409f2b: xor rdx, rdi
    rdx = v21455;

    // 0x142409f32: mov rcx, rdx
    rcx = v21464;

    // 0x142409f39: mov r8, rdx
    r8 = v21464;

    // 0x142409f60: or rcx, rax
    rcx = v21448;

    // 0x142409f6d: mov rax, qword ptr [rbp - 0xa8]
    rax = v11945;

    // 0x142409f74: lea rcx, [rcx + rax - 0xdab46]
    rcx = t313;

    // 0x142409f80: mov rax, qword ptr [rbp - 0x140]
    rax = v2673;

    // 0x142409f8a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19432;

    // 0x142409f92: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19451;

    // 0x142409fa1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v19972;

    // 0x142409faf: mov rcx, qword ptr [rbp - 0x118]
    rcx = v20003;

    // 0x142409feb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v16394;

    // 0x14240a016: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v17703;

    // 0x14240a022: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v18046;

    // 0x14240a02e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v18394;

    // 0x14240a03a: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v18737;

    // 0x14240a059: add rax, r9
    rax = v21853;

    // 0x14240a05c: add r9, rcx
    r9 = v21844;

    // 0x14240a064: add r10, rax
    r10 = v21873;

    // 0x14240a067: sub r9, rax
    r9 = v21865;

    // 0x14240a06a: sub r14, rax
    r14 = v20508;

    // 0x14240a06d: mov rax, qword ptr [rbp - 0x88]
    rax = v11664;

    // 0x14240a074: or rax, qword ptr [rbp - 0x48]
    rax = v11555;

    // 0x14240a083: add r10, r9
    r10 = v21921;

    // 0x14240a086: sub r14, r9
    r14 = v21893;

    // 0x14240a089: mov rax, qword ptr [rbp - 0x98]
    rax = v3571;

    // 0x14240a09e: add rax, r14
    rax = v21933;

    // 0x14240a0a6: add r10, r14
    r10 = v21957;

    // 0x14240a0a9: sub rax, r14
    rax = v21949;

    // 0x14240a0b4: add rax, r10
    rax = v21961;

    // 0x14240a0be: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11978;

    // 0x14240a0c5: mov r9, rdi
    r9 = v22000;

    // 0x14240a0c8: mov r15, qword ptr [rbp - 0x310]
    r15 = v3584;

    // 0x14240a0dd: mov rsi, r9
    rsi = v22006;

    // 0x14240a0ee: mov rax, r9
    rax = v22006;

    // 0x14240a0f4: mov rcx, rax
    rcx = v22022;

    // 0x14240a0f7: add rdx, rsi
    rdx = v22014;

    // 0x14240a0fa: mov rsi, rdi
    rsi = v22000;

    // 0x14240a0fd: mov r12, qword ptr [rbp - 0x238]
    r12 = v3597;

    // 0x14240a108: mov r11, rsi
    r11 = v22041;

    // 0x14240a10f: add r11, rdx
    r11 = v22029;

    // 0x14240a112: add rcx, r15
    rcx = v22004;

    // 0x14240a122: mov r13, qword ptr [rbp - 0x110]
    r13 = v5298;

    // 0x14240a129: mov rax, r13
    rax = v22077;

    // 0x14240a12f: mov r14, rax
    r14 = v22081;

    // 0x14240a132: mov rbx, rdx
    rbx = v22082;

    // 0x14240a143: add rbx, rax
    rbx = v22092;

    // 0x14240a15e: mov rax, r9
    rax = v22006;

    // 0x14240a164: mov r9, rax
    r9 = v22114;

    // 0x14240a167: add rdx, rdi
    rdx = v22106;

    // 0x14240a16e: add rsi, rdx
    rsi = v22121;

    // 0x14240a171: sub rax, r15
    rax = v22114;

    // 0x14240a174: mov rdx, rsi
    rdx = v22133;

    // 0x14240a177: sbb rdx, r12
    rdx = v22149;

    // 0x14240a17a: add rax, r14
    rax = v22086;

    // 0x14240a180: mov r10, qword ptr [rbp - 0x28]
    r10 = v12150;

    // 0x14240a18c: add rcx, rax
    rcx = v22181;

    // 0x14240a192: sub r9, rax
    r9 = v22119;

    // 0x14240a195: sbb rsi, rdx
    rsi = v22133;

    // 0x14240a198: mov rax, r9
    rax = v22201;

    // 0x14240a19b: sub rax, r15
    rax = v22217;

    // 0x14240a19e: mov rdx, rsi
    rdx = v22209;

    // 0x14240a1a1: sbb rdx, r12
    rdx = v22227;

    // 0x14240a1a4: add rax, r13
    rax = v22077;

    // 0x14240a1ab: mov r10, qword ptr [rbp - 0x18]
    r10 = v19146;

    // 0x14240a1b7: add rcx, rax
    rcx = v22259;

    // 0x14240a1bd: mov r10, qword ptr [rbp - 0x130]
    r10 = v20171;

    // 0x14240a1c4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v2673;

    // 0x14240a1d2: sub r9, rax
    r9 = v22201;

    // 0x14240a1d5: sbb rsi, rdx
    rsi = v22209;

    // 0x14240a1d8: mov rax, qword ptr [rbp - 0x98]
    rax = v21981;

    // 0x14240a1e6: mov r10, rsi
    r10 = v22302;

    // 0x14240a1e9: mov rax, qword ptr [rbp - 0x50]
    rax = v19238;

    // 0x14240a1f1: mov rbx, r9
    rbx = v22294;

    // 0x14240a1f8: add rcx, rbx
    rcx = v22333;

    // 0x14240a202: mov rax, r15
    rax = v22004;

    // 0x14240a212: mov rdi, rax
    rdi = v22361;

    // 0x14240a215: add rdx, r8
    rdx = v22353;

    // 0x14240a218: mov rax, r12
    rax = v22039;

    // 0x14240a21f: add rax, rdx
    rax = v22368;

    // 0x14240a222: add rdi, r9
    rdi = v22294;

    // 0x14240a228: sub rdi, rbx
    rdi = v22390;

    // 0x14240a22b: sbb rax, r10
    rax = v22398;

    // 0x14240a22e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v19342;

    // 0x14240a23a: add rdi, rcx
    rdi = v22337;

    // 0x14240a251: mov rax, qword ptr [rbp - 0x318]
    rax = v3099;

    // 0x14240a258: imul rcx, rax
    rcx = t314;

    // 0x14240a264: add rcx, rax
    rcx = v22461;

    // 0x14240a26e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11978;

    // 0x14240a275: mov r9, rsi
    r9 = v22490;

    // 0x14240a278: mov r15, qword ptr [rbp - 0x288]
    r15 = v3610;

    // 0x14240a28d: mov rax, rsi
    rax = v22496;

    // 0x14240a293: mov r8, rax
    r8 = v22504;

    // 0x14240a2a0: mov rax, rsi
    rax = v22496;

    // 0x14240a2a7: add rdx, rax
    rdx = v22515;

    // 0x14240a2aa: mov rax, qword ptr [rbp - 0x290]
    rax = v3623;

    // 0x14240a2b5: mov rbx, r9
    rbx = v22529;

    // 0x14240a2bc: add rbx, rdx
    rbx = v22519;

    // 0x14240a2bf: add r8, r15
    r8 = v22494;

    // 0x14240a2c5: mov r11, rax
    r11 = v22527;

    // 0x14240a2d2: mov rax, rsi
    rax = v22496;

    // 0x14240a2d8: mov r14, rax
    r14 = v22569;

    // 0x14240a2e9: add rdx, rax
    rdx = v22578;

    // 0x14240a2f0: add r9, rdx
    r9 = v22582;

    // 0x14240a2f3: mov r10, r14
    r10 = v22574;

    // 0x14240a2f6: sub r10, r15
    r10 = v22602;

    // 0x14240a2f9: mov r15, r9
    r15 = v22594;

    // 0x14240a2fc: sbb r15, r11
    r15 = v22612;

    // 0x14240a339: mov rax, qword ptr [rbp - 0x1d8]
    rax = v18018;

    // 0x14240a351: and r11, rax
    r11 = v22722;

    // 0x14240a354: mov rax, qword ptr [rbp - 0x1d0]
    rax = v18361;

    // 0x14240a36c: and r11, rax
    r11 = v22747;

    // 0x14240a36f: mov rax, qword ptr [rbp - 0xc0]
    rax = v18709;

    // 0x14240a387: and r11, rax
    r11 = v22772;

    // 0x14240a38a: mov rax, qword ptr [rbp - 0xb8]
    rax = v18780;

    // 0x14240a3a2: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v16043;

    // 0x14240a3b7: mov rax, r13
    rax = v22799;

    // 0x14240a3c7: add rax, r10
    rax = v22809;

    // 0x14240a3ca: adc rcx, r15
    rcx = v22826;

    // 0x14240a3cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12150;

    // 0x14240a3d9: add r8, rax
    r8 = v22856;

    // 0x14240a3df: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x14240a3ee: add r10, r13
    r10 = v22799;

    // 0x14240a3f1: adc r11, r15
    r11 = v22790;

    // 0x14240a3f4: sub r10, rax
    r10 = v22889;

    // 0x14240a3f7: sbb r11, rcx
    r11 = v22897;

    // 0x14240a3fa: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19146;

    // 0x14240a3fe: imul r11, rdx
    r11 = 0x0;

    // 0x14240a406: add r8, r10
    r8 = v22927;

    // 0x14240a40c: sub r14, rax
    r14 = v22574;

    // 0x14240a40f: sbb r9, rcx
    r9 = v22594;

    // 0x14240a412: sub r14, r10
    r14 = v22947;

    // 0x14240a415: sbb r9, r11
    r9 = v22955;

    // 0x14240a418: mov rcx, r9
    rcx = v22971;

    // 0x14240a41b: mov rax, qword ptr [rbp - 0x50]
    rax = v19238;

    // 0x14240a427: add r8, rax
    r8 = v22987;

    // 0x14240a42a: mov rsi, rax
    rsi = v22987;

    // 0x14240a430: mov rax, qword ptr [rbp - 0x288]
    rax = v3610;

    // 0x14240a452: add rdx, rdi
    rdx = v23013;

    // 0x14240a455: mov rdi, qword ptr [rbp - 0x290]
    rdi = v3623;

    // 0x14240a460: add rdi, rdx
    rdi = v23024;

    // 0x14240a463: add rax, r14
    rax = v22963;

    // 0x14240a469: mov r9, qword ptr [rbp - 0x238]
    r9 = v22440;

    // 0x14240a478: sub rax, rsi
    rax = v23046;

    // 0x14240a47b: sbb rdi, rcx
    rdi = v23054;

    // 0x14240a47e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v22471;

    // 0x14240a48d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19342;

    // 0x14240a499: add rax, r8
    rax = v22991;

    // 0x14240a4b9: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2820;

    // 0x14240a4c0: xor rcx, rdx
    rcx = 0xebfc05e72eea3137;

    // 0x14240a4d0: mov rsi, qword ptr [rbp - 0x240]
    rsi = v3493;

    // 0x14240a4e7: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v10710;

    // 0x14240a4ee: imul rdx, rbx
    rdx = 0x0;

    // 0x14240a4f5: sub rax, rdx
    rax = v23198;

    // 0x14240a4f8: movabs r9, 0x1580b31334d904e9
    r9 = 0x1580b31334d904e9;

    // 0x14240a506: mov r13, qword ptr [rbp - 0x40]
    r13 = v10729;

    // 0x14240a50a: imul r10, r13
    r10 = 0x0;

    // 0x14240a50e: sub rsi, rdx
    rsi = v23174;

    // 0x14240a511: sub rsi, r10
    rsi = v23224;

    // 0x14240a514: mov r8, qword ptr [rbp - 0x220]
    r8 = v11109;

    // 0x14240a51b: add r8, rsi
    r8 = 0xcf08621e492ee3e7;

    // 0x14240a52b: imul rdi, qword ptr [rbp - 0xf8]
    rdi = 0x0;

    // 0x1403c0c86: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1403c0c8b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403c0c95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401922b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401922c9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x89;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x3c;
    *(uint8_t*)0x7fff001fefdc = 0xf6;
    *(uint8_t*)0x7fff001fefdb = 0x25;
    *(uint8_t*)0x7fff001fefda = 0x58;
    *(uint8_t*)0x7fff001fefd9 = 0x93;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14240655f: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142406574: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t403;
    *(uint8_t*)0x7fff001fee02 = t404;
    *(uint8_t*)0x7fff001fee01 = t405;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x142406580: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t406;
    *(uint8_t*)0x7fff001fed06 = t407;
    *(uint8_t*)0x7fff001fed05 = t408;
    *(uint8_t*)0x7fff001fed04 = t409;
    *(uint8_t*)0x7fff001fed03 = t410;
    *(uint8_t*)0x7fff001fed02 = t411;
    *(uint8_t*)0x7fff001fed01 = t412;
    *(uint64_t*)0x7fff001fed00 = v2807;

    // 0x14240658f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x89;
    *(uint8_t*)0x7fff001fecfe = 0x18;
    *(uint8_t*)0x7fff001fecfd = 0x3c;
    *(uint8_t*)0x7fff001fecfc = 0xf6;
    *(uint8_t*)0x7fff001fecfb = 0x25;
    *(uint8_t*)0x7fff001fecfa = 0x58;
    *(uint8_t*)0x7fff001fecf9 = 0x93;
    *(uint64_t*)0x7fff001fecf8 = v2820;

    // 0x1424065a0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd445f90b8569c185;

    // 0x1424065a3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1424065b3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd445f90b8569c186;

    // 0x1424065bd: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2864;

    // 0x1424065e3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t413;
    *(uint8_t*)0x7fff001fed66 = t414;
    *(uint8_t*)0x7fff001fed65 = t415;
    *(uint8_t*)0x7fff001fed64 = t416;
    *(uint8_t*)0x7fff001fed63 = t417;
    *(uint8_t*)0x7fff001fed62 = t418;
    *(uint8_t*)0x7fff001fed61 = t419;
    *(uint64_t*)0x7fff001fed60 = v2901;

    // 0x1424065f7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t420;
    *(uint8_t*)0x7fff001fee1e = t421;
    *(uint8_t*)0x7fff001fee1d = t422;
    *(uint8_t*)0x7fff001fee1c = t423;
    *(uint8_t*)0x7fff001fee1b = t424;
    *(uint8_t*)0x7fff001fee1a = t425;
    *(uint8_t*)0x7fff001fee19 = t426;
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x142406604: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t427;

    // 0x14240660d: and r9d, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x142406613: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t429;
    *(uint8_t*)0x7fff001fee16 = t430;
    *(uint8_t*)0x7fff001fee15 = t431;
    *(uint8_t*)0x7fff001fee14 = t432;
    *(uint8_t*)0x7fff001fee13 = t433;
    *(uint8_t*)0x7fff001fee12 = t434;
    *(uint8_t*)0x7fff001fee11 = t435;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14240661b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t436;
    *(uint8_t*)0x7fff001fedee = t437;
    *(uint8_t*)0x7fff001feded = t438;
    *(uint8_t*)0x7fff001fedec = t439;
    *(uint8_t*)0x7fff001fedeb = t440;
    *(uint8_t*)0x7fff001fedea = t441;
    *(uint8_t*)0x7fff001fede9 = t442;
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x142406621: cmp r9d, eax
    *(bytes<0>*)<sym> = t443;

    // 0x142406627: add edx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14240663d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t445;
    *(uint8_t*)0x7fff001fedf6 = t446;
    *(uint8_t*)0x7fff001fedf5 = t447;
    *(uint8_t*)0x7fff001fedf4 = t448;
    *(uint8_t*)0x7fff001fedf3 = t449;
    *(uint8_t*)0x7fff001fedf2 = t450;
    *(uint8_t*)0x7fff001fedf1 = t451;
    *(uint64_t*)0x7fff001fedf0 = v3039;

    // 0x142406643: test edx, 0xffffff
    *(bytes<0>*)<sym> = t452;

    // 0x14240664c: and eax, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x14240664e: add eax, esi
    *(bytes<0>*)<sym> = t454;

    // 0x14240665c: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t455;
    *(uint8_t*)0x7fff001feb1e = t456;
    *(uint8_t*)0x7fff001feb1d = t457;
    *(uint8_t*)0x7fff001feb1c = t458;
    *(uint8_t*)0x7fff001feb1b = t459;
    *(uint8_t*)0x7fff001feb1a = t460;
    *(uint8_t*)0x7fff001feb19 = t461;
    *(uint64_t*)0x7fff001feb18 = v3099;

    // 0x142406663: imul ecx, ecx, 0xa4303271
    *(bytes<0>*)<sym> = t462;

    // 0x1424066de: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t463;
    *(uint8_t*)0x7fff001fed16 = t464;
    *(uint8_t*)0x7fff001fed15 = t465;
    *(uint8_t*)0x7fff001fed14 = t466;
    *(uint8_t*)0x7fff001fed13 = t467;
    *(uint8_t*)0x7fff001fed12 = t468;
    *(uint8_t*)0x7fff001fed11 = t469;
    *(uint64_t*)0x7fff001fed10 = v3239;

    // 0x142406700: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = t470;

    // 0x142406713: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t471;
    *(uint8_t*)0x7fff001fedae = t472;
    *(uint8_t*)0x7fff001fedad = t473;
    *(uint8_t*)0x7fff001fedac = t474;
    *(uint8_t*)0x7fff001fedab = t475;
    *(uint8_t*)0x7fff001fedaa = t476;
    *(uint8_t*)0x7fff001feda9 = t477;
    *(uint64_t*)0x7fff001feda8 = v3121;

    // 0x14240673c: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t478;
    *(uint8_t*)0x7fff001fed6e = t479;
    *(uint8_t*)0x7fff001fed6d = t480;
    *(uint8_t*)0x7fff001fed6c = t481;
    *(uint8_t*)0x7fff001fed6b = t482;
    *(uint8_t*)0x7fff001fed6a = t483;
    *(uint8_t*)0x7fff001fed69 = t484;
    *(uint64_t*)0x7fff001fed68 = v3273;

    // 0x142406758: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = t485;

    // 0x14240679c: cmp rsi, rax
    *(bytes<0>*)<sym> = t486;

    // 0x1424067a3: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x82;
    *(uint8_t*)0x7fff001febf6 = 0xbd;
    *(uint8_t*)0x7fff001febf5 = 0x2a;
    *(uint8_t*)0x7fff001febf4 = 0x14;
    *(uint8_t*)0x7fff001febf3 = 0x9f;
    *(uint8_t*)0x7fff001febf2 = 0x1b;
    *(uint8_t*)0x7fff001febf1 = 0x9f;
    *(uint64_t*)0x7fff001febf0 = v3493;

    // 0x1424067af: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3506;

    // 0x1424067bb: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3519;

    // 0x1424067ca: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3532;

    // 0x1424067d9: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x1;
    *(uint8_t*)0x7fff001feb13 = 0x40;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x3d;
    *(uint64_t*)0x7fff001feb10 = v3545;

    // 0x1424067e8: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v3558;

    // 0x1424067f7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3571;

    // 0x142406806: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3584;

    // 0x142406815: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v3597;

    // 0x142406824: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3610;

    // 0x142406833: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3623;

    // 0x142406841: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = t487;

    // 0x14240687b: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3636;

    // 0x14240688c: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x142406896: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3666;

    // 0x1424068aa: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424068b3: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424068e5: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424068f0: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142406901: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240690d: test r11d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424069a7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4159;

    // 0x1424069b0: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint32_t*)0x7fff001febbc = 0x1;

    // 0x1424069c3: mov qword ptr [rbp - 0x208], r11
    *(uint64_t*)0x7fff001fec28 = v4090;

    // 0x1424069ef: mov qword ptr [rbp - 0x218], r8
    *(uint64_t*)0x7fff001fec18 = v4139;

    // 0x142406a05: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4279;

    // 0x142406a12: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x1;
    *(uint32_t*)0x7fff001febb8 = 0x1;

    // 0x142406a56: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142406a61: mov dword ptr [rbp - 0x270], eax
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x1;
    *(uint32_t*)0x7fff001febc0 = 0x1;

    // 0x142406a70: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4402;

    // 0x142406a77: movzx eax, r14b
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x142406a7b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t490;
    *(uint8_t*)0x7fff001fed1e = t491;
    *(uint8_t*)0x7fff001fed1d = t492;
    *(uint8_t*)0x7fff001fed1c = t493;
    *(uint8_t*)0x7fff001fed1b = t494;
    *(uint8_t*)0x7fff001fed1a = t495;
    *(uint8_t*)0x7fff001fed19 = t496;
    *(uint64_t*)0x7fff001fed18 = v4422;

    // 0x142406b0c: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t497;

    // 0x142406b21: and r15d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x142406b26: cmp r15d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x142406b30: add esi, edx
    *(bytes<0>*)<sym> = t500;

    // 0x142406b3e: test esi, 0xffffff
    *(bytes<0>*)<sym> = t501;

    // 0x142406b47: and eax, edx
    *(bytes<0>*)<sym> = t502;

    // 0x142406b49: add eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t503;

    // 0x142406c12: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4851;

    // 0x142406c91: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t504;
    *(uint8_t*)0x7fff001fed2e = t505;
    *(uint8_t*)0x7fff001fed2d = t506;
    *(uint8_t*)0x7fff001fed2c = t507;
    *(uint8_t*)0x7fff001fed2b = t508;
    *(uint8_t*)0x7fff001fed2a = t509;
    *(uint8_t*)0x7fff001fed29 = t510;
    *(uint64_t*)0x7fff001fed28 = v4939;

    // 0x142406cb7: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v5040;

    // 0x142406cc7: mov dword ptr [rbp - 0x188], edi
    *(uint32_t*)0x7fff001feca8 = t511;

    // 0x142406d03: cmp r14, rax
    *(bytes<0>*)<sym> = t512;

    // 0x142406d0e: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = t513;

    // 0x142406d14: mov eax, edi
    *(bytes<0>*)<sym> = t511;

    // 0x142406d16: and eax, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x142406d1f: and ecx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x142406d21: mov dword ptr [rbp - 0x220], ecx
    *(uint8_t*)0x7fff001fec13 = t516;
    *(uint8_t*)0x7fff001fec12 = t517;
    *(uint8_t*)0x7fff001fec11 = t518;
    *(uint32_t*)0x7fff001fec10 = v5172;

    // 0x142406d2a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t519;
    *(uint8_t*)0x7fff001fedf6 = t520;
    *(uint8_t*)0x7fff001fedf5 = t521;
    *(uint8_t*)0x7fff001fedf4 = t522;
    *(uint8_t*)0x7fff001fedf3 = t523;
    *(uint8_t*)0x7fff001fedf2 = t524;
    *(uint8_t*)0x7fff001fedf1 = t525;
    *(uint64_t*)0x7fff001fedf0 = v5163;

    // 0x142406d4a: mov eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t487;

    // 0x142406d4d: and eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t526;

    // 0x142406d50: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = t527;
    *(uint8_t*)0x7fff001fec02 = t528;
    *(uint8_t*)0x7fff001fec01 = t529;
    *(uint32_t*)0x7fff001fec00 = v5220;

    // 0x142406d56: and eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t530;

    // 0x142406d59: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v5236;

    // 0x142406d5d: and eax, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x142406d66: and esi, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x142406d68: or esi, eax
    *(bytes<0>*)<sym> = t540;

    // 0x142406d6a: mov dword ptr [rbp - 0x1f0], esi
    *(uint8_t*)0x7fff001fec43 = t541;
    *(uint8_t*)0x7fff001fec42 = t542;
    *(uint8_t*)0x7fff001fec41 = t543;
    *(uint32_t*)0x7fff001fec40 = v5272;

    // 0x142406d86: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5298;

    // 0x142406d97: mov dword ptr [rbp - 0x1e8], esi
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x142406dc5: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v5407;

    // 0x142406dcc: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142406dd1: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142406ddc: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v5465;

    // 0x142406e1c: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v5535;

    // 0x142406e8b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142406e91: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142406e9c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5726;

    // 0x142406eed: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5821;

    // 0x142406efb: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v5848;

    // 0x142406f0d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5883;

    // 0x142406f1f: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5912;

    // 0x142406f31: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5939;

    // 0x142406f38: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142406f3e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142406f49: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5997;

    // 0x142406f6b: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5505;

    // 0x142406f9c: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6101;

    // 0x142406faa: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6121;

    // 0x142406fd5: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v6185;

    // 0x142406fe0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6203;

    // 0x142406fe7: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142406fed: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142406ffb: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v6263;

    // 0x14240707d: cmp rax, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x142407090: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = t545;
    *(uint8_t*)0x7fff001fec36 = t546;
    *(uint8_t*)0x7fff001fec35 = t547;
    *(uint8_t*)0x7fff001fec34 = t548;
    *(uint8_t*)0x7fff001fec33 = t549;
    *(uint8_t*)0x7fff001fec32 = t550;
    *(uint8_t*)0x7fff001fec31 = t551;
    *(uint64_t*)0x7fff001fec30 = v6292;

    // 0x1424070b9: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t552;
    *(uint8_t*)0x7fff001fec0e = t553;
    *(uint8_t*)0x7fff001fec0d = t554;
    *(uint8_t*)0x7fff001fec0c = t555;
    *(uint8_t*)0x7fff001fec0b = t556;
    *(uint8_t*)0x7fff001fec0a = t557;
    *(uint8_t*)0x7fff001fec09 = t558;
    *(uint64_t*)0x7fff001fec08 = v6397;

    // 0x1424070ca: cmp r15, rax
    *(bytes<0>*)<sym> = t559;

    // 0x1424070d5: and eax, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1424070da: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = t561;
    *(uint8_t*)0x7fff001febca = t562;
    *(uint8_t*)0x7fff001febc9 = t563;
    *(uint8_t*)0x7fff001febc8 = t564;
    *(uint32_t*)0x7fff001febc8 = v6521;

    // 0x142407119: cmp rdi, rax
    *(bytes<0>*)<sym> = t565;

    // 0x142407124: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = t566;
    *(uint32_t*)0x7fff001febcc = t567;

    // 0x14240712a: and r8d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x14240712d: mov dword ptr [rbp - 0xe0], r8d
    *(uint8_t*)0x7fff001fed53 = t569;
    *(uint8_t*)0x7fff001fed52 = t570;
    *(uint8_t*)0x7fff001fed51 = t571;
    *(uint32_t*)0x7fff001fed50 = v6617;

    // 0x142407150: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142407159: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5514;

    // 0x142407166: mov dword ptr [rbp - 0x26c], ecx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x142407177: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v6733;

    // 0x14240719a: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424071a0: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1424071a8: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6819;

    // 0x1424071dd: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6906;

    // 0x1424071f8: mov dword ptr [rbp - 0x1d8], ecx
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1424071fe: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407203: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14240720f: mov dword ptr [rbp - 0x1d0], eax
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x142407249: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240724f: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14240729f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6632;

    // 0x1424072d6: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424072db: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14240731e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7443;

    // 0x142407325: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240732b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14240733c: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7501;

    // 0x14240739c: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7634;

    // 0x1424073a3: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424073a9: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1424073b4: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7692;

    // 0x1424073f5: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7778;

    // 0x1424073fc: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407402: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142407410: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v7836;

    // 0x142407459: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7928;

    // 0x142407460: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407466: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142407477: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v7986;

    // 0x1424074fa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407505: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x14240750f: and r12d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x142407544: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407549: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142407579: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8346;

    // 0x142407592: mov dword ptr [rbp - 0x248], esi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x142407598: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240759e: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1424075aa: mov dword ptr [rbp - 0x244], ecx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1424075f3: mov dword ptr [rbp - 0x250], esi
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1424075f9: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424075ff: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142407612: mov dword ptr [rbp - 0x24c], ecx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x14240764c: mov dword ptr [rbp - 0x258], edx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x142407652: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407658: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14240766d: mov dword ptr [rbp - 0x254], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x1424076a4: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v8863;

    // 0x1424076ab: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424076b8: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1424076d4: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8934;

    // 0x142407733: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v9062;

    // 0x14240773a: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407740: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142407759: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9129;

    // 0x142407780: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9184;

    // 0x1424077a7: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1424077aa: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424077af: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1424077c8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9317;

    // 0x1424077e1: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9356;

    // 0x142407802: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142407805: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240780d: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142407826: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9485;

    // 0x14240789b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424078cd: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v8131;

    // 0x1424078e3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424078ec: mov dword ptr [rbp - 0x260], esi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x1;
    *(uint32_t*)0x7fff001febd0 = 0x1;

    // 0x14240792d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142407937: mov dword ptr [rbp - 0x25c], esi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint32_t*)0x7fff001febd4 = 0x1;

    // 0x142407969: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v9610;

    // 0x142407980: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424079c2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424079c9: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1424079cf: and ebx, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x1424079d5: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v10010;

    // 0x1424079d9: and ebx, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x1424079dc: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = t575;
    *(uint8_t*)0x7fff001fee22 = t576;
    *(uint8_t*)0x7fff001fee21 = t577;
    *(uint32_t*)0x7fff001fee20 = v10028;

    // 0x1424079e1: and ecx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x1424079e3: or ecx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t579;

    // 0x1424079f0: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142407a57: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x21;
    *(uint8_t*)0x7fff001fec46 = 0x78;
    *(uint8_t*)0x7fff001fec45 = 0x8c;
    *(uint8_t*)0x7fff001fec44 = 0x39;
    *(uint8_t*)0x7fff001fec43 = 0x7d;
    *(uint8_t*)0x7fff001fec42 = 0xa3;
    *(uint8_t*)0x7fff001fec41 = 0xb1;
    *(uint64_t*)0x7fff001fec40 = v10153;

    // 0x142407b24: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10389;

    // 0x142407b6c: cmp r14, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x142407b77: and ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x142407c2c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t582;
    *(uint8_t*)0x7fff001fee16 = t583;
    *(uint8_t*)0x7fff001fee15 = t584;
    *(uint8_t*)0x7fff001fee14 = t585;
    *(uint8_t*)0x7fff001fee13 = t586;
    *(uint8_t*)0x7fff001fee12 = t587;
    *(uint8_t*)0x7fff001fee11 = t588;
    *(uint64_t*)0x7fff001fee10 = v10504;

    // 0x142407c3d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10710;

    // 0x142407c4f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10729;

    // 0x142407c56: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t589;
    *(uint8_t*)0x7fff001fed2e = t590;
    *(uint8_t*)0x7fff001fed2d = t591;
    *(uint8_t*)0x7fff001fed2c = t592;
    *(uint8_t*)0x7fff001fed2b = t593;
    *(uint8_t*)0x7fff001fed2a = t594;
    *(uint8_t*)0x7fff001fed29 = t595;
    *(uint64_t*)0x7fff001fed28 = v10747;

    // 0x142407c74: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v10786;

    // 0x142407c8e: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0xbd;
    *(uint8_t*)0x7fff001feb4e = 0x63;
    *(uint8_t*)0x7fff001feb4d = 0xd6;
    *(uint8_t*)0x7fff001feb4c = 0x30;
    *(uint8_t*)0x7fff001feb4b = 0x7f;
    *(uint8_t*)0x7fff001feb4a = 0x23;
    *(uint8_t*)0x7fff001feb49 = 0x7e;
    *(uint64_t*)0x7fff001feb48 = v10817;

    // 0x142407c9c: mov dword ptr [rbp - 0x150], r9d
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x142407ce8: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x41;
    *(uint8_t*)0x7fff001feb56 = 0x51;
    *(uint8_t*)0x7fff001feb55 = 0xc8;
    *(uint8_t*)0x7fff001feb54 = 0xeb;
    *(uint8_t*)0x7fff001feb53 = 0x8d;
    *(uint8_t*)0x7fff001feb52 = 0x5;
    *(uint8_t*)0x7fff001feb51 = 0x25;
    *(uint64_t*)0x7fff001feb50 = v10922;

    // 0x142407d2f: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0xeb;
    *(uint8_t*)0x7fff001feb5e = 0x20;
    *(uint8_t*)0x7fff001feb5d = 0x1d;
    *(uint8_t*)0x7fff001feb5c = 0xdb;
    *(uint8_t*)0x7fff001feb5b = 0x5;
    *(uint8_t*)0x7fff001feb5a = 0xa8;
    *(uint8_t*)0x7fff001feb59 = 0xb5;
    *(uint64_t*)0x7fff001feb58 = v11002;

    // 0x142407d40: mov dword ptr [rbp - 0x148], r9d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x142407d52: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11040;

    // 0x142407d85: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x38;
    *(uint8_t*)0x7fff001fec16 = 0x47;
    *(uint8_t*)0x7fff001fec15 = 0x3d;
    *(uint8_t*)0x7fff001fec14 = 0xf0;
    *(uint8_t*)0x7fff001fec13 = 0xd8;
    *(uint8_t*)0x7fff001fec12 = 0xfd;
    *(uint8_t*)0x7fff001fec11 = 0x75;
    *(uint64_t*)0x7fff001fec10 = v11109;

    // 0x142407ddf: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11208;

    // 0x142407dfe: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = t596;
    *(uint8_t*)0x7fff001fec26 = t597;
    *(uint8_t*)0x7fff001fec25 = t598;
    *(uint8_t*)0x7fff001fec24 = t599;
    *(uint8_t*)0x7fff001fec23 = t600;
    *(uint8_t*)0x7fff001fec22 = t601;
    *(uint8_t*)0x7fff001fec21 = t602;
    *(uint64_t*)0x7fff001fec20 = v11237;

    // 0x142407e26: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = t603;
    *(uint8_t*)0x7fff001fec06 = t604;
    *(uint8_t*)0x7fff001fec05 = t605;
    *(uint8_t*)0x7fff001fec04 = t606;
    *(uint8_t*)0x7fff001fec03 = t607;
    *(uint8_t*)0x7fff001fec02 = t608;
    *(uint8_t*)0x7fff001fec01 = t609;
    *(uint64_t*)0x7fff001fec00 = v11297;

    // 0x142407e7a: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = t610;
    *(uint8_t*)0x7fff001fec0e = t611;
    *(uint8_t*)0x7fff001fec0d = t612;
    *(uint8_t*)0x7fff001fec0c = t613;
    *(uint8_t*)0x7fff001fec0b = t614;
    *(uint8_t*)0x7fff001fec0a = t615;
    *(uint8_t*)0x7fff001fec09 = t616;
    *(uint64_t*)0x7fff001fec08 = v11401;

    // 0x142407ef5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11555;

    // 0x142407f4c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11664;

    // 0x142407f64: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x5f;
    *(uint8_t*)0x7fff001fec1e = 0x82;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xc6;
    *(uint8_t*)0x7fff001fec1b = 0x12;
    *(uint8_t*)0x7fff001fec1a = 0x2d;
    *(uint8_t*)0x7fff001fec19 = 0xb4;
    *(uint64_t*)0x7fff001fec18 = v11700;

    // 0x142407f6e: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0xab;
    *(uint8_t*)0x7fff001fec36 = 0x90;
    *(uint8_t*)0x7fff001fec35 = 0x8c;
    *(uint8_t*)0x7fff001fec34 = 0x23;
    *(uint8_t*)0x7fff001fec33 = 0x96;
    *(uint8_t*)0x7fff001fec32 = 0x7a;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v11693;

    // 0x142407fa9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11786;

    // 0x142407fb7: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x57;
    *(uint8_t*)0x7fff001fec2e = 0x21;
    *(uint8_t*)0x7fff001fec2d = 0x18;
    *(uint8_t*)0x7fff001fec2c = 0x47;
    *(uint8_t*)0x7fff001fec2b = 0x2c;
    *(uint8_t*)0x7fff001fec2a = 0xf5;
    *(uint8_t*)0x7fff001fec29 = 0x6c;
    *(uint64_t*)0x7fff001fec28 = v11812;

    // 0x142407ffa: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11923;

    // 0x142408008: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t617;
    *(uint8_t*)0x7fff001fed8e = t618;
    *(uint8_t*)0x7fff001fed8d = t619;
    *(uint8_t*)0x7fff001fed8c = t620;
    *(uint8_t*)0x7fff001fed8b = t621;
    *(uint8_t*)0x7fff001fed8a = t622;
    *(uint8_t*)0x7fff001fed89 = t623;
    *(uint64_t*)0x7fff001fed88 = v11945;

    // 0x14240800f: mov eax, dword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = t513;

    // 0x14240801b: movzx eax, al
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x142408027: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11978;

    // 0x142408078: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12053;

    // 0x142408085: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12074;

    // 0x1424080a1: mov edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t487;

    // 0x1424080a4: and edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t626;

    // 0x1424080a7: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint32_t*)0x7fff001fedf8 = v12121;

    // 0x1424080b2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12150;

    // 0x1424080d4: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12178;

    // 0x1424080e5: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12206;

    // 0x1424080ef: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12225;

    // 0x1424080f9: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12244;

    // 0x142408270: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12558;

    // 0x142408382: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12890;

    // 0x14240849a: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13206;

    // 0x142408a33: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x142408b40: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x142408c53: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x142408d6e: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x142408d8e: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0xff;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xff;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v16043;

    // 0x142408eb4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16394;

    // 0x142408fb5: mov dword ptr [rbp - 0x1a8], ebx
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint32_t*)0x7fff001fec88 = 0xffffffff;

    // 0x142408fc3: mov dword ptr [rbp - 0xd8], ebx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x1424090cc: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1424091e1: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x1424092e3: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint32_t*)0x7fff001fedd4 = 0xffffffff;

    // 0x14240930d: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17703;

    // 0x142409400: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v18018;

    // 0x142409422: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18046;

    // 0x142409525: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0xff;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xff;
    *(uint64_t*)0x7fff001fec60 = v18361;

    // 0x142409554: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18394;

    // 0x142409648: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v18709;

    // 0x142409679: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18737;

    // 0x142409682: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v18780;

    // 0x142409691: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14240969e: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1424096ca: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424096d7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240975b: and r15d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t630;

    // 0x14240975f: mov edx, dword ptr [rbp - 0x264]
    *(bytes<0>*)<sym> = t567;

    // 0x14240979b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19146;

    // 0x1424097f4: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19238;

    // 0x142409855: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19342;

    // 0x142409864: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19432;

    // 0x14240986b: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v19451;

    // 0x14240994e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19680;

    // 0x1424099dd: movzx edx, sil
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x142409a15: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19942;

    // 0x142409a1f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v19972;

    // 0x142409a42: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t633;
    *(uint8_t*)0x7fff001fed1e = t634;
    *(uint8_t*)0x7fff001fed1d = t635;
    *(uint8_t*)0x7fff001fed1c = t636;
    *(uint8_t*)0x7fff001fed1b = t637;
    *(uint8_t*)0x7fff001fed1a = t638;
    *(uint8_t*)0x7fff001fed19 = t639;
    *(uint64_t*)0x7fff001fed18 = v20003;

    // 0x142409abe: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20171;

    // 0x142409d82: mov qword ptr [rbx + rcx], rdi
    *(uint8_t*)0x7fff001feb97 = 0x21;
    *(uint8_t*)0x7fff001feb96 = 0x78;
    *(uint8_t*)0x7fff001feb95 = 0x8c;
    *(uint8_t*)0x7fff001feb94 = 0x39;
    *(uint8_t*)0x7fff001feb93 = 0x7d;
    *(uint8_t*)0x7fff001feb92 = 0xa3;
    *(uint8_t*)0x7fff001feb91 = 0xb1;
    *(uint64_t*)0x7fff001feb90 = v20955;

    // 0x142409f7c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = v21545;

    // 0x142409f87: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t640;
    *(uint8_t*)0x7fff001fee46 = t641;
    *(uint8_t*)0x7fff001fee45 = t642;
    *(uint8_t*)0x7fff001fee44 = t643;
    *(uint8_t*)0x7fff001fee43 = t644;
    *(uint8_t*)0x7fff001fee42 = t645;
    *(uint8_t*)0x7fff001fee41 = t646;
    *(uint64_t*)0x7fff001fee40 = v21545;

    // 0x142409f8e: mov qword ptr [rax + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21571;

    // 0x142409f99: mov qword ptr [rax + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v21584;

    // 0x142409f9d: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t647;
    *(uint8_t*)0x7fff001fee76 = t648;
    *(uint8_t*)0x7fff001fee75 = t649;
    *(uint8_t*)0x7fff001fee74 = t650;
    *(uint8_t*)0x7fff001fee73 = t651;
    *(uint8_t*)0x7fff001fee72 = t652;
    *(uint8_t*)0x7fff001fee71 = t653;
    *(uint64_t*)0x7fff001fee70 = v19842;

    // 0x142409fa8: mov qword ptr [rax + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v21608;

    // 0x142409fb6: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t654;
    *(uint8_t*)0x7fff001fef2e = t655;
    *(uint8_t*)0x7fff001fef2d = t656;
    *(uint8_t*)0x7fff001fef2c = t657;
    *(uint8_t*)0x7fff001fef2b = t658;
    *(uint8_t*)0x7fff001fef2a = t659;
    *(uint8_t*)0x7fff001fef29 = t660;
    *(uint64_t*)0x7fff001fef28 = v21621;

    // 0x14240a078: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21903;

    // 0x14240a0b7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v21981;

    // 0x14240a1cb: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v22279;

    // 0x14240a1df: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v22310;

    // 0x14240a240: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v22440;

    // 0x14240a267: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t661;
    *(uint8_t*)0x7fff001fed9e = t662;
    *(uint8_t*)0x7fff001fed9d = t663;
    *(uint8_t*)0x7fff001fed9c = t664;
    *(uint8_t*)0x7fff001fed9b = t665;
    *(uint8_t*)0x7fff001fed9a = t666;
    *(uint8_t*)0x7fff001fed99 = t667;
    *(uint64_t*)0x7fff001fed98 = v22471;

    // 0x14240a3e6: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v22432;

    // 0x14240a470: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v23062;

    // 0x14240a485: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
    *(uint64_t*)0x7fff001fefb0 = v23091;

    // 0x14240a49f: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v23114;

    // 0x14240a4a7: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v23122;
```
