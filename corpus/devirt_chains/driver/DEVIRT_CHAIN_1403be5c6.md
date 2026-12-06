# Devirtualized pseudocode — chain driver_1403be5c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be5c6` |
| seed | `0xe4c1ed1638eb62ad` |
| insns_emulated | `4000` |
| expected_insns | `1531` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25896` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1476 |
| raw mem_writes | 6253 |
| stmts after lifting | 3069 |
| constant-only writes before fold | 1432 |
| constant-only writes after fold  | 1432 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25898
```

## CSE common sub-expressions

```
    t1 = (v3729 * v3852)
    t2 = zext<?>(v3905)
    t3 = zext<?>(v3908)
    t4 = zext<?>(v3916)
    t5 = zext<?>(v3919)
    t6 = (v3936 >> 0x18)
    t7 = zext<?>(v3945)
    t8 = zext<?>(v3948)
    t9 = zext<?>(v3983)
   t10 = (v3984 << 0x18)
   t11 = (v3920 | v3994)
   t12 = (v3899 >> 0x30)
   t13 = zext<?>(v4022)
   t14 = zext<?>(v4031)
   t15 = (v4086 << 0x30)
   t16 = (v4001 & v4101)
   t17 = (v4103 | v4094)
   t18 = (v4119 ^ v4117)
   t19 = (v4123 * v4117)
   t20 = (v4134 >> 0x3c)
   t21 = (v4143 >> 0x20)
   t22 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t23 = (v4152 ^ v4130)
   t24 = (v4159 * v4117)
   t25 = (v4172 ^ v4170)
   t26 = (v4174 * v4170)
   t27 = (v4185 >> 0x3c)
   t28 = (v4194 >> 0x20)
   t29 = (v4196 >> (zext<64>(extract<7:0>(v4187)) & 0x3f))
   t30 = (v4203 ^ v4181)
   t31 = (v4210 * v4170)
   t32 = (v4217 ^ v4166)
   t33 = (v4121 ^ v4228)
   t34 = (v4243 * v4228)
   t35 = (v4254 >> 0x3c)
   t36 = (v4263 >> 0x20)
   t37 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
   t38 = (v4279 ^ v4221)
   t39 = (v4272 ^ v4250)
   t40 = (v4301 * v4228)
   t41 = (v4308 ^ v4166)
   t42 = (v4330 ^ v4312)
   t43 = concat(0x0, ((v4344 == 1) ? 0x1 : 0x0))
   t44 = (v4361 ^ v4359)
   t45 = (v4363 * v4359)
   t46 = (v4374 >> 0x3c)
   t47 = (v4383 >> 0x20)
   t48 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t49 = (v4392 ^ v4370)
   t50 = (v4399 * v4359)
   t51 = (v4406 ^ v4166)
   t52 = (v4417 ^ v4410)
   t53 = concat(0x0, ((v4431 == 0) ? 0x1 : 0x0))
   t54 = (v4339 | v4288)
   t55 = concat(0x0, ((v4469 == 0) ? 0x1 : 0x0))
   t56 = (v4444 | v3233)
   t57 = (v4512 | v4473)
   t58 = (v3710 * v4519)
   t59 = (v4504 + v4537)
   t60 = (v4559 + v4569)
   t61 = (v4661 & v4657)
   t62 = (v4663 + v4663)
   t63 = (v4678 + v4659)
   t64 = (v4680 - v4670)
   t65 = (v4700 & v4698)
   t66 = (v4688 & v4698)
   t67 = (v4716 >> 0x22)
   t68 = (v4736 >> 0x21)
   t69 = zext<?>(v4756)
   t70 = zext<?>(v4759)
   t71 = zext<?>(v4786)
   t72 = (v4690 & v4698)
   t73 = zext<?>(v4810)
   t74 = zext<?>(v4819)
   t75 = (v4820 << 0x22)
   t76 = (v4828 | v4795)
   t77 = (v4919 & v4659)
   t78 = (v4921 + v4921)
   t79 = (v4659 + v4936)
   t80 = (v4938 + 0x6f31b4c3)
   t81 = (v4940 - v4928)
   t82 = (v4948 & v4698)
   t83 = zext<?>(v4969)
   t84 = zext<?>(v4972)
   t85 = (v4950 & v4698)
   t86 = concat(0x0, (((~(v4996) & ~(v5000)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5004)
   t88 = zext<?>(v5022)
   t89 = zext<?>(v5025)
   t90 = zext<?>(v5034)
   t91 = zext<?>(v5043)
   t92 = (v5044 << 0x22)
   t93 = (v5052 | v4980)
   t94 = zext<?>(v5130)
   t95 = zext<?>(v5133)
   t96 = zext<?>(v5141)
   t97 = (v5128 + v5150)
   t98 = (v5152 - v5142)
   t99 = (v5154 & v4958)
  t100 = zext<?>(v5171)
  t101 = zext<?>(v5176)
  t102 = (v5156 & v4958)
  t103 = concat(0x0, (((~(v5200) & ~(v5204)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5208)
  t105 = zext<?>(v5224)
  t106 = zext<?>(v5227)
  t107 = zext<?>(v5236)
  t108 = zext<?>(v5245)
  t109 = (v5246 << 0x22)
  t110 = (v5254 | v5184)
  t111 = (v5317 & v5128)
  t112 = (v5325 + v5325)
  t113 = (v5128 + v5340)
  t114 = (v5342 - v5332)
  t115 = (v5346 & v5356)
  t116 = zext<?>(v5365)
  t117 = zext<?>(v5368)
  t118 = (v5348 & v5356)
  t119 = concat(0x0, (((~(v5392) & ~(v5396)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5400)
  t121 = zext<?>(v5420)
  t122 = zext<?>(v5423)
  t123 = zext<?>(v5445)
  t124 = zext<?>(v5454)
  t125 = (v5455 << 0x22)
  t126 = (v5463 | v5376)
  t127 = (v5549 & v5547)
  t128 = (v5551 + v5551)
  t129 = (v5547 + v5344)
  t130 = (v5566 - v5558)
  t131 = (v5574 & v5584)
  t132 = zext<?>(v5595)
  t133 = zext<?>(v5598)
  t134 = (v5576 & v5584)
  t135 = concat(0x0, (((~(v5622) & ~(v5626)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5630)
  t137 = zext<?>(v5648)
  t138 = zext<?>(v5651)
  t139 = zext<?>(v5660)
  t140 = zext<?>(v5669)
  t141 = (v5670 << 0x22)
  t142 = (v5678 | v5606)
  t143 = (v5739 & v5344)
  t144 = (v5741 + v5741)
  t145 = (v5756 + v5344)
  t146 = (v5758 + 0x633e7d1b)
  t147 = (v5766 - v5748)
  t148 = (v5774 & v5784)
  t149 = zext<?>(v5793)
  t150 = zext<?>(v5796)
  t151 = (v5776 & v5784)
  t152 = concat(0x0, (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v5828)
  t154 = zext<?>(v5844)
  t155 = zext<?>(v5847)
  t156 = zext<?>(v5869)
  t157 = zext<?>(v5878)
  t158 = (v5879 << 0x22)
  t159 = (v5887 | v5804)
  t160 = (v6266 | v6268)
  t161 = (v5926 * v6270)
  t162 = (v6258 + v6277)
  t163 = (v6270 * v6321)
  t164 = (v6361 + v6369)
  t165 = (v6389 + v6383)
  t166 = zext<?>(v6407)
  t167 = zext<?>(v6410)
  t168 = (v6411 + v6411)
  t169 = (v6405 + v6426)
  t170 = (v6428 + 0x152cc9ca)
  t171 = (v6430 - v6418)
  t172 = (v6438 & v6452)
  t173 = zext<?>(v6463)
  t174 = (v6440 & v6452)
  t175 = concat(0x0, (((~(v6487) & ~(v6491)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6495)
  t177 = zext<?>(v6513)
  t178 = zext<?>(v6522)
  t179 = zext<?>(v6531)
  t180 = (v6532 << 0x22)
  t181 = (v6540 | v6471)
  t182 = (v6565 - v6547)
  t183 = (v6581 + v6573)
  t184 = (v6591 + v6547)
  t185 = concat(0x0, ((v6701 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6707)
  t187 = zext<?>(v6726)
  t188 = (v6268 | v6727)
  t189 = (v6745 * v6660)
  t190 = (v6752 + v6670)
  t191 = (v7259 | v3233)
  t192 = (v7286 * v6849)
  t193 = -(v7288)
  t194 = (v7314 + v7288)
  t195 = (v7330 + v7322)
  t196 = (v7298 * v7261)
  t197 = (v7332 + v7340)
  t198 = (v7393 * v7377)
  t199 = -(v7395)
  t200 = (v7385 + v7395)
  t201 = (v7421 + v7413)
  t202 = (v7405 * v7344)
  t203 = (v7423 + v7431)
  t204 = (v7493 * v7477)
  t205 = -(v7495)
  t206 = (v7485 + v7495)
  t207 = (v7530 + v7522)
  t208 = (v7514 * v7344)
  t209 = (v7548 ^ v7544)
  t210 = (v7550 * v7544)
  t211 = (v7561 >> 0x3c)
  t212 = (v7570 >> 0x20)
  t213 = (v7572 >> (zext<64>(extract<7:0>(v7563)) & 0x3f))
  t214 = (v7532 + v7540)
  t215 = (v7579 ^ v7557)
  t216 = (v7594 * v7544)
  t217 = (v7607 ^ v7605)
  t218 = (v7609 * v7605)
  t219 = (v7620 >> 0x3c)
  t220 = (v7629 >> 0x20)
  t221 = (v7631 >> (zext<64>(extract<7:0>(v7622)) & 0x3f))
  t222 = (v7638 ^ v7616)
  t223 = (v7645 * v7605)
  t224 = (v7652 ^ v7601)
  t225 = (v7663 ^ v7656)
  t226 = (v7687 ^ v7685)
  t227 = (v7689 * v7685)
  t228 = (v7700 >> 0x3c)
  t229 = (v7709 >> 0x20)
  t230 = (v7711 >> (zext<64>(extract<7:0>(v7702)) & 0x3f))
  t231 = (v7718 ^ v7696)
  t232 = (v7725 * v7685)
  t233 = (v7732 ^ v7601)
  t234 = (v7743 ^ v7736)
  t235 = (v7808 | v7672)
  t236 = concat(0x0, ((v7815 == 1) ? 0x1 : 0x0))
  t237 = (v7821 ^ v7819)
  t238 = (v7823 * v7819)
  t239 = (v7834 >> 0x3c)
  t240 = (v7843 >> 0x20)
  t241 = (v7845 >> (zext<64>(extract<7:0>(v7836)) & 0x3f))
  t242 = (v7852 ^ v7830)
  t243 = (v7859 * v7819)
  t244 = (v7866 ^ v7601)
  t245 = (v7877 ^ v7870)
  t246 = concat(0x0, ((v7891 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7950)
  t248 = (v7279 * v8128)
  t249 = -(v8130)
  t250 = (v8150 + v8130)
  t251 = (v8168 + v8166)
  t252 = (v8146 * v7344)
  t253 = (v8170 + v8178)
  t254 = (v8190 + v8198)
  t255 = zext<?>(v8210)
  t256 = zext<?>(v8213)
  t257 = (v8214 + v8214)
  t258 = (v8229 + v7546)
  t259 = (v8231 - v8221)
  t260 = (v8233 & v8243)
  t261 = (v8235 & v8243)
  t262 = zext<?>(v8345)
  t263 = concat(0x0, (((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v8370)
  t265 = zext<?>(v8390)
  t266 = zext<?>(v8399)
  t267 = zext<?>(v8408)
  t268 = (v8409 << 0x22)
  t269 = (v8417 | v8252)
  t270 = (v8453 - v8431)
  t271 = (v8469 + v8461)
  t272 = (v8479 + v8431)
  t273 = (v7546 ^ v8493)
  t274 = (v8495 * v8493)
  t275 = (v8506 >> 0x3c)
  t276 = (v8515 >> 0x20)
  t277 = (v8517 >> (zext<64>(extract<7:0>(v8508)) & 0x3f))
  t278 = (v8524 ^ v8502)
  t279 = (v8544 * v8493)
  t280 = (v8551 ^ v7601)
  t281 = (v8836 + v8562)
  t282 = (v8838 * v7951)
  t283 = -(v8846)
  t284 = (v8977 ^ v8975)
  t285 = (v8979 * v8975)
  t286 = (v8990 >> 0x3c)
  t287 = (v8999 >> 0x20)
  t288 = (v9001 >> (zext<64>(extract<7:0>(v8992)) & 0x3f))
  t289 = (v8858 + v8846)
  t290 = (v9008 ^ v8986)
  t291 = (v9023 * v8975)
  t292 = (v9030 ^ v4166)
  t293 = (v9065 - v9015)
  t294 = (v9075 + v9015)
  t295 = (v9096 - v9092)
  t296 = (v9034 - v9110)
  t297 = (v9126 + v9118)
  t298 = zext<?>(v9138)
  t299 = zext<?>(v9148)
  t300 = (v9015 + v3748)
  t301 = (v9165 + v9075)
  t302 = -(v9110)
  t303 = (v9128 * v9139)
  t304 = (v9189 - v9197)
  t305 = (v9181 + v9197)
  t306 = (v9063 + v9203)
  t307 = (v9219 * v9149)
  t308 = (v9203 - v9227)
  t309 = (v9211 + v9227)
  t310 = (v9247 + v9239)
  t311 = (v9231 + v9094)
  t312 = (v9392 * v9201)
  t313 = (v9420 - v9404)
  t314 = -(v9404)
  t315 = (v9430 * v9149)
  t316 = (v9412 + v9438)
  t317 = (v9422 - v9438)
  t318 = zext<?>(v9501)
  t319 = (v9512 * v9201)
  t320 = (v9540 - v9524)
  t321 = -(v9524)
  t322 = (v9550 * v9149)
  t323 = (v9532 + v9560)
  t324 = (v9542 - v9560)
  t325 = (v9626 | v9558)
  t326 = (v9648 | v9045)
  t327 = (v9669 * v9662)
  t328 = (v9675 + v9671)
  t329 = (v9677 * v9499)
  t330 = concat(0x0, (((v4431 == 0) ? 0x1 : 0x0) | ((v4469 == 0) ? 0x1 : 0x0)))
  t331 = zext<?>(v9763)
  t332 = (v9852 * v9628)
  t333 = (v9830 - v9864)
  t334 = -(v9864)
  t335 = (v9888 * v9558)
  t336 = (v9872 + v9896)
  t337 = (v9880 - v9896)
  t338 = (v9930 | v7665)
  t339 = (v9932 | v7745)
  t340 = concat(0x0, ((v9951 == 0) ? 0x1 : 0x0))
  t341 = (v10025 | v10027)
  t342 = (v10036 * v10029)
  t343 = (v10059 * v10029)
  t344 = (v10029 * v10065)
  t345 = (v10071 * v10067)
  t346 = (v10073 + v10065)
  t347 = (v10085 - v10065)
  t348 = (v10095 * v10067)
  t349 = (v10097 + v10087)
  t350 = (v10101 * v9655)
  t351 = (v10109 + v10077)
  t352 = (v10231 * v9655)
  t353 = (v10061 + v10319)
  t354 = (v10470 + v8555)
  t355 = (v10472 * v7951)
  t356 = -(v10480)
  t357 = (v10494 + v10480)
  t358 = (v10506 - v10498)
  t359 = (v10498 + v3748)
  t360 = (v10526 + v10524)
  t361 = (v10061 - v10325)
  t362 = (v10579 + v10571)
  t363 = (v10581 * v9628)
  t364 = (v10571 - v10589)
  t365 = (v10319 + v10593)
  t366 = (v10601 * v10423)
  t367 = (v10593 - v10609)
  t368 = (v10625 + v3813)
  t369 = (v10627 + v10325)
  t370 = (v10643 + v10589)
  t371 = (v10651 + v10609)
  t372 = (v10675 + v10667)
  t373 = (v10677 + v9269)
  t374 = (v10859 * v10857)
  t375 = (v10865 >> 0x20)
  t376 = (v10874 >> 0x3c)
  t377 = (v10867 >> (zext<64>(extract<7:0>(v10876)) & 0x3f))
  t378 = (v10883 ^ v10861)
  t379 = (v10892 * v10857)
  t380 = (v10899 ^ v10853)
  t381 = (v10855 << 0x30)
  t382 = (v10910 | v10749)
  t383 = (v10924 * v10903)
  t384 = -(v10926)
  t385 = (v10942 * v10903)
  t386 = (v10948 ^ v10853)
  t387 = (v10950 ^ v10944)
  t388 = (v10964 * v10903)
  t389 = (v10970 - v10966)
  t390 = extract<63:56>(v2048)
  t391 = extract<55:48>(v2048)
  t392 = extract<47:40>(v2048)
  t393 = extract<39:32>(v2048)
  t394 = extract<31:24>(v2048)
  t395 = extract<23:16>(v2048)
  t396 = extract<15:8>(v2048)
  t397 = extract<63:56>(v2050)
  t398 = extract<55:48>(v2050)
  t399 = extract<47:40>(v2050)
  t400 = extract<39:32>(v2050)
  t401 = extract<31:24>(v2050)
  t402 = extract<23:16>(v2050)
  t403 = extract<15:8>(v2050)
  t404 = extract<63:56>(v2054)
  t405 = extract<55:48>(v2054)
  t406 = extract<47:40>(v2054)
  t407 = extract<39:32>(v2054)
  t408 = extract<31:24>(v2054)
  t409 = extract<23:16>(v2054)
  t410 = extract<15:8>(v2054)
  t411 = extract<63:56>(v2058)
  t412 = extract<55:48>(v2058)
  t413 = extract<47:40>(v2058)
  t414 = extract<39:32>(v2058)
  t415 = extract<31:24>(v2058)
  t416 = extract<23:16>(v2058)
  t417 = extract<15:8>(v2058)
  t418 = extract<63:56>(v2056)
  t419 = extract<55:48>(v2056)
  t420 = extract<47:40>(v2056)
  t421 = extract<39:32>(v2056)
  t422 = extract<31:24>(v2056)
  t423 = extract<23:16>(v2056)
  t424 = extract<15:8>(v2056)
  t425 = extract<63:56>(v2051)
  t426 = extract<55:48>(v2051)
  t427 = extract<47:40>(v2051)
  t428 = extract<39:32>(v2051)
  t429 = extract<31:24>(v2051)
  t430 = extract<23:16>(v2051)
  t431 = extract<15:8>(v2051)
  t432 = extract<63:56>(v2053)
  t433 = extract<55:48>(v2053)
  t434 = extract<47:40>(v2053)
  t435 = extract<39:32>(v2053)
  t436 = extract<31:24>(v2053)
  t437 = extract<23:16>(v2053)
  t438 = extract<15:8>(v2053)
  t439 = extract<63:56>(v2055)
  t440 = extract<55:48>(v2055)
  t441 = extract<47:40>(v2055)
  t442 = extract<39:32>(v2055)
  t443 = extract<31:24>(v2055)
  t444 = extract<23:16>(v2055)
  t445 = extract<15:8>(v2055)
  t446 = extract<63:56>(v2057)
  t447 = extract<55:48>(v2057)
  t448 = extract<47:40>(v2057)
  t449 = extract<39:32>(v2057)
  t450 = extract<31:24>(v2057)
  t451 = extract<23:16>(v2057)
  t452 = extract<15:8>(v2057)
  t453 = extract<63:56>(v2403)
  t454 = extract<55:48>(v2403)
  t455 = extract<47:40>(v2403)
  t456 = extract<39:32>(v2403)
  t457 = extract<31:24>(v2403)
  t458 = extract<23:16>(v2403)
  t459 = extract<15:8>(v2403)
  t460 = extract<63:56>(v2059)
  t461 = extract<55:48>(v2059)
  t462 = extract<47:40>(v2059)
  t463 = extract<39:32>(v2059)
  t464 = extract<31:24>(v2059)
  t465 = extract<23:16>(v2059)
  t466 = extract<15:8>(v2059)
  t467 = extract<63:56>(v2049)
  t468 = extract<55:48>(v2049)
  t469 = extract<47:40>(v2049)
  t470 = extract<39:32>(v2049)
  t471 = extract<31:24>(v2049)
  t472 = extract<23:16>(v2049)
  t473 = extract<15:8>(v2049)
  t474 = extract<63:56>(v3761)
  t475 = extract<55:48>(v3761)
  t476 = extract<47:40>(v3761)
  t477 = extract<39:32>(v3761)
  t478 = extract<31:24>(v3761)
  t479 = extract<23:16>(v3761)
  t480 = extract<15:8>(v3761)
  t481 = extract<63:56>(v3774)
  t482 = extract<55:48>(v3774)
  t483 = extract<47:40>(v3774)
  t484 = extract<39:32>(v3774)
  t485 = extract<31:24>(v3774)
  t486 = extract<23:16>(v3774)
  t487 = extract<15:8>(v3774)
  t488 = extract<63:56>(v3787)
  t489 = extract<55:48>(v3787)
  t490 = extract<47:40>(v3787)
  t491 = extract<39:32>(v3787)
  t492 = extract<31:24>(v3787)
  t493 = extract<23:16>(v3787)
  t494 = extract<15:8>(v3787)
  t495 = extract<63:56>(v3800)
  t496 = extract<55:48>(v3800)
  t497 = extract<47:40>(v3800)
  t498 = extract<39:32>(v3800)
  t499 = extract<31:24>(v3800)
  t500 = extract<23:16>(v3800)
  t501 = extract<15:8>(v3800)
  t502 = extract<63:56>(v3826)
  t503 = extract<55:48>(v3826)
  t504 = extract<47:40>(v3826)
  t505 = extract<39:32>(v3826)
  t506 = extract<31:24>(v3826)
  t507 = extract<23:16>(v3826)
  t508 = extract<15:8>(v3826)
  t509 = extract<63:56>(v3839)
  t510 = extract<55:48>(v3839)
  t511 = extract<47:40>(v3839)
  t512 = extract<39:32>(v3839)
  t513 = extract<31:24>(v3839)
  t514 = extract<23:16>(v3839)
  t515 = extract<15:8>(v3839)
  t516 = extract<63:56>(v3852)
  t517 = extract<55:48>(v3852)
  t518 = extract<47:40>(v3852)
  t519 = extract<39:32>(v3852)
  t520 = extract<31:24>(v3852)
  t521 = extract<23:16>(v3852)
  t522 = extract<15:8>(v3852)
  t523 = extract<63:56>(v3865)
  t524 = extract<55:48>(v3865)
  t525 = extract<47:40>(v3865)
  t526 = extract<39:32>(v3865)
  t527 = extract<31:24>(v3865)
  t528 = extract<23:16>(v3865)
  t529 = extract<15:8>(v3865)
  t530 = extract<63:56>(v3878)
  t531 = extract<55:48>(v3878)
  t532 = extract<47:40>(v3878)
  t533 = extract<39:32>(v3878)
  t534 = extract<31:24>(v3878)
  t535 = extract<23:16>(v3878)
  t536 = extract<15:8>(v3878)
  t537 = extract<31:0>(v3899)
  t538 = (v3905 & 0xffffff)
  t539 = (v3916 & 0xffffff)
  t540 = extract<31:0>(v3938)
  t541 = (v3945 & 0xffffff)
  t542 = extract<31:0>(v4015)
  t543 = (v3983 & 0xffffff)
  t544 = extract<63:56>(v4121)
  t545 = extract<55:48>(v4121)
  t546 = extract<47:40>(v4121)
  t547 = extract<39:32>(v4121)
  t548 = extract<31:24>(v4121)
  t549 = extract<23:16>(v4121)
  t550 = extract<15:8>(v4121)
  t551 = extract<63:56>(v4281)
  t552 = extract<55:48>(v4281)
  t553 = extract<47:40>(v4281)
  t554 = extract<39:32>(v4281)
  t555 = extract<31:24>(v4281)
  t556 = extract<23:16>(v4281)
  t557 = extract<15:8>(v4281)
  t558 = extract<63:56>(v4166)
  t559 = extract<55:48>(v4166)
  t560 = extract<47:40>(v4166)
  t561 = extract<39:32>(v4166)
  t562 = extract<31:24>(v4166)
  t563 = extract<23:16>(v4166)
  t564 = extract<15:8>(v4166)
  t565 = extract<63:56>(v4426)
  t566 = extract<55:48>(v4426)
  t567 = extract<47:40>(v4426)
  t568 = extract<39:32>(v4426)
  t569 = extract<31:24>(v4426)
  t570 = extract<23:16>(v4426)
  t571 = extract<15:8>(v4426)
  t572 = extract<63:56>(v4519)
  t573 = extract<55:48>(v4519)
  t574 = extract<47:40>(v4519)
  t575 = extract<39:32>(v4519)
  t576 = extract<31:24>(v4519)
  t577 = extract<23:16>(v4519)
  t578 = extract<15:8>(v4519)
  t579 = extract<63:56>(v4718)
  t580 = extract<55:48>(v4718)
  t581 = extract<47:40>(v4718)
  t582 = extract<39:32>(v4718)
  t583 = extract<31:24>(v4718)
  t584 = extract<23:16>(v4718)
  t585 = extract<15:8>(v4718)
  t586 = extract<63:56>(v4738)
  t587 = extract<55:48>(v4738)
  t588 = extract<47:40>(v4738)
  t589 = extract<39:32>(v4738)
  t590 = extract<31:24>(v4738)
  t591 = extract<23:16>(v4738)
  t592 = extract<15:8>(v4738)
  t593 = extract<31:0>(v4738)
  t594 = (v4756 & 0x3c9f8d53)
  t595 = (v4709 - v4702)
  t596 = extract<63:56>(v4702)
  t597 = extract<55:48>(v4702)
  t598 = extract<47:40>(v4702)
  t599 = extract<39:32>(v4702)
  t600 = extract<31:24>(v4702)
  t601 = extract<23:16>(v4702)
  t602 = extract<15:8>(v4702)
  t603 = (extract<31:0>(v4718) + zext<?>(v4769))
  t604 = (v4709 - v4795)
  t605 = (v4786 - (v4759 + zext<?>(v4804)))
  t606 = (v4810 + 0x1e4fc6a9)
  t607 = extract<63:56>(v4835)
  t608 = extract<55:48>(v4835)
  t609 = extract<47:40>(v4835)
  t610 = extract<39:32>(v4835)
  t611 = extract<31:24>(v4835)
  t612 = extract<23:16>(v4835)
  t613 = extract<15:8>(v4835)
  t614 = extract<31:0>(v4967)
  t615 = (v4969 & 0xe3b7704)
  t616 = (v4980 - v4960)
  t617 = (extract<31:0>(v5002) | v4972)
  t618 = (v4960 - v4702)
  t619 = extract<31:0>(v5020)
  t620 = (v5022 + zext<?>(v5014))
  t621 = (v5025 - v5004)
  t622 = (v5034 + 0x71dbb82)
  t623 = extract<63:56>(v5059)
  t624 = extract<55:48>(v5059)
  t625 = extract<47:40>(v5059)
  t626 = extract<39:32>(v5059)
  t627 = extract<31:24>(v5059)
  t628 = extract<23:16>(v5059)
  t629 = extract<15:8>(v5059)
  t630 = extract<31:0>(v5128)
  t631 = (v5130 & 0x8fc3be3)
  t632 = (v5133 + v5133)
  t633 = (v5171 & 0x7da15f6)
  t634 = (v5184 - v5164)
  t635 = (extract<31:0>(v5206) | v5176)
  t636 = (v5164 - v5150)
  t637 = (v5224 + zext<?>(v5218))
  t638 = (v5227 - v5208)
  t639 = (v5236 + 0x3ed0afb)
  t640 = extract<31:0>(v5174)
  t641 = (v5365 & 0x1ff63a3e)
  t642 = (v5376 - v5358)
  t643 = (extract<31:0>(v5398) | v5368)
  t644 = (v5358 - v5408)
  t645 = extract<31:0>(v5418)
  t646 = (v5420 + zext<?>(v5412))
  t647 = extract<63:56>(v5261)
  t648 = extract<55:48>(v5261)
  t649 = extract<47:40>(v5261)
  t650 = extract<39:32>(v5261)
  t651 = extract<31:24>(v5261)
  t652 = extract<23:16>(v5261)
  t653 = extract<15:8>(v5261)
  t654 = (v5423 - v5400)
  t655 = (v5445 + 0x2ffb1d1f)
  t656 = extract<63:56>(v5470)
  t657 = extract<55:48>(v5470)
  t658 = extract<47:40>(v5470)
  t659 = extract<39:32>(v5470)
  t660 = extract<31:24>(v5470)
  t661 = extract<23:16>(v5470)
  t662 = extract<15:8>(v5470)
  t663 = extract<31:0>(v5593)
  t664 = (v5595 & 0x344a4f20)
  t665 = (v5606 - v5586)
  t666 = (extract<31:0>(v5628) | v5598)
  t667 = (v5586 - v5408)
  t668 = (v5648 + zext<?>(v5640))
  t669 = (v5651 - v5630)
  t670 = (v5660 + 0x1a252790)
  t671 = (v5793 & 0x2c484aee)
  t672 = (v5804 - v5786)
  t673 = (extract<31:0>(v5826) | v5796)
  t674 = (v5786 - v5646)
  t675 = (v5844 + zext<?>(v5838))
  t676 = extract<63:56>(v5685)
  t677 = extract<55:48>(v5685)
  t678 = extract<47:40>(v5685)
  t679 = extract<39:32>(v5685)
  t680 = extract<31:24>(v5685)
  t681 = extract<23:16>(v5685)
  t682 = extract<15:8>(v5685)
  t683 = (v5847 - v5828)
  t684 = (v5869 + 0x36242577)
  t685 = extract<63:56>(v5894)
  t686 = extract<55:48>(v5894)
  t687 = extract<47:40>(v5894)
  t688 = extract<39:32>(v5894)
  t689 = extract<31:24>(v5894)
  t690 = extract<23:16>(v5894)
  t691 = extract<15:8>(v5894)
  t692 = extract<31:0>(v6405)
  t693 = (v6407 & 0xab367c33)
  t694 = (extract<31:0>(v6461) & 0x16dfa9c)
  t695 = (v6471 - v6454)
  t696 = (extract<31:0>(v6493) | v6463)
  t697 = (v6454 - v4702)
  t698 = (extract<31:0>(v6511) + zext<?>(v6505))
  t699 = (v6513 - v6495)
  t700 = (v6522 + 0x20b6fd4e)
  t701 = extract<63:56>(v6595)
  t702 = extract<55:48>(v6595)
  t703 = extract<47:40>(v6595)
  t704 = extract<39:32>(v6595)
  t705 = extract<31:24>(v6595)
  t706 = extract<23:16>(v6595)
  t707 = extract<15:8>(v6595)
  t708 = extract<63:56>((v4426 | v6685))
  t709 = extract<55:48>((v4426 | v6685))
  t710 = extract<47:40>((v4426 | v6685))
  t711 = extract<39:32>((v4426 | v6685))
  t712 = extract<31:24>((v4426 | v6685))
  t713 = extract<23:16>((v4426 | v6685))
  t714 = extract<15:8>((v4426 | v6685))
  t715 = (v4426 | v6685)
  t716 = (extract<31:0>(v6705) & extract<31:0>(v6703))
  t717 = extract<63:56>(v6708)
  t718 = extract<55:48>(v6708)
  t719 = extract<47:40>(v6708)
  t720 = extract<39:32>(v6708)
  t721 = extract<31:24>(v6707)
  t722 = extract<23:16>(v6707)
  t723 = extract<15:8>(v6707)
  t724 = (0x1 & v6707)
  t725 = extract<63:56>(v6727)
  t726 = extract<55:48>(v6727)
  t727 = extract<47:40>(v6727)
  t728 = extract<39:32>(v6727)
  t729 = extract<31:24>(v6726)
  t730 = extract<23:16>(v6726)
  t731 = extract<15:8>(v6726)
  t732 = extract<63:56>(v7344)
  t733 = extract<55:48>(v7344)
  t734 = extract<47:40>(v7344)
  t735 = extract<39:32>(v7344)
  t736 = extract<31:24>(v7344)
  t737 = extract<23:16>(v7344)
  t738 = extract<15:8>(v7344)
  t739 = extract<63:56>(v7665)
  t740 = extract<55:48>(v7665)
  t741 = extract<47:40>(v7665)
  t742 = extract<39:32>(v7665)
  t743 = extract<31:24>(v7665)
  t744 = extract<23:16>(v7665)
  t745 = extract<15:8>(v7665)
  t746 = extract<63:56>(v7745)
  t747 = extract<55:48>(v7745)
  t748 = extract<47:40>(v7745)
  t749 = extract<39:32>(v7745)
  t750 = extract<31:24>(v7745)
  t751 = extract<23:16>(v7745)
  t752 = extract<15:8>(v7745)
  t753 = extract<63:56>(v7765)
  t754 = extract<55:48>(v7765)
  t755 = extract<47:40>(v7765)
  t756 = extract<39:32>(v7765)
  t757 = extract<31:24>(v7765)
  t758 = extract<23:16>(v7765)
  t759 = extract<15:8>(v7765)
  t760 = extract<63:56>(v7780)
  t761 = extract<55:48>(v7780)
  t762 = extract<47:40>(v7780)
  t763 = extract<39:32>(v7780)
  t764 = extract<31:24>(v7780)
  t765 = extract<23:16>(v7780)
  t766 = extract<15:8>(v7780)
  t767 = extract<63:56>(v7886)
  t768 = extract<55:48>(v7886)
  t769 = extract<47:40>(v7886)
  t770 = extract<39:32>(v7886)
  t771 = extract<31:24>(v7886)
  t772 = extract<23:16>(v7886)
  t773 = extract<15:8>(v7886)
  t774 = (extract<31:0>(v7906) & extract<31:0>(v7817))
  t775 = extract<63:56>(v7951)
  t776 = extract<55:48>(v7951)
  t777 = extract<47:40>(v7951)
  t778 = extract<39:32>(v7951)
  t779 = extract<31:24>(v7950)
  t780 = extract<23:16>(v7950)
  t781 = extract<15:8>(v7950)
  t782 = extract<31:0>(v7546)
  t783 = (v8210 & 0x9609b269)
  t784 = (extract<31:0>(v8343) & 0x34bf8db2)
  t785 = (v8252 - v8245)
  t786 = (extract<31:0>(v8368) | v8345)
  t787 = (v8245 - v8229)
  t788 = (extract<31:0>(v8388) + zext<?>(v8380))
  t789 = (v8390 - v8370)
  t790 = (v8399 + 0x3a5fc6d9)
  t791 = extract<63:56>(v8424)
  t792 = extract<55:48>(v8424)
  t793 = extract<47:40>(v8424)
  t794 = extract<39:32>(v8424)
  t795 = extract<31:24>(v8424)
  t796 = extract<23:16>(v8424)
  t797 = extract<15:8>(v8424)
  t798 = extract<63:56>(v8485)
  t799 = extract<55:48>(v8485)
  t800 = extract<47:40>(v8485)
  t801 = extract<39:32>(v8485)
  t802 = extract<31:24>(v8485)
  t803 = extract<23:16>(v8485)
  t804 = extract<15:8>(v8485)
  t805 = extract<63:56>(v8555)
  t806 = extract<55:48>(v8555)
  t807 = extract<47:40>(v8555)
  t808 = extract<39:32>(v8555)
  t809 = extract<31:24>(v8555)
  t810 = extract<23:16>(v8555)
  t811 = extract<15:8>(v8555)
  t812 = (v6707 & 0x1)
  t813 = (0x1 & extract<31:0>(v9146))
  t814 = extract<63:56>(v9269)
  t815 = extract<55:48>(v9269)
  t816 = extract<47:40>(v9269)
  t817 = extract<39:32>(v9269)
  t818 = extract<31:24>(v9269)
  t819 = extract<23:16>(v9269)
  t820 = extract<15:8>(v9269)
  t821 = extract<63:56>(v9462)
  t822 = extract<55:48>(v9462)
  t823 = extract<47:40>(v9462)
  t824 = extract<39:32>(v9462)
  t825 = extract<31:24>(v9462)
  t826 = extract<23:16>(v9462)
  t827 = extract<15:8>(v9462)
  t828 = extract<31:0>(v9499)
  t829 = extract<63:56>(v9558)
  t830 = extract<55:48>(v9558)
  t831 = extract<47:40>(v9558)
  t832 = extract<39:32>(v9558)
  t833 = extract<31:24>(v9148)
  t834 = extract<23:16>(v9148)
  t835 = extract<15:8>(v9148)
  t836 = (((v4431 == 0) ? 0x1 : 0x0) | ((v4469 == 0) ? 0x1 : 0x0))
  t837 = zext<?>(v9762)
  t838 = extract<63:56>(v9955)
  t839 = extract<55:48>(v9955)
  t840 = extract<47:40>(v9955)
  t841 = extract<39:32>(v9955)
  t842 = extract<31:24>(v9955)
  t843 = extract<23:16>(v9955)
  t844 = extract<15:8>(v9955)
  t845 = extract<63:56>(v9968)
  t846 = extract<55:48>(v9968)
  t847 = extract<47:40>(v9968)
  t848 = extract<39:32>(v9968)
  t849 = extract<31:24>(v9968)
  t850 = extract<23:16>(v9968)
  t851 = extract<15:8>(v9968)
  t852 = extract<63:56>(v9592)
  t853 = extract<55:48>(v9592)
  t854 = extract<47:40>(v9592)
  t855 = extract<39:32>(v9592)
  t856 = extract<31:24>(v9592)
  t857 = extract<23:16>(v9592)
  t858 = extract<15:8>(v9592)
  t859 = extract<63:56>(v9685)
  t860 = extract<55:48>(v9685)
  t861 = extract<47:40>(v9685)
  t862 = extract<39:32>(v9685)
  t863 = extract<31:24>(v9685)
  t864 = extract<23:16>(v9685)
  t865 = extract<15:8>(v9685)
  t866 = extract<63:56>(v9928)
  t867 = extract<55:48>(v9928)
  t868 = extract<47:40>(v9928)
  t869 = extract<39:32>(v9928)
  t870 = extract<31:24>(v9928)
  t871 = extract<23:16>(v9928)
  t872 = extract<15:8>(v9928)
  t873 = extract<63:56>(v10044)
  t874 = extract<55:48>(v10044)
  t875 = extract<47:40>(v10044)
  t876 = extract<39:32>(v10044)
  t877 = extract<31:24>(v10044)
  t878 = extract<23:16>(v10044)
  t879 = extract<15:8>(v10044)
  t880 = extract<63:56>(v10113)
  t881 = extract<55:48>(v10113)
  t882 = extract<47:40>(v10113)
  t883 = extract<39:32>(v10113)
  t884 = extract<31:24>(v10113)
  t885 = extract<23:16>(v10113)
  t886 = extract<15:8>(v10113)
  t887 = extract<63:56>(v10243)
  t888 = extract<55:48>(v10243)
  t889 = extract<47:40>(v10243)
  t890 = extract<39:32>(v10243)
  t891 = extract<31:24>(v10243)
  t892 = extract<23:16>(v10243)
  t893 = extract<15:8>(v10243)
  t894 = extract<63:56>(v10540)
  t895 = extract<55:48>(v10540)
  t896 = extract<47:40>(v10540)
  t897 = extract<39:32>(v10540)
  t898 = extract<31:24>(v10540)
  t899 = extract<23:16>(v10540)
  t900 = extract<15:8>(v10540)
  t901 = extract<63:56>(v10731)
  t902 = extract<55:48>(v10731)
  t903 = extract<47:40>(v10731)
  t904 = extract<39:32>(v10731)
  t905 = extract<31:24>(v10731)
  t906 = extract<23:16>(v10731)
  t907 = extract<15:8>(v10731)
  t908 = extract<63:56>(v10771)
  t909 = extract<55:48>(v10771)
  t910 = extract<47:40>(v10771)
  t911 = extract<39:32>(v10771)
  t912 = extract<31:24>(v10771)
  t913 = extract<23:16>(v10771)
  t914 = extract<15:8>(v10771)
  t915 = extract<63:56>(v10769)
  t916 = extract<55:48>(v10769)
  t917 = extract<47:40>(v10769)
  t918 = extract<39:32>(v10769)
  t919 = extract<31:24>(v10769)
  t920 = extract<23:16>(v10769)
  t921 = extract<15:8>(v10769)
  t922 = extract<7:0>(v10917)
  t923 = (0x2 * extract<7:0>(v10917))
  t924 = (0x3 * extract<7:0>(v10917))
  t925 = (0x4 * extract<7:0>(v10917))
  t926 = (0x5 * extract<7:0>(v10917))
  t927 = (0x6 * extract<7:0>(v10917))
  t928 = (0x7 * extract<7:0>(v10917))
  t929 = (0x8 * extract<7:0>(v10917))
  t930 = (0x9 * extract<7:0>(v10917))
  t931 = (0xa * extract<7:0>(v10917))
  t932 = (0xb * extract<7:0>(v10917))
  t933 = (0xc * extract<7:0>(v10917))
  t934 = (0xd * extract<7:0>(v10917))
  t935 = (0xe * extract<7:0>(v10917))
  t936 = (0xf * extract<7:0>(v10917))
  t937 = (0x10 * extract<7:0>(v10917))
  t938 = (0x11 * extract<7:0>(v10917))
  t939 = (0x12 * extract<7:0>(v10917))
  t940 = (0x13 * extract<7:0>(v10917))
  t941 = (0x14 * extract<7:0>(v10917))
  t942 = (0x15 * extract<7:0>(v10917))
  t943 = (0x16 * extract<7:0>(v10917))
  t944 = (0x17 * extract<7:0>(v10917))
  t945 = (0x18 * extract<7:0>(v10917))
  t946 = (0x19 * extract<7:0>(v10917))
  t947 = (0x1a * extract<7:0>(v10917))
  t948 = (0x1b * extract<7:0>(v10917))
  t949 = (0x1c * extract<7:0>(v10917))
  t950 = (0x1d * extract<7:0>(v10917))
  t951 = (0x1e * extract<7:0>(v10917))
  t952 = (0x1f * extract<7:0>(v10917))
  t953 = (0x20 * extract<7:0>(v10917))
  t954 = (0x21 * extract<7:0>(v10917))
  t955 = (0x22 * extract<7:0>(v10917))
  t956 = (0x23 * extract<7:0>(v10917))
  t957 = (0x24 * extract<7:0>(v10917))
  t958 = (0x25 * extract<7:0>(v10917))
  t959 = (0x26 * extract<7:0>(v10917))
  t960 = (0x27 * extract<7:0>(v10917))
  t961 = (0x28 * extract<7:0>(v10917))
  t962 = (0x29 * extract<7:0>(v10917))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423b4e65: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425e61cf: mov rbp, rsp
    rbp = v2770;

    // 0x1425e61d9: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1425e61e1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1425e623c: mov rdi, rcx
    rdi = v2869;

    // 0x1425e623f: mov rbx, rcx
    rbx = v2869;

    // 0x1425e624f: mov r9, rax
    r9 = v2856;

    // 0x1425e6252: mov r10, rax
    r10 = v2856;

    // 0x1425e6255: xor r9, r8
    r9 = v2900;

    // 0x1425e625c: mov rcx, r9
    rcx = v2913;

    // 0x1425e6263: mov rax, r9
    rax = v2913;

    // 0x1425e628b: mov r9, r10
    r9 = v2904;

    // 0x1425e628e: xor r9, r8
    r9 = v2963;

    // 0x1425e6295: mov rcx, r9
    rcx = v2974;

    // 0x1425e629c: mov rdi, r9
    rdi = v2974;

    // 0x1425e62ba: mov r9, r10
    r9 = v2904;

    // 0x1425e62bd: mov r11, r10
    r11 = v2904;

    // 0x1425e62c0: xor r9, r8
    r9 = v3021;

    // 0x1425e62c7: mov rcx, r9
    rcx = v3034;

    // 0x1425e62ce: mov r10, r9
    r10 = v3034;

    // 0x1425e6300: mov r9, r14
    r9 = v2792;

    // 0x1425e6306: mov r14, r9
    r14 = v3103;

    // 0x1425e630f: or r8, rcx
    r8 = v3065;

    // 0x1425e6327: mov r9, r11
    r9 = v3025;

    // 0x1425e632a: xor r9, r8
    r9 = v3151;

    // 0x1425e6331: mov rcx, r9
    rcx = v3162;

    // 0x1425e6338: mov r10, r9
    r10 = v3162;

    // 0x1425e637e: imul rsi, rcx
    rsi = v2944;

    // 0x1425e6392: mov rcx, rbx
    rcx = v2890;

    // 0x1425e6395: mov r14, rbx
    r14 = v2890;

    // 0x1425e63b6: mov r9, r11
    r9 = v3025;

    // 0x1425e63b9: xor r9, rdi
    r9 = v3323;

    // 0x1425e63c0: mov rcx, r9
    rcx = v3334;

    // 0x1425e63c7: mov rdx, r9
    rdx = v3334;

    // 0x1425e63ce: shr rdx, cl
    rdx = v3349;

    // 0x1425e63de: mov r10, r11
    r10 = v3025;

    // 0x1425e63e1: xor r10, r9
    r10 = v3370;

    // 0x1425e63e8: mov rcx, r10
    rcx = v3381;

    // 0x1425e63ef: mov rsi, r10
    rsi = v3381;

    // 0x1425e6411: mov r9, r11
    r9 = v3025;

    // 0x1425e6414: mov rbx, r11
    rbx = v3025;

    // 0x1425e641b: xor r9, rdi
    r9 = v3432;

    // 0x1425e6422: mov rcx, r9
    rcx = v3456;

    // 0x1425e6429: mov r10, r9
    r10 = v3456;

    // 0x1425e6440: mov r11, rcx
    r11 = v3487;

    // 0x1425e646f: imul rax, qword ptr [rbp - 0x38]
    rax = v3273;

    // 0x1425e6476: or rcx, r11
    rcx = v3494;

    // 0x1425e6486: mov r9, rbx
    r9 = v3436;

    // 0x1425e6489: xor r9, rdi
    r9 = v3576;

    // 0x1425e6490: mov rcx, r9
    rcx = v3587;

    // 0x1425e6497: mov r10, r9
    r10 = v3587;

    // 0x1425e64c9: mov rsi, rcx
    rsi = v3658;

    // 0x1425e64e7: mov rcx, r14
    rcx = v3292;

    // 0x1425e651b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1425e6526: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1425e6532: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1425e653e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1425e654a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1425e6556: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1425e6565: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1425e6574: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1425e6583: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1425e6592: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1425e65a1: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1425e65b8: imul r15, rsi
    r15 = v3315;

    // 0x1425e65bc: imul rcx, r11
    rcx = t1;

    // 0x1425e65c5: mov r11d, ecx
    r11 = t2;

    // 0x1425e65c8: and r11d, ebx
    r11 = t3;

    // 0x1425e65cb: lea esi, [rax + rcx]
    rsi = t4;

    // 0x1425e65ce: and esi, ebx
    rsi = t5;

    // 0x1425e65d0: mov rdx, rax
    rdx = v3893;

    // 0x1425e65d7: mov r14, rcx
    r14 = v3899;

    // 0x1425e65da: shr r14, 0x18
    r14 = t6;

    // 0x1425e65de: mov r10d, r14d
    r10 = t7;

    // 0x1425e65e1: and r10d, ebx
    r10 = t8;

    // 0x1425e65f4: add r14d, edx
    r14 = t9;

    // 0x1425e65f7: mov r11d, r14d
    r11 = t9;

    // 0x1425e65fa: shl r14, 0x18
    r14 = t10;

    // 0x1425e65fe: or rsi, r14
    rsi = t11;

    // 0x1425e6605: shr rcx, 0x30
    rcx = t12;

    // 0x1425e6609: add ecx, eax
    rcx = t13;

    // 0x1425e660b: and r11d, r13d
    r11 = t14;

    // 0x1425e6629: add r10d, ecx
    r10 = t13;

    // 0x1425e662c: shl r10, 0x30
    r10 = t15;

    // 0x1425e663a: and rsi, rax
    rsi = t16;

    // 0x1425e663d: or rsi, r10
    rsi = t17;

    // 0x1425e664a: mov rdx, rsi
    rdx = v4110;

    // 0x1425e664d: mov r11, rsi
    r11 = v4110;

    // 0x1425e6650: xor rdx, rax
    rdx = t18;

    // 0x1425e6653: imul rdx, rax
    rdx = t19;

    // 0x1425e6657: mov rcx, rdx
    rcx = v4130;

    // 0x1425e665a: shr rcx, 0x3c
    rcx = t20;

    // 0x1425e665e: mov rsi, rdx
    rsi = v4130;

    // 0x1425e6661: shr rsi, 0x20
    rsi = t21;

    // 0x1425e6665: shr rsi, cl
    rsi = t22;

    // 0x1425e6668: xor rsi, rdx
    rsi = t23;

    // 0x1425e666b: imul rsi, rax
    rsi = t24;

    // 0x1425e6679: mov r10, r11
    r10 = v4121;

    // 0x1425e667c: xor r10, rax
    r10 = t25;

    // 0x1425e667f: imul r10, rax
    r10 = t26;

    // 0x1425e6683: mov rcx, r10
    rcx = v4181;

    // 0x1425e6686: shr rcx, 0x3c
    rcx = t27;

    // 0x1425e668a: mov rdx, r10
    rdx = v4181;

    // 0x1425e668d: shr rdx, 0x20
    rdx = t28;

    // 0x1425e6691: shr rdx, cl
    rdx = t29;

    // 0x1425e6694: xor rdx, r10
    rdx = t30;

    // 0x1425e6697: imul rdx, rax
    rdx = t31;

    // 0x1425e669b: xor rdx, rsi
    rdx = t32;

    // 0x1425e66a8: mov rax, r11
    rax = v4121;

    // 0x1425e66b2: xor r11, r10
    r11 = t33;

    // 0x1425e66b5: imul r11, r10
    r11 = t34;

    // 0x1425e66b9: mov rcx, r11
    rcx = v4250;

    // 0x1425e66bc: shr rcx, 0x3c
    rcx = t35;

    // 0x1425e66c0: mov rbx, r11
    rbx = v4250;

    // 0x1425e66c3: shr rbx, 0x20
    rbx = t36;

    // 0x1425e66c7: shr rbx, cl
    rbx = t37;

    // 0x1425e66d4: xor rcx, rdx
    rcx = t38;

    // 0x1425e66d7: mov r14, rcx
    r14 = v4281;

    // 0x1425e66de: xor rbx, r11
    rbx = t39;

    // 0x1425e66e1: imul rbx, r10
    rbx = t40;

    // 0x1425e66e5: xor rbx, rsi
    rbx = t41;

    // 0x1425e66fb: xor r10, rbx
    r10 = t42;

    // 0x1425e66fe: sete cl
    rcx = t43;

    // 0x1425e670f: mov r11, rax
    r11 = v4230;

    // 0x1425e6712: xor r11, rdx
    r11 = t44;

    // 0x1425e6715: imul r11, rdx
    r11 = t45;

    // 0x1425e6719: mov rcx, r11
    rcx = v4370;

    // 0x1425e671c: shr rcx, 0x3c
    rcx = t46;

    // 0x1425e6720: mov rbx, r11
    rbx = v4370;

    // 0x1425e6723: shr rbx, 0x20
    rbx = t47;

    // 0x1425e6727: shr rbx, cl
    rbx = t48;

    // 0x1425e672a: xor rbx, r11
    rbx = t49;

    // 0x1425e672d: imul rbx, rdx
    rbx = t50;

    // 0x1425e6731: xor rbx, rsi
    rbx = t51;

    // 0x1425e6740: xor rcx, rbx
    rcx = t52;

    // 0x1425e674a: setne al
    rax = t53;

    // 0x1425e6756: or r10, r14
    r10 = t54;

    // 0x1425e6759: setne cl
    rcx = t55;

    // 0x1425e675c: mov r10, rcx
    r10 = v4471;

    // 0x1425e6779: or rax, qword ptr [rbp - 0x70]
    rax = t56;

    // 0x1425e677d: or rax, r10
    rax = t57;

    // 0x1425e6787: imul r9, rax
    r9 = t58;

    // 0x1425e678b: add rcx, r9
    rcx = t59;

    // 0x1425e678e: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x1425e6798: mov r13, qword ptr [rbp - 0x38]
    r13 = v2843;

    // 0x1425e679c: imul rcx, r13
    rcx = v4541;

    // 0x1425e67a0: add r8, rcx
    r8 = t60;

    // 0x1425e67c2: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2794;

    // 0x1425e67d3: mov r8, rcx
    r8 = v4609;

    // 0x1425e67e6: imul r9, r13
    r9 = v4629;

    // 0x1425e67fa: mov rax, qword ptr [rbp - 0x58]
    rax = v3800;

    // 0x1425e67fe: mov r8, rax
    r8 = v4659;

    // 0x1425e6801: and r8, r9
    r8 = t61;

    // 0x1425e6804: add r8, r8
    r8 = t62;

    // 0x1425e6811: add r10, rax
    r10 = t63;

    // 0x1425e6814: mov r11, r10
    r11 = v4680;

    // 0x1425e6817: sub r10, r8
    r10 = t64;

    // 0x1425e6824: mov rdi, rax
    rdi = v4659;

    // 0x1425e6827: and rdi, r15
    rdi = t65;

    // 0x1425e682a: and r11, r15
    r11 = t66;

    // 0x1425e682d: mov r14, rax
    r14 = v4659;

    // 0x1425e6830: shr r14, 0x22
    r14 = t67;

    // 0x1425e6838: mov rdx, rax
    rdx = v4659;

    // 0x1425e683b: shr rdx, 0x21
    rdx = t68;

    // 0x1425e6843: mov ebx, edx
    rbx = t69;

    // 0x1425e6845: and ebx, 0x3c9f8d53
    rbx = t70;

    // 0x1425e6852: adc r14d, 0
    r14 = t71;

    // 0x1425e6856: and r10, r15
    r10 = t72;

    // 0x1425e685c: sbb r14d, ebx
    r14 = t73;

    // 0x1425e685f: add r14d, 0x1e4fc6a9
    r14 = t74;

    // 0x1425e6866: shl r14, 0x22
    r14 = t75;

    // 0x1425e686a: or r14, r10
    r14 = t76;

    // 0x1425e6885: mov rdx, r12
    rdx = v4598;

    // 0x1425e688b: mov rsi, rcx
    rsi = v4609;

    // 0x1425e68a2: imul r11, r13
    r11 = v4889;

    // 0x1425e68a6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x1425e68ba: and r11, rax
    r11 = t77;

    // 0x1425e68bd: add r11, r11
    r11 = t78;

    // 0x1425e68ca: lea rbx, [rax + rsi]
    rbx = t79;

    // 0x1425e68ce: add rbx, 0x6f31b4c3
    rbx = t80;

    // 0x1425e68d5: mov r14, rbx
    r14 = v4940;

    // 0x1425e68d8: sub rbx, r11
    rbx = t81;

    // 0x1425e68db: mov rax, r15
    rax = v4698;

    // 0x1425e68de: and r14, r15
    r14 = t82;

    // 0x1425e68e1: mov r12, qword ptr [rbp - 0x20]
    r12 = v4738;

    // 0x1425e68e5: mov r11d, r12d
    r11 = t83;

    // 0x1425e68e8: and r11d, 0xe3b7704
    r11 = t84;

    // 0x1425e68ef: and rbx, r15
    rbx = t85;

    // 0x1425e68f8: seta r15b
    r15 = t86;

    // 0x1425e68fc: or r15d, r11d
    r15 = t87;

    // 0x1425e6902: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4718;

    // 0x1425e6906: mov r11d, edi
    r11 = t88;

    // 0x1425e6909: adc r11d, 0
    r11 = t89;

    // 0x1425e690d: sub r11d, r15d
    r11 = t90;

    // 0x1425e6910: add r11d, 0x71dbb82
    r11 = t91;

    // 0x1425e6917: shl r11, 0x22
    r11 = t92;

    // 0x1425e691b: or r11, rbx
    r11 = t93;

    // 0x1425e6939: mov r11, rcx
    r11 = v4609;

    // 0x1425e694c: imul rbx, r13
    rbx = v5100;

    // 0x1425e6956: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3800;

    // 0x1425e695a: mov r11d, esi
    r11 = t94;

    // 0x1425e695d: and r11d, 0x8fc3be3
    r11 = t95;

    // 0x1425e6964: add r11d, r11d
    r11 = t96;

    // 0x1425e696c: lea r14, [rsi + rbx]
    r14 = t97;

    // 0x1425e6970: mov r15, r14
    r15 = v5152;

    // 0x1425e6973: sub r14, r11
    r14 = t98;

    // 0x1425e6976: and r15, rax
    r15 = t99;

    // 0x1425e6979: mov r11d, r12d
    r11 = t100;

    // 0x1425e697c: mov rcx, r12
    rcx = v4967;

    // 0x1425e697f: and r11d, 0x7da15f6
    r11 = t101;

    // 0x1425e6986: and r14, rax
    r14 = t102;

    // 0x1425e698f: seta r12b
    r12 = t103;

    // 0x1425e6993: or r12d, r11d
    r12 = t104;

    // 0x1425e6999: mov r11d, edi
    r11 = t105;

    // 0x1425e699c: adc r11d, 0
    r11 = t106;

    // 0x1425e69a0: sub r11d, r12d
    r11 = t107;

    // 0x1425e69a3: add r11d, 0x3ed0afb
    r11 = t108;

    // 0x1425e69aa: shl r11, 0x22
    r11 = t109;

    // 0x1425e69ae: or r11, r14
    r11 = t110;

    // 0x1425e69be: mov r14, qword ptr [rbp - 0x60]
    r14 = v4609;

    // 0x1425e69d2: imul r15, r13
    r15 = v5289;

    // 0x1425e69e3: and r9, rsi
    r9 = t111;

    // 0x1425e69e6: add r9, r9
    r9 = t112;

    // 0x1425e69f3: lea r14, [rsi + rdi]
    r14 = t113;

    // 0x1425e69f7: mov rax, rsi
    rax = v5128;

    // 0x1425e69fa: mov r15, r14
    r15 = v5342;

    // 0x1425e69fd: sub r14, r9
    r14 = t114;

    // 0x1425e6a0a: and r15, rsi
    r15 = t115;

    // 0x1425e6a0d: mov r9d, ecx
    r9 = t116;

    // 0x1425e6a10: and r9d, 0x1ff63a3e
    r9 = t117;

    // 0x1425e6a17: and r14, rsi
    r14 = t118;

    // 0x1425e6a20: seta r12b
    r12 = t119;

    // 0x1425e6a24: or r12d, r9d
    r12 = t120;

    // 0x1425e6a27: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4702;

    // 0x1425e6a2e: mov r8, qword ptr [rbp - 0x40]
    r8 = v4718;

    // 0x1425e6a32: mov r9d, r8d
    r9 = t121;

    // 0x1425e6a35: adc r9d, 0
    r9 = t122;

    // 0x1425e6a47: sub r9d, r12d
    r9 = t123;

    // 0x1425e6a4a: add r9d, 0x2ffb1d1f
    r9 = t124;

    // 0x1425e6a51: shl r9, 0x22
    r9 = t125;

    // 0x1425e6a55: or r9, r14
    r9 = t126;

    // 0x1425e6a70: mov rdi, rdx
    rdi = v4857;

    // 0x1425e6a76: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4609;

    // 0x1425e6a7a: mov r9, rcx
    r9 = v5501;

    // 0x1425e6a8d: mov r12, r13
    r12 = v4567;

    // 0x1425e6a90: imul r11, r13
    r11 = v5515;

    // 0x1425e6a94: mov r13, qword ptr [rbp - 0x10]
    r13 = v2792;

    // 0x1425e6aa8: mov r11, rax
    r11 = v5344;

    // 0x1425e6aab: and r11, r9
    r11 = t127;

    // 0x1425e6aae: add r11, r11
    r11 = t128;

    // 0x1425e6ab1: add r9, rax
    r9 = t129;

    // 0x1425e6ab4: mov rbx, r9
    rbx = v5566;

    // 0x1425e6ab7: sub r9, r11
    r9 = t130;

    // 0x1425e6ac4: and rbx, rdx
    rbx = t131;

    // 0x1425e6ac7: mov r15, qword ptr [rbp - 0x20]
    r15 = v4738;

    // 0x1425e6acb: mov r11d, r15d
    r11 = t132;

    // 0x1425e6ace: and r11d, 0x344a4f20
    r11 = t133;

    // 0x1425e6ad5: and r9, rdx
    r9 = t134;

    // 0x1425e6ade: seta r14b
    r14 = t135;

    // 0x1425e6ae2: or r14d, r11d
    r14 = t136;

    // 0x1425e6ae8: mov rdx, rsi
    rdx = v5408;

    // 0x1425e6aeb: mov ebx, r8d
    rbx = t137;

    // 0x1425e6aee: adc ebx, 0
    rbx = t138;

    // 0x1425e6af1: sub ebx, r14d
    rbx = t139;

    // 0x1425e6af4: add ebx, 0x1a252790
    rbx = t140;

    // 0x1425e6afa: shl rbx, 0x22
    rbx = t141;

    // 0x1425e6afe: or rbx, r9
    rbx = t142;

    // 0x1425e6b1e: imul r11, r12
    r11 = v5711;

    // 0x1425e6b32: and r11, rax
    r11 = t143;

    // 0x1425e6b35: add r11, r11
    r11 = t144;

    // 0x1425e6b42: add rcx, rax
    rcx = t145;

    // 0x1425e6b45: add rcx, 0x633e7d1b
    rcx = t146;

    // 0x1425e6b4c: mov rsi, rcx
    rsi = v5766;

    // 0x1425e6b4f: sub rcx, r11
    rcx = t147;

    // 0x1425e6b5c: and rsi, rax
    rsi = t148;

    // 0x1425e6b5f: mov r11d, r15d
    r11 = t149;

    // 0x1425e6b62: and r11d, 0x2c484aee
    r11 = t150;

    // 0x1425e6b69: and rcx, rax
    rcx = t151;

    // 0x1425e6b72: seta r14b
    r14 = t152;

    // 0x1425e6b76: or r14d, r11d
    r14 = t153;

    // 0x1425e6b7c: mov r11d, r8d
    r11 = t154;

    // 0x1425e6b7f: adc r11d, 0
    r11 = t155;

    // 0x1425e6b91: sub r11d, r14d
    r11 = t156;

    // 0x1425e6b94: add r11d, 0x36242577
    r11 = t157;

    // 0x1425e6b9b: shl r11, 0x22
    r11 = t158;

    // 0x1425e6b9f: or r11, rcx
    r11 = t159;

    // 0x1425e6baf: mov r13, rdi
    r13 = v5492;

    // 0x1425e6bb2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2890;

    // 0x1425e6bb6: mov rcx, rdx
    rcx = v5912;

    // 0x1425e6bd3: mov rax, qword ptr [rbp - 0xb8]
    rax = v4583;

    // 0x1425e6bda: mov rbx, rax
    rbx = v5936;

    // 0x1425e6bdd: xor rbx, r15
    rbx = v5934;

    // 0x1425e6be4: mov rcx, rbx
    rcx = v5947;

    // 0x1425e6beb: mov r14, rbx
    r14 = v5947;

    // 0x1425e6c02: mov rbx, rax
    rbx = v5936;

    // 0x1425e6c05: mov rsi, rax
    rsi = v5936;

    // 0x1425e6c08: xor rbx, r12
    rbx = v5983;

    // 0x1425e6c0f: mov rcx, rbx
    rcx = v5996;

    // 0x1425e6c16: mov rax, rbx
    rax = v5996;

    // 0x1425e6c49: mov r14, rsi
    r14 = v5987;

    // 0x1425e6c4c: xor r14, rbx
    r14 = v6060;

    // 0x1425e6c53: mov rcx, r14
    rcx = v6071;

    // 0x1425e6c5a: mov r12, r14
    r12 = v6071;

    // 0x1425e6c82: or rcx, r15
    rcx = v6049;

    // 0x1425e6c93: mov r15, rsi
    r15 = v5987;

    // 0x1425e6c96: xor r15, rbx
    r15 = v6147;

    // 0x1425e6c9d: mov rcx, r15
    rcx = v6158;

    // 0x1425e6ca4: mov r12, r15
    r12 = v6158;

    // 0x1425e6cf1: mov r11, rdi
    r11 = v6241;

    // 0x1425e6cf4: mov r10, qword ptr [rbp - 0x90]
    r10 = v4519;

    // 0x1425e6cfb: or r11, r10
    r11 = t160;

    // 0x1425e6cfe: imul r8, r11
    r8 = t161;

    // 0x1425e6d02: add rcx, r8
    rcx = t162;

    // 0x1425e6d19: mov rax, rdx
    rax = v5912;

    // 0x1425e6d40: mov rax, rsi
    rax = v6291;

    // 0x1425e6d53: imul r11, rdx
    r11 = t163;

    // 0x1425e6d57: add rbx, r11
    rbx = t164;

    // 0x1425e6d5a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2843;

    // 0x1425e6d5e: imul rbx, r15
    rbx = v6373;

    // 0x1425e6d62: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x1425e6d69: add r9, rbx
    r9 = t165;

    // 0x1425e6d6c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3800;

    // 0x1425e6d70: mov eax, edx
    rax = t166;

    // 0x1425e6d72: and eax, 0xab367c33
    rax = t167;

    // 0x1425e6d77: add rax, rax
    rax = t168;

    // 0x1425e6d80: lea r11, [rdx + r8]
    r11 = t169;

    // 0x1425e6d84: add r11, 0x152cc9ca
    r11 = t170;

    // 0x1425e6d8b: mov rbx, r11
    rbx = v6430;

    // 0x1425e6d8e: sub r11, rax
    r11 = t171;

    // 0x1425e6d91: imul rcx, r15
    rcx = v6281;

    // 0x1425e6d9f: and rbx, rdx
    rbx = t172;

    // 0x1425e6da2: mov rax, qword ptr [rbp - 0x20]
    rax = v4738;

    // 0x1425e6da6: and eax, 0x16dfa9c
    rax = t173;

    // 0x1425e6dab: and r11, rdx
    r11 = t174;

    // 0x1425e6db4: seta r14b
    r14 = t175;

    // 0x1425e6db8: or r14d, eax
    r14 = t176;

    // 0x1425e6dbf: mov rax, qword ptr [rbp - 0x40]
    rax = v4718;

    // 0x1425e6dc3: adc eax, 0
    rax = t177;

    // 0x1425e6dc6: sub eax, r14d
    rax = t178;

    // 0x1425e6dc9: add eax, 0x20b6fd4e
    rax = t179;

    // 0x1425e6dce: shl rax, 0x22
    rax = t180;

    // 0x1425e6dd2: or rax, r11
    rax = t181;

    // 0x1425e6de2: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3813;

    // 0x1425e6dec: sub r8, rax
    r8 = t182;

    // 0x1425e6df9: add r11, r8
    r11 = t183;

    // 0x1425e6dfc: imul r11, r15
    r11 = v6583;

    // 0x1425e6e00: add r11, rax
    r11 = t184;

    // 0x1425e6e44: mov rcx, r8
    rcx = v6640;

    // 0x1425e6e4c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4281;

    // 0x1425e6e57: sete bl
    rbx = t185;

    // 0x1425e6e5a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4346;

    // 0x1425e6e5e: and edx, ebx
    rdx = t186;

    // 0x1425e6e64: and edi, edx
    rdi = t187;

    // 0x1425e6e6a: or r10, rdi
    r10 = t188;

    // 0x1425e6e6d: imul r10, rax
    r10 = t189;

    // 0x1425e6e71: add r10, rcx
    r10 = t190;

    // 0x1425e6e74: imul r10, r15
    r10 = v6756;

    // 0x1425e6e7c: mov r10, r12
    r10 = v6603;

    // 0x1425e6e8c: mov r15, r13
    r15 = v5910;

    // 0x1425e6e8f: mov rcx, r8
    rcx = v6640;

    // 0x1425e6e95: mov r12, r14
    r12 = v6563;

    // 0x1425e6e98: mov rdi, rcx
    rdi = v6785;

    // 0x1425e6e9b: mov r13, rcx
    r13 = v6785;

    // 0x1425e6eab: mov r11, rax
    r11 = v6768;

    // 0x1425e6eae: xor r11, r8
    r11 = v6807;

    // 0x1425e6eb5: mov rcx, r11
    rcx = v6818;

    // 0x1425e6ebc: mov r9, r11
    r9 = v6818;

    // 0x1425e6ee4: mov r11, rax
    r11 = v6768;

    // 0x1425e6ee7: xor r11, r8
    r11 = v6868;

    // 0x1425e6eee: mov rcx, r11
    rcx = v6879;

    // 0x1425e6ef5: mov rdi, r11
    rdi = v6879;

    // 0x1425e6f20: mov rbx, rax
    rbx = v6768;

    // 0x1425e6f23: xor rbx, r11
    rbx = v6935;

    // 0x1425e6f2a: mov rcx, rbx
    rcx = v6946;

    // 0x1425e6f31: mov r9, rbx
    r9 = v6946;

    // 0x1425e6f4f: mov rbx, rax
    rbx = v6768;

    // 0x1425e6f52: xor rbx, r11
    rbx = v6993;

    // 0x1425e6f59: mov rcx, rbx
    rcx = v7004;

    // 0x1425e6f60: mov r14, rbx
    r14 = v7004;

    // 0x1425e6f67: shr r14, cl
    r14 = v7019;

    // 0x1425e6fa1: mov r8, rax
    r8 = v6768;

    // 0x1425e6fa8: mov r9, rax
    r9 = v6768;

    // 0x1425e6fd9: mov rdi, rax
    rdi = v6768;

    // 0x1425e6fff: mov rax, qword ptr [rbp - 0x18]
    rax = v6727;

    // 0x1425e7003: or rax, qword ptr [rbp - 0x70]
    rax = t191;

    // 0x1425e700e: mov r8, qword ptr [rbp - 0x30]
    r8 = v6708;

    // 0x1425e7012: or r8, rcx
    r8 = v7277;

    // 0x1425e7015: mov rdi, r8
    rdi = v7279;

    // 0x1425e7018: imul rdi, rdx
    rdi = t192;

    // 0x1425e7020: mov r9, rcx
    r9 = v7275;

    // 0x1425e7023: sub rdx, rdi
    rdx = t193;

    // 0x1425e702c: add rsi, rdi
    rsi = t194;

    // 0x1425e7039: add rdi, rsi
    rdi = t195;

    // 0x1425e703c: imul rdx, rax
    rdx = t196;

    // 0x1425e7040: mov rsi, rax
    rsi = v7261;

    // 0x1425e7043: add rdi, rdx
    rdi = t197;

    // 0x1425e7046: mov rbx, rdi
    rbx = v7346;

    // 0x1425e7053: mov rdi, r15
    rdi = v6781;

    // 0x1425e706c: mov rcx, r8
    rcx = v7279;

    // 0x1425e706f: imul rcx, rdx
    rcx = t198;

    // 0x1425e7073: mov r10, r9
    r10 = v7296;

    // 0x1425e707a: sub rdx, rcx
    rdx = t199;

    // 0x1425e707d: add rax, rcx
    rax = t200;

    // 0x1425e708a: add rcx, rax
    rcx = t201;

    // 0x1425e708d: imul rdx, rsi
    rdx = t202;

    // 0x1425e7095: add rcx, rdx
    rcx = t203;

    // 0x1425e7098: mov r12, rcx
    r12 = v7446;

    // 0x1425e70a8: mov rax, qword ptr [rbp - 0x68]
    rax = v2890;

    // 0x1425e70c0: mov rax, r8
    rax = v7279;

    // 0x1425e70c3: imul rax, rdx
    rax = t204;

    // 0x1425e70d2: sub rdx, rax
    rdx = t205;

    // 0x1425e70d5: add rcx, rax
    rcx = t206;

    // 0x1425e70e2: add rax, rcx
    rax = t207;

    // 0x1425e70e5: imul rdx, rsi
    rdx = t208;

    // 0x1425e70f3: mov r13, qword ptr [rbp - 0x58]
    r13 = v3800;

    // 0x1425e70f7: mov r14, r13
    r14 = v7546;

    // 0x1425e70fa: xor r14, r9
    r14 = t209;

    // 0x1425e70fd: imul r14, r9
    r14 = t210;

    // 0x1425e7101: mov rcx, r14
    rcx = v7557;

    // 0x1425e7104: shr rcx, 0x3c
    rcx = t211;

    // 0x1425e7108: mov r11, r14
    r11 = v7557;

    // 0x1425e710b: shr r11, 0x20
    r11 = t212;

    // 0x1425e710f: shr r11, cl
    r11 = t213;

    // 0x1425e7112: add rax, rdx
    rax = t214;

    // 0x1425e7115: xor r11, r14
    r11 = t215;

    // 0x1425e7118: imul r11, r9
    r11 = t216;

    // 0x1425e7126: mov r9, r13
    r9 = v7546;

    // 0x1425e7129: xor r9, rdx
    r9 = t217;

    // 0x1425e712c: imul r9, rdx
    r9 = t218;

    // 0x1425e7130: mov rcx, r9
    rcx = v7616;

    // 0x1425e7133: shr rcx, 0x3c
    rcx = t219;

    // 0x1425e7137: mov r14, r9
    r14 = v7616;

    // 0x1425e713a: shr r14, 0x20
    r14 = t220;

    // 0x1425e713e: shr r14, cl
    r14 = t221;

    // 0x1425e7141: xor r14, r9
    r14 = t222;

    // 0x1425e7144: imul r14, rdx
    r14 = t223;

    // 0x1425e7148: xor r14, r11
    r14 = t224;

    // 0x1425e7155: xor rcx, r14
    rcx = t225;

    // 0x1425e7158: mov rsi, rcx
    rsi = v7665;

    // 0x1425e716c: mov r9, r13
    r9 = v7546;

    // 0x1425e716f: xor r9, rdx
    r9 = t226;

    // 0x1425e7172: imul r9, rdx
    r9 = t227;

    // 0x1425e7176: mov rcx, r9
    rcx = v7696;

    // 0x1425e7179: shr rcx, 0x3c
    rcx = t228;

    // 0x1425e717d: mov r14, r9
    r14 = v7696;

    // 0x1425e7180: shr r14, 0x20
    r14 = t229;

    // 0x1425e7184: shr r14, cl
    r14 = t230;

    // 0x1425e7187: xor r14, r9
    r14 = t231;

    // 0x1425e718a: imul r14, rdx
    r14 = t232;

    // 0x1425e718e: xor r14, r11
    r14 = t233;

    // 0x1425e719b: xor r9, r14
    r9 = t234;

    // 0x1425e71a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2843;

    // 0x1425e71a9: imul rbx, rcx
    rbx = v7354;

    // 0x1425e71b1: imul r12, rcx
    r12 = v7454;

    // 0x1425e71b9: imul rax, rcx
    rax = v7586;

    // 0x1425e71bd: mov rbx, rcx
    rbx = v7763;

    // 0x1425e71c2: mov rcx, r9
    rcx = v7745;

    // 0x1425e71c5: or rcx, rsi
    rcx = t235;

    // 0x1425e71c8: sete dl
    rdx = t236;

    // 0x1425e71d5: mov r14, r13
    r14 = v7546;

    // 0x1425e71d8: xor r14, r9
    r14 = t237;

    // 0x1425e71db: imul r14, r9
    r14 = t238;

    // 0x1425e71df: mov rcx, r14
    rcx = v7830;

    // 0x1425e71e2: shr rcx, 0x3c
    rcx = t239;

    // 0x1425e71e6: mov r15, r14
    r15 = v7830;

    // 0x1425e71e9: shr r15, 0x20
    r15 = t240;

    // 0x1425e71ed: shr r15, cl
    r15 = t241;

    // 0x1425e71f0: xor r15, r14
    r15 = t242;

    // 0x1425e71f3: imul r15, r9
    r15 = t243;

    // 0x1425e71f7: xor r15, r11
    r15 = t244;

    // 0x1425e7206: xor rsi, r15
    rsi = t245;

    // 0x1425e7210: sete cl
    rcx = t246;

    // 0x1425e7213: mov rsi, rcx
    rsi = v7904;

    // 0x1425e7220: mov r12, qword ptr [rbp - 0x50]
    r12 = v3025;

    // 0x1425e7224: mov r15, r12
    r15 = v7910;

    // 0x1425e7227: xor r15, r14
    r15 = v7908;

    // 0x1425e722e: mov rcx, r15
    rcx = v7921;

    // 0x1425e7235: mov r9, r15
    r9 = v7921;

    // 0x1425e723f: and esi, edx
    rsi = t247;

    // 0x1425e7256: mov r14, r12
    r14 = v7910;

    // 0x1425e7259: xor r14, rdx
    r14 = v7980;

    // 0x1425e7260: mov rcx, r14
    rcx = v7991;

    // 0x1425e7267: mov r15, r14
    r15 = v7991;

    // 0x1425e7288: mov r9, rcx
    r9 = v8040;

    // 0x1425e728f: mov r14, rsi
    r14 = v7951;

    // 0x1425e7292: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4583;

    // 0x1425e72c1: add r15, rcx
    r15 = v8081;

    // 0x1425e72c4: mov rcx, r9
    rcx = v8047;

    // 0x1425e72d8: mov r9, rdx
    r9 = v8109;

    // 0x1425e72e8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6321;

    // 0x1425e72ef: imul r8, rcx
    r8 = t248;

    // 0x1425e72f7: sub rcx, r8
    rcx = t249;

    // 0x1425e72fa: mov r10, rcx
    r10 = v8138;

    // 0x1425e72fd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6291;

    // 0x1425e7307: add rcx, r8
    rcx = t250;

    // 0x1425e730a: mov rsi, rcx
    rsi = v8158;

    // 0x1425e7317: add rcx, rsi
    rcx = t251;

    // 0x1425e731a: imul r10, qword ptr [rbp - 0x18]
    r10 = t252;

    // 0x1425e731f: add rcx, r10
    rcx = t253;

    // 0x1425e7326: imul rcx, rbx
    rcx = v8182;

    // 0x1425e732a: add rdx, rcx
    rdx = t254;

    // 0x1425e732d: mov esi, r13d
    rsi = t255;

    // 0x1425e7330: and esi, 0x9609b269
    rsi = t256;

    // 0x1425e7336: add rsi, rsi
    rsi = t257;

    // 0x1425e733f: lea rcx, [r12 + r13]
    rcx = t258;

    // 0x1425e7343: mov r8, rcx
    r8 = v8231;

    // 0x1425e7346: sub rcx, rsi
    rcx = t259;

    // 0x1425e7353: and r8, rsi
    r8 = t260;

    // 0x1425e7356: and rcx, rsi
    rcx = t261;

    // 0x1425e735d: mov r14, qword ptr [rbp - 0x80]
    r14 = v7765;

    // 0x1425e7369: add r9, r15
    r9 = v8093;

    // 0x1425e737b: sub r15, r9
    r15 = v8093;

    // 0x1425e7382: mov r9, qword ptr [rbp - 0x48]
    r9 = v7780;

    // 0x1425e738a: mov r14, rsi
    r14 = v8259;

    // 0x1425e738d: add r9, r15
    r9 = v8299;

    // 0x1425e7394: mov r9, qword ptr [rbp - 0x20]
    r9 = v4738;

    // 0x1425e7398: and r9d, 0x34bf8db2
    r9 = t262;

    // 0x1425e73a4: seta sil
    rsi = t263;

    // 0x1425e73a8: or esi, r9d
    rsi = t264;

    // 0x1425e73b2: mov rax, qword ptr [rbp - 0x40]
    rax = v4718;

    // 0x1425e73b6: adc eax, 0
    rax = t265;

    // 0x1425e73b9: sub eax, esi
    rax = t266;

    // 0x1425e73bb: add eax, 0x3a5fc6d9
    rax = t267;

    // 0x1425e73c0: shl rax, 0x22
    rax = t268;

    // 0x1425e73c4: or rax, rcx
    rax = t269;

    // 0x1425e73c7: mov rcx, rax
    rcx = v8424;

    // 0x1425e73e2: sub rax, rcx
    rax = t270;

    // 0x1425e73ef: add rsi, rax
    rsi = t271;

    // 0x1425e73f2: imul rsi, rbx
    rsi = v8471;

    // 0x1425e73f6: mov r15, rbx
    r15 = v7799;

    // 0x1425e73f9: add rsi, rcx
    rsi = t272;

    // 0x1425e7406: xor r13, rax
    r13 = t273;

    // 0x1425e7409: imul r13, rax
    r13 = t274;

    // 0x1425e740d: mov rcx, r13
    rcx = v8502;

    // 0x1425e7410: shr rcx, 0x3c
    rcx = t275;

    // 0x1425e7414: mov r8, r13
    r8 = v8502;

    // 0x1425e7417: shr r8, 0x20
    r8 = t276;

    // 0x1425e741b: shr r8, cl
    r8 = t277;

    // 0x1425e742c: xor r8, r13
    r8 = t278;

    // 0x1425e742f: imul r8, rax
    r8 = t279;

    // 0x1425e7433: xor r8, r11
    r8 = t280;

    // 0x1425e7436: mov r11, r8
    r11 = v8555;

    // 0x1425e744a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3025;

    // 0x1425e744e: xor rsi, rax
    rsi = v8575;

    // 0x1425e7455: mov rcx, rsi
    rcx = v8586;

    // 0x1425e745c: mov rdx, rsi
    rdx = v8586;

    // 0x1425e7492: mov rdi, r9
    rdi = v8386;

    // 0x1425e7495: xor rdi, rsi
    rdi = v8654;

    // 0x1425e749c: mov rcx, rdi
    rcx = v8665;

    // 0x1425e74a3: mov rdx, rdi
    rdx = v8665;

    // 0x1425e74b7: mov r14, r9
    r14 = v8386;

    // 0x1425e74ba: xor r9, r8
    r9 = v8694;

    // 0x1425e74c1: mov rcx, r9
    rcx = v8705;

    // 0x1425e74c8: mov rax, r9
    rax = v8705;

    // 0x1425e74fa: mov r8, r14
    r8 = v8696;

    // 0x1425e7504: mov rsi, r14
    rsi = v8696;

    // 0x1425e7507: xor rsi, rdx
    rsi = v8772;

    // 0x1425e750e: mov rcx, rsi
    rcx = v8796;

    // 0x1425e7515: mov rdi, rsi
    rdi = v8796;

    // 0x1425e7530: add rsi, r11
    rsi = t281;

    // 0x1425e7533: imul rsi, qword ptr [rbp - 0x28]
    rsi = t282;

    // 0x1425e7538: sub r13, rsi
    r13 = t283;

    // 0x1425e753b: imul r13, qword ptr [rbp - 0xc8]
    r13 = v8850;

    // 0x1425e7564: xor r8, rdi
    r8 = v8887;

    // 0x1425e756b: mov rcx, r8
    rcx = v8896;

    // 0x1425e7572: mov r10, r8
    r10 = v8896;

    // 0x1425e75aa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4121;

    // 0x1425e75b1: xor rdi, rdx
    rdi = t284;

    // 0x1425e75b4: imul rdi, rdx
    rdi = t285;

    // 0x1425e75b8: mov rcx, rdi
    rcx = v8986;

    // 0x1425e75bb: shr rcx, 0x3c
    rcx = t286;

    // 0x1425e75bf: mov rax, rdi
    rax = v8986;

    // 0x1425e75c2: shr rax, 0x20
    rax = t287;

    // 0x1425e75c6: shr rax, cl
    rax = t288;

    // 0x1425e75c9: add r13, rsi
    r13 = t289;

    // 0x1425e75cc: xor rax, rdi
    rax = t290;

    // 0x1425e75cf: imul rax, rdx
    rax = t291;

    // 0x1425e75d3: xor rax, qword ptr [rbp - 0xa8]
    rax = t292;

    // 0x1425e75da: mov rbx, r15
    rbx = v8483;

    // 0x1425e75dd: mov rcx, r8
    rcx = v8973;

    // 0x1425e75f0: mov rdi, r8
    rdi = v9063;

    // 0x1425e75f3: sub rdi, r13
    rdi = t293;

    // 0x1425e75f6: imul rdi, rcx
    rdi = v9067;

    // 0x1425e75fa: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7296;

    // 0x1425e7603: mov r10, r15
    r10 = v8483;

    // 0x1425e760a: lea rcx, [rdi + r13]
    rcx = t294;

    // 0x1425e7618: mov rsi, rbx
    rsi = v9094;

    // 0x1425e761b: sub rsi, rcx
    rsi = t295;

    // 0x1425e7622: add rcx, rsi
    rcx = v9092;

    // 0x1425e7625: sub rax, rcx
    rax = t296;

    // 0x1425e7632: add rdx, rax
    rdx = t297;

    // 0x1425e7635: mov rax, qword ptr [rbp - 0x30]
    rax = v6708;

    // 0x1425e7639: and eax, r10d
    rax = t298;

    // 0x1425e763c: mov r12, qword ptr [rbp - 0x18]
    r12 = v7344;

    // 0x1425e7640: and r10d, r12d
    r10 = t299;

    // 0x1425e7649: add r13, qword ptr [rbp - 0xf0]
    r13 = t300;

    // 0x1425e7650: add r13, rdi
    r13 = t301;

    // 0x1425e7653: add r13, rsi
    r13 = v9173;

    // 0x1425e7656: neg rcx
    rcx = t302;

    // 0x1425e7659: imul rdx, rax
    rdx = t303;

    // 0x1425e765d: mov rdi, rax
    rdi = v9139;

    // 0x1425e7660: sub rcx, rdx
    rcx = t304;

    // 0x1425e7663: add r13, rdx
    r13 = t305;

    // 0x1425e7666: add r8, rcx
    r8 = t306;

    // 0x1425e7669: imul r8, r10
    r8 = t307;

    // 0x1425e766d: sub rcx, r8
    rcx = t308;

    // 0x1425e7670: add r13, r8
    r13 = t309;

    // 0x1425e767d: add rax, r13
    rax = t310;

    // 0x1425e7680: add rcx, rbx
    rcx = t311;

    // 0x1425e7687: add rax, rcx
    rax = v9249;

    // 0x1425e768e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2794;

    // 0x1425e769b: mov rax, qword ptr [rbp - 0x10]
    rax = v8263;

    // 0x1425e76a2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3761;

    // 0x1425e76a9: sub rdx, rax
    rdx = v9314;

    // 0x1425e76b7: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2813;

    // 0x1425e76c5: or r13, r9
    r13 = v9090;

    // 0x1425e76c8: or r13, r14
    r13 = v9340;

    // 0x1425e76cb: mov rcx, r13
    rcx = v9367;

    // 0x1425e76d2: mov r11, rdx
    r11 = v9316;

    // 0x1425e76d5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3839;

    // 0x1425e76dc: sub rdx, rax
    rdx = v9382;

    // 0x1425e76df: sub rdx, rcx
    rdx = v9384;

    // 0x1425e76e2: imul rdx, rdi
    rdx = t312;

    // 0x1425e76e6: add rdx, rcx
    rdx = v9400;

    // 0x1425e76e9: add rax, rdx
    rax = v9404;

    // 0x1425e76ec: mov rcx, r11
    rcx = v9380;

    // 0x1425e76ef: sub rcx, rdx
    rcx = t313;

    // 0x1425e76f2: neg rdx
    rdx = t314;

    // 0x1425e76f5: imul rdx, r10
    rdx = t315;

    // 0x1425e76f9: add rax, rdx
    rax = t316;

    // 0x1425e76fc: sub rcx, rdx
    rcx = t317;

    // 0x1425e7703: add rcx, rax
    rcx = v9442;

    // 0x1425e770d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3774;

    // 0x1425e7714: mov r11, qword ptr [rbp - 0xf8]
    r11 = v8696;

    // 0x1425e771b: sub rdx, r11
    rdx = v9481;

    // 0x1425e771e: mov rax, r13
    rax = v9367;

    // 0x1425e7725: mov r12, qword ptr [rbp - 0x140]
    r12 = v3787;

    // 0x1425e772c: mov ecx, r12d
    rcx = t318;

    // 0x1425e772f: sub rcx, r11
    rcx = v9502;

    // 0x1425e7732: sub rcx, rax
    rcx = v9504;

    // 0x1425e7735: imul rcx, rdi
    rcx = t319;

    // 0x1425e7739: add rcx, rax
    rcx = v9520;

    // 0x1425e773c: add r11, rcx
    r11 = v9524;

    // 0x1425e773f: mov rax, rdx
    rax = v9485;

    // 0x1425e7742: sub rax, rcx
    rax = t320;

    // 0x1425e7745: neg rcx
    rcx = t321;

    // 0x1425e7748: mov r8, r10
    r8 = v9149;

    // 0x1425e774b: imul rcx, r10
    rcx = t322;

    // 0x1425e774f: add r11, rcx
    r11 = t323;

    // 0x1425e7752: sub rax, rcx
    rax = t324;

    // 0x1425e7759: add rax, r11
    rax = v9564;

    // 0x1425e775c: mov r14, rax
    r14 = v9584;

    // 0x1425e775f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3636;

    // 0x1425e7766: or rcx, qword ptr [rbp - 0x150]
    rcx = v3487;

    // 0x1425e776f: or rcx, qword ptr [rbp - 0x158]
    rcx = v3538;

    // 0x1425e777c: mov r11, rdi
    r11 = v9201;

    // 0x1425e777f: mov r10, rdi
    r10 = v9201;

    // 0x1425e7782: or r11, r8
    r11 = t325;

    // 0x1425e7789: or r11, r9
    r11 = v9630;

    // 0x1425e778c: or r11, qword ptr [rbp - 0x50]
    r11 = t326;

    // 0x1425e7790: or rax, r11
    rax = v9655;

    // 0x1425e779d: imul rsi, rax
    rsi = t327;

    // 0x1425e77ab: add rdx, rsi
    rdx = t328;

    // 0x1425e77ae: imul rdx, r12
    rdx = t329;

    // 0x1425e77b2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6768;

    // 0x1425e77b9: mov r12, qword ptr [rbp - 0x58]
    r12 = v3800;

    // 0x1425e77bd: sub r12, rcx
    r12 = v9691;

    // 0x1425e77c0: mov eax, r10d
    rax = t298;

    // 0x1425e77c3: or eax, r13d
    rax = t298;

    // 0x1425e77c8: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3211;

    // 0x1425e77cf: or rsi, qword ptr [rbp - 0x178]
    rsi = v3131;

    // 0x1425e77da: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4471;

    // 0x1425e77e1: or sil, byte ptr [rbp - 3]
    rsi = t55;

    // 0x1425e77ed: or r9b, sil
    r9 = t55;

    // 0x1425e77f0: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4444;

    // 0x1425e77f7: or sil, r9b
    rsi = t330;

    // 0x1425e77fa: movzx esi, sil
    rsi = t331;

    // 0x1425e7813: add rdi, rcx
    rdi = v9689;

    // 0x1425e7820: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8263;

    // 0x1425e7827: mov rax, qword ptr [rbp - 0x160]
    rax = v3826;

    // 0x1425e782e: sub rax, rcx
    rax = v9828;

    // 0x1425e7835: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3865;

    // 0x1425e783c: sub rsi, rcx
    rsi = v9842;

    // 0x1425e783f: sub rsi, r13
    rsi = v9844;

    // 0x1425e7842: imul rsi, r10
    rsi = t332;

    // 0x1425e7846: add rsi, r13
    rsi = v9860;

    // 0x1425e7849: add rcx, rsi
    rcx = v9864;

    // 0x1425e784c: sub rax, rsi
    rax = t333;

    // 0x1425e784f: neg rsi
    rsi = t334;

    // 0x1425e7852: imul rsi, r8
    rsi = t335;

    // 0x1425e7856: add rcx, rsi
    rcx = t336;

    // 0x1425e7859: sub rax, rsi
    rax = t337;

    // 0x1425e7860: add rax, rcx
    rax = v9900;

    // 0x1425e7863: mov rsi, rax
    rsi = v9920;

    // 0x1425e7866: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7886;

    // 0x1425e786d: or rcx, qword ptr [rbp - 0x110]
    rcx = t338;

    // 0x1425e7876: or rcx, qword ptr [rbp - 0x90]
    rcx = t339;

    // 0x1425e787d: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1425e7884: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9269;

    // 0x1425e788c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9462;

    // 0x1425e78b2: setne al
    rax = t340;

    // 0x1425e78b5: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3658;

    // 0x1425e78bc: or rax, r13
    rax = t341;

    // 0x1425e78c6: imul rbx, rax
    rbx = t342;

    // 0x1425e78d8: imul rdx, rax
    rdx = t343;

    // 0x1425e78dc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8424;

    // 0x1425e78e0: imul rax, rcx
    rax = t344;

    // 0x1425e78ee: imul rsi, rax
    rsi = t345;

    // 0x1425e78f2: add rsi, rcx
    rsi = t346;

    // 0x1425e78f5: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3839;

    // 0x1425e78fc: sub r8, rcx
    r8 = t347;

    // 0x1425e7909: imul rdi, rax
    rdi = t348;

    // 0x1425e790d: add rdi, r8
    rdi = t349;

    // 0x1425e7910: imul rdi, r11
    rdi = t350;

    // 0x1425e7914: add rdi, rsi
    rdi = t351;

    // 0x1425e7929: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4583;

    // 0x1425e7930: mov rsi, r9
    rsi = v10134;

    // 0x1425e7945: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8064;

    // 0x1425e794d: add r8, rsi
    r8 = v10138;

    // 0x1425e7954: mov r14, r9
    r14 = v10134;

    // 0x1425e7957: mov r9, qword ptr [rbp - 0x70]
    r9 = v8040;

    // 0x1425e7966: add rax, rdi
    rax = v10160;

    // 0x1425e7976: add rsi, rax
    rsi = v10183;

    // 0x1425e7979: add rax, qword ptr [rbp - 0x180]
    rax = v3852;

    // 0x1425e7980: mov rbx, r13
    rbx = v10027;

    // 0x1425e7987: add r8, rsi
    r8 = v10219;

    // 0x1425e798a: sub rax, rsi
    rax = v10209;

    // 0x1425e798d: imul rax, r11
    rax = t352;

    // 0x1425e7991: add rax, r8
    rax = v10239;

    // 0x1425e79bb: add rax, r14
    rax = v10264;

    // 0x1425e79be: add rax, qword ptr [rbp - 0x98]
    rax = v8284;

    // 0x1425e79c5: mov r14, rax
    r14 = v10289;

    // 0x1425e79c8: mov r11, qword ptr [rbp - 0x188]
    r11 = v3878;

    // 0x1425e79cf: mov r15, qword ptr [rbp - 0x80]
    r15 = v8299;

    // 0x1425e79d3: add r11, r15
    r11 = v10299;

    // 0x1425e79d6: add r15, qword ptr [rbp - 0x60]
    r15 = v6605;

    // 0x1425e79e4: lea rcx, [rdx + rax]
    rcx = t353;

    // 0x1425e79e8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9045;

    // 0x1425e79ec: imul rcx, rsi
    rcx = v10321;

    // 0x1425e79f0: mov r13, qword ptr [rbp - 0x48]
    r13 = v8324;

    // 0x1425e79f8: add r14, rsi
    r14 = v10331;

    // 0x1425e79fb: sub r11, rsi
    r11 = v10303;

    // 0x1425e79fe: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9090;

    // 0x1425e7a05: mov rdi, r9
    rdi = v10351;

    // 0x1425e7a0c: sub r15, rsi
    r15 = v10311;

    // 0x1425e7a0f: sub r15, rdi
    r15 = v10359;

    // 0x1425e7a1a: add rdi, rsi
    rdi = v10331;

    // 0x1425e7a1d: sub r13, rdi
    r13 = v10329;

    // 0x1425e7a20: sub r13, r15
    r13 = v10389;

    // 0x1425e7a23: add r14, r8
    r14 = v10379;

    // 0x1425e7a26: mov rsi, r11
    rsi = v10343;

    // 0x1425e7a29: sub rsi, r8
    rsi = v10413;

    // 0x1425e7a2c: mov r11, qword ptr [rbp - 0x38]
    r11 = v9558;

    // 0x1425e7a34: add r14, r13
    r14 = v10425;

    // 0x1425e7a37: sub rsi, r13
    rsi = v10415;

    // 0x1425e7a3a: mov r15, qword ptr [rbp - 0x30]
    r15 = v9158;

    // 0x1425e7a42: add rsi, r14
    rsi = v10429;

    // 0x1425e7a57: add rsi, qword ptr [rbp - 0x88]
    rsi = t354;

    // 0x1425e7a5e: imul rsi, qword ptr [rbp - 0x28]
    rsi = t355;

    // 0x1425e7a63: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8635;

    // 0x1425e7a6a: sub rdi, rsi
    rdi = t356;

    // 0x1425e7a6d: imul rdi, rbx
    rdi = v10486;

    // 0x1425e7a71: add rdi, rsi
    rdi = t357;

    // 0x1425e7a7e: sub rsi, rdi
    rsi = t358;

    // 0x1425e7a81: add rdi, qword ptr [rbp - 0xf0]
    rdi = t359;

    // 0x1425e7a88: mov r8, rdi
    r8 = v10516;

    // 0x1425e7a95: add rdi, r8
    rdi = t360;

    // 0x1425e7a9c: add rdi, rsi
    rdi = v10528;

    // 0x1425e7aa7: sub rdx, rcx
    rdx = t361;

    // 0x1425e7aae: sub rdx, r9
    rdx = v10559;

    // 0x1425e7abb: add rsi, rdx
    rsi = t362;

    // 0x1425e7abe: imul rsi, r10
    rsi = t363;

    // 0x1425e7ac2: sub rdx, rsi
    rdx = t364;

    // 0x1425e7ac5: add rax, rdx
    rax = t365;

    // 0x1425e7ac8: imul rax, r11
    rax = t366;

    // 0x1425e7acc: sub rdx, rax
    rdx = t367;

    // 0x1425e7ad3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10044;

    // 0x1425e7ad7: add rdi, qword ptr [rbp - 0xc0]
    rdi = t368;

    // 0x1425e7ade: add rdi, rcx
    rdi = t369;

    // 0x1425e7ae1: add rdi, r9
    rdi = v10635;

    // 0x1425e7ae4: add rdi, rsi
    rdi = t370;

    // 0x1425e7ae7: add rdi, rax
    rdi = t371;

    // 0x1425e7aea: add rdi, rdx
    rdi = v10659;

    // 0x1425e7af7: add rax, rdi
    rax = t372;

    // 0x1425e7afa: add rax, qword ptr [rbp - 0x20]
    rax = t373;

    // 0x1425e7b05: pop rbp
    rbp = v2057;

    // 0x1403bee30: mov rsp, r12
    rsp = v9953;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9968;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9592;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9685;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9809;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10113;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10243;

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
    rdx = v10451;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10725;

    // 0x14014ff7b: mov rax, rcx
    rax = v10719;

    // 0x14014ff88: mov r10, rsi
    r10 = v10853;

    // 0x14014ff8b: imul r10, r8
    r10 = t374;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10861;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t375;

    // 0x14014ff96: mov rcx, r10
    rcx = v10861;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t376;

    // 0x14014ff9d: shr rbx, cl
    rbx = t377;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10775;

    // 0x14014ffa3: xor rbx, r10
    rbx = t378;

    // 0x14014ffa6: imul rbx, r8
    rbx = t379;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t380;

    // 0x14014ffad: shl rax, 0x30
    rax = t381;

    // 0x14014ffb1: or rax, r9
    rax = t382;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t383;

    // 0x14014ffc9: neg rcx
    rcx = t384;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t385;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t386;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t387;

    // 0x14014fff8: imul rdx, rbx
    rdx = t388;

    // 0x140150003: sub r9, rdx
    r9 = t389;

    // 0x140150006: mov rdx, rax
    rdx = v10917;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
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
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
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
    *(uint8_t*)0x7fff001fee97 = t404;
    *(uint8_t*)0x7fff001fee96 = t405;
    *(uint8_t*)0x7fff001fee95 = t406;
    *(uint8_t*)0x7fff001fee94 = t407;
    *(uint8_t*)0x7fff001fee93 = t408;
    *(uint8_t*)0x7fff001fee92 = t409;
    *(uint8_t*)0x7fff001fee91 = t410;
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
    *(uint8_t*)0x7fff001feecf = t411;
    *(uint8_t*)0x7fff001feece = t412;
    *(uint8_t*)0x7fff001feecd = t413;
    *(uint8_t*)0x7fff001feecc = t414;
    *(uint8_t*)0x7fff001feecb = t415;
    *(uint8_t*)0x7fff001feeca = t416;
    *(uint8_t*)0x7fff001feec9 = t417;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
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
    *(uint8_t*)0x7fff001fef2f = t425;
    *(uint8_t*)0x7fff001fef2e = t426;
    *(uint8_t*)0x7fff001fef2d = t427;
    *(uint8_t*)0x7fff001fef2c = t428;
    *(uint8_t*)0x7fff001fef2b = t429;
    *(uint8_t*)0x7fff001fef2a = t430;
    *(uint8_t*)0x7fff001fef29 = t431;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t432;
    *(uint8_t*)0x7fff001fef3e = t433;
    *(uint8_t*)0x7fff001fef3d = t434;
    *(uint8_t*)0x7fff001fef3c = t435;
    *(uint8_t*)0x7fff001fef3b = t436;
    *(uint8_t*)0x7fff001fef3a = t437;
    *(uint8_t*)0x7fff001fef39 = t438;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t439;
    *(uint8_t*)0x7fff001fef46 = t440;
    *(uint8_t*)0x7fff001fef45 = t441;
    *(uint8_t*)0x7fff001fef44 = t442;
    *(uint8_t*)0x7fff001fef43 = t443;
    *(uint8_t*)0x7fff001fef42 = t444;
    *(uint8_t*)0x7fff001fef41 = t445;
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
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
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
    *(uint8_t*)0x7fff001fef97 = t453;
    *(uint8_t*)0x7fff001fef96 = t454;
    *(uint8_t*)0x7fff001fef95 = t455;
    *(uint8_t*)0x7fff001fef94 = t456;
    *(uint8_t*)0x7fff001fef93 = t457;
    *(uint8_t*)0x7fff001fef92 = t458;
    *(uint8_t*)0x7fff001fef91 = t459;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t460;
    *(uint8_t*)0x7fff001fef9e = t461;
    *(uint8_t*)0x7fff001fef9d = t462;
    *(uint8_t*)0x7fff001fef9c = t463;
    *(uint8_t*)0x7fff001fef9b = t464;
    *(uint8_t*)0x7fff001fef9a = t465;
    *(uint8_t*)0x7fff001fef99 = t466;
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
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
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

    // 0x1403be5dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423b4e76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423b4e87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425e61ce: push rbp
    *(uint8_t*)0x7fff001fee37 = t446;
    *(uint8_t*)0x7fff001fee36 = t447;
    *(uint8_t*)0x7fff001fee35 = t448;
    *(uint8_t*)0x7fff001fee34 = t449;
    *(uint8_t*)0x7fff001fee33 = t450;
    *(uint8_t*)0x7fff001fee32 = t451;
    *(uint8_t*)0x7fff001fee31 = t452;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425e61f5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x281242a2740c0dbb;

    // 0x1425e61fb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2813;

    // 0x1425e620e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x281242a2740c0dbc;

    // 0x1425e6214: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2843;

    // 0x1425e6238: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1425e6309: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3103;

    // 0x1425e6312: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3131;

    // 0x1425e6359: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3211;

    // 0x1425e636a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3233;

    // 0x1425e6398: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2890;

    // 0x1425e6417: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3025;

    // 0x1425e6443: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3487;

    // 0x1425e6454: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3421;

    // 0x1425e6468: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3538;

    // 0x1425e64b8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3636;

    // 0x1425e64cc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3658;

    // 0x1425e64dd: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0xf9;
    *(uint8_t*)0x7fff001fed5e = 0xc3;
    *(uint8_t*)0x7fff001fed5d = 0xd9;
    *(uint8_t*)0x7fff001fed5c = 0x6f;
    *(uint8_t*)0x7fff001fed5b = 0xd4;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x30;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x1425e6514: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1425e651f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x4b;
    *(uint8_t*)0x7fff001fed46 = 0x78;
    *(uint8_t*)0x7fff001fed45 = 0x4a;
    *(uint8_t*)0x7fff001fed44 = 0x31;
    *(uint8_t*)0x7fff001fed43 = 0x19;
    *(uint8_t*)0x7fff001fed42 = 0x7e;
    *(uint8_t*)0x7fff001fed41 = 0xab;
    *(uint64_t*)0x7fff001fed40 = v3748;

    // 0x1425e652b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t474;
    *(uint8_t*)0x7fff001fed66 = t475;
    *(uint8_t*)0x7fff001fed65 = t476;
    *(uint8_t*)0x7fff001fed64 = t477;
    *(uint8_t*)0x7fff001fed63 = t478;
    *(uint8_t*)0x7fff001fed62 = t479;
    *(uint8_t*)0x7fff001fed61 = t480;
    *(uint64_t*)0x7fff001fed60 = v3761;

    // 0x1425e6537: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t481;
    *(uint8_t*)0x7fff001fecfe = t482;
    *(uint8_t*)0x7fff001fecfd = t483;
    *(uint8_t*)0x7fff001fecfc = t484;
    *(uint8_t*)0x7fff001fecfb = t485;
    *(uint8_t*)0x7fff001fecfa = t486;
    *(uint8_t*)0x7fff001fecf9 = t487;
    *(uint64_t*)0x7fff001fecf8 = v3774;

    // 0x1425e6543: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t488;
    *(uint8_t*)0x7fff001fecf6 = t489;
    *(uint8_t*)0x7fff001fecf5 = t490;
    *(uint8_t*)0x7fff001fecf4 = t491;
    *(uint8_t*)0x7fff001fecf3 = t492;
    *(uint8_t*)0x7fff001fecf2 = t493;
    *(uint8_t*)0x7fff001fecf1 = t494;
    *(uint64_t*)0x7fff001fecf0 = v3787;

    // 0x1425e6552: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t495;
    *(uint8_t*)0x7fff001fedde = t496;
    *(uint8_t*)0x7fff001feddd = t497;
    *(uint8_t*)0x7fff001feddc = t498;
    *(uint8_t*)0x7fff001feddb = t499;
    *(uint8_t*)0x7fff001fedda = t500;
    *(uint8_t*)0x7fff001fedd9 = t501;
    *(uint64_t*)0x7fff001fedd8 = v3800;

    // 0x1425e655e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3813;

    // 0x1425e656d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t502;
    *(uint8_t*)0x7fff001fecd6 = t503;
    *(uint8_t*)0x7fff001fecd5 = t504;
    *(uint8_t*)0x7fff001fecd4 = t505;
    *(uint8_t*)0x7fff001fecd3 = t506;
    *(uint8_t*)0x7fff001fecd2 = t507;
    *(uint8_t*)0x7fff001fecd1 = t508;
    *(uint64_t*)0x7fff001fecd0 = v3826;

    // 0x1425e657c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t509;
    *(uint8_t*)0x7fff001fed56 = t510;
    *(uint8_t*)0x7fff001fed55 = t511;
    *(uint8_t*)0x7fff001fed54 = t512;
    *(uint8_t*)0x7fff001fed53 = t513;
    *(uint8_t*)0x7fff001fed52 = t514;
    *(uint8_t*)0x7fff001fed51 = t515;
    *(uint64_t*)0x7fff001fed50 = v3839;

    // 0x1425e658b: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t516;
    *(uint8_t*)0x7fff001fecb6 = t517;
    *(uint8_t*)0x7fff001fecb5 = t518;
    *(uint8_t*)0x7fff001fecb4 = t519;
    *(uint8_t*)0x7fff001fecb3 = t520;
    *(uint8_t*)0x7fff001fecb2 = t521;
    *(uint8_t*)0x7fff001fecb1 = t522;
    *(uint64_t*)0x7fff001fecb0 = v3852;

    // 0x1425e659a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t523;
    *(uint8_t*)0x7fff001fecce = t524;
    *(uint8_t*)0x7fff001feccd = t525;
    *(uint8_t*)0x7fff001feccc = t526;
    *(uint8_t*)0x7fff001feccb = t527;
    *(uint8_t*)0x7fff001fecca = t528;
    *(uint8_t*)0x7fff001fecc9 = t529;
    *(uint64_t*)0x7fff001fecc8 = v3865;

    // 0x1425e65a9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t530;
    *(uint8_t*)0x7fff001fecae = t531;
    *(uint8_t*)0x7fff001fecad = t532;
    *(uint8_t*)0x7fff001fecac = t533;
    *(uint8_t*)0x7fff001fecab = t534;
    *(uint8_t*)0x7fff001fecaa = t535;
    *(uint8_t*)0x7fff001feca9 = t536;
    *(uint64_t*)0x7fff001feca8 = v3878;

    // 0x1425e65c5: mov r11d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x1425e65c8: and r11d, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x1425e65cb: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t537;

    // 0x1425e65ce: and esi, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x1425e65de: mov r10d, r14d
    *(bytes<0>*)<sym> = t540;

    // 0x1425e65e1: and r10d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1425e65ec: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e65f4: add r14d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1425e6609: add ecx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x1425e660b: and r11d, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x1425e6610: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e6619: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e66ab: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t544;
    *(uint8_t*)0x7fff001fed1e = t545;
    *(uint8_t*)0x7fff001fed1d = t546;
    *(uint8_t*)0x7fff001fed1c = t547;
    *(uint8_t*)0x7fff001fed1b = t548;
    *(uint8_t*)0x7fff001fed1a = t549;
    *(uint8_t*)0x7fff001fed19 = t550;
    *(uint64_t*)0x7fff001fed18 = v4121;

    // 0x1425e66da: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t551;
    *(uint8_t*)0x7fff001fedee = t552;
    *(uint8_t*)0x7fff001feded = t553;
    *(uint8_t*)0x7fff001fedec = t554;
    *(uint8_t*)0x7fff001fedeb = t555;
    *(uint8_t*)0x7fff001fedea = t556;
    *(uint8_t*)0x7fff001fede9 = t557;
    *(uint64_t*)0x7fff001fede8 = v4281;

    // 0x1425e66e8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t558;
    *(uint8_t*)0x7fff001fed8e = t559;
    *(uint8_t*)0x7fff001fed8d = t560;
    *(uint8_t*)0x7fff001fed8c = t561;
    *(uint8_t*)0x7fff001fed8b = t562;
    *(uint8_t*)0x7fff001fed8a = t563;
    *(uint8_t*)0x7fff001fed89 = t564;
    *(uint64_t*)0x7fff001fed88 = v4166;

    // 0x1425e6701: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4346;

    // 0x1425e6743: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t565;
    *(uint8_t*)0x7fff001fed96 = t566;
    *(uint8_t*)0x7fff001fed95 = t567;
    *(uint8_t*)0x7fff001fed94 = t568;
    *(uint8_t*)0x7fff001fed93 = t569;
    *(uint8_t*)0x7fff001fed92 = t570;
    *(uint8_t*)0x7fff001fed91 = t571;
    *(uint64_t*)0x7fff001fed90 = v4426;

    // 0x1425e674d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4444;

    // 0x1425e675f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4471;

    // 0x1425e6780: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t572;
    *(uint8_t*)0x7fff001feda6 = t573;
    *(uint8_t*)0x7fff001feda5 = t574;
    *(uint8_t*)0x7fff001feda4 = t575;
    *(uint8_t*)0x7fff001feda3 = t576;
    *(uint8_t*)0x7fff001feda2 = t577;
    *(uint8_t*)0x7fff001feda1 = t578;
    *(uint64_t*)0x7fff001feda0 = v4519;

    // 0x1425e67b1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4583;

    // 0x1425e6834: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t579;
    *(uint8_t*)0x7fff001fedf6 = t580;
    *(uint8_t*)0x7fff001fedf5 = t581;
    *(uint8_t*)0x7fff001fedf4 = t582;
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint64_t*)0x7fff001fedf0 = v4718;

    // 0x1425e683f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t586;
    *(uint8_t*)0x7fff001fee16 = t587;
    *(uint8_t*)0x7fff001fee15 = t588;
    *(uint8_t*)0x7fff001fee14 = t589;
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint64_t*)0x7fff001fee10 = v4738;

    // 0x1425e6843: mov ebx, edx
    *(bytes<0>*)<sym> = t593;

    // 0x1425e6845: and ebx, 0x3c9f8d53
    *(bytes<0>*)<sym> = t594;

    // 0x1425e684b: cmp r11, rdi
    *(bytes<0>*)<sym> = t595;

    // 0x1425e684e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t596;
    *(uint8_t*)0x7fff001fee1e = t597;
    *(uint8_t*)0x7fff001fee1d = t598;
    *(uint8_t*)0x7fff001fee1c = t599;
    *(uint8_t*)0x7fff001fee1b = t600;
    *(uint8_t*)0x7fff001fee1a = t601;
    *(uint8_t*)0x7fff001fee19 = t602;
    *(uint64_t*)0x7fff001fee18 = v4702;

    // 0x1425e6852: adc r14d, 0
    *(bytes<0>*)<sym> = t603;

    // 0x1425e6859: cmp r11, r10
    *(bytes<0>*)<sym> = t604;

    // 0x1425e685c: sbb r14d, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x1425e685f: add r14d, 0x1e4fc6a9
    *(bytes<0>*)<sym> = t606;

    // 0x1425e6877: mov qword ptr [r10 + rsi], r14
    *(uint8_t*)0x7fff001fedbf = t607;
    *(uint8_t*)0x7fff001fedbe = t608;
    *(uint8_t*)0x7fff001fedbd = t609;
    *(uint8_t*)0x7fff001fedbc = t610;
    *(uint8_t*)0x7fff001fedbb = t611;
    *(uint8_t*)0x7fff001fedba = t612;
    *(uint8_t*)0x7fff001fedb9 = t613;
    *(uint64_t*)0x7fff001fedb8 = v4835;

    // 0x1425e688e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4609;

    // 0x1425e68e5: mov r11d, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x1425e68e8: and r11d, 0xe3b7704
    *(bytes<0>*)<sym> = t615;

    // 0x1425e68f5: cmp rbx, r14
    *(bytes<0>*)<sym> = t616;

    // 0x1425e68fc: or r15d, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x1425e68ff: cmp r14, rdi
    *(bytes<0>*)<sym> = t618;

    // 0x1425e6906: mov r11d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x1425e6909: adc r11d, 0
    *(bytes<0>*)<sym> = t620;

    // 0x1425e690d: sub r11d, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x1425e6910: add r11d, 0x71dbb82
    *(bytes<0>*)<sym> = t622;

    // 0x1425e6928: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001fedbf = t623;
    *(uint8_t*)0x7fff001fedbe = t624;
    *(uint8_t*)0x7fff001fedbd = t625;
    *(uint8_t*)0x7fff001fedbc = t626;
    *(uint8_t*)0x7fff001fedbb = t627;
    *(uint8_t*)0x7fff001fedba = t628;
    *(uint8_t*)0x7fff001fedb9 = t629;
    *(uint64_t*)0x7fff001fedb8 = v5059;

    // 0x1425e695a: mov r11d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x1425e695d: and r11d, 0x8fc3be3
    *(bytes<0>*)<sym> = t631;

    // 0x1425e6964: add r11d, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x1425e6979: mov r11d, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x1425e697f: and r11d, 0x7da15f6
    *(bytes<0>*)<sym> = t633;

    // 0x1425e698c: cmp r14, r15
    *(bytes<0>*)<sym> = t634;

    // 0x1425e6993: or r12d, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x1425e6996: cmp r15, rbx
    *(bytes<0>*)<sym> = t636;

    // 0x1425e6999: mov r11d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x1425e699c: adc r11d, 0
    *(bytes<0>*)<sym> = t637;

    // 0x1425e69a0: sub r11d, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x1425e69a3: add r11d, 0x3ed0afb
    *(bytes<0>*)<sym> = t639;

    // 0x1425e6a0d: mov r9d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1425e6a10: and r9d, 0x1ff63a3e
    *(bytes<0>*)<sym> = t641;

    // 0x1425e6a1d: cmp r14, r15
    *(bytes<0>*)<sym> = t642;

    // 0x1425e6a24: or r12d, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x1425e6a2b: cmp r15, rsi
    *(bytes<0>*)<sym> = t644;

    // 0x1425e6a32: mov r9d, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x1425e6a35: adc r9d, 0
    *(bytes<0>*)<sym> = t646;

    // 0x1425e6a43: mov qword ptr [r15 + r10], r11
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v5261;

    // 0x1425e6a47: sub r9d, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x1425e6a4a: add r9d, 0x2ffb1d1f
    *(bytes<0>*)<sym> = t655;

    // 0x1425e6a62: mov qword ptr [r10 + rbx], r9
    *(uint8_t*)0x7fff001fedbf = t656;
    *(uint8_t*)0x7fff001fedbe = t657;
    *(uint8_t*)0x7fff001fedbd = t658;
    *(uint8_t*)0x7fff001fedbc = t659;
    *(uint8_t*)0x7fff001fedbb = t660;
    *(uint8_t*)0x7fff001fedba = t661;
    *(uint8_t*)0x7fff001fedb9 = t662;
    *(uint64_t*)0x7fff001fedb8 = v5470;

    // 0x1425e6acb: mov r11d, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x1425e6ace: and r11d, 0x344a4f20
    *(bytes<0>*)<sym> = t664;

    // 0x1425e6adb: cmp r9, rbx
    *(bytes<0>*)<sym> = t665;

    // 0x1425e6ae2: or r14d, r11d
    *(bytes<0>*)<sym> = t666;

    // 0x1425e6ae5: cmp rbx, rsi
    *(bytes<0>*)<sym> = t667;

    // 0x1425e6aeb: mov ebx, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x1425e6aee: adc ebx, 0
    *(bytes<0>*)<sym> = t668;

    // 0x1425e6af1: sub ebx, r14d
    *(bytes<0>*)<sym> = t669;

    // 0x1425e6af4: add ebx, 0x1a252790
    *(bytes<0>*)<sym> = t670;

    // 0x1425e6b5f: mov r11d, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x1425e6b62: and r11d, 0x2c484aee
    *(bytes<0>*)<sym> = t671;

    // 0x1425e6b6f: cmp rcx, rsi
    *(bytes<0>*)<sym> = t672;

    // 0x1425e6b76: or r14d, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x1425e6b79: cmp rsi, rdx
    *(bytes<0>*)<sym> = t674;

    // 0x1425e6b7c: mov r11d, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x1425e6b7f: adc r11d, 0
    *(bytes<0>*)<sym> = t675;

    // 0x1425e6b8d: mov qword ptr [rsi + r10], rbx
    *(uint8_t*)0x7fff001fedbf = t676;
    *(uint8_t*)0x7fff001fedbe = t677;
    *(uint8_t*)0x7fff001fedbd = t678;
    *(uint8_t*)0x7fff001fedbc = t679;
    *(uint8_t*)0x7fff001fedbb = t680;
    *(uint8_t*)0x7fff001fedba = t681;
    *(uint8_t*)0x7fff001fedb9 = t682;
    *(uint64_t*)0x7fff001fedb8 = v5685;

    // 0x1425e6b91: sub r11d, r14d
    *(bytes<0>*)<sym> = t683;

    // 0x1425e6b94: add r11d, 0x36242577
    *(bytes<0>*)<sym> = t684;

    // 0x1425e6c3b: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1425e6c7b: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425e6cb8: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001fedbf = t685;
    *(uint8_t*)0x7fff001fedbe = t686;
    *(uint8_t*)0x7fff001fedbd = t687;
    *(uint8_t*)0x7fff001fedbc = t688;
    *(uint8_t*)0x7fff001fedbb = t689;
    *(uint8_t*)0x7fff001fedba = t690;
    *(uint8_t*)0x7fff001fedb9 = t691;
    *(uint64_t*)0x7fff001fedb8 = v5894;

    // 0x1425e6cd2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e6cd9: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425e6d12: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6291;

    // 0x1425e6d2c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6321;

    // 0x1425e6d70: mov eax, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1425e6d72: and eax, 0xab367c33
    *(bytes<0>*)<sym> = t693;

    // 0x1425e6da6: and eax, 0x16dfa9c
    *(bytes<0>*)<sym> = t694;

    // 0x1425e6db1: cmp r11, rbx
    *(bytes<0>*)<sym> = t695;

    // 0x1425e6db8: or r14d, eax
    *(bytes<0>*)<sym> = t696;

    // 0x1425e6dbb: cmp rbx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t697;

    // 0x1425e6dc3: adc eax, 0
    *(bytes<0>*)<sym> = t698;

    // 0x1425e6dc6: sub eax, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x1425e6dc9: add eax, 0x20b6fd4e
    *(bytes<0>*)<sym> = t700;

    // 0x1425e6e0b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6605;

    // 0x1425e6e19: mov qword ptr [rax + r9], r11
    *(uint8_t*)0x7fff001feca7 = t701;
    *(uint8_t*)0x7fff001feca6 = t702;
    *(uint8_t*)0x7fff001feca5 = t703;
    *(uint8_t*)0x7fff001feca4 = t704;
    *(uint8_t*)0x7fff001feca3 = t705;
    *(uint8_t*)0x7fff001feca2 = t706;
    *(uint8_t*)0x7fff001feca1 = t707;
    *(uint64_t*)0x7fff001feca0 = v6595;

    // 0x1425e6e50: or qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t708;
    *(uint8_t*)0x7fff001fed96 = t709;
    *(uint8_t*)0x7fff001fed95 = t710;
    *(uint8_t*)0x7fff001fed94 = t711;
    *(uint8_t*)0x7fff001fed93 = t712;
    *(uint8_t*)0x7fff001fed92 = t713;
    *(uint8_t*)0x7fff001fed91 = t714;
    *(uint64_t*)0x7fff001fed90 = t715;

    // 0x1425e6e5e: and edx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x1425e6e60: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t717;
    *(uint8_t*)0x7fff001fee06 = t718;
    *(uint8_t*)0x7fff001fee05 = t719;
    *(uint8_t*)0x7fff001fee04 = t720;
    *(uint8_t*)0x7fff001fee03 = t721;
    *(uint8_t*)0x7fff001fee02 = t722;
    *(uint8_t*)0x7fff001fee01 = t723;
    *(uint64_t*)0x7fff001fee00 = v6708;

    // 0x1425e6e64: and edi, edx
    *(bytes<0>*)<sym> = t724;

    // 0x1425e6e66: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t725;
    *(uint8_t*)0x7fff001fee1e = t726;
    *(uint8_t*)0x7fff001fee1d = t727;
    *(uint8_t*)0x7fff001fee1c = t728;
    *(uint8_t*)0x7fff001fee1b = t729;
    *(uint8_t*)0x7fff001fee1a = t730;
    *(uint8_t*)0x7fff001fee19 = t731;
    *(uint64_t*)0x7fff001fee18 = v6727;

    // 0x1425e6fab: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6768;

    // 0x1425e6fb8: cmp edi, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e6fc3: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e7091: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t732;
    *(uint8_t*)0x7fff001fee1e = t733;
    *(uint8_t*)0x7fff001fee1d = t734;
    *(uint8_t*)0x7fff001fee1c = t735;
    *(uint8_t*)0x7fff001fee1b = t736;
    *(uint8_t*)0x7fff001fee1a = t737;
    *(uint8_t*)0x7fff001fee19 = t738;
    *(uint64_t*)0x7fff001fee18 = v7344;

    // 0x1425e70cb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7296;

    // 0x1425e715b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t739;
    *(uint8_t*)0x7fff001fed26 = t740;
    *(uint8_t*)0x7fff001fed25 = t741;
    *(uint8_t*)0x7fff001fed24 = t742;
    *(uint8_t*)0x7fff001fed23 = t743;
    *(uint8_t*)0x7fff001fed22 = t744;
    *(uint8_t*)0x7fff001fed21 = t745;
    *(uint64_t*)0x7fff001fed20 = v7665;

    // 0x1425e719e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t746;
    *(uint8_t*)0x7fff001feda6 = t747;
    *(uint8_t*)0x7fff001feda5 = t748;
    *(uint8_t*)0x7fff001feda4 = t749;
    *(uint8_t*)0x7fff001feda3 = t750;
    *(uint8_t*)0x7fff001feda2 = t751;
    *(uint8_t*)0x7fff001feda1 = t752;
    *(uint64_t*)0x7fff001feda0 = v7745;

    // 0x1425e71ad: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t753;
    *(uint8_t*)0x7fff001fedb6 = t754;
    *(uint8_t*)0x7fff001fedb5 = t755;
    *(uint8_t*)0x7fff001fedb4 = t756;
    *(uint8_t*)0x7fff001fedb3 = t757;
    *(uint8_t*)0x7fff001fedb2 = t758;
    *(uint8_t*)0x7fff001fedb1 = t759;
    *(uint64_t*)0x7fff001fedb0 = v7765;

    // 0x1425e71b5: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t760;
    *(uint8_t*)0x7fff001fedee = t761;
    *(uint8_t*)0x7fff001feded = t762;
    *(uint8_t*)0x7fff001fedec = t763;
    *(uint8_t*)0x7fff001fedeb = t764;
    *(uint8_t*)0x7fff001fedea = t765;
    *(uint8_t*)0x7fff001fede9 = t766;
    *(uint64_t*)0x7fff001fede8 = v7780;

    // 0x1425e7209: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t767;
    *(uint8_t*)0x7fff001fed2e = t768;
    *(uint8_t*)0x7fff001fed2d = t769;
    *(uint8_t*)0x7fff001fed2c = t770;
    *(uint8_t*)0x7fff001fed2b = t771;
    *(uint8_t*)0x7fff001fed2a = t772;
    *(uint8_t*)0x7fff001fed29 = t773;
    *(uint64_t*)0x7fff001fed28 = v7886;

    // 0x1425e723f: and esi, edx
    *(bytes<0>*)<sym> = t774;

    // 0x1425e7241: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t775;
    *(uint8_t*)0x7fff001fee0e = t776;
    *(uint8_t*)0x7fff001fee0d = t777;
    *(uint8_t*)0x7fff001fee0c = t778;
    *(uint8_t*)0x7fff001fee0b = t779;
    *(uint8_t*)0x7fff001fee0a = t780;
    *(uint8_t*)0x7fff001fee09 = t781;
    *(uint64_t*)0x7fff001fee08 = v7951;

    // 0x1425e728b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xcc;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0x97;
    *(uint8_t*)0x7fff001fedc4 = 0xb6;
    *(uint8_t*)0x7fff001fedc3 = 0x7a;
    *(uint8_t*)0x7fff001fedc2 = 0x8e;
    *(uint8_t*)0x7fff001fedc1 = 0x26;
    *(uint64_t*)0x7fff001fedc0 = v8040;

    // 0x1425e729d: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8064;

    // 0x1425e732d: mov esi, r13d
    *(bytes<0>*)<sym> = t782;

    // 0x1425e7330: and esi, 0x9609b269
    *(bytes<0>*)<sym> = t783;

    // 0x1425e7365: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v8263;

    // 0x1425e7374: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8284;

    // 0x1425e737e: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8299;

    // 0x1425e7390: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8324;

    // 0x1425e7398: and r9d, 0x34bf8db2
    *(bytes<0>*)<sym> = t784;

    // 0x1425e73a1: cmp rcx, r8
    *(bytes<0>*)<sym> = t785;

    // 0x1425e73a8: or esi, r9d
    *(bytes<0>*)<sym> = t786;

    // 0x1425e73ab: cmp r8, r12
    *(bytes<0>*)<sym> = t787;

    // 0x1425e73b6: adc eax, 0
    *(bytes<0>*)<sym> = t788;

    // 0x1425e73b9: sub eax, esi
    *(bytes<0>*)<sym> = t789;

    // 0x1425e73bb: add eax, 0x3a5fc6d9
    *(bytes<0>*)<sym> = t790;

    // 0x1425e73ca: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t791;
    *(uint8_t*)0x7fff001fedf6 = t792;
    *(uint8_t*)0x7fff001fedf5 = t793;
    *(uint8_t*)0x7fff001fedf4 = t794;
    *(uint8_t*)0x7fff001fedf3 = t795;
    *(uint8_t*)0x7fff001fedf2 = t796;
    *(uint8_t*)0x7fff001fedf1 = t797;
    *(uint64_t*)0x7fff001fedf0 = v8424;

    // 0x1425e7428: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t798;
    *(uint8_t*)0x7fff001ff00e = t799;
    *(uint8_t*)0x7fff001ff00d = t800;
    *(uint8_t*)0x7fff001ff00c = t801;
    *(uint8_t*)0x7fff001ff00b = t802;
    *(uint8_t*)0x7fff001ff00a = t803;
    *(uint8_t*)0x7fff001ff009 = t804;
    *(uint64_t*)0x7fff001ff008 = v8485;

    // 0x1425e7439: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t805;
    *(uint8_t*)0x7fff001fedae = t806;
    *(uint8_t*)0x7fff001fedad = t807;
    *(uint8_t*)0x7fff001fedac = t808;
    *(uint8_t*)0x7fff001fedab = t809;
    *(uint8_t*)0x7fff001fedaa = t810;
    *(uint8_t*)0x7fff001feda9 = t811;
    *(uint64_t*)0x7fff001feda8 = v8555;

    // 0x1425e7481: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8635;

    // 0x1425e74fd: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8696;

    // 0x1425e75e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9045;

    // 0x1425e7639: and eax, r10d
    *(bytes<0>*)<sym> = t812;

    // 0x1425e7640: and r10d, r12d
    *(bytes<0>*)<sym> = t813;

    // 0x1425e768a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t814;
    *(uint8_t*)0x7fff001fee16 = t815;
    *(uint8_t*)0x7fff001fee15 = t816;
    *(uint8_t*)0x7fff001fee14 = t817;
    *(uint8_t*)0x7fff001fee13 = t818;
    *(uint8_t*)0x7fff001fee12 = t819;
    *(uint8_t*)0x7fff001fee11 = t820;
    *(uint64_t*)0x7fff001fee10 = v9269;

    // 0x1425e76ae: test r11, r11
    *(bytes<0>*)<sym> = v8952;

    // 0x1425e76be: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9090;

    // 0x1425e7706: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t821;
    *(uint8_t*)0x7fff001fed66 = t822;
    *(uint8_t*)0x7fff001fed65 = t823;
    *(uint8_t*)0x7fff001fed64 = t824;
    *(uint8_t*)0x7fff001fed63 = t825;
    *(uint8_t*)0x7fff001fed62 = t826;
    *(uint8_t*)0x7fff001fed61 = t827;
    *(uint64_t*)0x7fff001fed60 = v9462;

    // 0x1425e772c: mov ecx, r12d
    *(bytes<0>*)<sym> = t828;

    // 0x1425e7785: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t829;
    *(uint8_t*)0x7fff001fedfe = t830;
    *(uint8_t*)0x7fff001fedfd = t831;
    *(uint8_t*)0x7fff001fedfc = t832;
    *(uint8_t*)0x7fff001fedfb = t833;
    *(uint8_t*)0x7fff001fedfa = t834;
    *(uint8_t*)0x7fff001fedf9 = t835;
    *(uint64_t*)0x7fff001fedf8 = v9558;

    // 0x1425e77fa: movzx esi, sil
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x1425e7808: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9158;

    // 0x1425e7888: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t838;
    *(uint8_t*)0x7fff001fee46 = t839;
    *(uint8_t*)0x7fff001fee45 = t840;
    *(uint8_t*)0x7fff001fee44 = t841;
    *(uint8_t*)0x7fff001fee43 = t842;
    *(uint8_t*)0x7fff001fee42 = t843;
    *(uint8_t*)0x7fff001fee41 = t844;
    *(uint64_t*)0x7fff001fee40 = v9955;

    // 0x1425e7893: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t845;
    *(uint8_t*)0x7fff001fee4e = t846;
    *(uint8_t*)0x7fff001fee4d = t847;
    *(uint8_t*)0x7fff001fee4c = t848;
    *(uint8_t*)0x7fff001fee4b = t849;
    *(uint8_t*)0x7fff001fee4a = t850;
    *(uint8_t*)0x7fff001fee49 = t851;
    *(uint64_t*)0x7fff001fee48 = v9968;

    // 0x1425e7898: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t852;
    *(uint8_t*)0x7fff001fee76 = t853;
    *(uint8_t*)0x7fff001fee75 = t854;
    *(uint8_t*)0x7fff001fee74 = t855;
    *(uint8_t*)0x7fff001fee73 = t856;
    *(uint8_t*)0x7fff001fee72 = t857;
    *(uint8_t*)0x7fff001fee71 = t858;
    *(uint64_t*)0x7fff001fee70 = v9592;

    // 0x1425e789d: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t859;
    *(uint8_t*)0x7fff001fee96 = t860;
    *(uint8_t*)0x7fff001fee95 = t861;
    *(uint8_t*)0x7fff001fee94 = t862;
    *(uint8_t*)0x7fff001fee93 = t863;
    *(uint8_t*)0x7fff001fee92 = t864;
    *(uint8_t*)0x7fff001fee91 = t865;
    *(uint64_t*)0x7fff001fee90 = v9685;

    // 0x1425e78a2: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9809;

    // 0x1425e78aa: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t866;
    *(uint8_t*)0x7fff001fef2e = t867;
    *(uint8_t*)0x7fff001fef2d = t868;
    *(uint8_t*)0x7fff001fef2c = t869;
    *(uint8_t*)0x7fff001fef2b = t870;
    *(uint8_t*)0x7fff001fef2a = t871;
    *(uint8_t*)0x7fff001fef29 = t872;
    *(uint64_t*)0x7fff001fef28 = v9928;

    // 0x1425e78ca: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t873;
    *(uint8_t*)0x7fff001fee26 = t874;
    *(uint8_t*)0x7fff001fee25 = t875;
    *(uint8_t*)0x7fff001fee24 = t876;
    *(uint8_t*)0x7fff001fee23 = t877;
    *(uint8_t*)0x7fff001fee22 = t878;
    *(uint8_t*)0x7fff001fee21 = t879;
    *(uint64_t*)0x7fff001fee20 = v10044;

    // 0x1425e7917: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t880;
    *(uint8_t*)0x7fff001fef46 = t881;
    *(uint8_t*)0x7fff001fef45 = t882;
    *(uint8_t*)0x7fff001fef44 = t883;
    *(uint8_t*)0x7fff001fef43 = t884;
    *(uint8_t*)0x7fff001fef42 = t885;
    *(uint8_t*)0x7fff001fef41 = t886;
    *(uint64_t*)0x7fff001fef40 = v10113;

    // 0x1425e7994: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t887;
    *(uint8_t*)0x7fff001fef66 = t888;
    *(uint8_t*)0x7fff001fef65 = t889;
    *(uint8_t*)0x7fff001fef64 = t890;
    *(uint8_t*)0x7fff001fef63 = t891;
    *(uint8_t*)0x7fff001fef62 = t892;
    *(uint8_t*)0x7fff001fef61 = t893;
    *(uint64_t*)0x7fff001fef60 = v10243;

    // 0x1425e7a45: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10451;

    // 0x1425e7a9f: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t894;
    *(uint8_t*)0x7fff001fefde = t895;
    *(uint8_t*)0x7fff001fefdd = t896;
    *(uint8_t*)0x7fff001fefdc = t897;
    *(uint8_t*)0x7fff001fefdb = t898;
    *(uint8_t*)0x7fff001fefda = t899;
    *(uint8_t*)0x7fff001fefd9 = t900;
    *(uint64_t*)0x7fff001fefd8 = v10540;

    // 0x1403bee33: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1403bee38;

    // 0x1403bee40: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1403bee44;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t901;
    *(uint8_t*)0x7fff001feff6 = t902;
    *(uint8_t*)0x7fff001feff5 = t903;
    *(uint8_t*)0x7fff001feff4 = t904;
    *(uint8_t*)0x7fff001feff3 = t905;
    *(uint8_t*)0x7fff001feff2 = t906;
    *(uint8_t*)0x7fff001feff1 = t907;
    *(uint64_t*)0x7fff001feff0 = v10731;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10739;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t908;
    *(uint8_t*)0x7fff001fefe6 = t909;
    *(uint8_t*)0x7fff001fefe5 = t910;
    *(uint8_t*)0x7fff001fefe4 = t911;
    *(uint8_t*)0x7fff001fefe3 = t912;
    *(uint8_t*)0x7fff001fefe2 = t913;
    *(uint8_t*)0x7fff001fefe1 = t914;
    *(uint64_t*)0x7fff001fefe0 = v10771;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t915;
    *(uint8_t*)0x7fff001fefde = t916;
    *(uint8_t*)0x7fff001fefdd = t917;
    *(uint8_t*)0x7fff001fefdc = t918;
    *(uint8_t*)0x7fff001fefdb = t919;
    *(uint8_t*)0x7fff001fefda = t920;
    *(uint8_t*)0x7fff001fefd9 = t921;
    *(uint64_t*)0x7fff001fefd8 = v10769;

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
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;
```
