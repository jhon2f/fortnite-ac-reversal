# Devirtualized pseudocode — chain driver_1403cda53

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cda53` |
| seed | `0x2549220f6886e1cd` |
| insns_emulated | `3958` |
| expected_insns | `1422` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaaa598fe38f352a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1349 |
| raw mem_writes | 6371 |
| stmts after lifting | 2918 |
| constant-only writes before fold | 1482 |
| constant-only writes after fold  | 1482 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 829 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0xaaa598fe38f33f90
   rcx = 0x8a90725684e69f39
   rdx = 0xf31b8b4d98a82b2a
   r12 = 0x7fff001ff038
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xaaa598fe38f352a4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2814)
    t3 = (v2822 >> 0x19)
    t4 = concat(0x0, ((v2853 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2861)
    t6 = (v2870 << 0x19)
    t7 = (v2815 | v2872)
    t8 = (v2824 >> 0x32)
    t9 = concat(0x0, ((v2905 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2909)
   t11 = zext<?>(v2917)
   t12 = (v2918 << 0x32)
   t13 = (v2879 & v2933)
   t14 = (v2979 | v2926)
   t15 = (v3133 - v2986)
   t16 = (v3376 - v2986)
   t17 = (v3276 + v2986)
   t18 = (v3378 - v3276)
   t19 = (v3430 + v2055)
   t20 = zext<?>(v4108)
   t21 = zext<?>(v4113)
   t22 = (v4121 >> 0x18)
   t23 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4147)
   t25 = (v4156 << 0x18)
   t26 = (v4114 | v4158)
   t27 = (v4172 >> 0x30)
   t28 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4197)
   t30 = zext<?>(v4205)
   t31 = (v4165 & v4214)
   t32 = (v4223 + v4216)
   t33 = (v4206 << 0x30)
   t34 = (v4231 + v4239)
   t35 = (v4246 - v4022)
   t36 = (v4254 - v4042)
   t37 = (v4623 ^ v4621)
   t38 = (v4625 * v4621)
   t39 = (v4636 >> 0x3c)
   t40 = (v4645 >> 0x20)
   t41 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t42 = (v4654 ^ v4632)
   t43 = (v4680 * v4621)
   t44 = (v4693 ^ v4691)
   t45 = (v4695 * v4691)
   t46 = (v4706 >> 0x3c)
   t47 = (v4715 >> 0x20)
   t48 = (v4717 >> (zext<64>(extract<7:0>(v4708)) & 0x3f))
   t49 = (v4724 ^ v4702)
   t50 = (v4742 ^ v4740)
   t51 = (v4744 * v4740)
   t52 = (v4755 >> 0x3c)
   t53 = (v4764 >> 0x20)
   t54 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t55 = (v4738 * v4691)
   t56 = (v4773 ^ v4751)
   t57 = (v4784 * v4740)
   t58 = (v4791 ^ v4687)
   t59 = (v4804 ^ v4802)
   t60 = (v4806 * v4802)
   t61 = (v4817 >> 0x3c)
   t62 = (v4826 >> 0x20)
   t63 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t64 = (v4842 ^ v4795)
   t65 = (v4835 ^ v4813)
   t66 = (v4851 * v4802)
   t67 = (v4858 ^ v4687)
   t68 = (v4869 ^ v4862)
   t69 = (v4780 ^ v4687)
   t70 = (v4896 + v4878)
   t71 = (v4871 | v4844)
   t72 = concat(0x0, ((v4918 == 1) ? 0x1 : 0x0))
   t73 = (v4106 ^ v4922)
   t74 = (v4924 * v4922)
   t75 = (v4935 >> 0x3c)
   t76 = (v4944 >> 0x20)
   t77 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t78 = (v4953 ^ v4931)
   t79 = (v4960 * v4922)
   t80 = (v4967 ^ v4687)
   t81 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5041)
   t83 = (v4898 * v5042)
   t84 = (v5314 - v5277)
   t85 = (v5443 - v5435)
   t86 = (v5453 + v5445)
   t87 = (v5673 - v5509)
   t88 = (v5879 - v5509)
   t89 = (v5897 + v5889)
   t90 = (v5911 ^ v5907)
   t91 = (v5913 * v5907)
   t92 = (v5924 >> 0x3c)
   t93 = (v5933 >> 0x20)
   t94 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
   t95 = (v5951 ^ v5949)
   t96 = (v5953 * v5949)
   t97 = (v5964 >> 0x3c)
   t98 = (v5973 >> 0x20)
   t99 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
  t100 = (v5942 ^ v5920)
  t101 = (v5989 * v5907)
  t102 = (v5982 ^ v5960)
  t103 = (v6000 * v5949)
  t104 = (v5996 ^ v6007)
  t105 = (v6018 ^ v6011)
  t106 = (v6029 ^ v6027)
  t107 = (v6031 * v6027)
  t108 = (v6042 >> 0x3c)
  t109 = (v6051 >> 0x20)
  t110 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t111 = (v6060 ^ v6038)
  t112 = (v6067 * v6027)
  t113 = (v6074 ^ v6007)
  t114 = (v6085 ^ v6078)
  t115 = (v6121 - v6113)
  t116 = (v6087 | v6020)
  t117 = concat(0x0, ((v6153 == 1) ? 0x1 : 0x0))
  t118 = (v6166 ^ v6164)
  t119 = (v6168 * v6164)
  t120 = (v6179 >> 0x3c)
  t121 = (v6188 >> 0x20)
  t122 = (v6190 >> (zext<64>(extract<7:0>(v6181)) & 0x3f))
  t123 = (v6197 ^ v6175)
  t124 = (v6204 * v6164)
  t125 = (v6211 ^ v6007)
  t126 = concat(0x0, ((v6237 == 1) ? 0x1 : 0x0))
  t127 = (v6243 ^ v6241)
  t128 = (v6245 * v6241)
  t129 = (v6256 >> 0x3c)
  t130 = (v6265 >> 0x20)
  t131 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t132 = (v6274 ^ v6252)
  t133 = (v6303 * v6241)
  t134 = (v6310 ^ v6007)
  t135 = (v6332 - v5509)
  t136 = (v6366 + v6358)
  t137 = (v6113 + v3457)
  t138 = (v6384 + v6396)
  t139 = (v7153 - v7146)
  t140 = (v7163 * v7165)
  t141 = (v7146 + v7167)
  t142 = (v7200 - v7171)
  t143 = (v7155 - v7219)
  t144 = (v7266 & v3537)
  t145 = (v7268 - v7171)
  t146 = zext<?>(v7451)
  t147 = zext<?>(v7456)
  t148 = zext<?>(v7464)
  t149 = zext<?>(v7473)
  t150 = zext<?>(v7480)
  t151 = (v7489 >> 0x18)
  t152 = (v7498 >> 0x18)
  t153 = zext<?>(v7507)
  t154 = (v7515 - v7436)
  t155 = (v7517 + v7525)
  t156 = (v7165 * v7527)
  t157 = zext<?>(v7561)
  t158 = zext<?>(v7566)
  t159 = zext<?>(v7574)
  t160 = zext<?>(v7582)
  t161 = (v7590 >> 0x19)
  t162 = (v7599 >> 0x19)
  t163 = zext<?>(v7610)
  t164 = zext<?>(v7613)
  t165 = zext<?>(v7621)
  t166 = concat(0x0, (((~(v7639) & ~(v7643)) == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7664)
  t169 = zext<?>(v7675)
  t170 = zext<?>(v7684)
  t171 = (v7685 << 0x19)
  t172 = (v7583 | v7695)
  t173 = (v7709 >> 0x31)
  t174 = (v7718 >> 0x31)
  t175 = zext<?>(v7727)
  t176 = zext<?>(v7737)
  t177 = zext<?>(v7745)
  t178 = (v7601 >> 0x32)
  t179 = (v7454 >> 0x32)
  t180 = concat(0x0, (((~(v7776) & ~(v7780)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7784)
  t182 = concat(0x0, ((v7805 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7809)
  t184 = zext<?>(v7817)
  t185 = concat(0x0, (((~(v7834) & ~(v7838)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7842)
  t187 = zext<?>(v7851)
  t188 = concat(0x0, ((v7872 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v7876)
  t190 = zext<?>(v7884)
  t191 = zext<?>(v7892)
  t192 = zext<?>(v7901)
  t193 = zext<?>(v7910)
  t194 = zext<?>(v7919)
  t195 = (v7920 << 0x32)
  t196 = (v7702 & v7935)
  t197 = (v7937 + v7928)
  t198 = (v7976 - v7974)
  t199 = (v7944 + v7984)
  t200 = (v8034 - v7974)
  t201 = (v8027 + v7984)
  t202 = (v7974 + v8062)
  t203 = (v8203 * v7966)
  t204 = (v8210 + v8062)
  t205 = zext<?>(v8506)
  t206 = zext<?>(v8514)
  t207 = zext<?>(v8519)
  t208 = (v8528 - v8493)
  t209 = (v8530 * v8171)
  t210 = (v8493 + v8549)
  t211 = zext<?>(v8572)
  t212 = zext<?>(v8580)
  t213 = (v8608 >> 0x19)
  t214 = zext<?>(v8617)
  t215 = zext<?>(v8620)
  t216 = concat(0x0, (((~(v8637) & ~(v8641)) == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8662)
  t219 = zext<?>(v8673)
  t220 = zext<?>(v8681)
  t221 = zext<?>(v8690)
  t222 = zext<?>(v8699)
  t223 = (v8691 << 0x19)
  t224 = (v8581 | v8707)
  t225 = (v8504 >> 0x32)
  t226 = zext<?>(v8737)
  t227 = concat(0x0, (((~(v8754) & ~(v8758)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v8762)
  t229 = concat(0x0, ((v8783 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8787)
  t231 = zext<?>(v8795)
  t232 = concat(0x0, (((~(v8812) & ~(v8816)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v8820)
  t234 = zext<?>(v8829)
  t235 = concat(0x0, ((v8850 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v8854)
  t237 = zext<?>(v8862)
  t238 = zext<?>(v8870)
  t239 = zext<?>(v8879)
  t240 = zext<?>(v8888)
  t241 = zext<?>(v8897)
  t242 = (v8714 & v8906)
  t243 = (v8898 << 0x32)
  t244 = (v8908 - v8553)
  t245 = (v8922 + v8915)
  t246 = (v8950 - v8942)
  t247 = (v8960 - v8553)
  t248 = concat(extract<63:8>(v9022), 0x3)
  t249 = concat(extract<63:8>(v9022), 0xfc)
  t250 = (v9157 - v9159)
  t251 = (v9176 + v9159)
  t252 = (v9199 + v3614)
  t253 = zext<?>(v9213)
  t254 = zext<?>(v9218)
  t255 = zext<?>(v9226)
  t256 = zext<?>(v9229)
  t257 = zext<?>(v9237)
  t258 = zext<?>(v9246)
  t259 = zext<?>(v9249)
  t260 = zext<?>(v9257)
  t261 = zext<?>(v9266)
  t262 = zext<?>(v9275)
  t263 = zext<?>(v9284)
  t264 = (v9292 >> 0x16)
  t265 = zext<?>(v9301)
  t266 = zext<?>(v9304)
  t267 = (v9314 >> 0x15)
  t268 = zext<?>(v9323)
  t269 = concat(0x0, (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v9362)
  t271 = zext<?>(v9373)
  t272 = zext<?>(v9382)
  t273 = (v9383 << 0x16)
  t274 = (v9285 | v9393)
  t275 = zext<?>(v9407)
  t276 = zext<?>(v9415)
  t277 = (v9423 >> 0x2c)
  t278 = (v9211 >> 0x2b)
  t279 = zext<?>(v9439)
  t280 = concat(0x0, (((~(v9456) & ~(v9460)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v9481)
  t282 = zext<?>(v9490)
  t283 = concat(0x0, ((v9511 == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v9515)
  t285 = zext<?>(v9523)
  t286 = zext<?>(v9531)
  t287 = zext<?>(v9548)
  t288 = zext<?>(v9557)
  t289 = (v9400 & v9566)
  t290 = zext<?>(v9575)
  t291 = (v9576 << 0x2c)
  t292 = (v9568 | v9584)
  t293 = (v9598 - v9591)
  t294 = (v9608 * v5042)
  t295 = (v9591 + v9610)
  t296 = (v9622 - v9614)
  t297 = (v9600 - v9636)
  t298 = (v9967 - v9614)
  t299 = (v9974 + v9982)
  t300 = (v10072 - v10070)
  t301 = (v10082 + v10074)
  t302 = (v10106 - v10098)
  t303 = (v10120 - v10098)
  t304 = (v10140 + v10138)
  t305 = (v10154 - v10098)
  t306 = (v10182 + v10180)
  t307 = (v10098 + v3457)
  t308 = (v10216 + v10208)
  t309 = (v10249 * v10251)
  t310 = (v10257 + v10253)
  t311 = (v10279 + v10271)
  t312 = (v10281 + 0x65ad7)
  t313 = (v10309 + v10301)
  t314 = (v10331 + v10323)
  t315 = (v10251 * v10345)
  t316 = (v10351 + v10345)
  t317 = (v10347 + v3895)
  t318 = (v10419 + v10411)
  t319 = (v10421 + v9823)
  t320 = (v10603 * v10601)
  t321 = (v10609 >> 0x20)
  t322 = (v10618 >> 0x3c)
  t323 = (v10611 >> (zext<64>(extract<7:0>(v10620)) & 0x3f))
  t324 = (v10627 ^ v10605)
  t325 = (v10636 * v10601)
  t326 = (v10643 ^ v10519)
  t327 = (v10599 << 0x1a)
  t328 = (v10654 | v10493)
  t329 = (v10681 * v10647)
  t330 = (v10687 ^ v10519)
  t331 = (v10689 ^ v10683)
  t332 = (v10647 * v10634)
  t333 = (v10707 - v10703)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<31:0>((v2792 + v2807))
  t419 = (v2809 & 0x1ffffff)
  t420 = extract<63:56>(v2792)
  t421 = extract<55:48>(v2792)
  t422 = extract<47:40>(v2792)
  t423 = extract<39:32>(v2792)
  t424 = extract<31:24>(v2792)
  t425 = extract<23:16>(v2792)
  t426 = extract<15:8>(v2792)
  t427 = (v2814 - 0x88)
  t428 = (extract<31:0>(v2837) + extract<31:0>(v2859))
  t429 = (v2861 & 0x1ffffff)
  t430 = (extract<31:0>(v2907) & extract<31:0>(v2859))
  t431 = (v2909 + extract<31:0>(v2886))
  t432 = extract<63:56>(v3438)
  t433 = extract<55:48>(v3438)
  t434 = extract<47:40>(v3438)
  t435 = extract<39:32>(v3438)
  t436 = extract<31:24>(v3438)
  t437 = extract<23:16>(v3438)
  t438 = extract<15:8>(v3438)
  t439 = extract<63:56>(v3470)
  t440 = extract<55:48>(v3470)
  t441 = extract<47:40>(v3470)
  t442 = extract<39:32>(v3470)
  t443 = extract<31:24>(v3470)
  t444 = extract<23:16>(v3470)
  t445 = extract<15:8>(v3470)
  t446 = extract<63:56>(v3483)
  t447 = extract<55:48>(v3483)
  t448 = extract<47:40>(v3483)
  t449 = extract<39:32>(v3483)
  t450 = extract<31:24>(v3483)
  t451 = extract<23:16>(v3483)
  t452 = extract<15:8>(v3483)
  t453 = extract<63:56>(v3509)
  t454 = extract<55:48>(v3509)
  t455 = extract<47:40>(v3509)
  t456 = extract<39:32>(v3509)
  t457 = extract<31:24>(v3509)
  t458 = extract<23:16>(v3509)
  t459 = extract<15:8>(v3509)
  t460 = extract<63:56>(v3524)
  t461 = extract<55:48>(v3524)
  t462 = extract<47:40>(v3524)
  t463 = extract<39:32>(v3524)
  t464 = extract<31:24>(v3524)
  t465 = extract<23:16>(v3524)
  t466 = extract<15:8>(v3524)
  t467 = extract<63:56>(v3537)
  t468 = extract<55:48>(v3537)
  t469 = extract<47:40>(v3537)
  t470 = extract<39:32>(v3537)
  t471 = extract<31:24>(v3537)
  t472 = extract<23:16>(v3537)
  t473 = extract<15:8>(v3537)
  t474 = extract<63:56>(v3550)
  t475 = extract<55:48>(v3550)
  t476 = extract<47:40>(v3550)
  t477 = extract<39:32>(v3550)
  t478 = extract<31:24>(v3550)
  t479 = extract<23:16>(v3550)
  t480 = extract<15:8>(v3550)
  t481 = extract<63:56>(v3563)
  t482 = extract<55:48>(v3563)
  t483 = extract<47:40>(v3563)
  t484 = extract<39:32>(v3563)
  t485 = extract<31:24>(v3563)
  t486 = extract<23:16>(v3563)
  t487 = extract<15:8>(v3563)
  t488 = extract<63:56>(v3576)
  t489 = extract<55:48>(v3576)
  t490 = extract<47:40>(v3576)
  t491 = extract<39:32>(v3576)
  t492 = extract<31:24>(v3576)
  t493 = extract<23:16>(v3576)
  t494 = extract<15:8>(v3576)
  t495 = extract<63:56>(v3589)
  t496 = extract<55:48>(v3589)
  t497 = extract<47:40>(v3589)
  t498 = extract<39:32>(v3589)
  t499 = extract<31:24>(v3589)
  t500 = extract<23:16>(v3589)
  t501 = extract<15:8>(v3589)
  t502 = extract<31:0>((0x30 + v4106))
  t503 = (v4108 & 0xffffff)
  t504 = (v4113 - 0x30)
  t505 = (extract<31:0>(v4123) + extract<31:0>(v4145))
  t506 = (v4147 & 0xffffff)
  t507 = (extract<31:0>(v4195) & extract<31:0>(v4145))
  t508 = (v4197 + extract<31:0>(v4174))
  t509 = extract<63:56>(v4878)
  t510 = extract<55:48>(v4878)
  t511 = extract<47:40>(v4878)
  t512 = extract<39:32>(v4878)
  t513 = extract<31:24>(v4878)
  t514 = extract<23:16>(v4878)
  t515 = extract<15:8>(v4878)
  t516 = (v4971 - v4978)
  t517 = (extract<31:0>(v4997) & extract<31:0>(v4920))
  t518 = extract<63:56>(v5042)
  t519 = extract<55:48>(v5042)
  t520 = extract<47:40>(v5042)
  t521 = extract<39:32>(v5042)
  t522 = extract<31:24>(v5041)
  t523 = extract<23:16>(v5041)
  t524 = extract<15:8>(v5041)
  t525 = (v6215 - v6222)
  t526 = extract<63:56>(v6314)
  t527 = extract<55:48>(v6314)
  t528 = extract<47:40>(v6314)
  t529 = extract<39:32>(v6314)
  t530 = extract<31:24>(v6314)
  t531 = extract<23:16>(v6314)
  t532 = extract<15:8>(v6314)
  t533 = extract<63:56>(v6406)
  t534 = extract<55:48>(v6406)
  t535 = extract<47:40>(v6406)
  t536 = extract<39:32>(v6406)
  t537 = extract<31:24>(v6406)
  t538 = extract<23:16>(v6406)
  t539 = extract<15:8>(v6406)
  t540 = extract<63:56>(v7268)
  t541 = extract<55:48>(v7268)
  t542 = extract<47:40>(v7268)
  t543 = extract<39:32>(v7268)
  t544 = extract<31:24>(v7268)
  t545 = extract<23:16>(v7268)
  t546 = extract<15:8>(v7268)
  t547 = extract<63:56>(v7400)
  t548 = extract<55:48>(v7400)
  t549 = extract<47:40>(v7400)
  t550 = extract<39:32>(v7400)
  t551 = extract<31:24>(v7400)
  t552 = extract<23:16>(v7400)
  t553 = extract<15:8>(v7400)
  t554 = extract<31:0>(v7449)
  t555 = (v7451 & extract<31:0>(v7454))
  t556 = (v7456 + v7456)
  t557 = extract<31:0>((v7449 + v7454))
  t558 = (v7473 - v7464)
  t559 = (extract<31:0>(v7500) & extract<31:0>(v7491))
  t560 = extract<63:56>(v7527)
  t561 = extract<55:48>(v7527)
  t562 = extract<47:40>(v7527)
  t563 = extract<39:32>(v7527)
  t564 = extract<31:24>(v7527)
  t565 = extract<23:16>(v7527)
  t566 = extract<15:8>(v7527)
  t567 = extract<63:56>(v7546)
  t568 = extract<55:48>(v7546)
  t569 = extract<47:40>(v7546)
  t570 = extract<39:32>(v7546)
  t571 = extract<31:24>(v7546)
  t572 = extract<23:16>(v7546)
  t573 = extract<15:8>(v7546)
  t574 = extract<31:0>(v7476)
  t575 = (v7561 & 0x1ffffff)
  t576 = (v7473 & 0x1ffffff)
  t577 = (v7480 & 0x1ffffff)
  t578 = extract<31:0>(v7603)
  t579 = (v7610 & 0x1ffffff)
  t580 = (extract<31:0>(v7603) + extract<31:0>(v7592))
  t581 = (v7566 - v7574)
  t582 = (v7582 - v7574)
  t583 = (v7621 + extract<31:0>(v7645))
  t584 = (v7664 - v7507)
  t585 = (v7675 - extract<31:0>(v7662))
  t586 = (extract<31:0>(v7711) & extract<31:0>(v7720))
  t587 = (v7664 & 0x1ffffff)
  t588 = (v7684 & 0x1ffffff)
  t589 = (v7613 - v7737)
  t590 = (extract<31:0>(v7592) + extract<31:0>(v7645))
  t591 = (v7784 & 0x1ffffff)
  t592 = (extract<31:0>(v7807) & extract<31:0>(v7645))
  t593 = (v7809 | extract<31:0>(v7782))
  t594 = (v7745 - v7737)
  t595 = (v7507 + extract<31:0>(v7662))
  t596 = -(v7842)
  t597 = (v7851 & 0x1ffffff)
  t598 = (extract<31:0>(v7874) & extract<31:0>(v7662))
  t599 = (v7876 | extract<31:0>(v7840))
  t600 = (v7884 + v7727)
  t601 = (extract<31:0>(v7760) + extract<31:0>(v7753))
  t602 = (v7901 + v7817)
  t603 = (v7910 - v7892)
  t604 = extract<63:56>(v8152)
  t605 = extract<55:48>(v8152)
  t606 = extract<47:40>(v8152)
  t607 = extract<39:32>(v8152)
  t608 = extract<31:24>(v8152)
  t609 = extract<23:16>(v8152)
  t610 = extract<15:8>(v8152)
  t611 = extract<63:56>(v8214)
  t612 = extract<55:48>(v8214)
  t613 = extract<47:40>(v8214)
  t614 = extract<39:32>(v8214)
  t615 = extract<31:24>(v8214)
  t616 = extract<23:16>(v8214)
  t617 = extract<15:8>(v8214)
  t618 = (0x3be44ac4 | extract<31:0>(v8504))
  t619 = extract<31:0>((v8500 + v8504))
  t620 = (v8514 - v8506)
  t621 = extract<63:56>(v8530)
  t622 = extract<55:48>(v8530)
  t623 = extract<47:40>(v8530)
  t624 = extract<39:32>(v8530)
  t625 = extract<31:24>(v8530)
  t626 = extract<23:16>(v8530)
  t627 = extract<15:8>(v8530)
  t628 = (v8514 & 0x1ffffff)
  t629 = (v8519 & 0x1ffffff)
  t630 = extract<31:0>((v8590 + v8610))
  t631 = (0x8017829d | extract<31:0>(v8610))
  t632 = (0x1e44ac4 - v8572)
  t633 = (v8580 - v8572)
  t634 = (v8617 + extract<31:0>(v8643))
  t635 = (v8662 & 0x1ffffff)
  t636 = (v8662 - v8620)
  t637 = (v8681 - extract<31:0>(v8660))
  t638 = (0x1ffffff & v8690)
  t639 = (0x2cc0 | extract<31:0>(v8728))
  t640 = (0x17829d - v8673)
  t641 = (extract<31:0>(v8610) + extract<31:0>(v8643))
  t642 = (v8762 & 0x1ffffff)
  t643 = (extract<31:0>(v8785) & extract<31:0>(v8643))
  t644 = (v8787 | extract<31:0>(v8760))
  t645 = (v8699 - v8673)
  t646 = (v8620 + extract<31:0>(v8660))
  t647 = -(v8820)
  t648 = (v8829 & 0x1ffffff)
  t649 = (extract<31:0>(v8852) & extract<31:0>(v8660))
  t650 = (v8854 | extract<31:0>(v8818))
  t651 = (v8862 + v8737)
  t652 = (0x2cc0 + extract<31:0>(v8728))
  t653 = (v8879 + v8795)
  t654 = (v8888 - v8870)
  t655 = extract<63:56>(v9044)
  t656 = extract<55:48>(v9044)
  t657 = extract<47:40>(v9044)
  t658 = extract<39:32>(v9044)
  t659 = extract<31:24>(v9044)
  t660 = extract<23:16>(v9044)
  t661 = extract<15:8>(v9044)
  t662 = extract<63:56>(v9180)
  t663 = extract<55:48>(v9180)
  t664 = extract<47:40>(v9180)
  t665 = extract<39:32>(v9180)
  t666 = extract<31:24>(v9180)
  t667 = extract<23:16>(v9180)
  t668 = extract<15:8>(v9180)
  t669 = extract<31:0>(v9211)
  t670 = (v9213 & 0x3fffff)
  t671 = (v9226 & 0x82b2a)
  t672 = (v9229 + v9229)
  t673 = extract<31:0>((0x282b2a + v9211))
  t674 = (v9246 & 0x3fffff)
  t675 = -(v9237)
  t676 = (v9257 + extract<31:0>(v9211))
  t677 = (v9266 + 0x282b2a)
  t678 = (v9275 & 0x3fffff)
  t679 = extract<31:0>(v9294)
  t680 = (v9301 & 0x3fffff)
  t681 = (extract<31:0>(v9316) & 0x1a6cc5)
  t682 = (v9284 - v9249)
  t683 = (v9249 - v9218)
  t684 = ((extract<31:0>(v9294) + 0x2d3662) + zext<?>(v9350))
  t685 = (v9362 - v9323)
  t686 = (v9373 - extract<31:0>(v9346))
  t687 = (v9382 & 0x3fffff)
  t688 = (v9362 & 0x3fffff)
  t689 = (extract<31:0>(v9432) & 0xe6371)
  t690 = (v9407 - v9415)
  t691 = (v9323 + extract<31:0>(v9346))
  t692 = -(v9481)
  t693 = (v9490 & 0x3fffff)
  t694 = (extract<31:0>(v9513) & extract<31:0>(v9346))
  t695 = (v9515 | extract<31:0>(v9462))
  t696 = (v9523 + v9439)
  t697 = (v9415 - v9304)
  t698 = (extract<31:0>(v9425) + zext<?>(v9542))
  t699 = (v9548 - v9531)
  t700 = (v9557 + 0xf31b8)
  t701 = extract<63:56>(v9644)
  t702 = extract<55:48>(v9644)
  t703 = extract<47:40>(v9644)
  t704 = extract<39:32>(v9644)
  t705 = extract<31:24>(v9644)
  t706 = extract<23:16>(v9644)
  t707 = extract<15:8>(v9644)
  t708 = extract<63:56>(v9823)
  t709 = extract<55:48>(v9823)
  t710 = extract<47:40>(v9823)
  t711 = extract<39:32>(v9823)
  t712 = extract<31:24>(v9823)
  t713 = extract<23:16>(v9823)
  t714 = extract<15:8>(v9823)
  t715 = extract<63:56>(v9836)
  t716 = extract<55:48>(v9836)
  t717 = extract<47:40>(v9836)
  t718 = extract<39:32>(v9836)
  t719 = extract<31:24>(v9836)
  t720 = extract<23:16>(v9836)
  t721 = extract<15:8>(v9836)
  t722 = extract<63:56>(v9849)
  t723 = extract<55:48>(v9849)
  t724 = extract<47:40>(v9849)
  t725 = extract<39:32>(v9849)
  t726 = extract<31:24>(v9849)
  t727 = extract<23:16>(v9849)
  t728 = extract<15:8>(v9849)
  t729 = extract<63:56>(v9862)
  t730 = extract<55:48>(v9862)
  t731 = extract<47:40>(v9862)
  t732 = extract<39:32>(v9862)
  t733 = extract<31:24>(v9862)
  t734 = extract<23:16>(v9862)
  t735 = extract<15:8>(v9862)
  t736 = extract<63:56>(v9875)
  t737 = extract<55:48>(v9875)
  t738 = extract<47:40>(v9875)
  t739 = extract<39:32>(v9875)
  t740 = extract<31:24>(v9875)
  t741 = extract<23:16>(v9875)
  t742 = extract<15:8>(v9875)
  t743 = extract<63:56>(v9901)
  t744 = extract<55:48>(v9901)
  t745 = extract<47:40>(v9901)
  t746 = extract<39:32>(v9901)
  t747 = extract<31:24>(v9901)
  t748 = extract<23:16>(v9901)
  t749 = extract<15:8>(v9901)
  t750 = extract<63:56>(v9203)
  t751 = extract<55:48>(v9203)
  t752 = extract<47:40>(v9203)
  t753 = extract<39:32>(v9203)
  t754 = extract<31:24>(v9203)
  t755 = extract<23:16>(v9203)
  t756 = extract<15:8>(v9203)
  t757 = extract<63:56>(v10051)
  t758 = extract<55:48>(v10051)
  t759 = extract<47:40>(v10051)
  t760 = extract<39:32>(v10051)
  t761 = extract<31:24>(v10051)
  t762 = extract<23:16>(v10051)
  t763 = extract<15:8>(v10051)
  t764 = extract<63:56>(v10230)
  t765 = extract<55:48>(v10230)
  t766 = extract<47:40>(v10230)
  t767 = extract<39:32>(v10230)
  t768 = extract<31:24>(v10230)
  t769 = extract<23:16>(v10230)
  t770 = extract<15:8>(v10230)
  t771 = extract<63:56>(v10475)
  t772 = extract<55:48>(v10475)
  t773 = extract<47:40>(v10475)
  t774 = extract<39:32>(v10475)
  t775 = extract<31:24>(v10475)
  t776 = extract<23:16>(v10475)
  t777 = extract<15:8>(v10475)
  t778 = extract<63:56>(v10483)
  t779 = extract<55:48>(v10483)
  t780 = extract<47:40>(v10483)
  t781 = extract<39:32>(v10483)
  t782 = extract<31:24>(v10483)
  t783 = extract<23:16>(v10483)
  t784 = extract<15:8>(v10483)
  t785 = extract<63:56>(v10515)
  t786 = extract<55:48>(v10515)
  t787 = extract<47:40>(v10515)
  t788 = extract<39:32>(v10515)
  t789 = extract<31:24>(v10515)
  t790 = extract<23:16>(v10515)
  t791 = extract<15:8>(v10515)
  t792 = extract<63:56>(v10513)
  t793 = extract<55:48>(v10513)
  t794 = extract<47:40>(v10513)
  t795 = extract<39:32>(v10513)
  t796 = extract<31:24>(v10513)
  t797 = extract<23:16>(v10513)
  t798 = extract<15:8>(v10513)
  t799 = extract<63:56>(v10661)
  t800 = extract<55:48>(v10661)
  t801 = extract<47:40>(v10661)
  t802 = extract<39:32>(v10661)
  t803 = extract<31:24>(v10661)
  t804 = extract<23:16>(v10661)
  t805 = extract<15:8>(v10661)
  t806 = extract<7:0>(v10709)
  t807 = (0x2 * extract<7:0>(v10709))
  t808 = (0x3 * extract<7:0>(v10709))
  t809 = (0x4 * extract<7:0>(v10709))
  t810 = (0x5 * extract<7:0>(v10709))
  t811 = (0x6 * extract<7:0>(v10709))
  t812 = (0x7 * extract<7:0>(v10709))
  t813 = (0x8 * extract<7:0>(v10709))
  t814 = (0x9 * extract<7:0>(v10709))
  t815 = (0xa * extract<7:0>(v10709))
  t816 = (0xb * extract<7:0>(v10709))
  t817 = (0xc * extract<7:0>(v10709))
  t818 = (0xd * extract<7:0>(v10709))
  t819 = (0xe * extract<7:0>(v10709))
  t820 = (0xf * extract<7:0>(v10709))
  t821 = (0x10 * extract<7:0>(v10709))
  t822 = (0x11 * extract<7:0>(v10709))
  t823 = (0x12 * extract<7:0>(v10709))
  t824 = (0x13 * extract<7:0>(v10709))
  t825 = (0x14 * extract<7:0>(v10709))
  t826 = (0x15 * extract<7:0>(v10709))
  t827 = (0x16 * extract<7:0>(v10709))
  t828 = (0x17 * extract<7:0>(v10709))
  t829 = (0x18 * extract<7:0>(v10709))
  t830 = (0x19 * extract<7:0>(v10709))
  t831 = (0x1a * extract<7:0>(v10709))
  t832 = (0x1b * extract<7:0>(v10709))
  t833 = (0x1c * extract<7:0>(v10709))
  t834 = (0x1d * extract<7:0>(v10709))
  t835 = (0x1e * extract<7:0>(v10709))
  t836 = (0x1f * extract<7:0>(v10709))
  t837 = (0x20 * extract<7:0>(v10709))
  t838 = (0x21 * extract<7:0>(v10709))
  t839 = (0x22 * extract<7:0>(v10709))
  t840 = (0x23 * extract<7:0>(v10709))
  t841 = (0x24 * extract<7:0>(v10709))
  t842 = (0x25 * extract<7:0>(v10709))
  t843 = (0x26 * extract<7:0>(v10709))
  t844 = (0x27 * extract<7:0>(v10709))
  t845 = (0x28 * extract<7:0>(v10709))
  t846 = (0x29 * extract<7:0>(v10709))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142966c30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142503209: mov rbp, rsp
    rbp = v2770;

    // 0x142503213: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14250321b: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14250322c: lea edi, [rdx + rax]
    rdi = t1;

    // 0x142503234: and edi, ecx
    rdi = t2;

    // 0x142503236: mov rcx, rdx
    rcx = v2792;

    // 0x142503239: mov rsi, rdx
    rsi = v2792;

    // 0x142503240: shr rcx, 0x19
    rcx = t3;

    // 0x142503248: setb dl
    rdx = t4;

    // 0x14250324b: add ecx, edx
    rcx = t5;

    // 0x14250324d: mov rax, rcx
    rax = v2862;

    // 0x142503250: shl rax, 0x19
    rax = t6;

    // 0x142503254: or rdi, rax
    rdi = t7;

    // 0x142503257: shr rsi, 0x32
    rsi = t8;

    // 0x142503263: sete al
    rax = t9;

    // 0x142503266: and eax, edx
    rax = t10;

    // 0x142503268: add eax, esi
    rax = t11;

    // 0x14250326a: shl rax, 0x32
    rax = t12;

    // 0x142503286: mov r9, rcx
    r9 = v2935;

    // 0x142503289: mov r10, rcx
    r10 = v2935;

    // 0x14250328c: xor r9, r8
    r9 = v2937;

    // 0x142503293: mov rcx, r9
    rcx = v2950;

    // 0x14250329a: mov rsi, r9
    rsi = v2950;

    // 0x1425032a4: and rdi, rdx
    rdi = t13;

    // 0x1425032a7: or rdi, rax
    rdi = t14;

    // 0x1425032bb: mov r9, r10
    r9 = v2941;

    // 0x1425032be: xor r9, r8
    r9 = v3004;

    // 0x1425032c5: mov rcx, r9
    rcx = v3015;

    // 0x1425032cc: mov rax, r9
    rax = v3015;

    // 0x1425032ea: mov r8, r10
    r8 = v2941;

    // 0x1425032ed: mov rdx, r10
    rdx = v2941;

    // 0x1425032f4: xor r8, r9
    r8 = v3062;

    // 0x1425032fb: mov rcx, r8
    rcx = v3086;

    // 0x142503302: mov r10, r8
    r10 = v3086;

    // 0x142503323: mov r8, r14
    r8 = v3124;

    // 0x142503326: sub r8, rdi
    r8 = t15;

    // 0x142503344: or rax, r11
    rax = v3117;

    // 0x142503355: mov r10, rdx
    r10 = v3066;

    // 0x142503358: xor r10, rax
    r10 = v3190;

    // 0x14250335f: mov rcx, r10
    rcx = v3201;

    // 0x142503366: mov r11, r10
    r11 = v3201;

    // 0x142503389: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142503397: imul r8, rbx
    r8 = v3135;

    // 0x1425033ad: mov rsi, rax
    rsi = v3297;

    // 0x1425033dc: mov r9, rax
    r9 = v3359;

    // 0x1425033ed: mov r10, rdx
    r10 = v3374;

    // 0x1425033f0: sub r10, rdi
    r10 = t16;

    // 0x1425033f3: lea r15, [r8 + rdi]
    r15 = t17;

    // 0x1425033f7: sub r10, r8
    r10 = t18;

    // 0x1425033fa: or r9, rsi
    r9 = v3361;

    // 0x1425033fd: imul r10, r9
    r10 = v3388;

    // 0x14250341b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142503423: mov rax, r8
    rax = v3418;

    // 0x142503429: add rax, qword ptr [r12 + 0x100]
    rax = t19;

    // 0x142503438: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142503443: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14250344f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142503464: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142503470: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142503478: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142503484: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142503493: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1425034a2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1425034b1: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1425034c0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425034f1: mov r12, r14
    r12 = v3124;

    // 0x1425034ff: imul rdi, rbx
    rdi = v3665;

    // 0x142503503: mov r10, rdx
    r10 = v3374;

    // 0x14250350f: imul r8, r9
    r8 = v3689;

    // 0x142503521: mov rsi, r15
    rsi = v3602;

    // 0x14250355d: mov r15, rsi
    r15 = v3731;

    // 0x14250359b: mov rsi, rax
    rsi = v3522;

    // 0x1425035b9: imul r15, rbx
    r15 = v3915;

    // 0x1425035cc: imul r8, r9
    r8 = v3948;

    // 0x1425035f4: imul r14, rbx
    r14 = v4014;

    // 0x1425035fe: imul rdx, r9
    rdx = v4034;

    // 0x142503631: mov r9, qword ptr [rbp - 0x28]
    r9 = v2792;

    // 0x142503635: lea r15d, [r9 + 0x30]
    r15 = t20;

    // 0x14250363e: and r15d, eax
    r15 = t21;

    // 0x142503641: mov rbx, r9
    rbx = v4106;

    // 0x142503644: shr rbx, 0x18
    rbx = t22;

    // 0x14250364e: setb cl
    rcx = t23;

    // 0x142503651: add ebx, ecx
    rbx = t24;

    // 0x142503653: mov r13, rbx
    r13 = v4148;

    // 0x142503656: shl r13, 0x18
    r13 = t25;

    // 0x14250365a: or r15, r13
    r15 = t26;

    // 0x14250365d: mov r13, r9
    r13 = v4106;

    // 0x142503660: shr r13, 0x30
    r13 = t27;

    // 0x14250366c: sete al
    rax = t28;

    // 0x14250366f: and eax, ecx
    rax = t29;

    // 0x142503671: add eax, r13d
    rax = t30;

    // 0x14250367e: and r15, rcx
    r15 = t31;

    // 0x142503684: add r8, r15
    r8 = t32;

    // 0x142503687: shl rax, 0x30
    rax = t33;

    // 0x14250368b: add r8, rax
    r8 = t34;

    // 0x14250368e: sub r8, r14
    r8 = t35;

    // 0x14250369e: sub r8, rdx
    r8 = t36;

    // 0x1425036a4: mov rbx, qword ptr [rbp - 8]
    rbx = v4093;

    // 0x1425036ac: add rdi, r8
    rdi = v4297;

    // 0x1425036f0: mov r13, qword ptr [rbp - 0x98]
    r13 = v3269;

    // 0x1425036f7: imul rdx, r13
    rdx = v4349;

    // 0x1425036fe: mov r14, qword ptr [rbp - 0x60]
    r14 = v3329;

    // 0x142503706: lea rax, [r8 + rcx]
    rax = v4359;

    // 0x14250372a: mov r12, qword ptr [rbp - 0x58]
    r12 = v3297;

    // 0x142503732: sub rdi, rdx
    rdi = v4433;

    // 0x142503746: add r8, rcx
    r8 = v4465;

    // 0x142503749: add r8, rdx
    r8 = v4473;

    // 0x142503750: add r8, rax
    r8 = v4481;

    // 0x142503788: mov r10, r14
    r10 = v4398;

    // 0x14250379b: sub rax, rdx
    rax = v4563;

    // 0x1425037ae: add rcx, rdx
    rcx = v4589;

    // 0x1425037be: mov rsi, rax
    rsi = v4607;

    // 0x1425037cf: mov rdx, r9
    rdx = v4106;

    // 0x1425037d2: xor rdx, rax
    rdx = t37;

    // 0x1425037d5: imul rdx, rax
    rdx = t38;

    // 0x1425037d9: mov rcx, rdx
    rcx = v4632;

    // 0x1425037dc: shr rcx, 0x3c
    rcx = t39;

    // 0x1425037e0: mov r8, rdx
    r8 = v4632;

    // 0x1425037e3: shr r8, 0x20
    r8 = t40;

    // 0x1425037e7: shr r8, cl
    r8 = t41;

    // 0x1425037ea: add rsi, rdi
    rsi = v4615;

    // 0x1425037f4: xor r8, rdx
    r8 = t42;

    // 0x1425037f7: imul r8, rax
    r8 = t43;

    // 0x142503805: mov rax, r9
    rax = v4106;

    // 0x142503808: xor rax, rdi
    rax = t44;

    // 0x14250380b: imul rax, rdi
    rax = t45;

    // 0x14250380f: mov rcx, rax
    rcx = v4702;

    // 0x142503812: shr rcx, 0x3c
    rcx = t46;

    // 0x142503816: mov rdx, rax
    rdx = v4702;

    // 0x142503819: shr rdx, 0x20
    rdx = t47;

    // 0x14250381d: shr rdx, cl
    rdx = t48;

    // 0x142503820: xor rdx, rax
    rdx = t49;

    // 0x142503823: mov rsi, rdx
    rsi = v4731;

    // 0x142503830: mov rdx, r9
    rdx = v4106;

    // 0x142503833: xor rdx, rax
    rdx = t50;

    // 0x142503836: imul rdx, rax
    rdx = t51;

    // 0x14250383a: mov rcx, rdx
    rcx = v4751;

    // 0x14250383d: shr rcx, 0x3c
    rcx = t52;

    // 0x142503841: mov r14, rdx
    r14 = v4751;

    // 0x142503844: shr r14, 0x20
    r14 = t53;

    // 0x142503848: shr r14, cl
    r14 = t54;

    // 0x14250384b: imul rsi, rdi
    rsi = t55;

    // 0x14250384f: xor r14, rdx
    r14 = t56;

    // 0x142503852: imul r14, rax
    r14 = t57;

    // 0x142503856: xor r14, r8
    r14 = t58;

    // 0x142503863: mov rdx, r9
    rdx = v4106;

    // 0x142503866: xor rdx, rax
    rdx = t59;

    // 0x142503869: imul rdx, rax
    rdx = t60;

    // 0x14250386d: mov rcx, rdx
    rcx = v4813;

    // 0x142503870: shr rcx, 0x3c
    rcx = t61;

    // 0x142503874: mov rdi, rdx
    rdi = v4813;

    // 0x142503877: shr rdi, 0x20
    rdi = t62;

    // 0x14250387b: shr rdi, cl
    rdi = t63;

    // 0x142503888: xor rcx, r14
    rcx = t64;

    // 0x14250388b: xor rdi, rdx
    rdi = t65;

    // 0x14250388e: imul rdi, rax
    rdi = t66;

    // 0x142503892: xor rdi, r8
    rdi = t67;

    // 0x14250389f: xor rax, rdi
    rax = t68;

    // 0x1425038a2: xor rsi, r8
    rsi = t69;

    // 0x1425038b6: add rdi, rsi
    rdi = t70;

    // 0x1425038bc: or rax, rcx
    rax = t71;

    // 0x1425038bf: sete r14b
    r14 = t72;

    // 0x1425038cd: xor r9, rax
    r9 = t73;

    // 0x1425038d0: imul r9, rax
    r9 = t74;

    // 0x1425038d4: mov rcx, r9
    rcx = v4931;

    // 0x1425038d7: shr rcx, 0x3c
    rcx = t75;

    // 0x1425038db: mov rdx, r9
    rdx = v4931;

    // 0x1425038de: shr rdx, 0x20
    rdx = t76;

    // 0x1425038e2: shr rdx, cl
    rdx = t77;

    // 0x1425038e5: xor rdx, r9
    rdx = t78;

    // 0x1425038e8: imul rdx, rax
    rdx = t79;

    // 0x1425038ec: xor rdx, r8
    rdx = t80;

    // 0x1425038fe: sete cl
    rcx = t81;

    // 0x142503901: mov rsi, rcx
    rsi = v4995;

    // 0x14250390e: mov r9, qword ptr [rbp - 0x10]
    r9 = v3602;

    // 0x142503912: mov rdx, r9
    rdx = v5001;

    // 0x142503915: xor rdx, rax
    rdx = v4999;

    // 0x14250391c: mov rcx, rdx
    rcx = v5012;

    // 0x142503923: mov r15, rdx
    r15 = v5012;

    // 0x14250392d: and esi, r14d
    rsi = t82;

    // 0x142503945: mov rdx, r9
    rdx = v5001;

    // 0x142503948: xor rdx, rax
    rdx = v5071;

    // 0x14250394f: mov rcx, rdx
    rcx = v5082;

    // 0x142503956: mov r8, rdx
    r8 = v5082;

    // 0x142503981: mov rdx, r9
    rdx = v5001;

    // 0x142503984: xor rdx, rax
    rdx = v5138;

    // 0x14250398b: mov rcx, rdx
    rcx = v5149;

    // 0x142503992: mov r15, rdx
    r15 = v5149;

    // 0x1425039bd: xor r9, rax
    r9 = v5205;

    // 0x1425039c4: mov rcx, r9
    rcx = v5214;

    // 0x1425039cb: mov rdx, r9
    rdx = v5214;

    // 0x1425039ef: imul rdi, rsi
    rdi = t83;

    // 0x1425039fd: mov rdx, r10
    rdx = v4552;

    // 0x142503a10: sub r8, rdi
    r8 = t84;

    // 0x142503a27: mov r9, rax
    r9 = v5346;

    // 0x142503a38: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2941;

    // 0x142503a3c: xor rsi, rax
    rsi = v5366;

    // 0x142503a43: mov rcx, rsi
    rcx = v5377;

    // 0x142503a4a: mov rdx, rsi
    rdx = v5377;

    // 0x142503a66: add r8, rdi
    r8 = v5277;

    // 0x142503a69: mov rcx, rdx
    rcx = v5417;

    // 0x142503a6c: sub rcx, r8
    rcx = t85;

    // 0x142503a79: add r15, rcx
    r15 = t86;

    // 0x142503a86: mov r13, qword ptr [rbp - 0x30]
    r13 = v2794;

    // 0x142503a8a: mov rdi, r13
    rdi = v5465;

    // 0x142503a8d: xor rdi, rsi
    rdi = v5463;

    // 0x142503a94: mov rcx, rdi
    rcx = v5476;

    // 0x142503a9b: mov rdx, rdi
    rdx = v5476;

    // 0x142503aa9: add r15, r8
    r15 = v5435;

    // 0x142503abd: mov r8, r13
    r8 = v5465;

    // 0x142503ac0: xor r8, rdi
    r8 = v5528;

    // 0x142503ac7: mov rcx, r8
    rcx = v5539;

    // 0x142503ace: mov rsi, r8
    rsi = v5539;

    // 0x142503aec: mov r8, r13
    r8 = v5465;

    // 0x142503aef: xor r8, rdi
    r8 = v5586;

    // 0x142503af6: mov rcx, r8
    rcx = v5597;

    // 0x142503afd: mov r10, r8
    r10 = v5597;

    // 0x142503b2e: mov r10, r12
    r10 = v4441;

    // 0x142503b3e: sub rdx, r15
    rdx = t87;

    // 0x142503b60: mov r8, r13
    r8 = v5465;

    // 0x142503b63: xor r8, rdi
    r8 = v5716;

    // 0x142503b6a: mov rcx, r8
    rcx = v5727;

    // 0x142503b71: mov r10, r8
    r10 = v5727;

    // 0x142503ba0: mov rax, rdi
    rax = v5790;

    // 0x142503bb1: mov r8, r13
    r8 = v5465;

    // 0x142503bb4: xor r8, rdi
    r8 = v5810;

    // 0x142503bbb: mov rcx, r8
    rcx = v5821;

    // 0x142503bc2: mov r10, r8
    r10 = v5821;

    // 0x142503bdd: mov rcx, r10
    rcx = v5861;

    // 0x142503be0: sub rcx, r15
    rcx = t88;

    // 0x142503be3: sub rcx, rdx
    rcx = v5881;

    // 0x142503bf0: add rsi, rcx
    rsi = t89;

    // 0x142503bfd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3576;

    // 0x142503c04: mov r11, r12
    r11 = v5909;

    // 0x142503c07: xor r11, r10
    r11 = t90;

    // 0x142503c0a: imul r11, r10
    r11 = t91;

    // 0x142503c0e: mov rcx, r11
    rcx = v5920;

    // 0x142503c11: shr rcx, 0x3c
    rcx = t92;

    // 0x142503c15: mov r8, r11
    r8 = v5920;

    // 0x142503c18: shr r8, 0x20
    r8 = t93;

    // 0x142503c1c: shr r8, cl
    r8 = t94;

    // 0x142503c29: mov r14, r12
    r14 = v5909;

    // 0x142503c2c: xor r14, rbx
    r14 = t95;

    // 0x142503c2f: imul r14, rbx
    r14 = t96;

    // 0x142503c33: mov rcx, r14
    rcx = v5960;

    // 0x142503c36: shr rcx, 0x3c
    rcx = t97;

    // 0x142503c3a: mov rdi, r14
    rdi = v5960;

    // 0x142503c3d: shr rdi, 0x20
    rdi = t98;

    // 0x142503c41: shr rdi, cl
    rdi = t99;

    // 0x142503c44: xor r8, r11
    r8 = t100;

    // 0x142503c47: imul r8, r10
    r8 = t101;

    // 0x142503c4b: xor rdi, r14
    rdi = t102;

    // 0x142503c4e: imul rdi, rbx
    rdi = t103;

    // 0x142503c52: xor r8, rdi
    r8 = t104;

    // 0x142503c5f: xor r10, r8
    r10 = t105;

    // 0x142503c6c: mov r11, r12
    r11 = v5909;

    // 0x142503c6f: xor r11, r8
    r11 = t106;

    // 0x142503c72: imul r11, r8
    r11 = t107;

    // 0x142503c76: mov rcx, r11
    rcx = v6038;

    // 0x142503c79: shr rcx, 0x3c
    rcx = t108;

    // 0x142503c7d: mov rbx, r11
    rbx = v6038;

    // 0x142503c80: shr rbx, 0x20
    rbx = t109;

    // 0x142503c84: shr rbx, cl
    rbx = t110;

    // 0x142503c87: xor rbx, r11
    rbx = t111;

    // 0x142503c8a: imul rbx, r8
    rbx = t112;

    // 0x142503c8e: xor rbx, rdi
    rbx = t113;

    // 0x142503c9b: xor rcx, rbx
    rcx = t114;

    // 0x142503ca2: mov r9, qword ptr [rbp - 8]
    r9 = v4093;

    // 0x142503ca9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3265;

    // 0x142503cb7: add r14, r15
    r14 = v5509;

    // 0x142503cc4: sub r8, r14
    r8 = t115;

    // 0x142503cd3: or rcx, r10
    rcx = t116;

    // 0x142503cd6: sete bl
    rbx = t117;

    // 0x142503ce6: mov r10, r12
    r10 = v5909;

    // 0x142503ce9: xor r10, r9
    r10 = t118;

    // 0x142503cec: imul r10, r9
    r10 = t119;

    // 0x142503cf0: mov rcx, r10
    rcx = v6175;

    // 0x142503cf3: shr rcx, 0x3c
    rcx = t120;

    // 0x142503cf7: mov r11, r10
    r11 = v6175;

    // 0x142503cfa: shr r11, 0x20
    r11 = t121;

    // 0x142503cfe: shr r11, cl
    r11 = t122;

    // 0x142503d01: xor r11, r10
    r11 = t123;

    // 0x142503d04: imul r11, r9
    r11 = t124;

    // 0x142503d08: xor r11, rdi
    r11 = t125;

    // 0x142503d1a: sete al
    rax = t126;

    // 0x142503d27: mov r10, r12
    r10 = v5909;

    // 0x142503d2a: xor r10, r9
    r10 = t127;

    // 0x142503d2d: imul r10, r9
    r10 = t128;

    // 0x142503d31: mov rcx, r10
    rcx = v6252;

    // 0x142503d34: shr rcx, 0x3c
    rcx = t129;

    // 0x142503d38: mov r11, r10
    r11 = v6252;

    // 0x142503d3b: shr r11, 0x20
    r11 = t130;

    // 0x142503d3f: shr r11, cl
    r11 = t131;

    // 0x142503d45: mov r12, rax
    r12 = v6239;

    // 0x142503d4f: xor r11, r10
    r11 = t132;

    // 0x142503d52: imul r11, r9
    r11 = t133;

    // 0x142503d56: xor r11, rdi
    r11 = t134;

    // 0x142503d60: mov rcx, r11
    rcx = v6314;

    // 0x142503d63: sub rcx, r15
    rcx = t135;

    // 0x142503d66: sub rcx, rdx
    rcx = v6334;

    // 0x142503d69: sub rcx, rsi
    rcx = v6342;

    // 0x142503d6c: sub rcx, r8
    rcx = v6350;

    // 0x142503d79: add rax, rcx
    rax = t136;

    // 0x142503d7c: add r14, qword ptr [rbp - 0xe8]
    r14 = t137;

    // 0x142503d83: add r14, r8
    r14 = v6376;

    // 0x142503d94: add r14, rcx
    r14 = t138;

    // 0x142503d97: add r14, rax
    r14 = v6398;

    // 0x142503da6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2794;

    // 0x142503daa: mov r9, rdx
    r9 = v6427;

    // 0x142503dc8: mov r14, rsi
    r14 = v6473;

    // 0x142503ddd: add r14, rax
    r14 = v6486;

    // 0x142503de7: mov r10, rbx
    r10 = v6509;

    // 0x142503dee: add r10, r14
    r10 = v6501;

    // 0x142503dfe: mov r8, r10
    r8 = v6522;

    // 0x142503e37: mov rcx, r8
    rcx = v6541;

    // 0x142503e48: mov rcx, r8
    rcx = v6541;

    // 0x142503e84: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3868;

    // 0x142503e8b: mov r15, qword ptr [rbp - 0x38]
    r15 = v3697;

    // 0x142503e8f: mov r13, qword ptr [rbp - 0x88]
    r13 = v3712;

    // 0x142503ea1: mov r11, qword ptr [rbp - 0x30]
    r11 = v2794;

    // 0x142503ec9: mov rax, qword ptr [rbp - 0x58]
    rax = v6627;

    // 0x142503ef0: mov rdx, r8
    rdx = v6541;

    // 0x142503f5c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3976;

    // 0x142503f60: mov r10, qword ptr [rax + rdi]
    r10 = v6757;

    // 0x142503f8d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3470;

    // 0x142503f94: sub rdi, rsi
    rdi = t139;

    // 0x142503f97: mov rdx, rdi
    rdx = v7155;

    // 0x142503f9a: mov r9, qword ptr [rbp - 0x70]
    r9 = v5042;

    // 0x142503f9e: imul rdx, r9
    rdx = t140;

    // 0x142503fa2: add rsi, rdx
    rsi = t141;

    // 0x142503fa5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3265;

    // 0x142503fb5: mov rax, r10
    rax = v7084;

    // 0x142503fbb: sub rax, rsi
    rax = t142;

    // 0x142503fc3: add rdx, rax
    rdx = v7167;

    // 0x142503fc6: sub rdi, rdx
    rdi = t143;

    // 0x142503fd6: mov r10, r8
    r10 = v7179;

    // 0x142503fe3: mov r8, qword ptr [rbp - 0x18]
    r8 = v3426;

    // 0x142503fed: mov rcx, r12
    rcx = v7258;

    // 0x142503ff0: and rcx, qword ptr [rbp - 0xe0]
    rcx = t144;

    // 0x142503ffe: sub rcx, rsi
    rcx = t145;

    // 0x142504001: lea rdx, [rsi + rax]
    rdx = v7171;

    // 0x142504005: sub rcx, rax
    rcx = v7286;

    // 0x142504008: mov rax, qword ptr [rbp - 0x60]
    rax = v5790;

    // 0x14250400c: or rax, qword ptr [rbp - 0x68]
    rax = v5683;

    // 0x142504014: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5346;

    // 0x142504018: or rsi, rax
    rsi = v7306;

    // 0x14250401f: mov rax, rdi
    rax = v7227;

    // 0x142504026: add rdx, rax
    rdx = v7294;

    // 0x142504029: sub rcx, rax
    rcx = v7296;

    // 0x14250402c: sub rdi, rax
    rdi = v7227;

    // 0x142504034: add rdx, rcx
    rdx = v7350;

    // 0x142504037: mov rax, rdi
    rax = v7366;

    // 0x14250403a: sub rax, rcx
    rax = v7386;

    // 0x142504042: add rax, rdx
    rax = v7378;

    // 0x14250405c: mov rsi, rax
    rsi = v7428;

    // 0x142504063: mov rax, qword ptr [rbp - 0xa8]
    rax = v3576;

    // 0x14250406a: mov ecx, eax
    rcx = t146;

    // 0x14250406c: mov r14, qword ptr [rbp - 0x90]
    r14 = v3563;

    // 0x142504073: and ecx, r14d
    rcx = t147;

    // 0x142504076: add ecx, ecx
    rcx = t148;

    // 0x142504078: lea edx, [rax + r14]
    rdx = t149;

    // 0x14250407c: mov rbx, rax
    rbx = v7449;

    // 0x14250407f: mov eax, edx
    rax = t149;

    // 0x142504081: sub edx, ecx
    rdx = t150;

    // 0x142504083: mov rcx, r14
    rcx = v7454;

    // 0x142504086: shr rcx, 0x18
    rcx = t151;

    // 0x14250408a: mov r10, rbx
    r10 = v7476;

    // 0x14250408d: shr r10, 0x18
    r10 = t152;

    // 0x142504091: and r10d, ecx
    r10 = t153;

    // 0x142504094: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3483;

    // 0x142504098: sub rcx, rsi
    rcx = t154;

    // 0x1425040a5: add rcx, rsi
    rcx = t155;

    // 0x1425040ac: imul r9, rcx
    r9 = t156;

    // 0x1425040b4: mov esi, ebx
    rsi = t157;

    // 0x1425040bb: and esi, ecx
    rsi = t158;

    // 0x1425040bd: and eax, ecx
    rax = t159;

    // 0x1425040bf: and edx, ecx
    rdx = t160;

    // 0x1425040c1: mov r8, r14
    r8 = v7454;

    // 0x1425040c4: shr r8, 0x19
    r8 = t161;

    // 0x1425040c8: mov rdi, rbx
    rdi = v7476;

    // 0x1425040cb: mov r9, rbx
    r9 = v7476;

    // 0x1425040ce: shr rdi, 0x19
    rdi = t162;

    // 0x1425040d2: mov r15d, edi
    r15 = t163;

    // 0x1425040d5: and r15d, ecx
    r15 = t164;

    // 0x1425040d8: add edi, r8d
    rdi = t165;

    // 0x1425040df: seta bl
    rbx = t166;

    // 0x1425040e7: seta r11b
    r11 = t167;

    // 0x1425040eb: add edi, ebx
    rdi = t168;

    // 0x1425040ed: mov esi, edi
    rsi = t168;

    // 0x1425040ef: sub edi, r10d
    rdi = t169;

    // 0x1425040f2: sub edi, r11d
    rdi = t170;

    // 0x1425040f5: mov r13d, edi
    r13 = t170;

    // 0x1425040f8: shl rdi, 0x19
    rdi = t171;

    // 0x1425040fc: or rdx, rdi
    rdx = t172;

    // 0x1425040ff: mov rcx, r9
    rcx = v7601;

    // 0x142504102: shr rcx, 0x31
    rcx = t173;

    // 0x142504106: mov rax, r14
    rax = v7454;

    // 0x142504109: shr rax, 0x31
    rax = t174;

    // 0x14250410d: and ecx, eax
    rcx = t175;

    // 0x142504114: and esi, eax
    rsi = t176;

    // 0x142504116: and r13d, eax
    r13 = t177;

    // 0x142504119: shr r9, 0x32
    r9 = t178;

    // 0x14250411d: shr r14, 0x32
    r14 = t179;

    // 0x142504126: seta al
    rax = t180;

    // 0x142504129: add r8d, ebx
    r8 = t181;

    // 0x142504136: sete r15b
    r15 = t182;

    // 0x14250413a: and r15d, ebx
    r15 = t183;

    // 0x14250413d: or r15d, eax
    r15 = t184;

    // 0x142504145: seta al
    rax = t185;

    // 0x142504148: add r10d, r11d
    r10 = t186;

    // 0x14250414b: neg r10d
    r10 = t187;

    // 0x142504157: sete sil
    rsi = t188;

    // 0x14250415b: and esi, r11d
    rsi = t189;

    // 0x14250415e: or esi, eax
    rsi = t190;

    // 0x142504160: add esi, ecx
    rsi = t191;

    // 0x142504162: add r14d, r9d
    r14 = t192;

    // 0x142504165: add r14d, r15d
    r14 = t193;

    // 0x142504168: sub r14d, esi
    r14 = t194;

    // 0x14250416b: shl r14, 0x32
    r14 = t195;

    // 0x142504179: and rdx, rax
    rdx = t196;

    // 0x14250417c: add rdx, r14
    rdx = t197;

    // 0x14250417f: mov rax, qword ptr [rbp - 0xd8]
    rax = v3496;

    // 0x142504186: mov r10, qword ptr [rbp - 0x78]
    r10 = v7428;

    // 0x14250419a: mov r9, qword ptr [rbp - 0x18]
    r9 = v7546;

    // 0x1425041a1: sub rsi, r9
    rsi = t198;

    // 0x1425041a4: add rdx, rsi
    rdx = t199;

    // 0x1425041a7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5296;

    // 0x1425041af: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3265;

    // 0x1425041c5: mov r8, qword ptr [rbp - 0x48]
    r8 = v7527;

    // 0x1425041c9: sub r8, r9
    r8 = t200;

    // 0x1425041cc: sub r8, rdx
    r8 = v8036;

    // 0x1425041cf: add r12, rsi
    r12 = t201;

    // 0x1425041df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7326;

    // 0x1425041e7: sub r12, rcx
    r12 = v8052;

    // 0x1425041ea: sub r12, rdx
    r12 = v8076;

    // 0x1425041ed: add r9, rsi
    r9 = t202;

    // 0x1425041f0: add r9, rdx
    r9 = v8092;

    // 0x1425041f3: sub r8, rcx
    r8 = v8044;

    // 0x1425041f6: add r9, rcx
    r9 = v8100;

    // 0x1425041f9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6131;

    // 0x142504201: sub r8, r12
    r8 = v8108;

    // 0x142504204: add r9, r12
    r9 = v8116;

    // 0x142504207: mov rdx, qword ptr [rbp - 8]
    rdx = v6285;

    // 0x14250420f: add r9, r8
    r9 = v8138;

    // 0x142504216: mov r14, qword ptr [rbp - 0x70]
    r14 = v5042;

    // 0x14250421a: mov r8, r14
    r8 = v8171;

    // 0x14250421d: or r8, rcx
    r8 = v8173;

    // 0x142504220: or r8, rdi
    r8 = v8175;

    // 0x142504223: or r8, qword ptr [rbp - 0x40]
    r8 = v8182;

    // 0x142504227: or r8, rdx
    r8 = v8189;

    // 0x14250422a: or r8, qword ptr [rbp - 0x28]
    r8 = v8196;

    // 0x14250422e: imul r8, rax
    r8 = t203;

    // 0x142504232: add r8, rsi
    r8 = t204;

    // 0x142504239: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6627;

    // 0x142504249: mov rax, qword ptr [rbp - 0x108]
    rax = v6661;

    // 0x14250425d: mov rax, qword ptr [rbp - 0x118]
    rax = v6570;

    // 0x142504266: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6522;

    // 0x142504298: mov r9, qword ptr [rbp - 0x100]
    r9 = v6618;

    // 0x1425042fe: or rax, rdi
    rax = v8486;

    // 0x142504301: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7084;

    // 0x142504307: mov r12, qword ptr [rbp - 0x140]
    r12 = v3509;

    // 0x14250430e: or esi, r12d
    rsi = t205;

    // 0x142504311: lea edx, [rcx + r12]
    rdx = t206;

    // 0x142504315: mov r11d, edx
    r11 = t206;

    // 0x142504318: sub edx, esi
    rdx = t207;

    // 0x14250431a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3524;

    // 0x14250431e: sub rsi, rax
    rsi = t208;

    // 0x142504325: imul rsi, r14
    rsi = t209;

    // 0x142504329: add rax, rsi
    rax = t210;

    // 0x142504335: and r11d, edi
    r11 = t211;

    // 0x142504338: and edx, edi
    rdx = t212;

    // 0x14250433a: mov r8, rcx
    r8 = v8500;

    // 0x14250434d: mov rdi, r12
    rdi = v8504;

    // 0x142504350: shr rdi, 0x19
    rdi = t213;

    // 0x142504354: lea r14d, [r8 + rdi]
    r14 = t214;

    // 0x142504358: or r8d, edi
    r8 = t215;

    // 0x142504361: seta r9b
    r9 = t216;

    // 0x14250436a: seta bl
    rbx = t217;

    // 0x14250436d: add r14d, r9d
    r14 = t218;

    // 0x142504370: mov r11d, r14d
    r11 = t218;

    // 0x142504373: and r11d, r13d
    r11 = t219;

    // 0x142504376: sub r14d, r8d
    r14 = t220;

    // 0x142504379: sub r14d, ebx
    r14 = t221;

    // 0x14250437c: and r13d, r14d
    r13 = t222;

    // 0x14250437f: shl r14, 0x19
    r14 = t223;

    // 0x142504383: or rdx, r14
    rdx = t224;

    // 0x14250438a: shr r12, 0x32
    r12 = t225;

    // 0x142504391: or r14d, r12d
    r14 = t226;

    // 0x14250439a: seta r15b
    r15 = t227;

    // 0x14250439e: add edi, r9d
    rdi = t228;

    // 0x1425043aa: sete r10b
    r10 = t229;

    // 0x1425043ae: and r10d, r9d
    r10 = t230;

    // 0x1425043b1: or r10d, r15d
    r10 = t231;

    // 0x1425043b9: seta dil
    rdi = t232;

    // 0x1425043bd: add r8d, ebx
    r8 = t233;

    // 0x1425043c0: neg r8d
    r8 = t234;

    // 0x1425043cd: sete r9b
    r9 = t235;

    // 0x1425043d1: and r9d, ebx
    r9 = t236;

    // 0x1425043d4: or r9d, edi
    r9 = t237;

    // 0x1425043d7: add r9d, r14d
    r9 = t238;

    // 0x1425043da: add ecx, r12d
    rcx = t239;

    // 0x1425043dd: add ecx, r10d
    rcx = t240;

    // 0x1425043e0: sub ecx, r9d
    rcx = t241;

    // 0x1425043ed: and rdx, rdi
    rdx = t242;

    // 0x1425043f0: shl rcx, 0x32
    rcx = t243;

    // 0x1425043f4: sub rdx, rax
    rdx = t244;

    // 0x1425043f7: add rdx, rcx
    rdx = t245;

    // 0x1425043ff: add rsi, rdx
    rsi = v8549;

    // 0x142504402: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8530;

    // 0x142504406: sub rcx, rsi
    rcx = t246;

    // 0x142504409: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3550;

    // 0x142504410: sub rsi, rax
    rsi = t247;

    // 0x142504413: add rax, rdx
    rax = v8553;

    // 0x142504416: sub rsi, rdx
    rsi = v8962;

    // 0x142504419: mov rdx, rcx
    rdx = v8952;

    // 0x142504421: add rax, rdx
    rax = v8970;

    // 0x142504424: sub rsi, rdx
    rsi = v8978;

    // 0x142504427: sub rcx, rdx
    rcx = v8952;

    // 0x14250442a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6131;

    // 0x142504432: add rax, rsi
    rax = v8992;

    // 0x142504435: sub rcx, rsi
    rcx = v9008;

    // 0x142504438: mov rsi, qword ptr [rbp - 8]
    rsi = v6285;

    // 0x142504440: add rcx, rax
    rcx = v9022;

    // 0x142504447: mov al, byte ptr [rbp - 0x90]
    rax = t248;

    // 0x14250444d: not al
    rax = t249;

    // 0x14250444f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3868;

    // 0x142504456: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2794;

    // 0x142504463: mov r15, qword ptr [rbp - 0x170]
    r15 = v3359;

    // 0x14250446a: or r15, rax
    r15 = v9088;

    // 0x14250446d: or r15, rdi
    r15 = v9090;

    // 0x142504470: or r15, rsi
    r15 = v9097;

    // 0x142504473: or r15, qword ptr [rbp - 0x40]
    r15 = v9104;

    // 0x142504477: or r15, qword ptr [rbp - 0x28]
    r15 = v9111;

    // 0x14250447b: imul rdx, r15
    rdx = v9071;

    // 0x142504486: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4063;

    // 0x14250448d: or rdx, rax
    rdx = v9148;

    // 0x142504490: mov rax, qword ptr [rbp - 0xe0]
    rax = v3537;

    // 0x142504497: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7268;

    // 0x14250449e: sub rax, rcx
    rax = t250;

    // 0x1425044a1: or rdx, rsi
    rdx = v9150;

    // 0x1425044a4: imul rdx, rax
    rdx = v9161;

    // 0x1425044a8: add rdx, rcx
    rdx = t251;

    // 0x1425044b2: imul r15, qword ptr [rbp - 0x178]
    r15 = v3438;

    // 0x1425044ba: add r15, qword ptr [rbp - 0x168]
    r15 = t252;

    // 0x1425044c1: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3576;

    // 0x1425044c8: mov edx, r14d
    rdx = t253;

    // 0x1425044d0: and edx, ecx
    rdx = t254;

    // 0x1425044d2: mov eax, r14d
    rax = t255;

    // 0x1425044d5: and eax, 0x82b2a
    rax = t256;

    // 0x1425044da: add eax, eax
    rax = t257;

    // 0x1425044dc: lea r9d, [r14 + 0x282b2a]
    r9 = t258;

    // 0x1425044e3: and r9d, ecx
    r9 = t259;

    // 0x1425044e6: neg eax
    rax = t260;

    // 0x1425044e8: add eax, r14d
    rax = t261;

    // 0x1425044eb: add eax, 0x282b2a
    rax = t262;

    // 0x1425044f0: and eax, ecx
    rax = t263;

    // 0x1425044f2: mov rsi, r14
    rsi = v9211;

    // 0x1425044f5: shr rsi, 0x16
    rsi = t264;

    // 0x1425044f9: mov ebx, esi
    rbx = t265;

    // 0x1425044fb: and ebx, ecx
    rbx = t266;

    // 0x142504503: mov rdi, r14
    rdi = v9211;

    // 0x142504506: shr rdi, 0x15
    rdi = t267;

    // 0x14250450a: and edi, 0x1a6cc5
    rdi = t268;

    // 0x142504516: seta r8b
    r8 = t269;

    // 0x142504527: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4311;

    // 0x14250452e: mov rdx, qword ptr [rdx + rcx]
    rdx = v6757;

    // 0x142504532: adc esi, 0x2d3662
    rsi = t270;

    // 0x142504538: mov r9d, esi
    r9 = t270;

    // 0x14250453b: sub r9d, edi
    r9 = t271;

    // 0x14250453e: sub r9d, r8d
    r9 = t272;

    // 0x142504541: mov r10d, r9d
    r10 = t272;

    // 0x142504544: shl r9, 0x16
    r9 = t273;

    // 0x142504548: or rax, r9
    rax = t274;

    // 0x14250454b: and r10d, r11d
    r10 = t275;

    // 0x14250454e: and esi, r11d
    rsi = t276;

    // 0x142504551: mov r9, r14
    r9 = v9211;

    // 0x142504554: shr r9, 0x2c
    r9 = t277;

    // 0x142504558: shr r14, 0x2b
    r14 = t278;

    // 0x14250455c: and r14d, 0xe6371
    r14 = t279;

    // 0x142504569: seta r11b
    r11 = t280;

    // 0x142504577: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4493;

    // 0x14250457e: mov r12, qword ptr [rbp - 0x138]
    r12 = v4661;

    // 0x142504589: add edi, r8d
    rdi = t281;

    // 0x14250458c: neg edi
    rdi = t282;

    // 0x142504597: sete r10b
    r10 = t283;

    // 0x14250459b: and r10d, r8d
    r10 = t284;

    // 0x14250459e: or r10d, r11d
    r10 = t285;

    // 0x1425045a1: add r10d, r14d
    r10 = t286;

    // 0x1425045a6: adc r9d, 0
    r9 = t287;

    // 0x1425045aa: sub r9d, r10d
    r9 = t288;

    // 0x1425045b7: and rax, rcx
    rax = t289;

    // 0x1425045ba: add r9d, 0xf31b8
    r9 = t290;

    // 0x1425045c1: shl r9, 0x2c
    r9 = t291;

    // 0x1425045c5: or rax, r9
    rax = t292;

    // 0x1425045c8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3589;

    // 0x1425045cf: sub rdi, rax
    rdi = t293;

    // 0x1425045d2: mov rsi, rdi
    rsi = v9600;

    // 0x1425045d5: imul rsi, qword ptr [rbp - 0x70]
    rsi = t294;

    // 0x1425045da: add rax, rsi
    rax = t295;

    // 0x1425045dd: mov r8, rdx
    r8 = v9360;

    // 0x1425045e0: sub r8, rax
    r8 = t296;

    // 0x1425045e8: add rsi, r8
    rsi = v9610;

    // 0x1425045eb: sub rdi, rsi
    rdi = t297;

    // 0x1425045f5: mov r13, qword ptr [rbp - 0x38]
    r13 = v7326;

    // 0x1425045fd: lea rsi, [rax + r8]
    rsi = v9614;

    // 0x142504601: add rsi, r13
    rsi = v9669;

    // 0x142504604: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3496;

    // 0x14250461d: mov r14, rdi
    r14 = v9679;

    // 0x142504620: mov r12, rdi
    r12 = v9679;

    // 0x14250462c: mov r10, rdx
    r10 = v9360;

    // 0x14250465c: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x142504663: mov rbx, qword ptr [rbp - 0x120]
    rbx = v6406;

    // 0x14250466e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7400;

    // 0x14250467a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8152;

    // 0x142504683: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8214;

    // 0x14250468c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9044;

    // 0x142504698: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9129;

    // 0x1425046a4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9180;

    // 0x1425046df: sub r9, rax
    r9 = t298;

    // 0x1425046e6: add r9, rcx
    r9 = t299;

    // 0x1425046e9: sub r9, r8
    r9 = v9989;

    // 0x1425046ec: sub r9, r13
    r9 = v9997;

    // 0x1425046ef: mov rax, qword ptr [rbp - 0xc0]
    rax = v9644;

    // 0x1425046f6: sub rax, r13
    rax = v10013;

    // 0x1425046f9: mov r10, qword ptr [rbp - 0x20]
    r10 = v6131;

    // 0x142504701: add rsi, r9
    rsi = v9671;

    // 0x142504704: sub rax, r9
    rax = v10015;

    // 0x142504707: mov r11, qword ptr [rbp - 8]
    r11 = v6285;

    // 0x14250470f: add rax, rsi
    rax = v10029;

    // 0x14250471a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4878;

    // 0x142504721: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5417;

    // 0x142504728: sub rdx, rcx
    rdx = t300;

    // 0x142504735: add rax, rdx
    rax = t301;

    // 0x142504738: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5346;

    // 0x142504740: add rax, rcx
    rax = v10070;

    // 0x14250474d: sub rcx, rax
    rcx = t302;

    // 0x142504755: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5861;

    // 0x14250475c: sub rdx, rax
    rdx = t303;

    // 0x14250475f: sub rdx, rcx
    rdx = v10122;

    // 0x142504762: mov rsi, rdx
    rsi = v10130;

    // 0x14250476f: add rdx, rsi
    rdx = t304;

    // 0x142504777: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6314;

    // 0x14250477e: sub rsi, rax
    rsi = t305;

    // 0x142504781: sub rsi, rcx
    rsi = v10156;

    // 0x142504784: sub rsi, rdx
    rsi = v10164;

    // 0x142504787: mov r8, rsi
    r8 = v10172;

    // 0x142504794: add rsi, r8
    rsi = t306;

    // 0x142504797: add rax, qword ptr [rbp - 0xe8]
    rax = t307;

    // 0x14250479e: add rax, rcx
    rax = v10192;

    // 0x1425047a1: add rax, rdx
    rax = v10200;

    // 0x1425047ae: add rcx, rax
    rcx = t308;

    // 0x1425047b5: add rcx, rsi
    rcx = v10218;

    // 0x1425047ca: mov r9, qword ptr [rbp - 0x70]
    r9 = v5042;

    // 0x1425047ce: imul rax, r9
    rax = t309;

    // 0x1425047dc: add rcx, rax
    rcx = t310;

    // 0x1425047e4: sub rax, rcx
    rax = v10253;

    // 0x1425047f1: add rdx, rax
    rdx = t311;

    // 0x1425047f4: add rdx, 0x65ad7
    rdx = t312;

    // 0x1425047ff: sub rax, rdx
    rax = v10271;

    // 0x14250480c: add rsi, rax
    rsi = t313;

    // 0x142504814: sub rax, rsi
    rax = v10301;

    // 0x142504821: add rdi, rax
    rdi = t314;

    // 0x142504832: imul r9, r8
    r9 = t315;

    // 0x142504836: sub rax, rdi
    rax = v10323;

    // 0x142504839: add rax, r8
    rax = t316;

    // 0x142504840: add r9, qword ptr [rbp - 0x180]
    r9 = t317;

    // 0x142504847: add r9, rcx
    r9 = v10371;

    // 0x14250484a: add r9, rdx
    r9 = v10379;

    // 0x14250484d: add r9, rsi
    r9 = v10387;

    // 0x142504850: add r9, rdi
    r9 = v10395;

    // 0x142504853: add r9, rax
    r9 = v10403;

    // 0x142504860: add rax, r9
    rax = t318;

    // 0x142504863: add rax, rbx
    rax = t319;

    // 0x14250486d: pop rbp
    rbp = v2057;

    // 0x1404089a4: mov rsp, r12
    rsp = v9821;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9836;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9849;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9862;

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
    r9 = v9875;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9888;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9901;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9203;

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
    rdx = v10051;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v10469;

    // 0x14000b5b6: mov rax, rcx
    rax = v10463;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v10519;

    // 0x14000b5c6: imul r10, r8
    r10 = t320;

    // 0x14000b5ca: mov rbx, r10
    rbx = v10605;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t321;

    // 0x14000b5d1: mov rcx, r10
    rcx = v10605;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t322;

    // 0x14000b5d8: shr rbx, cl
    rbx = t323;

    // 0x14000b5e5: xor rbx, r10
    rbx = t324;

    // 0x14000b5e8: imul rbx, r8
    rbx = t325;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t326;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t327;

    // 0x14000b5f3: or rax, r9
    rax = t328;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t329;

    // 0x14000b61a: xor rdi, rdx
    rdi = t330;

    // 0x14000b61d: xor rdi, rax
    rdi = t331;

    // 0x14000b620: imul rbx, rcx
    rbx = t332;

    // 0x14000b62b: sub rax, rbx
    rax = t333;

    // 0x14000b62e: mov rcx, rdi
    rcx = v10696;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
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
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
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
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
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
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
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
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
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

    // 0x1403cda6a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142966c41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142966c52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142503208: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142503223: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x14250322c: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t418;

    // 0x142503234: and edi, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x14250323c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142503246: cmp edi, eax
    *(bytes<0>*)<sym> = t427;

    // 0x14250324b: add ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x14250325d: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t429;

    // 0x142503266: and eax, edx
    *(bytes<0>*)<sym> = t430;

    // 0x142503268: add eax, esi
    *(bytes<0>*)<sym> = t431;

    // 0x1425032f0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x142503330: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3000;

    // 0x142503386: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425033a7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x473f9aabc3282dac;

    // 0x1425033b0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3297;

    // 0x1425033c0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf1cb3a9a5ba071c6;

    // 0x1425033c6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3329;

    // 0x1425033d6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf1cb3a9a5ba071c5;

    // 0x1425033df: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3359;

    // 0x142503431: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t432;
    *(uint8_t*)0x7fff001fecbe = t433;
    *(uint8_t*)0x7fff001fecbd = t434;
    *(uint8_t*)0x7fff001fecbc = t435;
    *(uint8_t*)0x7fff001fecbb = t436;
    *(uint8_t*)0x7fff001fecba = t437;
    *(uint8_t*)0x7fff001fecb9 = t438;
    *(uint64_t*)0x7fff001fecb8 = v3438;

    // 0x14250343c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0xdf;
    *(uint8_t*)0x7fff001fed4d = 0xc9;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0xea;
    *(uint8_t*)0x7fff001fed4a = 0x1d;
    *(uint8_t*)0x7fff001fed49 = 0x26;
    *(uint64_t*)0x7fff001fed48 = v3457;

    // 0x142503448: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t439;
    *(uint8_t*)0x7fff001fed86 = t440;
    *(uint8_t*)0x7fff001fed85 = t441;
    *(uint8_t*)0x7fff001fed84 = t442;
    *(uint8_t*)0x7fff001fed83 = t443;
    *(uint8_t*)0x7fff001fed82 = t444;
    *(uint8_t*)0x7fff001fed81 = t445;
    *(uint64_t*)0x7fff001fed80 = v3470;

    // 0x142503454: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t446;
    *(uint8_t*)0x7fff001fedee = t447;
    *(uint8_t*)0x7fff001feded = t448;
    *(uint8_t*)0x7fff001fedec = t449;
    *(uint8_t*)0x7fff001fedeb = t450;
    *(uint8_t*)0x7fff001fedea = t451;
    *(uint8_t*)0x7fff001fede9 = t452;
    *(uint64_t*)0x7fff001fede8 = v3483;

    // 0x14250345d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3496;

    // 0x142503469: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t453;
    *(uint8_t*)0x7fff001fecf6 = t454;
    *(uint8_t*)0x7fff001fecf5 = t455;
    *(uint8_t*)0x7fff001fecf4 = t456;
    *(uint8_t*)0x7fff001fecf3 = t457;
    *(uint8_t*)0x7fff001fecf2 = t458;
    *(uint8_t*)0x7fff001fecf1 = t459;
    *(uint64_t*)0x7fff001fecf0 = v3509;

    // 0x142503480: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t460;
    *(uint8_t*)0x7fff001fede6 = t461;
    *(uint8_t*)0x7fff001fede5 = t462;
    *(uint8_t*)0x7fff001fede4 = t463;
    *(uint8_t*)0x7fff001fede3 = t464;
    *(uint8_t*)0x7fff001fede2 = t465;
    *(uint8_t*)0x7fff001fede1 = t466;
    *(uint64_t*)0x7fff001fede0 = v3524;

    // 0x14250348c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t467;
    *(uint8_t*)0x7fff001fed56 = t468;
    *(uint8_t*)0x7fff001fed55 = t469;
    *(uint8_t*)0x7fff001fed54 = t470;
    *(uint8_t*)0x7fff001fed53 = t471;
    *(uint8_t*)0x7fff001fed52 = t472;
    *(uint8_t*)0x7fff001fed51 = t473;
    *(uint64_t*)0x7fff001fed50 = v3537;

    // 0x14250349b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t474;
    *(uint8_t*)0x7fff001fecd6 = t475;
    *(uint8_t*)0x7fff001fecd5 = t476;
    *(uint8_t*)0x7fff001fecd4 = t477;
    *(uint8_t*)0x7fff001fecd3 = t478;
    *(uint8_t*)0x7fff001fecd2 = t479;
    *(uint8_t*)0x7fff001fecd1 = t480;
    *(uint64_t*)0x7fff001fecd0 = v3550;

    // 0x1425034aa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t481;
    *(uint8_t*)0x7fff001feda6 = t482;
    *(uint8_t*)0x7fff001feda5 = t483;
    *(uint8_t*)0x7fff001feda4 = t484;
    *(uint8_t*)0x7fff001feda3 = t485;
    *(uint8_t*)0x7fff001feda2 = t486;
    *(uint8_t*)0x7fff001feda1 = t487;
    *(uint64_t*)0x7fff001feda0 = v3563;

    // 0x1425034b9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t488;
    *(uint8_t*)0x7fff001fed8e = t489;
    *(uint8_t*)0x7fff001fed8d = t490;
    *(uint8_t*)0x7fff001fed8c = t491;
    *(uint8_t*)0x7fff001fed8b = t492;
    *(uint8_t*)0x7fff001fed8a = t493;
    *(uint8_t*)0x7fff001fed89 = t494;
    *(uint64_t*)0x7fff001fed88 = v3576;

    // 0x1425034c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t495;
    *(uint8_t*)0x7fff001fed76 = t496;
    *(uint8_t*)0x7fff001fed75 = t497;
    *(uint8_t*)0x7fff001fed74 = t498;
    *(uint8_t*)0x7fff001fed73 = t499;
    *(uint8_t*)0x7fff001fed72 = t500;
    *(uint8_t*)0x7fff001fed71 = t501;
    *(uint64_t*)0x7fff001fed70 = v3589;

    // 0x1425034e3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x6e;
    *(uint8_t*)0x7fff001fecce = 0xca;
    *(uint8_t*)0x7fff001feccd = 0x4e;
    *(uint8_t*)0x7fff001feccc = 0x5;
    *(uint8_t*)0x7fff001feccb = 0x6c;
    *(uint8_t*)0x7fff001fecca = 0x78;
    *(uint8_t*)0x7fff001fecc9 = 0x1c;
    *(uint64_t*)0x7fff001fecc8 = v3614;

    // 0x1425034ea: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x1425034f7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3426;

    // 0x142503513: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3697;

    // 0x14250351a: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3712;

    // 0x142503538: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3602;

    // 0x142503546: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x1e44ac4;

    // 0x142503564: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x17829d;

    // 0x142503587: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xb3;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x2f;
    *(uint8_t*)0x7fff001fed64 = 0x5;
    *(uint8_t*)0x7fff001fed63 = 0x3b;
    *(uint8_t*)0x7fff001fed62 = 0xe4;
    *(uint8_t*)0x7fff001fed61 = 0x4a;
    *(uint64_t*)0x7fff001fed60 = v3868;

    // 0x1425035b2: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v3269;

    // 0x1425035d3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3976;

    // 0x14250360e: cmp r11, r9
    *(bytes<0>*)<sym> = 0x23730fbe6f4bddc9;

    // 0x142503614: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4063;

    // 0x142503627: cmp r11, r15
    *(bytes<0>*)<sym> = 0x23730fbe6f4bddca;

    // 0x14250362d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4093;

    // 0x142503635: lea r15d, [r9 + 0x30]
    *(bytes<0>*)<sym> = t502;

    // 0x14250363e: and r15d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x14250364a: cmp r15d, 0x30
    *(bytes<0>*)<sym> = t504;

    // 0x142503651: add ebx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x142503666: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t506;

    // 0x14250366f: and eax, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x142503671: add eax, r13d
    *(bytes<0>*)<sym> = t508;

    // 0x142503694: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3895;

    // 0x1425036af: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xd9;
    *(uint8_t*)0x7fff001fecde = 0xa5;
    *(uint8_t*)0x7fff001fecdd = 0x34;
    *(uint8_t*)0x7fff001fecdc = 0x6a;
    *(uint8_t*)0x7fff001fecdb = 0x56;
    *(uint8_t*)0x7fff001fecda = 0xfd;
    *(uint8_t*)0x7fff001fecd9 = 0x49;
    *(uint64_t*)0x7fff001fecd8 = v4311;

    // 0x142503753: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xa6;
    *(uint8_t*)0x7fff001fecee = 0x7e;
    *(uint8_t*)0x7fff001feced = 0x75;
    *(uint8_t*)0x7fff001fecec = 0x85;
    *(uint8_t*)0x7fff001feceb = 0x2d;
    *(uint8_t*)0x7fff001fecea = 0x34;
    *(uint8_t*)0x7fff001fece9 = 0x48;
    *(uint64_t*)0x7fff001fece8 = v4493;

    // 0x1425037ed: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xb5;
    *(uint64_t*)0x7fff001fecf8 = v4661;

    // 0x1425038a5: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t509;
    *(uint8_t*)0x7fff001fece6 = t510;
    *(uint8_t*)0x7fff001fece5 = t511;
    *(uint8_t*)0x7fff001fece4 = t512;
    *(uint8_t*)0x7fff001fece3 = t513;
    *(uint8_t*)0x7fff001fece2 = t514;
    *(uint8_t*)0x7fff001fece1 = t515;
    *(uint64_t*)0x7fff001fece0 = v4878;

    // 0x1425038fb: cmp rdx, rax
    *(bytes<0>*)<sym> = t516;

    // 0x14250392d: and esi, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x142503930: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t518;
    *(uint8_t*)0x7fff001fedc6 = t519;
    *(uint8_t*)0x7fff001fedc5 = t520;
    *(uint8_t*)0x7fff001fedc4 = t521;
    *(uint8_t*)0x7fff001fedc3 = t522;
    *(uint8_t*)0x7fff001fedc2 = t523;
    *(uint8_t*)0x7fff001fedc1 = t524;
    *(uint64_t*)0x7fff001fedc0 = v5042;

    // 0x1425039f3: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x18;
    *(uint8_t*)0x7fff001fed96 = 0xa0;
    *(uint8_t*)0x7fff001fed95 = 0x83;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0x1a;
    *(uint8_t*)0x7fff001fed92 = 0x61;
    *(uint8_t*)0x7fff001fed91 = 0x5b;
    *(uint64_t*)0x7fff001fed90 = v3265;

    // 0x142503a02: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5296;

    // 0x142503a2a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5346;

    // 0x142503a5f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xb5;
    *(uint8_t*)0x7fff001fed9e = 0xf7;
    *(uint8_t*)0x7fff001fed9d = 0x8d;
    *(uint8_t*)0x7fff001fed9c = 0xc8;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x9c;
    *(uint8_t*)0x7fff001fed99 = 0x47;
    *(uint64_t*)0x7fff001fed98 = v5417;

    // 0x142503b45: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5683;

    // 0x142503b8f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb4ba13fcdff4b4d;

    // 0x142503ba3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5790;

    // 0x142503bd6: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x3;
    *(uint8_t*)0x7fff001fed06 = 0x79;
    *(uint8_t*)0x7fff001fed05 = 0xd8;
    *(uint8_t*)0x7fff001fed04 = 0xfe;
    *(uint8_t*)0x7fff001fed03 = 0x3c;
    *(uint8_t*)0x7fff001fed02 = 0x32;
    *(uint8_t*)0x7fff001fed01 = 0xc6;
    *(uint64_t*)0x7fff001fed00 = v5861;

    // 0x142503ccb: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6131;

    // 0x142503d17: cmp r11, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x142503d4b: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6285;

    // 0x142503d59: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t526;
    *(uint8_t*)0x7fff001fed0e = t527;
    *(uint8_t*)0x7fff001fed0d = t528;
    *(uint8_t*)0x7fff001fed0c = t529;
    *(uint8_t*)0x7fff001fed0b = t530;
    *(uint8_t*)0x7fff001fed0a = t531;
    *(uint8_t*)0x7fff001fed09 = t532;
    *(uint64_t*)0x7fff001fed08 = v6314;

    // 0x142503d9a: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t533;
    *(uint8_t*)0x7fff001fed16 = t534;
    *(uint8_t*)0x7fff001fed15 = t535;
    *(uint8_t*)0x7fff001fed14 = t536;
    *(uint8_t*)0x7fff001fed13 = t537;
    *(uint8_t*)0x7fff001fed12 = t538;
    *(uint8_t*)0x7fff001fed11 = t539;
    *(uint64_t*)0x7fff001fed10 = v6406;

    // 0x142503dd6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6486;

    // 0x142503e1e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6570;

    // 0x142503e28: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6522;

    // 0x142503e3e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6627;

    // 0x142503e45: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142503e4f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6661;

    // 0x142503e65: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xfff3785e;

    // 0x142503e6c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6716;

    // 0x142503e76: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142503e79: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0xc;
    *(uint8_t*)0x7fff001fed31 = 0x87;
    *(uint64_t*)0x7fff001fed30 = v6618;

    // 0x142503e96: mov qword ptr [r15 + r13], r11
    *(uint8_t*)0x7fff001fec9f = 0xb3;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x2f;
    *(uint8_t*)0x7fff001fec9c = 0x5;
    *(uint8_t*)0x7fff001fec9b = 0x3b;
    *(uint8_t*)0x7fff001fec9a = 0xe4;
    *(uint8_t*)0x7fff001fec99 = 0x4a;
    *(uint64_t*)0x7fff001fec98 = v6757;

    // 0x142503efa: cmp qword ptr [rbp - 0xf0], r14
    *(bytes<0>*)<sym> = v6486;

    // 0x142503f05: cmp r8, r14
    *(bytes<0>*)<sym> = v6541;

    // 0x142503f23: mov dword ptr [rbp - 0xc4], r12d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x142503f32: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142503f41: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142503f4f: cmp eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x320e5e;

    // 0x142503f64: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xb3;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x3b;
    *(uint8_t*)0x7fff001fedb2 = 0xe4;
    *(uint8_t*)0x7fff001fedb1 = 0x4a;
    *(uint64_t*)0x7fff001fedb0 = v7084;

    // 0x142503ff7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t540;
    *(uint8_t*)0x7fff001fedae = t541;
    *(uint8_t*)0x7fff001fedad = t542;
    *(uint8_t*)0x7fff001fedac = t543;
    *(uint8_t*)0x7fff001fedab = t544;
    *(uint8_t*)0x7fff001fedaa = t545;
    *(uint8_t*)0x7fff001feda9 = t546;
    *(uint64_t*)0x7fff001feda8 = v7268;

    // 0x142504010: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7306;

    // 0x14250401b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7326;

    // 0x142504045: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint8_t*)0x7fff001fed83 = t551;
    *(uint8_t*)0x7fff001fed82 = t552;
    *(uint8_t*)0x7fff001fed81 = t553;
    *(uint64_t*)0x7fff001fed80 = v7400;

    // 0x14250405f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xf4;
    *(uint8_t*)0x7fff001fedbe = 0x65;
    *(uint8_t*)0x7fff001fedbd = 0xb8;
    *(uint8_t*)0x7fff001fedbc = 0x79;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0xbf;
    *(uint8_t*)0x7fff001fedb9 = 0x35;
    *(uint64_t*)0x7fff001fedb8 = v7428;

    // 0x14250406a: mov ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x142504073: and ecx, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x142504076: add ecx, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x142504078: lea edx, [rax + r14]
    *(bytes<0>*)<sym> = t557;

    // 0x142504081: sub edx, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x142504091: and r10d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x1425040a8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t560;
    *(uint8_t*)0x7fff001fedee = t561;
    *(uint8_t*)0x7fff001feded = t562;
    *(uint8_t*)0x7fff001fedec = t563;
    *(uint8_t*)0x7fff001fedeb = t564;
    *(uint8_t*)0x7fff001fedea = t565;
    *(uint8_t*)0x7fff001fede9 = t566;
    *(uint64_t*)0x7fff001fede8 = v7527;

    // 0x1425040b0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t567;
    *(uint8_t*)0x7fff001fee1e = t568;
    *(uint8_t*)0x7fff001fee1d = t569;
    *(uint8_t*)0x7fff001fee1c = t570;
    *(uint8_t*)0x7fff001fee1b = t571;
    *(uint8_t*)0x7fff001fee1a = t572;
    *(uint8_t*)0x7fff001fee19 = t573;
    *(uint64_t*)0x7fff001fee18 = v7546;

    // 0x1425040b4: mov esi, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x1425040bb: and esi, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1425040bd: and eax, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1425040bf: and edx, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1425040d2: mov r15d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1425040d5: and r15d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x1425040d8: add edi, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1425040dd: cmp esi, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1425040e5: cmp edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1425040eb: add edi, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x1425040ef: sub edi, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x1425040f2: sub edi, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x14250410d: and ecx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x142504114: and esi, eax
    *(bytes<0>*)<sym> = t587;

    // 0x142504116: and r13d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x142504123: cmp r15d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x142504129: add r8d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x14250412f: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t591;

    // 0x14250413a: and r15d, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x14250413d: or r15d, eax
    *(bytes<0>*)<sym> = t593;

    // 0x142504142: cmp r13d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x142504148: add r10d, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x14250414b: neg r10d
    *(bytes<0>*)<sym> = t596;

    // 0x142504150: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t597;

    // 0x14250415b: and esi, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x14250415e: or esi, eax
    *(bytes<0>*)<sym> = t599;

    // 0x142504160: add esi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x142504162: add r14d, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x142504165: add r14d, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x142504168: sub r14d, esi
    *(bytes<0>*)<sym> = t603;

    // 0x142504212: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v8152;

    // 0x142504235: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t611;
    *(uint8_t*)0x7fff001fedee = t612;
    *(uint8_t*)0x7fff001feded = t613;
    *(uint8_t*)0x7fff001fedec = t614;
    *(uint8_t*)0x7fff001fedeb = t615;
    *(uint8_t*)0x7fff001fedea = t616;
    *(uint8_t*)0x7fff001fede9 = t617;
    *(uint64_t*)0x7fff001fede8 = v8214;

    // 0x1425042ae: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425042cd: test edi, 0x3ffff1
    *(bytes<0>*)<sym> = 0x3ffda0;

    // 0x1425042dc: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfffffda0;

    // 0x1425042e6: cmp esi, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x14250430e: or esi, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x142504311: lea edx, [rcx + r12]
    *(bytes<0>*)<sym> = t619;

    // 0x142504318: sub edx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x142504321: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t621;
    *(uint8_t*)0x7fff001fede6 = t622;
    *(uint8_t*)0x7fff001fede5 = t623;
    *(uint8_t*)0x7fff001fede4 = t624;
    *(uint8_t*)0x7fff001fede3 = t625;
    *(uint8_t*)0x7fff001fede2 = t626;
    *(uint8_t*)0x7fff001fede1 = t627;
    *(uint64_t*)0x7fff001fede0 = v8530;

    // 0x142504335: and r11d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x142504338: and edx, edi
    *(bytes<0>*)<sym> = t629;

    // 0x142504354: lea r14d, [r8 + rdi]
    *(bytes<0>*)<sym> = t630;

    // 0x142504358: or r8d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x14250435e: cmp ebx, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x142504367: cmp edx, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x14250436d: add r14d, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x142504373: and r11d, r13d
    *(bytes<0>*)<sym> = t635;

    // 0x142504376: sub r14d, r8d
    *(bytes<0>*)<sym> = t636;

    // 0x142504379: sub r14d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x14250437c: and r13d, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x142504391: or r14d, r12d
    *(bytes<0>*)<sym> = t639;

    // 0x142504397: cmp r10d, r11d
    *(bytes<0>*)<sym> = t640;

    // 0x14250439e: add edi, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x1425043a4: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t642;

    // 0x1425043ae: and r10d, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x1425043b1: or r10d, r15d
    *(bytes<0>*)<sym> = t644;

    // 0x1425043b6: cmp r13d, r11d
    *(bytes<0>*)<sym> = t645;

    // 0x1425043bd: add r8d, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x1425043c0: neg r8d
    *(bytes<0>*)<sym> = t647;

    // 0x1425043c6: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t648;

    // 0x1425043d1: and r9d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x1425043d4: or r9d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x1425043d7: add r9d, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x1425043da: add ecx, r12d
    *(bytes<0>*)<sym> = t652;

    // 0x1425043dd: add ecx, r10d
    *(bytes<0>*)<sym> = t653;

    // 0x1425043e0: sub ecx, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x142504443: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t655;
    *(uint8_t*)0x7fff001fede6 = t656;
    *(uint8_t*)0x7fff001fede5 = t657;
    *(uint8_t*)0x7fff001fede4 = t658;
    *(uint8_t*)0x7fff001fede3 = t659;
    *(uint8_t*)0x7fff001fede2 = t660;
    *(uint8_t*)0x7fff001fede1 = t661;
    *(uint64_t*)0x7fff001fede0 = v9044;

    // 0x142504482: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9129;

    // 0x1425044ab: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t662;
    *(uint8_t*)0x7fff001fed7e = t663;
    *(uint8_t*)0x7fff001fed7d = t664;
    *(uint8_t*)0x7fff001fed7c = t665;
    *(uint8_t*)0x7fff001fed7b = t666;
    *(uint8_t*)0x7fff001fed7a = t667;
    *(uint8_t*)0x7fff001fed79 = t668;
    *(uint64_t*)0x7fff001fed78 = v9180;

    // 0x1425044c8: mov edx, r14d
    *(bytes<0>*)<sym> = t669;

    // 0x1425044d0: and edx, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1425044d2: mov eax, r14d
    *(bytes<0>*)<sym> = t669;

    // 0x1425044d5: and eax, 0x82b2a
    *(bytes<0>*)<sym> = t671;

    // 0x1425044da: add eax, eax
    *(bytes<0>*)<sym> = t672;

    // 0x1425044dc: lea r9d, [r14 + 0x282b2a]
    *(bytes<0>*)<sym> = t673;

    // 0x1425044e3: and r9d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1425044e6: neg eax
    *(bytes<0>*)<sym> = t675;

    // 0x1425044e8: add eax, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x1425044eb: add eax, 0x282b2a
    *(bytes<0>*)<sym> = t677;

    // 0x1425044f0: and eax, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x1425044f9: mov ebx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1425044fb: and ebx, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x14250450a: and edi, 0x1a6cc5
    *(bytes<0>*)<sym> = t681;

    // 0x142504513: cmp eax, r9d
    *(bytes<0>*)<sym> = t682;

    // 0x14250451a: cmp r9d, edx
    *(bytes<0>*)<sym> = t683;

    // 0x142504532: adc esi, 0x2d3662
    *(bytes<0>*)<sym> = t684;

    // 0x14250453b: sub r9d, edi
    *(bytes<0>*)<sym> = t685;

    // 0x14250453e: sub r9d, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x14250454b: and r10d, r11d
    *(bytes<0>*)<sym> = t687;

    // 0x14250454e: and esi, r11d
    *(bytes<0>*)<sym> = t688;

    // 0x14250455c: and r14d, 0xe6371
    *(bytes<0>*)<sym> = t689;

    // 0x142504566: cmp r10d, esi
    *(bytes<0>*)<sym> = t690;

    // 0x142504585: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v9468;

    // 0x142504589: add edi, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x14250458c: neg edi
    *(bytes<0>*)<sym> = t692;

    // 0x142504591: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t693;

    // 0x14250459b: and r10d, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x14250459e: or r10d, r11d
    *(bytes<0>*)<sym> = t695;

    // 0x1425045a1: add r10d, r14d
    *(bytes<0>*)<sym> = t696;

    // 0x1425045a4: cmp esi, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1425045a6: adc r9d, 0
    *(bytes<0>*)<sym> = t698;

    // 0x1425045aa: sub r9d, r10d
    *(bytes<0>*)<sym> = t699;

    // 0x1425045ba: add r9d, 0xf31b8
    *(bytes<0>*)<sym> = t700;

    // 0x1425045ee: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t701;
    *(uint8_t*)0x7fff001fed76 = t702;
    *(uint8_t*)0x7fff001fed75 = t703;
    *(uint8_t*)0x7fff001fed74 = t704;
    *(uint8_t*)0x7fff001fed73 = t705;
    *(uint8_t*)0x7fff001fed72 = t706;
    *(uint8_t*)0x7fff001fed71 = t707;
    *(uint64_t*)0x7fff001fed70 = v9644;

    // 0x142504635: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xff1bb53c;

    // 0x14250465a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffd0fac5;

    // 0x14250466a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t708;
    *(uint8_t*)0x7fff001fee46 = t709;
    *(uint8_t*)0x7fff001fee45 = t710;
    *(uint8_t*)0x7fff001fee44 = t711;
    *(uint8_t*)0x7fff001fee43 = t712;
    *(uint8_t*)0x7fff001fee42 = t713;
    *(uint8_t*)0x7fff001fee41 = t714;
    *(uint64_t*)0x7fff001fee40 = v9823;

    // 0x142504675: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t715;
    *(uint8_t*)0x7fff001fee4e = t716;
    *(uint8_t*)0x7fff001fee4d = t717;
    *(uint8_t*)0x7fff001fee4c = t718;
    *(uint8_t*)0x7fff001fee4b = t719;
    *(uint8_t*)0x7fff001fee4a = t720;
    *(uint8_t*)0x7fff001fee49 = t721;
    *(uint64_t*)0x7fff001fee48 = v9836;

    // 0x14250467e: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t722;
    *(uint8_t*)0x7fff001fee76 = t723;
    *(uint8_t*)0x7fff001fee75 = t724;
    *(uint8_t*)0x7fff001fee74 = t725;
    *(uint8_t*)0x7fff001fee73 = t726;
    *(uint8_t*)0x7fff001fee72 = t727;
    *(uint8_t*)0x7fff001fee71 = t728;
    *(uint64_t*)0x7fff001fee70 = v9849;

    // 0x142504687: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t729;
    *(uint8_t*)0x7fff001fee8e = t730;
    *(uint8_t*)0x7fff001fee8d = t731;
    *(uint8_t*)0x7fff001fee8c = t732;
    *(uint8_t*)0x7fff001fee8b = t733;
    *(uint8_t*)0x7fff001fee8a = t734;
    *(uint8_t*)0x7fff001fee89 = t735;
    *(uint64_t*)0x7fff001fee88 = v9862;

    // 0x142504690: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t736;
    *(uint8_t*)0x7fff001fef2e = t737;
    *(uint8_t*)0x7fff001fef2d = t738;
    *(uint8_t*)0x7fff001fef2c = t739;
    *(uint8_t*)0x7fff001fef2b = t740;
    *(uint8_t*)0x7fff001fef2a = t741;
    *(uint8_t*)0x7fff001fef29 = t742;
    *(uint64_t*)0x7fff001fef28 = v9875;

    // 0x14250469c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9888;

    // 0x1425046ab: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t743;
    *(uint8_t*)0x7fff001fef3e = t744;
    *(uint8_t*)0x7fff001fef3d = t745;
    *(uint8_t*)0x7fff001fef3c = t746;
    *(uint8_t*)0x7fff001fef3b = t747;
    *(uint8_t*)0x7fff001fef3a = t748;
    *(uint8_t*)0x7fff001fef39 = t749;
    *(uint64_t*)0x7fff001fef38 = v9901;

    // 0x1425046b3: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t750;
    *(uint8_t*)0x7fff001fef46 = t751;
    *(uint8_t*)0x7fff001fef45 = t752;
    *(uint8_t*)0x7fff001fef44 = t753;
    *(uint8_t*)0x7fff001fef43 = t754;
    *(uint8_t*)0x7fff001fef42 = t755;
    *(uint8_t*)0x7fff001fef41 = t756;
    *(uint64_t*)0x7fff001fef40 = v9203;

    // 0x1425046c1: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x2f053b;

    // 0x142504712: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v10051;

    // 0x1425047b8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t764;
    *(uint8_t*)0x7fff001fefde = t765;
    *(uint8_t*)0x7fff001fefdd = t766;
    *(uint8_t*)0x7fff001fefdc = t767;
    *(uint8_t*)0x7fff001fefdb = t768;
    *(uint8_t*)0x7fff001fefda = t769;
    *(uint8_t*)0x7fff001fefd9 = t770;
    *(uint64_t*)0x7fff001fefd8 = v10230;

    // 0x1404089a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1404089ac;

    // 0x1404089b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1404089b8;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v10475;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v10483;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v10515;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v10513;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff03f = t799;
    *(uint8_t*)0x7fff001ff03e = t800;
    *(uint8_t*)0x7fff001ff03d = t801;
    *(uint8_t*)0x7fff001ff03c = t802;
    *(uint8_t*)0x7fff001ff03b = t803;
    *(uint8_t*)0x7fff001ff03a = t804;
    *(uint8_t*)0x7fff001ff039 = t805;
    *(uint64_t*)0x7fff001ff038 = v10661;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0xaaa598fe38f33f90: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t806;
    *(uint8_t*)0xaaa598fe38f33f90 = t806;

    // 0xaaa598fe38f33f92: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t807;
    *(uint8_t*)0xaaa598fe38f33f90 = t807;

    // 0xaaa598fe38f33f94: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t808;
    *(uint8_t*)0xaaa598fe38f33f90 = t808;

    // 0xaaa598fe38f33f96: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t809;
    *(uint8_t*)0xaaa598fe38f33f90 = t809;

    // 0xaaa598fe38f33f98: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t810;
    *(uint8_t*)0xaaa598fe38f33f90 = t810;

    // 0xaaa598fe38f33f9a: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t811;
    *(uint8_t*)0xaaa598fe38f33f90 = t811;

    // 0xaaa598fe38f33f9c: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t812;
    *(uint8_t*)0xaaa598fe38f33f90 = t812;

    // 0xaaa598fe38f33f9e: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t813;
    *(uint8_t*)0xaaa598fe38f33f90 = t813;

    // 0xaaa598fe38f33fa0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t814;
    *(uint8_t*)0xaaa598fe38f33f90 = t814;

    // 0xaaa598fe38f33fa2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t815;
    *(uint8_t*)0xaaa598fe38f33f90 = t815;

    // 0xaaa598fe38f33fa4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t816;
    *(uint8_t*)0xaaa598fe38f33f90 = t816;

    // 0xaaa598fe38f33fa6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t817;
    *(uint8_t*)0xaaa598fe38f33f90 = t817;

    // 0xaaa598fe38f33fa8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t818;
    *(uint8_t*)0xaaa598fe38f33f90 = t818;

    // 0xaaa598fe38f33faa: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t819;
    *(uint8_t*)0xaaa598fe38f33f90 = t819;

    // 0xaaa598fe38f33fac: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t820;
    *(uint8_t*)0xaaa598fe38f33f90 = t820;

    // 0xaaa598fe38f33fae: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t821;
    *(uint8_t*)0xaaa598fe38f33f90 = t821;

    // 0xaaa598fe38f33fb0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t822;
    *(uint8_t*)0xaaa598fe38f33f90 = t822;

    // 0xaaa598fe38f33fb2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t823;
    *(uint8_t*)0xaaa598fe38f33f90 = t823;

    // 0xaaa598fe38f33fb4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t824;
    *(uint8_t*)0xaaa598fe38f33f90 = t824;

    // 0xaaa598fe38f33fb6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t825;
    *(uint8_t*)0xaaa598fe38f33f90 = t825;

    // 0xaaa598fe38f33fb8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t826;
    *(uint8_t*)0xaaa598fe38f33f90 = t826;

    // 0xaaa598fe38f33fba: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t827;
    *(uint8_t*)0xaaa598fe38f33f90 = t827;

    // 0xaaa598fe38f33fbc: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t828;
    *(uint8_t*)0xaaa598fe38f33f90 = t828;

    // 0xaaa598fe38f33fbe: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t829;
    *(uint8_t*)0xaaa598fe38f33f90 = t829;

    // 0xaaa598fe38f33fc0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t830;
    *(uint8_t*)0xaaa598fe38f33f90 = t830;

    // 0xaaa598fe38f33fc2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t831;
    *(uint8_t*)0xaaa598fe38f33f90 = t831;

    // 0xaaa598fe38f33fc4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t832;
    *(uint8_t*)0xaaa598fe38f33f90 = t832;

    // 0xaaa598fe38f33fc6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t833;
    *(uint8_t*)0xaaa598fe38f33f90 = t833;

    // 0xaaa598fe38f33fc8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t834;
    *(uint8_t*)0xaaa598fe38f33f90 = t834;

    // 0xaaa598fe38f33fca: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t835;
    *(uint8_t*)0xaaa598fe38f33f90 = t835;

    // 0xaaa598fe38f33fcc: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t836;
    *(uint8_t*)0xaaa598fe38f33f90 = t836;

    // 0xaaa598fe38f33fce: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t837;
    *(uint8_t*)0xaaa598fe38f33f90 = t837;

    // 0xaaa598fe38f33fd0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t838;
    *(uint8_t*)0xaaa598fe38f33f90 = t838;

    // 0xaaa598fe38f33fd2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t839;
    *(uint8_t*)0xaaa598fe38f33f90 = t839;

    // 0xaaa598fe38f33fd4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t840;
    *(uint8_t*)0xaaa598fe38f33f90 = t840;

    // 0xaaa598fe38f33fd6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t841;
    *(uint8_t*)0xaaa598fe38f33f90 = t841;

    // 0xaaa598fe38f33fd8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t842;
    *(uint8_t*)0xaaa598fe38f33f90 = t842;

    // 0xaaa598fe38f33fda: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t843;
    *(uint8_t*)0xaaa598fe38f33f90 = t843;

    // 0xaaa598fe38f33fdc: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t844;
    *(uint8_t*)0xaaa598fe38f33f90 = t844;

    // 0xaaa598fe38f33fde: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t845;
    *(uint8_t*)0xaaa598fe38f33f90 = t845;

    // 0xaaa598fe38f33fe0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t846;
    *(uint8_t*)0xaaa598fe38f33f90 = t846;
```
