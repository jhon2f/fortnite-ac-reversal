# Devirtualized pseudocode — chain driver_1403937d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403937d7` |
| seed | `0xd4efe66959bd7aa4` |
| insns_emulated | `3339` |
| expected_insns | `879` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b293` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 830 |
| raw mem_writes | 5930 |
| stmts after lifting | 2048 |
| constant-only writes before fold | 1183 |
| constant-only writes after fold  | 1183 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 588 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x955c5befd859b899
   rsp = 0x7fff001feff8
   rip = 0xff548438909b295
```

## CSE common sub-expressions

```
    t1 = (v2893 - v2792)
    t2 = (v2905 - v2798)
    t3 = (v2915 + v2907)
    t4 = (v2798 + v2792)
    t5 = (v2929 + v2925)
    t6 = (v3158 - v3151)
    t7 = (v3168 + v3160)
    t8 = (v3151 + v2792)
    t9 = (v3193 + v3178)
   t10 = (v2897 - v3211)
   t11 = (v3226 + v3218)
   t12 = (v3211 + v2792)
   t13 = (v3240 + v3236)
   t14 = (v4799 ^ v4797)
   t15 = (v4801 * v4797)
   t16 = (v4812 >> 0x3c)
   t17 = (v4821 >> 0x20)
   t18 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t19 = (v4830 ^ v4808)
   t20 = (v4846 ^ v4844)
   t21 = (v4848 * v4844)
   t22 = (v4859 >> 0x3c)
   t23 = (v4868 >> 0x20)
   t24 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t25 = (v4837 * v4797)
   t26 = (v4877 ^ v4855)
   t27 = (v4888 * v4844)
   t28 = (v4895 ^ v4884)
   t29 = (v4908 ^ v4906)
   t30 = (v4910 * v4906)
   t31 = (v4921 >> 0x3c)
   t32 = (v4930 >> 0x20)
   t33 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t34 = (v4946 ^ v4899)
   t35 = (v4939 ^ v4917)
   t36 = (v4955 * v4906)
   t37 = (v4962 ^ v4884)
   t38 = (v4973 ^ v4966)
   t39 = (v4975 | v4948)
   t40 = (v4991 ^ v4989)
   t41 = (v4993 * v4989)
   t42 = (v5004 >> 0x3c)
   t43 = (v5013 >> 0x20)
   t44 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t45 = (v5022 ^ v5000)
   t46 = (v5029 * v4989)
   t47 = (v5036 ^ v4884)
   t48 = (v5047 ^ v5040)
   t49 = (v5049 | v4982)
   t50 = concat(0x0, ((v5110 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5116)
   t52 = (v5139 ^ v5137)
   t53 = (v5141 * v5137)
   t54 = (v5152 >> 0x3c)
   t55 = (v5161 >> 0x20)
   t56 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
   t57 = (v5170 ^ v5148)
   t58 = (v5177 * v5137)
   t59 = (v5184 ^ v4884)
   t60 = (v5206 - v4795)
   t61 = (v5221 - v5101)
   t62 = (v5237 + v5229)
   t63 = (v5239 * v5124)
   t64 = (v5101 + v5432)
   t65 = (v5447 + v5208)
   t66 = (v5457 - v5449)
   t67 = (v5694 - v5432)
   t68 = (v5702 - v5480)
   t69 = (v5718 + v5710)
   t70 = (v5449 + v5728)
   t71 = (v5730 + v5480)
   t72 = (v5746 + v5738)
   t73 = (v5785 & v5781)
   t74 = (v5787 + v5787)
   t75 = (v5781 + v5783)
   t76 = (v5802 - v5794)
   t77 = (v5822 & v5820)
   t78 = (v5810 & v5820)
   t79 = (v5812 & v5820)
   t80 = (v5888 ^ v3097)
   t81 = (v5890 - v5908)
   t82 = (v5908 + v5940)
   t83 = (v5952 >> 0x22)
   t84 = (v5961 >> 0x21)
   t85 = zext<?>(v5970)
   t86 = concat(0x0, (((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5995)
   t88 = zext<?>(v6011)
   t89 = zext<?>(v6020)
   t90 = zext<?>(v6029)
   t91 = (v6030 << 0x22)
   t92 = (v5838 - v5944)
   t93 = (v6045 + v6038)
   t94 = (v6065 - v5944)
   t95 = (v5944 + v6061)
   t96 = (v5940 + v6061)
   t97 = (v6067 - v6061)
   t98 = -(v6077)
   t99 = (v6101 * v6103)
  t100 = (v6075 + v6105)
  t101 = (v6085 - v6105)
  t102 = (v6093 - v6105)
  t103 = (v6109 + v6133)
  t104 = (v6125 - v6133)
  t105 = (v6308 - v2792)
  t106 = (v6310 - v6290)
  t107 = (v6326 + v6318)
  t108 = (v6328 + v4737)
  t109 = (v6318 + v5188)
  t110 = (v6366 + v6358)
  t111 = (v6376 * v6103)
  t112 = (v6504 * v6409)
  t113 = (v6409 | v6477)
  t114 = (v6525 - v6523)
  t115 = (v6527 * v6516)
  t116 = (v6541 - v6523)
  t117 = (v6548 - v6535)
  t118 = (v6568 + v6558)
  t119 = (v6580 + v6566)
  t120 = (v6556 + v6584)
  t121 = -(v6584)
  t122 = (v6689 * v6674)
  t123 = (v6662 + v6691)
  t124 = (v6703 - v6695)
  t125 = (v6705 + v6672)
  t126 = (v6674 - v6691)
  t127 = (v6691 + v5869)
  t128 = (v6721 - v6737)
  t129 = (v6729 + v6737)
  t130 = (v6789 - v6791)
  t131 = (v6682 * v6793)
  t132 = (v6782 - v6791)
  t133 = (v6805 - v6801)
  t134 = (v6821 + v6813)
  t135 = (v6801 + v6791)
  t136 = (v6793 - v6801)
  t137 = (v6831 + v6843)
  t138 = (v6833 - v6843)
  t139 = (v6516 | v5922)
  t140 = (v6920 - v6918)
  t141 = (v6911 * v6922)
  t142 = -(v6918)
  t143 = (v6934 - v6930)
  t144 = (v6950 + v6930)
  t145 = (v6918 + v6956)
  t146 = -(v6956)
  t147 = (v7003 + v2792)
  t148 = (v7023 + v7021)
  t149 = (v7025 + v6411)
  t150 = (v6494 - v6512)
  t151 = (v7133 + v7125)
  t152 = (v7125 - v7143)
  t153 = (v7155 + v7147)
  t154 = (v7193 + v6512)
  t155 = (v7201 + v7143)
  t156 = (v7225 + v7217)
  t157 = (v7227 + v5760)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2977)
  t243 = extract<55:48>(v2977)
  t244 = extract<47:40>(v2977)
  t245 = extract<39:32>(v2977)
  t246 = extract<31:24>(v2977)
  t247 = extract<23:16>(v2977)
  t248 = extract<15:8>(v2977)
  t249 = extract<63:56>(v2996)
  t250 = extract<55:48>(v2996)
  t251 = extract<47:40>(v2996)
  t252 = extract<39:32>(v2996)
  t253 = extract<31:24>(v2996)
  t254 = extract<23:16>(v2996)
  t255 = extract<15:8>(v2996)
  t256 = extract<63:56>(v3028)
  t257 = extract<55:48>(v3028)
  t258 = extract<47:40>(v3028)
  t259 = extract<39:32>(v3028)
  t260 = extract<31:24>(v3028)
  t261 = extract<23:16>(v3028)
  t262 = extract<15:8>(v3028)
  t263 = extract<63:56>(v3054)
  t264 = extract<55:48>(v3054)
  t265 = extract<47:40>(v3054)
  t266 = extract<39:32>(v3054)
  t267 = extract<31:24>(v3054)
  t268 = extract<23:16>(v3054)
  t269 = extract<15:8>(v3054)
  t270 = extract<63:56>(v3097)
  t271 = extract<55:48>(v3097)
  t272 = extract<47:40>(v3097)
  t273 = extract<39:32>(v3097)
  t274 = extract<31:24>(v3097)
  t275 = extract<23:16>(v3097)
  t276 = extract<15:8>(v3097)
  t277 = extract<63:56>(v3110)
  t278 = extract<55:48>(v3110)
  t279 = extract<47:40>(v3110)
  t280 = extract<39:32>(v3110)
  t281 = extract<31:24>(v3110)
  t282 = extract<23:16>(v3110)
  t283 = extract<15:8>(v3110)
  t284 = extract<63:56>(v3123)
  t285 = extract<55:48>(v3123)
  t286 = extract<47:40>(v3123)
  t287 = extract<39:32>(v3123)
  t288 = extract<31:24>(v3123)
  t289 = extract<23:16>(v3123)
  t290 = extract<15:8>(v3123)
  t291 = extract<63:56>(v2792)
  t292 = extract<55:48>(v2792)
  t293 = extract<47:40>(v2792)
  t294 = extract<39:32>(v2792)
  t295 = extract<31:24>(v2792)
  t296 = extract<23:16>(v2792)
  t297 = extract<15:8>(v2792)
  t298 = extract<63:56>(v4259)
  t299 = extract<55:48>(v4259)
  t300 = extract<47:40>(v4259)
  t301 = extract<39:32>(v4259)
  t302 = extract<31:24>(v4259)
  t303 = extract<23:16>(v4259)
  t304 = extract<15:8>(v4259)
  t305 = (extract<31:0>(v5114) & 0x1)
  t306 = extract<63:56>(v5117)
  t307 = extract<55:48>(v5117)
  t308 = extract<47:40>(v5117)
  t309 = extract<39:32>(v5117)
  t310 = extract<31:24>(v5116)
  t311 = extract<23:16>(v5116)
  t312 = extract<15:8>(v5116)
  t313 = extract<63:56>(v5188)
  t314 = extract<55:48>(v5188)
  t315 = extract<47:40>(v5188)
  t316 = extract<39:32>(v5188)
  t317 = extract<31:24>(v5188)
  t318 = extract<23:16>(v5188)
  t319 = extract<15:8>(v5188)
  t320 = extract<63:56>(v5495)
  t321 = extract<55:48>(v5495)
  t322 = extract<47:40>(v5495)
  t323 = extract<39:32>(v5495)
  t324 = extract<31:24>(v5495)
  t325 = extract<23:16>(v5495)
  t326 = extract<15:8>(v5495)
  t327 = extract<63:56>(v5760)
  t328 = extract<55:48>(v5760)
  t329 = extract<47:40>(v5760)
  t330 = extract<39:32>(v5760)
  t331 = extract<31:24>(v5760)
  t332 = extract<23:16>(v5760)
  t333 = extract<15:8>(v5760)
  t334 = extract<63:56>(v5890)
  t335 = extract<55:48>(v5890)
  t336 = extract<47:40>(v5890)
  t337 = extract<39:32>(v5890)
  t338 = extract<31:24>(v5890)
  t339 = extract<23:16>(v5890)
  t340 = extract<15:8>(v5890)
  t341 = (extract<31:0>(v5963) & 0x147d79e)
  t342 = (v5838 - v5831)
  t343 = (extract<31:0>(v5993) | v5970)
  t344 = (v5831 - v5824)
  t345 = (extract<31:0>(v5954) + zext<?>(v6005))
  t346 = (v6011 - v5995)
  t347 = (v6020 + 0x20a3ebcf)
  t348 = extract<63:56>(v5768)
  t349 = extract<55:48>(v5768)
  t350 = extract<47:40>(v5768)
  t351 = extract<39:32>(v5768)
  t352 = extract<31:24>(v5768)
  t353 = extract<23:16>(v5768)
  t354 = extract<15:8>(v5768)
  t355 = extract<63:56>(v6168)
  t356 = extract<55:48>(v6168)
  t357 = extract<47:40>(v6168)
  t358 = extract<39:32>(v6168)
  t359 = extract<31:24>(v6168)
  t360 = extract<23:16>(v6168)
  t361 = extract<15:8>(v6168)
  t362 = extract<63:56>(v6411)
  t363 = extract<55:48>(v6411)
  t364 = extract<47:40>(v6411)
  t365 = extract<39:32>(v6411)
  t366 = extract<31:24>(v6411)
  t367 = extract<23:16>(v6411)
  t368 = extract<15:8>(v6411)
  t369 = extract<63:56>(v6614)
  t370 = extract<55:48>(v6614)
  t371 = extract<47:40>(v6614)
  t372 = extract<39:32>(v6614)
  t373 = extract<31:24>(v6614)
  t374 = extract<23:16>(v6614)
  t375 = extract<15:8>(v6614)
  t376 = extract<63:56>(v6761)
  t377 = extract<55:48>(v6761)
  t378 = extract<47:40>(v6761)
  t379 = extract<39:32>(v6761)
  t380 = extract<31:24>(v6761)
  t381 = extract<23:16>(v6761)
  t382 = extract<15:8>(v6761)
  t383 = extract<63:56>(v6867)
  t384 = extract<55:48>(v6867)
  t385 = extract<47:40>(v6867)
  t386 = extract<39:32>(v6867)
  t387 = extract<31:24>(v6867)
  t388 = extract<23:16>(v6867)
  t389 = extract<15:8>(v6867)
  t390 = extract<63:56>(v6984)
  t391 = extract<55:48>(v6984)
  t392 = extract<47:40>(v6984)
  t393 = extract<39:32>(v6984)
  t394 = extract<31:24>(v6984)
  t395 = extract<23:16>(v6984)
  t396 = extract<15:8>(v6984)
  t397 = extract<63:56>(v7033)
  t398 = extract<55:48>(v7033)
  t399 = extract<47:40>(v7033)
  t400 = extract<39:32>(v7033)
  t401 = extract<31:24>(v7033)
  t402 = extract<23:16>(v7033)
  t403 = extract<15:8>(v7033)
  t404 = extract<7:0>(v7303)
  t405 = (0x2 * extract<7:0>(v7303))
  t406 = (0x3 * extract<7:0>(v7303))
  t407 = (0x4 * extract<7:0>(v7303))
  t408 = (0x5 * extract<7:0>(v7303))
  t409 = (0x6 * extract<7:0>(v7303))
  t410 = (0x7 * extract<7:0>(v7303))
  t411 = (0x8 * extract<7:0>(v7303))
  t412 = (0x9 * extract<7:0>(v7303))
  t413 = (0xa * extract<7:0>(v7303))
  t414 = (0xb * extract<7:0>(v7303))
  t415 = (0xc * extract<7:0>(v7303))
  t416 = (0xd * extract<7:0>(v7303))
  t417 = (0xe * extract<7:0>(v7303))
  t418 = (0xf * extract<7:0>(v7303))
  t419 = (0x10 * extract<7:0>(v7303))
  t420 = (0x11 * extract<7:0>(v7303))
  t421 = (0x12 * extract<7:0>(v7303))
  t422 = (0x13 * extract<7:0>(v7303))
  t423 = (0x14 * extract<7:0>(v7303))
  t424 = (0x15 * extract<7:0>(v7303))
  t425 = (0x16 * extract<7:0>(v7303))
  t426 = (0x17 * extract<7:0>(v7303))
  t427 = (0x18 * extract<7:0>(v7303))
  t428 = (0x19 * extract<7:0>(v7303))
  t429 = (0x1a * extract<7:0>(v7303))
  t430 = (0x1b * extract<7:0>(v7303))
  t431 = (0x1c * extract<7:0>(v7303))
  t432 = (0x1d * extract<7:0>(v7303))
  t433 = (0x1e * extract<7:0>(v7303))
  t434 = (0x1f * extract<7:0>(v7303))
  t435 = (0x20 * extract<7:0>(v7303))
  t436 = (0x21 * extract<7:0>(v7303))
  t437 = (0x22 * extract<7:0>(v7303))
  t438 = (0x23 * extract<7:0>(v7303))
  t439 = (0x24 * extract<7:0>(v7303))
  t440 = (0x25 * extract<7:0>(v7303))
  t441 = (0x26 * extract<7:0>(v7303))
  t442 = (0x27 * extract<7:0>(v7303))
  t443 = (0x28 * extract<7:0>(v7303))
  t444 = (0x29 * extract<7:0>(v7303))
  t445 = (0x2a * extract<7:0>(v7303))
  t446 = (0x2b * extract<7:0>(v7303))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142953b87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14073af37: mov rbp, rsp
    rbp = v2770;

    // 0x14073af41: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14073af49: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14073af99: mov rbx, rdi
    rbx = v2866;

    // 0x14073afb9: mov rsi, rax
    rsi = v2891;

    // 0x14073afbc: mov r10, rax
    r10 = v2891;

    // 0x14073afbf: sub rsi, r8
    rsi = t1;

    // 0x14073afc2: mov rax, rsi
    rax = v2897;

    // 0x14073afc5: sub rax, rdx
    rax = t2;

    // 0x14073afd2: add rdi, rax
    rdi = t3;

    // 0x14073afd5: imul rdi, rcx
    rdi = v2917;

    // 0x14073afd9: add rdx, r8
    rdx = t4;

    // 0x14073afdc: add rdx, rdi
    rdx = t5;

    // 0x14073affd: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14073b002: add rdi, rax
    rdi = v2975;

    // 0x14073b009: add rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14073b018: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14073b023: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14073b035: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14073b044: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14073b04c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14073b05b: mov rdi, r12
    rdi = v2673;

    // 0x14073b065: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x14073b06d: mov r9, qword ptr [rdi + 0xf8]
    r9 = v2053;

    // 0x14073b07b: mov r9, qword ptr [rdi + 0x158]
    r9 = v2059;

    // 0x14073b089: mov r9, qword ptr [rdi + 0x170]
    r9 = v2049;

    // 0x14073b0b2: mov rdx, rsi
    rdx = v2897;

    // 0x14073b0b5: sub rdx, r11
    rdx = t6;

    // 0x14073b0c2: add rdi, rdx
    rdi = t7;

    // 0x14073b0c5: imul rdi, rcx
    rdi = v3170;

    // 0x14073b0d0: add r11, r8
    r11 = t8;

    // 0x14073b0d3: add r11, rdi
    r11 = t9;

    // 0x14073b0e3: sub rsi, r13
    rsi = t10;

    // 0x14073b0f0: add rdx, rsi
    rdx = t11;

    // 0x14073b0f3: imul rdx, rcx
    rdx = v3228;

    // 0x14073b0f7: add r13, r8
    r13 = t12;

    // 0x14073b0fa: add r13, rdx
    r13 = t13;

    // 0x14073b10d: mov rsi, r10
    rsi = v2895;

    // 0x14073b120: imul rdi, rcx
    rdi = v3285;

    // 0x14073b156: mov rsi, rdx
    rsi = v3363;

    // 0x14073b17d: imul rdx, rsi
    rdx = v3405;

    // 0x14073b1b4: mov rdi, rbx
    rdi = v2868;

    // 0x14073b1bb: imul rdx, rbx
    rdx = v3452;

    // 0x14073b1d6: mov rcx, rax
    rcx = v3523;

    // 0x14073b1f6: mov rsi, r12
    rsi = v3095;

    // 0x14073b207: mov rax, rsi
    rax = v3561;

    // 0x14073b20d: mov r14, rax
    r14 = v3572;

    // 0x14073b24c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2836;

    // 0x14073b250: imul rcx, r8
    rcx = v3531;

    // 0x14073b258: imul rbx, rdi
    rbx = v3581;

    // 0x14073b25c: add rax, r14
    rax = v3577;

    // 0x14073b26b: lea rsi, [rax + r9]
    rsi = v3679;

    // 0x14073b272: add r9, r9
    r9 = v3683;

    // 0x14073b275: mov rdi, rsi
    rdi = v3681;

    // 0x14073b278: sub rsi, r9
    rsi = v3681;

    // 0x14073b27e: mov rcx, rax
    rcx = v3663;

    // 0x14073b291: mov r9, rax
    r9 = v3663;

    // 0x14073b2c0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3041;

    // 0x14073b2e8: mov rax, rcx
    rax = v3848;

    // 0x14073b308: imul rcx, r8
    rcx = v3894;

    // 0x14073b31d: mov rsi, r12
    rsi = v3095;

    // 0x14073b320: xor rsi, rax
    rsi = v3935;

    // 0x14073b327: mov rcx, rsi
    rcx = v3946;

    // 0x14073b32e: mov rdx, rsi
    rdx = v3946;

    // 0x14073b345: mov r9, r12
    r9 = v3095;

    // 0x14073b348: mov rbx, r12
    rbx = v3095;

    // 0x14073b34b: xor r9, rsi
    r9 = v3982;

    // 0x14073b352: mov rcx, r9
    rcx = v3995;

    // 0x14073b359: mov rdi, r9
    rdi = v3995;

    // 0x14073b378: mov rsi, r12
    rsi = v3095;

    // 0x14073b37b: xor rsi, rax
    rsi = v4039;

    // 0x14073b382: mov rcx, rsi
    rcx = v4050;

    // 0x14073b389: mov r10, rsi
    r10 = v4050;

    // 0x14073b3b4: mov rsi, r12
    rsi = v3095;

    // 0x14073b3b7: xor rsi, rax
    rsi = v4106;

    // 0x14073b3be: mov rcx, rsi
    rcx = v4117;

    // 0x14073b3c5: mov r10, rsi
    r10 = v4117;

    // 0x14073b410: mov r10, r12
    r10 = v3095;

    // 0x14073b413: xor r10, r9
    r10 = v4217;

    // 0x14073b41a: mov rcx, r10
    rcx = v4228;

    // 0x14073b421: mov r11, r10
    r11 = v4228;

    // 0x14073b435: mov r12, qword ptr [rbp - 0x88]
    r12 = v3054;

    // 0x14073b45c: mov rdi, rdx
    rdi = v4307;

    // 0x14073b469: mov r9, rbx
    r9 = v3986;

    // 0x14073b46c: xor r9, r8
    r9 = v4311;

    // 0x14073b473: mov rcx, r9
    rcx = v4322;

    // 0x14073b47a: mov rdx, r9
    rdx = v4322;

    // 0x14073b49e: mov r8, rbx
    r8 = v3986;

    // 0x14073b4a1: mov r13, rbx
    r13 = v3986;

    // 0x14073b4a4: xor r8, rsi
    r8 = v4380;

    // 0x14073b4ab: mov rcx, r8
    rcx = v4393;

    // 0x14073b4b2: mov r9, r8
    r9 = v4393;

    // 0x14073b4dd: mov r9, rbx
    r9 = v3986;

    // 0x14073b4e0: xor r9, rsi
    r9 = v4449;

    // 0x14073b4e7: mov rcx, r9
    rcx = v4460;

    // 0x14073b4ee: mov r10, r9
    r10 = v4460;

    // 0x14073b51f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3363;

    // 0x14073b534: sub rsi, rax
    rsi = v4555;

    // 0x14073b537: imul rsi, rdi
    rsi = v4557;

    // 0x14073b54b: mov r9, r13
    r9 = v4384;

    // 0x14073b54e: xor r9, r8
    r9 = v4578;

    // 0x14073b555: mov rcx, r9
    rcx = v4589;

    // 0x14073b55c: mov r10, r9
    r10 = v4589;

    // 0x14073b56d: mov r8, r11
    r8 = v4535;

    // 0x14073b589: mov r10, rdi
    r10 = v4662;

    // 0x14073b59a: mov r9, r13
    r9 = v4384;

    // 0x14073b59d: xor r9, r8
    r9 = v4668;

    // 0x14073b5a4: mov rcx, r9
    rcx = v4679;

    // 0x14073b5ab: mov rbx, r9
    rbx = v4679;

    // 0x14073b5cd: add rsi, rax
    rsi = v4565;

    // 0x14073b5d0: mov rax, rbx
    rax = v4737;

    // 0x14073b5e7: add rcx, rsi
    rcx = v4755;

    // 0x14073b5ea: mov r10, rcx
    r10 = v4787;

    // 0x14073b5f7: mov rsi, r12
    rsi = v4259;

    // 0x14073b5fa: xor rsi, rax
    rsi = t14;

    // 0x14073b5fd: imul rsi, rax
    rsi = t15;

    // 0x14073b601: mov rcx, rsi
    rcx = v4808;

    // 0x14073b604: shr rcx, 0x3c
    rcx = t16;

    // 0x14073b608: mov rdx, rsi
    rdx = v4808;

    // 0x14073b60b: shr rdx, 0x20
    rdx = t17;

    // 0x14073b60f: shr rdx, cl
    rdx = t18;

    // 0x14073b612: xor rdx, rsi
    rdx = t19;

    // 0x14073b61f: mov r8, r12
    r8 = v4259;

    // 0x14073b622: xor r8, rdi
    r8 = t20;

    // 0x14073b625: imul r8, rdi
    r8 = t21;

    // 0x14073b629: mov rcx, r8
    rcx = v4855;

    // 0x14073b62c: shr rcx, 0x3c
    rcx = t22;

    // 0x14073b630: mov rsi, r8
    rsi = v4855;

    // 0x14073b633: shr rsi, 0x20
    rsi = t23;

    // 0x14073b637: shr rsi, cl
    rsi = t24;

    // 0x14073b63a: imul rdx, rax
    rdx = t25;

    // 0x14073b63e: xor rsi, r8
    rsi = t26;

    // 0x14073b641: imul rsi, rdi
    rsi = t27;

    // 0x14073b645: xor rsi, rdx
    rsi = t28;

    // 0x14073b652: mov rdi, r12
    rdi = v4259;

    // 0x14073b655: xor rdi, rax
    rdi = t29;

    // 0x14073b658: imul rdi, rax
    rdi = t30;

    // 0x14073b65c: mov rcx, rdi
    rcx = v4917;

    // 0x14073b65f: shr rcx, 0x3c
    rcx = t31;

    // 0x14073b663: mov r8, rdi
    r8 = v4917;

    // 0x14073b666: shr r8, 0x20
    r8 = t32;

    // 0x14073b66a: shr r8, cl
    r8 = t33;

    // 0x14073b677: xor rcx, rsi
    rcx = t34;

    // 0x14073b67a: xor r8, rdi
    r8 = t35;

    // 0x14073b67d: imul r8, rax
    r8 = t36;

    // 0x14073b681: xor r8, rdx
    r8 = t37;

    // 0x14073b68e: xor rsi, r8
    rsi = t38;

    // 0x14073b691: or rsi, rcx
    rsi = t39;

    // 0x14073b69e: mov rdi, r12
    rdi = v4259;

    // 0x14073b6a1: xor rdi, rax
    rdi = t40;

    // 0x14073b6a4: imul rdi, rax
    rdi = t41;

    // 0x14073b6a8: mov rcx, rdi
    rcx = v5000;

    // 0x14073b6ab: shr rcx, 0x3c
    rcx = t42;

    // 0x14073b6af: mov r8, rdi
    r8 = v5000;

    // 0x14073b6b2: shr r8, 0x20
    r8 = t43;

    // 0x14073b6b6: shr r8, cl
    r8 = t44;

    // 0x14073b6b9: xor r8, rdi
    r8 = t45;

    // 0x14073b6bc: imul r8, rax
    r8 = t46;

    // 0x14073b6c0: xor r8, rdx
    r8 = t47;

    // 0x14073b6cd: xor rcx, r8
    rcx = t48;

    // 0x14073b6d0: mov r8, qword ptr [rbp - 0x20]
    r8 = v2868;

    // 0x14073b6f3: imul rbx, rax
    rbx = v5080;

    // 0x14073b6f7: or rcx, rsi
    rcx = t49;

    // 0x14073b6ff: sete cl
    rcx = t50;

    // 0x14073b702: and ecx, r8d
    rcx = t51;

    // 0x14073b705: mov r11, rcx
    r11 = v5117;

    // 0x14073b719: mov rdi, r12
    rdi = v4259;

    // 0x14073b71c: xor rdi, rsi
    rdi = t52;

    // 0x14073b71f: imul rdi, rsi
    rdi = t53;

    // 0x14073b723: mov rcx, rdi
    rcx = v5148;

    // 0x14073b726: shr rcx, 0x3c
    rcx = t54;

    // 0x14073b72a: mov r8, rdi
    r8 = v5148;

    // 0x14073b72d: shr r8, 0x20
    r8 = t55;

    // 0x14073b731: shr r8, cl
    r8 = t56;

    // 0x14073b734: xor r8, rdi
    r8 = t57;

    // 0x14073b737: imul r8, rsi
    r8 = t58;

    // 0x14073b73b: xor r8, rdx
    r8 = t59;

    // 0x14073b745: mov rcx, r8
    rcx = v5188;

    // 0x14073b748: mov rax, r10
    rax = v4795;

    // 0x14073b752: sub rcx, r10
    rcx = t60;

    // 0x14073b755: sub rcx, rbx
    rcx = t61;

    // 0x14073b762: add rdx, rcx
    rdx = t62;

    // 0x14073b76f: mov r8, r13
    r8 = v4384;

    // 0x14073b772: xor r8, rdi
    r8 = v5247;

    // 0x14073b779: mov rcx, r8
    rcx = v5258;

    // 0x14073b780: mov rsi, r8
    rsi = v5258;

    // 0x14073b797: mov r14, r13
    r14 = v4384;

    // 0x14073b79a: xor r14, r10
    r14 = v5294;

    // 0x14073b7a1: mov rcx, r14
    rcx = v5305;

    // 0x14073b7a8: mov r8, r14
    r8 = v5305;

    // 0x14073b7ca: mov r10, r13
    r10 = v4384;

    // 0x14073b7cd: xor r10, rdi
    r10 = v5356;

    // 0x14073b7d4: mov rcx, r10
    rcx = v5367;

    // 0x14073b7db: mov r14, r10
    r14 = v5367;

    // 0x14073b809: imul rdx, r11
    rdx = t63;

    // 0x14073b80d: mov r9, qword ptr [rbp - 0x28]
    r9 = v2836;

    // 0x14073b817: lea rdi, [rbx + rdx]
    rdi = t64;

    // 0x14073b81b: add rdi, rax
    rdi = t65;

    // 0x14073b828: sub r10, rdi
    r10 = t66;

    // 0x14073b833: imul r10, rax
    r10 = v5459;

    // 0x14073b844: mov r8, qword ptr [rbp - 0x58]
    r8 = v3297;

    // 0x14073b848: mov rax, qword ptr [rcx + r8]
    rax = v4259;

    // 0x14073b861: mov r15, r13
    r15 = v4384;

    // 0x14073b864: mov rax, r13
    rax = v4384;

    // 0x14073b86e: xor r15, r14
    r15 = v5510;

    // 0x14073b875: mov rcx, r15
    rcx = v5534;

    // 0x14073b87c: mov r13, r15
    r13 = v5534;

    // 0x14073b886: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3494;

    // 0x14073b88a: mov r11, qword ptr [rbp - 0x40]
    r11 = v3644;

    // 0x14073b88e: mov r12, qword ptr [rbp - 0x38]
    r12 = v3916;

    // 0x14073b8c1: mov r12, r9
    r12 = v5621;

    // 0x14073b8ce: xor rax, r8
    rax = v5630;

    // 0x14073b8d5: mov rcx, rax
    rcx = v5639;

    // 0x14073b8dc: mov r13, rax
    r13 = v5639;

    // 0x14073b8fa: sub r13, rdx
    r13 = t67;

    // 0x14073b8fd: sub r13, r10
    r13 = t68;

    // 0x14073b90a: add rax, r13
    rax = t69;

    // 0x14073b90d: mov r15, qword ptr [rbp - 0x98]
    r15 = v3015;

    // 0x14073b914: add rdi, r15
    rdi = t70;

    // 0x14073b917: add rdi, r10
    rdi = t71;

    // 0x14073b924: add rcx, rdi
    rcx = t72;

    // 0x14073b92b: add rcx, rax
    rcx = v5748;

    // 0x14073b92e: mov r11, rcx
    r11 = v5760;

    // 0x14073b93f: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5495;

    // 0x14073b946: mov rcx, r13
    rcx = v5783;

    // 0x14073b949: and rcx, rax
    rcx = t73;

    // 0x14073b94c: add rcx, rcx
    rcx = t74;

    // 0x14073b94f: add rax, r13
    rax = t75;

    // 0x14073b952: mov rdx, rax
    rdx = v5802;

    // 0x14073b955: sub rax, rcx
    rax = t76;

    // 0x14073b962: mov rsi, r13
    rsi = v5783;

    // 0x14073b965: and rsi, rcx
    rsi = t77;

    // 0x14073b968: and rdx, rcx
    rdx = t78;

    // 0x14073b96b: and rax, rcx
    rax = t79;

    // 0x14073b978: mov r10, qword ptr [rbp - 0x80]
    r10 = v2794;

    // 0x14073b994: mov rcx, rdi
    rcx = v5869;

    // 0x14073b997: xor rcx, qword ptr [rbp - 0xb8]
    rcx = t80;

    // 0x14073b9a2: mov r9, qword ptr [rbp - 0x60]
    r9 = v3028;

    // 0x14073b9a6: sub rcx, r9
    rcx = t81;

    // 0x14073b9a9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4708;

    // 0x14073b9b0: mov rdi, r14
    rdi = v5918;

    // 0x14073b9b3: or rdi, qword ptr [rbp - 0x18]
    rdi = v4537;

    // 0x14073b9bb: imul rcx, rdi
    rcx = v5910;

    // 0x14073b9bf: add r9, rcx
    r9 = t82;

    // 0x14073b9c2: mov rdi, r13
    rdi = v5783;

    // 0x14073b9c5: shr rdi, 0x22
    rdi = t83;

    // 0x14073b9c9: mov r8, r13
    r8 = v5783;

    // 0x14073b9cc: shr r8, 0x21
    r8 = t84;

    // 0x14073b9d0: and r8d, 0x147d79e
    r8 = t85;

    // 0x14073b9dc: seta bl
    rbx = t86;

    // 0x14073b9df: or ebx, r8d
    rbx = t87;

    // 0x14073b9e5: adc edi, 0
    rdi = t88;

    // 0x14073b9e8: sub edi, ebx
    rdi = t89;

    // 0x14073b9ea: add edi, 0x20a3ebcf
    rdi = t90;

    // 0x14073b9f0: shl rdi, 0x22
    rdi = t91;

    // 0x14073b9f4: sub rax, r9
    rax = t92;

    // 0x14073b9f7: add rax, rdi
    rax = t93;

    // 0x14073b9fa: imul rax, qword ptr [rbp - 0x10]
    rax = v6053;

    // 0x14073b9ff: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3041;

    // 0x14073ba03: sub rsi, r9
    rsi = t94;

    // 0x14073ba06: lea rdx, [r9 + rax]
    rdx = t95;

    // 0x14073ba0a: add rcx, rax
    rcx = t96;

    // 0x14073ba0d: sub rsi, rax
    rsi = t97;

    // 0x14073ba10: neg rcx
    rcx = t98;

    // 0x14073ba13: mov rax, rcx
    rax = v6093;

    // 0x14073ba16: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5117;

    // 0x14073ba1d: imul rax, r8
    rax = t99;

    // 0x14073ba21: add rdx, rax
    rdx = t100;

    // 0x14073ba24: sub rsi, rax
    rsi = t101;

    // 0x14073ba27: sub rcx, rax
    rcx = t102;

    // 0x14073ba2a: imul rsi, qword ptr [rbp - 0x20]
    rsi = v6117;

    // 0x14073ba2f: add rdx, rsi
    rdx = t103;

    // 0x14073ba32: sub rcx, rsi
    rcx = t104;

    // 0x14073ba40: add rcx, rdx
    rcx = v6137;

    // 0x14073ba43: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x14073ba51: mov rcx, rax
    rcx = v6176;

    // 0x14073ba75: or rdx, r12
    rdx = v5628;

    // 0x14073ba7c: mov rax, qword ptr [rbp - 0x70]
    rax = v2977;

    // 0x14073ba84: add rax, r9
    rax = v6204;

    // 0x14073ba95: mov rsi, r10
    rsi = v5847;

    // 0x14073ba9f: mov rax, r15
    rax = v5728;

    // 0x14073baa2: sub rax, qword ptr [rbp - 0xb0]
    rax = t105;

    // 0x14073baa9: sub rax, rcx
    rax = t106;

    // 0x14073bab6: add r11, rax
    r11 = t107;

    // 0x14073bab9: add r11, qword ptr [rbp - 0x48]
    r11 = t108;

    // 0x14073babd: add rax, qword ptr [rbp - 0xf0]
    rax = t109;

    // 0x14073bac4: mov rcx, r14
    rcx = v5918;

    // 0x14073bacb: sub rax, r11
    rax = v6344;

    // 0x14073bad8: add rdx, rax
    rdx = t110;

    // 0x14073badb: mov rax, rdx
    rax = v6368;

    // 0x14073bafa: add r10, rdi
    r10 = v6384;

    // 0x14073bafd: imul r10, qword ptr [rbp - 0x18]
    r10 = v6386;

    // 0x14073bb06: mov rdx, r8
    rdx = v6103;

    // 0x14073bb09: imul rax, r8
    rax = t111;

    // 0x14073bb29: sub rdi, rax
    rdi = v6426;

    // 0x14073bb39: mov rax, qword ptr [rbp - 0x10]
    rax = v5088;

    // 0x14073bb3d: imul r8, rax
    r8 = v6469;

    // 0x14073bb55: imul rbx, rdx
    rbx = t112;

    // 0x14073bb59: or rdx, rax
    rdx = t113;

    // 0x14073bb5c: mov rax, qword ptr [rbp - 0x88]
    rax = v3054;

    // 0x14073bb63: mov r14, r13
    r14 = v5783;

    // 0x14073bb66: sub r14, rax
    r14 = t114;

    // 0x14073bb69: imul r14, rdx
    r14 = t115;

    // 0x14073bb7a: sub r13, rax
    r13 = t116;

    // 0x14073bb7d: mov rsi, rax
    rsi = v6523;

    // 0x14073bb80: sub r13, r14
    r13 = t117;

    // 0x14073bb83: mov r12, r14
    r12 = v6535;

    // 0x14073bb90: add rax, r13
    rax = t118;

    // 0x14073bb93: mov r14, qword ptr [rbp - 0x20]
    r14 = v5467;

    // 0x14073bb97: imul rax, r14
    rax = v6570;

    // 0x14073bb9b: add rax, r12
    rax = t119;

    // 0x14073bb9e: add rsi, rax
    rsi = t120;

    // 0x14073bba1: neg rax
    rax = t121;

    // 0x14073bba4: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5628;

    // 0x14073bbaf: add rax, rsi
    rax = v6592;

    // 0x14073bbb2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x14073bbc0: mov rax, qword ptr [rbp - 0x68]
    rax = v6214;

    // 0x14073bbc7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3333;

    // 0x14073bbce: or rsi, rax
    rsi = v6637;

    // 0x14073bbd1: or rsi, rcx
    rsi = v6352;

    // 0x14073bbd4: mov rax, qword ptr [rbp - 0xe8]
    rax = v4384;

    // 0x14073bbdb: mov r8, qword ptr [rbp - 0x38]
    r8 = v5849;

    // 0x14073bbef: or rsi, rdx
    rsi = v6516;

    // 0x14073bbf2: mov r13, rsi
    r13 = v6682;

    // 0x14073bbf5: imul r13, rax
    r13 = t122;

    // 0x14073bbf9: add r8, r13
    r8 = t123;

    // 0x14073bbfc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3848;

    // 0x14073bc03: sub rcx, r8
    rcx = t124;

    // 0x14073bc06: add rcx, r12
    rcx = t125;

    // 0x14073bc09: sub rax, r13
    rax = t126;

    // 0x14073bc0c: add r13, qword ptr [rbp - 0x40]
    r13 = t127;

    // 0x14073bc10: imul rcx, r14
    rcx = v6713;

    // 0x14073bc14: sub rax, rcx
    rax = t128;

    // 0x14073bc17: add r13, rcx
    r13 = t129;

    // 0x14073bc1e: add r13, rax
    r13 = v6749;

    // 0x14073bc36: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3097;

    // 0x14073bc3d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5890;

    // 0x14073bc41: sub r13, rcx
    r13 = t130;

    // 0x14073bc44: imul rsi, r13
    rsi = t131;

    // 0x14073bc48: sub rax, rcx
    rax = t132;

    // 0x14073bc4b: sub rax, rsi
    rax = t133;

    // 0x14073bc58: add r12, rax
    r12 = t134;

    // 0x14073bc5b: lea rax, [rsi + rcx]
    rax = t135;

    // 0x14073bc5f: sub r13, rsi
    r13 = t136;

    // 0x14073bc62: mov rcx, r14
    rcx = v6578;

    // 0x14073bc65: imul r12, r14
    r12 = v6823;

    // 0x14073bc69: add rax, r12
    rax = t137;

    // 0x14073bc6c: sub r13, r12
    r13 = t138;

    // 0x14073bc73: add r13, rax
    r13 = v6847;

    // 0x14073bc7d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6243;

    // 0x14073bc89: add rsi, r9
    rsi = v6204;

    // 0x14073bc93: or rdx, qword ptr [rbp - 0x28]
    rdx = t139;

    // 0x14073bc97: mov rax, qword ptr [rbp - 0x110]
    rax = v3123;

    // 0x14073bc9e: mov r14, qword ptr [rbp - 0x118]
    r14 = v3110;

    // 0x14073bca5: sub r14, rax
    r14 = t140;

    // 0x14073bca8: imul rdx, r14
    rdx = t141;

    // 0x14073bcac: sub r9, rax
    r9 = t142;

    // 0x14073bcaf: sub r9, rdx
    r9 = t143;

    // 0x14073bcb2: imul r9, rcx
    r9 = v6942;

    // 0x14073bcb6: mov r14, rcx
    r14 = v6841;

    // 0x14073bcb9: add r9, rdx
    r9 = t144;

    // 0x14073bcbc: add rax, r9
    rax = t145;

    // 0x14073bcbf: neg r9
    r9 = t146;

    // 0x14073bcc6: add r9, rax
    r9 = v6964;

    // 0x14073bcd0: mov rax, qword ptr [rbp - 0x78]
    rax = v6290;

    // 0x14073bcd4: add rax, qword ptr [rbp - 0xb0]
    rax = t147;

    // 0x14073bcdb: add rax, r11
    rax = v7005;

    // 0x14073bcde: mov rcx, rax
    rcx = v7013;

    // 0x14073bceb: add rax, rcx
    rax = t148;

    // 0x14073bcee: add rax, qword ptr [rbp - 0x48]
    rax = t149;

    // 0x14073bcf9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3069;

    // 0x14073bd00: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4173;

    // 0x14073bd17: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3015;

    // 0x14073bd2e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4351;

    // 0x14073bd39: add rcx, rax
    rcx = v7086;

    // 0x14073bd51: sub rdi, rbx
    rdi = t150;

    // 0x14073bd5e: add rcx, rdi
    rcx = t151;

    // 0x14073bd61: imul rcx, r14
    rcx = v7135;

    // 0x14073bd65: sub rdi, rcx
    rdi = t152;

    // 0x14073bd72: add rsi, rdi
    rsi = t153;

    // 0x14073bd79: add rax, rdx
    rax = v7052;

    // 0x14073bd80: add rax, qword ptr [rbp - 0x70]
    rax = v7177;

    // 0x14073bd88: add rax, rbx
    rax = t154;

    // 0x14073bd8b: add rax, rcx
    rax = t155;

    // 0x14073bd8e: add rax, rsi
    rax = v7209;

    // 0x14073bd9b: add rcx, rax
    rcx = t156;

    // 0x14073bd9e: add rcx, qword ptr [rbp - 0x58]
    rcx = t157;

    // 0x14073bda2: mov r12, r10
    r12 = v6622;

    // 0x14073bdac: pop rbp
    rbp = v2057;

    // 0x14045e483: mov rsp, r12
    rsp = v7243;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6168;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6267;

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
    rsi = v6614;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6761;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6867;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6892;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v6984;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045e493: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403937ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142953b98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142953ba9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14073af36: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14073af68: cmp r15, rax
    *(bytes<0>*)<sym> = 0x18194e2ab7095bc3;

    // 0x14073af7b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x18194e2ab7095bc4;

    // 0x14073af82: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2836;

    // 0x14073af92: cmp r15, rax
    *(bytes<0>*)<sym> = 0x68066ff0bfc46f9e;

    // 0x14073afa6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x68066ff0bfc46f9d;

    // 0x14073afec: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2947;

    // 0x14073b005: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t242;
    *(uint8_t*)0x7fff001fedc6 = t243;
    *(uint8_t*)0x7fff001fedc5 = t244;
    *(uint8_t*)0x7fff001fedc4 = t245;
    *(uint8_t*)0x7fff001fedc3 = t246;
    *(uint8_t*)0x7fff001fedc2 = t247;
    *(uint8_t*)0x7fff001fedc1 = t248;
    *(uint64_t*)0x7fff001fedc0 = v2977;

    // 0x14073b011: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t249;
    *(uint8_t*)0x7fff001fed16 = t250;
    *(uint8_t*)0x7fff001fed15 = t251;
    *(uint8_t*)0x7fff001fed14 = t252;
    *(uint8_t*)0x7fff001fed13 = t253;
    *(uint8_t*)0x7fff001fed12 = t254;
    *(uint8_t*)0x7fff001fed11 = t255;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x14073b01c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x75;
    *(uint8_t*)0x7fff001fed9e = 0x41;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xa0;
    *(uint8_t*)0x7fff001fed9b = 0xf6;
    *(uint8_t*)0x7fff001fed9a = 0xa9;
    *(uint8_t*)0x7fff001fed99 = 0xcb;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x14073b028: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t256;
    *(uint8_t*)0x7fff001fedd6 = t257;
    *(uint8_t*)0x7fff001fedd5 = t258;
    *(uint8_t*)0x7fff001fedd4 = t259;
    *(uint8_t*)0x7fff001fedd3 = t260;
    *(uint8_t*)0x7fff001fedd2 = t261;
    *(uint8_t*)0x7fff001fedd1 = t262;
    *(uint64_t*)0x7fff001fedd0 = v3028;

    // 0x14073b031: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3041;

    // 0x14073b03d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t263;
    *(uint8_t*)0x7fff001fedae = t264;
    *(uint8_t*)0x7fff001fedad = t265;
    *(uint8_t*)0x7fff001fedac = t266;
    *(uint8_t*)0x7fff001fedab = t267;
    *(uint8_t*)0x7fff001fedaa = t268;
    *(uint8_t*)0x7fff001feda9 = t269;
    *(uint64_t*)0x7fff001feda8 = v3054;

    // 0x14073b054: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3069;

    // 0x14073b05e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14073b074: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t270;
    *(uint8_t*)0x7fff001fed7e = t271;
    *(uint8_t*)0x7fff001fed7d = t272;
    *(uint8_t*)0x7fff001fed7c = t273;
    *(uint8_t*)0x7fff001fed7b = t274;
    *(uint8_t*)0x7fff001fed7a = t275;
    *(uint8_t*)0x7fff001fed79 = t276;
    *(uint64_t*)0x7fff001fed78 = v3097;

    // 0x14073b082: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t277;
    *(uint8_t*)0x7fff001fed1e = t278;
    *(uint8_t*)0x7fff001fed1d = t279;
    *(uint8_t*)0x7fff001fed1c = t280;
    *(uint8_t*)0x7fff001fed1b = t281;
    *(uint8_t*)0x7fff001fed1a = t282;
    *(uint8_t*)0x7fff001fed19 = t283;
    *(uint64_t*)0x7fff001fed18 = v3110;

    // 0x14073b090: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t284;
    *(uint8_t*)0x7fff001fed26 = t285;
    *(uint8_t*)0x7fff001fed25 = t286;
    *(uint8_t*)0x7fff001fed24 = t287;
    *(uint8_t*)0x7fff001fed23 = t288;
    *(uint8_t*)0x7fff001fed22 = t289;
    *(uint8_t*)0x7fff001fed21 = t290;
    *(uint64_t*)0x7fff001fed20 = v3123;

    // 0x14073b0a1: mov qword ptr [rdi + rdx], r12
    *(uint64_t*)0x7fff001fed08 = v3095;

    // 0x14073b0c9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t291;
    *(uint8_t*)0x7fff001fed86 = t292;
    *(uint8_t*)0x7fff001fed85 = t293;
    *(uint8_t*)0x7fff001fed84 = t294;
    *(uint8_t*)0x7fff001fed83 = t295;
    *(uint8_t*)0x7fff001fed82 = t296;
    *(uint8_t*)0x7fff001fed81 = t297;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14073b127: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3297;

    // 0x14073b137: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7a0f03a966ce506b;

    // 0x14073b13d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3333;

    // 0x14073b150: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7a0f03a966ce506c;

    // 0x14073b159: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3363;

    // 0x14073b1b7: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2868;

    // 0x14073b1c2: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3494;

    // 0x14073b254: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3644;

    // 0x14073b2a8: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073b2b0: cmp rdi, r9
    *(bytes<0>*)<sym> = v3742;

    // 0x14073b2c4: mov qword ptr [rax + r11], rdi
    *(uint64_t*)0x7fff001fed08 = v3812;

    // 0x14073b2d7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xf;
    *(uint8_t*)0x7fff001fed36 = 0xf5;
    *(uint8_t*)0x7fff001fed35 = 0x48;
    *(uint8_t*)0x7fff001fed34 = 0x43;
    *(uint8_t*)0x7fff001fed33 = 0x89;
    *(uint8_t*)0x7fff001fed32 = 0x9;
    *(uint8_t*)0x7fff001fed31 = 0x9f;
    *(uint64_t*)0x7fff001fed30 = v3848;

    // 0x14073b30f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3916;

    // 0x14073b3e9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x84;
    *(uint8_t*)0x7fff001fed3e = 0x89;
    *(uint8_t*)0x7fff001fed3d = 0xef;
    *(uint8_t*)0x7fff001fed3c = 0xca;
    *(uint8_t*)0x7fff001fed3b = 0xc1;
    *(uint8_t*)0x7fff001fed3a = 0xcc;
    *(uint8_t*)0x7fff001fed39 = 0xcf;
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x14073b43c: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fed0f = t298;
    *(uint8_t*)0x7fff001fed0e = t299;
    *(uint8_t*)0x7fff001fed0d = t300;
    *(uint8_t*)0x7fff001fed0c = t301;
    *(uint8_t*)0x7fff001fed0b = t302;
    *(uint8_t*)0x7fff001fed0a = t303;
    *(uint8_t*)0x7fff001fed09 = t304;
    *(uint64_t*)0x7fff001fed08 = v4259;

    // 0x14073b456: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x33867cfe35d877fd;

    // 0x14073b486: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4351;

    // 0x14073b519: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x14073b526: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4537;

    // 0x14073b582: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5113aded0c7803cf;

    // 0x14073b5b8: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4708;

    // 0x14073b5c9: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4737;

    // 0x14073b6da: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xdc;
    *(uint8_t*)0x7fff001fedb6 = 0x29;
    *(uint8_t*)0x7fff001fedb5 = 0x89;
    *(uint8_t*)0x7fff001fedb4 = 0xab;
    *(uint8_t*)0x7fff001fedb3 = 0x49;
    *(uint8_t*)0x7fff001fedb2 = 0xab;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x14073b6ef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5088;

    // 0x14073b702: and ecx, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x14073b708: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t306;
    *(uint8_t*)0x7fff001fed66 = t307;
    *(uint8_t*)0x7fff001fed65 = t308;
    *(uint8_t*)0x7fff001fed64 = t309;
    *(uint8_t*)0x7fff001fed63 = t310;
    *(uint8_t*)0x7fff001fed62 = t311;
    *(uint8_t*)0x7fff001fed61 = t312;
    *(uint64_t*)0x7fff001fed60 = v5117;

    // 0x14073b73e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t313;
    *(uint8_t*)0x7fff001fed46 = t314;
    *(uint8_t*)0x7fff001fed45 = t315;
    *(uint8_t*)0x7fff001fed44 = t316;
    *(uint8_t*)0x7fff001fed43 = t317;
    *(uint8_t*)0x7fff001fed42 = t318;
    *(uint8_t*)0x7fff001fed41 = t319;
    *(uint64_t*)0x7fff001fed40 = v5188;

    // 0x14073b74b: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x73;
    *(uint8_t*)0x7fff001fed76 = 0x5a;
    *(uint8_t*)0x7fff001fed75 = 0xf5;
    *(uint8_t*)0x7fff001fed74 = 0xca;
    *(uint8_t*)0x7fff001fed73 = 0x3c;
    *(uint8_t*)0x7fff001fed72 = 0xe3;
    *(uint8_t*)0x7fff001fed71 = 0x33;
    *(uint64_t*)0x7fff001fed70 = v4795;

    // 0x14073b82f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5467;

    // 0x14073b84c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t320;
    *(uint8_t*)0x7fff001fed6e = t321;
    *(uint8_t*)0x7fff001fed6d = t322;
    *(uint8_t*)0x7fff001fed6c = t323;
    *(uint8_t*)0x7fff001fed6b = t324;
    *(uint8_t*)0x7fff001fed6a = t325;
    *(uint8_t*)0x7fff001fed69 = t326;
    *(uint64_t*)0x7fff001fed68 = v5495;

    // 0x14073b867: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4384;

    // 0x14073b892: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v5567;

    // 0x14073b8ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcb87fef3e7c96f85;

    // 0x14073b931: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t327;
    *(uint8_t*)0x7fff001fedde = t328;
    *(uint8_t*)0x7fff001feddd = t329;
    *(uint8_t*)0x7fff001feddc = t330;
    *(uint8_t*)0x7fff001feddb = t331;
    *(uint8_t*)0x7fff001fedda = t332;
    *(uint8_t*)0x7fff001fedd9 = t333;
    *(uint64_t*)0x7fff001fedd8 = v5760;

    // 0x14073b97f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xc1;
    *(uint8_t*)0x7fff001fedfe = 0xd;
    *(uint8_t*)0x7fff001fedfd = 0xc2;
    *(uint8_t*)0x7fff001fedfc = 0xab;
    *(uint8_t*)0x7fff001fedfb = 0xaf;
    *(uint8_t*)0x7fff001fedfa = 0x29;
    *(uint8_t*)0x7fff001fedf9 = 0x89;
    *(uint64_t*)0x7fff001fedf8 = v5849;

    // 0x14073b990: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xf;
    *(uint8_t*)0x7fff001fedf6 = 0x7e;
    *(uint8_t*)0x7fff001fedf5 = 0x4c;
    *(uint8_t*)0x7fff001fedf4 = 0x76;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0x29;
    *(uint8_t*)0x7fff001fedf1 = 0xb8;
    *(uint64_t*)0x7fff001fedf0 = v5869;

    // 0x14073b99e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v5890;

    // 0x14073b9b7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5922;

    // 0x14073b9d0: and r8d, 0x147d79e
    *(bytes<0>*)<sym> = t341;

    // 0x14073b9d9: cmp rax, rdx
    *(bytes<0>*)<sym> = t342;

    // 0x14073b9df: or ebx, r8d
    *(bytes<0>*)<sym> = t343;

    // 0x14073b9e2: cmp rdx, rsi
    *(bytes<0>*)<sym> = t344;

    // 0x14073b9e5: adc edi, 0
    *(bytes<0>*)<sym> = t345;

    // 0x14073b9e8: sub edi, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x14073b9ea: add edi, 0x20a3ebcf
    *(bytes<0>*)<sym> = t347;

    // 0x14073ba35: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5628;

    // 0x14073ba4a: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t348;
    *(uint8_t*)0x7fff001fee46 = t349;
    *(uint8_t*)0x7fff001fee45 = t350;
    *(uint8_t*)0x7fff001fee44 = t351;
    *(uint8_t*)0x7fff001fee43 = t352;
    *(uint8_t*)0x7fff001fee42 = t353;
    *(uint8_t*)0x7fff001fee41 = t354;
    *(uint64_t*)0x7fff001fee40 = v5768;

    // 0x14073ba4d: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
    *(uint64_t*)0x7fff001fee48 = v6168;

    // 0x14073ba68: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6214;

    // 0x14073ba78: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6243;

    // 0x14073ba87: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6267;

    // 0x14073ba9b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xd5;
    *(uint8_t*)0x7fff001fedbe = 0xa3;
    *(uint8_t*)0x7fff001fedbd = 0x83;
    *(uint8_t*)0x7fff001fedbc = 0x32;
    *(uint8_t*)0x7fff001fedbb = 0x11;
    *(uint8_t*)0x7fff001fedba = 0xa2;
    *(uint8_t*)0x7fff001fedb9 = 0x4c;
    *(uint64_t*)0x7fff001fedb8 = v6290;

    // 0x14073bb02: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x8c;
    *(uint8_t*)0x7fff001fee1e = 0xa5;
    *(uint8_t*)0x7fff001fee1d = 0xa;
    *(uint8_t*)0x7fff001fee1c = 0x35;
    *(uint8_t*)0x7fff001fee1b = 0xc3;
    *(uint8_t*)0x7fff001fee1a = 0x24;
    *(uint8_t*)0x7fff001fee19 = 0x86;
    *(uint64_t*)0x7fff001fee18 = v6394;

    // 0x14073bb0d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v6411;

    // 0x14073bb25: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6444;

    // 0x14073bb41: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0x98;
    *(uint8_t*)0x7fff001fedd5 = 0x8b;
    *(uint8_t*)0x7fff001fedd4 = 0xad;
    *(uint8_t*)0x7fff001fedd3 = 0x12;
    *(uint8_t*)0x7fff001fedd2 = 0x1d;
    *(uint8_t*)0x7fff001fedd1 = 0x3a;
    *(uint64_t*)0x7fff001fedd0 = v6479;

    // 0x14073bbb9: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t369;
    *(uint8_t*)0x7fff001feece = t370;
    *(uint8_t*)0x7fff001feecd = t371;
    *(uint8_t*)0x7fff001feecc = t372;
    *(uint8_t*)0x7fff001feecb = t373;
    *(uint8_t*)0x7fff001feeca = t374;
    *(uint8_t*)0x7fff001feec9 = t375;
    *(uint64_t*)0x7fff001feec8 = v6614;

    // 0x14073bc21: mov qword ptr [r10 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
    *(uint64_t*)0x7fff001fef30 = v6761;

    // 0x14073bc76: mov qword ptr [r10 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v6867;

    // 0x14073bc8c: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6892;

    // 0x14073bcc9: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v6984;

    // 0x14073bcf2: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t397;
    *(uint8_t*)0x7fff001fefde = t398;
    *(uint8_t*)0x7fff001fefdd = t399;
    *(uint8_t*)0x7fff001fefdc = t400;
    *(uint8_t*)0x7fff001fefdb = t401;
    *(uint8_t*)0x7fff001fefda = t402;
    *(uint8_t*)0x7fff001fefd9 = t403;
    *(uint64_t*)0x7fff001fefd8 = v7033;

    // 0x14073bd3c: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v7100;

    // 0x14045e486: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14045e48b;

    // 0x14045e493: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x14045e497;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t404;
    *(uint8_t*)0xff5484389099fd7 = t404;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t405;
    *(uint8_t*)0xff5484389099fd7 = t405;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t406;
    *(uint8_t*)0xff5484389099fd7 = t406;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t407;
    *(uint8_t*)0xff5484389099fd7 = t407;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t408;
    *(uint8_t*)0xff5484389099fd7 = t408;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t409;
    *(uint8_t*)0xff5484389099fd7 = t409;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t410;
    *(uint8_t*)0xff5484389099fd7 = t410;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t411;
    *(uint8_t*)0xff5484389099fd7 = t411;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t412;
    *(uint8_t*)0xff5484389099fd7 = t412;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t413;
    *(uint8_t*)0xff5484389099fd7 = t413;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t414;
    *(uint8_t*)0xff5484389099fd7 = t414;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t415;
    *(uint8_t*)0xff5484389099fd7 = t415;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t416;
    *(uint8_t*)0xff5484389099fd7 = t416;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t417;
    *(uint8_t*)0xff5484389099fd7 = t417;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t418;
    *(uint8_t*)0xff5484389099fd7 = t418;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t419;
    *(uint8_t*)0xff5484389099fd7 = t419;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t420;
    *(uint8_t*)0xff5484389099fd7 = t420;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t421;
    *(uint8_t*)0xff5484389099fd7 = t421;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t422;
    *(uint8_t*)0xff5484389099fd7 = t422;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t423;
    *(uint8_t*)0xff5484389099fd7 = t423;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t424;
    *(uint8_t*)0xff5484389099fd7 = t424;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t425;
    *(uint8_t*)0xff5484389099fd7 = t425;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t426;
    *(uint8_t*)0xff5484389099fd7 = t426;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t427;
    *(uint8_t*)0xff5484389099fd7 = t427;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t428;
    *(uint8_t*)0xff5484389099fd7 = t428;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t429;
    *(uint8_t*)0xff5484389099fd7 = t429;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t430;
    *(uint8_t*)0xff5484389099fd7 = t430;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t431;
    *(uint8_t*)0xff5484389099fd7 = t431;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t432;
    *(uint8_t*)0xff5484389099fd7 = t432;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t433;
    *(uint8_t*)0xff5484389099fd7 = t433;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t434;
    *(uint8_t*)0xff5484389099fd7 = t434;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t435;
    *(uint8_t*)0xff5484389099fd7 = t435;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t436;
    *(uint8_t*)0xff5484389099fd7 = t436;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t437;
    *(uint8_t*)0xff5484389099fd7 = t437;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t438;
    *(uint8_t*)0xff5484389099fd7 = t438;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t439;
    *(uint8_t*)0xff5484389099fd7 = t439;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t440;
    *(uint8_t*)0xff5484389099fd7 = t440;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t441;
    *(uint8_t*)0xff5484389099fd7 = t441;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t442;
    *(uint8_t*)0xff5484389099fd7 = t442;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t443;
    *(uint8_t*)0xff5484389099fd7 = t443;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t444;
    *(uint8_t*)0xff5484389099fd7 = t444;

    // 0xff548438909a029: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t445;
    *(uint8_t*)0xff5484389099fd7 = t445;

    // 0xff548438909a02b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t446;
    *(uint8_t*)0xff5484389099fd7 = t446;
```
