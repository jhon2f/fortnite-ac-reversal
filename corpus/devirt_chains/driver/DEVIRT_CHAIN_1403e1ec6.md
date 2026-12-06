# Devirtualized pseudocode — chain driver_1403e1ec6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1ec6` |
| seed | `0x798ee94bec03e08` |
| insns_emulated | `4000` |
| expected_insns | `967` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef6ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 906 |
| raw mem_writes | 7134 |
| stmts after lifting | 8040 |
| constant-only writes before fold | 7107 |
| constant-only writes after fold  | 7107 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 6538 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x600000000400
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef6ee
```

## CSE common sub-expressions

```
    t1 = (v4250 ^ v4248)
    t2 = (v4252 * v4248)
    t3 = (v4263 >> 0x3c)
    t4 = (v4272 >> 0x20)
    t5 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
    t6 = (v4281 ^ v4259)
    t7 = (v4298 * v4248)
    t8 = (v4311 ^ v4309)
    t9 = (v4313 * v4309)
   t10 = (v4324 >> 0x3c)
   t11 = (v4333 >> 0x20)
   t12 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t13 = (v4342 ^ v4320)
   t14 = (v4349 * v4309)
   t15 = (v4305 ^ v4356)
   t16 = (v4369 ^ v4367)
   t17 = (v4371 * v4367)
   t18 = (v4382 >> 0x3c)
   t19 = (v4391 >> 0x20)
   t20 = (v4393 >> (zext<64>(extract<7:0>(v4384)) & 0x3f))
   t21 = (v4407 ^ v4360)
   t22 = (v4400 ^ v4378)
   t23 = (v4429 * v4367)
   t24 = (v4436 ^ v4356)
   t25 = (v4449 ^ v4447)
   t26 = (v4451 * v4447)
   t27 = (v4462 >> 0x3c)
   t28 = (v4471 >> 0x20)
   t29 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t30 = (v4487 ^ v4440)
   t31 = (v4480 ^ v4458)
   t32 = (v4509 * v4447)
   t33 = (v4516 ^ v4356)
   t34 = (v4527 ^ v4520)
   t35 = (v4612 | v4416)
   t36 = (v4614 | v4536)
   t37 = concat(0x0, ((v4633 == 1) ? 0x1 : 0x0))
   t38 = (v3510 ^ v4639)
   t39 = (v4641 * v4639)
   t40 = (v4652 >> 0x3c)
   t41 = (v4661 >> 0x20)
   t42 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
   t43 = zext<?>(v4677)
   t44 = (v4670 ^ v4648)
   t45 = (v4696 * v4639)
   t46 = (v4703 ^ v4356)
   t47 = (v4735 - v4608)
   t48 = (v4745 + v4737)
   t49 = (v4747 * v4678)
   t50 = (v4755 + v4608)
   t51 = (v5063 - v5061)
   t52 = (v4759 + v5086)
   t53 = (v5215 - v5202)
   t54 = (v5225 + v5217)
   t55 = (v5061 + v5239)
   t56 = (v5297 - v5247)
   t57 = (v5659 - v5202)
   t58 = (v4759 + v3299)
   t59 = (v5677 + v5239)
   t60 = (v5709 + v5701)
   t61 = (v5693 + v5719)
   t62 = (v5756 * v5752)
   t63 = (v5762 | v4595)
   t64 = (v5771 * v5754)
   t65 = (v5794 * v5786)
   t66 = (v5796 + v5758)
   t67 = (v5790 * v5792)
   t68 = (v5812 * v5786)
   t69 = (v5814 + v5808)
   t70 = (v5818 + v5847)
   t71 = (v5860 + v5818)
   t72 = (v5856 + v5818)
   t73 = (v5854 - v5887)
   t74 = (v5870 - v5887)
   t75 = (v5887 + v5800)
   t76 = (v5975 * v5971)
   t77 = (v5773 | v5880)
   t78 = (v5988 * v5973)
   t79 = (v6007 * v6001)
   t80 = (v6009 + v5977)
   t81 = (v5973 * v6005)
   t82 = (v6025 * v6001)
   t83 = (v6027 + v6021)
   t84 = (v6031 + v6039)
   t85 = (v6039 * v5971)
   t86 = (v6043 + v6031)
   t87 = (v6129 * v6131)
   t88 = (v6160 | v4409)
   t89 = concat(extract<63:8>(v6141), 0x0)
   t90 = zext<?>(v6171)
   t91 = concat(extract<63:8>(v6172), 0xa6)
   t92 = (v6162 | v4489)
   t93 = concat(0x7ec6b4, ((v6240 == 0) ? 0x1 : 0x0))
   t94 = concat(0x7ec6b4, (((v6240 == 0) ? 0x1 : 0x0) & 0xa6))
   t95 = concat(extract<63:8>(v6141), 0x1)
   t96 = zext<?>(v6268)
   t97 = zext<?>(v6273)
   t98 = (v6292 * v6281)
   t99 = (v6296 + v6290)
  t100 = (v6323 * v6319)
  t101 = (v5981 * v6321)
  t102 = (v6348 * v6329)
  t103 = (v6350 + v6325)
  t104 = (v6344 * v6346)
  t105 = zext<?>(v6394)
  t106 = zext<?>(v6402)
  t107 = zext<?>(v6407)
  t108 = zext<?>(v6418)
  t109 = zext<?>(v6421)
  t110 = zext<?>(v6429)
  t111 = zext<?>(v6437)
  t112 = (v6445 >> 0x1b)
  t113 = zext<?>(v6456)
  t114 = zext<?>(v6459)
  t115 = zext<?>(v6476)
  t116 = zext<?>(v6479)
  t117 = concat(0x0, (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((~(v6513) & ~(v6517)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6521)
  t120 = zext<?>(v6532)
  t121 = zext<?>(v6540)
  t122 = zext<?>(v6549)
  t123 = zext<?>(v6558)
  t124 = (v6550 << 0x1b)
  t125 = (v6438 | v6566)
  t126 = (v6580 >> 0x36)
  t127 = zext<?>(v6609)
  t128 = concat(0x0, (((~(v6626) & ~(v6630)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6651)
  t130 = concat(0x0, ((v6672 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6676)
  t132 = zext<?>(v6684)
  t133 = concat(0x0, (((~(v6701) & ~(v6705)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6776)
  t135 = zext<?>(v6785)
  t136 = concat(0x0, ((v6806 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6810)
  t138 = zext<?>(v6818)
  t139 = zext<?>(v6826)
  t140 = zext<?>(v6837)
  t141 = zext<?>(v6846)
  t142 = zext<?>(v6855)
  t143 = (v6864 & v6573)
  t144 = (v6856 << 0x36)
  t145 = (v6866 | v6873)
  t146 = (v6887 * v6329)
  t147 = (v6889 + v6373)
  t148 = (v6319 * v6880)
  t149 = (v6901 + v6893)
  t150 = (v6893 + v6880)
  t151 = (v7046 + v7063)
  t152 = (v7056 * v7065)
  t153 = (v7071 * v7063)
  t154 = (v7073 + v7046)
  t155 = (v7077 - v7067)
  t156 = (v7067 + v7037)
  t157 = (v7101 + v7093)
  t158 = (v7143 - v6880)
  t159 = (v7153 + v6880)
  t160 = (v7180 * v7176)
  t161 = (v7186 * v7188)
  t162 = (v7196 * v7188)
  t163 = (v7188 * v7178)
  t164 = (v7214 * v7208)
  t165 = (v7216 + v7182)
  t166 = (v7178 * v7212)
  t167 = (v7241 * v7208)
  t168 = (v7243 + v7237)
  t169 = (v7257 + v7247)
  t170 = (v7247 + v7277)
  t171 = (v7281 + v7247)
  t172 = (v7279 - v7273)
  t173 = (v7285 - v7273)
  t174 = (v7273 + v7220)
  t175 = (v7374 - v7370)
  t176 = (v7384 + v7376)
  t177 = (v7386 * v4678)
  t178 = (v7394 + v7370)
  t179 = (v7406 - v7398)
  t180 = (v7416 + v7408)
  t181 = (v7440 - v7432)
  t182 = (v7442 + v7450)
  t183 = (v7432 + v3299)
  t184 = (v7468 + v7460)
  t185 = (v7501 + v7204)
  t186 = (v7503 - v7513)
  t187 = (v7525 + v7517)
  t188 = (v7547 + v7539)
  t189 = (v7190 + v2794)
  t190 = (v7573 + v7513)
  t191 = (v7613 + v7605)
  t192 = (v7615 + v6709)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v3484)
  t278 = extract<55:48>(v3484)
  t279 = extract<47:40>(v3484)
  t280 = extract<39:32>(v3484)
  t281 = extract<31:24>(v3484)
  t282 = extract<23:16>(v3484)
  t283 = extract<15:8>(v3484)
  t284 = extract<63:56>(v3497)
  t285 = extract<55:48>(v3497)
  t286 = extract<47:40>(v3497)
  t287 = extract<39:32>(v3497)
  t288 = extract<31:24>(v3497)
  t289 = extract<23:16>(v3497)
  t290 = extract<15:8>(v3497)
  t291 = extract<63:56>(v3512)
  t292 = extract<55:48>(v3512)
  t293 = extract<47:40>(v3512)
  t294 = extract<39:32>(v3512)
  t295 = extract<31:24>(v3512)
  t296 = extract<23:16>(v3512)
  t297 = extract<15:8>(v3512)
  t298 = extract<63:56>(v3538)
  t299 = extract<55:48>(v3538)
  t300 = extract<47:40>(v3538)
  t301 = extract<39:32>(v3538)
  t302 = extract<31:24>(v3538)
  t303 = extract<23:16>(v3538)
  t304 = extract<15:8>(v3538)
  t305 = extract<63:56>(v3553)
  t306 = extract<55:48>(v3553)
  t307 = extract<47:40>(v3553)
  t308 = extract<39:32>(v3553)
  t309 = extract<31:24>(v3553)
  t310 = extract<23:16>(v3553)
  t311 = extract<15:8>(v3553)
  t312 = extract<63:56>(v3566)
  t313 = extract<55:48>(v3566)
  t314 = extract<47:40>(v3566)
  t315 = extract<39:32>(v3566)
  t316 = extract<31:24>(v3566)
  t317 = extract<23:16>(v3566)
  t318 = extract<15:8>(v3566)
  t319 = extract<63:56>(v3579)
  t320 = extract<55:48>(v3579)
  t321 = extract<47:40>(v3579)
  t322 = extract<39:32>(v3579)
  t323 = extract<31:24>(v3579)
  t324 = extract<23:16>(v3579)
  t325 = extract<15:8>(v3579)
  t326 = extract<63:56>(v3592)
  t327 = extract<55:48>(v3592)
  t328 = extract<47:40>(v3592)
  t329 = extract<39:32>(v3592)
  t330 = extract<31:24>(v3592)
  t331 = extract<23:16>(v3592)
  t332 = extract<15:8>(v3592)
  t333 = extract<63:56>(v4409)
  t334 = extract<55:48>(v4409)
  t335 = extract<47:40>(v4409)
  t336 = extract<39:32>(v4409)
  t337 = extract<31:24>(v4409)
  t338 = extract<23:16>(v4409)
  t339 = extract<15:8>(v4409)
  t340 = extract<63:56>(v4489)
  t341 = extract<55:48>(v4489)
  t342 = extract<47:40>(v4489)
  t343 = extract<39:32>(v4489)
  t344 = extract<31:24>(v4489)
  t345 = extract<23:16>(v4489)
  t346 = extract<15:8>(v4489)
  t347 = extract<63:56>(v4529)
  t348 = extract<55:48>(v4529)
  t349 = extract<47:40>(v4529)
  t350 = extract<39:32>(v4529)
  t351 = extract<31:24>(v4529)
  t352 = extract<23:16>(v4529)
  t353 = extract<15:8>(v4529)
  t354 = (extract<31:0>(v4637) & 0x1)
  t355 = extract<63:56>(v4678)
  t356 = extract<55:48>(v4678)
  t357 = extract<47:40>(v4678)
  t358 = extract<39:32>(v4678)
  t359 = extract<31:24>(v4677)
  t360 = extract<23:16>(v4677)
  t361 = extract<15:8>(v4677)
  t362 = extract<63:56>(v4714)
  t363 = extract<55:48>(v4714)
  t364 = extract<47:40>(v4714)
  t365 = extract<39:32>(v4714)
  t366 = extract<31:24>(v4714)
  t367 = extract<23:16>(v4714)
  t368 = extract<15:8>(v4714)
  t369 = extract<63:56>(v5202)
  t370 = extract<55:48>(v5202)
  t371 = extract<47:40>(v5202)
  t372 = extract<39:32>(v5202)
  t373 = extract<31:24>(v5202)
  t374 = extract<23:16>(v5202)
  t375 = extract<15:8>(v5202)
  t376 = extract<63:56>(v5733)
  t377 = extract<55:48>(v5733)
  t378 = extract<47:40>(v5733)
  t379 = extract<39:32>(v5733)
  t380 = extract<31:24>(v5733)
  t381 = extract<23:16>(v5733)
  t382 = extract<15:8>(v5733)
  t383 = extract<63:56>(v5764)
  t384 = extract<55:48>(v5764)
  t385 = extract<47:40>(v5764)
  t386 = extract<39:32>(v5764)
  t387 = extract<31:24>(v5764)
  t388 = extract<23:16>(v5764)
  t389 = extract<15:8>(v5764)
  t390 = extract<63:56>(v5952)
  t391 = extract<55:48>(v5952)
  t392 = extract<47:40>(v5952)
  t393 = extract<39:32>(v5952)
  t394 = extract<31:24>(v5952)
  t395 = extract<23:16>(v5952)
  t396 = extract<15:8>(v5952)
  t397 = extract<63:56>(v5981)
  t398 = extract<55:48>(v5981)
  t399 = extract<47:40>(v5981)
  t400 = extract<39:32>(v5981)
  t401 = extract<31:24>(v5981)
  t402 = extract<23:16>(v5981)
  t403 = extract<15:8>(v5981)
  t404 = extract<63:56>(v6079)
  t405 = extract<55:48>(v6079)
  t406 = extract<47:40>(v6079)
  t407 = extract<39:32>(v6079)
  t408 = extract<31:24>(v6079)
  t409 = extract<23:16>(v6079)
  t410 = extract<15:8>(v6079)
  t411 = extract<63:56>(v6141)
  t412 = extract<55:48>(v6141)
  t413 = extract<47:40>(v6141)
  t414 = extract<39:32>(v6141)
  t415 = extract<31:24>(v6141)
  t416 = extract<23:16>(v6141)
  t417 = extract<15:8>(v6141)
  t418 = extract<31:0>(v6169)
  t419 = (((v6240 == 0) ? 0x1 : 0x0) & 0xa6)
  t420 = zext<?>(v6267)
  t421 = (0x1 & v6268)
  t422 = extract<63:56>(v6300)
  t423 = extract<55:48>(v6300)
  t424 = extract<47:40>(v6300)
  t425 = extract<39:32>(v6300)
  t426 = extract<31:24>(v6300)
  t427 = extract<23:16>(v6300)
  t428 = extract<15:8>(v6300)
  t429 = extract<63:56>(v6329)
  t430 = extract<55:48>(v6329)
  t431 = extract<47:40>(v6329)
  t432 = extract<39:32>(v6329)
  t433 = extract<31:24>(v6329)
  t434 = extract<23:16>(v6329)
  t435 = extract<15:8>(v6329)
  t436 = extract<63:56>(v6354)
  t437 = extract<55:48>(v6354)
  t438 = extract<47:40>(v6354)
  t439 = extract<39:32>(v6354)
  t440 = extract<31:24>(v6354)
  t441 = extract<23:16>(v6354)
  t442 = extract<15:8>(v6354)
  t443 = extract<63:56>(v6373)
  t444 = extract<55:48>(v6373)
  t445 = extract<47:40>(v6373)
  t446 = extract<39:32>(v6373)
  t447 = extract<31:24>(v6373)
  t448 = extract<23:16>(v6373)
  t449 = extract<15:8>(v6373)
  t450 = (0x9 | extract<31:0>(v6392))
  t451 = extract<31:0>((v5843 + v6392))
  t452 = (v6402 - v6394)
  t453 = extract<31:0>(v6392)
  t454 = (v6418 & 0x7ffffff)
  t455 = (v6402 & 0x7ffffff)
  t456 = (v6407 & 0x7ffffff)
  t457 = extract<31:0>(v6449)
  t458 = (v6456 & 0x7ffffff)
  t459 = (v6421 - v6429)
  t460 = (v6437 - v6429)
  t461 = (v6476 + extract<31:0>(v6502))
  t462 = (v6521 & 0x7ffffff)
  t463 = (v6521 - v6479)
  t464 = (v6540 - extract<31:0>(v6519))
  t465 = (0x7ffffff & v6549)
  t466 = extract<31:0>(v6582)
  t467 = (v6459 - v6532)
  t468 = extract<31:0>(v6502)
  t469 = (v6651 & 0x7ffffff)
  t470 = (extract<31:0>(v6674) & extract<31:0>(v6502))
  t471 = (v6676 | extract<31:0>(v6632))
  t472 = (v6558 - v6532)
  t473 = extract<63:56>(v6709)
  t474 = extract<55:48>(v6709)
  t475 = extract<47:40>(v6709)
  t476 = extract<39:32>(v6709)
  t477 = extract<31:24>(v6709)
  t478 = extract<23:16>(v6709)
  t479 = extract<15:8>(v6709)
  t480 = extract<63:56>(v6722)
  t481 = extract<55:48>(v6722)
  t482 = extract<47:40>(v6722)
  t483 = extract<39:32>(v6722)
  t484 = extract<31:24>(v6722)
  t485 = extract<23:16>(v6722)
  t486 = extract<15:8>(v6722)
  t487 = extract<63:56>(v6735)
  t488 = extract<55:48>(v6735)
  t489 = extract<47:40>(v6735)
  t490 = extract<39:32>(v6735)
  t491 = extract<31:24>(v6735)
  t492 = extract<23:16>(v6735)
  t493 = extract<15:8>(v6735)
  t494 = extract<63:56>(v6748)
  t495 = extract<55:48>(v6748)
  t496 = extract<47:40>(v6748)
  t497 = extract<39:32>(v6748)
  t498 = extract<31:24>(v6748)
  t499 = extract<23:16>(v6748)
  t500 = extract<15:8>(v6748)
  t501 = extract<63:56>(v6761)
  t502 = extract<55:48>(v6761)
  t503 = extract<47:40>(v6761)
  t504 = extract<39:32>(v6761)
  t505 = extract<31:24>(v6761)
  t506 = extract<23:16>(v6761)
  t507 = extract<15:8>(v6761)
  t508 = (v6479 + extract<31:0>(v6519))
  t509 = -(v6776)
  t510 = (v6785 & 0x7ffffff)
  t511 = (extract<31:0>(v6808) & extract<31:0>(v6519))
  t512 = (v6810 | extract<31:0>(v6774))
  t513 = (v6818 + v6609)
  t514 = (v6837 + v6684)
  t515 = (v6846 - v6826)
  t516 = extract<63:56>(v6951)
  t517 = extract<55:48>(v6951)
  t518 = extract<47:40>(v6951)
  t519 = extract<39:32>(v6951)
  t520 = extract<31:24>(v6951)
  t521 = extract<23:16>(v6951)
  t522 = extract<15:8>(v6951)
  t523 = extract<63:56>(v7115)
  t524 = extract<55:48>(v7115)
  t525 = extract<47:40>(v7115)
  t526 = extract<39:32>(v7115)
  t527 = extract<31:24>(v7115)
  t528 = extract<23:16>(v7115)
  t529 = extract<15:8>(v7115)
  t530 = extract<63:56>(v7157)
  t531 = extract<55:48>(v7157)
  t532 = extract<47:40>(v7157)
  t533 = extract<39:32>(v7157)
  t534 = extract<31:24>(v7157)
  t535 = extract<23:16>(v7157)
  t536 = extract<15:8>(v7157)
  t537 = extract<63:56>(v7341)
  t538 = extract<55:48>(v7341)
  t539 = extract<47:40>(v7341)
  t540 = extract<39:32>(v7341)
  t541 = extract<31:24>(v7341)
  t542 = extract<23:16>(v7341)
  t543 = extract<15:8>(v7341)
  t544 = extract<63:56>(v7482)
  t545 = extract<55:48>(v7482)
  t546 = extract<47:40>(v7482)
  t547 = extract<39:32>(v7482)
  t548 = extract<31:24>(v7482)
  t549 = extract<23:16>(v7482)
  t550 = extract<15:8>(v7482)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a01da: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411bd4bc: mov rbp, rsp
    rbp = v2770;

    // 0x1411bd4cb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1411bd4d3: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1411bd521: mov rdx, r13
    rdx = v2870;

    // 0x1411bd534: imul rax, rdi
    rax = v2884;

    // 0x1411bd545: mov rdi, rbx
    rdi = v2792;

    // 0x1411bd54f: mov rcx, rdi
    rcx = v2915;

    // 0x1411bd556: mov rsi, rdi
    rsi = v2915;

    // 0x1411bd56a: mov r9, rbx
    r9 = v2792;

    // 0x1411bd574: mov rcx, r9
    rcx = v2955;

    // 0x1411bd57b: mov r10, r9
    r10 = v2955;

    // 0x1411bd5ad: mov r8, rbx
    r8 = v2792;

    // 0x1411bd5b7: mov rcx, r8
    rcx = v3034;

    // 0x1411bd5be: mov r9, r8
    r9 = v3034;

    // 0x1411bd5e9: mov rdx, rbx
    rdx = v2792;

    // 0x1411bd5ec: mov r15, rbx
    r15 = v2792;

    // 0x1411bd5fa: mov rcx, rdx
    rcx = v3114;

    // 0x1411bd601: mov r10, rdx
    r10 = v3114;

    // 0x1411bd63d: mov r9, r15
    r9 = v3094;

    // 0x1411bd647: mov rcx, r9
    rcx = v3214;

    // 0x1411bd64e: mov r10, r9
    r10 = v3214;

    // 0x1411bd682: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1411bd686: add rcx, rsi
    rcx = v3297;

    // 0x1411bd69a: mov r15, r14
    r15 = v2796;

    // 0x1411bd6c5: mov rdi, r11
    rdi = v2794;

    // 0x1411bd700: mov r11, r9
    r11 = v3351;

    // 0x1411bd72c: mov rbx, r8
    rbx = v3469;

    // 0x1411bd733: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1411bd73c: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1411bd745: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1411bd74a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1411bd756: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1411bd762: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1411bd771: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1411bd779: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1411bd788: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1411bd794: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1411bd7a3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1411bd7bf: mov rax, r10
    rax = v3525;

    // 0x1411bd805: imul rdi, rbx
    rdi = v3640;

    // 0x1411bd823: mov rdi, rax
    rdi = v3724;

    // 0x1411bd82d: mov rcx, r8
    rcx = v3551;

    // 0x1411bd83e: mov rax, rcx
    rax = v3747;

    // 0x1411bd844: mov rsi, rax
    rsi = v3758;

    // 0x1411bd874: add rax, rsi
    rax = v3763;

    // 0x1411bd8a5: mov r8, rax
    r8 = v3808;

    // 0x1411bd8ac: mov rsi, rax
    rsi = v3808;

    // 0x1411bd8f5: mov r10, rax
    r10 = v3808;

    // 0x1411bd983: mov r10, rdx
    r10 = v4203;

    // 0x1411bd997: mov rdi, r9
    rdi = v3510;

    // 0x1411bd99a: xor rdi, rsi
    rdi = t1;

    // 0x1411bd99d: imul rdi, rsi
    rdi = t2;

    // 0x1411bd9a1: mov rcx, rdi
    rcx = v4259;

    // 0x1411bd9a4: shr rcx, 0x3c
    rcx = t3;

    // 0x1411bd9a8: mov rdx, rdi
    rdx = v4259;

    // 0x1411bd9ab: shr rdx, 0x20
    rdx = t4;

    // 0x1411bd9af: shr rdx, cl
    rdx = t5;

    // 0x1411bd9bf: xor rdx, rdi
    rdx = t6;

    // 0x1411bd9c2: imul rdx, rsi
    rdx = t7;

    // 0x1411bd9d0: mov rdi, r9
    rdi = v3510;

    // 0x1411bd9d3: xor rdi, rsi
    rdi = t8;

    // 0x1411bd9d6: imul rdi, rsi
    rdi = t9;

    // 0x1411bd9da: mov rcx, rdi
    rcx = v4320;

    // 0x1411bd9dd: shr rcx, 0x3c
    rcx = t10;

    // 0x1411bd9e1: mov rax, rdi
    rax = v4320;

    // 0x1411bd9e4: shr rax, 0x20
    rax = t11;

    // 0x1411bd9e8: shr rax, cl
    rax = t12;

    // 0x1411bd9eb: xor rax, rdi
    rax = t13;

    // 0x1411bd9ee: imul rax, rsi
    rax = t14;

    // 0x1411bd9f2: xor rdx, rax
    rdx = t15;

    // 0x1411bd9ff: mov r8, r9
    r8 = v3510;

    // 0x1411bda02: xor r8, rdi
    r8 = t16;

    // 0x1411bda05: imul r8, rdi
    r8 = t17;

    // 0x1411bda09: mov rcx, r8
    rcx = v4378;

    // 0x1411bda0c: shr rcx, 0x3c
    rcx = t18;

    // 0x1411bda10: mov rsi, r8
    rsi = v4378;

    // 0x1411bda13: shr rsi, 0x20
    rsi = t19;

    // 0x1411bda17: shr rsi, cl
    rsi = t20;

    // 0x1411bda24: xor rcx, rdx
    rcx = t21;

    // 0x1411bda27: mov rbx, rcx
    rbx = v4409;

    // 0x1411bda31: xor rsi, r8
    rsi = t22;

    // 0x1411bda34: imul rsi, rdi
    rsi = t23;

    // 0x1411bda38: xor rsi, rax
    rsi = t24;

    // 0x1411bda45: mov rdi, r9
    rdi = v3510;

    // 0x1411bda48: xor rdi, rdx
    rdi = t25;

    // 0x1411bda4b: imul rdi, rdx
    rdi = t26;

    // 0x1411bda4f: mov rcx, rdi
    rcx = v4458;

    // 0x1411bda52: shr rcx, 0x3c
    rcx = t27;

    // 0x1411bda56: mov r8, rdi
    r8 = v4458;

    // 0x1411bda59: shr r8, 0x20
    r8 = t28;

    // 0x1411bda5d: shr r8, cl
    r8 = t29;

    // 0x1411bda6a: xor rcx, rsi
    rcx = t30;

    // 0x1411bda6d: mov rsi, rcx
    rsi = v4489;

    // 0x1411bda77: xor r8, rdi
    r8 = t31;

    // 0x1411bda7a: imul r8, rdx
    r8 = t32;

    // 0x1411bda7e: xor r8, rax
    r8 = t33;

    // 0x1411bda8b: xor rcx, r8
    rcx = t34;

    // 0x1411bda8e: mov r8, rcx
    r8 = v4529;

    // 0x1411bda9d: add r11, r10
    r11 = v4235;

    // 0x1411bdaa7: mov r11, qword ptr [rbp - 0x20]
    r11 = v2838;

    // 0x1411bdabb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3282;

    // 0x1411bdabf: sub rdx, rdi
    rdx = v4583;

    // 0x1411bdacc: imul rdx, rcx
    rdx = v4587;

    // 0x1411bdad0: mov rcx, rsi
    rcx = v4496;

    // 0x1411bdad3: or rcx, rbx
    rcx = t35;

    // 0x1411bdad8: or rcx, r8
    rcx = t36;

    // 0x1411bdadb: sete sil
    rsi = t37;

    // 0x1411bdadf: mov r8, rsi
    r8 = v4635;

    // 0x1411bdaec: xor r9, rsi
    r9 = t38;

    // 0x1411bdaef: imul r9, rsi
    r9 = t39;

    // 0x1411bdaf3: mov rcx, r9
    rcx = v4648;

    // 0x1411bdaf6: shr rcx, 0x3c
    rcx = t40;

    // 0x1411bdafa: mov r10, r9
    r10 = v4648;

    // 0x1411bdafd: shr r10, 0x20
    r10 = t41;

    // 0x1411bdb01: shr r10, cl
    r10 = t42;

    // 0x1411bdb04: and r8d, r11d
    r8 = t43;

    // 0x1411bdb0b: xor r10, r9
    r10 = t44;

    // 0x1411bdb0e: imul r10, rsi
    r10 = t45;

    // 0x1411bdb12: xor r10, rax
    r10 = t46;

    // 0x1411bdb15: sub r10, rdi
    r10 = v4707;

    // 0x1411bdb1f: mov r11, rdi
    r11 = v4585;

    // 0x1411bdb22: mov rax, r10
    rax = v4714;

    // 0x1411bdb25: sub rax, rdx
    rax = t47;

    // 0x1411bdb32: add r9, rax
    r9 = t48;

    // 0x1411bdb35: imul r9, r8
    r9 = t49;

    // 0x1411bdb39: add r9, rdx
    r9 = t50;

    // 0x1411bdb46: mov r13, qword ptr [rbp - 0x28]
    r13 = v2792;

    // 0x1411bdb4a: mov rdi, r13
    rdi = v4769;

    // 0x1411bdb54: mov rcx, rdi
    rcx = v4780;

    // 0x1411bdb5b: mov rsi, rdi
    rsi = v4780;

    // 0x1411bdb6f: mov r10, r13
    r10 = v4769;

    // 0x1411bdb79: mov rcx, r10
    rcx = v4820;

    // 0x1411bdb80: mov rax, r10
    rax = v4820;

    // 0x1411bdbb2: mov rdi, r13
    rdi = v4769;

    // 0x1411bdbbc: mov rcx, rdi
    rcx = v4898;

    // 0x1411bdbc3: mov r8, rdi
    r8 = v4898;

    // 0x1411bdbee: mov r8, r13
    r8 = v4769;

    // 0x1411bdbf1: mov r14, r13
    r14 = v4769;

    // 0x1411bdbfb: mov rcx, r8
    rcx = v4967;

    // 0x1411bdc02: mov r10, r8
    r10 = v4967;

    // 0x1411bdc34: mov r8, qword ptr [rbp - 0x18]
    r8 = v3469;

    // 0x1411bdc3e: lea rdi, [r11 + r9]
    rdi = v4759;

    // 0x1411bdc4c: sub r10, rdi
    r10 = t51;

    // 0x1411bdc59: imul r10, rdx
    r10 = v5065;

    // 0x1411bdc6f: mov rbx, rcx
    rbx = v5105;

    // 0x1411bdc80: mov rsi, r14
    rsi = v4958;

    // 0x1411bdc8a: mov rcx, rsi
    rcx = v5136;

    // 0x1411bdc91: mov r14, rsi
    r14 = v5136;

    // 0x1411bdca5: sub r14, r11
    r14 = v5176;

    // 0x1411bdcaf: lea rax, [r9 + r10]
    rax = t52;

    // 0x1411bdcb7: mov rcx, r14
    rcx = v5183;

    // 0x1411bdcba: sub rcx, rax
    rcx = t53;

    // 0x1411bdcc7: add rdx, rcx
    rdx = t54;

    // 0x1411bdcce: add r10, rdx
    r10 = v5086;

    // 0x1411bdcd1: add rdi, r10
    rdi = t55;

    // 0x1411bdcde: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3678;

    // 0x1411bdce5: mov r14, r15
    r14 = v5257;

    // 0x1411bdcef: mov rcx, r14
    rcx = v5268;

    // 0x1411bdcf6: mov r11, r14
    r11 = v5268;

    // 0x1411bdd0a: sub rsi, rdi
    rsi = t56;

    // 0x1411bdd1e: mov r14, r15
    r14 = v5257;

    // 0x1411bdd28: mov rcx, r14
    rcx = v5329;

    // 0x1411bdd2f: mov rdi, r14
    rdi = v5329;

    // 0x1411bdd4d: mov r14, r15
    r14 = v5257;

    // 0x1411bdd57: mov rcx, r14
    rcx = v5387;

    // 0x1411bdd5e: mov r12, r14
    r12 = v5387;

    // 0x1411bdd8c: mov r8, qword ptr [rbp - 0x98]
    r8 = v3320;

    // 0x1411bdd96: mov rax, qword ptr [rbp - 0x10]
    rax = v3351;

    // 0x1411bddba: mov r14, r15
    r14 = v5257;

    // 0x1411bddc4: mov rcx, r14
    rcx = v5502;

    // 0x1411bddcb: mov r12, r14
    r12 = v5502;

    // 0x1411bde0c: mov rcx, r15
    rcx = v5593;

    // 0x1411bde13: mov rax, r15
    rax = v5593;

    // 0x1411bde27: sub rax, qword ptr [rbp - 0x78]
    rax = v5633;

    // 0x1411bde2f: mov rcx, rax
    rcx = v5640;

    // 0x1411bde32: sub rcx, qword ptr [rbp - 0x30]
    rcx = t57;

    // 0x1411bde36: sub rcx, rdx
    rcx = v5661;

    // 0x1411bde39: add r9, qword ptr [rbp - 0xc0]
    r9 = t58;

    // 0x1411bde40: add r9, r10
    r9 = t59;

    // 0x1411bde43: sub rcx, rsi
    rcx = v5669;

    // 0x1411bde46: add r9, rsi
    r9 = v5685;

    // 0x1411bde53: add rax, r9
    rax = t60;

    // 0x1411bde60: add rcx, rdx
    rcx = t61;

    // 0x1411bde67: add rax, rcx
    rax = v5711;

    // 0x1411bde7b: mov rax, qword ptr [rbp - 0x38]
    rax = v3484;

    // 0x1411bde7f: mov rcx, rax
    rcx = v5754;

    // 0x1411bde82: imul rcx, rdx
    rcx = t62;

    // 0x1411bde86: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4678;

    // 0x1411bde8a: or rdi, qword ptr [rbp - 0xb8]
    rdi = t63;

    // 0x1411bde91: mov rsi, rdi
    rsi = v5764;

    // 0x1411bde94: mov r11, rdi
    r11 = v5764;

    // 0x1411bde9b: imul rsi, rax
    rsi = t64;

    // 0x1411bde9f: mov r9, rax
    r9 = v5754;

    // 0x1411bdeb0: imul rax, rsi
    rax = t65;

    // 0x1411bdeb4: add rax, rcx
    rax = t66;

    // 0x1411bdeb7: imul r9, rdi
    r9 = t67;

    // 0x1411bdebf: imul rdi, rsi
    rdi = t68;

    // 0x1411bdec3: add rdi, r9
    rdi = t69;

    // 0x1411bdecf: mov r10, qword ptr [rbp - 0x80]
    r10 = v3665;

    // 0x1411bded3: mov rsi, r10
    rsi = v5843;

    // 0x1411bded6: shr rsi, cl
    rsi = v5845;

    // 0x1411bded9: lea rcx, [rdi + rsi]
    rcx = t70;

    // 0x1411bdee1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x1411bdee5: add rdx, rdi
    rdx = t71;

    // 0x1411bdee8: add rsi, rdi
    rsi = t72;

    // 0x1411bdeeb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5105;

    // 0x1411bdeef: or rdi, qword ptr [rbp - 0xa8]
    rdi = v5073;

    // 0x1411bdef6: imul rdx, rdi
    rdx = v5862;

    // 0x1411bdefe: sub rcx, rdx
    rcx = t73;

    // 0x1411bdf01: sub rsi, rdx
    rsi = t74;

    // 0x1411bdf04: add rdx, rax
    rdx = t75;

    // 0x1411bdf07: mov r8, qword ptr [rbp - 0x90]
    r8 = v5465;

    // 0x1411bdf12: sub rsi, rcx
    rsi = v5910;

    // 0x1411bdf15: add rdx, rcx
    rdx = v5918;

    // 0x1411bdf1c: add rdx, rsi
    rdx = v5940;

    // 0x1411bdf2d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3497;

    // 0x1411bdf31: mov rcx, r9
    rcx = v5973;

    // 0x1411bdf34: imul rcx, rax
    rcx = t76;

    // 0x1411bdf38: or r11, rdi
    r11 = t77;

    // 0x1411bdf3b: mov rdx, r11
    rdx = v5981;

    // 0x1411bdf45: imul rdx, r9
    rdx = t78;

    // 0x1411bdf57: imul rdi, rdx
    rdi = t79;

    // 0x1411bdf5b: add rdi, rcx
    rdi = t80;

    // 0x1411bdf5e: imul r9, rsi
    r9 = t81;

    // 0x1411bdf66: imul rcx, rdx
    rcx = t82;

    // 0x1411bdf6a: add rcx, r9
    rcx = t83;

    // 0x1411bdf6d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3566;

    // 0x1411bdf71: lea rsi, [rcx + rdx]
    rsi = t84;

    // 0x1411bdf75: imul rdx, rax
    rdx = t85;

    // 0x1411bdf79: add rdx, rcx
    rdx = t86;

    // 0x1411bdf80: sub rdx, rsi
    rdx = v6047;

    // 0x1411bdf83: add rsi, rdi
    rsi = v6013;

    // 0x1411bdf8a: add rsi, rdx
    rsi = v6067;

    // 0x1411bdf91: mov rcx, r14
    rcx = v5577;

    // 0x1411bdf9b: or rcx, r8
    rcx = v5926;

    // 0x1411bdfac: mov rax, qword ptr [rbp - 0x50]
    rax = v3512;

    // 0x1411bdfb0: imul rdx, rax
    rdx = t87;

    // 0x1411bdfb8: add rdx, rax
    rdx = v6131;

    // 0x1411bdfbf: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4529;

    // 0x1411bdfc6: or rsi, qword ptr [rbp - 0xf0]
    rsi = t88;

    // 0x1411bdfcd: mov dl, byte ptr [rbp - 0x70]
    rdx = t89;

    // 0x1411bdfd0: mov eax, edx
    rax = t90;

    // 0x1411bdfd2: or al, r13b
    rax = t91;

    // 0x1411bdff2: or rsi, qword ptr [rbp - 0xf8]
    rsi = t92;

    // 0x1411bdff9: setne cl
    rcx = t93;

    // 0x1411bdffc: or cl, dl
    rcx = t93;

    // 0x1411bdffe: and cl, al
    rcx = t94;

    // 0x1411be000: mov dl, byte ptr [rbp - 1]
    rdx = t95;

    // 0x1411be003: or dl, bl
    rdx = t95;

    // 0x1411be005: movzx eax, cl
    rax = t96;

    // 0x1411be00b: and ecx, eax
    rcx = t97;

    // 0x1411be00d: or ecx, r14d
    rcx = t97;

    // 0x1411be01a: mov rax, qword ptr [rbp - 0x60]
    rax = v3525;

    // 0x1411be022: imul rdx, rcx
    rdx = t98;

    // 0x1411be026: add rdx, rax
    rdx = t99;

    // 0x1411be037: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3538;

    // 0x1411be03e: mov rax, rcx
    rax = v6321;

    // 0x1411be041: imul rax, r9
    rax = t100;

    // 0x1411be045: imul r11, rcx
    r11 = t101;

    // 0x1411be04d: mov rsi, rcx
    rsi = v6321;

    // 0x1411be05e: imul rdx, r11
    rdx = t102;

    // 0x1411be062: add rdx, rax
    rdx = t103;

    // 0x1411be069: imul rsi, rcx
    rsi = t104;

    // 0x1411be074: mov r13, r10
    r13 = v5843;

    // 0x1411be07a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3579;

    // 0x1411be081: or eax, ecx
    rax = t105;

    // 0x1411be083: lea r11d, [r10 + rcx]
    r11 = t106;

    // 0x1411be087: mov edi, r11d
    rdi = t106;

    // 0x1411be08a: sub r11d, eax
    r11 = t107;

    // 0x1411be092: mov ebx, ecx
    rbx = t108;

    // 0x1411be094: and ebx, esi
    rbx = t109;

    // 0x1411be096: and edi, esi
    rdi = t110;

    // 0x1411be098: and r11d, esi
    r11 = t111;

    // 0x1411be09b: mov rax, rcx
    rax = v6392;

    // 0x1411be09e: mov rdx, rcx
    rdx = v6392;

    // 0x1411be0a1: shr rax, 0x1b
    rax = t112;

    // 0x1411be0a5: mov r15d, eax
    r15 = t113;

    // 0x1411be0a8: and r15d, esi
    r15 = t114;

    // 0x1411be0ab: mov rcx, r10
    rcx = v5843;

    // 0x1411be0b2: lea r10d, [rcx + rax]
    r10 = t115;

    // 0x1411be0b6: or eax, ecx
    rax = t116;

    // 0x1411be0bd: seta r8b
    r8 = t117;

    // 0x1411be0c6: seta bl
    rbx = t118;

    // 0x1411be0c9: add r10d, r8d
    r10 = t119;

    // 0x1411be0cc: mov edi, r10d
    rdi = t119;

    // 0x1411be0cf: and edi, esi
    rdi = t120;

    // 0x1411be0d1: sub r10d, eax
    r10 = t121;

    // 0x1411be0d4: sub r10d, ebx
    r10 = t122;

    // 0x1411be0d7: and esi, r10d
    rsi = t123;

    // 0x1411be0da: shl r10, 0x1b
    r10 = t124;

    // 0x1411be0de: or r11, r10
    r11 = t125;

    // 0x1411be0e1: mov r10, rdx
    r10 = v6447;

    // 0x1411be0e4: shr r10, 0x36
    r10 = t126;

    // 0x1411be0f3: or r14d, r10d
    r14 = t127;

    // 0x1411be0fb: seta dl
    rdx = t128;

    // 0x1411be0fe: mov r15, qword ptr [rbp - 0x130]
    r15 = v3695;

    // 0x1411be105: mov r13, qword ptr [rbp - 0x128]
    r13 = v3777;

    // 0x1411be10c: mov r12, qword ptr [rbp - 0x100]
    r12 = v4553;

    // 0x1411be118: add ecx, r8d
    rcx = t129;

    // 0x1411be124: sete r15b
    r15 = t130;

    // 0x1411be128: and r15d, r8d
    r15 = t131;

    // 0x1411be12b: or r15d, edx
    r15 = t132;

    // 0x1411be132: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x1411be139: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5733;

    // 0x1411be144: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5952;

    // 0x1411be14d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6079;

    // 0x1411be156: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6141;

    // 0x1411be162: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6300;

    // 0x1411be16e: seta cl
    rcx = t133;

    // 0x1411be171: add eax, ebx
    rax = t134;

    // 0x1411be173: neg eax
    rax = t135;

    // 0x1411be17c: sete dl
    rdx = t136;

    // 0x1411be17f: and edx, ebx
    rdx = t137;

    // 0x1411be181: or edx, ecx
    rdx = t138;

    // 0x1411be183: add edx, r14d
    rdx = t139;

    // 0x1411be186: mov rax, qword ptr [rbp - 0x80]
    rax = v6589;

    // 0x1411be18a: add eax, r10d
    rax = t140;

    // 0x1411be18d: add eax, r15d
    rax = t141;

    // 0x1411be190: sub eax, edx
    rax = t142;

    // 0x1411be19c: and rdx, r11
    rdx = t143;

    // 0x1411be19f: shl rax, 0x36
    rax = t144;

    // 0x1411be1a3: or rdx, rax
    rdx = t145;

    // 0x1411be1aa: imul rax, qword ptr [rbp - 0x60]
    rax = t146;

    // 0x1411be1af: add rax, qword ptr [rbp - 0x88]
    rax = t147;

    // 0x1411be1b6: imul r9, rdx
    r9 = t148;

    // 0x1411be1ba: add r9, rax
    r9 = t149;

    // 0x1411be1bd: add rax, rdx
    rax = t150;

    // 0x1411be1c0: mov r14, qword ptr [rbp - 0x90]
    r14 = v5465;

    // 0x1411be1cb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6354;

    // 0x1411be1cf: add rcx, rax
    rcx = v6927;

    // 0x1411be1d2: sub r9, rax
    r9 = v6905;

    // 0x1411be1d5: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5577;

    // 0x1411be1e0: add r9, rcx
    r9 = v6929;

    // 0x1411be1eb: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3551;

    // 0x1411be1f2: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4203;

    // 0x1411be1f9: sub rsi, rcx
    rsi = v6972;

    // 0x1411be1fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v5880;

    // 0x1411be200: imul rsi, r15
    rsi = v6974;

    // 0x1411be212: add rcx, rsi
    rcx = v6984;

    // 0x1411be21d: add rax, rcx
    rax = v6994;

    // 0x1411be232: mov r11, qword ptr [rbp - 0x98]
    r11 = v3320;

    // 0x1411be249: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5981;

    // 0x1411be250: or r8, r14
    r8 = v7054;

    // 0x1411be253: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3553;

    // 0x1411be25a: lea rsi, [rcx + rdi]
    rsi = t151;

    // 0x1411be25e: imul r8, rsi
    r8 = t152;

    // 0x1411be26c: imul rsi, rdi
    rsi = t153;

    // 0x1411be270: add rsi, rcx
    rsi = t154;

    // 0x1411be273: sub rsi, r8
    rsi = t155;

    // 0x1411be276: add r8, rax
    r8 = t156;

    // 0x1411be283: add rax, r8
    rax = t157;

    // 0x1411be28a: add rax, rsi
    rax = v7103;

    // 0x1411be295: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6217;

    // 0x1411be299: or rcx, rbx
    rcx = v7134;

    // 0x1411be29c: mov rax, qword ptr [rbp - 0xb0]
    rax = v3579;

    // 0x1411be2a3: sub rax, rdx
    rax = t158;

    // 0x1411be2a6: imul rax, rcx
    rax = v7145;

    // 0x1411be2aa: add rax, rdx
    rax = t159;

    // 0x1411be2bf: mov r9, qword ptr [rbp - 0x148]
    r9 = v3592;

    // 0x1411be2c6: mov rcx, r9
    rcx = v7178;

    // 0x1411be2c9: imul rcx, rax
    rcx = t160;

    // 0x1411be2d7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5764;

    // 0x1411be2db: imul rdx, rsi
    rdx = t161;

    // 0x1411be2f0: imul r10, rsi
    r10 = t162;

    // 0x1411be2f4: imul rsi, r9
    rsi = t163;

    // 0x1411be306: imul r8, rsi
    r8 = t164;

    // 0x1411be30a: add r8, rcx
    r8 = t165;

    // 0x1411be31a: imul r9, rdi
    r9 = t166;

    // 0x1411be322: imul rdi, rsi
    rdi = t167;

    // 0x1411be326: add rdi, r9
    rdi = t168;

    // 0x1411be336: add rsi, rdi
    rsi = t169;

    // 0x1411be339: imul rsi, r15
    rsi = v7265;

    // 0x1411be33d: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3678;

    // 0x1411be344: lea rcx, [rdi + r9]
    rcx = t170;

    // 0x1411be34c: add r9, rdi
    r9 = t171;

    // 0x1411be34f: sub rcx, rsi
    rcx = t172;

    // 0x1411be352: sub r9, rsi
    r9 = t173;

    // 0x1411be355: add rsi, r8
    rsi = t174;

    // 0x1411be35c: sub r9, rcx
    r9 = v7301;

    // 0x1411be35f: add rsi, rcx
    rsi = v7309;

    // 0x1411be366: add rsi, r9
    rsi = v7329;

    // 0x1411be37b: sub rax, qword ptr [rbp - 0x78]
    rax = v7360;

    // 0x1411be37f: imul rax, qword ptr [rbp - 0xb8]
    rax = v7362;

    // 0x1411be387: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4714;

    // 0x1411be38e: sub rsi, rax
    rsi = t175;

    // 0x1411be39b: add rcx, rsi
    rcx = t176;

    // 0x1411be39e: imul rcx, qword ptr [rbp - 0x20]
    rcx = t177;

    // 0x1411be3a3: add rcx, rax
    rcx = t178;

    // 0x1411be3a6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5183;

    // 0x1411be3ad: sub rsi, rcx
    rsi = t179;

    // 0x1411be3ba: add rax, rsi
    rax = t180;

    // 0x1411be3bd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5105;

    // 0x1411be3c5: add rax, rcx
    rax = v7398;

    // 0x1411be3c8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5640;

    // 0x1411be3cc: sub rdi, rax
    rdi = t181;

    // 0x1411be3d9: add rdi, rcx
    rdi = t182;

    // 0x1411be3dc: add rax, qword ptr [rbp - 0xc0]
    rax = t183;

    // 0x1411be3ed: add rcx, rax
    rcx = t184;

    // 0x1411be3f4: add rcx, rdi
    rcx = v7470;

    // 0x1411be409: mov rdi, r10
    rdi = v7204;

    // 0x1411be40c: add rax, r10
    rax = t185;

    // 0x1411be40f: imul rax, qword ptr [rbp - 0xa8]
    rax = v7505;

    // 0x1411be417: sub rdi, rax
    rdi = t186;

    // 0x1411be424: add rcx, rdi
    rcx = t187;

    // 0x1411be42b: sub rdi, rcx
    rdi = v7517;

    // 0x1411be438: add rsi, rdi
    rsi = t188;

    // 0x1411be43f: sub rdi, rsi
    rdi = v7539;

    // 0x1411be446: add rdx, qword ptr [rbp - 0xc8]
    rdx = t189;

    // 0x1411be44d: add rdx, rax
    rdx = t190;

    // 0x1411be450: add rdx, rcx
    rdx = v7581;

    // 0x1411be453: add rdx, rsi
    rdx = v7589;

    // 0x1411be456: add rdx, rdi
    rdx = v7597;

    // 0x1411be463: add rax, rdx
    rax = t191;

    // 0x1411be466: add rax, r13
    rax = t192;

    // 0x1411be470: pop rbp
    rbp = v2057;

    // 0x14039f9e4: mov rsp, r12
    rsp = v6707;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6722;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6735;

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
    rsi = v6748;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6951;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7014;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7115;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7157;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039f9f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x1403e1edd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a01eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a01fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411bd4bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411bd4f2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4119381e6824cebf;

    // 0x1411bd505: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4119381e6824cec0;

    // 0x1411bd50c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x1411bd513: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x1411bd5ef: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1411bd66c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7a43595eead52a06;

    // 0x1411bd67e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3282;

    // 0x1411bd689: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x4b;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0x48;
    *(uint8_t*)0x7fff001fed74 = 0x79;
    *(uint8_t*)0x7fff001fed73 = 0x8;
    *(uint8_t*)0x7fff001fed72 = 0x50;
    *(uint8_t*)0x7fff001fed71 = 0x91;
    *(uint64_t*)0x7fff001fed70 = v3299;

    // 0x1411bd69d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf4096a1ec595dd17;

    // 0x1411bd6b1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf4096a1ec595dd18;

    // 0x1411bd703: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3351;

    // 0x1411bd711: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x5a0ed2d5ceafc85;

    // 0x1411bd725: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x5a0ed2d5ceafc86;

    // 0x1411bd72f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3469;

    // 0x1411bd738: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t277;
    *(uint8_t*)0x7fff001fedfe = t278;
    *(uint8_t*)0x7fff001fedfd = t279;
    *(uint8_t*)0x7fff001fedfc = t280;
    *(uint8_t*)0x7fff001fedfb = t281;
    *(uint8_t*)0x7fff001fedfa = t282;
    *(uint8_t*)0x7fff001fedf9 = t283;
    *(uint64_t*)0x7fff001fedf8 = v3484;

    // 0x1411bd741: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t284;
    *(uint8_t*)0x7fff001fedf6 = t285;
    *(uint8_t*)0x7fff001fedf5 = t286;
    *(uint8_t*)0x7fff001fedf4 = t287;
    *(uint8_t*)0x7fff001fedf3 = t288;
    *(uint8_t*)0x7fff001fedf2 = t289;
    *(uint8_t*)0x7fff001fedf1 = t290;
    *(uint64_t*)0x7fff001fedf0 = v3497;

    // 0x1411bd752: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t291;
    *(uint8_t*)0x7fff001fede6 = t292;
    *(uint8_t*)0x7fff001fede5 = t293;
    *(uint8_t*)0x7fff001fede4 = t294;
    *(uint8_t*)0x7fff001fede3 = t295;
    *(uint8_t*)0x7fff001fede2 = t296;
    *(uint8_t*)0x7fff001fede1 = t297;
    *(uint64_t*)0x7fff001fede0 = v3512;

    // 0x1411bd75e: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3525;

    // 0x1411bd76a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t298;
    *(uint8_t*)0x7fff001fedae = t299;
    *(uint8_t*)0x7fff001fedad = t300;
    *(uint8_t*)0x7fff001fedac = t301;
    *(uint8_t*)0x7fff001fedab = t302;
    *(uint8_t*)0x7fff001fedaa = t303;
    *(uint8_t*)0x7fff001feda9 = t304;
    *(uint64_t*)0x7fff001feda8 = v3538;

    // 0x1411bd781: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t305;
    *(uint8_t*)0x7fff001fecf6 = t306;
    *(uint8_t*)0x7fff001fecf5 = t307;
    *(uint8_t*)0x7fff001fecf4 = t308;
    *(uint8_t*)0x7fff001fecf3 = t309;
    *(uint8_t*)0x7fff001fecf2 = t310;
    *(uint8_t*)0x7fff001fecf1 = t311;
    *(uint64_t*)0x7fff001fecf0 = v3553;

    // 0x1411bd790: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t312;
    *(uint8_t*)0x7fff001fedee = t313;
    *(uint8_t*)0x7fff001feded = t314;
    *(uint8_t*)0x7fff001fedec = t315;
    *(uint8_t*)0x7fff001fedeb = t316;
    *(uint8_t*)0x7fff001fedea = t317;
    *(uint8_t*)0x7fff001fede9 = t318;
    *(uint64_t*)0x7fff001fede8 = v3566;

    // 0x1411bd79c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t319;
    *(uint8_t*)0x7fff001fed86 = t320;
    *(uint8_t*)0x7fff001fed85 = t321;
    *(uint8_t*)0x7fff001fed84 = t322;
    *(uint8_t*)0x7fff001fed83 = t323;
    *(uint8_t*)0x7fff001fed82 = t324;
    *(uint8_t*)0x7fff001fed81 = t325;
    *(uint64_t*)0x7fff001fed80 = v3579;

    // 0x1411bd7ab: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t326;
    *(uint8_t*)0x7fff001fecee = t327;
    *(uint8_t*)0x7fff001feced = t328;
    *(uint8_t*)0x7fff001fecec = t329;
    *(uint8_t*)0x7fff001feceb = t330;
    *(uint8_t*)0x7fff001fecea = t331;
    *(uint8_t*)0x7fff001fece9 = t332;
    *(uint64_t*)0x7fff001fece8 = v3592;

    // 0x1411bd7bc: mov byte ptr [rdi + rax], dl
    *(uint8_t*)0x7fff001fece0 = 0x9;

    // 0x1411bd7f6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3665;

    // 0x1411bd7fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3678;

    // 0x1411bd80c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v3695;

    // 0x1411bd826: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3551;

    // 0x1411bd853: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3777;

    // 0x1411bd8bb: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bd8c3: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bd8cd: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1411bd90e: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bd91f: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bd92b: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bd938: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bd986: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x45;
    *(uint8_t*)0x7fff001fed26 = 0x8b;
    *(uint8_t*)0x7fff001fed25 = 0x65;
    *(uint8_t*)0x7fff001fed24 = 0xc3;
    *(uint8_t*)0x7fff001fed23 = 0x4;
    *(uint8_t*)0x7fff001fed22 = 0x6e;
    *(uint8_t*)0x7fff001fed21 = 0xdf;
    *(uint64_t*)0x7fff001fed20 = v4203;

    // 0x1411bda2a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t333;
    *(uint8_t*)0x7fff001fed46 = t334;
    *(uint8_t*)0x7fff001fed45 = t335;
    *(uint8_t*)0x7fff001fed44 = t336;
    *(uint8_t*)0x7fff001fed43 = t337;
    *(uint8_t*)0x7fff001fed42 = t338;
    *(uint8_t*)0x7fff001fed41 = t339;
    *(uint64_t*)0x7fff001fed40 = v4409;

    // 0x1411bda70: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t340;
    *(uint8_t*)0x7fff001fed3e = t341;
    *(uint8_t*)0x7fff001fed3d = t342;
    *(uint8_t*)0x7fff001fed3c = t343;
    *(uint8_t*)0x7fff001fed3b = t344;
    *(uint8_t*)0x7fff001fed3a = t345;
    *(uint8_t*)0x7fff001fed39 = t346;
    *(uint64_t*)0x7fff001fed38 = v4489;

    // 0x1411bda91: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t347;
    *(uint8_t*)0x7fff001fed4e = t348;
    *(uint8_t*)0x7fff001fed4d = t349;
    *(uint8_t*)0x7fff001fed4c = t350;
    *(uint8_t*)0x7fff001fed4b = t351;
    *(uint8_t*)0x7fff001fed4a = t352;
    *(uint8_t*)0x7fff001fed49 = t353;
    *(uint64_t*)0x7fff001fed48 = v4529;

    // 0x1411bdaa0: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x45;
    *(uint8_t*)0x7fff001fed36 = 0x8b;
    *(uint8_t*)0x7fff001fed35 = 0x65;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0x4;
    *(uint8_t*)0x7fff001fed32 = 0x6e;
    *(uint8_t*)0x7fff001fed31 = 0xdf;
    *(uint64_t*)0x7fff001fed30 = v4553;

    // 0x1411bdac5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4595;

    // 0x1411bdb04: and r8d, r11d
    *(bytes<0>*)<sym> = t354;

    // 0x1411bdb07: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v4678;

    // 0x1411bdb18: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t362;
    *(uint8_t*)0x7fff001fed16 = t363;
    *(uint8_t*)0x7fff001fed15 = t364;
    *(uint8_t*)0x7fff001fed14 = t365;
    *(uint8_t*)0x7fff001fed13 = t366;
    *(uint8_t*)0x7fff001fed12 = t367;
    *(uint8_t*)0x7fff001fed11 = t368;
    *(uint64_t*)0x7fff001fed10 = v4714;

    // 0x1411bdc26: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0x7f;
    *(uint8_t*)0x7fff001fed9d = 0xcd;
    *(uint8_t*)0x7fff001fed9c = 0x62;
    *(uint8_t*)0x7fff001fed9b = 0x7e;
    *(uint8_t*)0x7fff001fed9a = 0xc6;
    *(uint8_t*)0x7fff001fed99 = 0xb4;
    *(uint64_t*)0x7fff001fed98 = v3320;

    // 0x1411bdc52: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5073;

    // 0x1411bdc68: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1411bdc72: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5105;

    // 0x1411bdca8: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x5d;
    *(uint8_t*)0x7fff001fed2e = 0x1f;
    *(uint8_t*)0x7fff001fed2d = 0x3e;
    *(uint8_t*)0x7fff001fed2c = 0xa6;
    *(uint8_t*)0x7fff001fed2b = 0x7;
    *(uint8_t*)0x7fff001fed2a = 0xf6;
    *(uint8_t*)0x7fff001fed29 = 0xd1;
    *(uint64_t*)0x7fff001fed28 = v5183;

    // 0x1411bdcb3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t369;
    *(uint8_t*)0x7fff001fee06 = t370;
    *(uint8_t*)0x7fff001fee05 = t371;
    *(uint8_t*)0x7fff001fee04 = t372;
    *(uint8_t*)0x7fff001fee03 = t373;
    *(uint8_t*)0x7fff001fee02 = t374;
    *(uint8_t*)0x7fff001fee01 = t375;
    *(uint64_t*)0x7fff001fee00 = v5202;

    // 0x1411bdd9f: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5465;

    // 0x1411bddee: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbdcd5c8f9974e98e;

    // 0x1411bde2b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x1c;
    *(uint8_t*)0x7fff001fee26 = 0xab;
    *(uint8_t*)0x7fff001fee25 = 0xe7;
    *(uint8_t*)0x7fff001fee24 = 0xdd;
    *(uint8_t*)0x7fff001fee23 = 0xf4;
    *(uint8_t*)0x7fff001fee22 = 0x53;
    *(uint8_t*)0x7fff001fee21 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v5640;

    // 0x1411bde6a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t376;
    *(uint8_t*)0x7fff001fed56 = t377;
    *(uint8_t*)0x7fff001fed55 = t378;
    *(uint8_t*)0x7fff001fed54 = t379;
    *(uint8_t*)0x7fff001fed53 = t380;
    *(uint8_t*)0x7fff001fed52 = t381;
    *(uint8_t*)0x7fff001fed51 = t382;
    *(uint64_t*)0x7fff001fed50 = v5733;

    // 0x1411bde97: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t383;
    *(uint8_t*)0x7fff001fee06 = t384;
    *(uint8_t*)0x7fff001fee05 = t385;
    *(uint8_t*)0x7fff001fee04 = t386;
    *(uint8_t*)0x7fff001fee03 = t387;
    *(uint8_t*)0x7fff001fee02 = t388;
    *(uint8_t*)0x7fff001fee01 = t389;
    *(uint64_t*)0x7fff001fee00 = v5764;

    // 0x1411bdefa: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5880;

    // 0x1411bdf1f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v5952;

    // 0x1411bdf3e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t397;
    *(uint8_t*)0x7fff001fed5e = t398;
    *(uint8_t*)0x7fff001fed5d = t399;
    *(uint8_t*)0x7fff001fed5c = t400;
    *(uint8_t*)0x7fff001fed5b = t401;
    *(uint8_t*)0x7fff001fed5a = t402;
    *(uint8_t*)0x7fff001fed59 = t403;
    *(uint64_t*)0x7fff001fed58 = v5981;

    // 0x1411bdf8d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t404;
    *(uint8_t*)0x7fff001fedf6 = t405;
    *(uint8_t*)0x7fff001fedf5 = t406;
    *(uint8_t*)0x7fff001fedf4 = t407;
    *(uint8_t*)0x7fff001fedf3 = t408;
    *(uint8_t*)0x7fff001fedf2 = t409;
    *(uint8_t*)0x7fff001fedf1 = t410;
    *(uint64_t*)0x7fff001fedf0 = v6079;

    // 0x1411bdf94: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5577;

    // 0x1411bdf9e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6111;

    // 0x1411bdfbb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v6141;

    // 0x1411bdfd0: mov eax, edx
    *(bytes<0>*)<sym> = t418;

    // 0x1411bdfee: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6217;

    // 0x1411be005: movzx eax, cl
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x1411be00b: and ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1411be029: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v6300;

    // 0x1411be049: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t429;
    *(uint8_t*)0x7fff001fedd6 = t430;
    *(uint8_t*)0x7fff001fedd5 = t431;
    *(uint8_t*)0x7fff001fedd4 = t432;
    *(uint8_t*)0x7fff001fedd3 = t433;
    *(uint8_t*)0x7fff001fedd2 = t434;
    *(uint8_t*)0x7fff001fedd1 = t435;
    *(uint64_t*)0x7fff001fedd0 = v6329;

    // 0x1411be065: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t436;
    *(uint8_t*)0x7fff001fedc6 = t437;
    *(uint8_t*)0x7fff001fedc5 = t438;
    *(uint8_t*)0x7fff001fedc4 = t439;
    *(uint8_t*)0x7fff001fedc3 = t440;
    *(uint8_t*)0x7fff001fedc2 = t441;
    *(uint8_t*)0x7fff001fedc1 = t442;
    *(uint64_t*)0x7fff001fedc0 = v6354;

    // 0x1411be06d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t443;
    *(uint8_t*)0x7fff001fedae = t444;
    *(uint8_t*)0x7fff001fedad = t445;
    *(uint8_t*)0x7fff001fedac = t446;
    *(uint8_t*)0x7fff001fedab = t447;
    *(uint8_t*)0x7fff001fedaa = t448;
    *(uint8_t*)0x7fff001feda9 = t449;
    *(uint64_t*)0x7fff001feda8 = v6373;

    // 0x1411be081: or eax, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1411be083: lea r11d, [r10 + rcx]
    *(bytes<0>*)<sym> = t451;

    // 0x1411be08a: sub r11d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1411be092: mov ebx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1411be094: and ebx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1411be096: and edi, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1411be098: and r11d, esi
    *(bytes<0>*)<sym> = t456;

    // 0x1411be0a5: mov r15d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1411be0a8: and r15d, esi
    *(bytes<0>*)<sym> = t458;

    // 0x1411be0b2: lea r10d, [rcx + rax]
    *(bytes<0>*)<sym> = t457;

    // 0x1411be0b6: or eax, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x1411be0bb: cmp ebx, edi
    *(bytes<0>*)<sym> = t459;

    // 0x1411be0c3: cmp r11d, edi
    *(bytes<0>*)<sym> = t460;

    // 0x1411be0c9: add r10d, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x1411be0cf: and edi, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1411be0d1: sub r10d, eax
    *(bytes<0>*)<sym> = t463;

    // 0x1411be0d4: sub r10d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x1411be0d7: and esi, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x1411be0ec: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6589;

    // 0x1411be0f3: or r14d, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x1411be0f8: cmp r15d, edi
    *(bytes<0>*)<sym> = t467;

    // 0x1411be113: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v6638;

    // 0x1411be118: add ecx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x1411be11e: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t469;

    // 0x1411be128: and r15d, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x1411be12b: or r15d, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1411be130: cmp esi, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1411be140: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v6709;

    // 0x1411be148: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v6722;

    // 0x1411be151: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t487;
    *(uint8_t*)0x7fff001fee76 = t488;
    *(uint8_t*)0x7fff001fee75 = t489;
    *(uint8_t*)0x7fff001fee74 = t490;
    *(uint8_t*)0x7fff001fee73 = t491;
    *(uint8_t*)0x7fff001fee72 = t492;
    *(uint8_t*)0x7fff001fee71 = t493;
    *(uint64_t*)0x7fff001fee70 = v6735;

    // 0x1411be15a: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v6748;

    // 0x1411be166: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t501;
    *(uint8_t*)0x7fff001feeee = t502;
    *(uint8_t*)0x7fff001feeed = t503;
    *(uint8_t*)0x7fff001feeec = t504;
    *(uint8_t*)0x7fff001feeeb = t505;
    *(uint8_t*)0x7fff001feeea = t506;
    *(uint8_t*)0x7fff001feee9 = t507;
    *(uint64_t*)0x7fff001feee8 = v6761;

    // 0x1411be171: add eax, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x1411be173: neg eax
    *(bytes<0>*)<sym> = t509;

    // 0x1411be177: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t510;

    // 0x1411be17f: and edx, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x1411be181: or edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1411be183: add edx, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x1411be18a: add eax, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x1411be18d: add eax, r15d
    *(bytes<0>*)<sym> = t514;

    // 0x1411be190: sub eax, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1411be1e3: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t516;
    *(uint8_t*)0x7fff001fef2e = t517;
    *(uint8_t*)0x7fff001fef2d = t518;
    *(uint8_t*)0x7fff001fef2c = t519;
    *(uint8_t*)0x7fff001fef2b = t520;
    *(uint8_t*)0x7fff001fef2a = t521;
    *(uint8_t*)0x7fff001fef29 = t522;
    *(uint64_t*)0x7fff001fef28 = v6951;

    // 0x1411be220: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v7014;

    // 0x1411be28d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t523;
    *(uint8_t*)0x7fff001fef46 = t524;
    *(uint8_t*)0x7fff001fef45 = t525;
    *(uint8_t*)0x7fff001fef44 = t526;
    *(uint8_t*)0x7fff001fef43 = t527;
    *(uint8_t*)0x7fff001fef42 = t528;
    *(uint8_t*)0x7fff001fef41 = t529;
    *(uint64_t*)0x7fff001fef40 = v7115;

    // 0x1411be2ad: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t530;
    *(uint8_t*)0x7fff001fef9e = t531;
    *(uint8_t*)0x7fff001fef9d = t532;
    *(uint8_t*)0x7fff001fef9c = t533;
    *(uint8_t*)0x7fff001fef9b = t534;
    *(uint8_t*)0x7fff001fef9a = t535;
    *(uint8_t*)0x7fff001fef99 = t536;
    *(uint64_t*)0x7fff001fef98 = v7157;

    // 0x1411be369: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t537;
    *(uint8_t*)0x7fff001fefb6 = t538;
    *(uint8_t*)0x7fff001fefb5 = t539;
    *(uint8_t*)0x7fff001fefb4 = t540;
    *(uint8_t*)0x7fff001fefb3 = t541;
    *(uint8_t*)0x7fff001fefb2 = t542;
    *(uint8_t*)0x7fff001fefb1 = t543;
    *(uint64_t*)0x7fff001fefb0 = v7341;

    // 0x1411be3f7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t544;
    *(uint8_t*)0x7fff001fefde = t545;
    *(uint8_t*)0x7fff001fefdd = t546;
    *(uint8_t*)0x7fff001fefdc = t547;
    *(uint8_t*)0x7fff001fefdb = t548;
    *(uint8_t*)0x7fff001fefda = t549;
    *(uint8_t*)0x7fff001fefd9 = t550;
    *(uint64_t*)0x7fff001fefd8 = v7482;

    // 0x14039f9e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14039f9ec;

    // 0x14039f9f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14039f9f8;

    // 0x458b65c3046ef6ec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0xe8;
```
