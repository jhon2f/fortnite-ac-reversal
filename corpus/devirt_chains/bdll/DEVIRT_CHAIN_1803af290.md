# Devirtualized pseudocode — chain bdll_1803af290

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af290` |
| seed | `0xf7a01e05eb8aee08` |
| insns_emulated | `3152` |
| expected_insns | `662` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf74c582c874d477a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 676 |
| raw mem_writes | 5806 |
| stmts after lifting | 1798 |
| constant-only writes before fold | 923 |
| constant-only writes after fold  | 923 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 441 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x5c5897c6460dd94c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf74c582c874d477c
```

## CSE common sub-expressions

```
    t1 = (v3518 - v3391)
    t2 = (v3551 ^ v3549)
    t3 = (v3553 * v3549)
    t4 = (v3564 >> 0x3c)
    t5 = (v3573 >> 0x20)
    t6 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
    t7 = (v3591 ^ v3589)
    t8 = (v3593 * v3589)
    t9 = (v3604 >> 0x3c)
   t10 = (v3613 >> 0x20)
   t11 = (v3615 >> (zext<64>(extract<7:0>(v3606)) & 0x3f))
   t12 = (v3582 ^ v3560)
   t13 = (v3629 * v3549)
   t14 = (v3622 ^ v3600)
   t15 = (v3640 * v3589)
   t16 = (v3653 ^ v3651)
   t17 = (v3655 * v3651)
   t18 = (v3666 >> 0x3c)
   t19 = (v3675 >> 0x20)
   t20 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t21 = (v3684 ^ v3662)
   t22 = (v3691 * v3651)
   t23 = (v3698 ^ v3636)
   t24 = (v3711 ^ v3709)
   t25 = (v3713 * v3709)
   t26 = (v3724 >> 0x3c)
   t27 = (v3733 >> 0x20)
   t28 = (v3735 >> (zext<64>(extract<7:0>(v3726)) & 0x3f))
   t29 = (v3749 ^ v3702)
   t30 = (v3742 ^ v3720)
   t31 = (v3758 * v3709)
   t32 = (v3765 ^ v3636)
   t33 = (v3776 ^ v3769)
   t34 = (v3647 ^ v3636)
   t35 = (v3818 + v3800)
   t36 = (v3778 | v3751)
   t37 = concat(0x0, ((v3840 == 1) ? 0x1 : 0x0))
   t38 = (v2820 ^ v3844)
   t39 = (v3846 * v3844)
   t40 = (v3857 >> 0x3c)
   t41 = (v3866 >> 0x20)
   t42 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t43 = (v3875 ^ v3853)
   t44 = (v3882 * v3844)
   t45 = (v3889 ^ v3636)
   t46 = concat(0x0, ((v3908 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3914)
   t48 = (v3820 * v3922)
   t49 = (v4163 - v4126)
   t50 = (v4173 + v4126)
   t51 = (v4345 - v4352)
   t52 = (v4368 + v4360)
   t53 = (v4386 ^ v4382)
   t54 = (v4388 * v4382)
   t55 = (v4399 >> 0x3c)
   t56 = (v4408 >> 0x20)
   t57 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t58 = (v4424 - v4352)
   t59 = (v4417 ^ v4395)
   t60 = (v4442 * v4382)
   t61 = (v4455 ^ v4453)
   t62 = (v4457 * v4453)
   t63 = (v4468 >> 0x3c)
   t64 = (v4477 >> 0x20)
   t65 = (v4479 >> (zext<64>(extract<7:0>(v4470)) & 0x3f))
   t66 = (v4486 ^ v4464)
   t67 = (v4493 * v4453)
   t68 = (v4449 ^ v4500)
   t69 = (v4513 ^ v4511)
   t70 = (v4515 * v4511)
   t71 = (v4526 >> 0x3c)
   t72 = (v4535 >> 0x20)
   t73 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t74 = (v4551 ^ v4504)
   t75 = (v4544 ^ v4522)
   t76 = (v4560 * v4511)
   t77 = (v4567 ^ v4500)
   t78 = (v4578 ^ v4571)
   t79 = (v4580 | v4553)
   t80 = (v4596 ^ v4594)
   t81 = (v4598 * v4594)
   t82 = (v4609 >> 0x3c)
   t83 = (v4618 >> 0x20)
   t84 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t85 = (v4627 ^ v4605)
   t86 = (v4634 * v4594)
   t87 = (v4641 ^ v4500)
   t88 = (v4652 ^ v4645)
   t89 = (v4654 | v4587)
   t90 = concat(0x0, ((v4692 == 1) ? 0x1 : 0x0))
   t91 = (v4707 ^ v4705)
   t92 = (v4709 * v4705)
   t93 = (v4720 >> 0x3c)
   t94 = (v4729 >> 0x20)
   t95 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
   t96 = (v4738 ^ v4716)
   t97 = (v4745 * v4705)
   t98 = (v4752 ^ v4500)
   t99 = (v4763 - v4352)
  t100 = (v4789 + v4781)
  t101 = (v4352 + v2794)
  t102 = (v4859 >> 0x28)
  t103 = (v4857 + v4868)
  t104 = (v4870 & v4872)
  t105 = zext<?>(v4889)
  t106 = (v4890 << 0x28)
  t107 = (v4915 | v4874)
  t108 = (v4942 & v4938)
  t109 = (v4944 + v4944)
  t110 = (v4938 + v4940)
  t111 = (v4959 - v4951)
  t112 = (v4977 & v4872)
  t113 = (v4967 & v4872)
  t114 = (v4969 & v4872)
  t115 = (v5000 - v4922)
  t116 = (v5039 + v4922)
  t117 = (v5062 >> 0x28)
  t118 = (v5071 >> 0x27)
  t119 = zext<?>(v5080)
  t120 = concat(0x0, (((~(v5097) & ~(v5101)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5105)
  t122 = zext<?>(v5121)
  t123 = zext<?>(v5147)
  t124 = zext<?>(v5156)
  t125 = (v5157 << 0x28)
  t126 = (v5165 | v4993)
  t127 = (v5179 - v5172)
  t128 = (v5189 * v5191)
  t129 = (v5208 ^ v5216)
  t130 = (v5225 - v5172)
  t131 = (v5172 + v5193)
  t132 = (v5227 - v5193)
  t133 = (v5181 - v5193)
  t134 = (v5235 + v5259)
  t135 = (v5251 - v5259)
  t136 = (v5291 - v5293)
  t137 = (v5303 + v5293)
  t138 = (v5315 - v4922)
  t139 = (v5325 * v5191)
  t140 = (v4922 + v5327)
  t141 = (v5339 - v5327)
  t142 = (v5317 - v5327)
  t143 = (v5331 + v5357)
  t144 = (v5349 - v5357)
  t145 = (v5218 - v4940)
  t146 = (v5216 - v4940)
  t147 = (v5397 - v5405)
  t148 = (v5432 + v4940)
  t149 = (0x3534b + (v5602 + v5604))
  t150 = (v5829 - v5827)
  t151 = (v5831 - v5839)
  t152 = (v5819 + v5841)
  t153 = (v4756 - v5839)
  t154 = (v5877 + v5869)
  t155 = (v5839 + v5827)
  t156 = (v5903 + v5895)
  t157 = (v5602 * v5969)
  t158 = (v5975 * v5969)
  t159 = (v5981 + v5977)
  t160 = (v5977 - v5991)
  t161 = (v6003 + v5995)
  t162 = (v6025 + v6017)
  t163 = (v5971 + v5936)
  t164 = (v6039 + v5991)
  t165 = (v6071 + v6063)
  t166 = (v6073 + v5606)
  t167 = (v6265 * v6263)
  t168 = (v6271 >> 0x20)
  t169 = (v6280 >> 0x3c)
  t170 = (v6273 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
  t171 = (v6289 ^ v6267)
  t172 = (v6298 * v6263)
  t173 = (v6305 ^ v6261)
  t174 = (v6316 * v6309)
  t175 = -(v6318)
  t176 = (v6334 * v6309)
  t177 = -(v6336)
  t178 = (v6352 * v6309)
  t179 = -(v6354)
  t180 = (v6370 * v6309)
  t181 = (v6376 ^ v6261)
  t182 = (v6378 ^ v6372)
  t183 = (v6392 * v6309)
  t184 = (v6398 - v6394)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2807)
  t270 = extract<55:48>(v2807)
  t271 = extract<47:40>(v2807)
  t272 = extract<39:32>(v2807)
  t273 = extract<31:24>(v2807)
  t274 = extract<23:16>(v2807)
  t275 = extract<15:8>(v2807)
  t276 = extract<63:56>(v2897)
  t277 = extract<55:48>(v2897)
  t278 = extract<47:40>(v2897)
  t279 = extract<39:32>(v2897)
  t280 = extract<31:24>(v2897)
  t281 = extract<23:16>(v2897)
  t282 = extract<15:8>(v2897)
  t283 = extract<63:56>(v2941)
  t284 = extract<55:48>(v2941)
  t285 = extract<47:40>(v2941)
  t286 = extract<39:32>(v2941)
  t287 = extract<31:24>(v2941)
  t288 = extract<23:16>(v2941)
  t289 = extract<15:8>(v2941)
  t290 = extract<63:56>(v2954)
  t291 = extract<55:48>(v2954)
  t292 = extract<47:40>(v2954)
  t293 = extract<39:32>(v2954)
  t294 = extract<31:24>(v2954)
  t295 = extract<23:16>(v2954)
  t296 = extract<15:8>(v2954)
  t297 = extract<63:56>(v2969)
  t298 = extract<55:48>(v2969)
  t299 = extract<47:40>(v2969)
  t300 = extract<39:32>(v2969)
  t301 = extract<31:24>(v2969)
  t302 = extract<23:16>(v2969)
  t303 = extract<15:8>(v2969)
  t304 = extract<63:56>(v2984)
  t305 = extract<55:48>(v2984)
  t306 = extract<47:40>(v2984)
  t307 = extract<39:32>(v2984)
  t308 = extract<31:24>(v2984)
  t309 = extract<23:16>(v2984)
  t310 = extract<15:8>(v2984)
  t311 = extract<63:56>(v2967)
  t312 = extract<55:48>(v2967)
  t313 = extract<47:40>(v2967)
  t314 = extract<39:32>(v2967)
  t315 = extract<31:24>(v2967)
  t316 = extract<23:16>(v2967)
  t317 = extract<15:8>(v2967)
  t318 = extract<63:56>(v3800)
  t319 = extract<55:48>(v3800)
  t320 = extract<47:40>(v3800)
  t321 = extract<39:32>(v3800)
  t322 = extract<31:24>(v3800)
  t323 = extract<23:16>(v3800)
  t324 = extract<15:8>(v3800)
  t325 = (v3893 - v3900)
  t326 = (extract<31:0>(v3912) & extract<31:0>(v3842))
  t327 = extract<63:56>(v3915)
  t328 = extract<55:48>(v3915)
  t329 = extract<47:40>(v3915)
  t330 = extract<39:32>(v3915)
  t331 = extract<31:24>(v3914)
  t332 = extract<23:16>(v3914)
  t333 = extract<15:8>(v3914)
  t334 = extract<63:56>(v4838)
  t335 = extract<55:48>(v4838)
  t336 = extract<47:40>(v4838)
  t337 = extract<39:32>(v4838)
  t338 = extract<31:24>(v4838)
  t339 = extract<23:16>(v4838)
  t340 = extract<15:8>(v4838)
  t341 = (v4874 - v4868)
  t342 = (extract<31:0>(v4861) + zext<?>(v4883))
  t343 = extract<63:56>(v5002)
  t344 = extract<55:48>(v5002)
  t345 = extract<47:40>(v5002)
  t346 = extract<39:32>(v5002)
  t347 = extract<31:24>(v5002)
  t348 = extract<23:16>(v5002)
  t349 = extract<15:8>(v5002)
  t350 = extract<63:56>(v5043)
  t351 = extract<55:48>(v5043)
  t352 = extract<47:40>(v5043)
  t353 = extract<39:32>(v5043)
  t354 = extract<31:24>(v5043)
  t355 = extract<23:16>(v5043)
  t356 = extract<15:8>(v5043)
  t357 = (extract<31:0>(v5073) & 0x7df39c)
  t358 = (v4993 - v4986)
  t359 = (extract<31:0>(v5103) | v5080)
  t360 = (v4986 - v4979)
  t361 = (extract<31:0>(v5064) + zext<?>(v5115))
  t362 = (v5121 - v5105)
  t363 = (v5147 + 0xffbef9ce)
  t364 = extract<63:56>(v5440)
  t365 = extract<55:48>(v5440)
  t366 = extract<47:40>(v5440)
  t367 = extract<39:32>(v5440)
  t368 = extract<31:24>(v5440)
  t369 = extract<23:16>(v5440)
  t370 = extract<15:8>(v5440)
  t371 = extract<63:56>(v5606)
  t372 = extract<55:48>(v5606)
  t373 = extract<47:40>(v5606)
  t374 = extract<39:32>(v5606)
  t375 = extract<31:24>(v5606)
  t376 = extract<23:16>(v5606)
  t377 = extract<15:8>(v5606)
  t378 = extract<63:56>(v5619)
  t379 = extract<55:48>(v5619)
  t380 = extract<47:40>(v5619)
  t381 = extract<39:32>(v5619)
  t382 = extract<31:24>(v5619)
  t383 = extract<23:16>(v5619)
  t384 = extract<15:8>(v5619)
  t385 = extract<63:56>(v5283)
  t386 = extract<55:48>(v5283)
  t387 = extract<47:40>(v5283)
  t388 = extract<39:32>(v5283)
  t389 = extract<31:24>(v5283)
  t390 = extract<23:16>(v5283)
  t391 = extract<15:8>(v5283)
  t392 = extract<63:56>(v5381)
  t393 = extract<55:48>(v5381)
  t394 = extract<47:40>(v5381)
  t395 = extract<39:32>(v5381)
  t396 = extract<31:24>(v5381)
  t397 = extract<23:16>(v5381)
  t398 = extract<15:8>(v5381)
  t399 = extract<63:56>(v5307)
  t400 = extract<55:48>(v5307)
  t401 = extract<47:40>(v5307)
  t402 = extract<39:32>(v5307)
  t403 = extract<31:24>(v5307)
  t404 = extract<23:16>(v5307)
  t405 = extract<15:8>(v5307)
  t406 = extract<63:56>(v5665)
  t407 = extract<55:48>(v5665)
  t408 = extract<47:40>(v5665)
  t409 = extract<39:32>(v5665)
  t410 = extract<31:24>(v5665)
  t411 = extract<23:16>(v5665)
  t412 = extract<15:8>(v5665)
  t413 = extract<63:56>(v5917)
  t414 = extract<55:48>(v5917)
  t415 = extract<47:40>(v5917)
  t416 = extract<39:32>(v5917)
  t417 = extract<31:24>(v5917)
  t418 = extract<23:16>(v5917)
  t419 = extract<15:8>(v5917)
  t420 = extract<63:56>(v6137)
  t421 = extract<55:48>(v6137)
  t422 = extract<47:40>(v6137)
  t423 = extract<39:32>(v6137)
  t424 = extract<31:24>(v6137)
  t425 = extract<23:16>(v6137)
  t426 = extract<15:8>(v6137)
  t427 = extract<63:56>(v6141)
  t428 = extract<55:48>(v6141)
  t429 = extract<47:40>(v6141)
  t430 = extract<39:32>(v6141)
  t431 = extract<31:24>(v6141)
  t432 = extract<23:16>(v6141)
  t433 = extract<15:8>(v6141)
  t434 = extract<63:56>(v6157)
  t435 = extract<55:48>(v6157)
  t436 = extract<47:40>(v6157)
  t437 = extract<39:32>(v6157)
  t438 = extract<31:24>(v6157)
  t439 = extract<23:16>(v6157)
  t440 = extract<15:8>(v6157)
  t441 = extract<63:56>(v6115)
  t442 = extract<55:48>(v6115)
  t443 = extract<47:40>(v6115)
  t444 = extract<39:32>(v6115)
  t445 = extract<31:24>(v6115)
  t446 = extract<23:16>(v6115)
  t447 = extract<15:8>(v6115)
  t448 = extract<63:56>(v6149)
  t449 = extract<55:48>(v6149)
  t450 = extract<47:40>(v6149)
  t451 = extract<39:32>(v6149)
  t452 = extract<31:24>(v6149)
  t453 = extract<23:16>(v6149)
  t454 = extract<15:8>(v6149)
  t455 = extract<7:0>(v6394)
  t456 = (0x2 * extract<7:0>(v6394))
  t457 = (0x3 * extract<7:0>(v6394))
  t458 = (0x4 * extract<7:0>(v6394))
  t459 = (0x5 * extract<7:0>(v6394))
  t460 = (0x6 * extract<7:0>(v6394))
  t461 = (0x7 * extract<7:0>(v6394))
  t462 = (0x8 * extract<7:0>(v6394))
  t463 = (0x9 * extract<7:0>(v6394))
  t464 = (0xa * extract<7:0>(v6394))
  t465 = (0xb * extract<7:0>(v6394))
  t466 = (0xc * extract<7:0>(v6394))
  t467 = (0xd * extract<7:0>(v6394))
  t468 = (0xe * extract<7:0>(v6394))
  t469 = (0xf * extract<7:0>(v6394))
  t470 = (0x10 * extract<7:0>(v6394))
  t471 = (0x11 * extract<7:0>(v6394))
  t472 = (0x12 * extract<7:0>(v6394))
  t473 = (0x13 * extract<7:0>(v6394))
  t474 = (0x14 * extract<7:0>(v6394))
  t475 = (0x15 * extract<7:0>(v6394))
  t476 = (0x16 * extract<7:0>(v6394))
  t477 = (0x17 * extract<7:0>(v6394))
  t478 = (0x18 * extract<7:0>(v6394))
  t479 = (0x19 * extract<7:0>(v6394))
  t480 = (0x1a * extract<7:0>(v6394))
  t481 = (0x1b * extract<7:0>(v6394))
  t482 = (0x1c * extract<7:0>(v6394))
  t483 = (0x1d * extract<7:0>(v6394))
  t484 = (0x1e * extract<7:0>(v6394))
  t485 = (0x1f * extract<7:0>(v6394))
  t486 = (0x20 * extract<7:0>(v6394))
  t487 = (0x21 * extract<7:0>(v6394))
  t488 = (0x22 * extract<7:0>(v6394))
  t489 = (0x23 * extract<7:0>(v6394))
  t490 = (0x24 * extract<7:0>(v6394))
  t491 = (0x25 * extract<7:0>(v6394))
  t492 = (0x26 * extract<7:0>(v6394))
  t493 = (0x27 * extract<7:0>(v6394))
  t494 = (0x28 * extract<7:0>(v6394))
  t495 = (0x29 * extract<7:0>(v6394))
  t496 = (0x2a * extract<7:0>(v6394))
  t497 = (0x2b * extract<7:0>(v6394))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801aafd8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18064acd6: mov rbp, rsp
    rbp = v2770;

    // 0x18064ace0: mov r10, r12
    r10 = v2673;

    // 0x18064ace3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18064aceb: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18064acf4: mov r14, qword ptr [r12 + 0x38]
    r14 = v2050;

    // 0x18064acf9: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18064ad02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18064ad2b: mov r13, qword ptr [r10 + 0xc0]
    r13 = v2398;

    // 0x18064ad39: mov rcx, rdi
    rcx = v2869;

    // 0x18064ad4c: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x18064ad57: imul r8, r12
    r8 = v2889;

    // 0x18064ad68: mov rax, qword ptr [r10 + 0x80]
    rax = v2049;

    // 0x18064ad73: mov rax, qword ptr [r10 + 0xa0]
    rax = v2055;

    // 0x18064ad7e: mov r8, qword ptr [r10 + 0xb8]
    r8 = v2054;

    // 0x18064ad85: mov r11, qword ptr [r10 + 0xf0]
    r11 = v2247;

    // 0x18064ad97: mov rsi, qword ptr [r10 + 0x120]
    rsi = v2058;

    // 0x18064ada2: mov r9, qword ptr [r10 + 0x170]
    r9 = v2411;

    // 0x18064adc8: mov r9, rdi
    r9 = v2869;

    // 0x18064addb: imul r10, r12
    r10 = v3044;

    // 0x18064ae00: mov r8, rdi
    r8 = v2869;

    // 0x18064ae13: imul r9, r12
    r9 = v3106;

    // 0x18064ae38: mov rdx, rdi
    rdx = v2869;

    // 0x18064ae4b: imul r8, r12
    r8 = v3168;

    // 0x18064ae70: mov rdx, rdi
    rdx = v2869;

    // 0x18064ae83: imul r8, r12
    r8 = v3230;

    // 0x18064aea8: mov rdx, rdi
    rdx = v2869;

    // 0x18064aebb: imul r8, r12
    r8 = v3292;

    // 0x18064af0d: mov rdx, rsi
    rdx = v3391;

    // 0x18064af20: imul rax, r12
    rax = v3405;

    // 0x18064af59: imul rdi, r12
    rdi = v3485;

    // 0x18064af6e: mov r10, qword ptr [rbp - 8]
    r10 = v2954;

    // 0x18064af72: sub r10, rsi
    r10 = t1;

    // 0x18064af85: mov rsi, rbx
    rsi = v2835;

    // 0x18064af96: mov r9, r14
    r9 = v2820;

    // 0x18064af99: xor r9, r8
    r9 = t2;

    // 0x18064af9c: imul r9, r8
    r9 = t3;

    // 0x18064afa0: mov rcx, r9
    rcx = v3560;

    // 0x18064afa3: shr rcx, 0x3c
    rcx = t4;

    // 0x18064afa7: mov rdx, r9
    rdx = v3560;

    // 0x18064afaa: shr rdx, 0x20
    rdx = t5;

    // 0x18064afae: shr rdx, cl
    rdx = t6;

    // 0x18064afbb: mov rbx, r14
    rbx = v2820;

    // 0x18064afbe: xor rbx, r11
    rbx = t7;

    // 0x18064afc1: imul rbx, r11
    rbx = t8;

    // 0x18064afc5: mov rcx, rbx
    rcx = v3600;

    // 0x18064afc8: shr rcx, 0x3c
    rcx = t9;

    // 0x18064afcc: mov rax, rbx
    rax = v3600;

    // 0x18064afcf: shr rax, 0x20
    rax = t10;

    // 0x18064afd3: shr rax, cl
    rax = t11;

    // 0x18064afd6: xor rdx, r9
    rdx = t12;

    // 0x18064afd9: imul rdx, r8
    rdx = t13;

    // 0x18064afdd: xor rax, rbx
    rax = t14;

    // 0x18064afe0: imul rax, r11
    rax = t15;

    // 0x18064afee: mov r11, r14
    r11 = v2820;

    // 0x18064aff1: xor r11, r9
    r11 = t16;

    // 0x18064aff4: imul r11, r9
    r11 = t17;

    // 0x18064aff8: mov rcx, r11
    rcx = v3662;

    // 0x18064affb: shr rcx, 0x3c
    rcx = t18;

    // 0x18064afff: mov r8, r11
    r8 = v3662;

    // 0x18064b002: shr r8, 0x20
    r8 = t19;

    // 0x18064b006: shr r8, cl
    r8 = t20;

    // 0x18064b009: xor r8, r11
    r8 = t21;

    // 0x18064b00c: imul r8, r9
    r8 = t22;

    // 0x18064b010: xor r8, rdx
    r8 = t23;

    // 0x18064b01d: mov r11, r14
    r11 = v2820;

    // 0x18064b020: xor r11, r9
    r11 = t24;

    // 0x18064b023: imul r11, r9
    r11 = t25;

    // 0x18064b027: mov rcx, r11
    rcx = v3720;

    // 0x18064b02a: shr rcx, 0x3c
    rcx = t26;

    // 0x18064b02e: mov rbx, r11
    rbx = v3720;

    // 0x18064b031: shr rbx, 0x20
    rbx = t27;

    // 0x18064b035: shr rbx, cl
    rbx = t28;

    // 0x18064b042: xor rcx, r8
    rcx = t29;

    // 0x18064b045: xor rbx, r11
    rbx = t30;

    // 0x18064b048: imul rbx, r9
    rbx = t31;

    // 0x18064b04c: xor rbx, rdx
    rbx = t32;

    // 0x18064b059: xor r9, rbx
    r9 = t33;

    // 0x18064b064: xor rax, rdx
    rax = t34;

    // 0x18064b078: add rbx, rax
    rbx = t35;

    // 0x18064b07e: or r9, rcx
    r9 = t36;

    // 0x18064b081: sete r8b
    r8 = t37;

    // 0x18064b08f: xor r14, r9
    r14 = t38;

    // 0x18064b092: imul r14, r9
    r14 = t39;

    // 0x18064b096: mov rcx, r14
    rcx = v3853;

    // 0x18064b099: shr rcx, 0x3c
    rcx = t40;

    // 0x18064b09d: mov r11, r14
    r11 = v3853;

    // 0x18064b0a0: shr r11, 0x20
    r11 = t41;

    // 0x18064b0a4: shr r11, cl
    r11 = t42;

    // 0x18064b0a7: xor r11, r14
    r11 = t43;

    // 0x18064b0aa: imul r11, r9
    r11 = t44;

    // 0x18064b0ae: xor r11, rdx
    r11 = t45;

    // 0x18064b0c3: sete al
    rax = t46;

    // 0x18064b0c6: and eax, r8d
    rax = t47;

    // 0x18064b0c9: mov r10, rax
    r10 = v3915;

    // 0x18064b0da: mov rax, qword ptr [rbp - 0x50]
    rax = v2997;

    // 0x18064b0de: mov r9, rax
    r9 = v3937;

    // 0x18064b0e1: xor r9, r8
    r9 = v3935;

    // 0x18064b0e8: mov rcx, r9
    rcx = v3948;

    // 0x18064b0ef: mov rdx, r9
    rdx = v3948;

    // 0x18064b0f6: shr rdx, cl
    rdx = v3963;

    // 0x18064b103: mov r15, rax
    r15 = v3937;

    // 0x18064b106: mov r14, rax
    r14 = v3937;

    // 0x18064b109: xor r15, r11
    r15 = v3977;

    // 0x18064b110: mov rcx, r15
    rcx = v3990;

    // 0x18064b117: mov rax, r15
    rax = v3990;

    // 0x18064b149: mov r15, r14
    r15 = v3981;

    // 0x18064b14c: mov r9, r14
    r9 = v3981;

    // 0x18064b14f: xor r9, rdx
    r9 = v4057;

    // 0x18064b156: mov rcx, r9
    rcx = v4070;

    // 0x18064b15d: mov r11, r9
    r11 = v4070;

    // 0x18064b17e: imul rbx, r10
    rbx = t48;

    // 0x18064b182: mov r9, rsi
    r9 = v3545;

    // 0x18064b19d: sub r14, rbx
    r14 = t49;

    // 0x18064b1a0: imul r14, rdx
    r14 = v4165;

    // 0x18064b1b4: mov r11, r15
    r11 = v4059;

    // 0x18064b1b7: mov rsi, r15
    rsi = v4059;

    // 0x18064b1ba: xor r11, r8
    r11 = v4186;

    // 0x18064b1c1: mov rcx, r11
    rcx = v4199;

    // 0x18064b1c8: mov r15, r11
    r15 = v4199;

    // 0x18064b1d2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3355;

    // 0x18064b1d6: mov r10, qword ptr [rbp - 0x28]
    r10 = v3499;

    // 0x18064b20e: xor rsi, rdx
    rsi = v4296;

    // 0x18064b215: mov rcx, rsi
    rcx = v4305;

    // 0x18064b21c: mov r8, rsi
    r8 = v4305;

    // 0x18064b230: add r14, rbx
    r14 = t50;

    // 0x18064b233: sub r8, r14
    r8 = t51;

    // 0x18064b240: add rdx, r8
    rdx = t52;

    // 0x18064b251: mov r10, qword ptr [rbp - 0x30]
    r10 = v2807;

    // 0x18064b255: mov r11, r10
    r11 = v4384;

    // 0x18064b258: xor r11, rax
    r11 = t53;

    // 0x18064b25b: imul r11, rax
    r11 = t54;

    // 0x18064b25f: mov rcx, r11
    rcx = v4395;

    // 0x18064b262: shr rcx, 0x3c
    rcx = t55;

    // 0x18064b266: mov r8, r11
    r8 = v4395;

    // 0x18064b269: shr r8, 0x20
    r8 = t56;

    // 0x18064b26d: shr r8, cl
    r8 = t57;

    // 0x18064b27a: sub rsi, r14
    rsi = t58;

    // 0x18064b27d: sub rsi, rdx
    rsi = v4426;

    // 0x18064b280: xor r8, r11
    r8 = t59;

    // 0x18064b283: imul r8, rax
    r8 = t60;

    // 0x18064b291: mov rbx, r10
    rbx = v4384;

    // 0x18064b294: xor rbx, r11
    rbx = t61;

    // 0x18064b297: imul rbx, r11
    rbx = t62;

    // 0x18064b29b: mov rcx, rbx
    rcx = v4464;

    // 0x18064b29e: shr rcx, 0x3c
    rcx = t63;

    // 0x18064b2a2: mov rax, rbx
    rax = v4464;

    // 0x18064b2a5: shr rax, 0x20
    rax = t64;

    // 0x18064b2a9: shr rax, cl
    rax = t65;

    // 0x18064b2ac: xor rax, rbx
    rax = t66;

    // 0x18064b2af: imul rax, r11
    rax = t67;

    // 0x18064b2b3: xor r8, rax
    r8 = t68;

    // 0x18064b2c0: mov rbx, r10
    rbx = v4384;

    // 0x18064b2c3: xor rbx, r11
    rbx = t69;

    // 0x18064b2c6: imul rbx, r11
    rbx = t70;

    // 0x18064b2ca: mov rcx, rbx
    rcx = v4522;

    // 0x18064b2cd: shr rcx, 0x3c
    rcx = t71;

    // 0x18064b2d1: mov r15, rbx
    r15 = v4522;

    // 0x18064b2d4: shr r15, 0x20
    r15 = t72;

    // 0x18064b2d8: shr r15, cl
    r15 = t73;

    // 0x18064b2e5: xor rcx, r8
    rcx = t74;

    // 0x18064b2e8: xor r15, rbx
    r15 = t75;

    // 0x18064b2eb: imul r15, r11
    r15 = t76;

    // 0x18064b2ef: xor r15, rax
    r15 = t77;

    // 0x18064b2fc: xor r8, r15
    r8 = t78;

    // 0x18064b2ff: or r8, rcx
    r8 = t79;

    // 0x18064b30c: mov rbx, r10
    rbx = v4384;

    // 0x18064b30f: xor rbx, r11
    rbx = t80;

    // 0x18064b312: imul rbx, r11
    rbx = t81;

    // 0x18064b316: mov rcx, rbx
    rcx = v4605;

    // 0x18064b319: shr rcx, 0x3c
    rcx = t82;

    // 0x18064b31d: mov r15, rbx
    r15 = v4605;

    // 0x18064b320: shr r15, 0x20
    r15 = t83;

    // 0x18064b324: shr r15, cl
    r15 = t84;

    // 0x18064b327: xor r15, rbx
    r15 = t85;

    // 0x18064b32a: imul r15, r11
    r15 = t86;

    // 0x18064b32e: xor r15, rax
    r15 = t87;

    // 0x18064b33b: xor rcx, r15
    rcx = t88;

    // 0x18064b350: or rcx, r8
    rcx = t89;

    // 0x18064b359: sete r15b
    r15 = t90;

    // 0x18064b36a: mov r11, r10
    r11 = v4384;

    // 0x18064b36d: xor r11, r8
    r11 = t91;

    // 0x18064b370: imul r11, r8
    r11 = t92;

    // 0x18064b374: mov rcx, r11
    rcx = v4716;

    // 0x18064b377: shr rcx, 0x3c
    rcx = t93;

    // 0x18064b37b: mov r13, r11
    r13 = v4716;

    // 0x18064b37e: shr r13, 0x20
    r13 = t94;

    // 0x18064b382: shr r13, cl
    r13 = t95;

    // 0x18064b385: xor r13, r11
    r13 = t96;

    // 0x18064b388: imul r13, r8
    r13 = t97;

    // 0x18064b38c: xor r13, rax
    r13 = t98;

    // 0x18064b38f: mov rax, r13
    rax = v4756;

    // 0x18064b392: sub rax, r14
    rax = t99;

    // 0x18064b395: sub rax, rdx
    rax = v4765;

    // 0x18064b398: sub rax, rsi
    rax = v4773;

    // 0x18064b3a5: add rcx, rax
    rcx = t100;

    // 0x18064b3a8: add r14, qword ptr [rbp - 0x70]
    r14 = t101;

    // 0x18064b3ac: add r14, rdx
    r14 = v4799;

    // 0x18064b3af: add r14, rsi
    r14 = v4807;

    // 0x18064b3bd: add r14, rcx
    r14 = v4815;

    // 0x18064b3c4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2941;

    // 0x18064b3c8: mov r9, rcx
    r9 = v4857;

    // 0x18064b3cb: shr r9, 0x28
    r9 = t102;

    // 0x18064b3d4: lea rsi, [rcx + rax]
    rsi = t103;

    // 0x18064b3e2: and rsi, r8
    rsi = t104;

    // 0x18064b3e8: adc r9d, 0
    r9 = t105;

    // 0x18064b3f6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3417;

    // 0x18064b3fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3499;

    // 0x18064b402: shl r9, 0x28
    r9 = t106;

    // 0x18064b406: or r9, rsi
    r9 = t107;

    // 0x18064b409: mov r14, qword ptr [rbp - 0x20]
    r14 = v4145;

    // 0x18064b40d: or r14, rdi
    r14 = v4929;

    // 0x18064b41a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2897;

    // 0x18064b421: mov rdi, rbx
    rdi = v4940;

    // 0x18064b424: and rdi, rsi
    rdi = t108;

    // 0x18064b427: add rdi, rdi
    rdi = t109;

    // 0x18064b42a: add rsi, rbx
    rsi = t110;

    // 0x18064b42d: mov rdx, rsi
    rdx = v4959;

    // 0x18064b430: sub rsi, rdi
    rsi = t111;

    // 0x18064b433: mov rdi, rbx
    rdi = v4940;

    // 0x18064b436: and rdi, r8
    rdi = t112;

    // 0x18064b439: and rdx, r8
    rdx = t113;

    // 0x18064b43c: and rsi, r8
    rsi = t114;

    // 0x18064b43f: mov rax, r10
    rax = v4384;

    // 0x18064b442: sub rax, r9
    rax = t115;

    // 0x18064b449: or r15, qword ptr [rbp - 0x10]
    r15 = v4670;

    // 0x18064b44d: mov r10, r15
    r10 = v5021;

    // 0x18064b450: or r10, r14
    r10 = v4931;

    // 0x18064b453: mov rcx, r10
    rcx = v5030;

    // 0x18064b456: imul rcx, rax
    rcx = v5002;

    // 0x18064b45a: add rcx, r9
    rcx = t116;

    // 0x18064b461: mov r8, rbx
    r8 = v4940;

    // 0x18064b464: shr r8, 0x28
    r8 = t117;

    // 0x18064b468: mov r11, rbx
    r11 = v4940;

    // 0x18064b46b: shr r11, 0x27
    r11 = t118;

    // 0x18064b46f: and r11d, 0x7df39c
    r11 = t119;

    // 0x18064b47b: seta al
    rax = t120;

    // 0x18064b47e: or eax, r11d
    rax = t121;

    // 0x18064b484: adc r8d, 0
    r8 = t122;

    // 0x18064b48c: mov rdx, qword ptr [rbp - 8]
    rdx = v3785;

    // 0x18064b490: mov rcx, qword ptr [rdx + rcx]
    rcx = v4902;

    // 0x18064b498: sub r8d, eax
    r8 = t123;

    // 0x18064b49b: add r8d, 0xffbef9ce
    r8 = t124;

    // 0x18064b4a2: shl r8, 0x28
    r8 = t125;

    // 0x18064b4a6: or r8, rsi
    r8 = t126;

    // 0x18064b4a9: mov r11, rbx
    r11 = v4940;

    // 0x18064b4ac: sub r11, r8
    r11 = t127;

    // 0x18064b4af: mov rdx, r11
    rdx = v5181;

    // 0x18064b4b2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3915;

    // 0x18064b4b6: imul rdx, rsi
    rdx = t128;

    // 0x18064b4d5: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x18064b4d9: xor rcx, r12
    rcx = t129;

    // 0x18064b4dc: mov rax, rcx
    rax = v5218;

    // 0x18064b4df: sub rax, r8
    rax = t130;

    // 0x18064b4e2: add r8, rdx
    r8 = t131;

    // 0x18064b4e5: sub rax, rdx
    rax = t132;

    // 0x18064b4e8: sub r11, rdx
    r11 = t133;

    // 0x18064b4eb: imul rax, r14
    rax = v5243;

    // 0x18064b4ef: add r8, rax
    r8 = t134;

    // 0x18064b4f2: sub r11, rax
    r11 = t135;

    // 0x18064b4f9: add r11, r8
    r11 = v5263;

    // 0x18064b4fc: mov r8, qword ptr [rbp - 0x68]
    r8 = v2969;

    // 0x18064b500: mov rax, qword ptr [rbp - 0x58]
    rax = v2941;

    // 0x18064b504: sub r8, rax
    r8 = t136;

    // 0x18064b507: imul r8, r10
    r8 = v5295;

    // 0x18064b50b: add r8, rax
    r8 = t137;

    // 0x18064b50e: mov r10, rax
    r10 = v5293;

    // 0x18064b511: sub r10, r9
    r10 = t138;

    // 0x18064b514: mov rax, r10
    rax = v5317;

    // 0x18064b517: imul rax, rsi
    rax = t139;

    // 0x18064b51b: add r9, rax
    r9 = t140;

    // 0x18064b51e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5002;

    // 0x18064b522: sub rdx, rax
    rdx = t141;

    // 0x18064b525: sub r10, rax
    r10 = t142;

    // 0x18064b528: imul rdx, r14
    rdx = v5341;

    // 0x18064b52c: add r9, rdx
    r9 = t143;

    // 0x18064b52f: sub r10, rdx
    r10 = t144;

    // 0x18064b536: add r10, r9
    r10 = v5361;

    // 0x18064b539: sub rcx, rbx
    rcx = t145;

    // 0x18064b53c: sub r12, rbx
    r12 = t146;

    // 0x18064b53f: imul rcx, r14
    rcx = v5389;

    // 0x18064b547: sub r12, rcx
    r12 = t147;

    // 0x18064b54e: add r12, rcx
    r12 = v5405;

    // 0x18064b551: add r12, rbx
    r12 = t148;

    // 0x18064b56c: imul rdx, r14
    rdx = v5469;

    // 0x18064b575: mov r14, qword ptr [rbp - 8]
    r14 = v5134;

    // 0x18064b584: mov r9, r14
    r9 = v5483;

    // 0x18064b597: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x18064b5d1: mov r9, qword ptr [rbp - 0x80]
    r9 = v4838;

    // 0x18064b5d5: lea r9, [rdi + r9 + 0x3534b]
    r9 = t149;

    // 0x18064b5e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5043;

    // 0x18064b5ff: mov r8, qword ptr [rbp - 0x38]
    r8 = v5440;

    // 0x18064b620: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3447;

    // 0x18064b63b: add rsi, qword ptr [rbp - 0x50]
    rsi = v5721;

    // 0x18064b643: mov r10, qword ptr [rbp - 0x10]
    r10 = v4670;

    // 0x18064b64b: sub rsi, rax
    rsi = v5745;

    // 0x18064b64e: add rdx, rax
    rdx = v5753;

    // 0x18064b651: mov r11, qword ptr [rbp - 0x88]
    r11 = v4698;

    // 0x18064b65c: add rdx, rsi
    rdx = v5775;

    // 0x18064b682: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2794;

    // 0x18064b686: mov rax, qword ptr [rbp - 0x68]
    rax = v2969;

    // 0x18064b68a: sub rax, rdx
    rax = t150;

    // 0x18064b68d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3800;

    // 0x18064b694: sub rax, rsi
    rax = t151;

    // 0x18064b697: add rcx, rax
    rcx = t152;

    // 0x18064b69e: sub r13, rsi
    r13 = t153;

    // 0x18064b6a1: sub r13, rcx
    r13 = v5861;

    // 0x18064b6ae: add rax, r13
    rax = t154;

    // 0x18064b6b1: add rsi, rdx
    rsi = t155;

    // 0x18064b6b4: add rsi, rcx
    rsi = v5887;

    // 0x18064b6c1: add rcx, rsi
    rcx = t156;

    // 0x18064b6c8: add rcx, rax
    rcx = v5905;

    // 0x18064b6d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v2822;

    // 0x18064b6d7: mov rcx, rdx
    rcx = v5827;

    // 0x18064b6f2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3915;

    // 0x18064b6f6: imul rdi, rcx
    rdi = t157;

    // 0x18064b704: imul rax, rcx
    rax = t158;

    // 0x18064b712: add rcx, rax
    rcx = t159;

    // 0x18064b715: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5983;

    // 0x18064b71a: sub rax, rcx
    rax = t160;

    // 0x18064b727: add rdx, rax
    rdx = t161;

    // 0x18064b72e: sub rax, rdx
    rax = v5995;

    // 0x18064b73b: add rsi, rax
    rsi = t162;

    // 0x18064b742: add rdi, r8
    rdi = t163;

    // 0x18064b745: add rdi, rcx
    rdi = t164;

    // 0x18064b748: add rdi, rdx
    rdi = v6047;

    // 0x18064b74b: add rdi, rsi
    rdi = v6055;

    // 0x18064b758: add rax, rdi
    rax = t165;

    // 0x18064b75b: add rax, r9
    rax = t166;

    // 0x18064b765: pop rbp
    rbp = v2057;

    // 0x1803b64e7: mov rsp, r12
    rsp = v5530;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5619;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5283;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5381;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5307;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5665;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5789;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v6129;

    // 0x180198970: mov r8, rcx
    r8 = v6129;

    // 0x180198973: imul r8, rax
    r8 = t167;

    // 0x180198977: mov r14, r8
    r14 = v6267;

    // 0x18019897a: shr r14, 0x20
    r14 = t168;

    // 0x18019897e: mov rcx, r8
    rcx = v6267;

    // 0x180198981: shr rcx, 0x3c
    rcx = t169;

    // 0x180198985: shr r14, cl
    r14 = t170;

    // 0x180198988: mov rsi, rdx
    rsi = v6131;

    // 0x18019898b: xor r14, r8
    r14 = t171;

    // 0x18019898e: imul r14, rax
    r14 = t172;

    // 0x180198992: xor r14, rdi
    r14 = t173;

    // 0x18019899f: imul rax, r14
    rax = t174;

    // 0x1801989aa: neg rax
    rax = t175;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t176;

    // 0x1801989c6: neg rax
    rax = t177;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t178;

    // 0x1801989e2: neg rax
    rax = t179;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t180;

    // 0x180198a01: xor r8, rdi
    r8 = t181;

    // 0x180198a04: xor r8, rax
    r8 = t182;

    // 0x180198a11: imul rax, r14
    rax = t183;

    // 0x180198a1c: sub r9, rax
    r9 = t184;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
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
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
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
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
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
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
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
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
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
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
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
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803af2a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801aafe9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801aaffa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18064acd5: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18064ace7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xb7;
    *(uint8_t*)0x7fff001fedc6 = 0x11;
    *(uint8_t*)0x7fff001fedc5 = 0xe4;
    *(uint8_t*)0x7fff001fedc4 = 0xa6;
    *(uint8_t*)0x7fff001fedc3 = 0x75;
    *(uint8_t*)0x7fff001fedc2 = 0xb6;
    *(uint8_t*)0x7fff001fedc1 = 0x68;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x18064acf0: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t269;
    *(uint8_t*)0x7fff001fee06 = t270;
    *(uint8_t*)0x7fff001fee05 = t271;
    *(uint8_t*)0x7fff001fee04 = t272;
    *(uint8_t*)0x7fff001fee03 = t273;
    *(uint8_t*)0x7fff001fee02 = t274;
    *(uint8_t*)0x7fff001fee01 = t275;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x18064acfe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x18064ad24: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x701785723f2482a;

    // 0x18064ad50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t276;
    *(uint8_t*)0x7fff001feda6 = t277;
    *(uint8_t*)0x7fff001feda5 = t278;
    *(uint8_t*)0x7fff001feda4 = t279;
    *(uint8_t*)0x7fff001feda3 = t280;
    *(uint8_t*)0x7fff001feda2 = t281;
    *(uint8_t*)0x7fff001feda1 = t282;
    *(uint64_t*)0x7fff001feda0 = v2897;

    // 0x18064ad61: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x18064ad6f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v2941;

    // 0x18064ad7a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t290;
    *(uint8_t*)0x7fff001fee2e = t291;
    *(uint8_t*)0x7fff001fee2d = t292;
    *(uint8_t*)0x7fff001fee2c = t293;
    *(uint8_t*)0x7fff001fee2b = t294;
    *(uint8_t*)0x7fff001fee2a = t295;
    *(uint8_t*)0x7fff001fee29 = t296;
    *(uint64_t*)0x7fff001fee28 = v2954;

    // 0x18064ad8c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t297;
    *(uint8_t*)0x7fff001fedce = t298;
    *(uint8_t*)0x7fff001fedcd = t299;
    *(uint8_t*)0x7fff001fedcc = t300;
    *(uint8_t*)0x7fff001fedcb = t301;
    *(uint8_t*)0x7fff001fedca = t302;
    *(uint8_t*)0x7fff001fedc9 = t303;
    *(uint64_t*)0x7fff001fedc8 = v2969;

    // 0x18064ad9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t304;
    *(uint8_t*)0x7fff001fedfe = t305;
    *(uint8_t*)0x7fff001fedfd = t306;
    *(uint8_t*)0x7fff001fedfc = t307;
    *(uint8_t*)0x7fff001fedfb = t308;
    *(uint8_t*)0x7fff001fedfa = t309;
    *(uint8_t*)0x7fff001fedf9 = t310;
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x18064ada9: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2997;

    // 0x18064adb7: mov qword ptr [r9 + rdx], rax
    *(uint8_t*)0x7fff001fedbf = t290;
    *(uint8_t*)0x7fff001fedbe = t291;
    *(uint8_t*)0x7fff001fedbd = t292;
    *(uint8_t*)0x7fff001fedbc = t293;
    *(uint8_t*)0x7fff001fedbb = t294;
    *(uint8_t*)0x7fff001fedba = t295;
    *(uint8_t*)0x7fff001fedb9 = t296;
    *(uint64_t*)0x7fff001fedb8 = v2954;

    // 0x18064adef: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v2967;

    // 0x18064ae27: mov qword ptr [r8 + rdx], rcx
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x18064ae5f: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedbf = t304;
    *(uint8_t*)0x7fff001fedbe = t305;
    *(uint8_t*)0x7fff001fedbd = t306;
    *(uint8_t*)0x7fff001fedbc = t307;
    *(uint8_t*)0x7fff001fedbb = t308;
    *(uint8_t*)0x7fff001fedba = t309;
    *(uint8_t*)0x7fff001fedb9 = t310;
    *(uint64_t*)0x7fff001fedb8 = v2984;

    // 0x18064ae97: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fedbf = t269;
    *(uint8_t*)0x7fff001fedbe = t270;
    *(uint8_t*)0x7fff001fedbd = t271;
    *(uint8_t*)0x7fff001fedbc = t272;
    *(uint8_t*)0x7fff001fedbb = t273;
    *(uint8_t*)0x7fff001fedba = t274;
    *(uint8_t*)0x7fff001fedb9 = t275;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x18064aec2: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2865;

    // 0x18064aed6: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fedbf = t297;
    *(uint8_t*)0x7fff001fedbe = t298;
    *(uint8_t*)0x7fff001fedbd = t299;
    *(uint8_t*)0x7fff001fedbc = t300;
    *(uint8_t*)0x7fff001fedbb = t301;
    *(uint8_t*)0x7fff001fedba = t302;
    *(uint8_t*)0x7fff001fedb9 = t303;
    *(uint64_t*)0x7fff001fedb8 = v2969;

    // 0x18064aef4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3355;

    // 0x18064af27: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3417;

    // 0x18064af45: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe1;
    *(uint8_t*)0x7fff001fed8e = 0x50;
    *(uint8_t*)0x7fff001fed8d = 0xf2;
    *(uint8_t*)0x7fff001fed8c = 0xc8;
    *(uint8_t*)0x7fff001fed8b = 0x18;
    *(uint8_t*)0x7fff001fed8a = 0x7;
    *(uint8_t*)0x7fff001fed89 = 0x3a;
    *(uint64_t*)0x7fff001fed88 = v3447;

    // 0x18064af4f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xe6;
    *(uint8_t*)0x7fff001fed9e = 0x6;
    *(uint8_t*)0x7fff001fed9d = 0x5a;
    *(uint8_t*)0x7fff001fed9c = 0xa5;
    *(uint8_t*)0x7fff001fed9b = 0x3f;
    *(uint8_t*)0x7fff001fed9a = 0x74;
    *(uint8_t*)0x7fff001fed99 = 0xa5;
    *(uint64_t*)0x7fff001fed98 = v3466;

    // 0x18064af6a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x1e;
    *(uint8_t*)0x7fff001fee0e = 0xaf;
    *(uint8_t*)0x7fff001fee0d = 0x8d;
    *(uint8_t*)0x7fff001fee0c = 0x36;
    *(uint8_t*)0x7fff001fee0b = 0xe8;
    *(uint8_t*)0x7fff001fee0a = 0x18;
    *(uint8_t*)0x7fff001fee09 = 0xb5;
    *(uint64_t*)0x7fff001fee08 = v3499;

    // 0x18064af82: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd73dd7e92965978;

    // 0x18064b060: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3785;

    // 0x18064b067: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t318;
    *(uint8_t*)0x7fff001fed96 = t319;
    *(uint8_t*)0x7fff001fed95 = t320;
    *(uint8_t*)0x7fff001fed94 = t321;
    *(uint8_t*)0x7fff001fed93 = t322;
    *(uint8_t*)0x7fff001fed92 = t323;
    *(uint8_t*)0x7fff001fed91 = t324;
    *(uint64_t*)0x7fff001fed90 = v3800;

    // 0x18064b0bb: cmp r11, rax
    *(bytes<0>*)<sym> = t325;

    // 0x18064b0c6: and eax, r8d
    *(bytes<0>*)<sym> = t326;

    // 0x18064b0cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t327;
    *(uint8_t*)0x7fff001fedf6 = t328;
    *(uint8_t*)0x7fff001fedf5 = t329;
    *(uint8_t*)0x7fff001fedf4 = t330;
    *(uint8_t*)0x7fff001fedf3 = t331;
    *(uint8_t*)0x7fff001fedf2 = t332;
    *(uint8_t*)0x7fff001fedf1 = t333;
    *(uint64_t*)0x7fff001fedf0 = v3915;

    // 0x18064b185: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x70;
    *(uint8_t*)0x7fff001fedee = 0x2d;
    *(uint8_t*)0x7fff001feded = 0xfd;
    *(uint8_t*)0x7fff001fedec = 0x4;
    *(uint8_t*)0x7fff001fedeb = 0x42;
    *(uint8_t*)0x7fff001fedea = 0x64;
    *(uint8_t*)0x7fff001fede9 = 0x34;
    *(uint64_t*)0x7fff001fede8 = v3545;

    // 0x18064b18f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4145;

    // 0x18064b1da: mov qword ptr [rdi + r10], rcx
    *(uint64_t*)0x7fff001fedb8 = v4228;

    // 0x18064b1f7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ec6372d57f1bfc4;

    // 0x18064b348: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4670;

    // 0x18064b3b6: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4698;

    // 0x18064b3c0: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v4838;

    // 0x18064b3e5: cmp rsi, rax
    *(bytes<0>*)<sym> = t341;

    // 0x18064b3e8: adc r9d, 0
    *(bytes<0>*)<sym> = t342;

    // 0x18064b3fe: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1e;
    *(uint8_t*)0x7fff001fedbe = 0xaf;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0x36;
    *(uint8_t*)0x7fff001fedbb = 0xe8;
    *(uint8_t*)0x7fff001fedba = 0x18;
    *(uint8_t*)0x7fff001fedb9 = 0xb5;
    *(uint64_t*)0x7fff001fedb8 = v4902;

    // 0x18064b445: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t343;
    *(uint8_t*)0x7fff001fee06 = t344;
    *(uint8_t*)0x7fff001fee05 = t345;
    *(uint8_t*)0x7fff001fee04 = t346;
    *(uint8_t*)0x7fff001fee03 = t347;
    *(uint8_t*)0x7fff001fee02 = t348;
    *(uint8_t*)0x7fff001fee01 = t349;
    *(uint64_t*)0x7fff001fee00 = v5002;

    // 0x18064b45d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t350;
    *(uint8_t*)0x7fff001fee1e = t351;
    *(uint8_t*)0x7fff001fee1d = t352;
    *(uint8_t*)0x7fff001fee1c = t353;
    *(uint8_t*)0x7fff001fee1b = t354;
    *(uint8_t*)0x7fff001fee1a = t355;
    *(uint8_t*)0x7fff001fee19 = t356;
    *(uint64_t*)0x7fff001fee18 = v5043;

    // 0x18064b46f: and r11d, 0x7df39c
    *(bytes<0>*)<sym> = t357;

    // 0x18064b478: cmp rsi, rdx
    *(bytes<0>*)<sym> = t358;

    // 0x18064b47e: or eax, r11d
    *(bytes<0>*)<sym> = t359;

    // 0x18064b481: cmp rdx, rdi
    *(bytes<0>*)<sym> = t360;

    // 0x18064b484: adc r8d, 0
    *(bytes<0>*)<sym> = t361;

    // 0x18064b494: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x1e;
    *(uint8_t*)0x7fff001fee2e = 0xaf;
    *(uint8_t*)0x7fff001fee2d = 0x8d;
    *(uint8_t*)0x7fff001fee2c = 0x36;
    *(uint8_t*)0x7fff001fee2b = 0xe8;
    *(uint8_t*)0x7fff001fee2a = 0x18;
    *(uint8_t*)0x7fff001fee29 = 0xb5;
    *(uint64_t*)0x7fff001fee28 = v5134;

    // 0x18064b498: sub r8d, eax
    *(bytes<0>*)<sym> = t362;

    // 0x18064b49b: add r8d, 0xffbef9ce
    *(bytes<0>*)<sym> = t363;

    // 0x18064b543: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4931;

    // 0x18064b554: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v5440;

    // 0x18064b58e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x18b522;

    // 0x18064b5b6: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x8d36e8;

    // 0x18064b5c5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8d36e8;

    // 0x18064b5dd: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t371;
    *(uint8_t*)0x7fff001fee46 = t372;
    *(uint8_t*)0x7fff001fee45 = t373;
    *(uint8_t*)0x7fff001fee44 = t374;
    *(uint8_t*)0x7fff001fee43 = t375;
    *(uint8_t*)0x7fff001fee42 = t376;
    *(uint8_t*)0x7fff001fee41 = t377;
    *(uint64_t*)0x7fff001fee40 = v5606;

    // 0x18064b5e5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
    *(uint64_t*)0x7fff001fee48 = v5619;

    // 0x18064b5ea: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t385;
    *(uint8_t*)0x7fff001feebe = t386;
    *(uint8_t*)0x7fff001feebd = t387;
    *(uint8_t*)0x7fff001feebc = t388;
    *(uint8_t*)0x7fff001feebb = t389;
    *(uint8_t*)0x7fff001feeba = t390;
    *(uint8_t*)0x7fff001feeb9 = t391;
    *(uint64_t*)0x7fff001feeb8 = v5283;

    // 0x18064b5ef: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t392;
    *(uint8_t*)0x7fff001feec6 = t393;
    *(uint8_t*)0x7fff001feec5 = t394;
    *(uint8_t*)0x7fff001feec4 = t395;
    *(uint8_t*)0x7fff001feec3 = t396;
    *(uint8_t*)0x7fff001feec2 = t397;
    *(uint8_t*)0x7fff001feec1 = t398;
    *(uint64_t*)0x7fff001feec0 = v5381;

    // 0x18064b5f7: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v5307;

    // 0x18064b603: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v5665;

    // 0x18064b65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x50;
    *(uint8_t*)0x7fff001fefb6 = 0xf6;
    *(uint8_t*)0x7fff001fefb5 = 0x63;
    *(uint8_t*)0x7fff001fefb4 = 0xc3;
    *(uint8_t*)0x7fff001fefb3 = 0x66;
    *(uint8_t*)0x7fff001fefb2 = 0xb8;
    *(uint8_t*)0x7fff001fefb1 = 0x4f;
    *(uint64_t*)0x7fff001fefb0 = v5789;

    // 0x18064b6cb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v5917;

    // 0x18064b6ea: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5950;

    // 0x1803b64ea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803b64ef;

    // 0x1803b64f7: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803b64fc;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t420;
    *(uint8_t*)0x7fff001feff6 = t421;
    *(uint8_t*)0x7fff001feff5 = t422;
    *(uint8_t*)0x7fff001feff4 = t423;
    *(uint8_t*)0x7fff001feff3 = t424;
    *(uint8_t*)0x7fff001feff2 = t425;
    *(uint8_t*)0x7fff001feff1 = t426;
    *(uint64_t*)0x7fff001feff0 = v6137;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t427;
    *(uint8_t*)0x7fff001fefee = t428;
    *(uint8_t*)0x7fff001fefed = t429;
    *(uint8_t*)0x7fff001fefec = t430;
    *(uint8_t*)0x7fff001fefeb = t431;
    *(uint8_t*)0x7fff001fefea = t432;
    *(uint8_t*)0x7fff001fefe9 = t433;
    *(uint64_t*)0x7fff001fefe8 = v6141;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t434;
    *(uint8_t*)0x7fff001fefe6 = t435;
    *(uint8_t*)0x7fff001fefe5 = t436;
    *(uint8_t*)0x7fff001fefe4 = t437;
    *(uint8_t*)0x7fff001fefe3 = t438;
    *(uint8_t*)0x7fff001fefe2 = t439;
    *(uint8_t*)0x7fff001fefe1 = t440;
    *(uint64_t*)0x7fff001fefe0 = v6157;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v6115;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t448;
    *(uint8_t*)0x7fff001fefd6 = t449;
    *(uint8_t*)0x7fff001fefd5 = t450;
    *(uint8_t*)0x7fff001fefd4 = t451;
    *(uint8_t*)0x7fff001fefd3 = t452;
    *(uint8_t*)0x7fff001fefd2 = t453;
    *(uint8_t*)0x7fff001fefd1 = t454;
    *(uint64_t*)0x7fff001fefd0 = v6149;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xf74c582c874d34da: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t455;
    *(uint8_t*)0x5c5897c6460dd94c = t455;

    // 0xf74c582c874d34dc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t456;
    *(uint8_t*)0x5c5897c6460dd94c = t456;

    // 0xf74c582c874d34de: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t457;
    *(uint8_t*)0x5c5897c6460dd94c = t457;

    // 0xf74c582c874d34e0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t458;
    *(uint8_t*)0x5c5897c6460dd94c = t458;

    // 0xf74c582c874d34e2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t459;
    *(uint8_t*)0x5c5897c6460dd94c = t459;

    // 0xf74c582c874d34e4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t460;
    *(uint8_t*)0x5c5897c6460dd94c = t460;

    // 0xf74c582c874d34e6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t461;
    *(uint8_t*)0x5c5897c6460dd94c = t461;

    // 0xf74c582c874d34e8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t462;
    *(uint8_t*)0x5c5897c6460dd94c = t462;

    // 0xf74c582c874d34ea: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t463;
    *(uint8_t*)0x5c5897c6460dd94c = t463;

    // 0xf74c582c874d34ec: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t464;
    *(uint8_t*)0x5c5897c6460dd94c = t464;

    // 0xf74c582c874d34ee: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t465;
    *(uint8_t*)0x5c5897c6460dd94c = t465;

    // 0xf74c582c874d34f0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t466;
    *(uint8_t*)0x5c5897c6460dd94c = t466;

    // 0xf74c582c874d34f2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t467;
    *(uint8_t*)0x5c5897c6460dd94c = t467;

    // 0xf74c582c874d34f4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t468;
    *(uint8_t*)0x5c5897c6460dd94c = t468;

    // 0xf74c582c874d34f6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t469;
    *(uint8_t*)0x5c5897c6460dd94c = t469;

    // 0xf74c582c874d34f8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t470;
    *(uint8_t*)0x5c5897c6460dd94c = t470;

    // 0xf74c582c874d34fa: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t471;
    *(uint8_t*)0x5c5897c6460dd94c = t471;

    // 0xf74c582c874d34fc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t472;
    *(uint8_t*)0x5c5897c6460dd94c = t472;

    // 0xf74c582c874d34fe: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t473;
    *(uint8_t*)0x5c5897c6460dd94c = t473;

    // 0xf74c582c874d3500: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t474;
    *(uint8_t*)0x5c5897c6460dd94c = t474;

    // 0xf74c582c874d3502: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t475;
    *(uint8_t*)0x5c5897c6460dd94c = t475;

    // 0xf74c582c874d3504: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t476;
    *(uint8_t*)0x5c5897c6460dd94c = t476;

    // 0xf74c582c874d3506: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t477;
    *(uint8_t*)0x5c5897c6460dd94c = t477;

    // 0xf74c582c874d3508: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t478;
    *(uint8_t*)0x5c5897c6460dd94c = t478;

    // 0xf74c582c874d350a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t479;
    *(uint8_t*)0x5c5897c6460dd94c = t479;

    // 0xf74c582c874d350c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t480;
    *(uint8_t*)0x5c5897c6460dd94c = t480;

    // 0xf74c582c874d350e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t481;
    *(uint8_t*)0x5c5897c6460dd94c = t481;

    // 0xf74c582c874d3510: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t482;
    *(uint8_t*)0x5c5897c6460dd94c = t482;

    // 0xf74c582c874d3512: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t483;
    *(uint8_t*)0x5c5897c6460dd94c = t483;

    // 0xf74c582c874d3514: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t484;
    *(uint8_t*)0x5c5897c6460dd94c = t484;

    // 0xf74c582c874d3516: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t485;
    *(uint8_t*)0x5c5897c6460dd94c = t485;

    // 0xf74c582c874d3518: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t486;
    *(uint8_t*)0x5c5897c6460dd94c = t486;

    // 0xf74c582c874d351a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t487;
    *(uint8_t*)0x5c5897c6460dd94c = t487;

    // 0xf74c582c874d351c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t488;
    *(uint8_t*)0x5c5897c6460dd94c = t488;

    // 0xf74c582c874d351e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t489;
    *(uint8_t*)0x5c5897c6460dd94c = t489;

    // 0xf74c582c874d3520: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t490;
    *(uint8_t*)0x5c5897c6460dd94c = t490;

    // 0xf74c582c874d3522: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t491;
    *(uint8_t*)0x5c5897c6460dd94c = t491;

    // 0xf74c582c874d3524: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t492;
    *(uint8_t*)0x5c5897c6460dd94c = t492;

    // 0xf74c582c874d3526: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t493;
    *(uint8_t*)0x5c5897c6460dd94c = t493;

    // 0xf74c582c874d3528: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t494;
    *(uint8_t*)0x5c5897c6460dd94c = t494;

    // 0xf74c582c874d352a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t495;
    *(uint8_t*)0x5c5897c6460dd94c = t495;

    // 0xf74c582c874d352c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t496;
    *(uint8_t*)0x5c5897c6460dd94c = t496;

    // 0xf74c582c874d352e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t497;
    *(uint8_t*)0x5c5897c6460dd94c = t497;
```
