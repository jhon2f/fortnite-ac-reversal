# Devirtualized pseudocode — chain driver_1404271c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404271c9` |
| seed | `0x9f32da53d244b171` |
| insns_emulated | `4000` |
| expected_insns | `1539` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25886` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1475 |
| raw mem_writes | 6195 |
| stmts after lifting | 3026 |
| constant-only writes before fold | 1527 |
| constant-only writes after fold  | 1527 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 882 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25888
```

## CSE common sub-expressions

```
    t1 = (v3412 * v3065)
    t2 = zext<?>(v3418)
    t3 = zext<?>(v3421)
    t4 = zext<?>(v3429)
    t5 = zext<?>(v3432)
    t6 = zext<?>(v3441)
    t7 = (v3478 >> 0x19)
    t8 = concat(0x0, (((~(v3496) & ~(v3500)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3504)
   t10 = zext<?>(v3509)
   t11 = zext<?>(v3525)
   t12 = (v3526 << 0x19)
   t13 = (v3442 | v3536)
   t14 = zext<?>(v3550)
   t15 = (v3565 >> 0x32)
   t16 = zext<?>(v3582)
   t17 = concat(extract<63:16>(v3583), (extract<15:0>(v3567) + zext<?>(v3576)))
   t18 = concat(0x0, (((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3622 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3626)
   t21 = zext<?>(v3634)
   t22 = zext<?>(v3642)
   t23 = (v3643 << 0x32)
   t24 = (v3543 & v3658)
   t25 = (v3660 | v3651)
   t26 = (v3674 - v3667)
   t27 = concat(extract<63:8>(v3667), 0x0)
   t28 = zext<?>(v3894)
   t29 = zext<?>(v3897)
   t30 = zext<?>(v3905)
   t31 = zext<?>(v3908)
   t32 = zext<?>(v3917)
   t33 = concat(0x0, (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3973)
   t35 = zext<?>(v3992)
   t36 = concat(0x0, ((v4009 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4017)
   t38 = (v4026 << 0x19)
   t39 = (v3918 | v4028)
   t40 = zext<?>(v4051)
   t41 = concat(0x0, (((~(v4069) & ~(v4073)) == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v4089 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4093)
   t44 = zext<?>(v4101)
   t45 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4125)
   t47 = zext<?>(v4133)
   t48 = zext<?>(v4142)
   t49 = (v4143 << 0x32)
   t50 = (v4035 & v4158)
   t51 = (v4160 | v4151)
   t52 = zext<?>(v4191)
   t53 = concat(extract<63:8>(v4192), 0x0)
   t54 = zext<?>(v4201)
   t55 = zext<?>(v4206)
   t56 = concat(extract<63:8>(v4202), -(extract<7:0>((v4194 + v4194))))
   t57 = (v4217 - v4167)
   t58 = concat(extract<63:8>(v4204), 0x0)
   t59 = concat(extract<63:8>(v4202), (-(extract<7:0>((v4194 + v4194))) & 0x1f))
   t60 = concat(0x0, -(zext<?>(v4295)))
   t61 = concat(0x0, (-(zext<?>(v4295)) << 0x5))
   t62 = concat(0x0, ((-(zext<?>(v4295)) << 0x5) | (-(extract<7:0>((v4194 + v4194))) & 0x1f)))
   t63 = (v4358 ^ v4354)
   t64 = (v4360 * v4354)
   t65 = (v4371 >> 0x3c)
   t66 = (v4380 >> 0x20)
   t67 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t68 = (v4389 ^ v4367)
   t69 = (v4406 * v4354)
   t70 = (v4419 ^ v4417)
   t71 = (v4421 * v4417)
   t72 = (v4432 >> 0x3c)
   t73 = (v4441 >> 0x20)
   t74 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
   t75 = (v4450 ^ v4428)
   t76 = (v4457 * v4417)
   t77 = (v4464 ^ v4413)
   t78 = (v4477 ^ v4468)
   t79 = (v4488 ^ v4486)
   t80 = (v4492 * v4486)
   t81 = (v4503 >> 0x3c)
   t82 = (v4512 >> 0x20)
   t83 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t84 = (v4521 ^ v4499)
   t85 = (v4528 * v4486)
   t86 = (v4535 ^ v4475)
   t87 = (v4557 ^ v4539)
   t88 = (v4559 | v4479)
   t89 = concat(0x0, ((v4578 == 1) ? 0x1 : 0x0))
   t90 = (v4490 ^ v4593)
   t91 = (v4595 * v4593)
   t92 = (v4606 >> 0x3c)
   t93 = (v4615 >> 0x20)
   t94 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t95 = (v4624 ^ v4602)
   t96 = (v4635 * v4593)
   t97 = (v4642 ^ v4475)
   t98 = (v4653 ^ v4646)
   t99 = concat(0x0, ((v4660 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v4677)
  t101 = (v4398 * v4678)
  t102 = (v4730 - v4696)
  t103 = (v4746 + v4738)
  t104 = (v4799 - v4696)
  t105 = (v4696 + v4325)
  t106 = (v4815 + v4817)
  t107 = (v4807 - v4817)
  t108 = (v4837 + v4829)
  t109 = zext<?>(v5113)
  t110 = (v5137 * v4678)
  t111 = (v5209 - v5205)
  t112 = (v5156 + v5211)
  t113 = (v5197 + v5211)
  t114 = (v5205 + v5235)
  t115 = (v5237 + v5245)
  t116 = (v5227 - v5245)
  t117 = (v5265 + v5257)
  t118 = zext<?>(v5485)
  t119 = zext<?>(v5492)
  t120 = zext<?>(v5500)
  t121 = zext<?>(v5505)
  t122 = zext<?>(v5514)
  t123 = zext<?>(v5541)
  t124 = zext<?>(v5549)
  t125 = zext<?>(v5557)
  t126 = zext<?>(v5567)
  t127 = zext<?>(v5588)
  t128 = zext<?>(v5596)
  t129 = zext<?>(v5599)
  t130 = zext<?>(v5609)
  t131 = concat(0x0, (((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5651)
  t134 = zext<?>(v5662)
  t135 = zext<?>(v5670)
  t136 = zext<?>(v5679)
  t137 = zext<?>(v5688)
  t138 = zext<?>(v5696)
  t139 = zext<?>(v5704)
  t140 = zext<?>(v5712)
  t141 = zext<?>(v5722)
  t142 = zext<?>(v5730)
  t143 = concat(extract<63:8>(v5600), (((~(v5740) & ~(v5744)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5748)
  t145 = concat(extract<63:8>(v5749), ((v5762 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0)) | (((~(v5740) & ~(v5744)) == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v5749), (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5790)
  t150 = zext<?>(v5799)
  t151 = concat(extract<63:8>(v5600), ((v5813 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, ((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) & ((v5813 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) & ((v5813 == 1) ? 0x1 : 0x0)) | (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, ((((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) & ((v5813 == 1) ? 0x1 : 0x0)) | (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5730)))
  t155 = concat(extract<63:8>(v5723), (extract<7:0>(v5722) + extract<7:0>(v5712)))
  t156 = concat(extract<63:8>(v5723), ((extract<7:0>(v5722) + extract<7:0>(v5712)) + (((((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0)) | (((~(v5740) & ~(v5744)) == 1) ? 0x1 : 0x0))))
  t157 = concat(extract<63:8>(v5723), (((extract<7:0>(v5722) + extract<7:0>(v5712)) + (((((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0)) | (((~(v5740) & ~(v5744)) == 1) ? 0x1 : 0x0))) - ((((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) & ((v5813 == 1) ? 0x1 : 0x0)) | (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5730))))
  t158 = zext<?>(v5864)
  t159 = zext<?>(v5867)
  t160 = zext<?>(v5875)
  t161 = zext<?>(v5883)
  t162 = (v6317 * v4678)
  t163 = -(v6401)
  t164 = (v6393 - v6401)
  t165 = (v6401 + v6425)
  t166 = (v6427 + v6437)
  t167 = (v6417 - v6437)
  t168 = (v6468 + v6460)
  t169 = (v6498 - v6267)
  t170 = (v6500 - v6491)
  t171 = (v6518 + v6516)
  t172 = (v6541 - v6528)
  t173 = (v6557 + v6549)
  t174 = (v6567 + v6528)
  t175 = (v6583 + v6575)
  t176 = (v6585 + v6595)
  t177 = (v6725 ^ v6723)
  t178 = (v6727 * v6723)
  t179 = (v6738 >> 0x3c)
  t180 = (v6747 >> 0x20)
  t181 = (v6749 >> (zext<64>(extract<7:0>(v6740)) & 0x3f))
  t182 = (v6756 ^ v6734)
  t183 = (v6795 * v6723)
  t184 = (v6802 ^ v4475)
  t185 = (v7095 - v6848)
  t186 = (v7176 | v4573)
  t187 = concat(0x0, ((v7183 == 0) ? 0x1 : 0x0))
  t188 = zext<?>(v7189)
  t189 = (v7277 | v7118)
  t190 = (v7097 * v7279)
  t191 = (v6848 + v7297)
  t192 = (v7314 - v7312)
  t193 = (v7324 + v7316)
  t194 = (v7340 ^ v7336)
  t195 = (v7342 * v7336)
  t196 = (v7353 >> 0x3c)
  t197 = (v7362 >> 0x20)
  t198 = (v7364 >> (zext<64>(extract<7:0>(v7355)) & 0x3f))
  t199 = (v7371 ^ v7349)
  t200 = (v7387 ^ v7385)
  t201 = (v7389 * v7385)
  t202 = (v7400 >> 0x3c)
  t203 = (v7409 >> 0x20)
  t204 = (v7411 >> (zext<64>(extract<7:0>(v7402)) & 0x3f))
  t205 = (v7378 * v7336)
  t206 = (v7418 ^ v7396)
  t207 = (v7429 * v7385)
  t208 = (v7425 ^ v7436)
  t209 = (v7449 ^ v7447)
  t210 = (v7451 * v7447)
  t211 = (v7462 >> 0x3c)
  t212 = (v7471 >> 0x20)
  t213 = (v7473 >> (zext<64>(extract<7:0>(v7464)) & 0x3f))
  t214 = (v7487 ^ v7440)
  t215 = (v7480 ^ v7458)
  t216 = (v7509 * v7447)
  t217 = (v7516 ^ v7436)
  t218 = (v7527 ^ v7520)
  t219 = (v7551 ^ v7549)
  t220 = (v7553 * v7549)
  t221 = (v7564 >> 0x3c)
  t222 = (v7573 >> 0x20)
  t223 = (v7575 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
  t224 = (v7582 ^ v7560)
  t225 = (v7589 * v7549)
  t226 = (v7596 ^ v7436)
  t227 = (v7607 ^ v7600)
  t228 = (v7662 | v7496)
  t229 = (v7664 | v7609)
  t230 = concat(0x0, ((v7676 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7682)
  t232 = (v7338 ^ v7703)
  t233 = (v7705 * v7703)
  t234 = (v7716 >> 0x3c)
  t235 = (v7725 >> 0x20)
  t236 = (v7727 >> (zext<64>(extract<7:0>(v7718)) & 0x3f))
  t237 = (v7734 ^ v7712)
  t238 = (v7741 * v7703)
  t239 = (v7748 ^ v7436)
  t240 = (v7752 - v7759)
  t241 = (v7817 + v7767)
  t242 = (v7819 * v7690)
  t243 = (v7759 + v7972)
  t244 = (v7995 - v7987)
  t245 = (v7987 + v8018)
  t246 = (v8226 - v8244)
  t247 = (v8260 + v8252)
  t248 = -(v8244)
  t249 = (v8312 + v8304)
  t250 = (v6848 + v3048)
  t251 = (v8322 + v7297)
  t252 = (v8338 + v7972)
  t253 = (v8346 + v8018)
  t254 = (v8370 + v8362)
  t255 = (v8452 - v8454)
  t256 = zext<?>(v8506)
  t257 = zext<?>(v8520)
  t258 = zext<?>(v8529)
  t259 = zext<?>(v8557)
  t260 = zext<?>(v8591)
  t261 = zext<?>(v8617)
  t262 = (v8625 * v8618)
  t263 = (v8464 * v8599)
  t264 = (v8627 + v8456)
  t265 = (v8635 - v8631)
  t266 = (v8454 + v8631)
  t267 = (v8661 - v8668)
  t268 = (v8676 - v8653)
  t269 = (v8692 + v8684)
  t270 = (v8694 * v8738)
  t271 = (v8631 + v8653)
  t272 = (v8762 + v8745)
  t273 = (v8728 - v8770)
  t274 = (v8770 + v8788)
  t275 = (v8450 - v8792)
  t276 = (v8808 + v8653)
  t277 = (v8810 + v8745)
  t278 = (v8818 + v8788)
  t279 = (v8834 + v8826)
  t280 = (v8887 - v8885)
  t281 = (v8889 * v8749)
  t282 = -(v8885)
  t283 = (v8903 - v8897)
  t284 = (v8919 + v8897)
  t285 = (v8885 + v8923)
  t286 = -(v8923)
  t287 = (v9335 | v8651)
  t288 = (v9337 | v7190)
  t289 = (v9364 * v9344)
  t290 = -(v9383)
  t291 = (v9667 - v9383)
  t292 = (v9657 + v9679)
  t293 = (v9669 - v9679)
  t294 = (v9758 ^ v9754)
  t295 = (v9760 * v9754)
  t296 = (v9771 >> 0x3c)
  t297 = (v9780 >> 0x20)
  t298 = (v9782 >> (zext<64>(extract<7:0>(v9773)) & 0x3f))
  t299 = zext<?>(v9796)
  t300 = zext<?>(v9804)
  t301 = (v9811 ^ v9809)
  t302 = (v9813 * v9809)
  t303 = (v9824 >> 0x3c)
  t304 = (v9820 >> 0x20)
  t305 = (v9835 >> (zext<64>(extract<7:0>(v9828)) & 0x3f))
  t306 = zext<?>(v9849)
  t307 = zext<?>(v9857)
  t308 = zext<?>(v9862)
  t309 = concat(extract<63:8>(v9863), (extract<7:0>(v9862) ^ 0x89))
  t310 = concat(extract<63:8>(v9863), ((extract<7:0>(v9862) ^ 0x89) + 0xa4))
  t311 = zext<?>(v9891)
  t312 = (v10031 * v7683)
  t313 = (v10051 - v10039)
  t314 = (v10067 + v10059)
  t315 = (v10119 - v10039)
  t316 = (v10111 + v10039)
  t317 = (v10121 - v10139)
  t318 = (v10129 + v10139)
  t319 = (v10255 | v7529)
  t320 = (v10257 | v7489)
  t321 = concat(0xcbc05433afbef5, ((v10269 == 0) ? 0x1 : 0x0))
  t322 = concat(extract<63:8>(v10264), 0x0)
  t323 = zext<?>(v10384)
  t324 = zext<?>(v10389)
  t325 = (v10390 | v10137)
  t326 = (v10404 * v10247)
  t327 = (v10417 + v10411)
  t328 = (v10456 * v10448)
  t329 = -(v10458)
  t330 = (v10448 - v10458)
  t331 = (v10472 + v10496)
  t332 = (v10488 - v10496)
  t333 = (v10682 * v10684)
  t334 = (v10690 * v10684)
  t335 = (v10696 + v10692)
  t336 = (v10718 + v10710)
  t337 = (v10720 * v7683)
  t338 = (v10710 - v10728)
  t339 = (v10740 + v10732)
  t340 = (v10732 - v10750)
  t341 = (v10762 + v10754)
  t342 = (v10784 + v10776)
  t343 = (v10686 + v3117)
  t344 = (v10806 + v10728)
  t345 = (v10814 + v10750)
  t346 = (v10846 + v10838)
  t347 = (v10848 + v10300)
  t348 = (v11030 * v11028)
  t349 = (v11036 >> 0x20)
  t350 = (v11045 >> 0x3c)
  t351 = (v11038 >> (zext<64>(extract<7:0>(v11047)) & 0x3f))
  t352 = (v11054 ^ v11032)
  t353 = (v11063 * v11028)
  t354 = (v11070 ^ v11024)
  t355 = (v11026 << 0x30)
  t356 = (v11081 | v10920)
  t357 = (v11095 * v11074)
  t358 = -(v11097)
  t359 = (v11113 * v11074)
  t360 = (v11119 ^ v11024)
  t361 = (v11121 ^ v11115)
  t362 = (v11135 * v11074)
  t363 = (v11141 - v11137)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2403)
  t428 = extract<55:48>(v2403)
  t429 = extract<47:40>(v2403)
  t430 = extract<39:32>(v2403)
  t431 = extract<31:24>(v2403)
  t432 = extract<23:16>(v2403)
  t433 = extract<15:8>(v2403)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<63:56>(v3065)
  t449 = extract<55:48>(v3065)
  t450 = extract<47:40>(v3065)
  t451 = extract<39:32>(v3065)
  t452 = extract<31:24>(v3065)
  t453 = extract<23:16>(v3065)
  t454 = extract<15:8>(v3065)
  t455 = extract<63:56>(v3078)
  t456 = extract<55:48>(v3078)
  t457 = extract<47:40>(v3078)
  t458 = extract<39:32>(v3078)
  t459 = extract<31:24>(v3078)
  t460 = extract<23:16>(v3078)
  t461 = extract<15:8>(v3078)
  t462 = extract<63:56>(v3091)
  t463 = extract<55:48>(v3091)
  t464 = extract<47:40>(v3091)
  t465 = extract<39:32>(v3091)
  t466 = extract<31:24>(v3091)
  t467 = extract<23:16>(v3091)
  t468 = extract<15:8>(v3091)
  t469 = extract<63:56>(v3104)
  t470 = extract<55:48>(v3104)
  t471 = extract<47:40>(v3104)
  t472 = extract<39:32>(v3104)
  t473 = extract<31:24>(v3104)
  t474 = extract<23:16>(v3104)
  t475 = extract<15:8>(v3104)
  t476 = extract<63:56>(v3130)
  t477 = extract<55:48>(v3130)
  t478 = extract<47:40>(v3130)
  t479 = extract<39:32>(v3130)
  t480 = extract<31:24>(v3130)
  t481 = extract<23:16>(v3130)
  t482 = extract<15:8>(v3130)
  t483 = extract<63:56>(v3143)
  t484 = extract<55:48>(v3143)
  t485 = extract<47:40>(v3143)
  t486 = extract<39:32>(v3143)
  t487 = extract<31:24>(v3143)
  t488 = extract<23:16>(v3143)
  t489 = extract<15:8>(v3143)
  t490 = extract<63:56>(v3169)
  t491 = extract<55:48>(v3169)
  t492 = extract<47:40>(v3169)
  t493 = extract<39:32>(v3169)
  t494 = extract<31:24>(v3169)
  t495 = extract<23:16>(v3169)
  t496 = extract<15:8>(v3169)
  t497 = extract<31:0>(v3414)
  t498 = (v3418 & 0x1ffffff)
  t499 = (v3429 + 0x8)
  t500 = (v3432 & 0x1ffffff)
  t501 = -(v3421)
  t502 = extract<31:0>((v3502 + v3480))
  t503 = (v3504 & 0x1ffffff)
  t504 = (v3441 - v3421)
  t505 = (v3504 + zext<?>(v3519))
  t506 = (v3525 & 0x1ffffff)
  t507 = (v3550 - v3509)
  t508 = extract<31:0>(v3567)
  t509 = -(v3509)
  t510 = (extract<31:0>(v3624) & extract<31:0>(v3502))
  t511 = (v3626 | extract<31:0>(v3608))
  t512 = (v3634 + extract<31:0>(v3585))
  t513 = extract<63:56>(v3414)
  t514 = extract<55:48>(v3414)
  t515 = extract<47:40>(v3414)
  t516 = extract<39:32>(v3414)
  t517 = extract<31:24>(v3414)
  t518 = extract<23:16>(v3414)
  t519 = extract<15:8>(v3414)
  t520 = (v3894 & 0x1ffffff)
  t521 = (v3905 + 0x8)
  t522 = (v3908 & 0x1ffffff)
  t523 = -(v3897)
  t524 = (extract<31:0>(v3480) + extract<31:0>(v3971))
  t525 = (v3973 & 0x1ffffff)
  t526 = (v3917 - 0x8)
  t527 = (v3973 + extract<31:0>(v4015))
  t528 = -(v3992)
  t529 = (extract<31:0>(v4091) & extract<31:0>(v3971))
  t530 = (v4093 | extract<31:0>(v4075))
  t531 = (v4017 & 0x1ffffff)
  t532 = (extract<31:0>(v4123) & extract<31:0>(v4015))
  t533 = (v4125 + v4051)
  t534 = (v4133 + v4101)
  t535 = extract<31:0>(v3690)
  t536 = extract<31:0>((v4194 + v4194))
  t537 = -((-(extract<7:0>((v4194 + v4194))) & 0x1f))
  t538 = extract<63:56>(v4475)
  t539 = extract<55:48>(v4475)
  t540 = extract<47:40>(v4475)
  t541 = extract<39:32>(v4475)
  t542 = extract<31:24>(v4475)
  t543 = extract<23:16>(v4475)
  t544 = extract<15:8>(v4475)
  t545 = extract<63:56>(v4573)
  t546 = extract<55:48>(v4573)
  t547 = extract<47:40>(v4573)
  t548 = extract<39:32>(v4573)
  t549 = extract<31:24>(v4573)
  t550 = extract<23:16>(v4573)
  t551 = extract<15:8>(v4573)
  t552 = extract<63:56>(v4655)
  t553 = extract<55:48>(v4655)
  t554 = extract<47:40>(v4655)
  t555 = extract<39:32>(v4655)
  t556 = extract<31:24>(v4655)
  t557 = extract<23:16>(v4655)
  t558 = extract<15:8>(v4655)
  t559 = (extract<31:0>(v4675) & extract<31:0>(v4591))
  t560 = extract<63:56>(v4678)
  t561 = extract<55:48>(v4678)
  t562 = extract<47:40>(v4678)
  t563 = extract<39:32>(v4678)
  t564 = extract<31:24>(v4677)
  t565 = extract<23:16>(v4677)
  t566 = extract<15:8>(v4677)
  t567 = concat(0x0, 0x0, 0x0, v4632)
  t568 = (extract<31:0>(v3065) * 0xc6515671)
  t569 = (v5113 & v5485)
  t570 = extract<31:0>((v5114 + v5486))
  t571 = (v5500 - v5492)
  t572 = (v5505 - v5492)
  t573 = (v5485 & 0x7fff)
  t574 = (v5500 & 0x7fff)
  t575 = (v5514 & 0x7fff)
  t576 = (v5113 >> 0xf)
  t577 = extract<63:56>(v5486)
  t578 = extract<55:48>(v5486)
  t579 = extract<47:40>(v5486)
  t580 = extract<39:32>(v5486)
  t581 = extract<31:24>(v5485)
  t582 = extract<23:16>(v5485)
  t583 = extract<15:8>(v5485)
  t584 = (v5485 >> 0xf)
  t585 = extract<31:0>((v5568 + v5589))
  t586 = (v5588 & 0x7fff)
  t587 = (v5492 >> 0xe)
  t588 = (extract<15:0>(v5541) - extract<15:0>(v5549))
  t589 = (extract<15:0>(v5557) - extract<15:0>(v5549))
  t590 = (v5596 + extract<31:0>(v5632))
  t591 = (v5651 & 0x7fff)
  t592 = (v5651 - v5609)
  t593 = (v5670 - extract<31:0>(v5649))
  t594 = (0x7fff & v5679)
  t595 = (v5679 << 0xf)
  t596 = (v5696 | v5557)
  t597 = (v5113 >> 0x1e)
  t598 = (v5485 >> 0x1e)
  t599 = (v5492 >> 0x1d)
  t600 = (extract<15:0>(v5599) - extract<15:0>(v5662))
  t601 = (v5567 + extract<31:0>(v5632))
  t602 = (v5748 & 0x7fff)
  t603 = (extract<15:0>(v5688) - extract<15:0>(v5662))
  t604 = (v5609 + extract<31:0>(v5649))
  t605 = -(v5790)
  t606 = (v5799 & 0x7fff)
  t607 = (((extract<7:0>(v5722) + extract<7:0>(v5712)) + (((((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0)) | (((~(v5740) & ~(v5744)) == 1) ? 0x1 : 0x0))) - ((((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) & ((v5813 == 1) ? 0x1 : 0x0)) | (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5730)))
  t608 = zext<?>(v5863)
  t609 = (v5864 << 0x1e)
  t610 = (v5704 & 0x3fffffff)
  t611 = (v5875 | v5867)
  t612 = extract<31:24>(v5883)
  t613 = extract<23:16>(v5883)
  t614 = extract<15:8>(v5883)
  t615 = extract<63:56>(v6441)
  t616 = extract<55:48>(v6441)
  t617 = extract<47:40>(v6441)
  t618 = extract<39:32>(v6441)
  t619 = extract<31:24>(v6441)
  t620 = extract<23:16>(v6441)
  t621 = extract<15:8>(v6441)
  t622 = extract<63:56>(v6470)
  t623 = extract<55:48>(v6470)
  t624 = extract<47:40>(v6470)
  t625 = extract<39:32>(v6470)
  t626 = extract<31:24>(v6470)
  t627 = extract<23:16>(v6470)
  t628 = extract<15:8>(v6470)
  t629 = extract<63:56>(v6599)
  t630 = extract<55:48>(v6599)
  t631 = extract<47:40>(v6599)
  t632 = extract<39:32>(v6599)
  t633 = extract<31:24>(v6599)
  t634 = extract<23:16>(v6599)
  t635 = extract<15:8>(v6599)
  t636 = extract<63:56>(v7080)
  t637 = extract<55:48>(v7080)
  t638 = extract<47:40>(v7080)
  t639 = extract<39:32>(v7080)
  t640 = extract<31:24>(v7080)
  t641 = extract<23:16>(v7080)
  t642 = extract<15:8>(v7080)
  t643 = (extract<31:0>(v7187) & 0x1)
  t644 = extract<63:56>(v7190)
  t645 = extract<55:48>(v7190)
  t646 = extract<47:40>(v7190)
  t647 = extract<39:32>(v7190)
  t648 = extract<31:24>(v7189)
  t649 = extract<23:16>(v7189)
  t650 = extract<15:8>(v7189)
  t651 = extract<63:56>(v7279)
  t652 = extract<55:48>(v7279)
  t653 = extract<47:40>(v7279)
  t654 = extract<39:32>(v7279)
  t655 = extract<31:24>(v7279)
  t656 = extract<23:16>(v7279)
  t657 = extract<15:8>(v7279)
  t658 = extract<63:56>(v7297)
  t659 = extract<55:48>(v7297)
  t660 = extract<47:40>(v7297)
  t661 = extract<39:32>(v7297)
  t662 = extract<31:24>(v7297)
  t663 = extract<23:16>(v7297)
  t664 = extract<15:8>(v7297)
  t665 = extract<63:56>(v7489)
  t666 = extract<55:48>(v7489)
  t667 = extract<47:40>(v7489)
  t668 = extract<39:32>(v7489)
  t669 = extract<31:24>(v7489)
  t670 = extract<23:16>(v7489)
  t671 = extract<15:8>(v7489)
  t672 = extract<63:56>(v7529)
  t673 = extract<55:48>(v7529)
  t674 = extract<47:40>(v7529)
  t675 = extract<39:32>(v7529)
  t676 = extract<31:24>(v7529)
  t677 = extract<23:16>(v7529)
  t678 = extract<15:8>(v7529)
  t679 = extract<63:56>(v7609)
  t680 = extract<55:48>(v7609)
  t681 = extract<47:40>(v7609)
  t682 = extract<39:32>(v7609)
  t683 = extract<31:24>(v7609)
  t684 = extract<23:16>(v7609)
  t685 = extract<15:8>(v7609)
  t686 = (extract<31:0>(v7680) & 0x1)
  t687 = extract<63:56>(v7683)
  t688 = extract<55:48>(v7683)
  t689 = extract<47:40>(v7683)
  t690 = extract<39:32>(v7683)
  t691 = extract<31:24>(v7682)
  t692 = extract<23:16>(v7682)
  t693 = extract<15:8>(v7682)
  t694 = extract<63:56>(v8092)
  t695 = extract<55:48>(v8092)
  t696 = extract<47:40>(v8092)
  t697 = extract<39:32>(v8092)
  t698 = extract<31:24>(v8092)
  t699 = extract<23:16>(v8092)
  t700 = extract<15:8>(v8092)
  t701 = extract<63:56>(v8431)
  t702 = extract<55:48>(v8431)
  t703 = extract<47:40>(v8431)
  t704 = extract<39:32>(v8431)
  t705 = extract<31:24>(v8431)
  t706 = extract<23:16>(v8431)
  t707 = extract<15:8>(v8431)
  t708 = (0xec49fff3 * v5485)
  t709 = (0xdf00e165 + v8506)
  t710 = (v8520 + 0x8b7aff4a)
  t711 = (v8529 >> 0x9)
  t712 = (v8529 << 0x1b)
  t713 = extract<63:56>(v8599)
  t714 = extract<55:48>(v8599)
  t715 = extract<47:40>(v8599)
  t716 = extract<39:32>(v8599)
  t717 = (v8591 | v8557)
  t718 = extract<63:56>(v8738)
  t719 = extract<55:48>(v8738)
  t720 = extract<47:40>(v8738)
  t721 = extract<39:32>(v8738)
  t722 = extract<63:56>(v8866)
  t723 = extract<55:48>(v8866)
  t724 = extract<47:40>(v8866)
  t725 = extract<39:32>(v8866)
  t726 = extract<31:24>(v8866)
  t727 = extract<23:16>(v8866)
  t728 = extract<15:8>(v8866)
  t729 = extract<63:56>(v9344)
  t730 = extract<55:48>(v9344)
  t731 = extract<47:40>(v9344)
  t732 = extract<39:32>(v9344)
  t733 = extract<31:24>(v9344)
  t734 = extract<23:16>(v9344)
  t735 = extract<15:8>(v9344)
  t736 = extract<63:56>(v9364)
  t737 = extract<55:48>(v9364)
  t738 = extract<47:40>(v9364)
  t739 = extract<39:32>(v9364)
  t740 = extract<31:24>(v9364)
  t741 = extract<23:16>(v9364)
  t742 = extract<15:8>(v9364)
  t743 = extract<63:56>(v9705)
  t744 = extract<55:48>(v9705)
  t745 = extract<47:40>(v9705)
  t746 = extract<39:32>(v9705)
  t747 = extract<31:24>(v9705)
  t748 = extract<23:16>(v9705)
  t749 = extract<15:8>(v9705)
  t750 = (extract<31:0>(v9767) ^ extract<31:0>(v9789))
  t751 = (0xe7115b9b * v9796)
  t752 = (extract<31:0>(v9826) ^ extract<31:0>(v9842))
  t753 = (0xbb336e59 * v9849)
  t754 = (v9857 ^ v9804)
  t755 = extract<31:0>(v9883)
  t756 = extract<63:56>(v10300)
  t757 = extract<55:48>(v10300)
  t758 = extract<47:40>(v10300)
  t759 = extract<39:32>(v10300)
  t760 = extract<31:24>(v10300)
  t761 = extract<23:16>(v10300)
  t762 = extract<15:8>(v10300)
  t763 = extract<63:56>(v10313)
  t764 = extract<55:48>(v10313)
  t765 = extract<47:40>(v10313)
  t766 = extract<39:32>(v10313)
  t767 = extract<31:24>(v10313)
  t768 = extract<23:16>(v10313)
  t769 = extract<15:8>(v10313)
  t770 = extract<63:56>(v8951)
  t771 = extract<55:48>(v8951)
  t772 = extract<47:40>(v8951)
  t773 = extract<39:32>(v8951)
  t774 = extract<31:24>(v8951)
  t775 = extract<23:16>(v8951)
  t776 = extract<15:8>(v8951)
  t777 = extract<63:56>(v10337)
  t778 = extract<55:48>(v10337)
  t779 = extract<47:40>(v10337)
  t780 = extract<39:32>(v10337)
  t781 = extract<31:24>(v10337)
  t782 = extract<23:16>(v10337)
  t783 = extract<15:8>(v10337)
  t784 = extract<63:56>(v10173)
  t785 = extract<55:48>(v10173)
  t786 = extract<47:40>(v10173)
  t787 = extract<39:32>(v10173)
  t788 = extract<31:24>(v10173)
  t789 = extract<23:16>(v10173)
  t790 = extract<15:8>(v10173)
  t791 = ((v10269 == 0) ? 0x1 : 0x0)
  t792 = zext<?>(v10383)
  t793 = (0x1 & v10384)
  t794 = extract<63:56>(v10425)
  t795 = extract<55:48>(v10425)
  t796 = extract<47:40>(v10425)
  t797 = extract<39:32>(v10425)
  t798 = extract<31:24>(v10425)
  t799 = extract<23:16>(v10425)
  t800 = extract<15:8>(v10425)
  t801 = extract<63:56>(v10520)
  t802 = extract<55:48>(v10520)
  t803 = extract<47:40>(v10520)
  t804 = extract<39:32>(v10520)
  t805 = extract<31:24>(v10520)
  t806 = extract<23:16>(v10520)
  t807 = extract<15:8>(v10520)
  t808 = extract<63:56>(v10902)
  t809 = extract<55:48>(v10902)
  t810 = extract<47:40>(v10902)
  t811 = extract<39:32>(v10902)
  t812 = extract<31:24>(v10902)
  t813 = extract<23:16>(v10902)
  t814 = extract<15:8>(v10902)
  t815 = extract<63:56>(v10910)
  t816 = extract<55:48>(v10910)
  t817 = extract<47:40>(v10910)
  t818 = extract<39:32>(v10910)
  t819 = extract<31:24>(v10910)
  t820 = extract<23:16>(v10910)
  t821 = extract<15:8>(v10910)
  t822 = extract<63:56>(v10942)
  t823 = extract<55:48>(v10942)
  t824 = extract<47:40>(v10942)
  t825 = extract<39:32>(v10942)
  t826 = extract<31:24>(v10942)
  t827 = extract<23:16>(v10942)
  t828 = extract<15:8>(v10942)
  t829 = extract<63:56>(v10940)
  t830 = extract<55:48>(v10940)
  t831 = extract<47:40>(v10940)
  t832 = extract<39:32>(v10940)
  t833 = extract<31:24>(v10940)
  t834 = extract<23:16>(v10940)
  t835 = extract<15:8>(v10940)
  t836 = extract<7:0>(v11088)
  t837 = (0x2 * extract<7:0>(v11088))
  t838 = (0x3 * extract<7:0>(v11088))
  t839 = (0x4 * extract<7:0>(v11088))
  t840 = (0x5 * extract<7:0>(v11088))
  t841 = (0x6 * extract<7:0>(v11088))
  t842 = (0x7 * extract<7:0>(v11088))
  t843 = (0x8 * extract<7:0>(v11088))
  t844 = (0x9 * extract<7:0>(v11088))
  t845 = (0xa * extract<7:0>(v11088))
  t846 = (0xb * extract<7:0>(v11088))
  t847 = (0xc * extract<7:0>(v11088))
  t848 = (0xd * extract<7:0>(v11088))
  t849 = (0xe * extract<7:0>(v11088))
  t850 = (0xf * extract<7:0>(v11088))
  t851 = (0x10 * extract<7:0>(v11088))
  t852 = (0x11 * extract<7:0>(v11088))
  t853 = (0x12 * extract<7:0>(v11088))
  t854 = (0x13 * extract<7:0>(v11088))
  t855 = (0x14 * extract<7:0>(v11088))
  t856 = (0x15 * extract<7:0>(v11088))
  t857 = (0x16 * extract<7:0>(v11088))
  t858 = (0x17 * extract<7:0>(v11088))
  t859 = (0x18 * extract<7:0>(v11088))
  t860 = (0x19 * extract<7:0>(v11088))
  t861 = (0x1a * extract<7:0>(v11088))
  t862 = (0x1b * extract<7:0>(v11088))
  t863 = (0x1c * extract<7:0>(v11088))
  t864 = (0x1d * extract<7:0>(v11088))
  t865 = (0x1e * extract<7:0>(v11088))
  t866 = (0x1f * extract<7:0>(v11088))
  t867 = (0x20 * extract<7:0>(v11088))
  t868 = (0x21 * extract<7:0>(v11088))
  t869 = (0x22 * extract<7:0>(v11088))
  t870 = (0x23 * extract<7:0>(v11088))
  t871 = (0x24 * extract<7:0>(v11088))
  t872 = (0x25 * extract<7:0>(v11088))
  t873 = (0x26 * extract<7:0>(v11088))
  t874 = (0x27 * extract<7:0>(v11088))
  t875 = (0x28 * extract<7:0>(v11088))
  t876 = (0x29 * extract<7:0>(v11088))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fbd8e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ab571e: mov rbp, rsp
    rbp = v2770;

    // 0x140ab5728: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140ab5730: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140ab573f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140ab5772: mov r9, rcx
    r9 = v2856;

    // 0x140ab578c: mov rax, rdx
    rax = v2871;

    // 0x140ab578f: mov r11, rdx
    r11 = v2871;

    // 0x140ab57a6: mov rsi, r13
    rsi = v2792;

    // 0x140ab57c5: mov r10, rcx
    r10 = v2933;

    // 0x140ab57c8: add rax, rdx
    rax = v2923;

    // 0x140ab57d8: mov rdx, r11
    rdx = v2881;

    // 0x140ab57db: mov r15, r11
    r15 = v2881;

    // 0x140ab580a: add rdx, rdi
    rdx = v3006;

    // 0x140ab5814: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140ab581f: imul rax, r9
    rax = v2946;

    // 0x140ab5823: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x140ab582c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140ab5838: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140ab5841: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140ab584d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140ab5859: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140ab5865: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140ab5883: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ab5896: imul rdx, r9
    rdx = v3029;

    // 0x140ab58dd: mov rsi, r14
    rsi = v3270;

    // 0x140ab58fd: mov rdi, r15
    rdi = v2965;

    // 0x140ab5917: add rsi, r8
    rsi = v3331;

    // 0x140ab591a: imul rcx, rdx
    rcx = v3290;

    // 0x140ab5934: imul rdi, r9
    rdi = v3361;

    // 0x140ab595f: imul r10, r11
    r10 = t1;

    // 0x140ab5963: lea ebx, [rdx + r10]
    rbx = t2;

    // 0x140ab5967: and ebx, r12d
    rbx = t3;

    // 0x140ab596a: lea ecx, [rdx + r10]
    rcx = t4;

    // 0x140ab596e: add ecx, 8
    rcx = t5;

    // 0x140ab5971: and ecx, r12d
    rcx = t6;

    // 0x140ab5974: mov r9, rdx
    r9 = v3399;

    // 0x140ab5988: mov rsi, r10
    rsi = v3414;

    // 0x140ab598b: shr rsi, 0x19
    rsi = t7;

    // 0x140ab5994: seta al
    rax = t8;

    // 0x140ab5997: lea r8d, [rax + rsi]
    r8 = t9;

    // 0x140ab599b: lea r11d, [r8 + r9]
    r11 = t9;

    // 0x140ab599f: and r11d, r12d
    r11 = t10;

    // 0x140ab59a4: adc r9d, r8d
    r9 = t11;

    // 0x140ab59a7: mov ebx, r9d
    rbx = t11;

    // 0x140ab59aa: shl r9, 0x19
    r9 = t12;

    // 0x140ab59ae: or rcx, r9
    rcx = t13;

    // 0x140ab59b1: and ebx, r12d
    rbx = t14;

    // 0x140ab59b8: mov r15, r10
    r15 = v3414;

    // 0x140ab59bb: shr r15, 0x32
    r15 = t15;

    // 0x140ab59c2: mov ebx, r15d
    rbx = t16;

    // 0x140ab59c5: adc bx, dx
    rbx = t17;

    // 0x140ab59ce: seta r9b
    r9 = t18;

    // 0x140ab59db: sete dil
    rdi = t19;

    // 0x140ab59df: and edi, eax
    rdi = t20;

    // 0x140ab59e1: or edi, r9d
    rdi = t21;

    // 0x140ab59e4: add edi, ebx
    rdi = t22;

    // 0x140ab59e6: shl rdi, 0x32
    rdi = t23;

    // 0x140ab59f4: and rcx, rax
    rcx = t24;

    // 0x140ab59f7: or rcx, rdi
    rcx = t25;

    // 0x140ab59fe: sub rax, rcx
    rax = t26;

    // 0x140ab5a01: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3257;

    // 0x140ab5a05: imul rax, rdx
    rax = v3676;

    // 0x140ab5a09: mov cl, byte ptr [rax + rcx]
    rcx = t27;

    // 0x140ab5a16: mov r9, qword ptr [rbp - 0x30]
    r9 = v2807;

    // 0x140ab5a41: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3117;

    // 0x140ab5a5c: mov r9, rbx
    r9 = v3732;

    // 0x140ab5a71: add r9, r11
    r9 = v3804;

    // 0x140ab5a74: imul rdi, rdx
    rdi = v3713;

    // 0x140ab5a8e: imul r8, qword ptr [rbp - 0x38]
    r8 = v3834;

    // 0x140ab5ab1: lea r11d, [r9 + r10]
    r11 = t28;

    // 0x140ab5ab5: and r11d, r12d
    r11 = t29;

    // 0x140ab5ab8: lea edi, [r9 + r10]
    rdi = t30;

    // 0x140ab5abc: add edi, 8
    rdi = t31;

    // 0x140ab5abf: and edi, r12d
    rdi = t32;

    // 0x140ab5ac2: mov rax, r9
    rax = v3872;

    // 0x140ab5ac5: mov r13, r9
    r13 = v3872;

    // 0x140ab5ade: seta bl
    rbx = t33;

    // 0x140ab5ae1: add esi, ebx
    rsi = t34;

    // 0x140ab5ae3: add eax, esi
    rax = t34;

    // 0x140ab5ae5: mov r11d, eax
    r11 = t34;

    // 0x140ab5ae8: and r11d, r12d
    r11 = t35;

    // 0x140ab5af1: setb r8b
    r8 = t36;

    // 0x140ab5af5: add eax, r8d
    rax = t37;

    // 0x140ab5af8: mov r14, rax
    r14 = v4018;

    // 0x140ab5afb: shl r14, 0x19
    r14 = t38;

    // 0x140ab5aff: or rdi, r14
    rdi = t39;

    // 0x140ab5b02: mov r14, r13
    r14 = v3927;

    // 0x140ab5b09: add r14d, r15d
    r14 = t40;

    // 0x140ab5b12: seta r10b
    r10 = t41;

    // 0x140ab5b1f: sete r9b
    r9 = t42;

    // 0x140ab5b23: and r9d, ebx
    r9 = t43;

    // 0x140ab5b26: or r9d, r10d
    r9 = t44;

    // 0x140ab5b30: sete sil
    rsi = t45;

    // 0x140ab5b34: and esi, r8d
    rsi = t46;

    // 0x140ab5b37: add esi, r14d
    rsi = t47;

    // 0x140ab5b3a: add esi, r9d
    rsi = t48;

    // 0x140ab5b3d: shl rsi, 0x32
    rsi = t49;

    // 0x140ab5b4b: and rdi, rax
    rdi = t50;

    // 0x140ab5b4e: or rdi, rsi
    rdi = t51;

    // 0x140ab5b6a: mov esi, ecx
    rsi = t52;

    // 0x140ab5b6c: and sil, r9b
    rsi = t53;

    // 0x140ab5b6f: lea eax, [rcx + r9]
    rax = t54;

    // 0x140ab5b73: mov ebx, eax
    rbx = t54;

    // 0x140ab5b75: lea r8d, [rsi + rsi]
    r8 = t55;

    // 0x140ab5b79: sub al, r8b
    rax = t56;

    // 0x140ab5b80: sub r11, rdi
    r11 = t57;

    // 0x140ab5b83: imul r11, rdx
    r11 = v4219;

    // 0x140ab5b8e: and bl, 0x1f
    rbx = t58;

    // 0x140ab5b91: shr cl, 5
    rcx = t27;

    // 0x140ab5b9b: shr sil, 4
    rsi = t53;

    // 0x140ab5ba5: and al, 0x1f
    rax = t59;

    // 0x140ab5ba9: sbb r14b, sil
    r14 = t60;

    // 0x140ab5bac: shl r14b, 5
    r14 = t61;

    // 0x140ab5bb0: or r14b, al
    r14 = t62;

    // 0x140ab5bb3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3117;

    // 0x140ab5bcb: mov r15, qword ptr [rbp - 0x30]
    r15 = v2807;

    // 0x140ab5bdf: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3414;

    // 0x140ab5be6: mov r9, rbx
    r9 = v4356;

    // 0x140ab5be9: xor r9, r8
    r9 = t63;

    // 0x140ab5bec: imul r9, r8
    r9 = t64;

    // 0x140ab5bf0: mov rcx, r9
    rcx = v4367;

    // 0x140ab5bf3: shr rcx, 0x3c
    rcx = t65;

    // 0x140ab5bf7: mov rdx, r9
    rdx = v4367;

    // 0x140ab5bfa: shr rdx, 0x20
    rdx = t66;

    // 0x140ab5bfe: shr rdx, cl
    rdx = t67;

    // 0x140ab5c0e: xor rdx, r9
    rdx = t68;

    // 0x140ab5c11: imul rdx, r8
    rdx = t69;

    // 0x140ab5c1f: mov r8, rbx
    r8 = v4356;

    // 0x140ab5c22: xor r8, rax
    r8 = t70;

    // 0x140ab5c25: imul r8, rax
    r8 = t71;

    // 0x140ab5c29: mov rcx, r8
    rcx = v4428;

    // 0x140ab5c2c: shr rcx, 0x3c
    rcx = t72;

    // 0x140ab5c30: mov r9, r8
    r9 = v4428;

    // 0x140ab5c33: shr r9, 0x20
    r9 = t73;

    // 0x140ab5c37: shr r9, cl
    r9 = t74;

    // 0x140ab5c3a: xor r9, r8
    r9 = t75;

    // 0x140ab5c3d: imul r9, rax
    r9 = t76;

    // 0x140ab5c41: xor r9, rdx
    r9 = t77;

    // 0x140ab5c44: mov r13, rdx
    r13 = v4413;

    // 0x140ab5c51: xor r8, r9
    r8 = t78;

    // 0x140ab5c5e: mov r9, rbx
    r9 = v4356;

    // 0x140ab5c61: mov rdx, rbx
    rdx = v4356;

    // 0x140ab5c64: xor r9, rax
    r9 = t79;

    // 0x140ab5c67: imul r9, rax
    r9 = t80;

    // 0x140ab5c6b: mov rcx, r9
    rcx = v4499;

    // 0x140ab5c6e: shr rcx, 0x3c
    rcx = t81;

    // 0x140ab5c72: mov rbx, r9
    rbx = v4499;

    // 0x140ab5c75: shr rbx, 0x20
    rbx = t82;

    // 0x140ab5c79: shr rbx, cl
    rbx = t83;

    // 0x140ab5c7c: xor rbx, r9
    rbx = t84;

    // 0x140ab5c7f: imul rbx, rax
    rbx = t85;

    // 0x140ab5c83: xor rbx, r13
    rbx = t86;

    // 0x140ab5c94: xor rcx, rbx
    rcx = t87;

    // 0x140ab5c99: or rcx, r8
    rcx = t88;

    // 0x140ab5ca3: sete al
    rax = t89;

    // 0x140ab5cb0: xor rdx, r8
    rdx = t90;

    // 0x140ab5cb3: imul rdx, r8
    rdx = t91;

    // 0x140ab5cb7: mov rcx, rdx
    rcx = v4602;

    // 0x140ab5cba: shr rcx, 0x3c
    rcx = t92;

    // 0x140ab5cbe: mov rbx, rdx
    rbx = v4602;

    // 0x140ab5cc1: shr rbx, 0x20
    rbx = t93;

    // 0x140ab5cc5: shr rbx, cl
    rbx = t94;

    // 0x140ab5ccc: xor rbx, rdx
    rbx = t95;

    // 0x140ab5ccf: imul rbx, r8
    rbx = t96;

    // 0x140ab5cd3: xor rbx, r13
    rbx = t97;

    // 0x140ab5ce0: xor rcx, rbx
    rcx = t98;

    // 0x140ab5cef: sete cl
    rcx = t99;

    // 0x140ab5cf2: and ecx, eax
    rcx = t100;

    // 0x140ab5cf8: imul r10, rcx
    r10 = t101;

    // 0x140ab5cfc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2792;

    // 0x140ab5d17: sub rax, r10
    rax = t102;

    // 0x140ab5d24: add rcx, rax
    rcx = t103;

    // 0x140ab5d34: mov r8, qword ptr [rbp - 0x48]
    r8 = v3734;

    // 0x140ab5d48: mov r13, qword ptr [rbp - 0x28]
    r13 = v2944;

    // 0x140ab5d53: add rax, rdi
    rax = v4791;

    // 0x140ab5d56: sub rax, r10
    rax = t104;

    // 0x140ab5d59: lea rdx, [r10 + r12]
    rdx = t105;

    // 0x140ab5d5d: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4748;

    // 0x140ab5d62: add rdx, rcx
    rdx = t106;

    // 0x140ab5d65: sub rax, rcx
    rax = t107;

    // 0x140ab5d72: add rcx, rax
    rcx = t108;

    // 0x140ab5d75: mov r15, qword ptr [rbp - 0x38]
    r15 = v2858;

    // 0x140ab5d79: imul rcx, r15
    rcx = v4839;

    // 0x140ab5da3: mov r9, rax
    r9 = v4853;

    // 0x140ab5da6: mov r10, rax
    r10 = v4853;

    // 0x140ab5db9: mov r11, rdx
    r11 = v4868;

    // 0x140ab5dd6: or rcx, r9
    rcx = v4950;

    // 0x140ab5ddc: mov r9, r10
    r9 = v4883;

    // 0x140ab5de3: mov r10, rdx
    r10 = v4868;

    // 0x140ab5e1c: or rcx, rbx
    rcx = v5052;

    // 0x140ab5e22: mov r12, r15
    r12 = v4847;

    // 0x140ab5e2c: sub r8, rcx
    r8 = v5086;

    // 0x140ab5e33: imul r8, r14
    r8 = v5088;

    // 0x140ab5e3e: mov r15d, dword ptr [r8 + rcx]
    r15 = t109;

    // 0x140ab5e4c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2807;

    // 0x140ab5e8a: mov r9, qword ptr [rbp - 0x18]
    r9 = v2881;

    // 0x140ab5ea2: add rbx, rsi
    rbx = v5166;

    // 0x140ab5ea5: imul rax, qword ptr [rbp - 0x40]
    rax = t110;

    // 0x140ab5eaa: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4702;

    // 0x140ab5eae: sub rsi, rax
    rsi = t111;

    // 0x140ab5eb1: add rcx, rsi
    rcx = t112;

    // 0x140ab5eb4: add rbx, rsi
    rbx = t113;

    // 0x140ab5ebe: add rax, rsi
    rax = t114;

    // 0x140ab5ec1: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5219;

    // 0x140ab5ec6: add rax, rcx
    rax = t115;

    // 0x140ab5ec9: sub rbx, rcx
    rbx = t116;

    // 0x140ab5ed6: add rcx, rbx
    rcx = t117;

    // 0x140ab5ed9: imul rcx, r12
    rcx = v5267;

    // 0x140ab5ee9: mov rsi, rax
    rsi = v5279;

    // 0x140ab5eec: mov r8, rax
    r8 = v5279;

    // 0x140ab5f0e: or rdx, rsi
    rdx = v5376;

    // 0x140ab5f11: mov rcx, r8
    rcx = v5307;

    // 0x140ab5f47: or rdx, rdi
    rdx = v5471;

    // 0x140ab5f4a: imul r8d, dword ptr [rbp - 0x78], 0xc6515671
    r8 = t118;

    // 0x140ab5f52: mov edi, r15d
    rdi = t109;

    // 0x140ab5f55: and edi, r8d
    rdi = t119;

    // 0x140ab5f58: lea eax, [r15 + r8]
    rax = t120;

    // 0x140ab5f5c: mov r12d, eax
    r12 = t120;

    // 0x140ab5f5f: sub eax, edi
    rax = t121;

    // 0x140ab5f61: sub eax, edi
    rax = t122;

    // 0x140ab5f67: sub rsi, rdx
    rsi = v5523;

    // 0x140ab5f6a: imul rsi, r14
    rsi = v5525;

    // 0x140ab5f74: mov r14d, r8d
    r14 = t118;

    // 0x140ab5f77: and r14d, r10d
    r14 = t123;

    // 0x140ab5f7a: and r12d, r10d
    r12 = t124;

    // 0x140ab5f7d: and eax, r10d
    rax = t125;

    // 0x140ab5f80: mov ecx, r15d
    rcx = t109;

    // 0x140ab5f83: shr ecx, 0xf
    rcx = t126;

    // 0x140ab5f86: mov ebx, r8d
    rbx = t118;

    // 0x140ab5f90: shr ebx, 0xf
    rbx = t127;

    // 0x140ab5f93: lea r9d, [rcx + rbx]
    r9 = t128;

    // 0x140ab5f97: and ebx, r10d
    rbx = t129;

    // 0x140ab5f9a: mov r13d, edi
    r13 = t119;

    // 0x140ab5f9d: shr r13d, 0xe
    r13 = t130;

    // 0x140ab5fa8: seta r11b
    r11 = t131;

    // 0x140ab5fb3: seta r14b
    r14 = t132;

    // 0x140ab5fb7: add r9d, r11d
    r9 = t133;

    // 0x140ab5fba: mov r12d, r9d
    r12 = t133;

    // 0x140ab5fbd: and r12d, r10d
    r12 = t134;

    // 0x140ab5fc0: sub r9d, r13d
    r9 = t135;

    // 0x140ab5fc3: sub r9d, r14d
    r9 = t136;

    // 0x140ab5fc6: and r10d, r9d
    r10 = t137;

    // 0x140ab5fc9: shl r9d, 0xf
    r9 = t138;

    // 0x140ab5fcd: or r9d, eax
    r9 = t139;

    // 0x140ab5fd0: shr r15d, 0x1e
    r15 = t140;

    // 0x140ab5fd4: mov eax, r8d
    rax = t118;

    // 0x140ab5fd7: shr eax, 0x1e
    rax = t141;

    // 0x140ab5fda: shr edi, 0x1d
    rdi = t142;

    // 0x140ab5fe1: seta bl
    rbx = t143;

    // 0x140ab5fe4: add ecx, r11d
    rcx = t144;

    // 0x140ab5fed: sete cl
    rcx = t145;

    // 0x140ab5ff0: and r11b, cl
    r11 = t146;

    // 0x140ab5ff3: or r11b, bl
    r11 = t147;

    // 0x140ab5ffa: seta cl
    rcx = t148;

    // 0x140ab5ffd: add r13d, r14d
    r13 = t149;

    // 0x140ab6000: neg r13d
    r13 = t150;

    // 0x140ab600a: sete bl
    rbx = t151;

    // 0x140ab600d: and r14b, bl
    r14 = t152;

    // 0x140ab6010: or r14b, cl
    r14 = t153;

    // 0x140ab6013: add r14b, dil
    r14 = t154;

    // 0x140ab6016: add al, r15b
    rax = t155;

    // 0x140ab6019: add al, r11b
    rax = t156;

    // 0x140ab601c: sub al, r14b
    rax = t157;

    // 0x140ab601f: movzx eax, al
    rax = t158;

    // 0x140ab6022: shl eax, 0x1e
    rax = t159;

    // 0x140ab6025: and r9d, 0x3fffffff
    r9 = t160;

    // 0x140ab602c: or r9d, eax
    r9 = t161;

    // 0x140ab603d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2807;

    // 0x140ab6044: mov r14, qword ptr [rbp - 0x20]
    r14 = v4702;

    // 0x140ab6074: mov rsi, r12
    rsi = v5931;

    // 0x140ab6077: xor rsi, rax
    rsi = v5935;

    // 0x140ab607e: mov rcx, rsi
    rcx = v5946;

    // 0x140ab6085: mov rdx, rsi
    rdx = v5946;

    // 0x140ab608c: shr rdx, cl
    rdx = v5961;

    // 0x140ab609c: mov r9, r12
    r9 = v5931;

    // 0x140ab609f: xor r9, r8
    r9 = v5982;

    // 0x140ab60a6: mov rcx, r9
    rcx = v5993;

    // 0x140ab60ad: mov rsi, r9
    rsi = v5993;

    // 0x140ab60cf: mov r8, r12
    r8 = v5931;

    // 0x140ab60d2: xor r8, rax
    r8 = v6044;

    // 0x140ab60d9: mov rcx, r8
    rcx = v6055;

    // 0x140ab60e0: mov r9, r8
    r9 = v6055;

    // 0x140ab60f7: mov rsi, rcx
    rsi = v6086;

    // 0x140ab6131: mov r8, r12
    r8 = v5931;

    // 0x140ab6134: xor r8, rsi
    r8 = v6160;

    // 0x140ab613b: mov rcx, r8
    rcx = v6171;

    // 0x140ab6142: mov r9, r8
    r9 = v6171;

    // 0x140ab617e: mov rsi, rdi
    rsi = v5900;

    // 0x140ab618e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3117;

    // 0x140ab61ac: mov r10, rsi
    r10 = v6256;

    // 0x140ab61e9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2881;

    // 0x140ab6205: add rsi, r8
    rsi = v6385;

    // 0x140ab6208: imul rax, qword ptr [rbp - 0x40]
    rax = t162;

    // 0x140ab6211: sub rcx, rax
    rcx = t163;

    // 0x140ab6214: sub rsi, rax
    rsi = t164;

    // 0x140ab621e: add rax, r9
    rax = t165;

    // 0x140ab6221: mov r8, qword ptr [rbp - 0x10]
    r8 = v3257;

    // 0x140ab6225: imul rcx, r8
    rcx = v6409;

    // 0x140ab6229: add rax, rcx
    rax = t166;

    // 0x140ab6233: sub rsi, rcx
    rsi = t167;

    // 0x140ab6240: add rax, rsi
    rax = t168;

    // 0x140ab6254: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3091;

    // 0x140ab6258: sub rcx, rdi
    rcx = t169;

    // 0x140ab625b: sub rcx, rax
    rcx = t170;

    // 0x140ab625e: mov rsi, rcx
    rsi = v6508;

    // 0x140ab626b: add rcx, rsi
    rcx = t171;

    // 0x140ab626e: imul rcx, r8
    rcx = v6520;

    // 0x140ab6282: sub rsi, rcx
    rsi = t172;

    // 0x140ab628f: add r8, rsi
    r8 = t173;

    // 0x140ab6295: add rax, rcx
    rax = t174;

    // 0x140ab62a2: add rcx, rax
    rcx = t175;

    // 0x140ab62a5: mov r11, qword ptr [rbp - 0x38]
    r11 = v2858;

    // 0x140ab62a9: imul r8, r11
    r8 = v6559;

    // 0x140ab62ad: add rcx, r8
    rcx = t176;

    // 0x140ab62d8: mov rax, r9
    rax = v6425;

    // 0x140ab62e2: mov rdi, rsi
    rdi = v6653;

    // 0x140ab62e5: sub rdi, rbx
    rdi = v6661;

    // 0x140ab62e8: mov r9, rdi
    r9 = v6663;

    // 0x140ab62eb: add rbx, rax
    rbx = v6649;

    // 0x140ab62f9: add rax, rcx
    rax = v6649;

    // 0x140ab6303: sub rsi, rcx
    rsi = v6653;

    // 0x140ab6310: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3414;

    // 0x140ab6317: xor r8, rax
    r8 = t177;

    // 0x140ab631a: imul r8, rax
    r8 = t178;

    // 0x140ab631e: mov rcx, r8
    rcx = v6734;

    // 0x140ab6321: shr rcx, 0x3c
    rcx = t179;

    // 0x140ab6325: mov rdi, r8
    rdi = v6734;

    // 0x140ab6328: shr rdi, 0x20
    rdi = t180;

    // 0x140ab632c: shr rdi, cl
    rdi = t181;

    // 0x140ab632f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5096;

    // 0x140ab6336: imul r9, rcx
    r9 = v6671;

    // 0x140ab6341: imul rsi, rcx
    rsi = v6715;

    // 0x140ab634c: xor rdi, r8
    rdi = t182;

    // 0x140ab634f: imul rdi, rax
    rdi = t183;

    // 0x140ab635d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3399;

    // 0x140ab6364: mov r9, rsi
    r9 = v6808;

    // 0x140ab6367: xor r9, r8
    r9 = v6806;

    // 0x140ab636e: mov rcx, r9
    rcx = v6819;

    // 0x140ab6375: mov rax, r9
    rax = v6819;

    // 0x140ab637f: xor rdi, qword ptr [rbp - 0x68]
    rdi = t184;

    // 0x140ab6394: mov r9, rsi
    r9 = v6808;

    // 0x140ab6397: xor r9, r8
    r9 = v6866;

    // 0x140ab639e: mov rcx, r9
    rcx = v6877;

    // 0x140ab63a5: mov r10, r9
    r10 = v6877;

    // 0x140ab63d0: mov rbx, rsi
    rbx = v6808;

    // 0x140ab63d3: xor rbx, r10
    rbx = v6933;

    // 0x140ab63da: mov rcx, rbx
    rcx = v6944;

    // 0x140ab63e1: mov r9, rbx
    r9 = v6944;

    // 0x140ab63ff: mov rbx, rsi
    rbx = v6808;

    // 0x140ab6402: xor rbx, r10
    rbx = v6991;

    // 0x140ab6409: mov rcx, rbx
    rcx = v7002;

    // 0x140ab6410: mov r15, rbx
    r15 = v7002;

    // 0x140ab642a: mov r8, rcx
    r8 = v7040;

    // 0x140ab643e: mov rax, qword ptr [rbp - 0x18]
    rax = v6470;

    // 0x140ab6442: imul rax, r11
    rax = v7078;

    // 0x140ab6454: sub r11, rdi
    r11 = t185;

    // 0x140ab6457: mov r10, qword ptr [rbp - 0x30]
    r10 = v2807;

    // 0x140ab645e: mov r14, qword ptr [rbp - 0x10]
    r14 = v3257;

    // 0x140ab6465: mov rsi, rax
    rsi = v7111;

    // 0x140ab648a: mov rax, qword ptr [rbp - 0xb8]
    rax = v4655;

    // 0x140ab6491: or rax, qword ptr [rbp - 0xc0]
    rax = t186;

    // 0x140ab649d: setne al
    rax = t187;

    // 0x140ab64a0: and eax, ecx
    rax = t188;

    // 0x140ab64a2: mov r9, rax
    r9 = v7190;

    // 0x140ab64b6: xor r12, rax
    r12 = v7210;

    // 0x140ab64bd: mov rcx, r12
    rcx = v7219;

    // 0x140ab64c4: mov r8, r12
    r8 = v7219;

    // 0x140ab64df: mov rax, r9
    rax = v7197;

    // 0x140ab64e2: or rax, rsi
    rax = t189;

    // 0x140ab64ec: imul r11, rax
    r11 = t190;

    // 0x140ab64f7: lea r9, [rdi + r11]
    r9 = t191;

    // 0x140ab64fb: mov rax, r8
    rax = v7259;

    // 0x140ab64fe: sub rax, r9
    rax = t192;

    // 0x140ab650b: add rcx, rax
    rcx = t193;

    // 0x140ab650e: mov r12, rcx
    r12 = v7326;

    // 0x140ab651b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3104;

    // 0x140ab651f: mov rax, rsi
    rax = v7338;

    // 0x140ab6522: xor rax, r8
    rax = t194;

    // 0x140ab6525: imul rax, r8
    rax = t195;

    // 0x140ab6529: mov rcx, rax
    rcx = v7349;

    // 0x140ab652c: shr rcx, 0x3c
    rcx = t196;

    // 0x140ab6530: mov rdx, rax
    rdx = v7349;

    // 0x140ab6533: shr rdx, 0x20
    rdx = t197;

    // 0x140ab6537: shr rdx, cl
    rdx = t198;

    // 0x140ab653a: xor rdx, rax
    rdx = t199;

    // 0x140ab6547: mov r15, rsi
    r15 = v7338;

    // 0x140ab654a: xor r15, rbx
    r15 = t200;

    // 0x140ab654d: imul r15, rbx
    r15 = t201;

    // 0x140ab6551: mov rcx, r15
    rcx = v7396;

    // 0x140ab6554: shr rcx, 0x3c
    rcx = t202;

    // 0x140ab6558: mov rax, r15
    rax = v7396;

    // 0x140ab655b: shr rax, 0x20
    rax = t203;

    // 0x140ab655f: shr rax, cl
    rax = t204;

    // 0x140ab6562: imul rdx, r8
    rdx = t205;

    // 0x140ab6566: xor rax, r15
    rax = t206;

    // 0x140ab6569: imul rax, rbx
    rax = t207;

    // 0x140ab656d: xor rdx, rax
    rdx = t208;

    // 0x140ab657a: mov rbx, rsi
    rbx = v7338;

    // 0x140ab657d: xor rbx, r8
    rbx = t209;

    // 0x140ab6580: imul rbx, r8
    rbx = t210;

    // 0x140ab6584: mov rcx, rbx
    rcx = v7458;

    // 0x140ab6587: shr rcx, 0x3c
    rcx = t211;

    // 0x140ab658b: mov r15, rbx
    r15 = v7458;

    // 0x140ab658e: shr r15, 0x20
    r15 = t212;

    // 0x140ab6592: shr r15, cl
    r15 = t213;

    // 0x140ab659f: xor rcx, rdx
    rcx = t214;

    // 0x140ab65a2: mov r11, rcx
    r11 = v7489;

    // 0x140ab65ac: xor r15, rbx
    r15 = t215;

    // 0x140ab65af: imul r15, r8
    r15 = t216;

    // 0x140ab65b3: xor r15, rax
    r15 = t217;

    // 0x140ab65c0: xor rcx, r15
    rcx = t218;

    // 0x140ab65c3: mov r15, rcx
    r15 = v7529;

    // 0x140ab65d7: mov r8, rsi
    r8 = v7338;

    // 0x140ab65da: xor r8, rdx
    r8 = t219;

    // 0x140ab65dd: imul r8, rdx
    r8 = t220;

    // 0x140ab65e1: mov rcx, r8
    rcx = v7560;

    // 0x140ab65e4: shr rcx, 0x3c
    rcx = t221;

    // 0x140ab65e8: mov rbx, r8
    rbx = v7560;

    // 0x140ab65eb: shr rbx, 0x20
    rbx = t222;

    // 0x140ab65ef: shr rbx, cl
    rbx = t223;

    // 0x140ab65f2: xor rbx, r8
    rbx = t224;

    // 0x140ab65f5: imul rbx, rdx
    rbx = t225;

    // 0x140ab65f9: xor rbx, rax
    rbx = t226;

    // 0x140ab6606: xor rdx, rbx
    rdx = t227;

    // 0x140ab6610: mov r8, r14
    r8 = v7109;

    // 0x140ab6625: mov rcx, r15
    rcx = v7536;

    // 0x140ab6628: or rcx, r11
    rcx = t228;

    // 0x140ab662b: or rcx, rdx
    rcx = t229;

    // 0x140ab6633: sete cl
    rcx = t230;

    // 0x140ab6636: and ecx, r8d
    rcx = t231;

    // 0x140ab6639: mov r13, rcx
    r13 = v7683;

    // 0x140ab664a: xor rsi, r8
    rsi = t232;

    // 0x140ab664d: imul rsi, r8
    rsi = t233;

    // 0x140ab6651: mov rcx, rsi
    rcx = v7712;

    // 0x140ab6654: shr rcx, 0x3c
    rcx = t234;

    // 0x140ab6658: mov rdx, rsi
    rdx = v7712;

    // 0x140ab665b: shr rdx, 0x20
    rdx = t235;

    // 0x140ab665f: shr rdx, cl
    rdx = t236;

    // 0x140ab6662: xor rdx, rsi
    rdx = t237;

    // 0x140ab6665: imul rdx, r8
    rdx = t238;

    // 0x140ab6669: xor rdx, rax
    rdx = t239;

    // 0x140ab666c: add r9, r12
    r9 = v7312;

    // 0x140ab666f: sub rdx, r9
    rdx = t240;

    // 0x140ab667c: mov r11, qword ptr [rbp - 0x48]
    r11 = v5279;

    // 0x140ab6680: mov r15, r11
    r15 = v7777;

    // 0x140ab6683: xor r15, rax
    r15 = v7775;

    // 0x140ab668a: mov rcx, r15
    rcx = v7788;

    // 0x140ab6691: mov rbx, r15
    rbx = v7788;

    // 0x140ab66a5: add r14, rdx
    r14 = t241;

    // 0x140ab66b9: mov r15, r11
    r15 = v7777;

    // 0x140ab66bc: xor r15, rax
    r15 = v7838;

    // 0x140ab66c3: mov rcx, r15
    rcx = v7849;

    // 0x140ab66ca: mov rdx, r15
    rdx = v7849;

    // 0x140ab66e8: mov r15, r11
    r15 = v7777;

    // 0x140ab66eb: xor r15, rax
    r15 = v7896;

    // 0x140ab66f2: mov rcx, r15
    rcx = v7907;

    // 0x140ab66f9: mov r12, r15
    r12 = v7907;

    // 0x140ab6727: imul r14, r13
    r14 = t242;

    // 0x140ab672e: mov r13, qword ptr [rbp - 0x38]
    r13 = v2858;

    // 0x140ab6735: add r9, r14
    r9 = t243;

    // 0x140ab6742: sub rsi, r9
    rsi = t244;

    // 0x140ab674d: imul rsi, rax
    rsi = v7997;

    // 0x140ab6761: mov rax, r11
    rax = v7777;

    // 0x140ab6764: xor rax, r15
    rax = v8031;

    // 0x140ab676b: mov rcx, rax
    rcx = v8042;

    // 0x140ab6772: mov r12, rax
    r12 = v8042;

    // 0x140ab677c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6277;

    // 0x140ab6783: mov r8, qword ptr [rbp - 0x120]
    r8 = v6673;

    // 0x140ab678a: mov r10, qword ptr [rbp - 0x110]
    r10 = v6765;

    // 0x140ab6795: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6441;

    // 0x140ab679c: mov r8, qword ptr [rbp - 0x18]
    r8 = v7080;

    // 0x140ab67a0: mov r10, qword ptr [rbp - 0x98]
    r10 = v6599;

    // 0x140ab67c7: mov rax, qword ptr [rbp - 0x128]
    rax = v6696;

    // 0x140ab67ce: mov r8, qword ptr [rbp - 0x118]
    r8 = v6780;

    // 0x140ab67d5: mov rax, qword ptr [r8 + rax]
    rax = v8071;

    // 0x140ab67e3: mov r12, rcx
    r12 = v8164;

    // 0x140ab67f0: xor r11, r8
    r11 = v8168;

    // 0x140ab67f7: mov rcx, r11
    rcx = v8177;

    // 0x140ab67fe: mov rax, r11
    rax = v8177;

    // 0x140ab681c: add r9, rsi
    r9 = t245;

    // 0x140ab681f: sub rax, r9
    rax = t246;

    // 0x140ab682c: add rcx, rax
    rcx = t247;

    // 0x140ab682f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2944;

    // 0x140ab683a: mov r11, r12
    r11 = v8208;

    // 0x140ab6844: neg r9
    r9 = t248;

    // 0x140ab6847: sub r9, rcx
    r9 = v8296;

    // 0x140ab6854: add rax, r9
    rax = t249;

    // 0x140ab6857: add rdi, qword ptr [rbp - 0xf0]
    rdi = t250;

    // 0x140ab685e: add rdi, qword ptr [rbp - 0x100]
    rdi = t251;

    // 0x140ab6865: add rdi, qword ptr [rbp - 0xf8]
    rdi = v8330;

    // 0x140ab686c: add rdi, r14
    rdi = t252;

    // 0x140ab686f: add rdi, rsi
    rdi = t253;

    // 0x140ab6872: add rdi, rcx
    rdi = v8354;

    // 0x140ab687f: add rcx, rdi
    rcx = t254;

    // 0x140ab6882: mov rsi, rcx
    rsi = v8372;

    // 0x140ab6888: mov r14, qword ptr [rbp - 0x30]
    r14 = v2807;

    // 0x140ab6895: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4853;

    // 0x140ab689c: mov rdx, r15
    rdx = v8403;

    // 0x140ab68a6: mov r13, rdi
    r13 = v8382;

    // 0x140ab68b0: add rsi, rax
    rsi = v8380;

    // 0x140ab68c1: mov rsi, rax
    rsi = v8450;

    // 0x140ab68c4: mov r10, qword ptr [rbp - 0x78]
    r10 = v3065;

    // 0x140ab68c8: sub rsi, r10
    rsi = t255;

    // 0x140ab68cb: add rdx, rsi
    rdx = v8456;

    // 0x140ab68eb: imul ecx, dword ptr [rbp - 0x148]
    rcx = t256;

    // 0x140ab68fc: add r8d, ecx
    r8 = t257;

    // 0x140ab68ff: add r8d, 0x8b7aff4a
    r8 = t258;

    // 0x140ab690f: mov ebx, r8d
    rbx = t258;

    // 0x140ab6912: shr ebx, cl
    rbx = t259;

    // 0x140ab6914: mov r9, qword ptr [rbp - 0x20]
    r9 = v7147;

    // 0x140ab6924: shl r8d, cl
    r8 = t260;

    // 0x140ab6927: or r9d, dword ptr [rbp - 0x40]
    r9 = t100;

    // 0x140ab692f: or r8d, ebx
    r8 = t261;

    // 0x140ab693c: imul rdi, r8
    rdi = t262;

    // 0x140ab6940: imul rdx, r9
    rdx = t263;

    // 0x140ab6944: add rdi, rsi
    rdi = t264;

    // 0x140ab6947: sub rdi, rdx
    rdi = t265;

    // 0x140ab694a: mov r12, qword ptr [rbp - 0x68]
    r12 = v7111;

    // 0x140ab694e: imul rdi, r12
    rdi = v8643;

    // 0x140ab695c: mov r9, r14
    r9 = v8384;

    // 0x140ab6962: add r10, rdx
    r10 = t266;

    // 0x140ab6965: sub rcx, r10
    rcx = t267;

    // 0x140ab6968: sub rcx, rdi
    rcx = t268;

    // 0x140ab6975: add r8, rcx
    r8 = t269;

    // 0x140ab6981: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3872;

    // 0x140ab698b: add r9, rsi
    r9 = v8456;

    // 0x140ab698e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7629;

    // 0x140ab6992: or rcx, qword ptr [rbp - 0x10]
    rcx = v7683;

    // 0x140ab6996: imul r8, rcx
    r8 = t270;

    // 0x140ab699a: mov rbx, rcx
    rbx = v8738;

    // 0x140ab69a1: add rdx, rdi
    rdx = t271;

    // 0x140ab69a4: add rdx, r8
    rdx = t272;

    // 0x140ab69a7: sub r9, rdx
    r9 = t273;

    // 0x140ab69aa: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8005;

    // 0x140ab69ae: imul r9, rsi
    r9 = v8778;

    // 0x140ab69b2: add rdx, r9
    rdx = t274;

    // 0x140ab69b5: sub rax, rdx
    rax = t275;

    // 0x140ab69b8: mov rcx, r10
    rcx = v8668;

    // 0x140ab69bb: add rcx, rdi
    rcx = t276;

    // 0x140ab69be: add rcx, r8
    rcx = t277;

    // 0x140ab69c1: add rcx, r9
    rcx = t278;

    // 0x140ab69ce: add rdx, rcx
    rdx = t279;

    // 0x140ab69d1: or r11, r13
    r11 = v8418;

    // 0x140ab69dc: add rdx, rax
    rdx = v8836;

    // 0x140ab69e3: mov rax, qword ptr [rbp - 0x178]
    rax = v3078;

    // 0x140ab69ea: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8151;

    // 0x140ab69f1: sub rcx, rax
    rcx = t280;

    // 0x140ab69f4: imul rcx, rbx
    rcx = t281;

    // 0x140ab69f8: mov r13, qword ptr [rbp - 0x48]
    r13 = v5279;

    // 0x140ab69fc: sub r13, rax
    r13 = t282;

    // 0x140ab69ff: sub r13, rcx
    r13 = t283;

    // 0x140ab6a02: imul r13, rsi
    r13 = v8911;

    // 0x140ab6a06: add r13, rcx
    r13 = t284;

    // 0x140ab6a09: add rax, r13
    rax = t285;

    // 0x140ab6a0c: neg r13
    r13 = t286;

    // 0x140ab6a13: add r13, rax
    r13 = v8931;

    // 0x140ab6a16: mov r9, r15
    r9 = v8403;

    // 0x140ab6a1c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3156;

    // 0x140ab6a29: mov r8, rcx
    r8 = v8963;

    // 0x140ab6a41: mov rcx, r15
    rcx = v8403;

    // 0x140ab6a54: mov r10, r8
    r10 = v8974;

    // 0x140ab6a57: mov rsi, r8
    rsi = v8974;

    // 0x140ab6a8b: or r14, r8
    r14 = v9125;

    // 0x140ab6af3: or r14, r9
    r14 = v9321;

    // 0x140ab6af6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8738;

    // 0x140ab6afa: or rcx, r12
    rcx = t287;

    // 0x140ab6afd: or rcx, qword ptr [rbp - 0x130]
    rcx = t288;

    // 0x140ab6b08: mov r15, qword ptr [rbp - 0x50]
    r15 = v3130;

    // 0x140ab6b0c: sub r15, r14
    r15 = v9362;

    // 0x140ab6b13: imul r15, rcx
    r15 = t289;

    // 0x140ab6b1d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3872;

    // 0x140ab6b2a: mov rax, r8
    rax = v9389;

    // 0x140ab6b63: or rdi, rsi
    rdi = v9466;

    // 0x140ab6bbd: or rcx, rax
    rcx = v9635;

    // 0x140ab6bc0: sub rcx, r14
    rcx = v9642;

    // 0x140ab6bc3: lea rax, [r15 + r14]
    rax = v9383;

    // 0x140ab6bc7: sub rcx, r15
    rcx = t290;

    // 0x140ab6bca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9364;

    // 0x140ab6bce: sub rdx, r15
    rdx = t291;

    // 0x140ab6bd1: mov r15, qword ptr [rbp - 0x60]
    r15 = v8005;

    // 0x140ab6bd5: imul rcx, r15
    rcx = v9659;

    // 0x140ab6bd9: add rax, rcx
    rax = t292;

    // 0x140ab6bdc: sub rdx, rcx
    rdx = t293;

    // 0x140ab6bdf: mov r12, qword ptr [rbp - 0x78]
    r12 = v8844;

    // 0x140ab6be7: add rdx, rax
    rdx = v9683;

    // 0x140ab6bee: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2807;

    // 0x140ab6bfa: mov r11, qword ptr [rbp - 0x170]
    r11 = v4176;

    // 0x140ab6c11: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3414;

    // 0x140ab6c18: mov rax, rdi
    rax = v9756;

    // 0x140ab6c1b: xor rax, rdx
    rax = t294;

    // 0x140ab6c1e: imul rax, rdx
    rax = t295;

    // 0x140ab6c22: mov rcx, rax
    rcx = v9767;

    // 0x140ab6c25: shr rcx, 0x3c
    rcx = t296;

    // 0x140ab6c29: mov rsi, rax
    rsi = v9767;

    // 0x140ab6c2c: shr rsi, 0x20
    rsi = t297;

    // 0x140ab6c30: shr rsi, cl
    rsi = t298;

    // 0x140ab6c33: xor eax, esi
    rax = t299;

    // 0x140ab6c35: imul edx, eax
    rdx = t300;

    // 0x140ab6c42: mov rsi, rdi
    rsi = v9756;

    // 0x140ab6c45: xor rsi, rax
    rsi = t301;

    // 0x140ab6c48: imul rsi, rax
    rsi = t302;

    // 0x140ab6c4c: mov rcx, rsi
    rcx = v9820;

    // 0x140ab6c4f: mov rdi, rsi
    rdi = v9820;

    // 0x140ab6c52: shr rcx, 0x3c
    rcx = t303;

    // 0x140ab6c56: shr rsi, 0x20
    rsi = t304;

    // 0x140ab6c5a: shr rsi, cl
    rsi = t305;

    // 0x140ab6c5d: xor edi, esi
    rdi = t306;

    // 0x140ab6c5f: imul eax, edi
    rax = t307;

    // 0x140ab6c62: xor eax, edx
    rax = t308;

    // 0x140ab6c72: xor al, 0x89
    rax = t309;

    // 0x140ab6c74: add al, 0xa4
    rax = t310;

    // 0x140ab6c76: mov ecx, eax
    rcx = t311;

    // 0x140ab6c89: add r11, rcx
    r11 = v9903;

    // 0x140ab6c91: sub rcx, r11
    rcx = v9903;

    // 0x140ab6c94: mov r9, qword ptr [rbp - 0x88]
    r9 = v2794;

    // 0x140ab6c9b: add r9, rcx
    r9 = v9919;

    // 0x140ab6ca8: add rax, r9
    rax = v9937;

    // 0x140ab6cab: mov r10, qword ptr [rbp - 0x68]
    r10 = v7111;

    // 0x140ab6caf: imul rax, r10
    rax = v9939;

    // 0x140ab6cc0: add rsi, rcx
    rsi = v9955;

    // 0x140ab6cd0: add r8, rcx
    r8 = v9972;

    // 0x140ab6cd3: mov rdx, rcx
    rdx = v9919;

    // 0x140ab6ce6: mov r14, qword ptr [rbp - 0x70]
    r14 = v7629;

    // 0x140ab6cf1: sub rsi, rcx
    rsi = v10013;

    // 0x140ab6d01: imul rdx, qword ptr [rbp - 0x10]
    rdx = t312;

    // 0x140ab6d09: sub r8, rcx
    r8 = v10043;

    // 0x140ab6d0c: sub r8, rdx
    r8 = t313;

    // 0x140ab6d19: add rsi, r8
    rsi = t314;

    // 0x140ab6d1f: sub r9, rcx
    r9 = v10077;

    // 0x140ab6d22: mov r8, r11
    r8 = v9915;

    // 0x140ab6d25: add r8, rdi
    r8 = v9872;

    // 0x140ab6d28: add r8, rax
    r8 = v9949;

    // 0x140ab6d2b: add r8, rcx
    r8 = v10103;

    // 0x140ab6d2e: mov rax, r9
    rax = v10085;

    // 0x140ab6d31: sub rax, rdx
    rax = t315;

    // 0x140ab6d34: add r8, rdx
    r8 = t316;

    // 0x140ab6d37: mov r9, r15
    r9 = v9677;

    // 0x140ab6d3a: imul rsi, r15
    rsi = v10069;

    // 0x140ab6d3e: sub rax, rsi
    rax = t317;

    // 0x140ab6d41: add r8, rsi
    r8 = t318;

    // 0x140ab6d44: mov rdi, r12
    rdi = v9699;

    // 0x140ab6d4b: add r8, rax
    r8 = v10151;

    // 0x140ab6d4e: mov r12, r8
    r12 = v10165;

    // 0x140ab6d5b: mov rcx, rbx
    rcx = v9724;

    // 0x140ab6d69: or rdx, qword ptr [rbp - 0x190]
    rdx = v2826;

    // 0x140ab6d70: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3143;

    // 0x140ab6d77: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3399;

    // 0x140ab6d7e: sub rcx, rsi
    rcx = v10204;

    // 0x140ab6d81: or rdx, rdi
    rdx = v10159;

    // 0x140ab6d88: add rdx, rsi
    rdx = v10206;

    // 0x140ab6d8b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3156;

    // 0x140ab6da2: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7609;

    // 0x140ab6da9: or rsi, qword ptr [rbp - 0x140]
    rsi = t319;

    // 0x140ab6db0: or rsi, qword ptr [rbp - 0xb0]
    rsi = t320;

    // 0x140ab6db7: setne bl
    rbx = t321;

    // 0x140ab6dba: mov r8, qword ptr [rbp - 0x150]
    r8 = v6227;

    // 0x140ab6dc8: mov sil, byte ptr [rbp - 1]
    rsi = t322;

    // 0x140ab6dcc: or bl, sil
    rbx = t321;

    // 0x140ab6dd6: mov r8, qword ptr [rbp - 0x168]
    r8 = v2673;

    // 0x140ab6ddd: mov r11, qword ptr [rbp - 0x38]
    r11 = v8431;

    // 0x140ab6de4: mov r15, qword ptr [rbp - 0x40]
    r15 = v8866;

    // 0x140ab6df0: mov r15, qword ptr [rbp - 0x50]
    r15 = v9705;

    // 0x140ab6e09: mov r12, r8
    r12 = v10298;

    // 0x140ab6e12: movzx esi, bl
    rsi = t323;

    // 0x140ab6e18: and edx, esi
    rdx = t324;

    // 0x140ab6e1a: or rdx, r9
    rdx = t325;

    // 0x140ab6e1d: or rdx, rdi
    rdx = v10397;

    // 0x140ab6e20: imul rdx, rcx
    rdx = t326;

    // 0x140ab6e31: add rcx, rdx
    rcx = t327;

    // 0x140ab6e3b: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3169;

    // 0x140ab6e42: mov rax, qword ptr [rbp - 0x48]
    rax = v5279;

    // 0x140ab6e46: sub rcx, rax
    rcx = v10444;

    // 0x140ab6e49: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9344;

    // 0x140ab6e4d: imul rsi, rcx
    rsi = t328;

    // 0x140ab6e51: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4853;

    // 0x140ab6e58: sub rdx, rax
    rdx = v10462;

    // 0x140ab6e5b: add rax, rsi
    rax = v10458;

    // 0x140ab6e5e: sub rdx, rsi
    rdx = t329;

    // 0x140ab6e61: sub rcx, rsi
    rcx = t330;

    // 0x140ab6e64: imul rdx, r9
    rdx = v10480;

    // 0x140ab6e68: add rax, rdx
    rax = t331;

    // 0x140ab6e6b: sub rcx, rdx
    rcx = t332;

    // 0x140ab6e72: add rcx, rax
    rcx = v10500;

    // 0x140ab6e86: imul rax, r10
    rax = v10539;

    // 0x140ab6e94: imul rcx, r10
    rcx = v10545;

    // 0x140ab6eb0: sub rcx, rdx
    rcx = v10547;

    // 0x140ab6ec4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8208;

    // 0x140ab6ecf: sub rcx, rsi
    rcx = v10573;

    // 0x140ab6ee6: add rax, rdx
    rax = v10623;

    // 0x140ab6ee9: add rax, rsi
    rax = v10631;

    // 0x140ab6ef9: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v8382;

    // 0x140ab6f04: add rcx, rdi
    rcx = v10649;

    // 0x140ab6f18: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7279;

    // 0x140ab6f1f: imul rax, rcx
    rax = t333;

    // 0x140ab6f2d: imul rdx, rcx
    rdx = t334;

    // 0x140ab6f3b: add rcx, rdx
    rcx = t335;

    // 0x140ab6f42: sub rdx, rcx
    rdx = v10692;

    // 0x140ab6f4f: add rsi, rdx
    rsi = t336;

    // 0x140ab6f52: imul rsi, qword ptr [rbp - 0x10]
    rsi = t337;

    // 0x140ab6f57: sub rdx, rsi
    rdx = t338;

    // 0x140ab6f64: add rdi, rdx
    rdi = t339;

    // 0x140ab6f67: imul rdi, r9
    rdi = v10742;

    // 0x140ab6f6b: sub rdx, rdi
    rdx = t340;

    // 0x140ab6f78: add r8, rdx
    r8 = t341;

    // 0x140ab6f7f: sub rdx, r8
    rdx = v10754;

    // 0x140ab6f8c: add r9, rdx
    r9 = t342;

    // 0x140ab6f93: add rax, qword ptr [rbp - 0x80]
    rax = t343;

    // 0x140ab6f97: add rax, rcx
    rax = v10798;

    // 0x140ab6f9a: add rax, rsi
    rax = t344;

    // 0x140ab6f9d: add rax, rdi
    rax = t345;

    // 0x140ab6fa0: add rax, r8
    rax = v10822;

    // 0x140ab6fa3: add rax, r9
    rax = v10830;

    // 0x140ab6fb0: add rcx, rax
    rcx = t346;

    // 0x140ab6fb3: add rcx, r11
    rcx = t347;

    // 0x140ab6fbd: pop rbp
    rbp = v2057;

    // 0x1403e21d3: mov rsp, r12
    rsp = v10372;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10313;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8951;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v10337;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10173;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10227;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10425;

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
    rdx = v10520;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10896;

    // 0x14014ff7b: mov rax, rcx
    rax = v10890;

    // 0x14014ff88: mov r10, rsi
    r10 = v11024;

    // 0x14014ff8b: imul r10, r8
    r10 = t348;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11032;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t349;

    // 0x14014ff96: mov rcx, r10
    rcx = v11032;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t350;

    // 0x14014ff9d: shr rbx, cl
    rbx = t351;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10946;

    // 0x14014ffa3: xor rbx, r10
    rbx = t352;

    // 0x14014ffa6: imul rbx, r8
    rbx = t353;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t354;

    // 0x14014ffad: shl rax, 0x30
    rax = t355;

    // 0x14014ffb1: or rax, r9
    rax = t356;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t357;

    // 0x14014ffc9: neg rcx
    rcx = t358;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t359;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t360;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t361;

    // 0x14014fff8: imul rdx, rbx
    rdx = t362;

    // 0x140150003: sub r9, rdx
    r9 = t363;

    // 0x140150006: mov rdx, rax
    rdx = v11088;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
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
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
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
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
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
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t406;
    *(uint8_t*)0x7fff001fef3e = t407;
    *(uint8_t*)0x7fff001fef3d = t408;
    *(uint8_t*)0x7fff001fef3c = t409;
    *(uint8_t*)0x7fff001fef3b = t410;
    *(uint8_t*)0x7fff001fef3a = t411;
    *(uint8_t*)0x7fff001fef39 = t412;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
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
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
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
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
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
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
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

    // 0x1404271e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fbd8f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fbd90a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ab571d: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ab5738: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x140ab5753: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1f7065d5bbd988ab;

    // 0x140ab5759: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2826;

    // 0x140ab576c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1f7065d5bbd988ac;

    // 0x140ab57de: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x140ab5806: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2944;

    // 0x140ab580d: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x140ab5818: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x66;
    *(uint8_t*)0x7fff001fed46 = 0x3d;
    *(uint8_t*)0x7fff001fed45 = 0x23;
    *(uint8_t*)0x7fff001fed44 = 0xfc;
    *(uint8_t*)0x7fff001fed43 = 0xb3;
    *(uint8_t*)0x7fff001fed42 = 0x48;
    *(uint8_t*)0x7fff001fed41 = 0x9b;
    *(uint64_t*)0x7fff001fed40 = v3048;

    // 0x140ab5828: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t448;
    *(uint8_t*)0x7fff001fedbe = t449;
    *(uint8_t*)0x7fff001fedbd = t450;
    *(uint8_t*)0x7fff001fedbc = t451;
    *(uint8_t*)0x7fff001fedbb = t452;
    *(uint8_t*)0x7fff001fedba = t453;
    *(uint8_t*)0x7fff001fedb9 = t454;
    *(uint64_t*)0x7fff001fedb8 = v3065;

    // 0x140ab5831: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t455;
    *(uint8_t*)0x7fff001fecbe = t456;
    *(uint8_t*)0x7fff001fecbd = t457;
    *(uint8_t*)0x7fff001fecbc = t458;
    *(uint8_t*)0x7fff001fecbb = t459;
    *(uint8_t*)0x7fff001fecba = t460;
    *(uint8_t*)0x7fff001fecb9 = t461;
    *(uint64_t*)0x7fff001fecb8 = v3078;

    // 0x140ab583d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t462;
    *(uint8_t*)0x7fff001fedc6 = t463;
    *(uint8_t*)0x7fff001fedc5 = t464;
    *(uint8_t*)0x7fff001fedc4 = t465;
    *(uint8_t*)0x7fff001fedc3 = t466;
    *(uint8_t*)0x7fff001fedc2 = t467;
    *(uint8_t*)0x7fff001fedc1 = t468;
    *(uint64_t*)0x7fff001fedc0 = v3091;

    // 0x140ab5849: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v3104;

    // 0x140ab5855: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3117;

    // 0x140ab5861: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t476;
    *(uint8_t*)0x7fff001fede6 = t477;
    *(uint8_t*)0x7fff001fede5 = t478;
    *(uint8_t*)0x7fff001fede4 = t479;
    *(uint8_t*)0x7fff001fede3 = t480;
    *(uint8_t*)0x7fff001fede2 = t481;
    *(uint8_t*)0x7fff001fede1 = t482;
    *(uint64_t*)0x7fff001fede0 = v3130;

    // 0x140ab586d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t483;
    *(uint8_t*)0x7fff001fecb6 = t484;
    *(uint8_t*)0x7fff001fecb5 = t485;
    *(uint8_t*)0x7fff001fecb4 = t486;
    *(uint8_t*)0x7fff001fecb3 = t487;
    *(uint8_t*)0x7fff001fecb2 = t488;
    *(uint8_t*)0x7fff001fecb1 = t489;
    *(uint64_t*)0x7fff001fecb0 = v3143;

    // 0x140ab587c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3156;

    // 0x140ab588b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t490;
    *(uint8_t*)0x7fff001fecae = t491;
    *(uint8_t*)0x7fff001fecad = t492;
    *(uint8_t*)0x7fff001fecac = t493;
    *(uint8_t*)0x7fff001fecab = t494;
    *(uint8_t*)0x7fff001fecaa = t495;
    *(uint8_t*)0x7fff001feca9 = t496;
    *(uint64_t*)0x7fff001feca8 = v3169;

    // 0x140ab589a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2858;

    // 0x140ab589e: mov dword ptr [rdx + r14], eax
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint32_t*)0x7fff001ff078 = 0x0;

    // 0x140ab58b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb46e4b1048d3800f;

    // 0x140ab58bc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ab58cc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb46e4b1048d38010;

    // 0x140ab58cf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xcb;
    *(uint8_t*)0x7fff001fee06 = 0xc0;
    *(uint8_t*)0x7fff001fee05 = 0x54;
    *(uint8_t*)0x7fff001fee04 = 0x33;
    *(uint8_t*)0x7fff001fee03 = 0xaf;
    *(uint8_t*)0x7fff001fee02 = 0xbe;
    *(uint8_t*)0x7fff001fee01 = 0xf5;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x140ab58d6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140ab5963: lea ebx, [rdx + r10]
    *(bytes<0>*)<sym> = t497;

    // 0x140ab5967: and ebx, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x140ab596a: lea ecx, [rdx + r10]
    *(bytes<0>*)<sym> = t497;

    // 0x140ab596e: add ecx, 8
    *(bytes<0>*)<sym> = t499;

    // 0x140ab5971: and ecx, r12d
    *(bytes<0>*)<sym> = t500;

    // 0x140ab5977: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3399;

    // 0x140ab5991: cmp r8d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x140ab5997: lea r8d, [rax + rsi]
    *(bytes<0>*)<sym> = t502;

    // 0x140ab599f: and r11d, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x140ab59a2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x140ab59a4: adc r9d, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x140ab59b1: and ebx, r12d
    *(bytes<0>*)<sym> = t506;

    // 0x140ab59bf: cmp ebx, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x140ab59c2: mov ebx, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x140ab59cb: cmp edi, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x140ab59d4: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t503;

    // 0x140ab59df: and edi, eax
    *(bytes<0>*)<sym> = t510;

    // 0x140ab59e1: or edi, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x140ab59e4: add edi, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x140ab5a48: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3734;

    // 0x140ab5a5f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x140ab5aaa: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t513;
    *(uint8_t*)0x7fff001fed6e = t514;
    *(uint8_t*)0x7fff001fed6d = t515;
    *(uint8_t*)0x7fff001fed6c = t516;
    *(uint8_t*)0x7fff001fed6b = t517;
    *(uint8_t*)0x7fff001fed6a = t518;
    *(uint8_t*)0x7fff001fed69 = t519;
    *(uint64_t*)0x7fff001fed68 = v3414;

    // 0x140ab5ab1: lea r11d, [r9 + r10]
    *(bytes<0>*)<sym> = t497;

    // 0x140ab5ab5: and r11d, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x140ab5ab8: lea edi, [r9 + r10]
    *(bytes<0>*)<sym> = t497;

    // 0x140ab5abc: add edi, 8
    *(bytes<0>*)<sym> = t521;

    // 0x140ab5abf: and edi, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x140ab5ac8: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3872;

    // 0x140ab5adb: cmp r8d, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x140ab5ae1: add esi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x140ab5ae8: and r11d, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x140ab5aee: cmp edi, 8
    *(bytes<0>*)<sym> = t526;

    // 0x140ab5af5: add eax, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x140ab5b09: add r14d, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x140ab5b0f: cmp r9d, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x140ab5b19: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t525;

    // 0x140ab5b23: and r9d, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x140ab5b26: or r9d, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x140ab5b2b: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t531;

    // 0x140ab5b34: and esi, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x140ab5b37: add esi, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x140ab5b3a: add esi, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x140ab5b63: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4176;

    // 0x140ab5b6a: mov esi, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x140ab5b6f: lea eax, [rcx + r9]
    *(bytes<0>*)<sym> = t535;

    // 0x140ab5b75: lea r8d, [rsi + rsi]
    *(bytes<0>*)<sym> = t536;

    // 0x140ab5b9f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5ba7: cmp bl, al
    *(bytes<0>*)<sym> = t537;

    // 0x140ab5c86: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t538;
    *(uint8_t*)0x7fff001fedce = t539;
    *(uint8_t*)0x7fff001fedcd = t540;
    *(uint8_t*)0x7fff001fedcc = t541;
    *(uint8_t*)0x7fff001fedcb = t542;
    *(uint8_t*)0x7fff001fedca = t543;
    *(uint8_t*)0x7fff001fedc9 = t544;
    *(uint64_t*)0x7fff001fedc8 = v4475;

    // 0x140ab5c9c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t545;
    *(uint8_t*)0x7fff001fed76 = t546;
    *(uint8_t*)0x7fff001fed75 = t547;
    *(uint8_t*)0x7fff001fed74 = t548;
    *(uint8_t*)0x7fff001fed73 = t549;
    *(uint8_t*)0x7fff001fed72 = t550;
    *(uint8_t*)0x7fff001fed71 = t551;
    *(uint64_t*)0x7fff001fed70 = v4573;

    // 0x140ab5ce3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t552;
    *(uint8_t*)0x7fff001fed7e = t553;
    *(uint8_t*)0x7fff001fed7d = t554;
    *(uint8_t*)0x7fff001fed7c = t555;
    *(uint8_t*)0x7fff001fed7b = t556;
    *(uint8_t*)0x7fff001fed7a = t557;
    *(uint8_t*)0x7fff001fed79 = t558;
    *(uint64_t*)0x7fff001fed78 = v4655;

    // 0x140ab5cf2: and ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x140ab5cf4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t560;
    *(uint8_t*)0x7fff001fedf6 = t561;
    *(uint8_t*)0x7fff001fedf5 = t562;
    *(uint8_t*)0x7fff001fedf4 = t563;
    *(uint8_t*)0x7fff001fedf3 = t564;
    *(uint8_t*)0x7fff001fedf2 = t565;
    *(uint8_t*)0x7fff001fedf1 = t566;
    *(uint64_t*)0x7fff001fedf0 = v4678;

    // 0x140ab5d03: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4702;

    // 0x140ab5da9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4853;

    // 0x140ab5dc2: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5df0: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5df9: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5e37: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v5096;

    // 0x140ab5e3e: mov r15d, dword ptr [r8 + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x140ab5eef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5279;

    // 0x140ab5efd: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5f1d: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5f25: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab5f4a: imul r8d, dword ptr [rbp - 0x78], 0xc6515671
    *(bytes<0>*)<sym> = t568;

    // 0x140ab5f55: and edi, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x140ab5f58: lea eax, [r15 + r8]
    *(bytes<0>*)<sym> = t570;

    // 0x140ab5f5f: sub eax, edi
    *(bytes<0>*)<sym> = t571;

    // 0x140ab5f61: sub eax, edi
    *(bytes<0>*)<sym> = t572;

    // 0x140ab5f77: and r14d, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x140ab5f7a: and r12d, r10d
    *(bytes<0>*)<sym> = t574;

    // 0x140ab5f7d: and eax, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x140ab5f83: shr ecx, 0xf
    *(bytes<0>*)<sym> = t576;

    // 0x140ab5f89: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t577;
    *(uint8_t*)0x7fff001fecee = t578;
    *(uint8_t*)0x7fff001feced = t579;
    *(uint8_t*)0x7fff001fecec = t580;
    *(uint8_t*)0x7fff001feceb = t581;
    *(uint8_t*)0x7fff001fecea = t582;
    *(uint8_t*)0x7fff001fece9 = t583;
    *(uint64_t*)0x7fff001fece8 = v5486;

    // 0x140ab5f90: shr ebx, 0xf
    *(bytes<0>*)<sym> = t584;

    // 0x140ab5f93: lea r9d, [rcx + rbx]
    *(bytes<0>*)<sym> = t585;

    // 0x140ab5f97: and ebx, r10d
    *(bytes<0>*)<sym> = t586;

    // 0x140ab5f9d: shr r13d, 0xe
    *(bytes<0>*)<sym> = t587;

    // 0x140ab5fa4: cmp r14w, r12w
    *(bytes<0>*)<sym> = t588;

    // 0x140ab5faf: cmp ax, r12w
    *(bytes<0>*)<sym> = t589;

    // 0x140ab5fb7: add r9d, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x140ab5fbd: and r12d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x140ab5fc0: sub r9d, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x140ab5fc3: sub r9d, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x140ab5fc6: and r10d, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x140ab5fc9: shl r9d, 0xf
    *(bytes<0>*)<sym> = t595;

    // 0x140ab5fcd: or r9d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x140ab5fd0: shr r15d, 0x1e
    *(bytes<0>*)<sym> = t597;

    // 0x140ab5fd7: shr eax, 0x1e
    *(bytes<0>*)<sym> = t598;

    // 0x140ab5fda: shr edi, 0x1d
    *(bytes<0>*)<sym> = t599;

    // 0x140ab5fdd: cmp bx, r12w
    *(bytes<0>*)<sym> = t600;

    // 0x140ab5fe4: add ecx, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x140ab5fe7: test ecx, 0x7fff
    *(bytes<0>*)<sym> = t602;

    // 0x140ab5ff6: cmp r10w, r12w
    *(bytes<0>*)<sym> = t603;

    // 0x140ab5ffd: add r13d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x140ab6000: neg r13d
    *(bytes<0>*)<sym> = t605;

    // 0x140ab6003: test r13d, 0x7fff
    *(bytes<0>*)<sym> = t606;

    // 0x140ab601f: movzx eax, al
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x140ab6022: shl eax, 0x1e
    *(bytes<0>*)<sym> = t609;

    // 0x140ab6025: and r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t610;

    // 0x140ab602c: or r9d, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140ab602f: mov dword ptr [rsi + rdx], r9d
    *(uint8_t*)0x7fff001feddb = t612;
    *(uint8_t*)0x7fff001fedda = t613;
    *(uint8_t*)0x7fff001fedd9 = t614;
    *(uint32_t*)0x7fff001fedd8 = v5883;

    // 0x140ab60fa: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x27;
    *(uint8_t*)0x7fff001fecde = 0x80;
    *(uint8_t*)0x7fff001fecdd = 0xd3;
    *(uint8_t*)0x7fff001fecdc = 0xb6;
    *(uint8_t*)0x7fff001fecdb = 0x23;
    *(uint8_t*)0x7fff001fecda = 0x4a;
    *(uint8_t*)0x7fff001fecd9 = 0x2a;
    *(uint64_t*)0x7fff001fecd8 = v6086;

    // 0x140ab6118: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xf2;
    *(uint8_t*)0x7fff001fecd6 = 0x70;
    *(uint8_t*)0x7fff001fecd5 = 0x57;
    *(uint8_t*)0x7fff001fecd4 = 0x74;
    *(uint8_t*)0x7fff001fecd3 = 0xb9;
    *(uint8_t*)0x7fff001fecd2 = 0xf7;
    *(uint8_t*)0x7fff001fecd1 = 0x60;
    *(uint64_t*)0x7fff001fecd0 = v6126;

    // 0x140ab6166: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x3;
    *(uint8_t*)0x7fff001fece6 = 0x6c;
    *(uint8_t*)0x7fff001fece5 = 0xed;
    *(uint8_t*)0x7fff001fece4 = 0xa3;
    *(uint8_t*)0x7fff001fece3 = 0x2e;
    *(uint8_t*)0x7fff001fece2 = 0x2b;
    *(uint8_t*)0x7fff001fece1 = 0x2f;
    *(uint64_t*)0x7fff001fece0 = v6227;

    // 0x140ab6198: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6277;

    // 0x140ab622c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v6441;

    // 0x140ab6243: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v6470;

    // 0x140ab62b0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t629;
    *(uint8_t*)0x7fff001fed9e = t630;
    *(uint8_t*)0x7fff001fed9d = t631;
    *(uint8_t*)0x7fff001fed9c = t632;
    *(uint8_t*)0x7fff001fed9b = t633;
    *(uint8_t*)0x7fff001fed9a = t634;
    *(uint8_t*)0x7fff001fed99 = t635;
    *(uint64_t*)0x7fff001fed98 = v6599;

    // 0x140ab62ee: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v6673;

    // 0x140ab62fc: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v6696;

    // 0x140ab633a: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6765;

    // 0x140ab6345: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6780;

    // 0x140ab642d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb7;
    *(uint8_t*)0x7fff001fed2e = 0xfb;
    *(uint8_t*)0x7fff001fed2d = 0xdf;
    *(uint8_t*)0x7fff001fed2c = 0xfb;
    *(uint8_t*)0x7fff001fed2b = 0x9a;
    *(uint8_t*)0x7fff001fed2a = 0xf2;
    *(uint8_t*)0x7fff001fed29 = 0x60;
    *(uint64_t*)0x7fff001fed28 = v7040;

    // 0x140ab6446: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t636;
    *(uint8_t*)0x7fff001fee1e = t637;
    *(uint8_t*)0x7fff001fee1d = t638;
    *(uint8_t*)0x7fff001fee1c = t639;
    *(uint8_t*)0x7fff001fee1b = t640;
    *(uint8_t*)0x7fff001fee1a = t641;
    *(uint8_t*)0x7fff001fee19 = t642;
    *(uint64_t*)0x7fff001fee18 = v7080;

    // 0x140ab6468: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7111;

    // 0x140ab647e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7147;

    // 0x140ab64a0: and eax, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x140ab64a5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t644;
    *(uint8_t*)0x7fff001fed06 = t645;
    *(uint8_t*)0x7fff001fed05 = t646;
    *(uint8_t*)0x7fff001fed04 = t647;
    *(uint8_t*)0x7fff001fed03 = t648;
    *(uint8_t*)0x7fff001fed02 = t649;
    *(uint8_t*)0x7fff001fed01 = t650;
    *(uint64_t*)0x7fff001fed00 = v7190;

    // 0x140ab64d8: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x6;
    *(uint8_t*)0x7fff001fed7e = 0x7d;
    *(uint8_t*)0x7fff001fed7d = 0x46;
    *(uint8_t*)0x7fff001fed7c = 0xd2;
    *(uint8_t*)0x7fff001fed7b = 0xe8;
    *(uint8_t*)0x7fff001fed7a = 0x8b;
    *(uint8_t*)0x7fff001fed79 = 0xfa;
    *(uint64_t*)0x7fff001fed78 = v7259;

    // 0x140ab64e5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t651;
    *(uint8_t*)0x7fff001fed76 = t652;
    *(uint8_t*)0x7fff001fed75 = t653;
    *(uint8_t*)0x7fff001fed74 = t654;
    *(uint8_t*)0x7fff001fed73 = t655;
    *(uint8_t*)0x7fff001fed72 = t656;
    *(uint8_t*)0x7fff001fed71 = t657;
    *(uint64_t*)0x7fff001fed70 = v7279;

    // 0x140ab64f0: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t658;
    *(uint8_t*)0x7fff001fed36 = t659;
    *(uint8_t*)0x7fff001fed35 = t660;
    *(uint8_t*)0x7fff001fed34 = t661;
    *(uint8_t*)0x7fff001fed33 = t662;
    *(uint8_t*)0x7fff001fed32 = t663;
    *(uint8_t*)0x7fff001fed31 = t664;
    *(uint64_t*)0x7fff001fed30 = v7297;

    // 0x140ab65a5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t665;
    *(uint8_t*)0x7fff001fed86 = t666;
    *(uint8_t*)0x7fff001fed85 = t667;
    *(uint8_t*)0x7fff001fed84 = t668;
    *(uint8_t*)0x7fff001fed83 = t669;
    *(uint8_t*)0x7fff001fed82 = t670;
    *(uint8_t*)0x7fff001fed81 = t671;
    *(uint64_t*)0x7fff001fed80 = v7489;

    // 0x140ab65c6: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t672;
    *(uint8_t*)0x7fff001fecf6 = t673;
    *(uint8_t*)0x7fff001fecf5 = t674;
    *(uint8_t*)0x7fff001fecf4 = t675;
    *(uint8_t*)0x7fff001fecf3 = t676;
    *(uint8_t*)0x7fff001fecf2 = t677;
    *(uint8_t*)0x7fff001fecf1 = t678;
    *(uint64_t*)0x7fff001fecf0 = v7529;

    // 0x140ab6609: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t679;
    *(uint8_t*)0x7fff001fecfe = t680;
    *(uint8_t*)0x7fff001fecfd = t681;
    *(uint8_t*)0x7fff001fecfc = t682;
    *(uint8_t*)0x7fff001fecfb = t683;
    *(uint8_t*)0x7fff001fecfa = t684;
    *(uint8_t*)0x7fff001fecf9 = t685;
    *(uint64_t*)0x7fff001fecf8 = v7609;

    // 0x140ab6616: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7629;

    // 0x140ab661e: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7647;

    // 0x140ab6636: and ecx, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x140ab663c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t687;
    *(uint8_t*)0x7fff001fee26 = t688;
    *(uint8_t*)0x7fff001fee25 = t689;
    *(uint8_t*)0x7fff001fee24 = t690;
    *(uint8_t*)0x7fff001fee23 = t691;
    *(uint8_t*)0x7fff001fee22 = t692;
    *(uint8_t*)0x7fff001fee21 = t693;
    *(uint64_t*)0x7fff001fee20 = v7683;

    // 0x140ab6749: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8005;

    // 0x140ab6791: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001feddf = 0x4a;
    *(uint8_t*)0x7fff001fedde = 0xc9;
    *(uint8_t*)0x7fff001feddd = 0x16;
    *(uint8_t*)0x7fff001feddc = 0xab;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0xb1;
    *(uint8_t*)0x7fff001fedd9 = 0xa6;
    *(uint64_t*)0x7fff001fedd8 = v8071;

    // 0x140ab67a7: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = t694;
    *(uint8_t*)0x7fff001ff00e = t695;
    *(uint8_t*)0x7fff001ff00d = t696;
    *(uint8_t*)0x7fff001ff00c = t697;
    *(uint8_t*)0x7fff001ff00b = t698;
    *(uint8_t*)0x7fff001ff00a = t699;
    *(uint8_t*)0x7fff001ff009 = t700;
    *(uint64_t*)0x7fff001ff008 = v8092;

    // 0x140ab67c4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6394e547ce03a2e3;

    // 0x140ab67d9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4a;
    *(uint8_t*)0x7fff001fed9e = 0xc9;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0xab;
    *(uint8_t*)0x7fff001fed9b = 0xaa;
    *(uint8_t*)0x7fff001fed9a = 0xb1;
    *(uint8_t*)0x7fff001fed99 = 0xa6;
    *(uint64_t*)0x7fff001fed98 = v8151;

    // 0x140ab6818: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x6f;
    *(uint8_t*)0x7fff001fee1e = 0x48;
    *(uint8_t*)0x7fff001fee1d = 0x41;
    *(uint8_t*)0x7fff001fee1c = 0xcd;
    *(uint8_t*)0x7fff001fee1b = 0x42;
    *(uint8_t*)0x7fff001fee1a = 0x87;
    *(uint8_t*)0x7fff001fee19 = 0x6f;
    *(uint64_t*)0x7fff001fee18 = v8226;

    // 0x140ab683d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8208;

    // 0x140ab68a9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8382;

    // 0x140ab68b3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t701;
    *(uint8_t*)0x7fff001fedfe = t702;
    *(uint8_t*)0x7fff001fedfd = t703;
    *(uint8_t*)0x7fff001fedfc = t704;
    *(uint8_t*)0x7fff001fedfb = t705;
    *(uint8_t*)0x7fff001fedfa = t706;
    *(uint8_t*)0x7fff001fedf9 = t707;
    *(uint64_t*)0x7fff001fedf8 = v8431;

    // 0x140ab68d0: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v7040;

    // 0x140ab68eb: imul ecx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t708;

    // 0x140ab68fc: add r8d, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x140ab68ff: add r8d, 0x8b7aff4a
    *(bytes<0>*)<sym> = t710;

    // 0x140ab6912: shr ebx, cl
    *(bytes<0>*)<sym> = t711;

    // 0x140ab6924: shl r8d, cl
    *(bytes<0>*)<sym> = t712;

    // 0x140ab692b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t713;
    *(uint8_t*)0x7fff001fee16 = t714;
    *(uint8_t*)0x7fff001fee15 = t715;
    *(uint8_t*)0x7fff001fee14 = t716;
    *(uint8_t*)0x7fff001fee13 = t564;
    *(uint8_t*)0x7fff001fee12 = t565;
    *(uint8_t*)0x7fff001fee11 = t566;
    *(uint64_t*)0x7fff001fee10 = v8599;

    // 0x140ab692f: or r8d, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x140ab699d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t718;
    *(uint8_t*)0x7fff001fee0e = t719;
    *(uint8_t*)0x7fff001fee0d = t720;
    *(uint8_t*)0x7fff001fee0c = t721;
    *(uint8_t*)0x7fff001fee0b = t691;
    *(uint8_t*)0x7fff001fee0a = t692;
    *(uint8_t*)0x7fff001fee09 = t693;
    *(uint64_t*)0x7fff001fee08 = v8738;

    // 0x140ab69d8: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8844;

    // 0x140ab69df: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t722;
    *(uint8_t*)0x7fff001fedf6 = t723;
    *(uint8_t*)0x7fff001fedf5 = t724;
    *(uint8_t*)0x7fff001fedf4 = t725;
    *(uint8_t*)0x7fff001fedf3 = t726;
    *(uint8_t*)0x7fff001fedf2 = t727;
    *(uint8_t*)0x7fff001fedf1 = t728;
    *(uint64_t*)0x7fff001fedf0 = v8866;

    // 0x140ab6a67: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6a6e: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6a9e: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6aaa: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6abd: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6ac9: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6b04: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t729;
    *(uint8_t*)0x7fff001fee0e = t730;
    *(uint8_t*)0x7fff001fee0d = t731;
    *(uint8_t*)0x7fff001fee0c = t732;
    *(uint8_t*)0x7fff001fee0b = t733;
    *(uint8_t*)0x7fff001fee0a = t734;
    *(uint8_t*)0x7fff001fee09 = t735;
    *(uint64_t*)0x7fff001fee08 = v9344;

    // 0x140ab6b0f: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t736;
    *(uint8_t*)0x7fff001fede6 = t737;
    *(uint8_t*)0x7fff001fede5 = t738;
    *(uint8_t*)0x7fff001fede4 = t739;
    *(uint8_t*)0x7fff001fede3 = t740;
    *(uint8_t*)0x7fff001fede2 = t741;
    *(uint8_t*)0x7fff001fede1 = t742;
    *(uint64_t*)0x7fff001fede0 = v9364;

    // 0x140ab6b3b: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6b45: cmp edx, esi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x140ab6b7f: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6b87: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab6b95: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x140ab6bea: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t743;
    *(uint8_t*)0x7fff001fede6 = t744;
    *(uint8_t*)0x7fff001fede5 = t745;
    *(uint8_t*)0x7fff001fede4 = t746;
    *(uint8_t*)0x7fff001fede3 = t747;
    *(uint8_t*)0x7fff001fede2 = t748;
    *(uint8_t*)0x7fff001fede1 = t749;
    *(uint64_t*)0x7fff001fede0 = v9705;

    // 0x140ab6c33: xor eax, esi
    *(bytes<0>*)<sym> = t750;

    // 0x140ab6c35: imul edx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x140ab6c5d: xor edi, esi
    *(bytes<0>*)<sym> = t752;

    // 0x140ab6c5f: imul eax, edi
    *(bytes<0>*)<sym> = t753;

    // 0x140ab6c62: xor eax, edx
    *(bytes<0>*)<sym> = t754;

    // 0x140ab6c76: mov ecx, eax
    *(bytes<0>*)<sym> = t755;

    // 0x140ab6de1: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t756;
    *(uint8_t*)0x7fff001fee46 = t757;
    *(uint8_t*)0x7fff001fee45 = t758;
    *(uint8_t*)0x7fff001fee44 = t759;
    *(uint8_t*)0x7fff001fee43 = t760;
    *(uint8_t*)0x7fff001fee42 = t761;
    *(uint8_t*)0x7fff001fee41 = t762;
    *(uint64_t*)0x7fff001fee40 = v10300;

    // 0x140ab6de8: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t763;
    *(uint8_t*)0x7fff001fee4e = t764;
    *(uint8_t*)0x7fff001fee4d = t765;
    *(uint8_t*)0x7fff001fee4c = t766;
    *(uint8_t*)0x7fff001fee4b = t767;
    *(uint8_t*)0x7fff001fee4a = t768;
    *(uint8_t*)0x7fff001fee49 = t769;
    *(uint64_t*)0x7fff001fee48 = v10313;

    // 0x140ab6dec: mov qword ptr [r8 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t770;
    *(uint8_t*)0x7fff001fee76 = t771;
    *(uint8_t*)0x7fff001fee75 = t772;
    *(uint8_t*)0x7fff001fee74 = t773;
    *(uint8_t*)0x7fff001fee73 = t774;
    *(uint8_t*)0x7fff001fee72 = t775;
    *(uint8_t*)0x7fff001fee71 = t776;
    *(uint64_t*)0x7fff001fee70 = v8951;

    // 0x140ab6df4: mov qword ptr [r8 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t777;
    *(uint8_t*)0x7fff001fef2e = t778;
    *(uint8_t*)0x7fff001fef2d = t779;
    *(uint8_t*)0x7fff001fef2c = t780;
    *(uint8_t*)0x7fff001fef2b = t781;
    *(uint8_t*)0x7fff001fef2a = t782;
    *(uint8_t*)0x7fff001fef29 = t783;
    *(uint64_t*)0x7fff001fef28 = v10337;

    // 0x140ab6dfb: mov qword ptr [r8 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t784;
    *(uint8_t*)0x7fff001fef36 = t785;
    *(uint8_t*)0x7fff001fef35 = t786;
    *(uint8_t*)0x7fff001fef34 = t787;
    *(uint8_t*)0x7fff001fef33 = t788;
    *(uint8_t*)0x7fff001fef32 = t789;
    *(uint8_t*)0x7fff001fef31 = t790;
    *(uint64_t*)0x7fff001fef30 = v10173;

    // 0x140ab6e02: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10227;

    // 0x140ab6e12: movzx esi, bl
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x140ab6e18: and edx, esi
    *(bytes<0>*)<sym> = t793;

    // 0x140ab6e34: mov qword ptr [r8 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t794;
    *(uint8_t*)0x7fff001fef6e = t795;
    *(uint8_t*)0x7fff001fef6d = t796;
    *(uint8_t*)0x7fff001fef6c = t797;
    *(uint8_t*)0x7fff001fef6b = t798;
    *(uint8_t*)0x7fff001fef6a = t799;
    *(uint8_t*)0x7fff001fef69 = t800;
    *(uint64_t*)0x7fff001fef68 = v10425;

    // 0x140ab6e75: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t801;
    *(uint8_t*)0x7fff001fefb6 = t802;
    *(uint8_t*)0x7fff001fefb5 = t803;
    *(uint8_t*)0x7fff001fefb4 = t804;
    *(uint8_t*)0x7fff001fefb3 = t805;
    *(uint8_t*)0x7fff001fefb2 = t806;
    *(uint8_t*)0x7fff001fefb1 = t807;
    *(uint64_t*)0x7fff001fefb0 = v10520;

    // 0x140ab6f07: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10663;

    // 0x1403e21d6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1403e21db;

    // 0x1403e21e3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1403e21e7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t808;
    *(uint8_t*)0x7fff001feff6 = t809;
    *(uint8_t*)0x7fff001feff5 = t810;
    *(uint8_t*)0x7fff001feff4 = t811;
    *(uint8_t*)0x7fff001feff3 = t812;
    *(uint8_t*)0x7fff001feff2 = t813;
    *(uint8_t*)0x7fff001feff1 = t814;
    *(uint64_t*)0x7fff001feff0 = v10902;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t815;
    *(uint8_t*)0x7fff001fefee = t816;
    *(uint8_t*)0x7fff001fefed = t817;
    *(uint8_t*)0x7fff001fefec = t818;
    *(uint8_t*)0x7fff001fefeb = t819;
    *(uint8_t*)0x7fff001fefea = t820;
    *(uint8_t*)0x7fff001fefe9 = t821;
    *(uint64_t*)0x7fff001fefe8 = v10910;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t822;
    *(uint8_t*)0x7fff001fefe6 = t823;
    *(uint8_t*)0x7fff001fefe5 = t824;
    *(uint8_t*)0x7fff001fefe4 = t825;
    *(uint8_t*)0x7fff001fefe3 = t826;
    *(uint8_t*)0x7fff001fefe2 = t827;
    *(uint8_t*)0x7fff001fefe1 = t828;
    *(uint64_t*)0x7fff001fefe0 = v10942;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t829;
    *(uint8_t*)0x7fff001fefde = t830;
    *(uint8_t*)0x7fff001fefdd = t831;
    *(uint8_t*)0x7fff001fefdc = t832;
    *(uint8_t*)0x7fff001fefdb = t833;
    *(uint8_t*)0x7fff001fefda = t834;
    *(uint8_t*)0x7fff001fefd9 = t835;
    *(uint64_t*)0x7fff001fefd8 = v10940;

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
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;
```
