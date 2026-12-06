# Devirtualized pseudocode — chain driver_1403a17bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a17bc` |
| seed | `0xca479f4462e115fd` |
| insns_emulated | `3269` |
| expected_insns | `923` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cc6b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 870 |
| raw mem_writes | 5671 |
| stmts after lifting | 2057 |
| constant-only writes before fold | 1104 |
| constant-only writes after fold  | 1104 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cc6d
```

## CSE common sub-expressions

```
    t1 = (v4343 * v4330)
    t2 = (v4351 ^ v4349)
    t3 = (v4353 * v4349)
    t4 = (v4364 >> 0x3c)
    t5 = (v4373 >> 0x20)
    t6 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
    t7 = (v4382 ^ v4360)
    t8 = (v4389 * v4349)
    t9 = (v4402 ^ v4400)
   t10 = (v4404 * v4400)
   t11 = (v4415 >> 0x3c)
   t12 = (v4424 >> 0x20)
   t13 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t14 = (v4433 ^ v4411)
   t15 = (v4440 * v4400)
   t16 = (v4396 ^ v4447)
   t17 = (v4460 ^ v4458)
   t18 = (v4462 * v4458)
   t19 = (v4473 >> 0x3c)
   t20 = (v4482 >> 0x20)
   t21 = (v4484 >> (zext<64>(extract<7:0>(v4475)) & 0x3f))
   t22 = (v4498 ^ v4451)
   t23 = (v4491 ^ v4469)
   t24 = (v4520 * v4458)
   t25 = (v4527 ^ v4447)
   t26 = (v4540 ^ v4538)
   t27 = (v4542 * v4538)
   t28 = (v4553 >> 0x3c)
   t29 = (v4562 >> 0x20)
   t30 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t31 = (v4578 ^ v4531)
   t32 = (v4571 ^ v4549)
   t33 = (v4600 * v4538)
   t34 = (v4607 ^ v4447)
   t35 = (v4618 ^ v4611)
   t36 = (v4644 | v4507)
   t37 = (v4646 | v4620)
   t38 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4664)
   t40 = (v4687 ^ v4685)
   t41 = (v4689 * v4685)
   t42 = (v4700 >> 0x3c)
   t43 = (v4709 >> 0x20)
   t44 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
   t45 = (v4727 ^ v4725)
   t46 = (v4729 * v4725)
   t47 = (v4740 >> 0x3c)
   t48 = (v4749 >> 0x20)
   t49 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t50 = (v4718 ^ v4696)
   t51 = (v4765 * v4685)
   t52 = (v4758 ^ v4736)
   t53 = (v4776 * v4725)
   t54 = (v4783 ^ v4772)
   t55 = (v4794 ^ v4787)
   t56 = (v4805 ^ v4803)
   t57 = (v4807 * v4803)
   t58 = (v4818 >> 0x3c)
   t59 = (v4827 >> 0x20)
   t60 = (v4829 >> (zext<64>(extract<7:0>(v4820)) & 0x3f))
   t61 = (v4836 ^ v4814)
   t62 = (v4843 * v4803)
   t63 = (v4850 ^ v4772)
   t64 = (v4861 ^ v4854)
   t65 = (v4863 | v4796)
   t66 = concat(extract<63:8>(v4796), ((v4890 == 1) ? 0x1 : 0x0))
   t67 = (v4896 ^ v4894)
   t68 = (v4898 * v4894)
   t69 = (v4909 >> 0x3c)
   t70 = (v4918 >> 0x20)
   t71 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
   t72 = concat(extract<63:8>(v4796), (((v4890 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v4927 ^ v4905)
   t74 = (v4941 * v4894)
   t75 = (v4948 ^ v4772)
   t76 = concat(0x0, ((v4967 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4974)
   t78 = zext<?>(v4977)
   t79 = (v5321 * v5317)
   t80 = (v4683 + v5323)
   t81 = (v5382 * v5319)
   t82 = (v5384 - v5378)
   t83 = (v5388 * v4665)
   t84 = (v5396 + v5378)
   t85 = (v4620 | v4580)
   t86 = (v5323 - v5400)
   t87 = (v5415 + v2057)
   t88 = (v5492 | v5446)
   t89 = (v5408 | v4500)
   t90 = concat(0xc5f0902f72efa0, ((v5539 == 0) ? 0x1 : 0x0))
   t91 = concat(0xc5f0902f72efa0, (((v5539 == 0) ? 0x1 : 0x0) & 0x76))
   t92 = zext<?>(v5558)
   t93 = (v5559 | v5506)
   t94 = (v5568 * v5561)
   t95 = (v5574 + v5570)
   t96 = (v5586 * v5561)
   t97 = (v5592 + v5588)
   t98 = (v5602 * v5561)
   t99 = (v5608 + v5604)
  t100 = (v5584 * v2050)
  t101 = (v5594 * 0x600000000400)
  t102 = (v5610 * v2403)
  t103 = (v4345 ^ v5762)
  t104 = (v5764 * v5762)
  t105 = (v5775 >> 0x3c)
  t106 = (v5784 >> 0x20)
  t107 = (v5786 >> (zext<64>(extract<7:0>(v5777)) & 0x3f))
  t108 = (v5793 ^ v5771)
  t109 = (v5820 * v5762)
  t110 = (v5827 ^ v4447)
  t111 = (v5864 - v5856)
  t112 = (v5874 + v5866)
  t113 = (v4683 ^ v5884)
  t114 = (v5886 * v5884)
  t115 = (v5897 >> 0x3c)
  t116 = (v5906 >> 0x20)
  t117 = (v5908 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
  t118 = (v5876 * v4665)
  t119 = (v5922 + v5856)
  t120 = (v5915 ^ v5893)
  t121 = (v5934 * v5884)
  t122 = (v5941 ^ v4772)
  t123 = (v5952 - v5926)
  t124 = (v5945 - v5926)
  t125 = (v5968 - v5964)
  t126 = (v5984 + v5976)
  t127 = (v5986 * v4978)
  t128 = (v5964 + v6054)
  t129 = (v6058 + v5926)
  t130 = (v6047 - v5926)
  t131 = (v6068 - v5964)
  t132 = (v6076 - v6054)
  t133 = (v6092 - v6060)
  t134 = (v6116 + v6108)
  t135 = (v6060 + v6128)
  t136 = (v6157 + v6149)
  t137 = (v6190 * v6192)
  t138 = (v6200 * v6192)
  t139 = (v6194 + v5400)
  t140 = (v6207 - v5400)
  t141 = (v6211 + v6231)
  t142 = (v6219 - v6231)
  t143 = (v6243 * v6253)
  t144 = (v6260 + v6235)
  t145 = (v6292 | v5499)
  t146 = (v6299 | v6306)
  t147 = (v6317 * v6315)
  t148 = (v6323 + v6319)
  t149 = (v6325 * v2838)
  t150 = (v5369 | v6306)
  t151 = (v6422 * v6253)
  t152 = (v6430 + v6414)
  t153 = zext<?>(v6459)
  t154 = zext<?>(v6462)
  t155 = zext<?>(v6470)
  t156 = zext<?>(v6473)
  t157 = zext<?>(v6481)
  t158 = zext<?>(v6490)
  t159 = zext<?>(v6493)
  t160 = zext<?>(v6501)
  t161 = zext<?>(v6510)
  t162 = zext<?>(v6513)
  t163 = zext<?>(v6522)
  t164 = (v6530 >> 0x1a)
  t165 = zext<?>(v6539)
  t166 = zext<?>(v6542)
  t167 = (v6550 >> 0x19)
  t168 = zext<?>(v6559)
  t169 = concat(0x0, (((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6592)
  t171 = zext<?>(v6622)
  t172 = zext<?>(v6631)
  t173 = (v6632 << 0x1a)
  t174 = (v6523 | v6642)
  t175 = zext<?>(v6656)
  t176 = zext<?>(v6664)
  t177 = (v6672 >> 0x34)
  t178 = (v6681 >> 0x33)
  t179 = zext<?>(v6690)
  t180 = concat(0x0, (((~(v6707) & ~(v6711)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6722)
  t182 = concat(0x0, ((v6729 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6733)
  t184 = zext<?>(v6741)
  t185 = zext<?>(v6749)
  t186 = concat(extract<63:16>(v6674), (extract<15:0>(v6674) + zext<?>(v6760)))
  t187 = zext<?>(v6865)
  t188 = (v6874 & v6649)
  t189 = zext<?>(v6883)
  t190 = (v6884 << 0x34)
  t191 = (v6876 | v6892)
  t192 = (v6906 & v6455)
  t193 = (v6908 + v6908)
  t194 = (v6923 + v6455)
  t195 = (v6925 - v6915)
  t196 = (v6943 - v6899)
  t197 = (v6971 & v6969)
  t198 = (v6933 & v6969)
  t199 = (v6987 >> 0x28)
  t200 = (v6455 >> 0x27)
  t201 = zext<?>(v7003)
  t202 = zext<?>(v7019)
  t203 = (v6935 & v6969)
  t204 = zext<?>(v7043)
  t205 = zext<?>(v7052)
  t206 = (v7053 << 0x28)
  t207 = (v7028 - v6961)
  t208 = (v7068 + v7061)
  t209 = (v7084 * v6601)
  t210 = (v7086 - v6961)
  t211 = (v6961 + v7092)
  t212 = (v7096 - v7092)
  t213 = (v6945 - v7120)
  t214 = (v7112 * v7136)
  t215 = (v7104 + v7138)
  t216 = (v7128 - v7138)
  t217 = (v7150 * v5499)
  t218 = (v7158 + v7142)
  t219 = (v5831 - v7181)
  t220 = (v7191 + v7183)
  t221 = (v7193 * v7136)
  t222 = (v7201 + v7181)
  t223 = (v7213 - v7205)
  t224 = (v7205 + v6128)
  t225 = (v7231 + v7223)
  t226 = (v7302 * v7136)
  t227 = (v7292 - v7310)
  t228 = (v7322 + v7314)
  t229 = (v7314 - v7332)
  t230 = (v7344 + v7336)
  t231 = (v7346 * v4978)
  t232 = (v7336 - v7354)
  t233 = (v7366 + v7358)
  t234 = (v7388 + v7380)
  t235 = (v7410 + v7310)
  t236 = (v7418 + v7332)
  t237 = (v7426 + v7354)
  t238 = (v7458 + v7450)
  t239 = (v7460 + v6768)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v4330)
  t325 = extract<55:48>(v4330)
  t326 = extract<47:40>(v4330)
  t327 = extract<39:32>(v4330)
  t328 = extract<31:24>(v4330)
  t329 = extract<23:16>(v4330)
  t330 = extract<15:8>(v4330)
  t331 = extract<63:56>(v4500)
  t332 = extract<55:48>(v4500)
  t333 = extract<47:40>(v4500)
  t334 = extract<39:32>(v4500)
  t335 = extract<31:24>(v4500)
  t336 = extract<23:16>(v4500)
  t337 = extract<15:8>(v4500)
  t338 = extract<63:56>(v4580)
  t339 = extract<55:48>(v4580)
  t340 = extract<47:40>(v4580)
  t341 = extract<39:32>(v4580)
  t342 = extract<31:24>(v4580)
  t343 = extract<23:16>(v4580)
  t344 = extract<15:8>(v4580)
  t345 = (extract<31:0>(v4662) & 0x1)
  t346 = extract<63:56>(v4665)
  t347 = extract<55:48>(v4665)
  t348 = extract<47:40>(v4665)
  t349 = extract<39:32>(v4665)
  t350 = extract<31:24>(v4664)
  t351 = extract<23:16>(v4664)
  t352 = extract<15:8>(v4664)
  t353 = (v4952 - v4959)
  t354 = (((v4890 == 1) ? 0x1 : 0x0) & 0x1)
  t355 = zext<?>(v4973)
  t356 = (extract<31:0>(v4971) & v4974)
  t357 = extract<63:56>(v4978)
  t358 = extract<55:48>(v4978)
  t359 = extract<47:40>(v4978)
  t360 = extract<39:32>(v4978)
  t361 = extract<31:24>(v4977)
  t362 = extract<23:16>(v4977)
  t363 = extract<15:8>(v4977)
  t364 = extract<63:56>(v5425)
  t365 = extract<55:48>(v5425)
  t366 = extract<47:40>(v5425)
  t367 = extract<39:32>(v5425)
  t368 = extract<31:24>(v5425)
  t369 = extract<23:16>(v5425)
  t370 = extract<15:8>(v5425)
  t371 = extract<63:56>(v5446)
  t372 = extract<55:48>(v5446)
  t373 = extract<47:40>(v5446)
  t374 = extract<39:32>(v5446)
  t375 = extract<63:56>(v5499)
  t376 = extract<55:48>(v5499)
  t377 = extract<47:40>(v5499)
  t378 = extract<39:32>(v5499)
  t379 = extract<31:24>(v5499)
  t380 = extract<23:16>(v5499)
  t381 = extract<15:8>(v5499)
  t382 = (((v5539 == 0) ? 0x1 : 0x0) & 0x76)
  t383 = zext<?>(v5557)
  t384 = extract<63:56>(v5687)
  t385 = extract<55:48>(v5687)
  t386 = extract<47:40>(v5687)
  t387 = extract<39:32>(v5687)
  t388 = extract<31:24>(v5687)
  t389 = extract<23:16>(v5687)
  t390 = extract<15:8>(v5687)
  t391 = extract<63:56>(v5702)
  t392 = extract<55:48>(v5702)
  t393 = extract<47:40>(v5702)
  t394 = extract<39:32>(v5702)
  t395 = extract<31:24>(v5702)
  t396 = extract<23:16>(v5702)
  t397 = extract<15:8>(v5702)
  t398 = extract<63:56>(v5717)
  t399 = extract<55:48>(v5717)
  t400 = extract<47:40>(v5717)
  t401 = extract<39:32>(v5717)
  t402 = extract<31:24>(v5717)
  t403 = extract<23:16>(v5717)
  t404 = extract<15:8>(v5717)
  t405 = extract<63:56>(v6171)
  t406 = extract<55:48>(v6171)
  t407 = extract<47:40>(v6171)
  t408 = extract<39:32>(v6171)
  t409 = extract<31:24>(v6171)
  t410 = extract<23:16>(v6171)
  t411 = extract<15:8>(v6171)
  t412 = extract<63:56>(v6264)
  t413 = extract<55:48>(v6264)
  t414 = extract<47:40>(v6264)
  t415 = extract<39:32>(v6264)
  t416 = extract<31:24>(v6264)
  t417 = extract<23:16>(v6264)
  t418 = extract<15:8>(v6264)
  t419 = extract<63:56>(v6434)
  t420 = extract<55:48>(v6434)
  t421 = extract<47:40>(v6434)
  t422 = extract<39:32>(v6434)
  t423 = extract<31:24>(v6434)
  t424 = extract<23:16>(v6434)
  t425 = extract<15:8>(v6434)
  t426 = extract<31:0>(v6455)
  t427 = (v6459 & 0x3ffffff)
  t428 = (v6470 & 0x133dd05)
  t429 = (v6473 + v6473)
  t430 = extract<31:0>((0x333dd05 + v6455))
  t431 = (v6490 & 0x3ffffff)
  t432 = -(v6481)
  t433 = extract<31:0>((v6455 + v6502))
  t434 = (v6510 + 0x333dd05)
  t435 = (v6513 & 0x3ffffff)
  t436 = extract<31:0>(v6532)
  t437 = (v6539 & 0x3ffffff)
  t438 = (extract<31:0>(v6552) & 0x8a0167)
  t439 = (v6522 - v6493)
  t440 = (v6493 - v6462)
  t441 = ((extract<31:0>(v6532) + 0x24500b3) + zext<?>(v6586))
  t442 = (v6592 - v6559)
  t443 = (v6622 - extract<31:0>(v6582))
  t444 = (v6631 & 0x3ffffff)
  t445 = (v6592 & 0x3ffffff)
  t446 = (extract<31:0>(v6683) & 0xd9b)
  t447 = (v6656 - v6664)
  t448 = (v6559 + extract<31:0>(v6582))
  t449 = (extract<31:0>(v6731) & extract<31:0>(v6582))
  t450 = (v6733 | extract<31:0>(v6713))
  t451 = (v6741 + v6690)
  t452 = (v6664 - v6542)
  t453 = extract<63:56>(v6768)
  t454 = extract<55:48>(v6768)
  t455 = extract<47:40>(v6768)
  t456 = extract<39:32>(v6768)
  t457 = extract<31:24>(v6768)
  t458 = extract<23:16>(v6768)
  t459 = extract<15:8>(v6768)
  t460 = extract<63:56>(v6781)
  t461 = extract<55:48>(v6781)
  t462 = extract<47:40>(v6781)
  t463 = extract<39:32>(v6781)
  t464 = extract<31:24>(v6781)
  t465 = extract<23:16>(v6781)
  t466 = extract<15:8>(v6781)
  t467 = extract<63:56>(v6794)
  t468 = extract<55:48>(v6794)
  t469 = extract<47:40>(v6794)
  t470 = extract<39:32>(v6794)
  t471 = extract<31:24>(v6794)
  t472 = extract<23:16>(v6794)
  t473 = extract<15:8>(v6794)
  t474 = extract<63:56>(v6807)
  t475 = extract<55:48>(v6807)
  t476 = extract<47:40>(v6807)
  t477 = extract<39:32>(v6807)
  t478 = extract<31:24>(v6807)
  t479 = extract<23:16>(v6807)
  t480 = extract<15:8>(v6807)
  t481 = extract<63:56>(v6333)
  t482 = extract<55:48>(v6333)
  t483 = extract<47:40>(v6333)
  t484 = extract<39:32>(v6333)
  t485 = extract<31:24>(v6333)
  t486 = extract<23:16>(v6333)
  t487 = extract<15:8>(v6333)
  t488 = extract<63:56>(v6831)
  t489 = extract<55:48>(v6831)
  t490 = extract<47:40>(v6831)
  t491 = extract<39:32>(v6831)
  t492 = extract<31:24>(v6831)
  t493 = extract<23:16>(v6831)
  t494 = extract<15:8>(v6831)
  t495 = extract<63:56>(v6844)
  t496 = extract<55:48>(v6844)
  t497 = extract<47:40>(v6844)
  t498 = extract<39:32>(v6844)
  t499 = extract<31:24>(v6844)
  t500 = extract<23:16>(v6844)
  t501 = extract<15:8>(v6844)
  t502 = (extract<31:0>(v6857) - v6749)
  t503 = (v6865 + 0x6cd)
  t504 = (extract<31:0>(v6996) & 0xf2c53d)
  t505 = (v6980 - v6973)
  t506 = (extract<31:0>(v6989) + zext<?>(v7013))
  t507 = (v6980 - v7028)
  t508 = (v7019 - (v7003 + zext<?>(v7037)))
  t509 = (v7043 + 0x79629e)
  t510 = extract<63:56>(v7162)
  t511 = extract<55:48>(v7162)
  t512 = extract<47:40>(v7162)
  t513 = extract<39:32>(v7162)
  t514 = extract<31:24>(v7162)
  t515 = extract<23:16>(v7162)
  t516 = extract<15:8>(v7162)
  t517 = extract<63:56>(v7247)
  t518 = extract<55:48>(v7247)
  t519 = extract<47:40>(v7247)
  t520 = extract<39:32>(v7247)
  t521 = extract<31:24>(v7247)
  t522 = extract<23:16>(v7247)
  t523 = extract<15:8>(v7247)
  t524 = extract<7:0>(v7534)
  t525 = (0x2 * extract<7:0>(v7534))
  t526 = (0x3 * extract<7:0>(v7534))
  t527 = (0x4 * extract<7:0>(v7534))
  t528 = (0x5 * extract<7:0>(v7534))
  t529 = (0x6 * extract<7:0>(v7534))
  t530 = (0x7 * extract<7:0>(v7534))
  t531 = (0x8 * extract<7:0>(v7534))
  t532 = (0x9 * extract<7:0>(v7534))
  t533 = (0xa * extract<7:0>(v7534))
  t534 = (0xb * extract<7:0>(v7534))
  t535 = (0xc * extract<7:0>(v7534))
  t536 = (0xd * extract<7:0>(v7534))
  t537 = (0xe * extract<7:0>(v7534))
  t538 = (0xf * extract<7:0>(v7534))
  t539 = (0x10 * extract<7:0>(v7534))
  t540 = (0x11 * extract<7:0>(v7534))
  t541 = (0x12 * extract<7:0>(v7534))
  t542 = (0x13 * extract<7:0>(v7534))
  t543 = (0x14 * extract<7:0>(v7534))
  t544 = (0x15 * extract<7:0>(v7534))
  t545 = (0x16 * extract<7:0>(v7534))
  t546 = (0x17 * extract<7:0>(v7534))
  t547 = (0x18 * extract<7:0>(v7534))
  t548 = (0x19 * extract<7:0>(v7534))
  t549 = (0x1a * extract<7:0>(v7534))
  t550 = (0x1b * extract<7:0>(v7534))
  t551 = (0x1c * extract<7:0>(v7534))
  t552 = (0x1d * extract<7:0>(v7534))
  t553 = (0x1e * extract<7:0>(v7534))
  t554 = (0x1f * extract<7:0>(v7534))
  t555 = (0x20 * extract<7:0>(v7534))
  t556 = (0x21 * extract<7:0>(v7534))
  t557 = (0x22 * extract<7:0>(v7534))
  t558 = (0x23 * extract<7:0>(v7534))
  t559 = (0x24 * extract<7:0>(v7534))
  t560 = (0x25 * extract<7:0>(v7534))
  t561 = (0x26 * extract<7:0>(v7534))
  t562 = (0x27 * extract<7:0>(v7534))
  t563 = (0x28 * extract<7:0>(v7534))
  t564 = (0x29 * extract<7:0>(v7534))
  t565 = (0x2a * extract<7:0>(v7534))
  t566 = (0x2b * extract<7:0>(v7534))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bf854: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cb3c76: mov rbp, rsp
    rbp = v2770;

    // 0x141cb3c80: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141cb3cbc: mov rdx, rsi
    rdx = v2834;

    // 0x141cb3cbf: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141cb3ceb: imul rsi, rdx
    rsi = v2870;

    // 0x141cb3cef: mov r11, rdx
    r11 = v2836;

    // 0x141cb3d2c: imul rax, rdx
    rax = v2952;

    // 0x141cb3d42: mov r10, rdx
    r10 = v2981;

    // 0x141cb3d49: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141cb3d78: add rsi, rcx
    rsi = v3046;

    // 0x141cb3dbd: mov rbx, r13
    rbx = v2996;

    // 0x141cb3dca: imul rcx, r11
    rcx = v3123;

    // 0x141cb3de0: mov r12, r11
    r12 = v3182;

    // 0x141cb3df2: add r12, rax
    r12 = v3206;

    // 0x141cb3dfc: mov r9, rcx
    r9 = v3229;

    // 0x141cb3e03: add r9, r12
    r9 = v3221;

    // 0x141cb3e44: mov r14, r9
    r14 = v3242;

    // 0x141cb3e87: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2996;

    // 0x141cb3eb2: mov rbx, rdi
    rbx = v3259;

    // 0x141cb3f2c: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x141cb3f66: btr r14, 0x3f
    r14 = v3726;

    // 0x141cb3f75: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x141cb3f7c: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x141cb3f8a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3086;

    // 0x141cb3f95: mov rax, r14
    rax = v3850;

    // 0x141cb3f9b: mov rdx, rcx
    rdx = v3893;

    // 0x141cb3fb8: mov r12, qword ptr [rbp - 0x20]
    r12 = v2912;

    // 0x141cb3fbc: imul rcx, r12
    rcx = v3915;

    // 0x141cb3fd4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2996;

    // 0x141cb3fd8: mov rdx, rdi
    rdx = v3960;

    // 0x141cb3fdb: xor rdx, rax
    rdx = v3958;

    // 0x141cb3fe2: mov rcx, rdx
    rcx = v3971;

    // 0x141cb3fe9: mov rsi, rdx
    rsi = v3971;

    // 0x141cb3ff6: mov r9, rsi
    r9 = v4000;

    // 0x141cb4003: mov rsi, rdi
    rsi = v3960;

    // 0x141cb4006: mov rbx, rdi
    rbx = v3960;

    // 0x141cb4009: xor rsi, rdx
    rsi = v4009;

    // 0x141cb4010: mov rcx, rsi
    rcx = v4022;

    // 0x141cb4017: mov rdi, rsi
    rdi = v4022;

    // 0x141cb4053: mov rdx, rbx
    rdx = v4013;

    // 0x141cb4056: xor rdx, rax
    rdx = v4113;

    // 0x141cb405d: mov rcx, rdx
    rcx = v4124;

    // 0x141cb4064: mov rsi, rdx
    rsi = v4124;

    // 0x141cb40a0: mov rdx, rbx
    rdx = v4013;

    // 0x141cb40a3: xor rdx, rax
    rdx = v4222;

    // 0x141cb40aa: mov rcx, rdx
    rcx = v4233;

    // 0x141cb40b1: mov rsi, rdx
    rsi = v4233;

    // 0x141cb40e7: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x141cb40f9: imul r14, rax
    r14 = t1;

    // 0x141cb4107: mov rsi, r14
    rsi = v4345;

    // 0x141cb410a: xor rsi, rdx
    rsi = t2;

    // 0x141cb410d: imul rsi, rdx
    rsi = t3;

    // 0x141cb4111: mov rcx, rsi
    rcx = v4360;

    // 0x141cb4114: shr rcx, 0x3c
    rcx = t4;

    // 0x141cb4118: mov rax, rsi
    rax = v4360;

    // 0x141cb411b: shr rax, 0x20
    rax = t5;

    // 0x141cb411f: shr rax, cl
    rax = t6;

    // 0x141cb4122: xor rax, rsi
    rax = t7;

    // 0x141cb4125: imul rax, rdx
    rax = t8;

    // 0x141cb4133: mov rsi, r14
    rsi = v4345;

    // 0x141cb4136: xor rsi, rdx
    rsi = t9;

    // 0x141cb4139: imul rsi, rdx
    rsi = t10;

    // 0x141cb413d: mov rcx, rsi
    rcx = v4411;

    // 0x141cb4140: shr rcx, 0x3c
    rcx = t11;

    // 0x141cb4144: mov r15, rsi
    r15 = v4411;

    // 0x141cb4147: shr r15, 0x20
    r15 = t12;

    // 0x141cb414b: shr r15, cl
    r15 = t13;

    // 0x141cb414e: xor r15, rsi
    r15 = t14;

    // 0x141cb4151: imul r15, rdx
    r15 = t15;

    // 0x141cb4155: xor rax, r15
    rax = t16;

    // 0x141cb4162: mov rdi, r14
    rdi = v4345;

    // 0x141cb4165: xor rdi, rsi
    rdi = t17;

    // 0x141cb4168: imul rdi, rsi
    rdi = t18;

    // 0x141cb416c: mov rcx, rdi
    rcx = v4469;

    // 0x141cb416f: shr rcx, 0x3c
    rcx = t19;

    // 0x141cb4173: mov rdx, rdi
    rdx = v4469;

    // 0x141cb4176: shr rdx, 0x20
    rdx = t20;

    // 0x141cb417a: shr rdx, cl
    rdx = t21;

    // 0x141cb4187: xor rcx, rax
    rcx = t22;

    // 0x141cb418a: mov r9, rcx
    r9 = v4500;

    // 0x141cb4191: xor rdx, rdi
    rdx = t23;

    // 0x141cb4194: imul rdx, rsi
    rdx = t24;

    // 0x141cb4198: xor rdx, r15
    rdx = t25;

    // 0x141cb41a5: mov rsi, r14
    rsi = v4345;

    // 0x141cb41a8: xor rsi, rax
    rsi = t26;

    // 0x141cb41ab: imul rsi, rax
    rsi = t27;

    // 0x141cb41af: mov rcx, rsi
    rcx = v4549;

    // 0x141cb41b2: shr rcx, 0x3c
    rcx = t28;

    // 0x141cb41b6: mov rdi, rsi
    rdi = v4549;

    // 0x141cb41b9: shr rdi, 0x20
    rdi = t29;

    // 0x141cb41bd: shr rdi, cl
    rdi = t30;

    // 0x141cb41ca: xor rcx, rdx
    rcx = t31;

    // 0x141cb41cd: mov r11, rcx
    r11 = v4580;

    // 0x141cb41d4: xor rdi, rsi
    rdi = t32;

    // 0x141cb41d7: imul rdi, rax
    rdi = t33;

    // 0x141cb41db: xor rdi, r15
    rdi = t34;

    // 0x141cb41e8: xor r13, rdi
    r13 = t35;

    // 0x141cb41eb: mov rcx, qword ptr [rbp - 8]
    rcx = v2836;

    // 0x141cb41f1: mov rdx, r10
    rdx = v3740;

    // 0x141cb41f9: mov rax, r11
    rax = v4587;

    // 0x141cb41fc: or rax, r9
    rax = t36;

    // 0x141cb41ff: or rax, r13
    rax = t37;

    // 0x141cb4207: sete al
    rax = t38;

    // 0x141cb420a: and eax, ecx
    rax = t39;

    // 0x141cb4210: mov r11, qword ptr [r8 + 0x158]
    r11 = v2059;

    // 0x141cb4221: mov rsi, r11
    rsi = v4683;

    // 0x141cb4224: xor rsi, rax
    rsi = t40;

    // 0x141cb4227: imul rsi, rax
    rsi = t41;

    // 0x141cb422b: mov rcx, rsi
    rcx = v4696;

    // 0x141cb422e: shr rcx, 0x3c
    rcx = t42;

    // 0x141cb4232: mov r10, rsi
    r10 = v4696;

    // 0x141cb4235: shr r10, 0x20
    r10 = t43;

    // 0x141cb4239: shr r10, cl
    r10 = t44;

    // 0x141cb4246: mov r8, r11
    r8 = v4683;

    // 0x141cb4249: xor r8, rdi
    r8 = t45;

    // 0x141cb424c: imul r8, rdi
    r8 = t46;

    // 0x141cb4250: mov rcx, r8
    rcx = v4736;

    // 0x141cb4253: shr rcx, 0x3c
    rcx = t47;

    // 0x141cb4257: mov r9, r8
    r9 = v4736;

    // 0x141cb425a: shr r9, 0x20
    r9 = t48;

    // 0x141cb425e: shr r9, cl
    r9 = t49;

    // 0x141cb4261: xor r10, rsi
    r10 = t50;

    // 0x141cb4264: imul r10, rax
    r10 = t51;

    // 0x141cb4268: xor r9, r8
    r9 = t52;

    // 0x141cb426b: imul r9, rdi
    r9 = t53;

    // 0x141cb426f: xor r9, r10
    r9 = t54;

    // 0x141cb427c: xor rax, r9
    rax = t55;

    // 0x141cb4289: mov rdi, r11
    rdi = v4683;

    // 0x141cb428c: xor rdi, rsi
    rdi = t56;

    // 0x141cb428f: imul rdi, rsi
    rdi = t57;

    // 0x141cb4293: mov rcx, rdi
    rcx = v4814;

    // 0x141cb4296: shr rcx, 0x3c
    rcx = t58;

    // 0x141cb429a: mov r8, rdi
    r8 = v4814;

    // 0x141cb429d: shr r8, 0x20
    r8 = t59;

    // 0x141cb42a1: shr r8, cl
    r8 = t60;

    // 0x141cb42a4: xor r8, rdi
    r8 = t61;

    // 0x141cb42a7: imul r8, rsi
    r8 = t62;

    // 0x141cb42ab: xor r8, r10
    r8 = t63;

    // 0x141cb42b8: xor rcx, r8
    rcx = t64;

    // 0x141cb42bb: mov r9, r12
    r9 = v3933;

    // 0x141cb42c8: or rcx, rax
    rcx = t65;

    // 0x141cb42cb: sete al
    rax = t66;

    // 0x141cb42d8: mov rdi, r11
    rdi = v4683;

    // 0x141cb42db: xor rdi, rsi
    rdi = t67;

    // 0x141cb42de: imul rdi, rsi
    rdi = t68;

    // 0x141cb42e2: mov rcx, rdi
    rcx = v4905;

    // 0x141cb42e5: shr rcx, 0x3c
    rcx = t69;

    // 0x141cb42e9: mov r8, rdi
    r8 = v4905;

    // 0x141cb42ec: shr r8, 0x20
    r8 = t70;

    // 0x141cb42f0: shr r8, cl
    r8 = t71;

    // 0x141cb42f3: and al, r9b
    rax = t72;

    // 0x141cb42f6: xor r8, rdi
    r8 = t73;

    // 0x141cb42f9: imul r8, rsi
    r8 = t74;

    // 0x141cb42fd: xor r8, r10
    r8 = t75;

    // 0x141cb4312: sete cl
    rcx = t76;

    // 0x141cb4315: movzx eax, al
    rax = t77;

    // 0x141cb4318: and ecx, eax
    rcx = t78;

    // 0x141cb4328: mov rsi, rbx
    rsi = v4013;

    // 0x141cb432b: xor rsi, rax
    rsi = v4996;

    // 0x141cb4332: mov rcx, rsi
    rcx = v5007;

    // 0x141cb4339: mov rdi, rsi
    rdi = v5007;

    // 0x141cb4346: mov r8, rdi
    r8 = v5036;

    // 0x141cb4353: mov r9, rbx
    r9 = v4013;

    // 0x141cb4356: xor r9, rdi
    r9 = v5045;

    // 0x141cb435d: mov rcx, r9
    rcx = v5056;

    // 0x141cb4364: mov rsi, r9
    rsi = v5056;

    // 0x141cb437c: mov r12, r8
    r12 = v5085;

    // 0x141cb4389: mov rdi, rbx
    rdi = v4013;

    // 0x141cb438c: mov r8, rbx
    r8 = v4013;

    // 0x141cb438f: xor rdi, rax
    rdi = v5109;

    // 0x141cb4396: mov rcx, rdi
    rcx = v5122;

    // 0x141cb439d: mov r9, rdi
    r9 = v5122;

    // 0x141cb43d2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2981;

    // 0x141cb43ed: mov rdi, r8
    rdi = v5113;

    // 0x141cb43f0: xor rdi, rsi
    rdi = v5225;

    // 0x141cb43f7: mov rcx, rdi
    rcx = v5236;

    // 0x141cb43fe: mov r9, rdi
    r9 = v5236;

    // 0x141cb4405: shr r9, cl
    r9 = v5251;

    // 0x141cb443a: mov r8, qword ptr [rbp - 0x40]
    r8 = v4330;

    // 0x141cb443e: mov rdi, r8
    rdi = v5319;

    // 0x141cb4441: imul rdi, rax
    rdi = t79;

    // 0x141cb444d: mov rax, qword ptr [rbp - 0x18]
    rax = v4100;

    // 0x141cb4458: mov r9, qword ptr [rbp - 0x60]
    r9 = v4209;

    // 0x141cb4463: or r9, rax
    r9 = v5362;

    // 0x141cb4466: lea rax, [r11 + rdi]
    rax = t80;

    // 0x141cb446a: imul rax, r9
    rax = v5376;

    // 0x141cb4478: imul r12, r8
    r12 = t81;

    // 0x141cb447c: sub r12, rax
    r12 = t82;

    // 0x141cb447f: imul r12, qword ptr [rbp - 8]
    r12 = t83;

    // 0x141cb4484: add r12, rax
    r12 = t84;

    // 0x141cb4487: or r13, qword ptr [rbp - 0x48]
    r13 = t85;

    // 0x141cb448b: sub rdi, r12
    rdi = t86;

    // 0x141cb448e: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x141cb4495: add rdi, qword ptr [r8 + 0x120]
    rdi = t87;

    // 0x141cb44a3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4978;

    // 0x141cb44a7: or rsi, rcx
    rsi = v5444;

    // 0x141cb44c3: mov rdx, rax
    rdx = v5477;

    // 0x141cb44c6: or rdx, rcx
    rdx = v5464;

    // 0x141cb44c9: or rdx, rsi
    rdx = t88;

    // 0x141cb44cc: mov rbx, rdx
    rbx = v5499;

    // 0x141cb44d3: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x141cb44e1: mov rdx, rax
    rdx = v5525;

    // 0x141cb44e4: or r13, qword ptr [rbp - 0x68]
    r13 = t89;

    // 0x141cb44e8: setne al
    rax = t90;

    // 0x141cb44eb: or al, cl
    rax = t90;

    // 0x141cb44ed: and al, dl
    rax = t91;

    // 0x141cb44ef: movzx eax, al
    rax = t92;

    // 0x141cb44f2: or rax, rbx
    rax = t93;

    // 0x141cb44ff: imul rcx, rax
    rcx = t94;

    // 0x141cb450d: add rdx, rcx
    rdx = t95;

    // 0x141cb4510: mov r13, rdx
    r13 = v5576;

    // 0x141cb451d: imul rcx, rax
    rcx = t96;

    // 0x141cb452b: add rdi, rcx
    rdi = t97;

    // 0x141cb4538: imul rcx, rax
    rcx = t98;

    // 0x141cb4546: add rsi, rcx
    rsi = t99;

    // 0x141cb4553: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2996;

    // 0x141cb4557: xor rbx, rax
    rbx = v5618;

    // 0x141cb455e: mov rcx, rbx
    rcx = v5629;

    // 0x141cb4565: mov rdx, rbx
    rdx = v5629;

    // 0x141cb457e: imul r13, qword ptr [r8 + 0x30]
    r13 = t100;

    // 0x141cb4587: imul rdi, qword ptr [r8 + 0x48]
    rdi = t101;

    // 0x141cb4590: imul rsi, qword ptr [r8 + 0x150]
    rsi = t102;

    // 0x141cb459f: mov rdi, r8
    rdi = v5423;

    // 0x141cb45b1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4191;

    // 0x141cb45c6: xor r14, rdx
    r14 = t103;

    // 0x141cb45c9: imul r14, rdx
    r14 = t104;

    // 0x141cb45cd: mov rcx, r14
    rcx = v5771;

    // 0x141cb45d0: shr rcx, 0x3c
    rcx = t105;

    // 0x141cb45d4: mov rbx, r14
    rbx = v5771;

    // 0x141cb45d7: shr rbx, 0x20
    rbx = t106;

    // 0x141cb45db: shr rbx, cl
    rbx = t107;

    // 0x141cb45de: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4304;

    // 0x141cb45e8: xor rbx, r14
    rbx = t108;

    // 0x141cb45eb: imul rbx, rdx
    rbx = t109;

    // 0x141cb45ef: xor rbx, r15
    rbx = t110;

    // 0x141cb4600: sub r15, r13
    r15 = v5842;

    // 0x141cb4603: imul r15, qword ptr [rbp - 0x50]
    r15 = v5844;

    // 0x141cb4608: add r15, r13
    r15 = v5852;

    // 0x141cb460b: mov rax, rbx
    rax = v5831;

    // 0x141cb460e: sub rax, r15
    rax = t111;

    // 0x141cb461b: add r14, rax
    r14 = t112;

    // 0x141cb4628: xor r11, rax
    r11 = t113;

    // 0x141cb462b: imul r11, rax
    r11 = t114;

    // 0x141cb462f: mov rcx, r11
    rcx = v5893;

    // 0x141cb4632: shr rcx, 0x3c
    rcx = t115;

    // 0x141cb4636: mov rdx, r11
    rdx = v5893;

    // 0x141cb4639: shr rdx, 0x20
    rdx = t116;

    // 0x141cb463d: shr rdx, cl
    rdx = t117;

    // 0x141cb4640: imul r14, qword ptr [rbp - 8]
    r14 = t118;

    // 0x141cb4645: add r14, r15
    r14 = t119;

    // 0x141cb4648: xor rdx, r11
    rdx = t120;

    // 0x141cb464b: imul rdx, rax
    rdx = t121;

    // 0x141cb464f: xor rdx, r10
    rdx = t122;

    // 0x141cb465c: sub r10, r14
    r10 = t123;

    // 0x141cb465f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5464;

    // 0x141cb4666: imul r10, rsi
    r10 = v5954;

    // 0x141cb466a: sub rdx, r14
    rdx = t124;

    // 0x141cb466d: sub rdx, r10
    rdx = t125;

    // 0x141cb467a: add r11, rdx
    r11 = t126;

    // 0x141cb4687: mov r13, qword ptr [rbp - 0x10]
    r13 = v2996;

    // 0x141cb468b: mov rdx, r13
    rdx = v5996;

    // 0x141cb468e: xor rdx, rax
    rdx = v5994;

    // 0x141cb4695: mov rcx, rdx
    rcx = v6007;

    // 0x141cb469c: mov r15, rdx
    r15 = v6007;

    // 0x141cb46b4: imul r11, qword ptr [rbp - 0x20]
    r11 = t127;

    // 0x141cb46b9: lea rax, [r10 + r11]
    rax = t128;

    // 0x141cb46bd: add rax, r14
    rax = t129;

    // 0x141cb46c0: sub r15, r14
    r15 = t130;

    // 0x141cb46c3: sub r15, r10
    r15 = t131;

    // 0x141cb46c6: sub r15, r11
    r15 = t132;

    // 0x141cb46d3: sub rcx, rax
    rcx = t133;

    // 0x141cb46d6: mov r8, qword ptr [rbp - 0x38]
    r8 = v5477;

    // 0x141cb46de: sub r15, rcx
    r15 = v6084;

    // 0x141cb46eb: add rdx, r15
    rdx = t134;

    // 0x141cb46ee: mov r15, rdi
    r15 = v5732;

    // 0x141cb46f1: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x141cb46f8: add rax, rdi
    rax = t135;

    // 0x141cb46fb: add rax, rcx
    rax = v6141;

    // 0x141cb4708: add rcx, rax
    rcx = t136;

    // 0x141cb4710: add rcx, rdx
    rcx = v6159;

    // 0x141cb4721: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4330;

    // 0x141cb4725: imul rax, rcx
    rax = t137;

    // 0x141cb4736: imul rdx, rcx
    rdx = t138;

    // 0x141cb473a: add rax, r12
    rax = t139;

    // 0x141cb473d: sub rdx, r12
    rdx = t140;

    // 0x141cb4740: mov r11, rsi
    r11 = v5962;

    // 0x141cb4743: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5425;

    // 0x141cb474a: imul rcx, rsi
    rcx = v6229;

    // 0x141cb474e: add rax, rcx
    rax = t141;

    // 0x141cb4751: sub rdx, rcx
    rdx = t142;

    // 0x141cb4754: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5446;

    // 0x141cb475b: or r14, r8
    r14 = v6251;

    // 0x141cb475e: imul rdx, r14
    rdx = t143;

    // 0x141cb4762: add rdx, rax
    rdx = t144;

    // 0x141cb4769: mov rax, qword ptr [rbp - 0x18]
    rax = v5342;

    // 0x141cb4771: or rax, qword ptr [rbp - 0xa0]
    rax = v6285;

    // 0x141cb4778: or rax, qword ptr [rbp - 0x48]
    rax = t145;

    // 0x141cb477c: mov rsi, qword ptr [rbp - 8]
    rsi = v4665;

    // 0x141cb4780: or rax, rsi
    rax = t146;

    // 0x141cb4783: mov rcx, rax
    rcx = v6308;

    // 0x141cb4790: imul rax, rcx
    rax = t147;

    // 0x141cb479e: add rdi, rax
    rdi = t148;

    // 0x141cb47a1: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t149;

    // 0x141cb47bb: or r9, rsi
    r9 = t150;

    // 0x141cb47cc: mov rax, r9
    rax = v6352;

    // 0x141cb47d3: add rax, r8
    rax = v6341;

    // 0x141cb47e2: add rdx, r9
    rdx = v6372;

    // 0x141cb47e5: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3850;

    // 0x141cb47f0: add r13, r9
    r13 = v6372;

    // 0x141cb47f3: imul rdx, r11
    rdx = v6390;

    // 0x141cb47f7: add rax, rdx
    rax = v6410;

    // 0x141cb47fd: imul r13, r14
    r13 = t151;

    // 0x141cb4801: add r13, rax
    r13 = t152;

    // 0x141cb4808: mov r9, r15
    r9 = v6126;

    // 0x141cb480b: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141cb4818: mov edx, ecx
    rdx = t153;

    // 0x141cb481a: and edx, r15d
    rdx = t154;

    // 0x141cb481d: mov esi, ecx
    rsi = t155;

    // 0x141cb481f: and esi, 0x133dd05
    rsi = t156;

    // 0x141cb4825: add esi, esi
    rsi = t157;

    // 0x141cb4827: lea r8d, [rcx + 0x333dd05]
    r8 = t158;

    // 0x141cb482e: and r8d, r15d
    r8 = t159;

    // 0x141cb4831: neg esi
    rsi = t160;

    // 0x141cb4833: lea r10d, [rcx + rsi]
    r10 = t161;

    // 0x141cb4837: add r10d, 0x333dd05
    r10 = t162;

    // 0x141cb483e: and r10d, r15d
    r10 = t163;

    // 0x141cb4841: mov r11, rcx
    r11 = v6455;

    // 0x141cb4844: shr r11, 0x1a
    r11 = t164;

    // 0x141cb4848: mov r14d, r11d
    r14 = t165;

    // 0x141cb484b: and r14d, r15d
    r14 = t166;

    // 0x141cb484e: mov r12, rcx
    r12 = v6455;

    // 0x141cb4851: shr r12, 0x19
    r12 = t167;

    // 0x141cb4855: and r12d, 0x8a0167
    r12 = t168;

    // 0x141cb4862: seta r13b
    r13 = t169;

    // 0x141cb4869: adc r11d, 0x24500b3
    r11 = t170;

    // 0x141cb4870: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x141cb4881: mov rax, qword ptr [rbp - 0xe0]
    rax = v3054;

    // 0x141cb4888: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3939;

    // 0x141cb4893: mov edx, r11d
    rdx = t170;

    // 0x141cb4896: sub edx, r12d
    rdx = t171;

    // 0x141cb4899: sub edx, r13d
    rdx = t172;

    // 0x141cb489c: mov r8d, edx
    r8 = t172;

    // 0x141cb489f: shl rdx, 0x1a
    rdx = t173;

    // 0x141cb48a3: or r10, rdx
    r10 = t174;

    // 0x141cb48a6: and r8d, r15d
    r8 = t175;

    // 0x141cb48a9: and r11d, r15d
    r11 = t176;

    // 0x141cb48ac: mov r15, rcx
    r15 = v6455;

    // 0x141cb48af: shr r15, 0x34
    r15 = t177;

    // 0x141cb48b3: mov rdx, rcx
    rdx = v6455;

    // 0x141cb48b6: shr rdx, 0x33
    rdx = t178;

    // 0x141cb48ba: and edx, 0xd9b
    rdx = t179;

    // 0x141cb48c5: seta al
    rax = t180;

    // 0x141cb48cb: add r12d, r13d
    r12 = t181;

    // 0x141cb48ce: sete r8b
    r8 = t182;

    // 0x141cb48d2: and r8d, r13d
    r8 = t183;

    // 0x141cb48d5: or r8d, eax
    r8 = t184;

    // 0x141cb48d8: add r8d, edx
    r8 = t185;

    // 0x141cb48de: mov r12, r9
    r12 = v6453;

    // 0x141cb48e1: mov r13, qword ptr [rbp - 0x78]
    r13 = v6171;

    // 0x141cb48e8: mov rax, qword ptr [rbp - 0x40]
    rax = v6264;

    // 0x141cb48f0: mov rax, qword ptr [rbp - 0x70]
    rax = v5687;

    // 0x141cb48f8: mov rax, qword ptr [rbp - 0x68]
    rax = v5702;

    // 0x141cb4907: mov rax, qword ptr [rbp - 0x10]
    rax = v6434;

    // 0x141cb4912: mov rax, qword ptr [rbp - 0x88]
    rax = v5717;

    // 0x141cb4920: adc r15w, 0
    r15 = t186;

    // 0x141cb4925: sub r15d, r8d
    r15 = t187;

    // 0x141cb4932: and rdx, r10
    rdx = t188;

    // 0x141cb4935: add r15d, 0x6cd
    r15 = t189;

    // 0x141cb493c: shl r15, 0x34
    r15 = t190;

    // 0x141cb4940: or rdx, r15
    rdx = t191;

    // 0x141cb494d: and rax, rcx
    rax = t192;

    // 0x141cb4950: add rax, rax
    rax = t193;

    // 0x141cb495d: add r10, rcx
    r10 = t194;

    // 0x141cb4960: mov rdi, r10
    rdi = v6925;

    // 0x141cb4963: sub r10, rax
    r10 = t195;

    // 0x141cb4966: mov r9, rsi
    r9 = v6601;

    // 0x141cb4969: sub r9, rdx
    r9 = t196;

    // 0x141cb496c: mov r11, r9
    r11 = v6945;

    // 0x141cb496f: mov r15, qword ptr [rbp - 0x28]
    r15 = v5802;

    // 0x141cb4977: add rdx, r11
    rdx = v6899;

    // 0x141cb4984: mov r8, rcx
    r8 = v6455;

    // 0x141cb4987: and r8, rax
    r8 = t197;

    // 0x141cb498a: and rdi, rax
    rdi = t198;

    // 0x141cb498d: mov r14, rcx
    r14 = v6455;

    // 0x141cb4990: shr r14, 0x28
    r14 = t199;

    // 0x141cb4994: shr rcx, 0x27
    rcx = t200;

    // 0x141cb4998: and ecx, 0xf2c53d
    rcx = t201;

    // 0x141cb49a1: adc r14d, 0
    r14 = t202;

    // 0x141cb49a5: and r10, rax
    r10 = t203;

    // 0x141cb49ab: sbb r14d, ecx
    r14 = t204;

    // 0x141cb49ae: add r14d, 0x79629e
    r14 = t205;

    // 0x141cb49b5: shl r14, 0x28
    r14 = t206;

    // 0x141cb49b9: sub r10, rdx
    r10 = t207;

    // 0x141cb49bc: add r10, r14
    r10 = t208;

    // 0x141cb49c9: imul rax, rsi
    rax = t209;

    // 0x141cb49cd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5327;

    // 0x141cb49d1: imul r10, rdi
    r10 = v7076;

    // 0x141cb49d5: sub rax, rdx
    rax = t210;

    // 0x141cb49d8: add rdx, r10
    rdx = t211;

    // 0x141cb49db: sub rax, r10
    rax = t212;

    // 0x141cb49de: add r10, r11
    r10 = v7092;

    // 0x141cb49e1: sub r9, r10
    r9 = t213;

    // 0x141cb49e4: mov r8, qword ptr [rbp - 8]
    r8 = v4665;

    // 0x141cb49e8: imul rax, r8
    rax = t214;

    // 0x141cb49ec: add rdx, rax
    rdx = t215;

    // 0x141cb49ef: sub r9, rax
    r9 = t216;

    // 0x141cb49f2: imul r9, qword ptr [rbp - 0x48]
    r9 = t217;

    // 0x141cb49f7: add r9, rdx
    r9 = t218;

    // 0x141cb4a02: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5669;

    // 0x141cb4a06: sub rbx, rcx
    rbx = t219;

    // 0x141cb4a13: add rax, rbx
    rax = t220;

    // 0x141cb4a16: imul rax, r8
    rax = t221;

    // 0x141cb4a1a: add rax, rcx
    rax = t222;

    // 0x141cb4a27: sub rcx, rax
    rcx = t223;

    // 0x141cb4a2a: add rax, qword ptr [rbp - 0x80]
    rax = t224;

    // 0x141cb4a38: add rdx, rax
    rdx = t225;

    // 0x141cb4a3b: mov r10, qword ptr [rbp - 0x38]
    r10 = v5477;

    // 0x141cb4a43: add rdx, rcx
    rdx = v7233;

    // 0x141cb4a74: add rdx, rsi
    rdx = v7278;

    // 0x141cb4a77: imul rdx, rdi
    rdx = v7280;

    // 0x141cb4a8b: imul rdi, r8
    rdi = t226;

    // 0x141cb4a8f: sub rsi, rdi
    rsi = t227;

    // 0x141cb4a9c: add r8, rsi
    r8 = t228;

    // 0x141cb4a9f: imul r8, qword ptr [rbp - 0x90]
    r8 = v7324;

    // 0x141cb4aa7: sub rsi, r8
    rsi = t229;

    // 0x141cb4ab4: add rcx, rsi
    rcx = t230;

    // 0x141cb4ab7: imul rcx, qword ptr [rbp - 0x20]
    rcx = t231;

    // 0x141cb4abc: sub rsi, rcx
    rsi = t232;

    // 0x141cb4ac9: add r9, rsi
    r9 = t233;

    // 0x141cb4ad0: sub rsi, r9
    rsi = v7358;

    // 0x141cb4add: add r10, rsi
    r10 = t234;

    // 0x141cb4ae5: add rax, qword ptr [rbp - 0xd8]
    rax = v3870;

    // 0x141cb4aef: add rax, rdi
    rax = t235;

    // 0x141cb4af2: add rax, r8
    rax = t236;

    // 0x141cb4af5: add rax, rcx
    rax = t237;

    // 0x141cb4af8: add rax, r9
    rax = v7434;

    // 0x141cb4afb: add rax, r10
    rax = v7442;

    // 0x141cb4b08: add rcx, rax
    rcx = t238;

    // 0x141cb4b0b: add rcx, r13
    rcx = t239;

    // 0x141cb4b15: pop rbp
    rbp = v2057;

    // 0x14039e182: mov rsp, r12
    rsp = v6766;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6781;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6794;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6807;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6831;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6844;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7162;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039e192: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x1403a17d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bf865: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bf876: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cb3c75: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cb3c9f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ae949b2ed316863;

    // 0x141cb3cb5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ae949b2ed316864;

    // 0x141cb3cc7: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2838;

    // 0x141cb3cf2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x141cb3d02: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2016b7ec0d0ff362;

    // 0x141cb3d08: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2912;

    // 0x141cb3d3c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf9d81a07c99b933e;

    // 0x141cb3d45: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2981;

    // 0x141cb3d7b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x43;
    *(uint8_t*)0x7fff001fed56 = 0xc4;
    *(uint8_t*)0x7fff001fed55 = 0xbc;
    *(uint8_t*)0x7fff001fed54 = 0x76;
    *(uint8_t*)0x7fff001fed53 = 0x32;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x6;
    *(uint64_t*)0x7fff001fed50 = v3054;

    // 0x141cb3d8c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141cb3d93: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3086;

    // 0x141cb3db9: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2996;

    // 0x141cb3dce: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3167;

    // 0x141cb3dd9: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141cb3dee: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3206;

    // 0x141cb3e5f: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb3e66: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x141cb3ebb: cmp qword ptr [rbp - 0x60], r12
    *(bytes<0>*)<sym> = v3206;

    // 0x141cb3ec2: cmp rdi, r12
    *(bytes<0>*)<sym> = v3259;

    // 0x141cb3ed5: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x13d63e;

    // 0x141cb3f00: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb3f35: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfff2e305;

    // 0x141cb3f49: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb3f56: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb3f6e: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0x73;
    *(uint8_t*)0x7fff001fed75 = 0xee;
    *(uint8_t*)0x7fff001fed74 = 0x7a;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0xc8;
    *(uint8_t*)0x7fff001fed71 = 0xba;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x141cb3f83: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3870;

    // 0x141cb3fc3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v3939;

    // 0x141cb403e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4082;

    // 0x141cb4045: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4100;

    // 0x141cb4075: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4051;

    // 0x141cb408b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4191;

    // 0x141cb4092: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4209;

    // 0x141cb40d3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xacc45e157bd5ddeb;

    // 0x141cb40d9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4304;

    // 0x141cb40e0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4317;

    // 0x141cb40eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t324;
    *(uint8_t*)0x7fff001fedf6 = t325;
    *(uint8_t*)0x7fff001fedf5 = t326;
    *(uint8_t*)0x7fff001fedf4 = t327;
    *(uint8_t*)0x7fff001fedf3 = t328;
    *(uint8_t*)0x7fff001fedf2 = t329;
    *(uint8_t*)0x7fff001fedf1 = t330;
    *(uint64_t*)0x7fff001fedf0 = v4330;

    // 0x141cb418d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v4500;

    // 0x141cb41d0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v4580;

    // 0x141cb420a: and eax, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x141cb420c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t346;
    *(uint8_t*)0x7fff001fee2e = t347;
    *(uint8_t*)0x7fff001fee2d = t348;
    *(uint8_t*)0x7fff001fee2c = t349;
    *(uint8_t*)0x7fff001fee2b = t350;
    *(uint8_t*)0x7fff001fee2a = t351;
    *(uint8_t*)0x7fff001fee29 = t352;
    *(uint64_t*)0x7fff001fee28 = v4665;

    // 0x141cb430a: cmp r8, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x141cb4315: movzx eax, al
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x141cb4318: and ecx, eax
    *(bytes<0>*)<sym> = t356;

    // 0x141cb431a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t357;
    *(uint8_t*)0x7fff001fee16 = t358;
    *(uint8_t*)0x7fff001fee15 = t359;
    *(uint8_t*)0x7fff001fee14 = t360;
    *(uint8_t*)0x7fff001fee13 = t361;
    *(uint8_t*)0x7fff001fee12 = t362;
    *(uint8_t*)0x7fff001fee11 = t363;
    *(uint64_t*)0x7fff001fee10 = v4978;

    // 0x141cb43be: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0x70;
    *(uint8_t*)0x7fff001fed7d = 0x24;
    *(uint8_t*)0x7fff001fed7c = 0x58;
    *(uint8_t*)0x7fff001fed7b = 0xb3;
    *(uint8_t*)0x7fff001fed7a = 0x4c;
    *(uint8_t*)0x7fff001fed79 = 0x49;
    *(uint64_t*)0x7fff001fed78 = v5107;

    // 0x141cb441c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xadcae4cf88f1c63b;

    // 0x141cb442c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5299;

    // 0x141cb4449: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5327;

    // 0x141cb4454: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x141cb449c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t364;
    *(uint8_t*)0x7fff001fed86 = t365;
    *(uint8_t*)0x7fff001fed85 = t366;
    *(uint8_t*)0x7fff001fed84 = t367;
    *(uint8_t*)0x7fff001fed83 = t368;
    *(uint8_t*)0x7fff001fed82 = t369;
    *(uint8_t*)0x7fff001fed81 = t370;
    *(uint64_t*)0x7fff001fed80 = v5425;

    // 0x141cb44aa: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t371;
    *(uint8_t*)0x7fff001fed8e = t372;
    *(uint8_t*)0x7fff001fed8d = t373;
    *(uint8_t*)0x7fff001fed8c = t374;
    *(uint8_t*)0x7fff001fed8b = t361;
    *(uint8_t*)0x7fff001fed8a = t362;
    *(uint8_t*)0x7fff001fed89 = t363;
    *(uint64_t*)0x7fff001fed88 = v5446;

    // 0x141cb44b5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5464;

    // 0x141cb44bf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5477;

    // 0x141cb44cf: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v5499;

    // 0x141cb44ef: movzx eax, al
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x141cb457a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x98;
    *(uint8_t*)0x7fff001fee06 = 0xa0;
    *(uint8_t*)0x7fff001fee05 = 0x7;
    *(uint8_t*)0x7fff001fee04 = 0x8e;
    *(uint8_t*)0x7fff001fee03 = 0xb1;
    *(uint8_t*)0x7fff001fee02 = 0xeb;
    *(uint8_t*)0x7fff001fee01 = 0xc8;
    *(uint64_t*)0x7fff001fee00 = v5669;

    // 0x141cb4583: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t384;
    *(uint8_t*)0x7fff001fedc6 = t385;
    *(uint8_t*)0x7fff001fedc5 = t386;
    *(uint8_t*)0x7fff001fedc4 = t387;
    *(uint8_t*)0x7fff001fedc3 = t388;
    *(uint8_t*)0x7fff001fedc2 = t389;
    *(uint8_t*)0x7fff001fedc1 = t390;
    *(uint64_t*)0x7fff001fedc0 = v5687;

    // 0x141cb458c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t391;
    *(uint8_t*)0x7fff001fedce = t392;
    *(uint8_t*)0x7fff001fedcd = t393;
    *(uint8_t*)0x7fff001fedcc = t394;
    *(uint8_t*)0x7fff001fedcb = t395;
    *(uint8_t*)0x7fff001fedca = t396;
    *(uint8_t*)0x7fff001fedc9 = t397;
    *(uint64_t*)0x7fff001fedc8 = v5702;

    // 0x141cb4598: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t398;
    *(uint8_t*)0x7fff001fedae = t399;
    *(uint8_t*)0x7fff001fedad = t400;
    *(uint8_t*)0x7fff001fedac = t401;
    *(uint8_t*)0x7fff001fedab = t402;
    *(uint8_t*)0x7fff001fedaa = t403;
    *(uint8_t*)0x7fff001feda9 = t404;
    *(uint64_t*)0x7fff001feda8 = v5717;

    // 0x141cb45e4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5802;

    // 0x141cb46f4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x75;
    *(uint8_t*)0x7fff001fedb6 = 0xd2;
    *(uint8_t*)0x7fff001fedb5 = 0xd3;
    *(uint8_t*)0x7fff001fedb4 = 0x9;
    *(uint8_t*)0x7fff001fedb3 = 0xf2;
    *(uint8_t*)0x7fff001fedb2 = 0xf2;
    *(uint8_t*)0x7fff001fedb1 = 0x68;
    *(uint64_t*)0x7fff001fedb0 = v6128;

    // 0x141cb4713: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t405;
    *(uint8_t*)0x7fff001fedbe = t406;
    *(uint8_t*)0x7fff001fedbd = t407;
    *(uint8_t*)0x7fff001fedbc = t408;
    *(uint8_t*)0x7fff001fedbb = t409;
    *(uint8_t*)0x7fff001fedba = t410;
    *(uint8_t*)0x7fff001fedb9 = t411;
    *(uint64_t*)0x7fff001fedb8 = v6171;

    // 0x141cb4765: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v6264;

    // 0x141cb4804: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
    *(uint64_t*)0x7fff001fee20 = v6434;

    // 0x141cb4818: mov edx, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x141cb481a: and edx, r15d
    *(bytes<0>*)<sym> = t427;

    // 0x141cb481d: mov esi, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x141cb481f: and esi, 0x133dd05
    *(bytes<0>*)<sym> = t428;

    // 0x141cb4825: add esi, esi
    *(bytes<0>*)<sym> = t429;

    // 0x141cb4827: lea r8d, [rcx + 0x333dd05]
    *(bytes<0>*)<sym> = t430;

    // 0x141cb482e: and r8d, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x141cb4831: neg esi
    *(bytes<0>*)<sym> = t432;

    // 0x141cb4833: lea r10d, [rcx + rsi]
    *(bytes<0>*)<sym> = t433;

    // 0x141cb4837: add r10d, 0x333dd05
    *(bytes<0>*)<sym> = t434;

    // 0x141cb483e: and r10d, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x141cb4848: mov r14d, r11d
    *(bytes<0>*)<sym> = t436;

    // 0x141cb484b: and r14d, r15d
    *(bytes<0>*)<sym> = t437;

    // 0x141cb4855: and r12d, 0x8a0167
    *(bytes<0>*)<sym> = t438;

    // 0x141cb485f: cmp r10d, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x141cb4866: cmp r8d, edx
    *(bytes<0>*)<sym> = t440;

    // 0x141cb4869: adc r11d, 0x24500b3
    *(bytes<0>*)<sym> = t441;

    // 0x141cb488f: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6607;

    // 0x141cb4896: sub edx, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x141cb4899: sub edx, r13d
    *(bytes<0>*)<sym> = t443;

    // 0x141cb48a6: and r8d, r15d
    *(bytes<0>*)<sym> = t444;

    // 0x141cb48a9: and r11d, r15d
    *(bytes<0>*)<sym> = t445;

    // 0x141cb48ba: and edx, 0xd9b
    *(bytes<0>*)<sym> = t446;

    // 0x141cb48c2: cmp r8d, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x141cb48cb: add r12d, r13d
    *(bytes<0>*)<sym> = t448;

    // 0x141cb48d2: and r8d, r13d
    *(bytes<0>*)<sym> = t449;

    // 0x141cb48d5: or r8d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141cb48d8: add r8d, edx
    *(bytes<0>*)<sym> = t451;

    // 0x141cb48db: cmp r11d, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x141cb48e5: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t453;
    *(uint8_t*)0x7fff001fee46 = t454;
    *(uint8_t*)0x7fff001fee45 = t455;
    *(uint8_t*)0x7fff001fee44 = t456;
    *(uint8_t*)0x7fff001fee43 = t457;
    *(uint8_t*)0x7fff001fee42 = t458;
    *(uint8_t*)0x7fff001fee41 = t459;
    *(uint64_t*)0x7fff001fee40 = v6768;

    // 0x141cb48ec: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v6781;

    // 0x141cb48f4: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t467;
    *(uint8_t*)0x7fff001fee76 = t468;
    *(uint8_t*)0x7fff001fee75 = t469;
    *(uint8_t*)0x7fff001fee74 = t470;
    *(uint8_t*)0x7fff001fee73 = t471;
    *(uint8_t*)0x7fff001fee72 = t472;
    *(uint8_t*)0x7fff001fee71 = t473;
    *(uint64_t*)0x7fff001fee70 = v6794;

    // 0x141cb48fc: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t474;
    *(uint8_t*)0x7fff001fee8e = t475;
    *(uint8_t*)0x7fff001fee8d = t476;
    *(uint8_t*)0x7fff001fee8c = t477;
    *(uint8_t*)0x7fff001fee8b = t478;
    *(uint8_t*)0x7fff001fee8a = t479;
    *(uint8_t*)0x7fff001fee89 = t480;
    *(uint64_t*)0x7fff001fee88 = v6807;

    // 0x141cb4900: mov qword ptr [r9 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t481;
    *(uint8_t*)0x7fff001feeee = t482;
    *(uint8_t*)0x7fff001feeed = t483;
    *(uint8_t*)0x7fff001feeec = t484;
    *(uint8_t*)0x7fff001feeeb = t485;
    *(uint8_t*)0x7fff001feeea = t486;
    *(uint8_t*)0x7fff001feee9 = t487;
    *(uint64_t*)0x7fff001feee8 = v6333;

    // 0x141cb490b: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t488;
    *(uint8_t*)0x7fff001fef36 = t489;
    *(uint8_t*)0x7fff001fef35 = t490;
    *(uint8_t*)0x7fff001fef34 = t491;
    *(uint8_t*)0x7fff001fef33 = t492;
    *(uint8_t*)0x7fff001fef32 = t493;
    *(uint8_t*)0x7fff001fef31 = t494;
    *(uint64_t*)0x7fff001fef30 = v6831;

    // 0x141cb4919: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v6844;

    // 0x141cb4925: sub r15d, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x141cb4935: add r15d, 0x6cd
    *(bytes<0>*)<sym> = t503;

    // 0x141cb4998: and ecx, 0xf2c53d
    *(bytes<0>*)<sym> = t504;

    // 0x141cb499e: cmp rdi, r8
    *(bytes<0>*)<sym> = t505;

    // 0x141cb49a1: adc r14d, 0
    *(bytes<0>*)<sym> = t506;

    // 0x141cb49a8: cmp rdi, r10
    *(bytes<0>*)<sym> = t507;

    // 0x141cb49ab: sbb r14d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x141cb49ae: add r14d, 0x79629e
    *(bytes<0>*)<sym> = t509;

    // 0x141cb49fa: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v7162;

    // 0x141cb4a46: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v7247;

    // 0x14039e185: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x14039e18a;

    // 0x14039e192: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14039e196;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
```
