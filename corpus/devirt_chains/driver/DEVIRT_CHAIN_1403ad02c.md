# Devirtualized pseudocode — chain driver_1403ad02c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad02c` |
| seed | `0xbed28b6b1e11d1e5` |
| insns_emulated | `4000` |
| expected_insns | `1784` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac14642704888d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1723 |
| raw mem_writes | 5947 |
| stmts after lifting | 3554 |
| constant-only writes before fold | 1968 |
| constant-only writes after fold  | 1968 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1276 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac14642704888f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3014)
    t2 = zext<?>(v3019)
    t3 = zext<?>(v3022)
    t4 = zext<?>(v3030)
    t5 = zext<?>(v3039)
    t6 = (v3048 >> 0x1e)
    t7 = (v3057 >> 0x1e)
    t8 = zext<?>(v3066)
    t9 = zext<?>(v3076)
   t10 = zext<?>(v3079)
   t11 = zext<?>(v3087)
   t12 = zext<?>(v3095)
   t13 = (v3103 >> 0x1f)
   t14 = (v3114 >> 0x1f)
   t15 = zext<?>(v3123)
   t16 = zext<?>(v3126)
   t17 = concat(0x0, (((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3160) & ~(v3164)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3168)
   t20 = zext<?>(v3179)
   t21 = zext<?>(v3187)
   t22 = zext<?>(v3196)
   t23 = zext<?>(v3205)
   t24 = (v3197 << 0x1f)
   t25 = (v3096 | v3213)
   t26 = (v3240 >> 0x3d)
   t27 = (v3251 >> 0x3d)
   t28 = zext<?>(v3260)
   t29 = (v3268 >> 0x3e)
   t30 = (v3227 >> 0x3e)
   t31 = concat(extract<63:8>(v3127), (((~(v3286) & ~(v3290)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3294)
   t33 = concat(extract<63:8>(v3295), ((v3308 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, ((((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, (((((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)) | (((~(v3286) & ~(v3290)) == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v3180), (((~(v3328) & ~(v3332)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3336)
   t38 = zext<?>(v3345)
   t39 = concat(extract<63:8>(v3346), ((v3359 == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, ((((~(v3160) & ~(v3164)) == 1) ? 0x1 : 0x0) & ((v3359 == 1) ? 0x1 : 0x0)))
   t41 = concat(0x0, (((((~(v3160) & ~(v3164)) == 1) ? 0x1 : 0x0) & ((v3359 == 1) ? 0x1 : 0x0)) | (((~(v3328) & ~(v3332)) == 1) ? 0x1 : 0x0)))
   t42 = concat(0x0, ((((((~(v3160) & ~(v3164)) == 1) ? 0x1 : 0x0) & ((v3359 == 1) ? 0x1 : 0x0)) | (((~(v3328) & ~(v3332)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3260)))
   t43 = concat(extract<63:8>(v3277), (extract<7:0>(v3277) + extract<7:0>(v3270)))
   t44 = concat(extract<63:8>(v3277), ((extract<7:0>(v3277) + extract<7:0>(v3270)) + (((((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)) | (((~(v3286) & ~(v3290)) == 1) ? 0x1 : 0x0))))
   t45 = concat(extract<63:8>(v3277), (((extract<7:0>(v3277) + extract<7:0>(v3270)) + (((((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)) | (((~(v3286) & ~(v3290)) == 1) ? 0x1 : 0x0))) - ((((((~(v3160) & ~(v3164)) == 1) ? 0x1 : 0x0) & ((v3359 == 1) ? 0x1 : 0x0)) | (((~(v3328) & ~(v3332)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3260))))
   t46 = (v3422 & v3220)
   t47 = zext<?>(v3445)
   t48 = (v3446 << 0x3e)
   t49 = (v3424 | v3448)
   t50 = (v2820 - v3455)
   t51 = (v3496 + v3455)
   t52 = (v4294 ^ v4292)
   t53 = (v4296 * v4292)
   t54 = (v4307 >> 0x3c)
   t55 = (v4316 >> 0x20)
   t56 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t57 = (v4325 ^ v4303)
   t58 = (v4351 * v4292)
   t59 = (v4364 ^ v4362)
   t60 = (v4366 * v4362)
   t61 = (v4377 >> 0x3c)
   t62 = (v4386 >> 0x20)
   t63 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
   t64 = (v4395 ^ v4373)
   t65 = (v4402 * v4362)
   t66 = (v4358 ^ v4409)
   t67 = (v4420 + v4413)
   t68 = (v4432 ^ v4430)
   t69 = (v4434 * v4430)
   t70 = (v4445 >> 0x3c)
   t71 = (v4454 >> 0x20)
   t72 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t73 = (v4463 ^ v4441)
   t74 = (v4470 * v4430)
   t75 = (v4477 ^ v4409)
   t76 = (v4490 ^ v4488)
   t77 = (v4492 * v4488)
   t78 = (v4503 >> 0x3c)
   t79 = (v4512 >> 0x20)
   t80 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t81 = (v4528 ^ v4481)
   t82 = (v4521 ^ v4499)
   t83 = (v4537 * v4488)
   t84 = (v4544 ^ v4409)
   t85 = (v4555 ^ v4548)
   t86 = (v4557 | v4530)
   t87 = concat(0x0, ((v4614 == 1) ? 0x1 : 0x0))
   t88 = (v3484 ^ v4618)
   t89 = (v4620 * v4618)
   t90 = (v4631 >> 0x3c)
   t91 = (v4640 >> 0x20)
   t92 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t93 = (v4649 ^ v4627)
   t94 = (v4656 * v4618)
   t95 = (v4663 ^ v4409)
   t96 = concat(0x0, ((v4682 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4688)
   t98 = (v4422 * v4696)
   t99 = (v4824 - v4811)
  t100 = (v4847 + v4811)
  t101 = (v5148 - v5140)
  t102 = (v5158 + v5150)
  t103 = (v5176 ^ v5172)
  t104 = (v5178 * v5172)
  t105 = (v5189 >> 0x3c)
  t106 = (v5198 >> 0x20)
  t107 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
  t108 = (v5207 ^ v5185)
  t109 = (v5222 * v5172)
  t110 = (v5235 ^ v5233)
  t111 = (v5237 * v5233)
  t112 = (v5248 >> 0x3c)
  t113 = (v5257 >> 0x20)
  t114 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t115 = (v5266 ^ v5244)
  t116 = (v5273 * v5233)
  t117 = (v5229 ^ v5280)
  t118 = (v5291 ^ v5284)
  t119 = (v5302 ^ v5300)
  t120 = (v5304 * v5300)
  t121 = (v5315 >> 0x3c)
  t122 = (v5324 >> 0x20)
  t123 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
  t124 = (v5333 ^ v5311)
  t125 = (v5340 * v5300)
  t126 = (v5347 ^ v5280)
  t127 = (v5360 ^ v5358)
  t128 = (v5362 * v5358)
  t129 = (v5373 >> 0x3c)
  t130 = (v5382 >> 0x20)
  t131 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
  t132 = (v5398 ^ v5351)
  t133 = (v5400 | v5293)
  t134 = (v5391 ^ v5369)
  t135 = (v5414 * v5358)
  t136 = (v5421 ^ v5280)
  t137 = (v5432 ^ v5425)
  t138 = (v5452 - v5214)
  t139 = (v5434 | v5407)
  t140 = concat(0x0, ((v5484 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5490)
  t142 = (v5513 ^ v5511)
  t143 = (v5515 * v5511)
  t144 = (v5526 >> 0x3c)
  t145 = (v5535 >> 0x20)
  t146 = (v5537 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
  t147 = (v5544 ^ v5522)
  t148 = (v5551 * v5511)
  t149 = (v5558 ^ v5280)
  t150 = (v5562 - v5214)
  t151 = (v5569 - v5475)
  t152 = (v5585 + v5577)
  t153 = (v5587 * v5498)
  t154 = concat(extract<63:8>(v5425), 0x1)
  t155 = (v5475 + v5595)
  t156 = (v5826 + v5214)
  t157 = (v5836 - v5828)
  t158 = (v6040 - v5214)
  t159 = (v6047 - v5475)
  t160 = (v6055 - v5595)
  t161 = (v6063 - v5859)
  t162 = (v6079 + v6071)
  t163 = (v5828 + v6089)
  t164 = (v6091 + v5859)
  t165 = (v6107 + v6099)
  t166 = (v6182 - v6142)
  t167 = (v6184 - v6194)
  t168 = (v6210 + v6202)
  t169 = (v6292 * v4689)
  t170 = (v6298 + v6294)
  t171 = (v6294 - v6308)
  t172 = (v6320 + v6312)
  t173 = (v6344 + v6336)
  t174 = (v6336 - v6354)
  t175 = (v6366 + v6358)
  t176 = (v6368 * v6376)
  t177 = (v6358 - v6378)
  t178 = (v6390 + v6382)
  t179 = (v6411 | v6376)
  t180 = (v6458 * v6451)
  t181 = (v6443 + v6460)
  t182 = (v6542 - v6502)
  t183 = (v6544 - v6538)
  t184 = (v6560 + v6552)
  t185 = (v6562 * v6451)
  t186 = (v6580 + v6588)
  t187 = (v6613 - v6611)
  t188 = -(v6611)
  t189 = (v6611 + v6623)
  t190 = (v6629 - v6623)
  t191 = (v6645 * v6451)
  t192 = (v6653 + v6637)
  t193 = (v6678 - v6676)
  t194 = (v6680 * v6451)
  t195 = (v6688 + v6676)
  t196 = (v6781 * v4689)
  t197 = (v6382 - v6400)
  t198 = (v6795 + v6787)
  t199 = (v6783 + v6742)
  t200 = (v6809 + v6308)
  t201 = (v6825 + v6354)
  t202 = (v6833 + v6378)
  t203 = (v6841 + v6400)
  t204 = (v6865 + v6857)
  t205 = (v6867 + v6121)
  t206 = (v7395 + v7365)
  t207 = (v7412 - v7402)
  t208 = (v7422 + v7414)
  t209 = (v7432 + v7402)
  t210 = (v9682 ^ v9678)
  t211 = (v9684 * v9678)
  t212 = (v9695 >> 0x3c)
  t213 = (v9704 >> 0x20)
  t214 = (v9706 >> (zext<64>(extract<7:0>(v9697)) & 0x3f))
  t215 = (v9713 ^ v9691)
  t216 = (v9730 * v9678)
  t217 = (v9743 ^ v9741)
  t218 = (v9745 * v9741)
  t219 = (v9756 >> 0x3c)
  t220 = (v9765 >> 0x20)
  t221 = (v9767 >> (zext<64>(extract<7:0>(v9758)) & 0x3f))
  t222 = (v9774 ^ v9752)
  t223 = (v9781 * v9741)
  t224 = (v9737 ^ v9788)
  t225 = (v9801 ^ v9799)
  t226 = (v9803 * v9799)
  t227 = (v9814 >> 0x3c)
  t228 = (v9823 >> 0x20)
  t229 = (v9825 >> (zext<64>(extract<7:0>(v9816)) & 0x3f))
  t230 = (v9839 ^ v9792)
  t231 = (v9832 ^ v9810)
  t232 = (v9848 * v9799)
  t233 = (v9855 ^ v9788)
  t234 = (v9866 ^ v9859)
  t235 = (v9868 | v9841)
  t236 = (v9884 ^ v9882)
  t237 = (v9886 * v9882)
  t238 = (v9897 >> 0x3c)
  t239 = (v9906 >> 0x20)
  t240 = (v9908 >> (zext<64>(extract<7:0>(v9899)) & 0x3f))
  t241 = (v9915 ^ v9893)
  t242 = (v9922 * v9882)
  t243 = (v9929 ^ v9788)
  t244 = (v9940 ^ v9933)
  t245 = (v9942 | v9875)
  t246 = concat(0x0, ((v9965 == 1) ? 0x1 : 0x0))
  t247 = (v9680 ^ v9971)
  t248 = (v9973 * v9971)
  t249 = (v9984 >> 0x3c)
  t250 = (v9993 >> 0x20)
  t251 = (v9995 >> (zext<64>(extract<7:0>(v9986)) & 0x3f))
  t252 = (v10002 ^ v9980)
  t253 = (v10016 * v9971)
  t254 = (v10023 ^ v9788)
  t255 = (v10045 - v9652)
  t256 = (v10047 - v8829)
  t257 = (v10087 + v10079)
  t258 = (v9652 + v7246)
  t259 = (v10097 + v9253)
  t260 = (v10129 + v10121)
  t261 = (v10328 - v10326)
  t262 = (v10330 - v10319)
  t263 = (v10348 + v10346)
  t264 = zext<?>(v10468)
  t265 = zext<?>(v10471)
  t266 = zext<?>(v10479)
  t267 = zext<?>(v10482)
  t268 = zext<?>(v10490)
  t269 = zext<?>(v10499)
  t270 = zext<?>(v10502)
  t271 = zext<?>(v10510)
  t272 = zext<?>(v10519)
  t273 = zext<?>(v10522)
  t274 = zext<?>(v10531)
  t275 = (v10539 >> 0x17)
  t276 = zext<?>(v10548)
  t277 = zext<?>(v10551)
  t278 = (v10559 >> 0x16)
  t279 = zext<?>(v10568)
  t280 = concat(0x0, (((~(v10585) & ~(v10589)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v10601)
  t282 = zext<?>(v10612)
  t283 = zext<?>(v10621)
  t284 = (v10622 << 0x17)
  t285 = (v10532 | v10632)
  t286 = zext<?>(v10646)
  t287 = zext<?>(v10654)
  t288 = (v10662 >> 0x2e)
  t289 = (v10466 >> 0x2d)
  t290 = zext<?>(v10678)
  t291 = concat(0x0, (((~(v10695) & ~(v10699)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v10727)
  t293 = concat(0x0, ((v10734 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v10738)
  t295 = zext<?>(v10746)
  t296 = zext<?>(v10754)
  t297 = zext<?>(v10797)
  t298 = zext<?>(v10817)
  t299 = (v10826 & v10639)
  t300 = zext<?>(v10835)
  t301 = (v10836 << 0x2e)
  t302 = (v10828 | v10844)
  t303 = (v10867 * v10851)
  t304 = (v10873 * v10851)
  t305 = (v10875 + v7285)
  t306 = (v10887 + v10869)
  t307 = (v10921 - v10914)
  t308 = (v10931 + v10923)
  t309 = (v11046 - v11039)
  t310 = (v11056 + v11048)
  t311 = (v11384 + v11403)
  t312 = (v11405 & v11392)
  t313 = (v11403 >> 0x27)
  t314 = zext<?>(v11442)
  t315 = (v11443 << 0x27)
  t316 = (v11458 + v11451)
  t317 = (v11407 - v11470)
  t318 = (v11460 + v11472)
  t319 = (v11490 - v11500)
  t320 = (v11512 + v11504)
  t321 = (v11500 + v11470)
  t322 = (v11544 - v11536)
  t323 = (v11568 - v11560)
  t324 = (v11592 - v11584)
  t325 = (v11602 + v11584)
  t326 = (v11641 + v11468)
  t327 = (v11717 - v11709)
  t328 = (v11637 + v11691)
  t329 = (v11727 + v11639)
  t330 = (v11761 + v11753)
  t331 = (v11807 + v11691)
  t332 = (v11809 + v10027)
  t333 = (v12028 + v10143)
  t334 = (v12281 * v12279)
  t335 = (v12287 >> 0x20)
  t336 = (v12296 >> 0x3c)
  t337 = (v12289 >> (zext<64>(extract<7:0>(v12298)) & 0x3f))
  t338 = (v12305 ^ v12283)
  t339 = (v12312 * v12279)
  t340 = (v12319 ^ v12273)
  t341 = (v12330 * v12323)
  t342 = (v12336 ^ v12332)
  t343 = (v12338 * v12271)
  t344 = (v12349 * v12323)
  t345 = -(v12351)
  t346 = (v12367 * v12323)
  t347 = -(v12369)
  t348 = (v12385 * v12323)
  t349 = (v12391 ^ v12273)
  t350 = (v12393 ^ v12387)
  t351 = (v12275 * v12323)
  t352 = (v12427 - v12423)
  t353 = extract<63:56>(v2048)
  t354 = extract<55:48>(v2048)
  t355 = extract<47:40>(v2048)
  t356 = extract<39:32>(v2048)
  t357 = extract<31:24>(v2048)
  t358 = extract<23:16>(v2048)
  t359 = extract<15:8>(v2048)
  t360 = extract<63:56>(v2050)
  t361 = extract<55:48>(v2050)
  t362 = extract<47:40>(v2050)
  t363 = extract<39:32>(v2050)
  t364 = extract<31:24>(v2050)
  t365 = extract<23:16>(v2050)
  t366 = extract<15:8>(v2050)
  t367 = extract<63:56>(v2054)
  t368 = extract<55:48>(v2054)
  t369 = extract<47:40>(v2054)
  t370 = extract<39:32>(v2054)
  t371 = extract<31:24>(v2054)
  t372 = extract<23:16>(v2054)
  t373 = extract<15:8>(v2054)
  t374 = extract<63:56>(v2058)
  t375 = extract<55:48>(v2058)
  t376 = extract<47:40>(v2058)
  t377 = extract<39:32>(v2058)
  t378 = extract<31:24>(v2058)
  t379 = extract<23:16>(v2058)
  t380 = extract<15:8>(v2058)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2051)
  t389 = extract<55:48>(v2051)
  t390 = extract<47:40>(v2051)
  t391 = extract<39:32>(v2051)
  t392 = extract<31:24>(v2051)
  t393 = extract<23:16>(v2051)
  t394 = extract<15:8>(v2051)
  t395 = extract<63:56>(v2053)
  t396 = extract<55:48>(v2053)
  t397 = extract<47:40>(v2053)
  t398 = extract<39:32>(v2053)
  t399 = extract<31:24>(v2053)
  t400 = extract<23:16>(v2053)
  t401 = extract<15:8>(v2053)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2057)
  t410 = extract<55:48>(v2057)
  t411 = extract<47:40>(v2057)
  t412 = extract<39:32>(v2057)
  t413 = extract<31:24>(v2057)
  t414 = extract<23:16>(v2057)
  t415 = extract<15:8>(v2057)
  t416 = extract<63:56>(v2403)
  t417 = extract<55:48>(v2403)
  t418 = extract<47:40>(v2403)
  t419 = extract<39:32>(v2403)
  t420 = extract<31:24>(v2403)
  t421 = extract<23:16>(v2403)
  t422 = extract<15:8>(v2403)
  t423 = extract<63:56>(v2059)
  t424 = extract<55:48>(v2059)
  t425 = extract<47:40>(v2059)
  t426 = extract<39:32>(v2059)
  t427 = extract<31:24>(v2059)
  t428 = extract<23:16>(v2059)
  t429 = extract<15:8>(v2059)
  t430 = extract<63:56>(v2049)
  t431 = extract<55:48>(v2049)
  t432 = extract<47:40>(v2049)
  t433 = extract<39:32>(v2049)
  t434 = extract<31:24>(v2049)
  t435 = extract<23:16>(v2049)
  t436 = extract<15:8>(v2049)
  t437 = extract<31:0>((v2820 + v2805))
  t438 = extract<31:0>(v2820)
  t439 = (v3019 & extract<31:0>(v2805))
  t440 = (v3022 + v3022)
  t441 = (v3014 - v3030)
  t442 = (extract<31:0>(v3050) & extract<31:0>(v3059))
  t443 = extract<31:0>(v2805)
  t444 = (v3076 & 0x7fffffff)
  t445 = (v3014 & 0x7fffffff)
  t446 = (v3039 & 0x7fffffff)
  t447 = extract<31:0>((v3116 + v3107))
  t448 = (extract<31:0>(v3107) & 0x7fffffff)
  t449 = (v3079 - v3087)
  t450 = (v3095 - v3087)
  t451 = (v3123 + extract<31:0>(v3149))
  t452 = (v3168 & 0x7fffffff)
  t453 = (v3168 - v3066)
  t454 = (v3187 - extract<31:0>(v3166))
  t455 = (0x7fffffff & v3196)
  t456 = extract<63:56>(v3105)
  t457 = extract<55:48>(v3105)
  t458 = extract<47:40>(v3105)
  t459 = extract<39:32>(v3105)
  t460 = extract<31:24>(v3105)
  t461 = extract<23:16>(v3105)
  t462 = extract<15:8>(v3105)
  t463 = (extract<31:0>(v3253) & extract<31:0>(v3242))
  t464 = (v3126 - v3179)
  t465 = (extract<31:0>(v3116) + extract<31:0>(v3149))
  t466 = (v3294 & 0x7fffffff)
  t467 = (v3205 - v3179)
  t468 = (v3066 + extract<31:0>(v3166))
  t469 = -(v3336)
  t470 = (v3345 & 0x7fffffff)
  t471 = extract<63:56>(v3431)
  t472 = extract<55:48>(v3431)
  t473 = extract<47:40>(v3431)
  t474 = extract<39:32>(v3431)
  t475 = extract<31:24>(v3431)
  t476 = extract<23:16>(v3431)
  t477 = extract<15:8>(v3431)
  t478 = (((extract<7:0>(v3277) + extract<7:0>(v3270)) + (((((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)) | (((~(v3286) & ~(v3290)) == 1) ? 0x1 : 0x0))) - ((((((~(v3160) & ~(v3164)) == 1) ? 0x1 : 0x0) & ((v3359 == 1) ? 0x1 : 0x0)) | (((~(v3328) & ~(v3332)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3260)))
  t479 = zext<?>(v3444)
  t480 = extract<63:56>(v3455)
  t481 = extract<55:48>(v3455)
  t482 = extract<47:40>(v3455)
  t483 = extract<39:32>(v3455)
  t484 = extract<31:24>(v3455)
  t485 = extract<23:16>(v3455)
  t486 = extract<15:8>(v3455)
  t487 = extract<63:56>(v3510)
  t488 = extract<55:48>(v3510)
  t489 = extract<47:40>(v3510)
  t490 = extract<39:32>(v3510)
  t491 = extract<31:24>(v3510)
  t492 = extract<23:16>(v3510)
  t493 = extract<15:8>(v3510)
  t494 = extract<63:56>(v3525)
  t495 = extract<55:48>(v3525)
  t496 = extract<47:40>(v3525)
  t497 = extract<39:32>(v3525)
  t498 = extract<31:24>(v3525)
  t499 = extract<23:16>(v3525)
  t500 = extract<15:8>(v3525)
  t501 = extract<63:56>(v3538)
  t502 = extract<55:48>(v3538)
  t503 = extract<47:40>(v3538)
  t504 = extract<39:32>(v3538)
  t505 = extract<31:24>(v3538)
  t506 = extract<23:16>(v3538)
  t507 = extract<15:8>(v3538)
  t508 = extract<63:56>(v3500)
  t509 = extract<55:48>(v3500)
  t510 = extract<47:40>(v3500)
  t511 = extract<39:32>(v3500)
  t512 = extract<31:24>(v3500)
  t513 = extract<23:16>(v3500)
  t514 = extract<15:8>(v3500)
  t515 = (v4667 - v4674)
  t516 = (extract<31:0>(v4686) & extract<31:0>(v4616))
  t517 = extract<63:56>(v4689)
  t518 = extract<55:48>(v4689)
  t519 = extract<47:40>(v4689)
  t520 = extract<39:32>(v4689)
  t521 = extract<31:24>(v4688)
  t522 = extract<23:16>(v4688)
  t523 = extract<15:8>(v4688)
  t524 = (extract<31:0>(v5488) & 0x1)
  t525 = extract<63:56>(v5491)
  t526 = extract<55:48>(v5491)
  t527 = extract<47:40>(v5491)
  t528 = extract<39:32>(v5491)
  t529 = extract<31:24>(v5490)
  t530 = extract<23:16>(v5490)
  t531 = extract<15:8>(v5490)
  t532 = extract<63:56>(v6121)
  t533 = extract<55:48>(v6121)
  t534 = extract<47:40>(v6121)
  t535 = extract<39:32>(v6121)
  t536 = extract<31:24>(v6121)
  t537 = extract<23:16>(v6121)
  t538 = extract<15:8>(v6121)
  t539 = extract<63:56>(v6212)
  t540 = extract<55:48>(v6212)
  t541 = extract<47:40>(v6212)
  t542 = extract<39:32>(v6212)
  t543 = extract<31:24>(v6212)
  t544 = extract<23:16>(v6212)
  t545 = extract<15:8>(v6212)
  t546 = extract<63:56>(v6474)
  t547 = extract<55:48>(v6474)
  t548 = extract<47:40>(v6474)
  t549 = extract<39:32>(v6474)
  t550 = extract<31:24>(v6474)
  t551 = extract<23:16>(v6474)
  t552 = extract<15:8>(v6474)
  t553 = extract<63:56>(v6464)
  t554 = extract<55:48>(v6464)
  t555 = extract<47:40>(v6464)
  t556 = extract<39:32>(v6464)
  t557 = extract<31:24>(v6464)
  t558 = extract<23:16>(v6464)
  t559 = extract<15:8>(v6464)
  t560 = extract<63:56>(v6592)
  t561 = extract<55:48>(v6592)
  t562 = extract<47:40>(v6592)
  t563 = extract<39:32>(v6592)
  t564 = extract<31:24>(v6592)
  t565 = extract<23:16>(v6592)
  t566 = extract<15:8>(v6592)
  t567 = extract<63:56>(v6657)
  t568 = extract<55:48>(v6657)
  t569 = extract<47:40>(v6657)
  t570 = extract<39:32>(v6657)
  t571 = extract<31:24>(v6657)
  t572 = extract<23:16>(v6657)
  t573 = extract<15:8>(v6657)
  t574 = extract<63:56>(v6692)
  t575 = extract<55:48>(v6692)
  t576 = extract<47:40>(v6692)
  t577 = extract<39:32>(v6692)
  t578 = extract<31:24>(v6692)
  t579 = extract<23:16>(v6692)
  t580 = extract<15:8>(v6692)
  t581 = extract<63:56>(v6893)
  t582 = extract<55:48>(v6893)
  t583 = extract<47:40>(v6893)
  t584 = extract<39:32>(v6893)
  t585 = extract<31:24>(v6893)
  t586 = extract<23:16>(v6893)
  t587 = extract<15:8>(v6893)
  t588 = extract<63:56>(v7187)
  t589 = extract<55:48>(v7187)
  t590 = extract<47:40>(v7187)
  t591 = extract<39:32>(v7187)
  t592 = extract<31:24>(v7187)
  t593 = extract<23:16>(v7187)
  t594 = extract<15:8>(v7187)
  t595 = extract<63:56>(v7208)
  t596 = extract<55:48>(v7208)
  t597 = extract<47:40>(v7208)
  t598 = extract<39:32>(v7208)
  t599 = extract<31:24>(v7208)
  t600 = extract<23:16>(v7208)
  t601 = extract<15:8>(v7208)
  t602 = extract<63:56>(v7227)
  t603 = extract<55:48>(v7227)
  t604 = extract<47:40>(v7227)
  t605 = extract<39:32>(v7227)
  t606 = extract<31:24>(v7227)
  t607 = extract<23:16>(v7227)
  t608 = extract<15:8>(v7227)
  t609 = extract<63:56>(v7246)
  t610 = extract<55:48>(v7246)
  t611 = extract<47:40>(v7246)
  t612 = extract<39:32>(v7246)
  t613 = extract<31:24>(v7246)
  t614 = extract<23:16>(v7246)
  t615 = extract<15:8>(v7246)
  t616 = extract<63:56>(v7259)
  t617 = extract<55:48>(v7259)
  t618 = extract<47:40>(v7259)
  t619 = extract<39:32>(v7259)
  t620 = extract<31:24>(v7259)
  t621 = extract<23:16>(v7259)
  t622 = extract<15:8>(v7259)
  t623 = extract<63:56>(v7272)
  t624 = extract<55:48>(v7272)
  t625 = extract<47:40>(v7272)
  t626 = extract<39:32>(v7272)
  t627 = extract<31:24>(v7272)
  t628 = extract<23:16>(v7272)
  t629 = extract<15:8>(v7272)
  t630 = extract<63:56>(v7298)
  t631 = extract<55:48>(v7298)
  t632 = extract<47:40>(v7298)
  t633 = extract<39:32>(v7298)
  t634 = extract<31:24>(v7298)
  t635 = extract<23:16>(v7298)
  t636 = extract<15:8>(v7298)
  t637 = extract<63:56>(v7311)
  t638 = extract<55:48>(v7311)
  t639 = extract<47:40>(v7311)
  t640 = extract<39:32>(v7311)
  t641 = extract<31:24>(v7311)
  t642 = extract<23:16>(v7311)
  t643 = extract<15:8>(v7311)
  t644 = extract<63:56>(v7326)
  t645 = extract<55:48>(v7326)
  t646 = extract<47:40>(v7326)
  t647 = extract<39:32>(v7326)
  t648 = extract<31:24>(v7326)
  t649 = extract<23:16>(v7326)
  t650 = extract<15:8>(v7326)
  t651 = extract<63:56>(v7339)
  t652 = extract<55:48>(v7339)
  t653 = extract<47:40>(v7339)
  t654 = extract<39:32>(v7339)
  t655 = extract<31:24>(v7339)
  t656 = extract<23:16>(v7339)
  t657 = extract<15:8>(v7339)
  t658 = extract<63:56>(v7365)
  t659 = extract<55:48>(v7365)
  t660 = extract<47:40>(v7365)
  t661 = extract<39:32>(v7365)
  t662 = extract<31:24>(v7365)
  t663 = extract<23:16>(v7365)
  t664 = extract<15:8>(v7365)
  t665 = extract<63:56>(v10027)
  t666 = extract<55:48>(v10027)
  t667 = extract<47:40>(v10027)
  t668 = extract<39:32>(v10027)
  t669 = extract<31:24>(v10027)
  t670 = extract<23:16>(v10027)
  t671 = extract<15:8>(v10027)
  t672 = extract<63:56>(v10143)
  t673 = extract<55:48>(v10143)
  t674 = extract<47:40>(v10143)
  t675 = extract<39:32>(v10143)
  t676 = extract<31:24>(v10143)
  t677 = extract<23:16>(v10143)
  t678 = extract<15:8>(v10143)
  t679 = extract<31:0>(v10466)
  t680 = (v10468 & 0x7fffff)
  t681 = (v10479 & 0x286d11)
  t682 = (v10482 + v10482)
  t683 = extract<31:0>((0x686d11 + v10466))
  t684 = (v10499 & 0x7fffff)
  t685 = -(v10490)
  t686 = extract<31:0>((v10466 + v10511))
  t687 = (v10519 + 0x686d11)
  t688 = (v10522 & 0x7fffff)
  t689 = extract<31:0>(v10541)
  t690 = (v10548 & 0x7fffff)
  t691 = (extract<31:0>(v10561) & 0xce081)
  t692 = (v10531 - v10502)
  t693 = (v10502 - v10471)
  t694 = ((extract<31:0>(v10541) + 0x467040) + zext<?>(v10595))
  t695 = (v10601 - v10568)
  t696 = (v10612 - extract<31:0>(v10591))
  t697 = (v10621 & 0x7fffff)
  t698 = (v10601 & 0x7fffff)
  t699 = (extract<31:0>(v10671) & 0x8c81)
  t700 = (v10646 - v10654)
  t701 = (v10568 + extract<31:0>(v10591))
  t702 = (extract<31:0>(v10736) & extract<31:0>(v10591))
  t703 = (v10738 | extract<31:0>(v10701))
  t704 = (v10746 + v10678)
  t705 = (v10654 - v10551)
  t706 = extract<63:56>(v10773)
  t707 = extract<55:48>(v10773)
  t708 = extract<47:40>(v10773)
  t709 = extract<39:32>(v10773)
  t710 = extract<31:24>(v10773)
  t711 = extract<23:16>(v10773)
  t712 = extract<15:8>(v10773)
  t713 = (extract<31:0>(v10664) + zext<?>(v10765))
  t714 = (v10797 - v10754)
  t715 = (v10817 + 0x24640)
  t716 = extract<63:56>(v10891)
  t717 = extract<55:48>(v10891)
  t718 = extract<47:40>(v10891)
  t719 = extract<39:32>(v10891)
  t720 = extract<31:24>(v10891)
  t721 = extract<23:16>(v10891)
  t722 = extract<15:8>(v10891)
  t723 = extract<63:56>(v11142)
  t724 = extract<55:48>(v11142)
  t725 = extract<47:40>(v11142)
  t726 = extract<39:32>(v11142)
  t727 = extract<31:24>(v11142)
  t728 = extract<23:16>(v11142)
  t729 = extract<15:8>(v11142)
  t730 = (v11407 - v11396)
  t731 = (extract<31:0>(v11420) + zext<?>(v11436))
  t732 = extract<63:56>(v11618)
  t733 = extract<55:48>(v11618)
  t734 = extract<47:40>(v11618)
  t735 = extract<39:32>(v11618)
  t736 = extract<31:24>(v11618)
  t737 = extract<23:16>(v11618)
  t738 = extract<15:8>(v11618)
  t739 = extract<63:56>(v11775)
  t740 = extract<55:48>(v11775)
  t741 = extract<47:40>(v11775)
  t742 = extract<39:32>(v11775)
  t743 = extract<31:24>(v11775)
  t744 = extract<23:16>(v11775)
  t745 = extract<15:8>(v11775)
  t746 = extract<63:56>(v11817)
  t747 = extract<55:48>(v11817)
  t748 = extract<47:40>(v11817)
  t749 = extract<39:32>(v11817)
  t750 = extract<31:24>(v11817)
  t751 = extract<23:16>(v11817)
  t752 = extract<15:8>(v11817)
  t753 = extract<63:56>(v12108)
  t754 = extract<55:48>(v12108)
  t755 = extract<47:40>(v12108)
  t756 = extract<39:32>(v12108)
  t757 = extract<31:24>(v12108)
  t758 = extract<23:16>(v12108)
  t759 = extract<15:8>(v12108)
  t760 = extract<63:56>(v12106)
  t761 = extract<55:48>(v12106)
  t762 = extract<47:40>(v12106)
  t763 = extract<39:32>(v12106)
  t764 = extract<31:24>(v12106)
  t765 = extract<23:16>(v12106)
  t766 = extract<15:8>(v12106)
  t767 = extract<63:56>(v12082)
  t768 = extract<55:48>(v12082)
  t769 = extract<47:40>(v12082)
  t770 = extract<39:32>(v12082)
  t771 = extract<31:24>(v12082)
  t772 = extract<23:16>(v12082)
  t773 = extract<15:8>(v12082)
  t774 = extract<63:56>(v12092)
  t775 = extract<55:48>(v12092)
  t776 = extract<47:40>(v12092)
  t777 = extract<39:32>(v12092)
  t778 = extract<31:24>(v12092)
  t779 = extract<23:16>(v12092)
  t780 = extract<15:8>(v12092)
  t781 = extract<63:56>(v12124)
  t782 = extract<55:48>(v12124)
  t783 = extract<47:40>(v12124)
  t784 = extract<39:32>(v12124)
  t785 = extract<31:24>(v12124)
  t786 = extract<23:16>(v12124)
  t787 = extract<15:8>(v12124)
  t788 = extract<63:56>(v12114)
  t789 = extract<55:48>(v12114)
  t790 = extract<47:40>(v12114)
  t791 = extract<39:32>(v12114)
  t792 = extract<31:24>(v12114)
  t793 = extract<23:16>(v12114)
  t794 = extract<15:8>(v12114)
  t795 = extract<7:0>(v12429)
  t796 = (0x2 * extract<7:0>(v12429))
  t797 = (0x3 * extract<7:0>(v12429))
  t798 = (0x4 * extract<7:0>(v12429))
  t799 = (0x5 * extract<7:0>(v12429))
  t800 = (0x6 * extract<7:0>(v12429))
  t801 = (0x7 * extract<7:0>(v12429))
  t802 = (0x8 * extract<7:0>(v12429))
  t803 = (0x9 * extract<7:0>(v12429))
  t804 = (0xa * extract<7:0>(v12429))
  t805 = (0xb * extract<7:0>(v12429))
  t806 = (0xc * extract<7:0>(v12429))
  t807 = (0xd * extract<7:0>(v12429))
  t808 = (0xe * extract<7:0>(v12429))
  t809 = (0xf * extract<7:0>(v12429))
  t810 = (0x10 * extract<7:0>(v12429))
  t811 = (0x11 * extract<7:0>(v12429))
  t812 = (0x12 * extract<7:0>(v12429))
  t813 = (0x13 * extract<7:0>(v12429))
  t814 = (0x14 * extract<7:0>(v12429))
  t815 = (0x15 * extract<7:0>(v12429))
  t816 = (0x16 * extract<7:0>(v12429))
  t817 = (0x17 * extract<7:0>(v12429))
  t818 = (0x18 * extract<7:0>(v12429))
  t819 = (0x19 * extract<7:0>(v12429))
  t820 = (0x1a * extract<7:0>(v12429))
  t821 = (0x1b * extract<7:0>(v12429))
  t822 = (0x1c * extract<7:0>(v12429))
  t823 = (0x1d * extract<7:0>(v12429))
  t824 = (0x1e * extract<7:0>(v12429))
  t825 = (0x1f * extract<7:0>(v12429))
  t826 = (0x20 * extract<7:0>(v12429))
  t827 = (0x21 * extract<7:0>(v12429))
  t828 = (0x22 * extract<7:0>(v12429))
  t829 = (0x23 * extract<7:0>(v12429))
  t830 = (0x24 * extract<7:0>(v12429))
  t831 = (0x25 * extract<7:0>(v12429))
  t832 = (0x26 * extract<7:0>(v12429))
  t833 = (0x27 * extract<7:0>(v12429))
  t834 = (0x28 * extract<7:0>(v12429))
  t835 = (0x29 * extract<7:0>(v12429))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410519dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401755a6: mov rbp, rsp
    rbp = v2783;

    // 0x1401755b0: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1401755b8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1401755c4: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1401755cc: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1401755f3: mov r11, rcx
    r11 = v2850;

    // 0x14017561b: imul rcx, r11
    rcx = v2895;

    // 0x140175631: mov r9, rdx
    r9 = v2924;

    // 0x140175659: imul rdx, r9
    rdx = v2978;

    // 0x140175666: lea r9d, [rdi + rsi]
    r9 = t1;

    // 0x14017566a: mov eax, r9d
    rax = t1;

    // 0x14017566d: mov ecx, edi
    rcx = t2;

    // 0x14017566f: and ecx, esi
    rcx = t3;

    // 0x140175671: add ecx, ecx
    rcx = t4;

    // 0x140175673: sub r9d, ecx
    r9 = t5;

    // 0x140175676: mov rdx, rdi
    rdx = v2820;

    // 0x140175679: shr rdx, 0x1e
    rdx = t6;

    // 0x14017567d: mov rcx, rsi
    rcx = v2805;

    // 0x140175680: shr rcx, 0x1e
    rcx = t7;

    // 0x140175684: and edx, ecx
    rdx = t8;

    // 0x14017568c: mov ecx, esi
    rcx = t9;

    // 0x14017568e: and ecx, r11d
    rcx = t10;

    // 0x140175691: and eax, r11d
    rax = t11;

    // 0x140175694: and r9d, r11d
    r9 = t12;

    // 0x140175697: mov r13, rsi
    r13 = v2805;

    // 0x14017569a: mov r10, rsi
    r10 = v2805;

    // 0x14017569d: shr r13, 0x1f
    r13 = t13;

    // 0x1401756a1: mov r14, rdi
    r14 = v2820;

    // 0x1401756a4: shr r14, 0x1f
    r14 = t14;

    // 0x1401756a8: lea r15d, [r14 + r13]
    r15 = t15;

    // 0x1401756ac: and r13d, r11d
    r13 = t16;

    // 0x1401756b3: seta sil
    rsi = t17;

    // 0x1401756bc: seta bl
    rbx = t18;

    // 0x1401756bf: add r15d, esi
    r15 = t19;

    // 0x1401756c2: mov eax, r15d
    rax = t19;

    // 0x1401756c5: and eax, r11d
    rax = t20;

    // 0x1401756c8: sub r15d, edx
    r15 = t21;

    // 0x1401756cb: sub r15d, ebx
    r15 = t22;

    // 0x1401756ce: and r11d, r15d
    r11 = t23;

    // 0x1401756d1: shl r15, 0x1f
    r15 = t24;

    // 0x1401756d5: or r9, r15
    r9 = t25;

    // 0x1401756d8: mov r15, r10
    r15 = v3105;

    // 0x1401756df: mov rcx, r10
    rcx = v3105;

    // 0x1401756e2: shr rcx, 0x3d
    rcx = t26;

    // 0x1401756e6: mov r10, r12
    r10 = v2673;

    // 0x1401756e9: mov r12, rdi
    r12 = v2820;

    // 0x1401756ec: shr r12, 0x3d
    r12 = t27;

    // 0x1401756f0: and r12d, ecx
    r12 = t28;

    // 0x1401756f3: mov rcx, rdi
    rcx = v2820;

    // 0x1401756f6: shr rcx, 0x3e
    rcx = t29;

    // 0x1401756fa: shr r15, 0x3e
    r15 = t30;

    // 0x140175701: seta r13b
    r13 = t31;

    // 0x140175705: add r14d, esi
    r14 = t32;

    // 0x14017570f: sete r14b
    r14 = t33;

    // 0x140175713: and sil, r14b
    rsi = t34;

    // 0x140175716: or sil, r13b
    rsi = t35;

    // 0x14017571c: seta al
    rax = t36;

    // 0x14017571f: add edx, ebx
    rdx = t37;

    // 0x140175721: neg edx
    rdx = t38;

    // 0x140175729: sete dl
    rdx = t39;

    // 0x14017572c: and bl, dl
    rbx = t40;

    // 0x14017572e: or bl, al
    rbx = t41;

    // 0x140175730: add bl, r12b
    rbx = t42;

    // 0x140175733: add r15b, cl
    r15 = t43;

    // 0x140175736: add r15b, sil
    r15 = t44;

    // 0x140175739: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x140175740: sub r15b, bl
    r15 = t45;

    // 0x14017574d: and rcx, r9
    rcx = t46;

    // 0x140175750: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x140175758: movzx eax, r15b
    rax = t47;

    // 0x14017575c: shl rax, 0x3e
    rax = t48;

    // 0x140175760: or rcx, rax
    rcx = t49;

    // 0x140175771: mov r9, qword ptr [r10 + 0x50]
    r9 = v2054;

    // 0x140175775: sub rdi, rcx
    rdi = t50;

    // 0x140175778: mov r12, qword ptr [rbp - 0x38]
    r12 = v2850;

    // 0x14017577c: imul rdi, r12
    rdi = v3486;

    // 0x140175780: add rdi, rcx
    rdi = t51;

    // 0x140175783: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x14017578a: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x140175798: mov r13, qword ptr [r10 + 0xf0]
    r13 = v2406;

    // 0x14017579f: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x1401757ad: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x1401757bb: mov rax, qword ptr [r10 + 0x198]
    rax = v2729;

    // 0x1401757de: mov r14, qword ptr [rbp - 0x50]
    r14 = v2822;

    // 0x140175802: imul rcx, r12
    rcx = v3607;

    // 0x140175806: mov r15, qword ptr [rbp - 0x18]
    r15 = v2941;

    // 0x14017580a: mov rax, r15
    rax = v3619;

    // 0x140175820: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2807;

    // 0x14017582a: mov r11, qword ptr [rbp - 8]
    r11 = v2924;

    // 0x14017582e: imul rdx, r11
    rdx = v3641;

    // 0x14017584c: mov rcx, rsi
    rcx = v3508;

    // 0x14017586f: mov r10, rcx
    r10 = v3692;

    // 0x140175882: mov rax, rdx
    rax = v3702;

    // 0x140175891: mov r8, rsi
    r8 = v3742;

    // 0x14017589e: mov rcx, r8
    rcx = v3795;

    // 0x1401758a1: sub rcx, rax
    rcx = v3813;

    // 0x1401758a4: imul rcx, r12
    rcx = v3815;

    // 0x1401758a8: add rcx, rax
    rcx = v3823;

    // 0x1401758e3: imul rdi, r12
    rdi = v3876;

    // 0x1401758e7: mov rax, r15
    rax = v3619;

    // 0x140175903: imul r8, r11
    r8 = v3908;

    // 0x14017592b: imul rsi, r12
    rsi = v3992;

    // 0x14017596a: imul rcx, r12
    rcx = v4053;

    // 0x14017596e: mov rax, r15
    rax = v3619;

    // 0x14017598a: mov rsi, r11
    rsi = v3667;

    // 0x14017598d: imul rdx, r11
    rdx = v4085;

    // 0x1401759be: imul rcx, r12
    rcx = v4151;

    // 0x1401759c2: mov rax, r15
    rax = v3619;

    // 0x1401759cb: mov rdx, rax
    rdx = v4173;

    // 0x1401759e1: imul rax, rsi
    rax = v4185;

    // 0x140175a26: mov r10, rcx
    r10 = v4278;

    // 0x140175a29: imul rsi, r12
    rsi = v4260;

    // 0x140175a37: mov r8, r9
    r8 = v3484;

    // 0x140175a3a: xor r8, rax
    r8 = t52;

    // 0x140175a3d: imul r8, rax
    r8 = t53;

    // 0x140175a41: mov rcx, r8
    rcx = v4303;

    // 0x140175a44: shr rcx, 0x3c
    rcx = t54;

    // 0x140175a48: mov rdx, r8
    rdx = v4303;

    // 0x140175a4b: shr rdx, 0x20
    rdx = t55;

    // 0x140175a4f: shr rdx, cl
    rdx = t56;

    // 0x140175a59: xor rdx, r8
    rdx = t57;

    // 0x140175a5c: imul rdx, rax
    rdx = t58;

    // 0x140175a6a: mov r8, r9
    r8 = v3484;

    // 0x140175a6d: xor r8, rsi
    r8 = t59;

    // 0x140175a70: imul r8, rsi
    r8 = t60;

    // 0x140175a74: mov rcx, r8
    rcx = v4373;

    // 0x140175a77: shr rcx, 0x3c
    rcx = t61;

    // 0x140175a7b: mov rax, r8
    rax = v4373;

    // 0x140175a7e: shr rax, 0x20
    rax = t62;

    // 0x140175a82: shr rax, cl
    rax = t63;

    // 0x140175a85: xor rax, r8
    rax = t64;

    // 0x140175a88: imul rax, rsi
    rax = t65;

    // 0x140175a8c: xor rdx, rax
    rdx = t66;

    // 0x140175a99: add rsi, rdx
    rsi = t67;

    // 0x140175aa6: mov r10, r9
    r10 = v3484;

    // 0x140175aa9: xor r10, r8
    r10 = t68;

    // 0x140175aac: imul r10, r8
    r10 = t69;

    // 0x140175ab0: mov rcx, r10
    rcx = v4441;

    // 0x140175ab3: shr rcx, 0x3c
    rcx = t70;

    // 0x140175ab7: mov rdx, r10
    rdx = v4441;

    // 0x140175aba: shr rdx, 0x20
    rdx = t71;

    // 0x140175abe: shr rdx, cl
    rdx = t72;

    // 0x140175ac1: xor rdx, r10
    rdx = t73;

    // 0x140175ac4: imul rdx, r8
    rdx = t74;

    // 0x140175ac8: xor rdx, rax
    rdx = t75;

    // 0x140175ad5: mov r10, r9
    r10 = v3484;

    // 0x140175ad8: xor r10, r8
    r10 = t76;

    // 0x140175adb: imul r10, r8
    r10 = t77;

    // 0x140175adf: mov rcx, r10
    rcx = v4499;

    // 0x140175ae2: shr rcx, 0x3c
    rcx = t78;

    // 0x140175ae6: mov rbx, r10
    rbx = v4499;

    // 0x140175ae9: shr rbx, 0x20
    rbx = t79;

    // 0x140175aed: shr rbx, cl
    rbx = t80;

    // 0x140175afa: xor rcx, rdx
    rcx = t81;

    // 0x140175afd: xor rbx, r10
    rbx = t82;

    // 0x140175b00: imul rbx, r8
    rbx = t83;

    // 0x140175b04: xor rbx, rax
    rbx = t84;

    // 0x140175b11: xor r10, rbx
    r10 = t85;

    // 0x140175b14: mov r11, r14
    r11 = v3579;

    // 0x140175b38: or r10, rcx
    r10 = t86;

    // 0x140175b3b: sete dl
    rdx = t87;

    // 0x140175b48: xor r9, r10
    r9 = t88;

    // 0x140175b4b: imul r9, r10
    r9 = t89;

    // 0x140175b4f: mov rcx, r9
    rcx = v4627;

    // 0x140175b52: shr rcx, 0x3c
    rcx = t90;

    // 0x140175b56: mov rbx, r9
    rbx = v4627;

    // 0x140175b59: shr rbx, 0x20
    rbx = t91;

    // 0x140175b5d: shr rbx, cl
    rbx = t92;

    // 0x140175b60: xor rbx, r9
    rbx = t93;

    // 0x140175b63: imul rbx, r10
    rbx = t94;

    // 0x140175b67: xor rbx, rax
    rbx = t95;

    // 0x140175b7c: sete al
    rax = t96;

    // 0x140175b7f: and eax, edx
    rax = t97;

    // 0x140175b81: mov r15, rax
    r15 = v4689;

    // 0x140175b92: mov rax, r13
    rax = v3523;

    // 0x140175b95: xor rax, rdx
    rax = v4709;

    // 0x140175b9c: mov rcx, rax
    rcx = v4720;

    // 0x140175ba3: mov r9, rax
    r9 = v4720;

    // 0x140175bba: mov rbx, r13
    rbx = v3523;

    // 0x140175bbd: xor rbx, r10
    rbx = v4756;

    // 0x140175bc4: mov rcx, rbx
    rcx = v4767;

    // 0x140175bcb: mov rax, rbx
    rax = v4767;

    // 0x140175bd2: shr rax, cl
    rax = v4782;

    // 0x140175be0: imul rsi, r15
    rsi = t98;

    // 0x140175bf4: sub rdx, rsi
    rdx = t99;

    // 0x140175bfe: imul rdx, rcx
    rdx = v4826;

    // 0x140175c24: mov r10, r13
    r10 = v3523;

    // 0x140175c27: xor r10, r9
    r10 = v4884;

    // 0x140175c2e: mov rcx, r10
    rcx = v4895;

    // 0x140175c35: mov r15, r10
    r15 = v4895;

    // 0x140175c6f: mov r14, r13
    r14 = v3523;

    // 0x140175c72: xor r14, r10
    r14 = v4963;

    // 0x140175c79: mov rcx, r14
    rcx = v4974;

    // 0x140175c80: mov r15, r14
    r15 = v4974;

    // 0x140175cbc: mov r10, rcx
    r10 = v5051;

    // 0x140175ccd: mov r8, r13
    r8 = v3523;

    // 0x140175cd0: xor r8, rdi
    r8 = v5071;

    // 0x140175cd7: mov rcx, r8
    rcx = v5082;

    // 0x140175cde: mov r9, r8
    r9 = v5082;

    // 0x140175cf6: add rdx, rsi
    rdx = t100;

    // 0x140175cf9: mov rax, r9
    rax = v5122;

    // 0x140175cfc: sub rax, rdx
    rax = t101;

    // 0x140175d09: add rsi, rax
    rsi = t102;

    // 0x140175d1a: mov r14, qword ptr [rbp - 0x10]
    r14 = v3105;

    // 0x140175d1e: mov r8, r14
    r8 = v5174;

    // 0x140175d21: xor r8, rax
    r8 = t103;

    // 0x140175d24: imul r8, rax
    r8 = t104;

    // 0x140175d28: mov rcx, r8
    rcx = v5185;

    // 0x140175d2b: shr rcx, 0x3c
    rcx = t105;

    // 0x140175d2f: mov rdi, r8
    rdi = v5185;

    // 0x140175d32: shr rdi, 0x20
    rdi = t106;

    // 0x140175d36: shr rdi, cl
    rdi = t107;

    // 0x140175d39: add rsi, rdx
    rsi = v5140;

    // 0x140175d3c: xor rdi, r8
    rdi = t108;

    // 0x140175d3f: imul rdi, rax
    rdi = t109;

    // 0x140175d4d: mov r8, r14
    r8 = v5174;

    // 0x140175d50: xor r8, rax
    r8 = t110;

    // 0x140175d53: imul r8, rax
    r8 = t111;

    // 0x140175d57: mov rcx, r8
    rcx = v5244;

    // 0x140175d5a: shr rcx, 0x3c
    rcx = t112;

    // 0x140175d5e: mov rdx, r8
    rdx = v5244;

    // 0x140175d61: shr rdx, 0x20
    rdx = t113;

    // 0x140175d65: shr rdx, cl
    rdx = t114;

    // 0x140175d68: xor rdx, r8
    rdx = t115;

    // 0x140175d6b: imul rdx, rax
    rdx = t116;

    // 0x140175d6f: xor rdi, rdx
    rdi = t117;

    // 0x140175d7c: xor rax, rdi
    rax = t118;

    // 0x140175d89: mov r9, r14
    r9 = v5174;

    // 0x140175d8c: xor r9, r8
    r9 = t119;

    // 0x140175d8f: imul r9, r8
    r9 = t120;

    // 0x140175d93: mov rcx, r9
    rcx = v5311;

    // 0x140175d96: shr rcx, 0x3c
    rcx = t121;

    // 0x140175d9a: mov rdi, r9
    rdi = v5311;

    // 0x140175d9d: shr rdi, 0x20
    rdi = t122;

    // 0x140175da1: shr rdi, cl
    rdi = t123;

    // 0x140175da4: xor rdi, r9
    rdi = t124;

    // 0x140175da7: imul rdi, r8
    rdi = t125;

    // 0x140175dab: xor rdi, rdx
    rdi = t126;

    // 0x140175db8: mov r9, r14
    r9 = v5174;

    // 0x140175dbb: xor r9, r8
    r9 = t127;

    // 0x140175dbe: imul r9, r8
    r9 = t128;

    // 0x140175dc2: mov rcx, r9
    rcx = v5369;

    // 0x140175dc5: shr rcx, 0x3c
    rcx = t129;

    // 0x140175dc9: mov r10, r9
    r10 = v5369;

    // 0x140175dcc: shr r10, 0x20
    r10 = t130;

    // 0x140175dd0: shr r10, cl
    r10 = t131;

    // 0x140175ddd: xor rcx, rdi
    rcx = t132;

    // 0x140175de0: or rcx, rax
    rcx = t133;

    // 0x140175de3: xor r10, r9
    r10 = t134;

    // 0x140175de6: imul r10, r8
    r10 = t135;

    // 0x140175dea: xor r10, rdx
    r10 = t136;

    // 0x140175df7: xor rdi, r10
    rdi = t137;

    // 0x140175dfa: mov r8, qword ptr [rbp - 8]
    r8 = v2924;

    // 0x140175e0e: sub rax, rsi
    rax = t138;

    // 0x140175e19: imul rax, r9
    rax = v5454;

    // 0x140175e1d: or rdi, rcx
    rdi = t139;

    // 0x140175e25: sete cl
    rcx = t140;

    // 0x140175e28: and ecx, r8d
    rcx = t141;

    // 0x140175e2b: mov rbx, rcx
    rbx = v5491;

    // 0x140175e3c: mov r9, r14
    r9 = v5174;

    // 0x140175e3f: xor r9, rdi
    r9 = t142;

    // 0x140175e42: imul r9, rdi
    r9 = t143;

    // 0x140175e46: mov rcx, r9
    rcx = v5522;

    // 0x140175e49: shr rcx, 0x3c
    rcx = t144;

    // 0x140175e4d: mov r8, r9
    r8 = v5522;

    // 0x140175e50: shr r8, 0x20
    r8 = t145;

    // 0x140175e54: shr r8, cl
    r8 = t146;

    // 0x140175e57: xor r8, r9
    r8 = t147;

    // 0x140175e5a: imul r8, rdi
    r8 = t148;

    // 0x140175e5e: xor r8, rdx
    r8 = t149;

    // 0x140175e61: sub r8, rsi
    r8 = t150;

    // 0x140175e64: sub r8, rax
    r8 = t151;

    // 0x140175e71: add r15, r8
    r15 = t152;

    // 0x140175e74: imul r15, rbx
    r15 = t153;

    // 0x140175e85: mov r14, r11
    r14 = v4564;

    // 0x140175e88: seta r10b
    r10 = t154;

    // 0x140175e96: mov r12, r13
    r12 = v3523;

    // 0x140175e99: mov rdi, r13
    rdi = v3523;

    // 0x140175e9c: xor rdi, rdx
    rdi = v5613;

    // 0x140175ea3: mov rcx, rdi
    rcx = v5626;

    // 0x140175eaa: mov r13, rdi
    r13 = v5626;

    // 0x140175ebe: mov r8, qword ptr [rbp - 0x30]
    r8 = v4332;

    // 0x140175ec2: mov r9, qword ptr [rbp - 0x28]
    r9 = v4213;

    // 0x140175edb: mov r8, r12
    r8 = v5615;

    // 0x140175ede: xor r8, rdi
    r8 = v5683;

    // 0x140175ee5: mov rcx, r8
    rcx = v5694;

    // 0x140175eec: mov rdx, r8
    rdx = v5694;

    // 0x140175f0a: mov r8, r12
    r8 = v5615;

    // 0x140175f0d: xor r8, rdi
    r8 = v5741;

    // 0x140175f14: mov rcx, r8
    rcx = v5752;

    // 0x140175f1b: mov r9, r8
    r9 = v5752;

    // 0x140175f4f: lea rdx, [rax + r15]
    rdx = t155;

    // 0x140175f53: add rdx, rsi
    rdx = t156;

    // 0x140175f60: sub rdi, rdx
    rdi = t157;

    // 0x140175f6b: imul rdi, r9
    rdi = v5838;

    // 0x140175f80: mov r11, r12
    r11 = v5615;

    // 0x140175f87: xor r11, r9
    r11 = v5872;

    // 0x140175f8e: mov rcx, r11
    rcx = v5894;

    // 0x140175f95: mov rbx, r11
    rbx = v5894;

    // 0x140175f9c: shr rbx, cl
    rbx = v5909;

    // 0x140175fc0: mov rbx, r9
    rbx = v5965;

    // 0x140175fcd: mov r10, r12
    r10 = v5615;

    // 0x140175fd0: xor r10, r9
    r10 = v5969;

    // 0x140175fd7: mov rcx, r10
    rcx = v5980;

    // 0x140175fde: mov r11, r10
    r11 = v5980;

    // 0x140175ffc: sub r11, rsi
    r11 = t158;

    // 0x140175fff: sub r11, rax
    r11 = t159;

    // 0x140176002: sub r11, r15
    r11 = t160;

    // 0x140176005: sub r11, rdi
    r11 = t161;

    // 0x140176012: add rax, r11
    rax = t162;

    // 0x140176015: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3401;

    // 0x140176019: add rdx, rcx
    rdx = t163;

    // 0x14017601c: add rdx, rdi
    rdx = t164;

    // 0x140176029: add rsi, rdx
    rsi = t165;

    // 0x140176030: add rsi, rax
    rsi = v6109;

    // 0x140176061: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4834;

    // 0x140176065: imul r15, rdx
    r15 = v6168;

    // 0x140176069: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3431;

    // 0x14017606d: sub rsi, r11
    rsi = t166;

    // 0x140176070: mov rax, qword ptr [rbp - 0x48]
    rax = v3692;

    // 0x140176077: sub rsi, rax
    rsi = t167;

    // 0x140176084: add rax, rsi
    rax = t168;

    // 0x14017608b: mov rax, rcx
    rax = v6089;

    // 0x14017609f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5462;

    // 0x1401760a3: imul rcx, rbx
    rcx = v6243;

    // 0x1401760bb: mov rax, qword ptr [rbp - 0x30]
    rax = v5846;

    // 0x1401760bf: imul rdi, rax
    rdi = v6278;

    // 0x1401760cd: imul rcx, qword ptr [rbp - 0x20]
    rcx = t169;

    // 0x1401760dc: add r13, rcx
    r13 = t170;

    // 0x1401760df: imul r13, rdx
    r13 = v6300;

    // 0x1401760e3: sub rcx, r13
    rcx = t171;

    // 0x1401760f0: add r12, rcx
    r12 = t172;

    // 0x1401760f3: mov r9, qword ptr [rbp - 0x80]
    r9 = v5051;

    // 0x1401760fb: sub rcx, r12
    rcx = v6312;

    // 0x140176108: add r14, rcx
    r14 = t173;

    // 0x14017610b: imul r14, rbx
    r14 = v6346;

    // 0x14017610f: sub rcx, r14
    rcx = t174;

    // 0x14017611c: add r10, rcx
    r10 = t175;

    // 0x14017611f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5491;

    // 0x140176123: imul r10, rdx
    r10 = t176;

    // 0x140176127: sub rcx, r10
    rcx = t177;

    // 0x140176134: add r8, rcx
    r8 = t178;

    // 0x140176137: imul r8, rax
    r8 = v6392;

    // 0x14017613b: or rax, rbx
    rax = v6286;

    // 0x14017613e: or rax, r9
    rax = v6404;

    // 0x140176141: or rax, rdx
    rax = t179;

    // 0x140176158: or rax, qword ptr [rbp - 0x10]
    rax = v6418;

    // 0x14017615c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6212;

    // 0x140176160: imul rdx, rax
    rdx = t180;

    // 0x140176164: add rbx, rdx
    rbx = t181;

    // 0x140176167: mov r9, qword ptr [rbp - 0x90]
    r9 = v3249;

    // 0x14017616e: mov rdx, qword ptr [rbp - 8]
    rdx = v6121;

    // 0x140176183: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2822;

    // 0x1401761a7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4834;

    // 0x1401761ab: imul r15, rsi
    r15 = v6528;

    // 0x1401761af: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3510;

    // 0x1401761b6: sub rdx, r11
    rdx = t182;

    // 0x1401761b9: sub rdx, r15
    rdx = t183;

    // 0x1401761c6: add rbx, rdx
    rbx = t184;

    // 0x1401761d9: imul rbx, rax
    rbx = t185;

    // 0x1401761dd: add r11, rbx
    r11 = t186;

    // 0x1401761e7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3455;

    // 0x1401761ee: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3795;

    // 0x1401761f5: sub rdx, r11
    rdx = t187;

    // 0x1401761f8: imul rdx, rsi
    rdx = v6615;

    // 0x1401761fc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5615;

    // 0x140176200: sub rbx, r11
    rbx = t188;

    // 0x140176203: add r11, rdx
    r11 = t189;

    // 0x140176206: sub rbx, rdx
    rbx = t190;

    // 0x140176209: imul rbx, rax
    rbx = t191;

    // 0x14017620d: add rbx, r11
    rbx = t192;

    // 0x140176217: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3525;

    // 0x14017621e: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3538;

    // 0x140176225: sub r15, rbx
    r15 = t193;

    // 0x140176228: imul r15, rax
    r15 = t194;

    // 0x14017622c: add r15, rbx
    r15 = t195;

    // 0x140176236: mov rax, qword ptr [rbp - 0x60]
    rax = v3551;

    // 0x140176248: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3401;

    // 0x14017624c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3692;

    // 0x140176275: imul rax, qword ptr [rbp - 0x20]
    rax = t196;

    // 0x14017627a: sub rcx, r8
    rcx = t197;

    // 0x140176287: add rdi, rcx
    rdi = t198;

    // 0x14017628f: add rax, rdx
    rax = t199;

    // 0x140176292: add rax, r13
    rax = t200;

    // 0x140176295: add rax, r12
    rax = v6817;

    // 0x140176298: add rax, r14
    rax = t201;

    // 0x14017629b: add rax, r10
    rax = t202;

    // 0x14017629e: add rax, r8
    rax = t203;

    // 0x1401762a1: add rax, rdi
    rax = v6849;

    // 0x1401762ae: add rcx, rax
    rcx = t204;

    // 0x1401762b1: add rcx, qword ptr [rbp - 8]
    rcx = t205;

    // 0x1401762b5: mov r12, r9
    r12 = v6472;

    // 0x1401762bf: pop rbp
    rbp = v2057;

    // 0x1409f5b8e: mov rbp, rsp
    rbp = v6898;

    // 0x1409f5b98: mov r14, qword ptr [r12 + 0x198]
    r14 = v6721;

    // 0x1409f5bbf: mov rbx, rdx
    rbx = v6948;

    // 0x1409f5bdc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1409f5c01: imul rcx, rdi
    rcx = v7003;

    // 0x1409f5c05: mov r11, rdi
    r11 = v6980;

    // 0x1409f5c39: mov r9, rdi
    r9 = v7075;

    // 0x1409f5c60: mov r15, r9
    r15 = v7077;

    // 0x1409f5c71: add rax, rdi
    rax = v7150;

    // 0x1409f5c8e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6657;

    // 0x1409f5c96: add rsi, rcx
    rsi = v7185;

    // 0x1409f5ca0: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1409f5ca8: add rsi, rcx
    rsi = v7206;

    // 0x1409f5cb2: add rcx, qword ptr [r12 + 0x170]
    rcx = v6692;

    // 0x1409f5cc1: mov rcx, qword ptr [r12]
    rcx = v6474;

    // 0x1409f5ccc: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1409f5cd5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6464;

    // 0x1409f5ce7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1409f5cf0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1409f5cff: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1409f5d07: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v6592;

    // 0x1409f5d16: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1409f5d34: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1409f5d62: add rax, r8
    rax = t206;

    // 0x1409f5d6c: mov r8, rsi
    r8 = v7410;

    // 0x1409f5d6f: sub r8, rax
    r8 = t207;

    // 0x1409f5d7c: add r9, r8
    r9 = t208;

    // 0x1409f5d7f: imul r9, r11
    r9 = v7424;

    // 0x1409f5d83: add r9, rax
    r9 = t209;

    // 0x1409f5da5: mov r8, rsi
    r8 = v7457;

    // 0x1409f5db8: mov r8, rbx
    r8 = v6950;

    // 0x1409f5dbb: or r8, r15
    r8 = v7118;

    // 0x1409f5dc5: add rax, r9
    rax = v7498;

    // 0x1409f5de3: mov r9, rsi
    r9 = v7457;

    // 0x1409f5dfd: add rax, r10
    rax = v7560;

    // 0x1409f5e1a: mov r9, rsi
    r9 = v7457;

    // 0x1409f5e34: add rdi, r10
    rdi = v7619;

    // 0x1409f5e44: mov r9, rsi
    r9 = v7457;

    // 0x1409f5e5e: add rbx, r10
    rbx = v7668;

    // 0x1409f5e89: add r10, r9
    r10 = v7726;

    // 0x1409f5ead: mov rbx, rcx
    rbx = v7764;

    // 0x1409f5eba: mov r10, r11
    r10 = v7446;

    // 0x1409f5ebd: mov r9, r11
    r9 = v7446;

    // 0x1409f5ec0: xor r9, r8
    r9 = v7774;

    // 0x1409f5ec7: mov rcx, r9
    rcx = v7787;

    // 0x1409f5ece: mov r11, r9
    r11 = v7787;

    // 0x1409f5ee9: mov rbx, r11
    rbx = v7842;

    // 0x1409f5ef6: mov r8, r10
    r8 = v7776;

    // 0x1409f5ef9: mov r15, r10
    r15 = v7776;

    // 0x1409f5efc: xor r8, rsi
    r8 = v7848;

    // 0x1409f5f03: mov rcx, r8
    rcx = v7861;

    // 0x1409f5f0a: mov r9, r8
    r9 = v7861;

    // 0x1409f5f21: mov r11, r15
    r11 = v7852;

    // 0x1409f5f24: xor r11, r10
    r11 = v7897;

    // 0x1409f5f2b: mov rcx, r11
    rcx = v7908;

    // 0x1409f5f32: mov r8, r11
    r8 = v7908;

    // 0x1409f5f54: mov r10, r15
    r10 = v7852;

    // 0x1409f5f57: xor r10, rsi
    r10 = v7959;

    // 0x1409f5f5e: mov rcx, r10
    rcx = v7970;

    // 0x1409f5f65: mov r11, r10
    r11 = v7970;

    // 0x1409f5fce: mov r8, r15
    r8 = v7852;

    // 0x1409f5fd1: mov r11, r15
    r11 = v7852;

    // 0x1409f5fd4: xor r11, r10
    r11 = v8103;

    // 0x1409f5fdb: mov rcx, r11
    rcx = v8116;

    // 0x1409f5fe2: mov r15, r11
    r15 = v8116;

    // 0x1409f600a: mov r15, r9
    r15 = v8180;

    // 0x1409f6017: mov r11, r8
    r11 = v8105;

    // 0x1409f601a: xor r11, r10
    r11 = v8184;

    // 0x1409f6021: mov rcx, r11
    rcx = v8195;

    // 0x1409f6028: mov r9, r11
    r9 = v8195;

    // 0x1409f6062: mov r11, r8
    r11 = v8105;

    // 0x1409f6065: xor r11, r10
    r11 = v8277;

    // 0x1409f606c: mov rcx, r11
    rcx = v8288;

    // 0x1409f6073: mov rax, r11
    rax = v8288;

    // 0x1409f6091: mov r11, r8
    r11 = v8105;

    // 0x1409f6094: xor r11, r10
    r11 = v8335;

    // 0x1409f609b: mov rcx, r11
    rcx = v8346;

    // 0x1409f60a2: mov rbx, r11
    rbx = v8346;

    // 0x1409f60de: or rcx, rdx
    rcx = v8377;

    // 0x1409f60ee: mov r10, r8
    r10 = v8105;

    // 0x1409f60f8: xor r10, r9
    r10 = v8453;

    // 0x1409f60ff: mov rcx, r10
    rcx = v8475;

    // 0x1409f6106: mov r11, r10
    r11 = v8475;

    // 0x1409f6135: mov r11, rcx
    r11 = v8546;

    // 0x1409f6149: mov r10, r8
    r10 = v8105;

    // 0x1409f614c: xor r10, r9
    r10 = v8566;

    // 0x1409f6153: mov rcx, r10
    rcx = v8577;

    // 0x1409f615a: mov r8, r10
    r8 = v8577;

    // 0x1409f6175: mov rcx, r8
    rcx = v8617;

    // 0x1409f6178: sub rcx, rsi
    rcx = v8635;

    // 0x1409f6188: imul rax, r11
    rax = v8647;

    // 0x1409f618c: add rax, rsi
    rax = v8655;

    // 0x1409f6199: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7285;

    // 0x1409f619d: mov r10, rsi
    r10 = v8669;

    // 0x1409f61a7: mov rcx, r10
    rcx = v8680;

    // 0x1409f61ae: mov r11, r10
    r11 = v8680;

    // 0x1409f61c2: mov r15, rsi
    r15 = v8669;

    // 0x1409f61c5: mov r8, rsi
    r8 = v8669;

    // 0x1409f61cf: mov rcx, r15
    rcx = v8722;

    // 0x1409f61d6: mov rsi, r15
    rsi = v8722;

    // 0x1409f61fe: mov r14, qword ptr [rbp - 0x10]
    r14 = v6980;

    // 0x1409f6219: imul r10, rcx
    r10 = v8821;

    // 0x1409f6243: mov rbx, r8
    rbx = v8713;

    // 0x1409f624d: mov rcx, rbx
    rcx = v8880;

    // 0x1409f6254: mov r15, rbx
    r15 = v8880;

    // 0x1409f625b: shr r15, cl
    r15 = v8895;

    // 0x1409f628b: mov r15, r8
    r15 = v8713;

    // 0x1409f6295: mov rcx, r15
    rcx = v8967;

    // 0x1409f62a3: mov r12, r15
    r12 = v8967;

    // 0x1409f62f3: mov r9, r8
    r9 = v8713;

    // 0x1409f62fd: mov rcx, r9
    rcx = v9101;

    // 0x1409f6304: mov r8, r9
    r8 = v9101;

    // 0x1409f6311: mov rbx, rdx
    rbx = v9130;

    // 0x1409f6329: mov rsi, r8
    rsi = v9161;

    // 0x1409f633c: mov r15, qword ptr [rbp - 0x58]
    r15 = v7380;

    // 0x1409f6340: mov r11, r15
    r11 = v9199;

    // 0x1409f6343: xor r11, r9
    r11 = v9197;

    // 0x1409f634a: mov rcx, r11
    rcx = v9210;

    // 0x1409f6351: mov rdi, r11
    rdi = v9210;

    // 0x1409f636c: lea rcx, [r10 + rdx]
    rcx = v8829;

    // 0x1409f6398: mov rbx, r15
    rbx = v9199;

    // 0x1409f639b: xor rbx, r9
    rbx = v9295;

    // 0x1409f63a2: mov rcx, rbx
    rcx = v9306;

    // 0x1409f63a9: mov r11, rbx
    r11 = v9306;

    // 0x1409f63c7: mov rbx, r15
    rbx = v9199;

    // 0x1409f63ca: mov r14, r15
    r14 = v9199;

    // 0x1409f63cd: xor rbx, r9
    rbx = v9353;

    // 0x1409f63d4: mov rcx, rbx
    rcx = v9366;

    // 0x1409f63db: mov r15, rbx
    r15 = v9366;

    // 0x1409f6409: mov r8, qword ptr [rbp - 0x60]
    r8 = v6920;

    // 0x1409f6410: mov r12, qword ptr [rbp - 0x18]
    r12 = v7077;

    // 0x1409f6423: or rdi, rcx
    rdi = v9397;

    // 0x1409f6433: mov r9, r14
    r9 = v9357;

    // 0x1409f6436: xor r9, rdi
    r9 = v9470;

    // 0x1409f643d: mov rcx, r9
    rcx = v9481;

    // 0x1409f6444: mov r15, r9
    r15 = v9481;

    // 0x1409f6458: mov r8, qword ptr [rbp - 0x40]
    r8 = v7676;

    // 0x1409f646e: mov r13, r12
    r13 = v9435;

    // 0x1409f649b: mov r8, r14
    r8 = v9357;

    // 0x1409f649e: xor r8, rdi
    r8 = v9573;

    // 0x1409f64a5: mov rcx, r8
    rcx = v9584;

    // 0x1409f64ac: mov r9, r8
    r9 = v9584;

    // 0x1409f64c4: mov r8, r9
    r8 = v9624;

    // 0x1409f64ca: mov r15, rax
    r15 = v8659;

    // 0x1409f64d0: sub r8, rdx
    r8 = v9654;

    // 0x1409f64d3: sub r8, rsi
    r8 = v9662;

    // 0x1409f64e0: mov rax, qword ptr [rbp - 0x78]
    rax = v7298;

    // 0x1409f64e4: mov r11, rax
    r11 = v9680;

    // 0x1409f64e7: xor r11, r9
    r11 = t210;

    // 0x1409f64ea: imul r11, r9
    r11 = t211;

    // 0x1409f64ee: mov rcx, r11
    rcx = v9691;

    // 0x1409f64f1: shr rcx, 0x3c
    rcx = t212;

    // 0x1409f64f5: mov rdi, r11
    rdi = v9691;

    // 0x1409f64f8: shr rdi, 0x20
    rdi = t213;

    // 0x1409f64fc: shr rdi, cl
    rdi = t214;

    // 0x1409f650c: xor rdi, r11
    rdi = t215;

    // 0x1409f650f: imul rdi, r9
    rdi = t216;

    // 0x1409f651d: mov r9, rax
    r9 = v9680;

    // 0x1409f6520: xor r9, r8
    r9 = t217;

    // 0x1409f6523: imul r9, r8
    r9 = t218;

    // 0x1409f6527: mov rcx, r9
    rcx = v9752;

    // 0x1409f652a: shr rcx, 0x3c
    rcx = t219;

    // 0x1409f652e: mov r11, r9
    r11 = v9752;

    // 0x1409f6531: shr r11, 0x20
    r11 = t220;

    // 0x1409f6535: shr r11, cl
    r11 = t221;

    // 0x1409f6538: xor r11, r9
    r11 = t222;

    // 0x1409f653b: imul r11, r8
    r11 = t223;

    // 0x1409f653f: xor rdi, r11
    rdi = t224;

    // 0x1409f654c: mov r9, rax
    r9 = v9680;

    // 0x1409f654f: xor r9, r8
    r9 = t225;

    // 0x1409f6552: imul r9, r8
    r9 = t226;

    // 0x1409f6556: mov rcx, r9
    rcx = v9810;

    // 0x1409f6559: shr rcx, 0x3c
    rcx = t227;

    // 0x1409f655d: mov r14, r9
    r14 = v9810;

    // 0x1409f6560: shr r14, 0x20
    r14 = t228;

    // 0x1409f6564: shr r14, cl
    r14 = t229;

    // 0x1409f6571: xor rcx, rdi
    rcx = t230;

    // 0x1409f6574: xor r14, r9
    r14 = t231;

    // 0x1409f6577: imul r14, r8
    r14 = t232;

    // 0x1409f657b: xor r14, r11
    r14 = t233;

    // 0x1409f6588: xor rdi, r14
    rdi = t234;

    // 0x1409f658b: or rdi, rcx
    rdi = t235;

    // 0x1409f6598: mov r9, rax
    r9 = v9680;

    // 0x1409f659b: xor r9, r8
    r9 = t236;

    // 0x1409f659e: imul r9, r8
    r9 = t237;

    // 0x1409f65a2: mov rcx, r9
    rcx = v9893;

    // 0x1409f65a5: shr rcx, 0x3c
    rcx = t238;

    // 0x1409f65a9: mov r14, r9
    r14 = v9893;

    // 0x1409f65ac: shr r14, 0x20
    r14 = t239;

    // 0x1409f65b0: shr r14, cl
    r14 = t240;

    // 0x1409f65b3: xor r14, r9
    r14 = t241;

    // 0x1409f65b6: imul r14, r8
    r14 = t242;

    // 0x1409f65ba: xor r14, r11
    r14 = t243;

    // 0x1409f65c7: xor rcx, r14
    rcx = t244;

    // 0x1409f65d1: or rcx, rdi
    rcx = t245;

    // 0x1409f65d4: sete r8b
    r8 = t246;

    // 0x1409f65d8: mov r9, r8
    r9 = v9967;

    // 0x1409f65e5: xor rax, rdi
    rax = t247;

    // 0x1409f65e8: imul rax, rdi
    rax = t248;

    // 0x1409f65ec: mov rcx, rax
    rcx = v9980;

    // 0x1409f65ef: shr rcx, 0x3c
    rcx = t249;

    // 0x1409f65f3: mov r14, rax
    r14 = v9980;

    // 0x1409f65f6: shr r14, 0x20
    r14 = t250;

    // 0x1409f65fa: shr r14, cl
    r14 = t251;

    // 0x1409f6600: xor r14, rax
    r14 = t252;

    // 0x1409f6603: imul r14, rdi
    r14 = t253;

    // 0x1409f6607: xor r14, r11
    r14 = t254;

    // 0x1409f660e: mov rcx, r14
    rcx = v10027;

    // 0x1409f6611: sub rcx, r15
    rcx = t255;

    // 0x1409f6614: sub rcx, r10
    rcx = t256;

    // 0x1409f6617: sub rcx, rdx
    rcx = v10055;

    // 0x1409f661a: sub rcx, rsi
    rcx = v10063;

    // 0x1409f661d: sub rcx, rbx
    rcx = v10071;

    // 0x1409f662a: add rdx, rcx
    rdx = t257;

    // 0x1409f662d: add r15, qword ptr [rbp - 0x90]
    r15 = t258;

    // 0x1409f6634: add r15, qword ptr [rbp - 0x98]
    r15 = t259;

    // 0x1409f663b: add r15, rsi
    r15 = v10105;

    // 0x1409f663e: add r15, rbx
    r15 = v10113;

    // 0x1409f664b: add rcx, r15
    rcx = t260;

    // 0x1409f6652: add rcx, rdx
    rcx = v10131;

    // 0x1409f6659: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8524;

    // 0x1409f665d: or rdi, qword ptr [rbp - 0x30]
    rdi = v8377;

    // 0x1409f6661: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7259;

    // 0x1409f6665: mov r11, qword ptr [rbp - 0x58]
    r11 = v7380;

    // 0x1409f6669: sub rcx, r11
    rcx = v10171;

    // 0x1409f666c: mov r8, r9
    r8 = v10009;

    // 0x1409f666f: mov rbx, r9
    rbx = v10009;

    // 0x1409f6679: mov r9, qword ptr [rbp - 0x10]
    r9 = v9444;

    // 0x1409f667d: or r8, r9
    r8 = v10198;

    // 0x1409f668b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6948;

    // 0x1409f6696: or rdi, qword ptr [rbp - 0x38]
    rdi = v8415;

    // 0x1409f66b0: mov rax, r8
    rax = v10200;

    // 0x1409f66b3: or rax, r12
    rax = v9566;

    // 0x1409f66ba: mov r8, qword ptr [rbp - 0x68]
    r8 = v9130;

    // 0x1409f66be: or rsi, r8
    rsi = v10297;

    // 0x1409f66c1: or rsi, rax
    rsi = v10279;

    // 0x1409f66d6: mov r10, qword ptr [rbp - 0x80]
    r10 = v6982;

    // 0x1409f66da: mov rax, qword ptr [rbp - 0x50]
    rax = v7272;

    // 0x1409f66de: sub rax, r10
    rax = t261;

    // 0x1409f66e1: sub rax, rcx
    rax = t262;

    // 0x1409f66e4: mov rdi, rax
    rdi = v10338;

    // 0x1409f66f1: add rax, rdi
    rax = t263;

    // 0x1409f6704: or r9, rdx
    r9 = v10218;

    // 0x1409f670b: or r12, rbx
    r12 = v10185;

    // 0x1409f6712: or r14, r12
    r14 = v10394;

    // 0x1409f6715: or r9, r8
    r9 = v10297;

    // 0x1409f6718: or r9, r14
    r9 = v10412;

    // 0x1409f6723: add r10, rax
    r10 = v10368;

    // 0x1409f6726: add rsi, r11
    rsi = v10173;

    // 0x1409f672e: mov r11, qword ptr [rbp - 0x118]
    r11 = v7311;

    // 0x1409f6735: mov edi, r11d
    rdi = t264;

    // 0x1409f6738: and edi, ebx
    rdi = t265;

    // 0x1409f673a: mov eax, r11d
    rax = t266;

    // 0x1409f673d: and eax, 0x286d11
    rax = t267;

    // 0x1409f6742: add eax, eax
    rax = t268;

    // 0x1409f6744: lea ecx, [r11 + 0x686d11]
    rcx = t269;

    // 0x1409f674b: and ecx, ebx
    rcx = t270;

    // 0x1409f674d: neg eax
    rax = t271;

    // 0x1409f674f: lea r8d, [r11 + rax]
    r8 = t272;

    // 0x1409f6753: add r8d, 0x686d11
    r8 = t273;

    // 0x1409f675a: and r8d, ebx
    r8 = t274;

    // 0x1409f675d: mov rax, r11
    rax = v10466;

    // 0x1409f6760: shr rax, 0x17
    rax = t275;

    // 0x1409f6764: mov r9d, eax
    r9 = t276;

    // 0x1409f6767: and r9d, ebx
    r9 = t277;

    // 0x1409f676a: mov r13, r11
    r13 = v10466;

    // 0x1409f676d: shr r13, 0x16
    r13 = t278;

    // 0x1409f6771: and r13d, 0xce081
    r13 = t279;

    // 0x1409f677d: seta dl
    rdx = t280;

    // 0x1409f6782: adc eax, 0x467040
    rax = t281;

    // 0x1409f6787: mov ecx, eax
    rcx = t281;

    // 0x1409f6789: sub ecx, r13d
    rcx = t282;

    // 0x1409f678c: sub ecx, edx
    rcx = t283;

    // 0x1409f678e: mov edi, ecx
    rdi = t283;

    // 0x1409f6790: shl rcx, 0x17
    rcx = t284;

    // 0x1409f6794: or r8, rcx
    r8 = t285;

    // 0x1409f6797: and edi, ebx
    rdi = t286;

    // 0x1409f6799: and eax, ebx
    rax = t287;

    // 0x1409f679b: mov rbx, r11
    rbx = v10466;

    // 0x1409f679e: shr rbx, 0x2e
    rbx = t288;

    // 0x1409f67a2: shr r11, 0x2d
    r11 = t289;

    // 0x1409f67a6: and r11d, 0x8c81
    r11 = t290;

    // 0x1409f67b1: seta cl
    rcx = t291;

    // 0x1409f67be: mov r12, qword ptr [rbp - 0xf8]
    r12 = v7734;

    // 0x1409f67c5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7816;

    // 0x1409f67d2: add r13d, edx
    r13 = t292;

    // 0x1409f67d5: sete dil
    rdi = t293;

    // 0x1409f67d9: and edi, edx
    rdi = t294;

    // 0x1409f67db: or edi, ecx
    rdi = t295;

    // 0x1409f67dd: add edi, r11d
    rdi = t296;

    // 0x1409f67e3: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6883;

    // 0x1409f67ea: mov rax, qword ptr [rbp - 0x18]
    rax = v10143;

    // 0x1409f67f5: adc ebx, 0
    rbx = t297;

    // 0x1409f67fc: sub ebx, edi
    rbx = t298;

    // 0x1409f6808: and rax, r8
    rax = t299;

    // 0x1409f680b: add ebx, 0x24640
    rbx = t300;

    // 0x1409f6811: shl rbx, 0x2e
    rbx = t301;

    // 0x1409f6815: or rax, rbx
    rax = t302;

    // 0x1409f6818: mov r8, qword ptr [rbp - 0x130]
    r8 = v7045;

    // 0x1409f681f: or r8, r14
    r8 = v10858;

    // 0x1409f682c: imul rcx, rax
    rcx = t303;

    // 0x1409f683a: imul rdx, rax
    rdx = t304;

    // 0x1409f683e: add rdx, qword ptr [rbp - 0x70]
    rdx = t305;

    // 0x1409f6842: imul rdx, r8
    rdx = v10879;

    // 0x1409f6846: add rdx, rcx
    rdx = t306;

    // 0x1409f6857: mov r9, qword ptr [rbp - 0x60]
    r9 = v6920;

    // 0x1409f685e: mov rax, qword ptr [rbp - 0x78]
    rax = v7298;

    // 0x1409f6862: sub rax, rdx
    rax = t307;

    // 0x1409f686f: add rsi, rax
    rsi = t308;

    // 0x1409f6872: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9054;

    // 0x1409f6879: mov rax, rbx
    rax = v10941;

    // 0x1409f687c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8856;

    // 0x1409f6886: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8943;

    // 0x1409f688d: mov rcx, r10
    rcx = v10954;

    // 0x1409f6896: mov rax, r10
    rax = v10954;

    // 0x1409f68a7: or rax, qword ptr [rbp - 0x30]
    rax = v10279;

    // 0x1409f68bc: add rdi, rsi
    rdi = v11006;

    // 0x1409f68d0: mov rdi, qword ptr [rbp - 0x138]
    rdi = v7326;

    // 0x1409f68d7: sub rdi, rdx
    rdi = t309;

    // 0x1409f68e4: add rsi, rdi
    rsi = t310;

    // 0x1409f68f9: add rdi, rsi
    rdi = v11072;

    // 0x1409f6903: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7187;

    // 0x1409f690e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7578;

    // 0x1409f6915: add rdx, rdi
    rdx = v11105;

    // 0x1409f691f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7339;

    // 0x1409f6926: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7380;

    // 0x1409f692a: sub rdx, rsi
    rdx = v11126;

    // 0x1409f692d: imul rdx, r8
    rdx = v11130;

    // 0x1409f6931: add rdx, rsi
    rdx = v11138;

    // 0x1409f693b: or rcx, qword ptr [rbp - 0x38]
    rcx = v10958;

    // 0x1409f693f: or rcx, qword ptr [rbp - 0x50]
    rcx = v11161;

    // 0x1409f694d: imul rdx, rcx
    rdx = v11175;

    // 0x1409f696d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7208;

    // 0x1409f6978: add rcx, rdi
    rcx = v11105;

    // 0x1409f698a: add rax, rdi
    rax = v11105;

    // 0x1409f699e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8105;

    // 0x1409f69a5: mov rdi, r10
    rdi = v11256;

    // 0x1409f69a8: xor rdi, rdx
    rdi = v11254;

    // 0x1409f69af: mov rcx, rdi
    rcx = v11267;

    // 0x1409f69b6: mov rsi, rdi
    rsi = v11267;

    // 0x1409f69db: xor r10, r8
    r10 = v11306;

    // 0x1409f69e2: mov rcx, r10
    rcx = v11315;

    // 0x1409f69e9: mov r9, r10
    r9 = v11315;

    // 0x1409f6a28: mov rsi, rdx
    rsi = v11384;

    // 0x1409f6a2e: mov r8, qword ptr [rbp - 0x160]
    r8 = v7365;

    // 0x1409f6a35: lea rdi, [rdx + r8]
    rdi = t311;

    // 0x1409f6a39: and rdi, rcx
    rdi = t312;

    // 0x1409f6a3c: mov r15, qword ptr [rbp - 0x100]
    r15 = v8248;

    // 0x1409f6a47: shr r8, 0x27
    r8 = t313;

    // 0x1409f6a52: adc edx, r8d
    rdx = t314;

    // 0x1409f6a55: shl rdx, 0x27
    rdx = t315;

    // 0x1409f6a63: add rcx, rdx
    rcx = t316;

    // 0x1409f6a66: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7246;

    // 0x1409f6a6d: lea rdx, [rsi + rax]
    rdx = v11468;

    // 0x1409f6a71: sub rdi, rdx
    rdi = t317;

    // 0x1409f6a74: add rcx, rdi
    rcx = t318;

    // 0x1409f6a77: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9161;

    // 0x1409f6a7e: sub rdi, rax
    rdi = v11488;

    // 0x1409f6a81: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8546;

    // 0x1409f6a88: imul rcx, r8
    rcx = v11480;

    // 0x1409f6a8c: sub rdi, rcx
    rdi = t319;

    // 0x1409f6a99: add rax, rdi
    rax = t320;

    // 0x1409f6a9c: add rcx, rdx
    rcx = t321;

    // 0x1409f6a9f: mov r9, qword ptr [rbp - 0x68]
    r9 = v9130;

    // 0x1409f6aa7: add rcx, rax
    rcx = v11522;

    // 0x1409f6ab4: sub rax, rcx
    rax = t322;

    // 0x1409f6ab7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9444;

    // 0x1409f6abf: add rax, rcx
    rax = v11536;

    // 0x1409f6acc: sub rcx, rax
    rcx = t323;

    // 0x1409f6acf: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9566;

    // 0x1409f6ada: add rcx, rax
    rcx = v11560;

    // 0x1409f6ae7: sub rax, rcx
    rax = t324;

    // 0x1409f6af4: add rdx, rcx
    rdx = t325;

    // 0x1409f6af7: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10009;

    // 0x1409f6b02: add rdx, rax
    rdx = v11604;

    // 0x1409f6b0c: mov r10, qword ptr [rbp - 0x108]
    r10 = v8617;

    // 0x1409f6b13: mov r13, qword ptr [rbp - 0x80]
    r13 = v6982;

    // 0x1409f6b2c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9624;

    // 0x1409f6b33: sub rdx, rax
    rdx = v11659;

    // 0x1409f6b36: mov rdi, rdx
    rdi = v11667;

    // 0x1409f6b4a: mov rdi, rsi
    rdi = v11468;

    // 0x1409f6b4d: add rcx, rsi
    rcx = t326;

    // 0x1409f6b50: add rcx, rax
    rcx = v11693;

    // 0x1409f6b53: add rcx, rdx
    rcx = v11701;

    // 0x1409f6b60: sub rsi, rcx
    rsi = t327;

    // 0x1409f6b63: add r10, rdi
    r10 = t328;

    // 0x1409f6b66: add r10, r13
    r10 = t329;

    // 0x1409f6b69: mov rcx, r10
    rcx = v11735;

    // 0x1409f6b6c: add rcx, rax
    rcx = v11743;

    // 0x1409f6b6f: add rcx, rdx
    rcx = v11745;

    // 0x1409f6b7c: add rax, rcx
    rax = t330;

    // 0x1409f6b83: add rax, rsi
    rax = v11763;

    // 0x1409f6ba8: add rax, rdi
    rax = t331;

    // 0x1409f6bab: add rax, qword ptr [rbp - 0x20]
    rax = t332;

    // 0x1409f6bce: add rax, rdx
    rax = v11842;

    // 0x1409f6bd1: imul rax, r8
    rax = v11844;

    // 0x1409f6be5: imul rsi, qword ptr [rbp - 0x110]
    rsi = v11866;

    // 0x1409f6c05: sub rdx, rdi
    rdx = v11884;

    // 0x1409f6c19: sub rdx, r8
    rdx = v11904;

    // 0x1409f6c2d: sub rdx, r9
    rdx = v11926;

    // 0x1409f6c41: add r15, r13
    r15 = v11639;

    // 0x1409f6c4a: add r15, rdi
    r15 = v11986;

    // 0x1409f6c4d: add r15, r8
    r15 = v11994;

    // 0x1409f6c50: add r15, r9
    r15 = v12002;

    // 0x1409f6c53: add r15, r10
    r15 = v12010;

    // 0x1409f6c63: add rax, qword ptr [rbp - 0x18]
    rax = t333;

    // 0x1409f6c67: mov r12, r11
    r12 = v10771;

    // 0x1409f6c71: pop rbp
    rbp = v6893;

    // 0x1403dc41b: mov rsp, r12
    rsp = v12044;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10456;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10448;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10891;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11018;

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
    r9 = v11080;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11107;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11142;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11191;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11212;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11235;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v12102;

    // 0x1401c07ec: mov rsi, r8
    rsi = v12078;

    // 0x1401c07f4: mov r15, rcx
    r15 = v12072;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7339;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v12273;

    // 0x1401c0827: imul r8, rdx
    r8 = t334;

    // 0x1401c082b: mov r13, r8
    r13 = v12283;

    // 0x1401c082e: shr r13, 0x20
    r13 = t335;

    // 0x1401c0832: mov rcx, r8
    rcx = v12283;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t336;

    // 0x1401c0839: shr r13, cl
    r13 = t337;

    // 0x1401c083c: xor r13, r8
    r13 = t338;

    // 0x1401c083f: imul r13, rdx
    r13 = t339;

    // 0x1401c0843: xor r13, rbx
    r13 = t340;

    // 0x1401c0850: imul rcx, r13
    rcx = t341;

    // 0x1401c085e: xor r14, rcx
    r14 = t342;

    // 0x1401c0861: imul r14, rax
    r14 = t343;

    // 0x1401c086f: imul rax, r13
    rax = t344;

    // 0x1401c087a: neg rax
    rax = t345;

    // 0x1401c088b: imul rax, r13
    rax = t346;

    // 0x1401c0896: neg rax
    rax = t347;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t348;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t349;

    // 0x1401c08b8: xor rbp, rax
    rbp = t350;

    // 0x1401c08bb: mov r9, rcx
    r9 = v12365;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t351;

    // 0x1401c08d0: sub rax, r12
    rax = t352;

    // 0x1401c08d3: mov r8, rbp
    r8 = v12400;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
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
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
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
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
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
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001fef2f = t388;
    *(uint8_t*)0x7fff001fef2e = t389;
    *(uint8_t*)0x7fff001fef2d = t390;
    *(uint8_t*)0x7fff001fef2c = t391;
    *(uint8_t*)0x7fff001fef2b = t392;
    *(uint8_t*)0x7fff001fef2a = t393;
    *(uint8_t*)0x7fff001fef29 = t394;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t395;
    *(uint8_t*)0x7fff001fef3e = t396;
    *(uint8_t*)0x7fff001fef3d = t397;
    *(uint8_t*)0x7fff001fef3c = t398;
    *(uint8_t*)0x7fff001fef3b = t399;
    *(uint8_t*)0x7fff001fef3a = t400;
    *(uint8_t*)0x7fff001fef39 = t401;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t402;
    *(uint8_t*)0x7fff001fef46 = t403;
    *(uint8_t*)0x7fff001fef45 = t404;
    *(uint8_t*)0x7fff001fef44 = t405;
    *(uint8_t*)0x7fff001fef43 = t406;
    *(uint8_t*)0x7fff001fef42 = t407;
    *(uint8_t*)0x7fff001fef41 = t408;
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
    *(uint8_t*)0x7fff001fef67 = t409;
    *(uint8_t*)0x7fff001fef66 = t410;
    *(uint8_t*)0x7fff001fef65 = t411;
    *(uint8_t*)0x7fff001fef64 = t412;
    *(uint8_t*)0x7fff001fef63 = t413;
    *(uint8_t*)0x7fff001fef62 = t414;
    *(uint8_t*)0x7fff001fef61 = t415;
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
    *(uint8_t*)0x7fff001fef97 = t416;
    *(uint8_t*)0x7fff001fef96 = t417;
    *(uint8_t*)0x7fff001fef95 = t418;
    *(uint8_t*)0x7fff001fef94 = t419;
    *(uint8_t*)0x7fff001fef93 = t420;
    *(uint8_t*)0x7fff001fef92 = t421;
    *(uint8_t*)0x7fff001fef91 = t422;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t423;
    *(uint8_t*)0x7fff001fef9e = t424;
    *(uint8_t*)0x7fff001fef9d = t425;
    *(uint8_t*)0x7fff001fef9c = t426;
    *(uint8_t*)0x7fff001fef9b = t427;
    *(uint8_t*)0x7fff001fef9a = t428;
    *(uint8_t*)0x7fff001fef99 = t429;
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
    *(uint8_t*)0x7fff001fefb7 = t430;
    *(uint8_t*)0x7fff001fefb6 = t431;
    *(uint8_t*)0x7fff001fefb5 = t432;
    *(uint8_t*)0x7fff001fefb4 = t433;
    *(uint8_t*)0x7fff001fefb3 = t434;
    *(uint8_t*)0x7fff001fefb2 = t435;
    *(uint8_t*)0x7fff001fefb1 = t436;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ad043: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410519ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410519fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141051a10: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1401755a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t409;
    *(uint8_t*)0x7fff001fee36 = t410;
    *(uint8_t*)0x7fff001fee35 = t411;
    *(uint8_t*)0x7fff001fee34 = t412;
    *(uint8_t*)0x7fff001fee33 = t413;
    *(uint8_t*)0x7fff001fee32 = t414;
    *(uint8_t*)0x7fff001fee31 = t415;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401755c0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1401755ed: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4e36380ec408c204;

    // 0x1401755f6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2850;

    // 0x140175607: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2822;

    // 0x14017562b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4cd81132945a2e10;

    // 0x140175634: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2924;

    // 0x140175642: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x140175666: lea r9d, [rdi + rsi]
    *(bytes<0>*)<sym> = t437;

    // 0x14017566d: mov ecx, edi
    *(bytes<0>*)<sym> = t438;

    // 0x14017566f: and ecx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x140175671: add ecx, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x140175673: sub r9d, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x140175684: and edx, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x14017568c: mov ecx, esi
    *(bytes<0>*)<sym> = t443;

    // 0x14017568e: and ecx, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x140175691: and eax, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x140175694: and r9d, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x1401756a8: lea r15d, [r14 + r13]
    *(bytes<0>*)<sym> = t447;

    // 0x1401756ac: and r13d, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x1401756b1: cmp ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x1401756b9: cmp r9d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x1401756bf: add r15d, esi
    *(bytes<0>*)<sym> = t451;

    // 0x1401756c5: and eax, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x1401756c8: sub r15d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1401756cb: sub r15d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x1401756ce: and r11d, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x1401756db: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v3105;

    // 0x1401756f0: and r12d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1401756fe: cmp r13d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x140175705: add r14d, esi
    *(bytes<0>*)<sym> = t465;

    // 0x140175708: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t466;

    // 0x140175719: cmp r11d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x14017571f: add edx, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x140175721: neg edx
    *(bytes<0>*)<sym> = t469;

    // 0x140175723: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t470;

    // 0x14017573c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3401;

    // 0x140175754: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t471;
    *(uint8_t*)0x7fff001fedf6 = t472;
    *(uint8_t*)0x7fff001fedf5 = t473;
    *(uint8_t*)0x7fff001fedf4 = t474;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v3431;

    // 0x140175758: movzx eax, r15b
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x140175763: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t480;
    *(uint8_t*)0x7fff001fed96 = t481;
    *(uint8_t*)0x7fff001fed95 = t482;
    *(uint8_t*)0x7fff001fed94 = t483;
    *(uint8_t*)0x7fff001fed93 = t484;
    *(uint8_t*)0x7fff001fed92 = t485;
    *(uint8_t*)0x7fff001fed91 = t486;
    *(uint64_t*)0x7fff001fed90 = v3455;

    // 0x14017576a: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3249;

    // 0x140175791: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t487;
    *(uint8_t*)0x7fff001fed9e = t488;
    *(uint8_t*)0x7fff001fed9d = t489;
    *(uint8_t*)0x7fff001fed9c = t490;
    *(uint8_t*)0x7fff001fed9b = t491;
    *(uint8_t*)0x7fff001fed9a = t492;
    *(uint8_t*)0x7fff001fed99 = t493;
    *(uint64_t*)0x7fff001fed98 = v3510;

    // 0x1401757a6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t494;
    *(uint8_t*)0x7fff001fed86 = t495;
    *(uint8_t*)0x7fff001fed85 = t496;
    *(uint8_t*)0x7fff001fed84 = t497;
    *(uint8_t*)0x7fff001fed83 = t498;
    *(uint8_t*)0x7fff001fed82 = t499;
    *(uint8_t*)0x7fff001fed81 = t500;
    *(uint64_t*)0x7fff001fed80 = v3525;

    // 0x1401757b4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t501;
    *(uint8_t*)0x7fff001fed8e = t502;
    *(uint8_t*)0x7fff001fed8d = t503;
    *(uint8_t*)0x7fff001fed8c = t504;
    *(uint8_t*)0x7fff001fed8b = t505;
    *(uint8_t*)0x7fff001fed8a = t506;
    *(uint8_t*)0x7fff001fed89 = t507;
    *(uint64_t*)0x7fff001fed88 = v3538;

    // 0x1401757c2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3551;

    // 0x1401757d0: mov qword ptr [rax + r8], rdi
    *(uint8_t*)0x7fff001fed7f = t508;
    *(uint8_t*)0x7fff001fed7e = t509;
    *(uint8_t*)0x7fff001fed7d = t510;
    *(uint8_t*)0x7fff001fed7c = t511;
    *(uint8_t*)0x7fff001fed7b = t512;
    *(uint8_t*)0x7fff001fed7a = t513;
    *(uint8_t*)0x7fff001fed79 = t514;
    *(uint64_t*)0x7fff001fed78 = v3500;

    // 0x140175872: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3692;

    // 0x140175897: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3795;

    // 0x1401758b5: mov qword ptr [rax + rdi], rcx
    *(uint64_t*)0x7fff001fed78 = v3827;

    // 0x14017593c: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed78 = v4004;

    // 0x1401759e8: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4213;

    // 0x140175a55: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4332;

    // 0x140175b74: cmp rbx, rax
    *(bytes<0>*)<sym> = t515;

    // 0x140175b7f: and eax, edx
    *(bytes<0>*)<sym> = t516;

    // 0x140175b84: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t517;
    *(uint8_t*)0x7fff001fee16 = t518;
    *(uint8_t*)0x7fff001fee15 = t519;
    *(uint8_t*)0x7fff001fee14 = t520;
    *(uint8_t*)0x7fff001fee13 = t521;
    *(uint8_t*)0x7fff001fee12 = t522;
    *(uint8_t*)0x7fff001fee11 = t523;
    *(uint64_t*)0x7fff001fee10 = v4689;

    // 0x140175bfa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4834;

    // 0x140175c11: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x600cc3c40cb884f4;

    // 0x140175c56: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6447284d308089da;

    // 0x140175c94: mov dword ptr [rcx + rdi], r8d
    *(uint32_t*)0x7fff001fed78 = 0x1f64d6d2;

    // 0x140175cac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6c38b54a0ea2f291;

    // 0x140175cbf: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5051;

    // 0x140175cf2: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5122;

    // 0x140175e15: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5462;

    // 0x140175e28: and ecx, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x140175e2e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v5491;

    // 0x140175e82: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x34b8d440cab5a1ae;

    // 0x140175ec6: mov qword ptr [rcx + r9], r8
    *(uint64_t*)0x7fff001fed78 = v5657;

    // 0x140175f67: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5846;

    // 0x140175f83: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5615;

    // 0x140175fb9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd3733fa2a4722283;

    // 0x140175fee: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6011;

    // 0x140176033: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t532;
    *(uint8_t*)0x7fff001fee2e = t533;
    *(uint8_t*)0x7fff001fee2d = t534;
    *(uint8_t*)0x7fff001fee2c = t535;
    *(uint8_t*)0x7fff001fee2b = t536;
    *(uint8_t*)0x7fff001fee2a = t537;
    *(uint8_t*)0x7fff001fee29 = t538;
    *(uint64_t*)0x7fff001fee28 = v6121;

    // 0x140176087: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t539;
    *(uint8_t*)0x7fff001fedf6 = t540;
    *(uint8_t*)0x7fff001fedf5 = t541;
    *(uint8_t*)0x7fff001fedf4 = t542;
    *(uint8_t*)0x7fff001fedf3 = t543;
    *(uint8_t*)0x7fff001fedf2 = t544;
    *(uint8_t*)0x7fff001fedf1 = t545;
    *(uint64_t*)0x7fff001fedf0 = v6212;

    // 0x1401760a7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6253;

    // 0x140176172: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v6474;

    // 0x140176175: mov qword ptr [r9 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t553;
    *(uint8_t*)0x7fff001fee76 = t554;
    *(uint8_t*)0x7fff001fee75 = t555;
    *(uint8_t*)0x7fff001fee74 = t556;
    *(uint8_t*)0x7fff001fee73 = t557;
    *(uint8_t*)0x7fff001fee72 = t558;
    *(uint8_t*)0x7fff001fee71 = t559;
    *(uint64_t*)0x7fff001fee70 = v6464;

    // 0x1401761e0: mov qword ptr [r9 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t560;
    *(uint8_t*)0x7fff001fef2e = t561;
    *(uint8_t*)0x7fff001fef2d = t562;
    *(uint8_t*)0x7fff001fef2c = t563;
    *(uint8_t*)0x7fff001fef2b = t564;
    *(uint8_t*)0x7fff001fef2a = t565;
    *(uint8_t*)0x7fff001fef29 = t566;
    *(uint64_t*)0x7fff001fef28 = v6592;

    // 0x140176210: mov qword ptr [r9 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
    *(uint64_t*)0x7fff001fef30 = v6657;

    // 0x14017622f: mov qword ptr [r9 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v6692;

    // 0x140176241: mov qword ptr [r9 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6721;

    // 0x140176264: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6762;

    // 0x1409f5b8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t581;
    *(uint8_t*)0x7fff001fee36 = t582;
    *(uint8_t*)0x7fff001fee35 = t583;
    *(uint8_t*)0x7fff001fee34 = t584;
    *(uint8_t*)0x7fff001fee33 = t585;
    *(uint8_t*)0x7fff001fee32 = t586;
    *(uint8_t*)0x7fff001fee31 = t587;
    *(uint64_t*)0x7fff001fee30 = v6893;

    // 0x1409f5bb9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x44988715a6485327;

    // 0x1409f5bc2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6948;

    // 0x1409f5bd5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x44988715a6485328;

    // 0x1409f5c08: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6980;

    // 0x1409f5c18: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf004fe5129385cf3;

    // 0x1409f5c1f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7045;

    // 0x1409f5c32: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf004fe5129385cf4;

    // 0x1409f5c63: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7077;

    // 0x1409f5c6a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v6982;

    // 0x1409f5c99: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t588;
    *(uint8_t*)0x7fff001fecf6 = t589;
    *(uint8_t*)0x7fff001fecf5 = t590;
    *(uint8_t*)0x7fff001fecf4 = t591;
    *(uint8_t*)0x7fff001fecf3 = t592;
    *(uint8_t*)0x7fff001fecf2 = t593;
    *(uint8_t*)0x7fff001fecf1 = t594;
    *(uint64_t*)0x7fff001fecf0 = v7187;

    // 0x1409f5cab: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t595;
    *(uint8_t*)0x7fff001fece6 = t596;
    *(uint8_t*)0x7fff001fece5 = t597;
    *(uint8_t*)0x7fff001fece4 = t598;
    *(uint8_t*)0x7fff001fece3 = t599;
    *(uint8_t*)0x7fff001fece2 = t600;
    *(uint8_t*)0x7fff001fece1 = t601;
    *(uint64_t*)0x7fff001fece0 = v7208;

    // 0x1409f5cba: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t602;
    *(uint8_t*)0x7fff001fecde = t603;
    *(uint8_t*)0x7fff001fecdd = t604;
    *(uint8_t*)0x7fff001fecdc = t605;
    *(uint8_t*)0x7fff001fecdb = t606;
    *(uint8_t*)0x7fff001fecda = t607;
    *(uint8_t*)0x7fff001fecd9 = t608;
    *(uint64_t*)0x7fff001fecd8 = v7227;

    // 0x1409f5cc5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t609;
    *(uint8_t*)0x7fff001feda6 = t610;
    *(uint8_t*)0x7fff001feda5 = t611;
    *(uint8_t*)0x7fff001feda4 = t612;
    *(uint8_t*)0x7fff001feda3 = t613;
    *(uint8_t*)0x7fff001feda2 = t614;
    *(uint8_t*)0x7fff001feda1 = t615;
    *(uint64_t*)0x7fff001feda0 = v7246;

    // 0x1409f5cd1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t616;
    *(uint8_t*)0x7fff001fedee = t617;
    *(uint8_t*)0x7fff001feded = t618;
    *(uint8_t*)0x7fff001fedec = t619;
    *(uint8_t*)0x7fff001fedeb = t620;
    *(uint8_t*)0x7fff001fedea = t621;
    *(uint8_t*)0x7fff001fede9 = t622;
    *(uint64_t*)0x7fff001fede8 = v7259;

    // 0x1409f5cda: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t623;
    *(uint8_t*)0x7fff001fede6 = t624;
    *(uint8_t*)0x7fff001fede5 = t625;
    *(uint8_t*)0x7fff001fede4 = t626;
    *(uint8_t*)0x7fff001fede3 = t627;
    *(uint8_t*)0x7fff001fede2 = t628;
    *(uint8_t*)0x7fff001fede1 = t629;
    *(uint64_t*)0x7fff001fede0 = v7272;

    // 0x1409f5ce3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v7285;

    // 0x1409f5cec: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t630;
    *(uint8_t*)0x7fff001fedbe = t631;
    *(uint8_t*)0x7fff001fedbd = t632;
    *(uint8_t*)0x7fff001fedbc = t633;
    *(uint8_t*)0x7fff001fedbb = t634;
    *(uint8_t*)0x7fff001fedba = t635;
    *(uint8_t*)0x7fff001fedb9 = t636;
    *(uint64_t*)0x7fff001fedb8 = v7298;

    // 0x1409f5cf8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t637;
    *(uint8_t*)0x7fff001fed1e = t638;
    *(uint8_t*)0x7fff001fed1d = t639;
    *(uint8_t*)0x7fff001fed1c = t640;
    *(uint8_t*)0x7fff001fed1b = t641;
    *(uint8_t*)0x7fff001fed1a = t642;
    *(uint8_t*)0x7fff001fed19 = t643;
    *(uint64_t*)0x7fff001fed18 = v7311;

    // 0x1409f5d0f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t644;
    *(uint8_t*)0x7fff001fecfe = t645;
    *(uint8_t*)0x7fff001fecfd = t646;
    *(uint8_t*)0x7fff001fecfc = t647;
    *(uint8_t*)0x7fff001fecfb = t648;
    *(uint8_t*)0x7fff001fecfa = t649;
    *(uint8_t*)0x7fff001fecf9 = t650;
    *(uint64_t*)0x7fff001fecf8 = v7326;

    // 0x1409f5d1e: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t651;
    *(uint8_t*)0x7fff001fed0e = t652;
    *(uint8_t*)0x7fff001fed0d = t653;
    *(uint8_t*)0x7fff001fed0c = t654;
    *(uint8_t*)0x7fff001fed0b = t655;
    *(uint8_t*)0x7fff001fed0a = t656;
    *(uint8_t*)0x7fff001fed09 = t657;
    *(uint64_t*)0x7fff001fed08 = v7339;

    // 0x1409f5d2d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7352;

    // 0x1409f5d3c: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t658;
    *(uint8_t*)0x7fff001fecd6 = t659;
    *(uint8_t*)0x7fff001fecd5 = t660;
    *(uint8_t*)0x7fff001fecd4 = t661;
    *(uint8_t*)0x7fff001fecd3 = t662;
    *(uint8_t*)0x7fff001fecd2 = t663;
    *(uint8_t*)0x7fff001fecd1 = t664;
    *(uint64_t*)0x7fff001fecd0 = v7365;

    // 0x1409f5d51: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7380;

    // 0x1409f5dd2: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001ff03f = t651;
    *(uint8_t*)0x7fff001ff03e = t652;
    *(uint8_t*)0x7fff001ff03d = t653;
    *(uint8_t*)0x7fff001ff03c = t654;
    *(uint8_t*)0x7fff001ff03b = t655;
    *(uint8_t*)0x7fff001ff03a = t656;
    *(uint8_t*)0x7fff001ff039 = t657;
    *(uint64_t*)0x7fff001ff038 = v7339;

    // 0x1409f5e61: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7676;

    // 0x1409f5e8c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x9d;
    *(uint8_t*)0x7fff001fed3e = 0x89;
    *(uint8_t*)0x7fff001fed3d = 0xc4;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x75;
    *(uint8_t*)0x7fff001fed3a = 0x96;
    *(uint8_t*)0x7fff001fed39 = 0x15;
    *(uint64_t*)0x7fff001fed38 = v7734;

    // 0x1409f5edb: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1c;
    *(uint8_t*)0x7fff001fed41 = 0x7;
    *(uint64_t*)0x7fff001fed40 = v7816;

    // 0x1409f5fa2: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x668a0;

    // 0x1409f5fa8: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xc0;
    *(uint8_t*)0x7fff001fed16 = 0x78;
    *(uint8_t*)0x7fff001fed15 = 0x31;
    *(uint8_t*)0x7fff001fed14 = 0xbd;
    *(uint8_t*)0x7fff001fed13 = 0x3f;
    *(uint8_t*)0x7fff001fed12 = 0xab;
    *(uint8_t*)0x7fff001fed11 = 0xa2;
    *(uint64_t*)0x7fff001fed10 = v8059;

    // 0x1409f6003: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x276ae57344ce0c02;

    // 0x1409f603c: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7578;

    // 0x1409f6043: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v7578;

    // 0x1409f604a: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8248;

    // 0x1409f60b9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8377;

    // 0x1409f60d4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8415;

    // 0x1409f60f1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8105;

    // 0x1409f6127: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8524;

    // 0x1409f6138: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8546;

    // 0x1409f616e: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x83;
    *(uint8_t*)0x7fff001fed2e = 0xe0;
    *(uint8_t*)0x7fff001fed2d = 0x6e;
    *(uint8_t*)0x7fff001fed2c = 0xc0;
    *(uint8_t*)0x7fff001fed2b = 0x52;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v8617;

    // 0x1409f61ee: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x9f;
    *(uint8_t*)0x7fff001fedd6 = 0xb2;
    *(uint8_t*)0x7fff001fedd5 = 0x75;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0xc1;
    *(uint8_t*)0x7fff001fedd2 = 0xae;
    *(uint8_t*)0x7fff001fedd1 = 0x10;
    *(uint64_t*)0x7fff001fedd0 = v6920;

    // 0x1409f61f8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x1409f6205: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8801;

    // 0x1409f6232: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8856;

    // 0x1409f627a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8943;

    // 0x1409f629c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v6883;

    // 0x1409f62b7: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v7578;

    // 0x1409f62d7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9054;

    // 0x1409f6314: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9130;

    // 0x1409f6322: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x91;
    *(uint8_t*)0x7fff001fed5e = 0xfb;
    *(uint8_t*)0x7fff001fed5d = 0x41;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xa2;
    *(uint8_t*)0x7fff001fed5a = 0xe2;
    *(uint8_t*)0x7fff001fed59 = 0x3c;
    *(uint64_t*)0x7fff001fed58 = v9161;

    // 0x1409f6370: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x14;
    *(uint8_t*)0x7fff001fed9e = 0x44;
    *(uint8_t*)0x7fff001fed9d = 0x1c;
    *(uint8_t*)0x7fff001fed9c = 0x6c;
    *(uint8_t*)0x7fff001fed9b = 0x34;
    *(uint8_t*)0x7fff001fed9a = 0x6f;
    *(uint8_t*)0x7fff001fed99 = 0xac;
    *(uint64_t*)0x7fff001fed98 = v9253;

    // 0x1409f641b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9444;

    // 0x1409f6460: mov dword ptr [rcx + r8], r13d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x6;
    *(uint8_t*)0x7fff001ff021 = 0x68;
    *(uint8_t*)0x7fff001ff020 = 0xa0;
    *(uint32_t*)0x7fff001ff020 = 0x668a0;

    // 0x1409f647e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f64c0: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xaf;
    *(uint8_t*)0x7fff001fedf6 = 0x40;
    *(uint8_t*)0x7fff001fedf5 = 0x21;
    *(uint8_t*)0x7fff001fedf4 = 0x53;
    *(uint8_t*)0x7fff001fedf3 = 0xdc;
    *(uint8_t*)0x7fff001fedf2 = 0xef;
    *(uint8_t*)0x7fff001fedf1 = 0x20;
    *(uint64_t*)0x7fff001fedf0 = v9624;

    // 0x1409f660a: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t665;
    *(uint8_t*)0x7fff001fee16 = t666;
    *(uint8_t*)0x7fff001fee15 = t667;
    *(uint8_t*)0x7fff001fee14 = t668;
    *(uint8_t*)0x7fff001fee13 = t669;
    *(uint8_t*)0x7fff001fee12 = t670;
    *(uint8_t*)0x7fff001fee11 = t671;
    *(uint64_t*)0x7fff001fee10 = v10027;

    // 0x1409f6655: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t672;
    *(uint8_t*)0x7fff001fee1e = t673;
    *(uint8_t*)0x7fff001fee1d = t674;
    *(uint8_t*)0x7fff001fee1c = t675;
    *(uint8_t*)0x7fff001fee1b = t676;
    *(uint8_t*)0x7fff001fee1a = t677;
    *(uint8_t*)0x7fff001fee19 = t678;
    *(uint64_t*)0x7fff001fee18 = v10143;

    // 0x1409f6672: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10009;

    // 0x1409f66a4: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1409f66a9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9566;

    // 0x1409f66b6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10279;

    // 0x1409f6707: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10376;

    // 0x1409f670e: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10394;

    // 0x1409f671b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10426;

    // 0x1409f6735: mov edi, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x1409f6738: and edi, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x1409f673a: mov eax, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x1409f673d: and eax, 0x286d11
    *(bytes<0>*)<sym> = t681;

    // 0x1409f6742: add eax, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1409f6744: lea ecx, [r11 + 0x686d11]
    *(bytes<0>*)<sym> = t683;

    // 0x1409f674b: and ecx, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x1409f674d: neg eax
    *(bytes<0>*)<sym> = t685;

    // 0x1409f674f: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t686;

    // 0x1409f6753: add r8d, 0x686d11
    *(bytes<0>*)<sym> = t687;

    // 0x1409f675a: and r8d, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x1409f6764: mov r9d, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1409f6767: and r9d, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x1409f6771: and r13d, 0xce081
    *(bytes<0>*)<sym> = t691;

    // 0x1409f677a: cmp r8d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1409f6780: cmp ecx, edi
    *(bytes<0>*)<sym> = t693;

    // 0x1409f6782: adc eax, 0x467040
    *(bytes<0>*)<sym> = t694;

    // 0x1409f6789: sub ecx, r13d
    *(bytes<0>*)<sym> = t695;

    // 0x1409f678c: sub ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1409f6797: and edi, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1409f6799: and eax, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x1409f67a6: and r11d, 0x8c81
    *(bytes<0>*)<sym> = t699;

    // 0x1409f67af: cmp edi, eax
    *(bytes<0>*)<sym> = t700;

    // 0x1409f67cc: mov qword ptr [rdi + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v10707;

    // 0x1409f67d2: add r13d, edx
    *(bytes<0>*)<sym> = t701;

    // 0x1409f67d9: and edi, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1409f67db: or edi, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x1409f67dd: add edi, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x1409f67e0: cmp eax, r9d
    *(bytes<0>*)<sym> = t705;

    // 0x1409f67ee: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t706;
    *(uint8_t*)0x7fff001fee46 = t707;
    *(uint8_t*)0x7fff001fee45 = t708;
    *(uint8_t*)0x7fff001fee44 = t709;
    *(uint8_t*)0x7fff001fee43 = t710;
    *(uint8_t*)0x7fff001fee42 = t711;
    *(uint8_t*)0x7fff001fee41 = t712;
    *(uint64_t*)0x7fff001fee40 = v10773;

    // 0x1409f67f1: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10456;

    // 0x1409f67f5: adc ebx, 0
    *(bytes<0>*)<sym> = t713;

    // 0x1409f67f8: mov qword ptr [r11 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0xf9;
    *(uint64_t*)0x7fff001fee70 = v10448;

    // 0x1409f67fc: sub ebx, edi
    *(bytes<0>*)<sym> = t714;

    // 0x1409f680b: add ebx, 0x24640
    *(bytes<0>*)<sym> = t715;

    // 0x1409f6849: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t716;
    *(uint8_t*)0x7fff001fee8e = t717;
    *(uint8_t*)0x7fff001fee8d = t718;
    *(uint8_t*)0x7fff001fee8c = t719;
    *(uint8_t*)0x7fff001fee8b = t720;
    *(uint8_t*)0x7fff001fee8a = t721;
    *(uint8_t*)0x7fff001fee89 = t722;
    *(uint64_t*)0x7fff001fee88 = v10891;

    // 0x1409f68bf: mov qword ptr [r11 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x7;
    *(uint64_t*)0x7fff001fee90 = v11018;

    // 0x1409f68fc: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x68;
    *(uint8_t*)0x7fff001fef2e = 0xde;
    *(uint8_t*)0x7fff001fef2d = 0x36;
    *(uint8_t*)0x7fff001fef2c = 0x13;
    *(uint8_t*)0x7fff001fef2b = 0xdb;
    *(uint8_t*)0x7fff001fef2a = 0x9b;
    *(uint8_t*)0x7fff001fef29 = 0xf6;
    *(uint64_t*)0x7fff001fef28 = v11080;

    // 0x1409f6918: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11107;

    // 0x1409f6934: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t723;
    *(uint8_t*)0x7fff001fef46 = t724;
    *(uint8_t*)0x7fff001fef45 = t725;
    *(uint8_t*)0x7fff001fef44 = t726;
    *(uint8_t*)0x7fff001fef43 = t727;
    *(uint8_t*)0x7fff001fef42 = t728;
    *(uint8_t*)0x7fff001fef41 = t729;
    *(uint64_t*)0x7fff001fef40 = v11142;

    // 0x1409f6966: mov qword ptr [r11 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11191;

    // 0x1409f697b: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11212;

    // 0x1409f698d: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11235;

    // 0x1409f6a4f: cmp rdi, rsi
    *(bytes<0>*)<sym> = t730;

    // 0x1409f6a52: adc edx, r8d
    *(bytes<0>*)<sym> = t731;

    // 0x1409f6b05: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t732;
    *(uint8_t*)0x7fff001fefde = t733;
    *(uint8_t*)0x7fff001fefdd = t734;
    *(uint8_t*)0x7fff001fefdc = t735;
    *(uint8_t*)0x7fff001fefdb = t736;
    *(uint8_t*)0x7fff001fefda = t737;
    *(uint8_t*)0x7fff001fefd9 = t738;
    *(uint64_t*)0x7fff001fefd8 = v11618;

    // 0x1409f6b86: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t739;
    *(uint8_t*)0x7fff001fefe6 = t740;
    *(uint8_t*)0x7fff001fefe5 = t741;
    *(uint8_t*)0x7fff001fefe4 = t742;
    *(uint8_t*)0x7fff001fefe3 = t743;
    *(uint8_t*)0x7fff001fefe2 = t744;
    *(uint8_t*)0x7fff001fefe1 = t745;
    *(uint64_t*)0x7fff001fefe0 = v11775;

    // 0x1409f6b97: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v11794;

    // 0x1409f6baf: mov qword ptr [r11 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t746;
    *(uint8_t*)0x7fff001feff6 = t747;
    *(uint8_t*)0x7fff001feff5 = t748;
    *(uint8_t*)0x7fff001feff4 = t749;
    *(uint8_t*)0x7fff001feff3 = t750;
    *(uint8_t*)0x7fff001feff2 = t751;
    *(uint8_t*)0x7fff001feff1 = t752;
    *(uint64_t*)0x7fff001feff0 = v11817;

    // 0x1403dc41e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1403dc423;

    // 0x1403dc42b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1403dc42f;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t753;
    *(uint8_t*)0x7fff001feff6 = t754;
    *(uint8_t*)0x7fff001feff5 = t755;
    *(uint8_t*)0x7fff001feff4 = t756;
    *(uint8_t*)0x7fff001feff3 = t757;
    *(uint8_t*)0x7fff001feff2 = t758;
    *(uint8_t*)0x7fff001feff1 = t759;
    *(uint64_t*)0x7fff001feff0 = v12108;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x7;
    *(uint64_t*)0x7fff001fefe8 = v12084;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t760;
    *(uint8_t*)0x7fff001fefe6 = t761;
    *(uint8_t*)0x7fff001fefe5 = t762;
    *(uint8_t*)0x7fff001fefe4 = t763;
    *(uint8_t*)0x7fff001fefe3 = t764;
    *(uint8_t*)0x7fff001fefe2 = t765;
    *(uint8_t*)0x7fff001fefe1 = t766;
    *(uint64_t*)0x7fff001fefe0 = v12106;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t767;
    *(uint8_t*)0x7fff001fefde = t768;
    *(uint8_t*)0x7fff001fefdd = t769;
    *(uint8_t*)0x7fff001fefdc = t770;
    *(uint8_t*)0x7fff001fefdb = t771;
    *(uint8_t*)0x7fff001fefda = t772;
    *(uint8_t*)0x7fff001fefd9 = t773;
    *(uint64_t*)0x7fff001fefd8 = v12082;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t774;
    *(uint8_t*)0x7fff001fefd6 = t775;
    *(uint8_t*)0x7fff001fefd5 = t776;
    *(uint8_t*)0x7fff001fefd4 = t777;
    *(uint8_t*)0x7fff001fefd3 = t778;
    *(uint8_t*)0x7fff001fefd2 = t779;
    *(uint8_t*)0x7fff001fefd1 = t780;
    *(uint64_t*)0x7fff001fefd0 = v12092;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t781;
    *(uint8_t*)0x7fff001fefce = t782;
    *(uint8_t*)0x7fff001fefcd = t783;
    *(uint8_t*)0x7fff001fefcc = t784;
    *(uint8_t*)0x7fff001fefcb = t785;
    *(uint8_t*)0x7fff001fefca = t786;
    *(uint8_t*)0x7fff001fefc9 = t787;
    *(uint64_t*)0x7fff001fefc8 = v12124;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t788;
    *(uint8_t*)0x7fff001fefc6 = t789;
    *(uint8_t*)0x7fff001fefc5 = t790;
    *(uint8_t*)0x7fff001fefc4 = t791;
    *(uint8_t*)0x7fff001fefc3 = t792;
    *(uint8_t*)0x7fff001fefc2 = t793;
    *(uint8_t*)0x7fff001fefc1 = t794;
    *(uint64_t*)0x7fff001fefc0 = v12114;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12122;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v12128;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t795;
    *(uint8_t*)0xc7ac146427047829 = t795;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t796;
    *(uint8_t*)0xc7ac146427047829 = t796;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t797;
    *(uint8_t*)0xc7ac146427047829 = t797;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t798;
    *(uint8_t*)0xc7ac146427047829 = t798;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t799;
    *(uint8_t*)0xc7ac146427047829 = t799;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t800;
    *(uint8_t*)0xc7ac146427047829 = t800;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t801;
    *(uint8_t*)0xc7ac146427047829 = t801;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t802;
    *(uint8_t*)0xc7ac146427047829 = t802;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t803;
    *(uint8_t*)0xc7ac146427047829 = t803;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t804;
    *(uint8_t*)0xc7ac146427047829 = t804;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t805;
    *(uint8_t*)0xc7ac146427047829 = t805;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t806;
    *(uint8_t*)0xc7ac146427047829 = t806;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t807;
    *(uint8_t*)0xc7ac146427047829 = t807;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t808;
    *(uint8_t*)0xc7ac146427047829 = t808;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t809;
    *(uint8_t*)0xc7ac146427047829 = t809;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t810;
    *(uint8_t*)0xc7ac146427047829 = t810;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t811;
    *(uint8_t*)0xc7ac146427047829 = t811;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t812;
    *(uint8_t*)0xc7ac146427047829 = t812;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t813;
    *(uint8_t*)0xc7ac146427047829 = t813;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t814;
    *(uint8_t*)0xc7ac146427047829 = t814;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t815;
    *(uint8_t*)0xc7ac146427047829 = t815;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t816;
    *(uint8_t*)0xc7ac146427047829 = t816;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t817;
    *(uint8_t*)0xc7ac146427047829 = t817;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t818;
    *(uint8_t*)0xc7ac146427047829 = t818;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t819;
    *(uint8_t*)0xc7ac146427047829 = t819;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t820;
    *(uint8_t*)0xc7ac146427047829 = t820;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t821;
    *(uint8_t*)0xc7ac146427047829 = t821;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t822;
    *(uint8_t*)0xc7ac146427047829 = t822;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t823;
    *(uint8_t*)0xc7ac146427047829 = t823;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t824;
    *(uint8_t*)0xc7ac146427047829 = t824;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t825;
    *(uint8_t*)0xc7ac146427047829 = t825;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t826;
    *(uint8_t*)0xc7ac146427047829 = t826;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t827;
    *(uint8_t*)0xc7ac146427047829 = t827;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t828;
    *(uint8_t*)0xc7ac146427047829 = t828;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t829;
    *(uint8_t*)0xc7ac146427047829 = t829;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t830;
    *(uint8_t*)0xc7ac146427047829 = t830;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t831;
    *(uint8_t*)0xc7ac146427047829 = t831;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t832;
    *(uint8_t*)0xc7ac146427047829 = t832;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t833;
    *(uint8_t*)0xc7ac146427047829 = t833;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t834;
    *(uint8_t*)0xc7ac146427047829 = t834;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t835;
    *(uint8_t*)0xc7ac146427047829 = t835;
```
