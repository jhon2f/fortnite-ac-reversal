# Devirtualized pseudocode — chain driver_1403ac9d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac9d8` |
| seed | `0xb9fb4be801111a52` |
| insns_emulated | `3712` |
| expected_insns | `1273` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1da4012f6d27de0f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1211 |
| raw mem_writes | 6308 |
| stmts after lifting | 2927 |
| constant-only writes before fold | 1452 |
| constant-only writes after fold  | 1452 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 772 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x7fb6b6f2cc479256
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x1da4012f6d27de11
```

## CSE common sub-expressions

```
    t1 = (v3859 ^ v3857)
    t2 = (v3863 * v3857)
    t3 = (v3874 >> 0x3c)
    t4 = (v3883 >> 0x20)
    t5 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
    t6 = (v3892 ^ v3870)
    t7 = (v3908 ^ v3906)
    t8 = (v3912 * v3906)
    t9 = (v3923 >> 0x3c)
   t10 = (v3932 >> 0x20)
   t11 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t12 = (v3899 * v3857)
   t13 = (v3941 ^ v3919)
   t14 = (v3952 * v3906)
   t15 = (v3948 ^ v3959)
   t16 = (v3970 ^ v3963)
   t17 = concat(0x0, ((v3984 == 0) ? 0x1 : 0x0))
   t18 = (v4001 ^ v3999)
   t19 = (v4014 * v3999)
   t20 = (v4025 >> 0x3c)
   t21 = (v4034 >> 0x20)
   t22 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t23 = (v4043 ^ v4021)
   t24 = (v4050 * v3999)
   t25 = (v4057 ^ v3959)
   t26 = (v4079 ^ v4061)
   t27 = concat(0x0, ((v4093 == 0) ? 0x1 : 0x0))
   t28 = (v4110 ^ v4108)
   t29 = (v4112 * v4108)
   t30 = (v4123 >> 0x3c)
   t31 = (v4132 >> 0x20)
   t32 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
   t33 = (v4141 ^ v4119)
   t34 = (v4148 * v4108)
   t35 = (v4155 ^ v3959)
   t36 = concat(0x0, ((v4188 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v4188 == 0) ? 0x1 : 0x0))
   t38 = (v4565 * v4550)
   t39 = (v4573 ^ v4571)
   t40 = (v4575 * v4571)
   t41 = (v4586 >> 0x3c)
   t42 = (v4595 >> 0x20)
   t43 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t44 = (v4613 ^ v4611)
   t45 = (v4615 * v4611)
   t46 = (v4626 >> 0x3c)
   t47 = (v4635 >> 0x20)
   t48 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t49 = (v4604 ^ v4582)
   t50 = (v4651 * v4571)
   t51 = (v4644 ^ v4622)
   t52 = (v4662 * v4611)
   t53 = (v4669 ^ v4658)
   t54 = (v4680 ^ v4673)
   t55 = (v4691 ^ v4689)
   t56 = (v4693 * v4689)
   t57 = (v4704 >> 0x3c)
   t58 = (v4713 >> 0x20)
   t59 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t60 = (v4722 ^ v4700)
   t61 = (v4729 * v4689)
   t62 = (v4736 ^ v4658)
   t63 = (v4760 ^ v4740)
   t64 = (v4762 | v4682)
   t65 = concat(extract<63:8>(v4682), ((v4785 == 1) ? 0x1 : 0x0))
   t66 = (v4791 ^ v4789)
   t67 = (v4793 * v4789)
   t68 = (v4804 >> 0x3c)
   t69 = (v4813 >> 0x20)
   t70 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t71 = (v4822 ^ v4800)
   t72 = (v4829 * v4789)
   t73 = concat(extract<63:8>(v4682), 0x0)
   t74 = (v4836 ^ v4747)
   t75 = concat(0x0, ((v4862 == 1) ? 0x1 : 0x0))
   t76 = (v4203 | v4106)
   t77 = (v4988 | v4981)
   t78 = (v4995 | v4888)
   t79 = (v5009 * v5002)
   t80 = (v5015 + v5011)
   t81 = (v5027 - v5029)
   t82 = (v5060 ^ v5058)
   t83 = (v5062 * v5058)
   t84 = (v5073 >> 0x3c)
   t85 = (v5082 >> 0x20)
   t86 = (v5084 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t87 = (v5100 ^ v5098)
   t88 = (v5102 * v5098)
   t89 = (v5113 >> 0x3c)
   t90 = (v5122 >> 0x20)
   t91 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t92 = (v5091 ^ v5069)
   t93 = (v5138 * v5058)
   t94 = (v5131 ^ v5109)
   t95 = (v5149 * v5098)
   t96 = (v5162 ^ v5160)
   t97 = (v5164 * v5160)
   t98 = (v5175 >> 0x3c)
   t99 = (v5184 >> 0x20)
  t100 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
  t101 = (v5193 ^ v5171)
  t102 = (v5200 * v5160)
  t103 = (v5156 ^ v5145)
  t104 = (v5244 + v5226)
  t105 = (v5207 ^ v5145)
  t106 = (v5261 ^ v5254)
  t107 = concat(0x0, ((v5275 == 0) ? 0x1 : 0x0))
  t108 = (v5292 ^ v5290)
  t109 = (v5294 * v5290)
  t110 = (v5305 >> 0x3c)
  t111 = (v5314 >> 0x20)
  t112 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
  t113 = (v5323 ^ v5301)
  t114 = (v5330 * v5290)
  t115 = (v5337 ^ v5145)
  t116 = (v5348 ^ v5341)
  t117 = concat(0x0, ((v5362 == 0) ? 0x1 : 0x0))
  t118 = (v5357 | v5270)
  t119 = concat(0x0, ((v5389 == 1) ? 0x1 : 0x0))
  t120 = (v5395 ^ v5393)
  t121 = (v5397 * v5393)
  t122 = (v5408 >> 0x3c)
  t123 = (v5417 >> 0x20)
  t124 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t125 = (v5426 ^ v5404)
  t126 = (v5433 * v5393)
  t127 = (v5440 ^ v5145)
  t128 = concat(0x0, ((v5466 == 0) ? 0x1 : 0x0))
  t129 = concat(0x0, ((v5466 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5485)
  t131 = (v5246 * v5486)
  t132 = (v5519 - v5504)
  t133 = (v5546 | v3979)
  t134 = concat(0x0, ((v5553 == 1) ? 0x1 : 0x0))
  t135 = (v5566 ^ v5564)
  t136 = (v5568 * v5564)
  t137 = (v5579 >> 0x3c)
  t138 = (v5588 >> 0x20)
  t139 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
  t140 = (v5597 ^ v5575)
  t141 = (v5626 * v5564)
  t142 = (v5633 ^ v3959)
  t143 = (v5663 - v5655)
  t144 = (v5673 + v5665)
  t145 = (v5764 - v5687)
  t146 = (v5778 - v5687)
  t147 = (v5838 + v5788)
  t148 = (v5859 - v5687)
  t149 = (v4567 ^ v5905)
  t150 = (v5907 * v5905)
  t151 = (v5918 >> 0x3c)
  t152 = (v5927 >> 0x20)
  t153 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t154 = (v5943 + v5897)
  t155 = (v5936 ^ v5914)
  t156 = (v5953 * v5905)
  t157 = (v5960 ^ v4658)
  t158 = (v5992 - v5687)
  t159 = (v6038 - v6022)
  t160 = (v6060 + v6052)
  t161 = (v6022 + v6072)
  t162 = zext<?>(v6126)
  t163 = zext<?>(v6129)
  t164 = zext<?>(v6137)
  t165 = zext<?>(v6146)
  t166 = zext<?>(v6151)
  t167 = zext<?>(v6159)
  t168 = zext<?>(v6168)
  t169 = zext<?>(v6171)
  t170 = zext<?>(v6180)
  t171 = (v6188 >> 0x18)
  t172 = (v6197 >> 0x17)
  t173 = zext<?>(v6217)
  t174 = zext<?>(v6220)
  t175 = concat(0x0, ((v6237 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6262)
  t178 = zext<?>(v6265)
  t179 = zext<?>(v6287)
  t180 = zext<?>(v6296)
  t181 = (v6297 << 0x18)
  t182 = (v6181 | v6307)
  t183 = zext<?>(v6323)
  t184 = zext<?>(v6331)
  t185 = (v6341 >> 0x30)
  t186 = (v6361 >> 0x2f)
  t187 = zext<?>(v6381)
  t188 = zext<?>(v6384)
  t189 = zext<?>(v6403)
  t190 = zext<?>(v6412)
  t191 = zext<?>(v6421)
  t192 = concat(0x0, ((v6444 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6448)
  t194 = concat(0x0, ((v6465 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v6473)
  t196 = zext<?>(v6481)
  t197 = zext<?>(v6490)
  t198 = zext<?>(v6499)
  t199 = zext<?>(v6508)
  t200 = concat(0x0, ((v6529 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6533)
  t202 = concat(0x0, (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6558)
  t204 = zext<?>(v6566)
  t205 = zext<?>(v6575)
  t206 = zext<?>(v6584)
  t207 = zext<?>(v6593)
  t208 = (v6594 << 0x30)
  t209 = (v6314 & v6609)
  t210 = (v6611 | v6602)
  t211 = (v6627 - v6618)
  t212 = (v6648 * v5486)
  t213 = (v6618 + v6650)
  t214 = (v6686 - v6654)
  t215 = (v6704 + v6712)
  t216 = zext<?>(v6726)
  t217 = zext<?>(v6729)
  t218 = zext<?>(v6737)
  t219 = zext<?>(v6746)
  t220 = zext<?>(v6755)
  t221 = zext<?>(v6758)
  t222 = zext<?>(v6767)
  t223 = zext<?>(v6772)
  t224 = zext<?>(v6780)
  t225 = zext<?>(v6790)
  t226 = concat(0x0, ((v6818 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6942)
  t229 = zext<?>(v6945)
  t230 = zext<?>(v6956)
  t231 = zext<?>(v6965)
  t232 = (v6966 << 0x18)
  t233 = (v6781 | v6976)
  t234 = zext<?>(v6990)
  t235 = zext<?>(v7001)
  t236 = zext<?>(v7009)
  t237 = zext<?>(v7021)
  t238 = zext<?>(v7038)
  t239 = zext<?>(v7047)
  t240 = concat(0x0, ((v7070 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7076)
  t242 = concat(0x0, ((v7093 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v7101)
  t244 = zext<?>(v7109)
  t245 = zext<?>(v7118)
  t246 = zext<?>(v7127)
  t247 = zext<?>(v7138)
  t248 = concat(0x0, ((v7159 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v7163)
  t250 = concat(0x0, (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v7194)
  t252 = zext<?>(v7202)
  t253 = zext<?>(v7211)
  t254 = zext<?>(v7220)
  t255 = (v6983 & v7229)
  t256 = zext<?>(v7238)
  t257 = (v7239 << 0x30)
  t258 = (v7231 - v6654)
  t259 = (v7254 + v7247)
  t260 = (v6640 - v7270)
  t261 = (v7286 * v6627)
  t262 = (v7288 - v6654)
  t263 = -(v6654)
  t264 = (v7470 + v7468)
  t265 = (v7472 + 0x5874e)
  t266 = (v7523 | v5277)
  t267 = (v7601 - v7599)
  t268 = (v7603 + v7611)
  t269 = (v7632 - v7634)
  t270 = (v7636 + v7625)
  t271 = (v7654 * v7599)
  t272 = (v7660 * v7656)
  t273 = (v7666 + v7662)
  t274 = (v7693 - v7634)
  t275 = (v7714 * v7695)
  t276 = (v7644 - v7721)
  t277 = (v7744 + v7736)
  t278 = (v7756 * v7763)
  t279 = (v7844 * v7652)
  t280 = (v7850 + v7846)
  t281 = (v7883 + v7875)
  t282 = (v7916 + v7908)
  t283 = (v7963 | v7965)
  t284 = (v7997 * v7763)
  t285 = (v8003 * v7999)
  t286 = (v8005 + v7765)
  t287 = (v8028 * v7656)
  t288 = (v8030 + v8034)
  t289 = (v8055 * v8034)
  t290 = (v8034 * v8061)
  t291 = (v8069 | v7525)
  t292 = (v8057 + v8083)
  t293 = (v8063 + v8083)
  t294 = (v7990 * v8251)
  t295 = (v8257 * v8253)
  t296 = (v8274 * v8251)
  t297 = (v8253 * v8280)
  t298 = (v8276 + v8282)
  t299 = (v8294 * v8251)
  t300 = (v8296 + v8282)
  t301 = (v8310 - v8308)
  t302 = (v8320 + v8312)
  t303 = (v8347 - v8345)
  t304 = (v8357 + v8349)
  t305 = (v8390 - v8382)
  t306 = (v8400 + v8392)
  t307 = (v8433 - v8425)
  t308 = (v8425 + v8462)
  t309 = (v8478 - v8470)
  t310 = (v8498 + v8490)
  t311 = (v8531 + v8523)
  t312 = (v8566 + v8558)
  t313 = (v8774 * v6845)
  t314 = (v7999 * v8780)
  t315 = (v8782 + v8776)
  t316 = (v8249 * v8851)
  t317 = (v8857 * v8853)
  t318 = (v8863 * v8851)
  t319 = (v8853 * v8869)
  t320 = (v8871 + v8865)
  t321 = (v8895 * v8897)
  t322 = (v8903 * v5486)
  t323 = (v8939 * v8897)
  t324 = (v8897 - v8915)
  t325 = (v8941 - v8915)
  t326 = (v9049 * v8851)
  t327 = (v8859 + v9056)
  t328 = (v9240 * v9247)
  t329 = (v9253 + v9249)
  t330 = (v9290 + v9247)
  t331 = (v9294 - v9290)
  t332 = (v9345 + v9347)
  t333 = (v9391 + v9389)
  t334 = (v9422 + v5964)
  t335 = (v9451 * v5486)
  t336 = (v9453 + v3732)
  t337 = (v9515 + v9513)
  t338 = (v9517 + v7480)
  t339 = (v9675 * v9673)
  t340 = (v9681 >> 0x20)
  t341 = (v9690 >> 0x3c)
  t342 = (v9683 >> (zext<64>(extract<7:0>(v9692)) & 0x3f))
  t343 = (v9699 ^ v9677)
  t344 = (v9706 * v9673)
  t345 = (v9713 ^ v9671)
  t346 = (v9724 * v9717)
  t347 = -(v9726)
  t348 = (v9742 * v9717)
  t349 = -(v9744)
  t350 = (v9760 * v9717)
  t351 = (v9766 ^ v9671)
  t352 = (v9768 ^ v9762)
  t353 = (v9798 * v9717)
  t354 = (v9804 - v9800)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2050)
  t363 = extract<55:48>(v2050)
  t364 = extract<47:40>(v2050)
  t365 = extract<39:32>(v2050)
  t366 = extract<31:24>(v2050)
  t367 = extract<23:16>(v2050)
  t368 = extract<15:8>(v2050)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v2403)
  t419 = extract<55:48>(v2403)
  t420 = extract<47:40>(v2403)
  t421 = extract<39:32>(v2403)
  t422 = extract<31:24>(v2403)
  t423 = extract<23:16>(v2403)
  t424 = extract<15:8>(v2403)
  t425 = extract<63:56>(v2059)
  t426 = extract<55:48>(v2059)
  t427 = extract<47:40>(v2059)
  t428 = extract<39:32>(v2059)
  t429 = extract<31:24>(v2059)
  t430 = extract<23:16>(v2059)
  t431 = extract<15:8>(v2059)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<63:56>(v3979)
  t440 = extract<55:48>(v3979)
  t441 = extract<47:40>(v3979)
  t442 = extract<39:32>(v3979)
  t443 = extract<31:24>(v3979)
  t444 = extract<23:16>(v3979)
  t445 = extract<15:8>(v3979)
  t446 = extract<63:56>(v3910)
  t447 = extract<55:48>(v3910)
  t448 = extract<47:40>(v3910)
  t449 = extract<39:32>(v3910)
  t450 = extract<31:24>(v3910)
  t451 = extract<23:16>(v3910)
  t452 = extract<15:8>(v3910)
  t453 = extract<63:56>(v3959)
  t454 = extract<55:48>(v3959)
  t455 = extract<47:40>(v3959)
  t456 = extract<39:32>(v3959)
  t457 = extract<31:24>(v3959)
  t458 = extract<23:16>(v3959)
  t459 = extract<15:8>(v3959)
  t460 = extract<63:56>(v4088)
  t461 = extract<55:48>(v4088)
  t462 = extract<47:40>(v4088)
  t463 = extract<39:32>(v4088)
  t464 = extract<31:24>(v4088)
  t465 = extract<23:16>(v4088)
  t466 = extract<15:8>(v4088)
  t467 = (v4159 - v4166)
  t468 = extract<63:56>(v4550)
  t469 = extract<55:48>(v4550)
  t470 = extract<47:40>(v4550)
  t471 = extract<39:32>(v4550)
  t472 = extract<31:24>(v4550)
  t473 = extract<23:16>(v4550)
  t474 = extract<15:8>(v4550)
  t475 = extract<63:56>(v4658)
  t476 = extract<55:48>(v4658)
  t477 = extract<47:40>(v4658)
  t478 = extract<39:32>(v4658)
  t479 = extract<31:24>(v4658)
  t480 = extract<23:16>(v4658)
  t481 = extract<15:8>(v4658)
  t482 = (v4847 - v4854)
  t483 = extract<63:56>(v5226)
  t484 = extract<55:48>(v5226)
  t485 = extract<47:40>(v5226)
  t486 = extract<39:32>(v5226)
  t487 = extract<31:24>(v5226)
  t488 = extract<23:16>(v5226)
  t489 = extract<15:8>(v5226)
  t490 = (v5444 - v5451)
  t491 = (extract<31:0>(v5483) & extract<31:0>(v5391))
  t492 = extract<63:56>(v5486)
  t493 = extract<55:48>(v5486)
  t494 = extract<47:40>(v5486)
  t495 = extract<39:32>(v5486)
  t496 = extract<31:24>(v5485)
  t497 = extract<23:16>(v5485)
  t498 = extract<15:8>(v5485)
  t499 = extract<63:56>(v5637)
  t500 = extract<55:48>(v5637)
  t501 = extract<47:40>(v5637)
  t502 = extract<39:32>(v5637)
  t503 = extract<31:24>(v5637)
  t504 = extract<23:16>(v5637)
  t505 = extract<15:8>(v5637)
  t506 = extract<63:56>(v5964)
  t507 = extract<55:48>(v5964)
  t508 = extract<47:40>(v5964)
  t509 = extract<39:32>(v5964)
  t510 = extract<31:24>(v5964)
  t511 = extract<23:16>(v5964)
  t512 = extract<15:8>(v5964)
  t513 = extract<63:56>(v6105)
  t514 = extract<55:48>(v6105)
  t515 = extract<47:40>(v6105)
  t516 = extract<39:32>(v6105)
  t517 = extract<31:24>(v6105)
  t518 = extract<23:16>(v6105)
  t519 = extract<15:8>(v6105)
  t520 = extract<31:0>(v6124)
  t521 = (v6126 & 0x3eff95)
  t522 = (v6129 + v6129)
  t523 = extract<31:0>((0xffffffffffbeff95 + v5056))
  t524 = (v6146 & 0xffffff)
  t525 = -(v6137)
  t526 = extract<31:0>((v5056 + v6160))
  t527 = (v6168 + 0xffbeff95)
  t528 = (v6171 & 0xffffff)
  t529 = extract<63:56>(v6199)
  t530 = extract<55:48>(v6199)
  t531 = extract<47:40>(v6199)
  t532 = extract<39:32>(v6199)
  t533 = extract<31:24>(v6199)
  t534 = extract<23:16>(v6199)
  t535 = extract<15:8>(v6199)
  t536 = extract<31:0>(v6199)
  t537 = (v6217 & 0xffaffca5)
  t538 = (v6151 - 0xbeff95)
  t539 = (v6180 - v6151)
  t540 = extract<31:0>((v6243 + v6190))
  t541 = (v6262 + 0xffd7fe52)
  t542 = extract<63:56>(v6190)
  t543 = extract<55:48>(v6190)
  t544 = extract<47:40>(v6190)
  t545 = extract<39:32>(v6190)
  t546 = extract<31:24>(v6190)
  t547 = extract<23:16>(v6190)
  t548 = extract<15:8>(v6190)
  t549 = (v6265 - v6220)
  t550 = (v6287 - extract<31:0>(v6260))
  t551 = (v6265 & 0xffffff)
  t552 = (v6296 & 0xffffff)
  t553 = extract<63:56>(v6343)
  t554 = extract<55:48>(v6343)
  t555 = extract<47:40>(v6343)
  t556 = extract<39:32>(v6343)
  t557 = extract<31:24>(v6343)
  t558 = extract<23:16>(v6343)
  t559 = extract<15:8>(v6343)
  t560 = extract<63:56>(v6363)
  t561 = extract<55:48>(v6363)
  t562 = extract<47:40>(v6363)
  t563 = extract<39:32>(v6363)
  t564 = extract<31:24>(v6363)
  t565 = extract<23:16>(v6363)
  t566 = extract<15:8>(v6363)
  t567 = extract<31:0>(v6363)
  t568 = (v6381 & 0x279f)
  t569 = (extract<31:0>(v6190) + extract<31:0>(v6243))
  t570 = (v6403 - 0x61e9b8f)
  t571 = (v6412 & 0xffffff)
  t572 = (v6421 - 0xe16471)
  t573 = (extract<31:0>(v6446) & extract<31:0>(v6243))
  t574 = (v6323 - 0xd7fe52)
  t575 = (extract<31:0>(v6471) | v6448)
  t576 = (0x61e9b8f + v6220)
  t577 = (v6481 + extract<31:0>(v6260))
  t578 = -(v6490)
  t579 = (v6499 & 0xffffff)
  t580 = (v6508 - 0xe16471)
  t581 = (extract<31:0>(v6531) & extract<31:0>(v6260))
  t582 = (v6331 - v6323)
  t583 = (extract<31:0>(v6556) | v6533)
  t584 = (v6558 + v6384)
  t585 = (v6473 + extract<31:0>(v6343))
  t586 = (v6575 - v6566)
  t587 = (v6584 + 0xffff93cf)
  t588 = extract<63:56>(v6627)
  t589 = extract<55:48>(v6627)
  t590 = extract<47:40>(v6627)
  t591 = extract<39:32>(v6627)
  t592 = extract<31:24>(v6627)
  t593 = extract<23:16>(v6627)
  t594 = extract<15:8>(v6627)
  t595 = (v6726 & 0x528053)
  t596 = (v6729 + v6729)
  t597 = -(v6737)
  t598 = extract<31:0>((v6124 + v6747))
  t599 = (v6755 + 0xffd28053)
  t600 = extract<31:0>((0xffffffffffd28053 + v6124))
  t601 = (v6767 & 0xffffff)
  t602 = (v6758 & 0xffffff)
  t603 = (extract<31:0>(v6788) & 0xffb3ccc9)
  t604 = extract<63:56>(v6791)
  t605 = extract<55:48>(v6791)
  t606 = extract<47:40>(v6791)
  t607 = extract<39:32>(v6791)
  t608 = extract<31:24>(v6790)
  t609 = extract<23:16>(v6790)
  t610 = extract<15:8>(v6790)
  t611 = (v6772 - 0xd28053)
  t612 = (v6780 - v6772)
  t613 = extract<63:56>(v6845)
  t614 = extract<55:48>(v6845)
  t615 = extract<47:40>(v6845)
  t616 = extract<39:32>(v6845)
  t617 = extract<31:24>(v6845)
  t618 = extract<23:16>(v6845)
  t619 = extract<15:8>(v6845)
  t620 = extract<63:56>(v6858)
  t621 = extract<55:48>(v6858)
  t622 = extract<47:40>(v6858)
  t623 = extract<39:32>(v6858)
  t624 = extract<31:24>(v6858)
  t625 = extract<23:16>(v6858)
  t626 = extract<15:8>(v6858)
  t627 = extract<63:56>(v6884)
  t628 = extract<55:48>(v6884)
  t629 = extract<47:40>(v6884)
  t630 = extract<39:32>(v6884)
  t631 = extract<31:24>(v6884)
  t632 = extract<23:16>(v6884)
  t633 = extract<15:8>(v6884)
  t634 = extract<63:56>(v6897)
  t635 = extract<55:48>(v6897)
  t636 = extract<47:40>(v6897)
  t637 = extract<39:32>(v6897)
  t638 = extract<31:24>(v6897)
  t639 = extract<23:16>(v6897)
  t640 = extract<15:8>(v6897)
  t641 = extract<63:56>(v6910)
  t642 = extract<55:48>(v6910)
  t643 = extract<47:40>(v6910)
  t644 = extract<39:32>(v6910)
  t645 = extract<31:24>(v6910)
  t646 = extract<23:16>(v6910)
  t647 = extract<15:8>(v6910)
  t648 = extract<31:0>((v6824 + v6940))
  t649 = (v6942 + 0xffd9e664)
  t650 = (v6945 - v6790)
  t651 = (v6956 - extract<31:0>(v6841))
  t652 = (extract<31:0>(v6940) + extract<31:0>(v6824))
  t653 = (v6945 & 0xffffff)
  t654 = (v6965 & 0xffffff)
  t655 = (extract<31:0>(v7019) & 0x2b79)
  t656 = (v6990 - 0xf9b0be70)
  t657 = (v7038 & 0xffffff)
  t658 = (v7047 - 0x56df00)
  t659 = (extract<31:0>(v7074) & extract<31:0>(v6824))
  t660 = (v7001 - 0xd9e664)
  t661 = (extract<31:0>(v7099) | v7076)
  t662 = (0xf9b0be70 + v6790)
  t663 = (v7109 + extract<31:0>(v6841))
  t664 = -(v7118)
  t665 = (v7127 & 0xffffff)
  t666 = (v7138 - 0x56df00)
  t667 = (extract<31:0>(v7161) & extract<31:0>(v6841))
  t668 = (v7009 - v7001)
  t669 = (extract<31:0>(v7192) | v7163)
  t670 = (v7194 + v7021)
  t671 = (v7101 + extract<31:0>(v6343))
  t672 = (v7211 - v7202)
  t673 = (v7220 + 0x15bc)
  t674 = extract<63:56>(v7480)
  t675 = extract<55:48>(v7480)
  t676 = extract<47:40>(v7480)
  t677 = extract<39:32>(v7480)
  t678 = extract<31:24>(v7480)
  t679 = extract<23:16>(v7480)
  t680 = extract<15:8>(v7480)
  t681 = extract<63:56>(v7460)
  t682 = extract<55:48>(v7460)
  t683 = extract<47:40>(v7460)
  t684 = extract<39:32>(v7460)
  t685 = extract<31:24>(v7460)
  t686 = extract<23:16>(v7460)
  t687 = extract<15:8>(v7460)
  t688 = extract<63:56>(v7695)
  t689 = extract<55:48>(v7695)
  t690 = extract<47:40>(v7695)
  t691 = extract<39:32>(v7695)
  t692 = extract<31:24>(v7695)
  t693 = extract<23:16>(v7695)
  t694 = extract<15:8>(v7695)
  t695 = extract<63:56>(v7721)
  t696 = extract<55:48>(v7721)
  t697 = extract<47:40>(v7721)
  t698 = extract<39:32>(v7721)
  t699 = extract<31:24>(v7721)
  t700 = extract<23:16>(v7721)
  t701 = extract<15:8>(v7721)
  t702 = extract<63:56>(v7765)
  t703 = extract<55:48>(v7765)
  t704 = extract<47:40>(v7765)
  t705 = extract<39:32>(v7765)
  t706 = extract<31:24>(v7765)
  t707 = extract<23:16>(v7765)
  t708 = extract<15:8>(v7765)
  t709 = extract<63:56>(v8009)
  t710 = extract<55:48>(v8009)
  t711 = extract<47:40>(v8009)
  t712 = extract<39:32>(v8009)
  t713 = extract<31:24>(v8009)
  t714 = extract<23:16>(v8009)
  t715 = extract<15:8>(v8009)
  t716 = extract<63:56>(v8036)
  t717 = extract<55:48>(v8036)
  t718 = extract<47:40>(v8036)
  t719 = extract<39:32>(v8036)
  t720 = extract<31:24>(v8036)
  t721 = extract<23:16>(v8036)
  t722 = extract<15:8>(v8036)
  t723 = extract<63:56>(v8099)
  t724 = extract<55:48>(v8099)
  t725 = extract<47:40>(v8099)
  t726 = extract<39:32>(v8099)
  t727 = extract<31:24>(v8099)
  t728 = extract<23:16>(v8099)
  t729 = extract<15:8>(v8099)
  t730 = extract<63:56>(v8259)
  t731 = extract<55:48>(v8259)
  t732 = extract<47:40>(v8259)
  t733 = extract<39:32>(v8259)
  t734 = extract<31:24>(v8259)
  t735 = extract<23:16>(v8259)
  t736 = extract<15:8>(v8259)
  t737 = extract<63:56>(v8798)
  t738 = extract<55:48>(v8798)
  t739 = extract<47:40>(v8798)
  t740 = extract<39:32>(v8798)
  t741 = extract<31:24>(v8798)
  t742 = extract<23:16>(v8798)
  t743 = extract<15:8>(v8798)
  t744 = extract<63:56>(v9068)
  t745 = extract<55:48>(v9068)
  t746 = extract<47:40>(v9068)
  t747 = extract<39:32>(v9068)
  t748 = extract<31:24>(v9068)
  t749 = extract<23:16>(v9068)
  t750 = extract<15:8>(v9068)
  t751 = extract<63:56>(v9115)
  t752 = extract<55:48>(v9115)
  t753 = extract<47:40>(v9115)
  t754 = extract<39:32>(v9115)
  t755 = extract<31:24>(v9115)
  t756 = extract<23:16>(v9115)
  t757 = extract<15:8>(v9115)
  t758 = extract<63:56>(v9206)
  t759 = extract<55:48>(v9206)
  t760 = extract<47:40>(v9206)
  t761 = extract<39:32>(v9206)
  t762 = extract<31:24>(v9206)
  t763 = extract<23:16>(v9206)
  t764 = extract<15:8>(v9206)
  t765 = extract<63:56>(v9271)
  t766 = extract<55:48>(v9271)
  t767 = extract<47:40>(v9271)
  t768 = extract<39:32>(v9271)
  t769 = extract<31:24>(v9271)
  t770 = extract<23:16>(v9271)
  t771 = extract<15:8>(v9271)
  t772 = extract<63:56>(v9326)
  t773 = extract<55:48>(v9326)
  t774 = extract<47:40>(v9326)
  t775 = extract<39:32>(v9326)
  t776 = extract<31:24>(v9326)
  t777 = extract<23:16>(v9326)
  t778 = extract<15:8>(v9326)
  t779 = extract<63:56>(v9401)
  t780 = extract<55:48>(v9401)
  t781 = extract<47:40>(v9401)
  t782 = extract<39:32>(v9401)
  t783 = extract<31:24>(v9401)
  t784 = extract<23:16>(v9401)
  t785 = extract<15:8>(v9401)
  t786 = extract<63:56>(v9430)
  t787 = extract<55:48>(v9430)
  t788 = extract<47:40>(v9430)
  t789 = extract<39:32>(v9430)
  t790 = extract<31:24>(v9430)
  t791 = extract<23:16>(v9430)
  t792 = extract<15:8>(v9430)
  t793 = extract<63:56>(v9579)
  t794 = extract<55:48>(v9579)
  t795 = extract<47:40>(v9579)
  t796 = extract<39:32>(v9579)
  t797 = extract<31:24>(v9579)
  t798 = extract<23:16>(v9579)
  t799 = extract<15:8>(v9579)
  t800 = extract<63:56>(v9611)
  t801 = extract<55:48>(v9611)
  t802 = extract<47:40>(v9611)
  t803 = extract<39:32>(v9611)
  t804 = extract<31:24>(v9611)
  t805 = extract<23:16>(v9611)
  t806 = extract<15:8>(v9611)
  t807 = extract<7:0>(v9800)
  t808 = (0x2 * extract<7:0>(v9800))
  t809 = (0x3 * extract<7:0>(v9800))
  t810 = (0x4 * extract<7:0>(v9800))
  t811 = (0x5 * extract<7:0>(v9800))
  t812 = (0x6 * extract<7:0>(v9800))
  t813 = (0x7 * extract<7:0>(v9800))
  t814 = (0x8 * extract<7:0>(v9800))
  t815 = (0x9 * extract<7:0>(v9800))
  t816 = (0xa * extract<7:0>(v9800))
  t817 = (0xb * extract<7:0>(v9800))
  t818 = (0xc * extract<7:0>(v9800))
  t819 = (0xd * extract<7:0>(v9800))
  t820 = (0xe * extract<7:0>(v9800))
  t821 = (0xf * extract<7:0>(v9800))
  t822 = (0x10 * extract<7:0>(v9800))
  t823 = (0x11 * extract<7:0>(v9800))
  t824 = (0x12 * extract<7:0>(v9800))
  t825 = (0x13 * extract<7:0>(v9800))
  t826 = (0x14 * extract<7:0>(v9800))
  t827 = (0x15 * extract<7:0>(v9800))
  t828 = (0x16 * extract<7:0>(v9800))
  t829 = (0x17 * extract<7:0>(v9800))
  t830 = (0x18 * extract<7:0>(v9800))
  t831 = (0x19 * extract<7:0>(v9800))
  t832 = (0x1a * extract<7:0>(v9800))
  t833 = (0x1b * extract<7:0>(v9800))
  t834 = (0x1c * extract<7:0>(v9800))
  t835 = (0x1d * extract<7:0>(v9800))
  t836 = (0x1e * extract<7:0>(v9800))
  t837 = (0x1f * extract<7:0>(v9800))
  t838 = (0x20 * extract<7:0>(v9800))
  t839 = (0x21 * extract<7:0>(v9800))
  t840 = (0x22 * extract<7:0>(v9800))
  t841 = (0x23 * extract<7:0>(v9800))
  t842 = (0x24 * extract<7:0>(v9800))
  t843 = (0x25 * extract<7:0>(v9800))
  t844 = (0x26 * extract<7:0>(v9800))
  t845 = (0x27 * extract<7:0>(v9800))
  t846 = (0x28 * extract<7:0>(v9800))
  t847 = (0x29 * extract<7:0>(v9800))
  t848 = (0x2a * extract<7:0>(v9800))
  t849 = (0x2b * extract<7:0>(v9800))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a5693e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406385ad: mov rbp, rsp
    rbp = v2770;

    // 0x1406385b7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1406385f8: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14063863b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14063866b: mov r10, rax
    r10 = v2966;

    // 0x14063866e: xor r10, r9
    r10 = v2968;

    // 0x140638675: mov rcx, r10
    rcx = v2979;

    // 0x14063867c: mov rdi, r10
    rdi = v2979;

    // 0x1406386a4: mov r9, rax
    r9 = v2966;

    // 0x1406386a7: xor r9, r8
    r9 = v3029;

    // 0x1406386ae: mov rcx, r9
    rcx = v3040;

    // 0x1406386b5: mov rbx, r9
    rbx = v3040;

    // 0x1406386e0: mov r9, rax
    r9 = v2966;

    // 0x1406386e7: xor r9, rdi
    r9 = v3096;

    // 0x1406386ee: mov rcx, r9
    rcx = v3118;

    // 0x1406386f5: mov r10, r9
    r10 = v3118;

    // 0x14063871c: or rcx, r8
    rcx = v3089;

    // 0x14063872d: xor rax, r8
    rax = v3201;

    // 0x140638734: mov rcx, rax
    rcx = v3210;

    // 0x14063873b: mov r10, rax
    r10 = v3210;

    // 0x14063876a: add r11, r14
    r11 = v2796;

    // 0x14063877d: imul rsi, rcx
    rsi = v3010;

    // 0x140638784: mov r10, qword ptr [rbp - 0x18]
    r10 = v2924;

    // 0x140638798: mov rbx, qword ptr [rbp - 8]
    rbx = v2792;

    // 0x1406387a2: mov rsi, rdx
    rsi = v3352;

    // 0x1406387c0: sub rcx, rax
    rcx = v3388;

    // 0x1406387d3: add r11, rax
    r11 = v3414;

    // 0x1406387da: add r11, rdx
    r11 = v3422;

    // 0x1406387e4: mov rsi, r15
    rsi = v2937;

    // 0x1406387f5: mov rax, rsi
    rax = v3455;

    // 0x1406387fb: mov rcx, rax
    rcx = v3466;

    // 0x14063881c: mov r14, r15
    r14 = v2937;

    // 0x14063883b: add rax, rcx
    rax = v3471;

    // 0x140638843: mov r9, rax
    r9 = v3537;

    // 0x140638855: add rcx, rcx
    rcx = v3578;

    // 0x14063885d: lea rdi, [rax + rdx]
    rdi = v3593;

    // 0x140638871: add rcx, rax
    rcx = v3537;

    // 0x1406388b3: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1406388c5: mov rcx, r9
    rcx = v3714;

    // 0x1406388ed: sub rcx, rdx
    rcx = v3782;

    // 0x1406388fd: add rdx, rax
    rdx = v3745;

    // 0x140638911: mov r15, r10
    r15 = v3327;

    // 0x140638914: add rax, rsi
    rax = v3822;

    // 0x14063891e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140638930: mov rsi, rcx
    rsi = v3855;

    // 0x140638933: mov rdi, rcx
    rdi = v3855;

    // 0x140638936: xor rsi, rax
    rsi = t1;

    // 0x140638939: imul rsi, rax
    rsi = t2;

    // 0x14063893d: mov rcx, rsi
    rcx = v3870;

    // 0x140638940: shr rcx, 0x3c
    rcx = t3;

    // 0x140638944: mov rdx, rsi
    rdx = v3870;

    // 0x140638947: shr rdx, 0x20
    rdx = t4;

    // 0x14063894b: shr rdx, cl
    rdx = t5;

    // 0x14063894e: xor rdx, rsi
    rdx = t6;

    // 0x14063895b: mov r8, rdi
    r8 = v3861;

    // 0x14063895e: mov r9, rdi
    r9 = v3861;

    // 0x140638961: xor r8, rsi
    r8 = t7;

    // 0x140638964: imul r8, rsi
    r8 = t8;

    // 0x140638968: mov rcx, r8
    rcx = v3919;

    // 0x14063896b: shr rcx, 0x3c
    rcx = t9;

    // 0x14063896f: mov rdi, r8
    rdi = v3919;

    // 0x140638972: shr rdi, 0x20
    rdi = t10;

    // 0x140638976: shr rdi, cl
    rdi = t11;

    // 0x140638979: imul rdx, rax
    rdx = t12;

    // 0x14063897d: xor rdi, r8
    rdi = t13;

    // 0x140638980: imul rdi, rsi
    rdi = t14;

    // 0x140638984: xor rdx, rdi
    rdx = t15;

    // 0x140638994: xor rcx, rdx
    rcx = t16;

    // 0x14063899b: setne r10b
    r10 = t17;

    // 0x1406389a9: mov rsi, r9
    rsi = v3910;

    // 0x1406389b3: xor rsi, rdx
    rsi = t18;

    // 0x1406389b6: imul rsi, rdx
    rsi = t19;

    // 0x1406389ba: mov rcx, rsi
    rcx = v4021;

    // 0x1406389bd: shr rcx, 0x3c
    rcx = t20;

    // 0x1406389c1: mov r8, rsi
    r8 = v4021;

    // 0x1406389c4: shr r8, 0x20
    r8 = t21;

    // 0x1406389c8: shr r8, cl
    r8 = t22;

    // 0x1406389cb: xor r8, rsi
    r8 = t23;

    // 0x1406389ce: imul r8, rdx
    r8 = t24;

    // 0x1406389d2: xor r8, rdi
    r8 = t25;

    // 0x1406389e6: xor rcx, r8
    rcx = t26;

    // 0x1406389ed: setne r11b
    r11 = t27;

    // 0x1406389fb: mov rsi, r9
    rsi = v3910;

    // 0x1406389fe: xor rsi, rdx
    rsi = t28;

    // 0x140638a01: imul rsi, rdx
    rsi = t29;

    // 0x140638a05: mov rcx, rsi
    rcx = v4119;

    // 0x140638a08: shr rcx, 0x3c
    rcx = t30;

    // 0x140638a0c: mov r9, rsi
    r9 = v4119;

    // 0x140638a0f: shr r9, 0x20
    r9 = t31;

    // 0x140638a13: shr r9, cl
    r9 = t32;

    // 0x140638a16: xor r9, rsi
    r9 = t33;

    // 0x140638a19: imul r9, rdx
    r9 = t34;

    // 0x140638a1d: xor r9, rdi
    r9 = t35;

    // 0x140638a32: sete al
    rax = t36;

    // 0x140638a39: setne r8b
    r8 = t37;

    // 0x140638a47: mov rax, r14
    rax = v3511;

    // 0x140638a4a: mov rsi, r14
    rsi = v3511;

    // 0x140638a4d: xor rsi, rdx
    rsi = v4205;

    // 0x140638a54: mov rcx, rsi
    rcx = v4218;

    // 0x140638a5b: mov rdi, rsi
    rdi = v4218;

    // 0x140638a72: mov r14, r12
    r14 = v2673;

    // 0x140638a79: mov r12, rax
    r12 = v4207;

    // 0x140638a7c: xor r12, r9
    r12 = v4254;

    // 0x140638a83: mov rcx, r12
    rcx = v4278;

    // 0x140638a8a: mov rsi, r12
    rsi = v4278;

    // 0x140638aac: mov r9, rax
    r9 = v4207;

    // 0x140638ab6: xor r9, rdx
    r9 = v4329;

    // 0x140638abd: mov rcx, r9
    rcx = v4351;

    // 0x140638ac4: mov r12, r9
    r12 = v4351;

    // 0x140638b03: mov r9, rax
    r9 = v4207;

    // 0x140638b06: xor r9, rsi
    r9 = v4434;

    // 0x140638b0d: mov rcx, r9
    rcx = v4445;

    // 0x140638b14: mov r12, r9
    r12 = v4445;

    // 0x140638b35: mov rsi, r15
    rsi = v3834;

    // 0x140638b4f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3271;

    // 0x140638b55: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x140638b6e: imul r13, rax
    r13 = t38;

    // 0x140638b7c: mov r12, r13
    r12 = v4567;

    // 0x140638b7f: xor r12, r15
    r12 = t39;

    // 0x140638b82: imul r12, r15
    r12 = t40;

    // 0x140638b86: mov rcx, r12
    rcx = v4582;

    // 0x140638b89: shr rcx, 0x3c
    rcx = t41;

    // 0x140638b8d: mov r14, r12
    r14 = v4582;

    // 0x140638b90: shr r14, 0x20
    r14 = t42;

    // 0x140638b94: shr r14, cl
    r14 = t43;

    // 0x140638ba1: mov rsi, r13
    rsi = v4567;

    // 0x140638ba4: xor rsi, rax
    rsi = t44;

    // 0x140638ba7: imul rsi, rax
    rsi = t45;

    // 0x140638bab: mov rcx, rsi
    rcx = v4622;

    // 0x140638bae: shr rcx, 0x3c
    rcx = t46;

    // 0x140638bb2: mov rdx, rsi
    rdx = v4622;

    // 0x140638bb5: shr rdx, 0x20
    rdx = t47;

    // 0x140638bb9: shr rdx, cl
    rdx = t48;

    // 0x140638bbc: xor r14, r12
    r14 = t49;

    // 0x140638bbf: imul r14, r15
    r14 = t50;

    // 0x140638bc3: xor rdx, rsi
    rdx = t51;

    // 0x140638bc6: imul rdx, rax
    rdx = t52;

    // 0x140638bca: xor rdx, r14
    rdx = t53;

    // 0x140638bd7: xor rax, rdx
    rax = t54;

    // 0x140638be4: mov rsi, r13
    rsi = v4567;

    // 0x140638be7: xor rsi, rdx
    rsi = t55;

    // 0x140638bea: imul rsi, rdx
    rsi = t56;

    // 0x140638bee: mov rcx, rsi
    rcx = v4700;

    // 0x140638bf1: shr rcx, 0x3c
    rcx = t57;

    // 0x140638bf5: mov r15, rsi
    r15 = v4700;

    // 0x140638bf8: shr r15, 0x20
    r15 = t58;

    // 0x140638bfc: shr r15, cl
    r15 = t59;

    // 0x140638bff: xor r15, rsi
    r15 = t60;

    // 0x140638c02: imul r15, rdx
    r15 = t61;

    // 0x140638c06: xor r15, r14
    r15 = t62;

    // 0x140638c09: mov rdx, r14
    rdx = v4658;

    // 0x140638c1a: xor rcx, r15
    rcx = t63;

    // 0x140638c1d: mov r14, qword ptr [rbp - 0x88]
    r14 = v3352;

    // 0x140638c2a: or rcx, rax
    rcx = t64;

    // 0x140638c2d: sete al
    rax = t65;

    // 0x140638c3a: mov rsi, r13
    rsi = v4567;

    // 0x140638c3d: xor rsi, rbx
    rsi = t66;

    // 0x140638c40: imul rsi, rbx
    rsi = t67;

    // 0x140638c44: mov rcx, rsi
    rcx = v4800;

    // 0x140638c47: shr rcx, 0x3c
    rcx = t68;

    // 0x140638c4b: mov r12, rsi
    r12 = v4800;

    // 0x140638c4e: shr r12, 0x20
    r12 = t69;

    // 0x140638c52: shr r12, cl
    r12 = t70;

    // 0x140638c55: xor r12, rsi
    r12 = t71;

    // 0x140638c58: imul r12, rbx
    r12 = t72;

    // 0x140638c5c: and al, r14b
    rax = t73;

    // 0x140638c5f: xor r12, rdx
    r12 = t74;

    // 0x140638c74: sete cl
    rcx = t75;

    // 0x140638c83: or r8, r11
    r8 = t76;

    // 0x140638c86: mov rax, rdi
    rax = v4543;

    // 0x140638c89: mov r12, rdi
    r12 = v4543;

    // 0x140638c90: or rax, qword ptr [rbp - 0x60]
    rax = v4523;

    // 0x140638ca6: or rax, rsi
    rax = v4928;

    // 0x140638cb4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2820;

    // 0x140638cb8: or rsi, r15
    rsi = v4961;

    // 0x140638cc2: or rsi, rax
    rsi = v4963;

    // 0x140638cc5: or r10, rcx
    r10 = v3997;

    // 0x140638cc8: or r10, rsi
    r10 = t77;

    // 0x140638ccb: or r10, r8
    r10 = t78;

    // 0x140638cd8: imul rax, r10
    rax = t79;

    // 0x140638ce6: add r9, rax
    r9 = t80;

    // 0x140638ce9: mov r10, qword ptr [rbp - 0x108]
    r10 = v3910;

    // 0x140638cf0: mov rcx, r10
    rcx = v5025;

    // 0x140638cfa: sub rcx, rax
    rcx = t81;

    // 0x140638d08: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2673;

    // 0x140638d0c: mov rbx, qword ptr [rdi + 0x88]
    rbx = v2058;

    // 0x140638d1d: mov r11, rbx
    r11 = v5056;

    // 0x140638d20: xor r11, rax
    r11 = t82;

    // 0x140638d23: imul r11, rax
    r11 = t83;

    // 0x140638d27: mov rcx, r11
    rcx = v5069;

    // 0x140638d2a: shr rcx, 0x3c
    rcx = t84;

    // 0x140638d2e: mov r8, r11
    r8 = v5069;

    // 0x140638d31: shr r8, 0x20
    r8 = t85;

    // 0x140638d35: shr r8, cl
    r8 = t86;

    // 0x140638d42: mov rsi, rbx
    rsi = v5056;

    // 0x140638d45: xor rsi, rdx
    rsi = t87;

    // 0x140638d48: imul rsi, rdx
    rsi = t88;

    // 0x140638d4c: mov rcx, rsi
    rcx = v5109;

    // 0x140638d4f: shr rcx, 0x3c
    rcx = t89;

    // 0x140638d53: mov r14, rsi
    r14 = v5109;

    // 0x140638d56: shr r14, 0x20
    r14 = t90;

    // 0x140638d5a: shr r14, cl
    r14 = t91;

    // 0x140638d5d: xor r8, r11
    r8 = t92;

    // 0x140638d60: imul r8, rax
    r8 = t93;

    // 0x140638d64: xor r14, rsi
    r14 = t94;

    // 0x140638d67: imul r14, rdx
    r14 = t95;

    // 0x140638d75: mov rdx, rbx
    rdx = v5056;

    // 0x140638d78: xor rdx, rax
    rdx = t96;

    // 0x140638d7b: imul rdx, rax
    rdx = t97;

    // 0x140638d7f: mov rcx, rdx
    rcx = v5171;

    // 0x140638d82: shr rcx, 0x3c
    rcx = t98;

    // 0x140638d86: mov rsi, rdx
    rsi = v5171;

    // 0x140638d89: shr rsi, 0x20
    rsi = t99;

    // 0x140638d8d: shr rsi, cl
    rsi = t100;

    // 0x140638d90: xor rsi, rdx
    rsi = t101;

    // 0x140638d93: imul rsi, rax
    rsi = t102;

    // 0x140638da6: xor r14, r8
    r14 = t103;

    // 0x140638dba: add rax, r14
    rax = t104;

    // 0x140638dbd: xor rsi, r8
    rsi = t105;

    // 0x140638dcc: xor r14, rsi
    r14 = t106;

    // 0x140638dcf: setne cl
    rcx = t107;

    // 0x140638de3: mov rsi, rbx
    rsi = v5056;

    // 0x140638de6: xor rsi, rdx
    rsi = t108;

    // 0x140638de9: imul rsi, rdx
    rsi = t109;

    // 0x140638ded: mov rcx, rsi
    rcx = v5301;

    // 0x140638df0: shr rcx, 0x3c
    rcx = t110;

    // 0x140638df4: mov rdi, rsi
    rdi = v5301;

    // 0x140638df7: shr rdi, 0x20
    rdi = t111;

    // 0x140638dfb: shr rdi, cl
    rdi = t112;

    // 0x140638dfe: xor rdi, rsi
    rdi = t113;

    // 0x140638e01: imul rdi, rdx
    rdi = t114;

    // 0x140638e05: xor rdi, r8
    rdi = t115;

    // 0x140638e14: xor rcx, rdi
    rcx = t116;

    // 0x140638e17: setne dl
    rdx = t117;

    // 0x140638e24: or rcx, r14
    rcx = t118;

    // 0x140638e27: sete r11b
    r11 = t119;

    // 0x140638e35: mov rsi, rbx
    rsi = v5056;

    // 0x140638e38: xor rsi, rdx
    rsi = t120;

    // 0x140638e3b: imul rsi, rdx
    rsi = t121;

    // 0x140638e3f: mov rcx, rsi
    rcx = v5404;

    // 0x140638e42: shr rcx, 0x3c
    rcx = t122;

    // 0x140638e46: mov rdi, rsi
    rdi = v5404;

    // 0x140638e49: shr rdi, 0x20
    rdi = t123;

    // 0x140638e4d: shr rdi, cl
    rdi = t124;

    // 0x140638e50: xor rdi, rsi
    rdi = t125;

    // 0x140638e53: imul rdi, rdx
    rdi = t126;

    // 0x140638e57: xor rdi, r8
    rdi = t127;

    // 0x140638e69: setne dl
    rdx = t128;

    // 0x140638e78: sete cl
    rcx = t129;

    // 0x140638e7b: and ecx, r11d
    rcx = t130;

    // 0x140638e82: imul rax, rcx
    rax = t131;

    // 0x140638e86: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2850;

    // 0x140638e99: sub r8, rax
    r8 = t132;

    // 0x140638ea7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4088;

    // 0x140638eab: or rcx, qword ptr [rbp - 0x40]
    rcx = t133;

    // 0x140638eaf: sete dl
    rdx = t134;

    // 0x140638ebf: mov r11, r10
    r11 = v5025;

    // 0x140638ec2: xor r11, rsi
    r11 = t135;

    // 0x140638ec5: imul r11, rsi
    r11 = t136;

    // 0x140638ec9: mov rcx, r11
    rcx = v5575;

    // 0x140638ecc: shr rcx, 0x3c
    rcx = t137;

    // 0x140638ed0: mov rdi, r11
    rdi = v5575;

    // 0x140638ed3: shr rdi, 0x20
    rdi = t138;

    // 0x140638ed7: shr rdi, cl
    rdi = t139;

    // 0x140638edd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4190;

    // 0x140638ee7: xor rdi, r11
    rdi = t140;

    // 0x140638eea: imul rdi, rsi
    rdi = t141;

    // 0x140638eee: xor rdi, qword ptr [rbp - 0x10]
    rdi = t142;

    // 0x140638ef9: add r8, rax
    r8 = v5504;

    // 0x140638efc: mov rcx, rdi
    rcx = v5637;

    // 0x140638eff: sub rcx, r8
    rcx = t143;

    // 0x140638f0c: add rax, rcx
    rax = t144;

    // 0x140638f13: add rax, r8
    rax = v5655;

    // 0x140638f20: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4207;

    // 0x140638f27: xor rsi, rdx
    rsi = v5695;

    // 0x140638f2e: mov rcx, rsi
    rcx = v5706;

    // 0x140638f35: mov r8, rsi
    r8 = v5706;

    // 0x140638f5b: sub rdi, rax
    rdi = t145;

    // 0x140638f62: mov rdx, r8
    rdx = v5746;

    // 0x140638f65: sub rdx, rax
    rdx = t146;

    // 0x140638f68: sub rdx, rdi
    rdx = v5780;

    // 0x140638f75: mov r8, qword ptr [rbp - 0x48]
    r8 = v2966;

    // 0x140638f79: xor r8, rsi
    r8 = v5796;

    // 0x140638f80: mov rcx, r8
    rcx = v5807;

    // 0x140638f87: mov r10, r8
    r10 = v5807;

    // 0x140638f8a: mov r11, r8
    r11 = v5807;

    // 0x140638f9e: add r8, rdx
    r8 = t147;

    // 0x140638fb8: sub r10, rax
    r10 = t148;

    // 0x140638fbb: sub r10, rdi
    r10 = v5881;

    // 0x140638fbe: sub r10, r8
    r10 = v5889;

    // 0x140638fcb: xor r13, rdx
    r13 = t149;

    // 0x140638fce: imul r13, rdx
    r13 = t150;

    // 0x140638fd2: mov rcx, r13
    rcx = v5914;

    // 0x140638fd5: shr rcx, 0x3c
    rcx = t151;

    // 0x140638fd9: mov rsi, r13
    rsi = v5914;

    // 0x140638fdc: shr rsi, 0x20
    rsi = t152;

    // 0x140638fe0: shr rsi, cl
    rsi = t153;

    // 0x140638fed: add rcx, r10
    rcx = t154;

    // 0x140638ff0: xor rsi, r13
    rsi = t155;

    // 0x140638ff3: imul rsi, rdx
    rsi = t156;

    // 0x140638ff7: xor rsi, qword ptr [rbp - 0x70]
    rsi = t157;

    // 0x140639006: add r9, rax
    r9 = v5687;

    // 0x140639009: mov rdx, rsi
    rdx = v5964;

    // 0x14063900c: sub rdx, rax
    rdx = t158;

    // 0x14063900f: sub rdx, rdi
    rdx = v5994;

    // 0x140639012: sub rdx, r8
    rdx = v6002;

    // 0x140639019: add r9, rcx
    r9 = v5984;

    // 0x14063901c: sub rdx, rcx
    rdx = v6010;

    // 0x140639029: sub rax, r9
    rax = t159;

    // 0x140639034: sub rdx, rax
    rdx = v6030;

    // 0x140639041: add rcx, rdx
    rcx = t160;

    // 0x140639044: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x140639048: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x14063904f: add r9, rdx
    r9 = t161;

    // 0x140639052: add r9, rax
    r9 = v6085;

    // 0x14063905d: add r9, rcx
    r9 = v6093;

    // 0x140639067: mov r12, rbx
    r12 = v5056;

    // 0x14063906a: mov eax, r12d
    rax = t162;

    // 0x14063906d: and eax, 0x3eff95
    rax = t163;

    // 0x140639072: add eax, eax
    rax = t164;

    // 0x140639074: lea edx, [rbx - 0x41006b]
    rdx = t165;

    // 0x14063907f: and edx, ecx
    rdx = t166;

    // 0x140639081: neg eax
    rax = t167;

    // 0x140639083: lea r11d, [rbx + rax]
    r11 = t168;

    // 0x140639087: add r11d, 0xffbeff95
    r11 = t169;

    // 0x14063908e: and r11d, ecx
    r11 = t170;

    // 0x140639091: mov rsi, rbx
    rsi = v5056;

    // 0x140639094: shr rsi, 0x18
    rsi = t171;

    // 0x140639098: mov rax, rbx
    rax = v5056;

    // 0x14063909b: shr rax, 0x17
    rax = t172;

    // 0x1406390a3: mov r9d, eax
    r9 = t173;

    // 0x1406390a6: and r9d, 0xffaffca5
    r9 = t174;

    // 0x1406390b5: setb cl
    rcx = t175;

    // 0x1406390bd: seta dil
    rdi = t176;

    // 0x1406390c1: lea edx, [rcx + rsi]
    rdx = t177;

    // 0x1406390c4: add edx, 0xffd7fe52
    rdx = t178;

    // 0x1406390d1: mov ebx, edx
    rbx = t178;

    // 0x1406390d3: sub edx, r9d
    rdx = t179;

    // 0x1406390d6: sub edx, edi
    rdx = t180;

    // 0x1406390d8: mov r10d, edx
    r10 = t180;

    // 0x1406390db: shl rdx, 0x18
    rdx = t181;

    // 0x1406390df: or r11, rdx
    r11 = t182;

    // 0x1406390e7: and ebx, eax
    rbx = t183;

    // 0x1406390e9: and r10d, eax
    r10 = t184;

    // 0x1406390f2: mov r14, r12
    r14 = v6124;

    // 0x1406390f5: shr r14, 0x30
    r14 = t185;

    // 0x140639100: mov rax, r12
    rax = v6124;

    // 0x140639103: shr rax, 0x2f
    rax = t186;

    // 0x14063910e: mov edx, eax
    rdx = t187;

    // 0x140639110: and edx, 0x279f
    rdx = t188;

    // 0x140639116: mov rax, qword ptr [rbp - 8]
    rax = v2792;

    // 0x140639124: add esi, ecx
    rsi = t189;

    // 0x140639126: sub esi, r15d
    rsi = t190;

    // 0x140639129: and esi, r13d
    rsi = t191;

    // 0x140639137: sete al
    rax = t192;

    // 0x14063913a: and eax, ecx
    rax = t193;

    // 0x140639144: setb cl
    rcx = t194;

    // 0x140639147: or ecx, eax
    rcx = t195;

    // 0x140639149: add r15d, r9d
    r15 = t196;

    // 0x14063914c: add r15d, edi
    r15 = t197;

    // 0x14063914f: neg r15d
    r15 = t198;

    // 0x140639152: and r15d, r13d
    r15 = t199;

    // 0x14063915a: sete al
    rax = t200;

    // 0x14063915d: and eax, edi
    rax = t201;

    // 0x140639164: seta sil
    rsi = t202;

    // 0x140639168: or esi, eax
    rsi = t203;

    // 0x14063916a: add esi, edx
    rsi = t204;

    // 0x14063916c: add ecx, r14d
    rcx = t205;

    // 0x14063916f: sub ecx, esi
    rcx = t206;

    // 0x140639171: add ecx, 0xffff93cf
    rcx = t207;

    // 0x140639177: shl rcx, 0x30
    rcx = t208;

    // 0x140639185: and r11, rax
    r11 = t209;

    // 0x140639188: or r11, rcx
    r11 = t210;

    // 0x14063918b: mov r8, qword ptr [rbp - 0x30]
    r8 = v2673;

    // 0x14063918f: mov rdi, qword ptr [r8 + 8]
    rdi = v2048;

    // 0x14063919a: sub rdi, r11
    rdi = t211;

    // 0x14063919d: mov r13, rdi
    r13 = v6640;

    // 0x1406391a0: imul r13, qword ptr [rbp - 0x28]
    r13 = t212;

    // 0x1406391a5: add r11, r13
    r11 = t213;

    // 0x1406391a8: mov rax, qword ptr [rbp - 0x58]
    rax = v5608;

    // 0x1406391ac: or rax, qword ptr [rbp - 0x38]
    rax = v5529;

    // 0x1406391be: mov rcx, qword ptr [rbp - 8]
    rcx = v2792;

    // 0x1406391c9: sub r10, r11
    r10 = t214;

    // 0x1406391d6: add r10, rdx
    r10 = t215;

    // 0x1406391dd: mov eax, r12d
    rax = t216;

    // 0x1406391e0: and eax, 0x528053
    rax = t217;

    // 0x1406391e5: add eax, eax
    rax = t218;

    // 0x1406391e7: neg eax
    rax = t219;

    // 0x1406391e9: lea esi, [r12 + rax]
    rsi = t220;

    // 0x1406391ed: add esi, 0xffd28053
    rsi = t221;

    // 0x1406391f3: lea eax, [r12 - 0x2d7fad]
    rax = t222;

    // 0x140639200: and eax, edx
    rax = t223;

    // 0x140639202: and esi, edx
    rsi = t224;

    // 0x140639204: mov r14, qword ptr [rbp - 0x10]
    r14 = v6199;

    // 0x140639208: and r14d, 0xffb3ccc9
    r14 = t225;

    // 0x14063921a: setb dl
    rdx = t226;

    // 0x140639222: seta r9b
    r9 = t227;

    // 0x140639226: mov rax, r8
    rax = v6625;

    // 0x140639229: mov r8, qword ptr [r8 + 0xe8]
    r8 = v2051;

    // 0x140639234: mov r8, qword ptr [rax + 0xf8]
    r8 = v2053;

    // 0x14063924d: mov r8, qword ptr [rax + 0x120]
    r8 = v2057;

    // 0x14063925b: mov r8, qword ptr [rax + 0x150]
    r8 = v2403;

    // 0x140639266: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x14063927b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3434;

    // 0x140639282: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3836;

    // 0x14063928d: mov r8, qword ptr [rbp - 0x90]
    r8 = v6190;

    // 0x140639294: lea eax, [rdx + r8]
    rax = t228;

    // 0x140639298: add eax, 0xffd9e664
    rax = t229;

    // 0x14063929d: mov ebx, eax
    rbx = t229;

    // 0x14063929f: sub eax, r14d
    rax = t230;

    // 0x1406392a2: sub eax, r9d
    rax = t231;

    // 0x1406392a5: mov r12d, eax
    r12 = t231;

    // 0x1406392a8: shl rax, 0x18
    rax = t232;

    // 0x1406392ac: or rsi, rax
    rsi = t233;

    // 0x1406392af: add r8d, edx
    r8 = t234;

    // 0x1406392b7: and ebx, eax
    rbx = t235;

    // 0x1406392b9: and r12d, eax
    r12 = t236;

    // 0x1406392c2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6363;

    // 0x1406392c9: and r15d, 0x2b79
    r15 = t237;

    // 0x1406392d7: sub r8d, eax
    r8 = t238;

    // 0x1406392da: and r8d, r14d
    r8 = t239;

    // 0x1406392ee: sete cl
    rcx = t240;

    // 0x1406392f1: and ecx, edx
    rcx = t241;

    // 0x1406392fc: setb r14b
    r14 = t242;

    // 0x140639300: or r14d, ecx
    r14 = t243;

    // 0x140639303: add eax, dword ptr [rbp - 0x10]
    rax = t244;

    // 0x140639306: add eax, r9d
    rax = t245;

    // 0x140639309: neg eax
    rax = t246;

    // 0x140639310: and eax, ecx
    rax = t247;

    // 0x140639317: sete dl
    rdx = t248;

    // 0x14063931a: and edx, r9d
    rdx = t249;

    // 0x140639329: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5039;

    // 0x140639334: seta al
    rax = t250;

    // 0x140639337: or eax, edx
    rax = t251;

    // 0x140639339: add eax, r15d
    rax = t252;

    // 0x14063933c: add r14d, dword ptr [rbp - 0x98]
    r14 = t253;

    // 0x140639343: sub r14d, eax
    r14 = t254;

    // 0x140639350: and rsi, rax
    rsi = t255;

    // 0x140639353: add r14d, 0x15bc
    r14 = t256;

    // 0x14063935a: shl r14, 0x30
    r14 = t257;

    // 0x14063935e: sub rsi, r11
    rsi = t258;

    // 0x140639361: add rsi, r14
    rsi = t259;

    // 0x140639364: add r13, r10
    r13 = v6650;

    // 0x140639367: sub rdi, r13
    rdi = t260;

    // 0x140639374: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t261;

    // 0x14063938a: sub rdx, r11
    rdx = t262;

    // 0x14063938d: sub r8, r11
    r8 = t263;

    // 0x140639390: lea rcx, [r11 + r10]
    rcx = v6654;

    // 0x140639394: sub rsi, r10
    rsi = v7262;

    // 0x140639397: sub rdx, r10
    rdx = v7298;

    // 0x14063939a: sub r8, r10
    r8 = v7306;

    // 0x14063939d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4959;

    // 0x1406393a8: add rcx, rsi
    rcx = v7314;

    // 0x1406393ab: sub rdi, rsi
    rdi = v7278;

    // 0x1406393ae: sub rdx, rsi
    rdx = v7324;

    // 0x1406393b1: sub r8, rsi
    r8 = v7332;

    // 0x1406393b4: mov rax, rdi
    rax = v7354;

    // 0x1406393bc: sub rdx, rax
    rdx = v7362;

    // 0x1406393c4: sub r8, rax
    r8 = v7370;

    // 0x1406393c7: add rax, rdx
    rax = v7392;

    // 0x1406393ca: sub r8, rdx
    r8 = v7396;

    // 0x1406393cd: add rcx, rax
    rcx = v7346;

    // 0x1406393d0: sub rdi, rax
    rdi = v7354;

    // 0x1406393db: add rcx, r8
    rcx = v7420;

    // 0x1406393de: sub rdi, r8
    rdi = v7428;

    // 0x1406393e9: add rdi, rcx
    rdi = v7440;

    // 0x1406393f6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6105;

    // 0x1406393fd: add rcx, rax
    rcx = t264;

    // 0x140639400: add rcx, 0x5874e
    rcx = t265;

    // 0x14063940e: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x140639419: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5468;

    // 0x140639420: or rbx, qword ptr [rbp - 0xd0]
    rbx = t266;

    // 0x140639431: mov rax, qword ptr [rbp - 0x110]
    rax = v3714;

    // 0x14063943c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4207;

    // 0x140639443: sub rax, rdx
    rax = v7534;

    // 0x140639446: mov r14, qword ptr [rbp - 0x38]
    r14 = v5529;

    // 0x14063944e: sub rcx, rdx
    rcx = v7536;

    // 0x140639451: sub rcx, rax
    rcx = v7556;

    // 0x140639454: mov r13, qword ptr [rbp - 0x58]
    r13 = v5608;

    // 0x14063945c: add rcx, rax
    rcx = v7552;

    // 0x14063945f: mov r15, rcx
    r15 = v7578;

    // 0x140639469: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4550;

    // 0x14063946d: mov rax, qword ptr [rbp - 0x20]
    rax = v6686;

    // 0x140639471: sub rax, rsi
    rax = t267;

    // 0x14063947e: add rax, rcx
    rax = t268;

    // 0x140639481: mov rdx, rax
    rdx = v7613;

    // 0x140639492: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2863;

    // 0x140639499: mov r8, qword ptr [rbp - 0x40]
    r8 = v6897;

    // 0x14063949d: sub rcx, r8
    rcx = t269;

    // 0x1406394a0: add rcx, rax
    rcx = t270;

    // 0x1406394a3: mov r10, qword ptr [rbp - 0x28]
    r10 = v5486;

    // 0x1406394a7: mov rdi, r10
    rdi = v7652;

    // 0x1406394aa: imul rdi, rsi
    rdi = t271;

    // 0x1406394b8: imul r9, rdi
    r9 = t272;

    // 0x1406394bc: mov rsi, rdx
    rsi = v7621;

    // 0x1406394bf: add rsi, r9
    rsi = t273;

    // 0x1406394c2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6664;

    // 0x1406394ce: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6910;

    // 0x1406394d2: sub rsi, r8
    rsi = t274;

    // 0x1406394d9: or rdx, r10
    rdx = v7652;

    // 0x1406394dc: imul rdx, rsi
    rdx = t275;

    // 0x1406394e4: sub rcx, rdx
    rcx = t276;

    // 0x1406394f1: add rax, rcx
    rax = t277;

    // 0x140639501: mov r12, qword ptr [rbp - 0x70]
    r12 = v6845;

    // 0x140639505: imul rcx, r12
    rcx = t278;

    // 0x14063950d: mov rcx, r15
    rcx = v7586;

    // 0x14063951a: mov rdx, rcx
    rdx = v7782;

    // 0x140639528: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4910;

    // 0x14063952f: mov r15, rsi
    r15 = v7818;

    // 0x140639532: or r15, r11
    r15 = v7340;

    // 0x14063954a: imul rdx, r10
    rdx = t279;

    // 0x140639558: add r10, rdx
    r10 = t280;

    // 0x140639566: sub rdx, r10
    rdx = v7846;

    // 0x140639573: add r10, rdx
    r10 = t281;

    // 0x140639581: sub rdx, r10
    rdx = v7875;

    // 0x14063958e: add r10, rdx
    r10 = t282;

    // 0x140639599: mov r8, r11
    r8 = v7340;

    // 0x14063959c: or r8, r14
    r8 = v7550;

    // 0x1406395a6: mov r10, r14
    r10 = v7550;

    // 0x1406395a9: mov rcx, rbx
    rcx = v7525;

    // 0x1406395ac: mov rax, qword ptr [rbp - 0x100]
    rax = v5364;

    // 0x1406395b3: or rcx, rax
    rcx = t283;

    // 0x1406395b6: or rcx, r8
    rcx = v7967;

    // 0x1406395b9: or rcx, r13
    rcx = v7974;

    // 0x1406395bc: mov r14, r13
    r14 = v7572;

    // 0x1406395bf: or rcx, rsi
    rcx = v7981;

    // 0x1406395c2: mov r11, rcx
    r11 = v7990;

    // 0x1406395c5: imul r11, r12
    r11 = t284;

    // 0x1406395d3: imul rsi, r11
    rsi = t285;

    // 0x1406395d7: add rsi, qword ptr [rbp - 8]
    rsi = t286;

    // 0x1406395ec: imul r8, rdi
    r8 = t287;

    // 0x1406395f0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4550;

    // 0x1406395f4: add r8, rsi
    r8 = t288;

    // 0x140639608: imul r13, rsi
    r13 = t289;

    // 0x140639616: imul rsi, rdi
    rsi = t290;

    // 0x14063961a: mov rdi, rax
    rdi = v7965;

    // 0x14063961d: or rdi, r10
    rdi = v8067;

    // 0x140639620: or rdi, rbx
    rdi = t291;

    // 0x140639623: sub r9, qword ptr [rbp - 0x20]
    r9 = v7662;

    // 0x140639627: add r13, r9
    r13 = t292;

    // 0x14063962a: add rsi, r9
    rsi = t293;

    // 0x140639631: mov rbx, r9
    rbx = v8083;

    // 0x140639638: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6871;

    // 0x14063964a: mov r12, rdi
    r12 = v8126;

    // 0x14063966d: add r10, rdi
    r10 = v8146;

    // 0x140639674: mov r8, r14
    r8 = v7988;

    // 0x140639682: sub rdi, r10
    rdi = v8146;

    // 0x140639685: add r9, rdi
    r9 = v8179;

    // 0x14063969e: add rax, rdi
    rax = v8179;

    // 0x1406396b3: add r14, rdi
    r14 = v8179;

    // 0x1406396b6: mov r10, rcx
    r10 = v7990;

    // 0x1406396b9: mov rax, qword ptr [rbp - 0x40]
    rax = v6897;

    // 0x1406396bd: imul rcx, rax
    rcx = t294;

    // 0x1406396cb: imul rdi, rcx
    rdi = t295;

    // 0x1406396e0: imul r9, rax
    r9 = t296;

    // 0x1406396ee: imul rcx, rdi
    rcx = t297;

    // 0x1406396f2: add r9, rcx
    r9 = t298;

    // 0x1406396ff: imul r15, rax
    r15 = t299;

    // 0x140639703: add r15, rcx
    r15 = t300;

    // 0x140639706: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5226;

    // 0x14063970d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5637;

    // 0x140639714: sub rcx, rsi
    rcx = t301;

    // 0x140639721: add rdi, rcx
    rdi = t302;

    // 0x14063972f: lea rcx, [rsi + rdi]
    rcx = v8308;

    // 0x140639733: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5746;

    // 0x14063973a: sub rsi, rcx
    rsi = t303;

    // 0x140639747: add rdi, rsi
    rdi = t304;

    // 0x140639756: add rcx, rdi
    rcx = v8345;

    // 0x140639759: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5859;

    // 0x140639760: sub rsi, rcx
    rsi = t305;

    // 0x14063976d: add rax, rsi
    rax = t306;

    // 0x14063977c: add rcx, rax
    rcx = v8382;

    // 0x140639789: sub rax, rcx
    rax = t307;

    // 0x14063978c: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4928;

    // 0x14063979e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6072;

    // 0x1406397a2: add rsi, rax
    rsi = v8460;

    // 0x1406397a5: add rcx, rsi
    rcx = t308;

    // 0x1406397b2: sub rax, rcx
    rax = t309;

    // 0x1406397b5: mov rsi, rax
    rsi = v8480;

    // 0x1406397b8: sub rdx, qword ptr [rbp - 0x10]
    rdx = v7908;

    // 0x1406397c6: add rcx, rdx
    rcx = t310;

    // 0x1406397d8: sub rdx, rcx
    rdx = v8490;

    // 0x1406397e5: add rax, rdx
    rax = t311;

    // 0x1406397e8: mov rcx, rdi
    rcx = v8443;

    // 0x1406397f6: sub rdx, rax
    rdx = v8523;

    // 0x140639803: add rax, rdx
    rax = t312;

    // 0x140639806: mov rdx, rax
    rdx = v8568;

    // 0x140639810: sub r13, rbx
    r13 = v8091;

    // 0x14063981e: mov r8, qword ptr [rbp - 0x18]
    r8 = v8099;

    // 0x140639822: sub r8, rbx
    r8 = v8612;

    // 0x140639825: sub r8, r13
    r8 = v8614;

    // 0x140639828: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4870;

    // 0x140639837: mov r8, qword ptr [rbp - 0x38]
    r8 = v8195;

    // 0x14063983b: mov rax, qword ptr [rbp - 8]
    rax = v8216;

    // 0x14063983f: sub rax, r8
    rax = v8649;

    // 0x14063984a: sub r14, r8
    r14 = v8241;

    // 0x14063984d: sub r14, rax
    r14 = v8674;

    // 0x14063985f: sub r15, r9
    r15 = v8300;

    // 0x140639883: or rdi, rcx
    rdi = v8541;

    // 0x140639890: imul rax, qword ptr [rbp - 0x70]
    rax = t313;

    // 0x14063989f: imul r11, rcx
    r11 = t314;

    // 0x1406398a3: add r11, rax
    r11 = t315;

    // 0x1406398aa: add r11, qword ptr [rbp - 0x170]
    r11 = v8009;

    // 0x1406398b1: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x1406398c6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4207;

    // 0x1406398d1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7578;

    // 0x1406398d8: sub rcx, r13
    rcx = v8823;

    // 0x1406398db: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7803;

    // 0x1406398e2: sub rcx, r8
    rcx = v8829;

    // 0x1406398ea: mov r11, qword ptr [rbp - 0x180]
    r11 = v6858;

    // 0x1406398f1: imul r10, r11
    r10 = t316;

    // 0x1406398ff: imul r9, r10
    r9 = t317;

    // 0x14063990d: imul rax, r11
    rax = t318;

    // 0x14063991b: imul r10, rdx
    r10 = t319;

    // 0x14063991f: add r10, rax
    r10 = t320;

    // 0x140639922: mov rax, rsi
    rax = v8821;

    // 0x140639925: add rsi, r13
    rsi = v8827;

    // 0x140639934: mov r13, qword ptr [rbp - 0x188]
    r13 = v6884;

    // 0x14063993b: imul rax, r13
    rax = t321;

    // 0x14063993f: sub rax, rdx
    rax = v8899;

    // 0x140639942: imul rax, qword ptr [rbp - 0x28]
    rax = t322;

    // 0x140639947: add rax, rdx
    rax = v8911;

    // 0x14063994a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7943;

    // 0x140639951: or rbx, qword ptr [rbp - 0x58]
    rbx = v5608;

    // 0x140639955: or rbx, qword ptr [rbp - 0x130]
    rbx = v4910;

    // 0x140639966: imul rdx, r13
    rdx = t323;

    // 0x14063996a: sub r13, rax
    r13 = t324;

    // 0x140639975: sub rdx, rax
    rdx = t325;

    // 0x140639978: sub rdx, rbx
    rdx = v8961;

    // 0x14063997f: or rdi, qword ptr [rbp - 0x68]
    rdi = v4543;

    // 0x140639983: add rsi, r8
    rsi = v8837;

    // 0x140639986: mov r13, qword ptr [rbp - 0x110]
    r13 = v7782;

    // 0x14063998d: sub r13, r8
    r13 = v8996;

    // 0x140639990: add rsi, rcx
    rsi = v8847;

    // 0x140639993: sub r13, rcx
    r13 = v8998;

    // 0x14063999a: add r13, rsi
    r13 = v9006;

    // 0x14063999d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x1406399b5: imul rcx, r11
    rcx = t326;

    // 0x1406399b9: add r9, rcx
    r9 = t327;

    // 0x1406399bc: add r10, r9
    r10 = v9060;

    // 0x1406399c6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8036;

    // 0x1406399cd: add rcx, qword ptr [rbp - 0x20]
    rcx = v9087;

    // 0x1406399d1: add rcx, qword ptr [rbp - 0x150]
    rcx = v9089;

    // 0x1406399d8: add rcx, qword ptr [rbp - 0x158]
    rcx = v9097;

    // 0x1406399df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8632;

    // 0x1406399e3: add rdi, rcx
    rdi = v9105;

    // 0x1406399ff: add r12, rcx
    r12 = v9143;

    // 0x140639a02: add r12, qword ptr [rbp - 0x100]
    r12 = v8158;

    // 0x140639a09: add r12, qword ptr [rbp - 0x38]
    r12 = v8195;

    // 0x140639a0d: add r12, qword ptr [rbp - 8]
    r12 = v8659;

    // 0x140639a11: add r14, r12
    r14 = v9171;

    // 0x140639a1b: add rax, rbx
    rax = v8915;

    // 0x140639a1e: add rdx, rax
    rdx = v9198;

    // 0x140639a28: mov rax, qword ptr [rbp - 0x190]
    rax = v5211;

    // 0x140639a43: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6897;

    // 0x140639a47: imul rax, rdi
    rax = t328;

    // 0x140639a4b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8259;

    // 0x140639a52: add rcx, rax
    rcx = t329;

    // 0x140639a55: add rcx, qword ptr [rbp - 0x160]
    rcx = v9255;

    // 0x140639a5c: add r15, rcx
    r15 = v9263;

    // 0x140639a66: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7721;

    // 0x140639a6a: lea rax, [rdx + rdi]
    rax = t330;

    // 0x140639a6e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7695;

    // 0x140639a72: sub rcx, rdx
    rcx = t331;

    // 0x140639a75: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7829;

    // 0x140639a7c: add rax, rdx
    rax = v9292;

    // 0x140639a7f: sub rcx, rdx
    rcx = v9296;

    // 0x140639a8a: add rcx, rax
    rcx = v9306;

    // 0x140639a94: mov rax, qword ptr [rbp - 0x88]
    rax = v5226;

    // 0x140639a9b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6072;

    // 0x140639a9f: add rax, rdx
    rax = t332;

    // 0x140639aa2: add rax, qword ptr [rbp - 0xf0]
    rax = v9349;

    // 0x140639aa9: add rax, qword ptr [rbp - 0xe8]
    rax = v9357;

    // 0x140639ab0: add rax, qword ptr [rbp - 0xa0]
    rax = v9365;

    // 0x140639ab7: add rax, qword ptr [rbp - 0x90]
    rax = v9373;

    // 0x140639abe: mov rcx, rax
    rcx = v9381;

    // 0x140639acb: add rax, rcx
    rax = t333;

    // 0x140639ace: add rax, qword ptr [rbp - 0x168]
    rax = v9393;

    // 0x140639ae9: add rax, qword ptr [rbp - 0x108]
    rax = t334;

    // 0x140639af7: mov r12, rsi
    r12 = v9034;

    // 0x140639b04: imul rax, qword ptr [rbp - 0x28]
    rax = t335;

    // 0x140639b09: add rax, qword ptr [rbp - 0x198]
    rax = t336;

    // 0x140639b10: add rax, qword ptr [rbp - 0xc8]
    rax = v9457;

    // 0x140639b17: add rax, qword ptr [rbp - 0xc0]
    rax = v9465;

    // 0x140639b1e: add rax, qword ptr [rbp - 0x10]
    rax = v9473;

    // 0x140639b22: add rax, qword ptr [rbp - 0xe0]
    rax = v9481;

    // 0x140639b29: add rax, qword ptr [rbp - 0x98]
    rax = v9489;

    // 0x140639b30: add rax, qword ptr [rbp - 0x178]
    rax = v9497;

    // 0x140639b37: mov rcx, rax
    rcx = v9505;

    // 0x140639b44: add rax, rcx
    rax = t337;

    // 0x140639b47: add rax, qword ptr [rbp - 0xf8]
    rax = t338;

    // 0x140639b55: pop rbp
    rbp = v2057;

    // 0x1403f583b: mov rsp, r12
    rsp = v9449;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7460;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v8798;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9026;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9068;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9115;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9179;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9206;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9225;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9271;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9326;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccac3: mov rsi, rdx
    rsi = v9615;

    // 0x1400ccac6: mov rax, rcx
    rax = v9559;

    // 0x1400ccad3: mov r8, rcx
    r8 = v9559;

    // 0x1400ccad6: imul r8, rdx
    r8 = t339;

    // 0x1400ccada: mov rdi, r8
    rdi = v9677;

    // 0x1400ccadd: shr rdi, 0x20
    rdi = t340;

    // 0x1400ccae1: mov rcx, r8
    rcx = v9677;

    // 0x1400ccae4: shr rcx, 0x3c
    rcx = t341;

    // 0x1400ccae8: shr rdi, cl
    rdi = t342;

    // 0x1400ccaeb: xor rdi, r8
    rdi = t343;

    // 0x1400ccaee: imul rdi, rdx
    rdi = t344;

    // 0x1400ccaf2: xor rdi, rax
    rdi = t345;

    // 0x1400ccaff: imul rcx, rdi
    rcx = t346;

    // 0x1400ccb0a: neg rcx
    rcx = t347;

    // 0x1400ccb1b: imul rdx, rdi
    rdx = t348;

    // 0x1400ccb26: neg rdx
    rdx = t349;

    // 0x1400ccb29: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x1400ccb37: imul r9, rdi
    r9 = t350;

    // 0x1400ccb45: xor r8, rax
    r8 = t351;

    // 0x1400ccb48: xor r8, r9
    r8 = t352;

    // 0x1400ccb55: and r9, rcx
    r9 = 0x0;

    // 0x1400ccb58: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400ccb66: imul rax, rdi
    rax = t353;

    // 0x1400ccb71: sub r10, rax
    r10 = t354;

    // 0x1400ccb74: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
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
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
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
    *(uint8_t*)0x7fff001fee97 = t369;
    *(uint8_t*)0x7fff001fee96 = t370;
    *(uint8_t*)0x7fff001fee95 = t371;
    *(uint8_t*)0x7fff001fee94 = t372;
    *(uint8_t*)0x7fff001fee93 = t373;
    *(uint8_t*)0x7fff001fee92 = t374;
    *(uint8_t*)0x7fff001fee91 = t375;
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
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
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
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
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
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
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
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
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

    // 0x1403ac9ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a5694f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a56960: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406385ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406385d8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf88eba3214d3f613;

    // 0x1406385de: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1406385ee: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf88eba3214d3f614;

    // 0x1406385f4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2850;

    // 0x14063860d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x140638631: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe0d60fb553c8029a;

    // 0x140638637: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x1406386e3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2966;

    // 0x140638706: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3076;

    // 0x140638759: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140638766: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3271;

    // 0x14063879c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8bbea6ef96f10332;

    // 0x1406387a5: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3352;

    // 0x1406387b6: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v2863;

    // 0x1406387dd: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3434;

    // 0x14063888a: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140638894: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406388ac: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v3714;

    // 0x1406388bb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v3732;

    // 0x140638917: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3836;

    // 0x140638997: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t439;
    *(uint8_t*)0x7fff001fedf6 = t440;
    *(uint8_t*)0x7fff001fedf5 = t441;
    *(uint8_t*)0x7fff001fedf4 = t442;
    *(uint8_t*)0x7fff001fedf3 = t443;
    *(uint8_t*)0x7fff001fedf2 = t444;
    *(uint8_t*)0x7fff001fedf1 = t445;
    *(uint64_t*)0x7fff001fedf0 = v3979;

    // 0x1406389ac: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t446;
    *(uint8_t*)0x7fff001fed2e = t447;
    *(uint8_t*)0x7fff001fed2d = t448;
    *(uint8_t*)0x7fff001fed2c = t449;
    *(uint8_t*)0x7fff001fed2b = t450;
    *(uint8_t*)0x7fff001fed2a = t451;
    *(uint8_t*)0x7fff001fed29 = t452;
    *(uint64_t*)0x7fff001fed28 = v3910;

    // 0x1406389d5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v3959;

    // 0x1406389e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t460;
    *(uint8_t*)0x7fff001fedb6 = t461;
    *(uint8_t*)0x7fff001fedb5 = t462;
    *(uint8_t*)0x7fff001fedb4 = t463;
    *(uint8_t*)0x7fff001fedb3 = t464;
    *(uint8_t*)0x7fff001fedb2 = t465;
    *(uint8_t*)0x7fff001fedb1 = t466;
    *(uint64_t*)0x7fff001fedb0 = v4088;

    // 0x140638a2f: cmp r9, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x140638a35: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4190;

    // 0x140638a75: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140638aaf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4207;

    // 0x140638ae5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4307;

    // 0x140638b4b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4523;

    // 0x140638b5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t468;
    *(uint8_t*)0x7fff001fee1e = t469;
    *(uint8_t*)0x7fff001fee1d = t470;
    *(uint8_t*)0x7fff001fee1c = t471;
    *(uint8_t*)0x7fff001fee1b = t472;
    *(uint8_t*)0x7fff001fee1a = t473;
    *(uint8_t*)0x7fff001fee19 = t474;
    *(uint64_t*)0x7fff001fee18 = v4550;

    // 0x140638c0c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v4658;

    // 0x140638c6c: cmp r12, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x140638c7c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4870;

    // 0x140638c8c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4543;

    // 0x140638c94: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4910;

    // 0x140638c9f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4928;

    // 0x140638ca9: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4941;

    // 0x140638cbb: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v4959;

    // 0x140638d01: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5039;

    // 0x140638d9f: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5211;

    // 0x140638da9: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t483;
    *(uint8_t*)0x7fff001fedae = t484;
    *(uint8_t*)0x7fff001fedad = t485;
    *(uint8_t*)0x7fff001fedac = t486;
    *(uint8_t*)0x7fff001fedab = t487;
    *(uint8_t*)0x7fff001fedaa = t488;
    *(uint8_t*)0x7fff001feda9 = t489;
    *(uint64_t*)0x7fff001feda8 = v5226;

    // 0x140638dd2: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5277;

    // 0x140638e1a: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5364;

    // 0x140638e66: cmp rdi, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x140638e6c: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5468;

    // 0x140638e7b: and ecx, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x140638e7e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t492;
    *(uint8_t*)0x7fff001fee0e = t493;
    *(uint8_t*)0x7fff001fee0d = t494;
    *(uint8_t*)0x7fff001fee0c = t495;
    *(uint8_t*)0x7fff001fee0b = t496;
    *(uint8_t*)0x7fff001fee0a = t497;
    *(uint8_t*)0x7fff001fee09 = t498;
    *(uint64_t*)0x7fff001fee08 = v5486;

    // 0x140638e9f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5529;

    // 0x140638ee3: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5608;

    // 0x140638ef2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t499;
    *(uint8_t*)0x7fff001fed46 = t500;
    *(uint8_t*)0x7fff001fed45 = t501;
    *(uint8_t*)0x7fff001fed44 = t502;
    *(uint8_t*)0x7fff001fed43 = t503;
    *(uint8_t*)0x7fff001fed42 = t504;
    *(uint8_t*)0x7fff001fed41 = t505;
    *(uint64_t*)0x7fff001fed40 = v5637;

    // 0x140638f4a: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5746;

    // 0x140638fac: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v5859;

    // 0x140638ffb: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t506;
    *(uint8_t*)0x7fff001fed2e = t507;
    *(uint8_t*)0x7fff001fed2d = t508;
    *(uint8_t*)0x7fff001fed2c = t509;
    *(uint8_t*)0x7fff001fed2b = t510;
    *(uint8_t*)0x7fff001fed2a = t511;
    *(uint8_t*)0x7fff001fed29 = t512;
    *(uint64_t*)0x7fff001fed28 = v5964;

    // 0x14063904b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x4e;
    *(uint8_t*)0x7fff001fedb6 = 0x4;
    *(uint8_t*)0x7fff001fedb5 = 0x2c;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0xa0;
    *(uint8_t*)0x7fff001fedb2 = 0xc0;
    *(uint8_t*)0x7fff001fedb1 = 0x10;
    *(uint64_t*)0x7fff001fedb0 = v6072;

    // 0x140639060: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t513;
    *(uint8_t*)0x7fff001fed86 = t514;
    *(uint8_t*)0x7fff001fed85 = t515;
    *(uint8_t*)0x7fff001fed84 = t516;
    *(uint8_t*)0x7fff001fed83 = t517;
    *(uint8_t*)0x7fff001fed82 = t518;
    *(uint8_t*)0x7fff001fed81 = t519;
    *(uint64_t*)0x7fff001fed80 = v6105;

    // 0x14063906a: mov eax, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x14063906d: and eax, 0x3eff95
    *(bytes<0>*)<sym> = t521;

    // 0x140639072: add eax, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140639074: lea edx, [rbx - 0x41006b]
    *(bytes<0>*)<sym> = t523;

    // 0x14063907f: and edx, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x140639081: neg eax
    *(bytes<0>*)<sym> = t525;

    // 0x140639083: lea r11d, [rbx + rax]
    *(bytes<0>*)<sym> = t526;

    // 0x140639087: add r11d, 0xffbeff95
    *(bytes<0>*)<sym> = t527;

    // 0x14063908e: and r11d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x14063909f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
    *(uint64_t*)0x7fff001fee20 = v6199;

    // 0x1406390a3: mov r9d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1406390a6: and r9d, 0xffaffca5
    *(bytes<0>*)<sym> = t537;

    // 0x1406390af: cmp edx, 0xbeff95
    *(bytes<0>*)<sym> = t538;

    // 0x1406390ba: cmp r11d, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1406390c1: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t540;

    // 0x1406390c4: add edx, 0xffd7fe52
    *(bytes<0>*)<sym> = t541;

    // 0x1406390ca: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t542;
    *(uint8_t*)0x7fff001feda6 = t543;
    *(uint8_t*)0x7fff001feda5 = t544;
    *(uint8_t*)0x7fff001feda4 = t545;
    *(uint8_t*)0x7fff001feda3 = t546;
    *(uint8_t*)0x7fff001feda2 = t547;
    *(uint8_t*)0x7fff001feda1 = t548;
    *(uint64_t*)0x7fff001feda0 = v6190;

    // 0x1406390d3: sub edx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x1406390d6: sub edx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x1406390e7: and ebx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1406390e9: and r10d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1406390f9: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t553;
    *(uint8_t*)0x7fff001fed9e = t554;
    *(uint8_t*)0x7fff001fed9d = t555;
    *(uint8_t*)0x7fff001fed9c = t556;
    *(uint8_t*)0x7fff001fed9b = t557;
    *(uint8_t*)0x7fff001fed9a = t558;
    *(uint8_t*)0x7fff001fed99 = t559;
    *(uint64_t*)0x7fff001fed98 = v6343;

    // 0x140639107: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t560;
    *(uint8_t*)0x7fff001fed96 = t561;
    *(uint8_t*)0x7fff001fed95 = t562;
    *(uint8_t*)0x7fff001fed94 = t563;
    *(uint8_t*)0x7fff001fed93 = t564;
    *(uint8_t*)0x7fff001fed92 = t565;
    *(uint8_t*)0x7fff001fed91 = t566;
    *(uint64_t*)0x7fff001fed90 = v6363;

    // 0x14063910e: mov edx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x140639110: and edx, 0x279f
    *(bytes<0>*)<sym> = t568;

    // 0x140639124: add esi, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x140639126: sub esi, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x140639129: and esi, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x140639134: cmp esi, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x14063913a: and eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14063913e: cmp ebx, 0xd7fe52
    *(bytes<0>*)<sym> = t574;

    // 0x140639147: or ecx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x140639149: add r15d, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x14063914c: add r15d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14063914f: neg r15d
    *(bytes<0>*)<sym> = t578;

    // 0x140639152: and r15d, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x140639157: cmp r15d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x14063915d: and eax, edi
    *(bytes<0>*)<sym> = t581;

    // 0x140639161: cmp r10d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x140639168: or esi, eax
    *(bytes<0>*)<sym> = t583;

    // 0x14063916a: add esi, edx
    *(bytes<0>*)<sym> = t584;

    // 0x14063916c: add ecx, r14d
    *(bytes<0>*)<sym> = t585;

    // 0x14063916f: sub ecx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x140639171: add ecx, 0xffff93cf
    *(bytes<0>*)<sym> = t587;

    // 0x140639193: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t588;
    *(uint8_t*)0x7fff001fed8e = t589;
    *(uint8_t*)0x7fff001fed8d = t590;
    *(uint8_t*)0x7fff001fed8c = t591;
    *(uint8_t*)0x7fff001fed8b = t592;
    *(uint8_t*)0x7fff001fed8a = t593;
    *(uint8_t*)0x7fff001fed89 = t594;
    *(uint64_t*)0x7fff001fed88 = v6627;

    // 0x1406391b0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6664;

    // 0x1406391c5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6686;

    // 0x1406391dd: mov eax, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x1406391e0: and eax, 0x528053
    *(bytes<0>*)<sym> = t595;

    // 0x1406391e5: add eax, eax
    *(bytes<0>*)<sym> = t596;

    // 0x1406391e7: neg eax
    *(bytes<0>*)<sym> = t597;

    // 0x1406391e9: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t598;

    // 0x1406391ed: add esi, 0xffd28053
    *(bytes<0>*)<sym> = t599;

    // 0x1406391f3: lea eax, [r12 - 0x2d7fad]
    *(bytes<0>*)<sym> = t600;

    // 0x140639200: and eax, edx
    *(bytes<0>*)<sym> = t601;

    // 0x140639202: and esi, edx
    *(bytes<0>*)<sym> = t602;

    // 0x140639208: and r14d, 0xffb3ccc9
    *(bytes<0>*)<sym> = t603;

    // 0x14063920f: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t604;
    *(uint8_t*)0x7fff001fee26 = t605;
    *(uint8_t*)0x7fff001fee25 = t606;
    *(uint8_t*)0x7fff001fee24 = t607;
    *(uint8_t*)0x7fff001fee23 = t608;
    *(uint8_t*)0x7fff001fee22 = t609;
    *(uint8_t*)0x7fff001fee21 = t610;
    *(uint64_t*)0x7fff001fee20 = v6791;

    // 0x140639215: cmp eax, 0xd28053
    *(bytes<0>*)<sym> = t611;

    // 0x140639220: cmp esi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x140639230: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t613;
    *(uint8_t*)0x7fff001fedc6 = t614;
    *(uint8_t*)0x7fff001fedc5 = t615;
    *(uint8_t*)0x7fff001fedc4 = t616;
    *(uint8_t*)0x7fff001fedc3 = t617;
    *(uint8_t*)0x7fff001fedc2 = t618;
    *(uint8_t*)0x7fff001fedc1 = t619;
    *(uint64_t*)0x7fff001fedc0 = v6845;

    // 0x14063923b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t620;
    *(uint8_t*)0x7fff001fecb6 = t621;
    *(uint8_t*)0x7fff001fecb5 = t622;
    *(uint8_t*)0x7fff001fecb4 = t623;
    *(uint8_t*)0x7fff001fecb3 = t624;
    *(uint8_t*)0x7fff001fecb2 = t625;
    *(uint8_t*)0x7fff001fecb1 = t626;
    *(uint64_t*)0x7fff001fecb0 = v6858;

    // 0x140639249: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6871;

    // 0x140639254: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t627;
    *(uint8_t*)0x7fff001fecae = t628;
    *(uint8_t*)0x7fff001fecad = t629;
    *(uint8_t*)0x7fff001fecac = t630;
    *(uint8_t*)0x7fff001fecab = t631;
    *(uint8_t*)0x7fff001fecaa = t632;
    *(uint8_t*)0x7fff001feca9 = t633;
    *(uint64_t*)0x7fff001feca8 = v6884;

    // 0x140639262: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t634;
    *(uint8_t*)0x7fff001fedf6 = t635;
    *(uint8_t*)0x7fff001fedf5 = t636;
    *(uint8_t*)0x7fff001fedf4 = t637;
    *(uint8_t*)0x7fff001fedf3 = t638;
    *(uint8_t*)0x7fff001fedf2 = t639;
    *(uint8_t*)0x7fff001fedf1 = t640;
    *(uint64_t*)0x7fff001fedf0 = v6897;

    // 0x14063926d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t641;
    *(uint8_t*)0x7fff001fedee = t642;
    *(uint8_t*)0x7fff001feded = t643;
    *(uint8_t*)0x7fff001fedec = t644;
    *(uint8_t*)0x7fff001fedeb = t645;
    *(uint8_t*)0x7fff001fedea = t646;
    *(uint8_t*)0x7fff001fede9 = t647;
    *(uint64_t*)0x7fff001fede8 = v6910;

    // 0x140639289: mov qword ptr [rax + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v6927;

    // 0x140639294: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t648;

    // 0x140639298: add eax, 0xffd9e664
    *(bytes<0>*)<sym> = t649;

    // 0x14063929f: sub eax, r14d
    *(bytes<0>*)<sym> = t650;

    // 0x1406392a2: sub eax, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x1406392af: add r8d, edx
    *(bytes<0>*)<sym> = t652;

    // 0x1406392b7: and ebx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x1406392b9: and r12d, eax
    *(bytes<0>*)<sym> = t654;

    // 0x1406392c9: and r15d, 0x2b79
    *(bytes<0>*)<sym> = t655;

    // 0x1406392d7: sub r8d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1406392da: and r8d, r14d
    *(bytes<0>*)<sym> = t657;

    // 0x1406392e5: cmp r8d, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x1406392f1: and ecx, edx
    *(bytes<0>*)<sym> = t659;

    // 0x1406392f6: cmp ebx, 0xd9e664
    *(bytes<0>*)<sym> = t660;

    // 0x140639300: or r14d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x140639303: add eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t662;

    // 0x140639306: add eax, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x140639309: neg eax
    *(bytes<0>*)<sym> = t664;

    // 0x140639310: and eax, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x140639314: cmp eax, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x14063931a: and edx, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x14063931f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x140639337: or eax, edx
    *(bytes<0>*)<sym> = t669;

    // 0x140639339: add eax, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x14063933c: add r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t671;

    // 0x140639343: sub r14d, eax
    *(bytes<0>*)<sym> = t672;

    // 0x140639353: add r14d, 0x15bc
    *(bytes<0>*)<sym> = t673;

    // 0x140639407: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t674;
    *(uint8_t*)0x7fff001fed3e = t675;
    *(uint8_t*)0x7fff001fed3d = t676;
    *(uint8_t*)0x7fff001fed3c = t677;
    *(uint8_t*)0x7fff001fed3b = t678;
    *(uint8_t*)0x7fff001fed3a = t679;
    *(uint8_t*)0x7fff001fed39 = t680;
    *(uint64_t*)0x7fff001fed38 = v7480;

    // 0x140639412: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v7480;

    // 0x140639415: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v7460;

    // 0x140639462: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7578;

    // 0x1406394ca: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7678;

    // 0x1406394d5: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t688;
    *(uint8_t*)0x7fff001fedee = t689;
    *(uint8_t*)0x7fff001feded = t690;
    *(uint8_t*)0x7fff001fedec = t691;
    *(uint8_t*)0x7fff001fedeb = t692;
    *(uint8_t*)0x7fff001fedea = t693;
    *(uint8_t*)0x7fff001fede9 = t694;
    *(uint64_t*)0x7fff001fede8 = v7695;

    // 0x1406394e0: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t695;
    *(uint8_t*)0x7fff001fede6 = t696;
    *(uint8_t*)0x7fff001fede5 = t697;
    *(uint8_t*)0x7fff001fede4 = t698;
    *(uint8_t*)0x7fff001fede3 = t699;
    *(uint8_t*)0x7fff001fede2 = t700;
    *(uint8_t*)0x7fff001fede1 = t701;
    *(uint64_t*)0x7fff001fede0 = v7721;

    // 0x140639509: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t702;
    *(uint8_t*)0x7fff001fee2e = t703;
    *(uint8_t*)0x7fff001fee2d = t704;
    *(uint8_t*)0x7fff001fee2c = t705;
    *(uint8_t*)0x7fff001fee2b = t706;
    *(uint8_t*)0x7fff001fee2a = t707;
    *(uint8_t*)0x7fff001fee29 = t708;
    *(uint64_t*)0x7fff001fee28 = v7765;

    // 0x140639513: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7782;

    // 0x140639521: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7803;

    // 0x140639539: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7829;

    // 0x14063955f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7860;

    // 0x14063957a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7893;

    // 0x140639595: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7926;

    // 0x14063959f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7943;

    // 0x1406395db: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t709;
    *(uint8_t*)0x7fff001fecc6 = t710;
    *(uint8_t*)0x7fff001fecc5 = t711;
    *(uint8_t*)0x7fff001fecc4 = t712;
    *(uint8_t*)0x7fff001fecc3 = t713;
    *(uint8_t*)0x7fff001fecc2 = t714;
    *(uint8_t*)0x7fff001fecc1 = t715;
    *(uint64_t*)0x7fff001fecc0 = v8009;

    // 0x1406395f7: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t716;
    *(uint8_t*)0x7fff001fed7e = t717;
    *(uint8_t*)0x7fff001fed7d = t718;
    *(uint8_t*)0x7fff001fed7c = t719;
    *(uint8_t*)0x7fff001fed7b = t720;
    *(uint8_t*)0x7fff001fed7a = t721;
    *(uint8_t*)0x7fff001fed79 = t722;
    *(uint64_t*)0x7fff001fed78 = v8036;

    // 0x14063962d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t723;
    *(uint8_t*)0x7fff001fee1e = t724;
    *(uint8_t*)0x7fff001fee1d = t725;
    *(uint8_t*)0x7fff001fee1c = t726;
    *(uint8_t*)0x7fff001fee1b = t727;
    *(uint8_t*)0x7fff001fee1a = t728;
    *(uint8_t*)0x7fff001fee19 = t729;
    *(uint64_t*)0x7fff001fee18 = v8099;

    // 0x140639677: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8158;

    // 0x14063968c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8195;

    // 0x1406396a1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8216;

    // 0x1406396cf: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t730;
    *(uint8_t*)0x7fff001fed8e = t731;
    *(uint8_t*)0x7fff001fed8d = t732;
    *(uint8_t*)0x7fff001fed8c = t733;
    *(uint8_t*)0x7fff001fed8b = t734;
    *(uint8_t*)0x7fff001fed8a = t735;
    *(uint8_t*)0x7fff001fed89 = t736;
    *(uint64_t*)0x7fff001fed88 = v8259;

    // 0x140639728: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8330;

    // 0x14063974f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8367;

    // 0x140639775: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8410;

    // 0x140639797: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8445;

    // 0x1406397d1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8508;

    // 0x1406397ef: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8543;

    // 0x140639809: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8120;

    // 0x140639817: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8597;

    // 0x140639833: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8632;

    // 0x140639846: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8659;

    // 0x140639858: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8694;

    // 0x140639866: or qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8630;

    // 0x140639871: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8737;

    // 0x14063987c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8752;

    // 0x1406398b5: mov qword ptr [rax + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t737;
    *(uint8_t*)0x7fff001fef2e = t738;
    *(uint8_t*)0x7fff001fef2d = t739;
    *(uint8_t*)0x7fff001fef2c = t740;
    *(uint8_t*)0x7fff001fef2b = t741;
    *(uint8_t*)0x7fff001fef2a = t742;
    *(uint8_t*)0x7fff001fef29 = t743;
    *(uint64_t*)0x7fff001fef28 = v8798;

    // 0x1406399a1: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9026;

    // 0x1406399bf: mov qword ptr [rsi + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t744;
    *(uint8_t*)0x7fff001fef3e = t745;
    *(uint8_t*)0x7fff001fef3d = t746;
    *(uint8_t*)0x7fff001fef3c = t747;
    *(uint8_t*)0x7fff001fef3b = t748;
    *(uint8_t*)0x7fff001fef3a = t749;
    *(uint8_t*)0x7fff001fef39 = t750;
    *(uint64_t*)0x7fff001fef38 = v9068;

    // 0x1406399e6: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t751;
    *(uint8_t*)0x7fff001fef46 = t752;
    *(uint8_t*)0x7fff001fef45 = t753;
    *(uint8_t*)0x7fff001fef44 = t754;
    *(uint8_t*)0x7fff001fef43 = t755;
    *(uint8_t*)0x7fff001fef42 = t756;
    *(uint8_t*)0x7fff001fef41 = t757;
    *(uint64_t*)0x7fff001fef40 = v9115;

    // 0x140639a14: mov qword ptr [rsi + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9179;

    // 0x140639a21: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t758;
    *(uint8_t*)0x7fff001fef66 = t759;
    *(uint8_t*)0x7fff001fef65 = t760;
    *(uint8_t*)0x7fff001fef64 = t761;
    *(uint8_t*)0x7fff001fef63 = t762;
    *(uint8_t*)0x7fff001fef62 = t763;
    *(uint8_t*)0x7fff001fef61 = t764;
    *(uint64_t*)0x7fff001fef60 = v9206;

    // 0x140639a2f: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9225;

    // 0x140639a5f: mov qword ptr [rsi + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t765;
    *(uint8_t*)0x7fff001fef96 = t766;
    *(uint8_t*)0x7fff001fef95 = t767;
    *(uint8_t*)0x7fff001fef94 = t768;
    *(uint8_t*)0x7fff001fef93 = t769;
    *(uint8_t*)0x7fff001fef92 = t770;
    *(uint8_t*)0x7fff001fef91 = t771;
    *(uint64_t*)0x7fff001fef90 = v9271;

    // 0x140639a8d: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t772;
    *(uint8_t*)0x7fff001fefb6 = t773;
    *(uint8_t*)0x7fff001fefb5 = t774;
    *(uint8_t*)0x7fff001fefb4 = t775;
    *(uint8_t*)0x7fff001fefb3 = t776;
    *(uint8_t*)0x7fff001fefb2 = t777;
    *(uint8_t*)0x7fff001fefb1 = t778;
    *(uint64_t*)0x7fff001fefb0 = v9326;

    // 0x140639ad5: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t779;
    *(uint8_t*)0x7fff001fefde = t780;
    *(uint8_t*)0x7fff001fefdd = t781;
    *(uint8_t*)0x7fff001fefdc = t782;
    *(uint8_t*)0x7fff001fefdb = t783;
    *(uint8_t*)0x7fff001fefda = t784;
    *(uint8_t*)0x7fff001fefd9 = t785;
    *(uint64_t*)0x7fff001fefd8 = v9401;

    // 0x140639af0: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t786;
    *(uint8_t*)0x7fff001fefe6 = t787;
    *(uint8_t*)0x7fff001fefe5 = t788;
    *(uint8_t*)0x7fff001fefe4 = t789;
    *(uint8_t*)0x7fff001fefe3 = t790;
    *(uint8_t*)0x7fff001fefe2 = t791;
    *(uint8_t*)0x7fff001fefe1 = t792;
    *(uint64_t*)0x7fff001fefe0 = v9430;

    // 0x1403f583e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1403f5843;

    // 0x1403f584b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1403f584f;

    // 0x1400ccabd: push rsi
    *(uint8_t*)0x7fff001feff7 = t793;
    *(uint8_t*)0x7fff001feff6 = t794;
    *(uint8_t*)0x7fff001feff5 = t795;
    *(uint8_t*)0x7fff001feff4 = t796;
    *(uint8_t*)0x7fff001feff3 = t797;
    *(uint8_t*)0x7fff001feff2 = t798;
    *(uint8_t*)0x7fff001feff1 = t799;
    *(uint64_t*)0x7fff001feff0 = v9579;

    // 0x1400ccabe: push rdi
    *(uint8_t*)0x7fff001fefef = t800;
    *(uint8_t*)0x7fff001fefee = t801;
    *(uint8_t*)0x7fff001fefed = t802;
    *(uint8_t*)0x7fff001fefec = t803;
    *(uint8_t*)0x7fff001fefeb = t804;
    *(uint8_t*)0x7fff001fefea = t805;
    *(uint8_t*)0x7fff001fefe9 = t806;
    *(uint64_t*)0x7fff001fefe8 = v9611;

    // 0x1400ccb74: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xcb;
    *(uint64_t*)0x7fff001fefb8 = 0x1400ccb77;

    // 0x1da4012f6d27cbcb: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t807;
    *(uint8_t*)0x7fb6b6f2cc479256 = t807;

    // 0x1da4012f6d27cbcd: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t808;
    *(uint8_t*)0x7fb6b6f2cc479256 = t808;

    // 0x1da4012f6d27cbcf: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t809;
    *(uint8_t*)0x7fb6b6f2cc479256 = t809;

    // 0x1da4012f6d27cbd1: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t810;
    *(uint8_t*)0x7fb6b6f2cc479256 = t810;

    // 0x1da4012f6d27cbd3: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t811;
    *(uint8_t*)0x7fb6b6f2cc479256 = t811;

    // 0x1da4012f6d27cbd5: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t812;
    *(uint8_t*)0x7fb6b6f2cc479256 = t812;

    // 0x1da4012f6d27cbd7: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t813;
    *(uint8_t*)0x7fb6b6f2cc479256 = t813;

    // 0x1da4012f6d27cbd9: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t814;
    *(uint8_t*)0x7fb6b6f2cc479256 = t814;

    // 0x1da4012f6d27cbdb: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t815;
    *(uint8_t*)0x7fb6b6f2cc479256 = t815;

    // 0x1da4012f6d27cbdd: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t816;
    *(uint8_t*)0x7fb6b6f2cc479256 = t816;

    // 0x1da4012f6d27cbdf: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t817;
    *(uint8_t*)0x7fb6b6f2cc479256 = t817;

    // 0x1da4012f6d27cbe1: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t818;
    *(uint8_t*)0x7fb6b6f2cc479256 = t818;

    // 0x1da4012f6d27cbe3: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t819;
    *(uint8_t*)0x7fb6b6f2cc479256 = t819;

    // 0x1da4012f6d27cbe5: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t820;
    *(uint8_t*)0x7fb6b6f2cc479256 = t820;

    // 0x1da4012f6d27cbe7: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t821;
    *(uint8_t*)0x7fb6b6f2cc479256 = t821;

    // 0x1da4012f6d27cbe9: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t822;
    *(uint8_t*)0x7fb6b6f2cc479256 = t822;

    // 0x1da4012f6d27cbeb: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t823;
    *(uint8_t*)0x7fb6b6f2cc479256 = t823;

    // 0x1da4012f6d27cbed: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t824;
    *(uint8_t*)0x7fb6b6f2cc479256 = t824;

    // 0x1da4012f6d27cbef: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t825;
    *(uint8_t*)0x7fb6b6f2cc479256 = t825;

    // 0x1da4012f6d27cbf1: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t826;
    *(uint8_t*)0x7fb6b6f2cc479256 = t826;

    // 0x1da4012f6d27cbf3: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t827;
    *(uint8_t*)0x7fb6b6f2cc479256 = t827;

    // 0x1da4012f6d27cbf5: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t828;
    *(uint8_t*)0x7fb6b6f2cc479256 = t828;

    // 0x1da4012f6d27cbf7: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t829;
    *(uint8_t*)0x7fb6b6f2cc479256 = t829;

    // 0x1da4012f6d27cbf9: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t830;
    *(uint8_t*)0x7fb6b6f2cc479256 = t830;

    // 0x1da4012f6d27cbfb: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t831;
    *(uint8_t*)0x7fb6b6f2cc479256 = t831;

    // 0x1da4012f6d27cbfd: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t832;
    *(uint8_t*)0x7fb6b6f2cc479256 = t832;

    // 0x1da4012f6d27cbff: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t833;
    *(uint8_t*)0x7fb6b6f2cc479256 = t833;

    // 0x1da4012f6d27cc01: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t834;
    *(uint8_t*)0x7fb6b6f2cc479256 = t834;

    // 0x1da4012f6d27cc03: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t835;
    *(uint8_t*)0x7fb6b6f2cc479256 = t835;

    // 0x1da4012f6d27cc05: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t836;
    *(uint8_t*)0x7fb6b6f2cc479256 = t836;

    // 0x1da4012f6d27cc07: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t837;
    *(uint8_t*)0x7fb6b6f2cc479256 = t837;

    // 0x1da4012f6d27cc09: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t838;
    *(uint8_t*)0x7fb6b6f2cc479256 = t838;

    // 0x1da4012f6d27cc0b: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t839;
    *(uint8_t*)0x7fb6b6f2cc479256 = t839;

    // 0x1da4012f6d27cc0d: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t840;
    *(uint8_t*)0x7fb6b6f2cc479256 = t840;

    // 0x1da4012f6d27cc0f: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t841;
    *(uint8_t*)0x7fb6b6f2cc479256 = t841;

    // 0x1da4012f6d27cc11: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t842;
    *(uint8_t*)0x7fb6b6f2cc479256 = t842;

    // 0x1da4012f6d27cc13: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t843;
    *(uint8_t*)0x7fb6b6f2cc479256 = t843;

    // 0x1da4012f6d27cc15: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t844;
    *(uint8_t*)0x7fb6b6f2cc479256 = t844;

    // 0x1da4012f6d27cc17: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t845;
    *(uint8_t*)0x7fb6b6f2cc479256 = t845;

    // 0x1da4012f6d27cc19: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t846;
    *(uint8_t*)0x7fb6b6f2cc479256 = t846;

    // 0x1da4012f6d27cc1b: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t847;
    *(uint8_t*)0x7fb6b6f2cc479256 = t847;

    // 0x1da4012f6d27cc1d: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t848;
    *(uint8_t*)0x7fb6b6f2cc479256 = t848;

    // 0x1da4012f6d27cc1f: add byte ptr [rax], al
    *(uint8_t*)0x7fb6b6f2cc479256 = t849;
    *(uint8_t*)0x7fb6b6f2cc479256 = t849;
```
