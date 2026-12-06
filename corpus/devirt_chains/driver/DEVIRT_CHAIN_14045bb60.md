# Devirtualized pseudocode — chain driver_14045bb60

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045bb60` |
| seed | `0xa07ca9758fa0747a` |
| insns_emulated | `4000` |
| expected_insns | `1396` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceece` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1333 |
| raw mem_writes | 6411 |
| stmts after lifting | 2804 |
| constant-only writes before fold | 1461 |
| constant-only writes after fold  | 1461 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 870 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x421
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceed0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2814)
    t3 = (v2822 >> 0x1a)
    t4 = concat(0x0, ((v2864 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2872)
    t6 = (v2881 << 0x1a)
    t7 = (v2815 | v2883)
    t8 = (v2824 >> 0x34)
    t9 = concat(0x0, ((v2927 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2931)
   t11 = zext<?>(v2939)
   t12 = (v2940 << 0x34)
   t13 = (v2890 & v2955)
   t14 = (v2957 | v2948)
   t15 = (v3058 - v2964)
   t16 = (v4232 ^ v4230)
   t17 = (v4236 * v4230)
   t18 = (v4247 >> 0x3c)
   t19 = (v4275 >> 0x20)
   t20 = zext<?>(v4286)
   t21 = (v4279 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t22 = (v4289 ^ v4243)
   t23 = (v4305 ^ v4303)
   t24 = (v4309 * v4303)
   t25 = (v4320 >> 0x3c)
   t26 = (v4329 >> 0x20)
   t27 = zext<?>(v4340)
   t28 = (v4333 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
   t29 = (v4296 * v4230)
   t30 = (v4343 ^ v4316)
   t31 = (v4354 * v4303)
   t32 = (v4350 ^ v4361)
   t33 = (v4374 ^ v4372)
   t34 = (v4387 * v4372)
   t35 = (v4398 >> 0x3c)
   t36 = (v4407 >> 0x20)
   t37 = zext<?>(v4422)
   t38 = (v4415 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t39 = (v4432 ^ v4365)
   t40 = (v4425 ^ v4394)
   t41 = (v4441 * v4372)
   t42 = (v4448 ^ v4361)
   t43 = (v4470 ^ v4452)
   t44 = (v4472 | v4434)
   t45 = concat(extract<63:8>(v4515), ((v4520 == 1) ? 0x1 : 0x0))
   t46 = (v4526 ^ v4524)
   t47 = (v4528 * v4524)
   t48 = (v4539 >> 0x3c)
   t49 = (v4548 >> 0x20)
   t50 = zext<?>(v4559)
   t51 = (v4552 >> (zext<64>(extract<7:0>(v4541)) & 0x3f))
   t52 = (v4562 ^ v4535)
   t53 = (v4569 * v4524)
   t54 = concat(extract<63:8>(v4515), (((v4520 == 1) ? 0x1 : 0x0) & 0x1))
   t55 = (v4576 ^ v4361)
   t56 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4609)
   t58 = zext<?>(v4612)
   t59 = (v4653 | v4640)
   t60 = concat(extract<63:8>(v4613), 0x74)
   t61 = concat(extract<63:8>(v4655), 0x0)
   t62 = (v4726 | v4713)
   t63 = (v4737 | v4486)
   t64 = (v4751 * v4744)
   t65 = (v4757 + v4753)
   t66 = (v4767 * v4744)
   t67 = (v4773 + v4769)
   t68 = zext<?>(v5093)
   t69 = zext<?>(v5104)
   t70 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5131)
   t72 = (v5140 << 0x1a)
   t73 = (v5142 | v5105)
   t74 = concat(0x0, ((v5168 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5172)
   t76 = zext<?>(v5180)
   t77 = (v5181 << 0x34)
   t78 = (v5149 & v5196)
   t79 = (v5198 | v5189)
   t80 = (v5214 - v5212)
   t81 = (v5216 + v5224)
   t82 = (v5300 - v5296)
   t83 = (v5296 + v5275)
   t84 = zext<?>(v5670)
   t85 = zext<?>(v5704)
   t86 = zext<?>(v5712)
   t87 = (v5205 - v5657)
   t88 = (v5760 - v5743)
   t89 = zext<?>(v5802)
   t90 = concat(extract<63:16>(v5803), (extract<15:0>(v5802) + zext<?>(v5835)))
   t91 = zext<?>(v5849)
   t92 = zext<?>(v5858)
   t93 = zext<?>(v5874)
   t94 = zext<?>(v6059)
   t95 = zext<?>(v6068)
   t96 = zext<?>(v6077)
   t97 = (v6085 - v6078)
   t98 = (v6023 + v6087)
   t99 = (v6105 + v6087)
  t100 = (v6078 + v6120)
  t101 = (v6112 - v6120)
  t102 = (v6140 + v6132)
  t103 = (v6167 + v6124)
  t104 = zext<?>(v6209)
  t105 = zext<?>(v6293)
  t106 = zext<?>(v6459)
  t107 = zext<?>(v6468)
  t108 = (v6760 * v6749)
  t109 = (v6768 + v6762)
  t110 = (v6762 - v6778)
  t111 = (v6792 + v6782)
  t112 = (v6820 + v6812)
  t113 = (v6836 - v6832)
  t114 = (v6846 + v6838)
  t115 = (v6838 - v6858)
  t116 = (v6872 ^ v6870)
  t117 = (v6874 * v6870)
  t118 = (v6885 >> 0x3c)
  t119 = (v6894 >> 0x20)
  t120 = zext<?>(v6905)
  t121 = (v6898 >> (zext<64>(extract<7:0>(v6887)) & 0x3f))
  t122 = (v6915 + v6862)
  t123 = (v6908 ^ v6881)
  t124 = (v6925 * v6870)
  t125 = (v6932 ^ v4361)
  t126 = (v6812 + v6936)
  t127 = (v6958 - v6832)
  t128 = (v6966 - v6858)
  t129 = (v6974 - v6954)
  t130 = (v6990 + v6982)
  t131 = (v7013 * v7000)
  t132 = (v7015 + v4815)
  t133 = (v7019 + v6778)
  t134 = (v7035 + v6832)
  t135 = (v7043 + v6858)
  t136 = (v7051 + v6954)
  t137 = (v7067 + v7059)
  t138 = (v6992 * v4613)
  t139 = (v7069 + v7077)
  t140 = (v7132 - v7134)
  t141 = (v7136 * v6766)
  t142 = zext<?>(v7148)
  t143 = (v7134 + v7144)
  t144 = (v7149 - v7151)
  t145 = (v7144 + v7161)
  t146 = -(v7174)
  t147 = (v7210 - v7134)
  t148 = (v7229 - v7161)
  t149 = (v7237 - v7144)
  t150 = (v7253 - v7151)
  t151 = (v7255 - v7161)
  t152 = (v7161 + v7151)
  t153 = (v7245 - v7184)
  t154 = (v7263 - v7184)
  t155 = (v7271 + v7184)
  t156 = (v7287 - v7303)
  t157 = (v7295 + v7303)
  t158 = (v7307 * v4655)
  t159 = (v7315 + v7323)
  t160 = zext<?>(v7350)
  t161 = zext<?>(v7353)
  t162 = zext<?>(v7361)
  t163 = zext<?>(v7370)
  t164 = zext<?>(v7375)
  t165 = zext<?>(v7383)
  t166 = zext<?>(v7392)
  t167 = zext<?>(v7395)
  t168 = zext<?>(v7404)
  t169 = (v7412 >> 0x1a)
  t170 = (v7421 >> 0x19)
  t171 = zext<?>(v7430)
  t172 = concat(0x0, ((v7447 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7472)
  t175 = zext<?>(v7483)
  t176 = zext<?>(v7490)
  t177 = zext<?>(v7498)
  t178 = zext<?>(v7507)
  t179 = zext<?>(v7516)
  t180 = (v7508 << 0x1a)
  t181 = (v7405 | v7524)
  t182 = (v7538 >> 0x34)
  t183 = (v7348 >> 0x33)
  t184 = zext<?>(v7554)
  t185 = concat(0x0, ((v7571 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((v7591 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7595)
  t188 = zext<?>(v7603)
  t189 = (v7628 + v7626)
  t190 = concat(0x0, (((~(v7620) & ~(v7624)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7643)
  t192 = zext<?>(v7651)
  t193 = concat(0x0, ((v7672 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7676)
  t195 = zext<?>(v7684)
  t196 = zext<?>(v7692)
  t197 = zext<?>(v7701)
  t198 = zext<?>(v7710)
  t199 = (v7531 & v7719)
  t200 = zext<?>(v7728)
  t201 = (v7729 << 0x34)
  t202 = (v7721 | v7737)
  t203 = (v7812 - v7744)
  t204 = (v7790 - v7828)
  t205 = (v7844 + v7836)
  t206 = (v7753 - v7828)
  t207 = (v7862 - v7872)
  t208 = (v7884 + v7876)
  t209 = (v7828 + v7872)
  t210 = (v7910 - v7902)
  t211 = (v7894 + v7922)
  t212 = (v7912 - v7922)
  t213 = (v7934 * v4655)
  t214 = (v7942 + v7926)
  t215 = (v8021 | v8003)
  t216 = (v8030 | v7920)
  t217 = (v8037 * v7993)
  t218 = (v8255 - v8044)
  t219 = (v8247 - v8044)
  t220 = (v8044 + v7969)
  t221 = (v8265 - v8281)
  t222 = (v8273 + v8281)
  t223 = (v8301 + v8293)
  t224 = (v8285 * v4613)
  t225 = (v8303 + v8311)
  t226 = (v8332 - v8325)
  t227 = (v8334 + v8342)
  t228 = (v8495 - v8505)
  t229 = (v8517 - v8535)
  t230 = (v8539 * v4655)
  t231 = (v8557 + v8565)
  t232 = (v8587 * v6766)
  t233 = -(v8589)
  t234 = (v8618 + v8589)
  t235 = -(v8622)
  t236 = (v8636 + v8671)
  t237 = (v8707 + v8663)
  t238 = (v8709 - v8671)
  t239 = (v8675 + v8735)
  t240 = -(v8735)
  t241 = (v8739 + v8763)
  t242 = (v8755 - v8763)
  t243 = (v8775 * v4613)
  t244 = (v8783 + v8767)
  t245 = (v8807 + v8799)
  t246 = concat(extract<63:8>(v8817), (extract<7:0>(v6468) ^ 0x1))
  t247 = zext<?>(v8947)
  t248 = zext<?>(v8950)
  t249 = (v8951 | v8003)
  t250 = (v8965 * v8809)
  t251 = (v8797 + v8974)
  t252 = (v8986 - v8978)
  t253 = (v8996 + v8988)
  t254 = (v9006 - v8974)
  t255 = (v9020 - v9016)
  t256 = (v9028 * v4655)
  t257 = (v8974 + v7124)
  t258 = (v9040 + v9016)
  t259 = (v9048 + v9036)
  t260 = (v9079 * v9075)
  t261 = (v7124 + v9081)
  t262 = (v9085 * v9093)
  t263 = (v9099 - v9095)
  t264 = (v9101 + v2792)
  t265 = (v9117 * v9077)
  t266 = (v9123 * v9077)
  t267 = (v9129 * v9077)
  t268 = (v9095 + v9140)
  t269 = (v9125 - v9144)
  t270 = (v9136 - v9144)
  t271 = (v9081 - v9144)
  t272 = (v9170 + v9162)
  t273 = (v9162 + v8234)
  t274 = (v9182 + v9162)
  t275 = (v9095 + v9119)
  t276 = (v9196 + v9140)
  t277 = (v9226 - v9260)
  t278 = (v9234 - v9260)
  t279 = (v9242 - v9260)
  t280 = (v9250 + v9260)
  t281 = (v9272 - v9296)
  t282 = (v9280 - v9296)
  t283 = (v9288 + v9296)
  t284 = (v9308 - v9324)
  t285 = (v9316 + v9324)
  t286 = (v9328 * v9344)
  t287 = (v9336 + v9346)
  t288 = (v9404 * v9093)
  t289 = (v9414 - v9422)
  t290 = (v9436 + v9434)
  t291 = (v9375 - v9452)
  t292 = (v9469 + v9462)
  t293 = (v9485 - v9452)
  t294 = (v9477 - v9495)
  t295 = (v9509 + v9501)
  t296 = (v9533 - v9452)
  t297 = (v9535 - v9495)
  t298 = (v9543 - v9529)
  t299 = (v9559 + v9551)
  t300 = (v9452 + v9373)
  t301 = (v9569 + v9495)
  t302 = (v9579 + v9529)
  t303 = (v9595 + v9587)
  t304 = (v9561 * v9344)
  t305 = (v9597 + v9605)
  t306 = (v9658 * v9093)
  t307 = (v9660 + v9369)
  t308 = (v9650 * v9344)
  t309 = (v9694 + v9702)
  t310 = (v9740 + v6936)
  t311 = (v9771 * v9093)
  t312 = (v9783 + v9779)
  t313 = (v9779 - v9793)
  t314 = (v9805 + v9797)
  t315 = (v9827 + v9819)
  t316 = (v9819 - v9837)
  t317 = (v9849 + v9841)
  t318 = (v9841 - v9859)
  t319 = (v9871 + v9863)
  t320 = (v9863 - v9881)
  t321 = (v9895 + v9893)
  t322 = (v9897 * v9344)
  t323 = (v9664 + v9793)
  t324 = (v9919 + v9837)
  t325 = (v9927 + v9859)
  t326 = (v9935 + v9881)
  t327 = (v9943 + v9905)
  t328 = (v9951 + v7081)
  t329 = (v9969 + v9967)
  t330 = (v10135 * v10133)
  t331 = (v10141 >> 0x20)
  t332 = (v10150 >> 0x3c)
  t333 = (v10143 >> (zext<64>(extract<7:0>(v10152)) & 0x3f))
  t334 = (v10159 ^ v10137)
  t335 = (v10166 * v10133)
  t336 = (v10173 ^ v10131)
  t337 = (v10184 * v10177)
  t338 = (v10190 ^ v10131)
  t339 = (v10192 ^ v10186)
  t340 = (v10206 * v10177)
  t341 = (v10212 ^ v10208)
  t342 = (v10221 * v10177)
  t343 = (v10227 - v10223)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<31:0>((0x1c + v2792))
  t429 = (v2809 & 0x3ffffff)
  t430 = extract<63:56>(v2792)
  t431 = extract<55:48>(v2792)
  t432 = extract<47:40>(v2792)
  t433 = extract<39:32>(v2792)
  t434 = extract<31:24>(v2792)
  t435 = extract<23:16>(v2792)
  t436 = extract<15:8>(v2792)
  t437 = extract<63:56>(v2837)
  t438 = extract<55:48>(v2837)
  t439 = extract<47:40>(v2837)
  t440 = extract<39:32>(v2837)
  t441 = extract<31:24>(v2837)
  t442 = extract<23:16>(v2837)
  t443 = extract<15:8>(v2837)
  t444 = (v2814 - 0x1c)
  t445 = (extract<31:0>(v2837) + extract<31:0>(v2870))
  t446 = extract<63:56>(v2897)
  t447 = extract<55:48>(v2897)
  t448 = extract<47:40>(v2897)
  t449 = extract<39:32>(v2897)
  t450 = extract<31:24>(v2897)
  t451 = extract<23:16>(v2897)
  t452 = extract<15:8>(v2897)
  t453 = (v2872 & 0x3ffffff)
  t454 = (extract<31:0>(v2929) & extract<31:0>(v2870))
  t455 = (v2931 + extract<31:0>(v2897))
  t456 = extract<63:56>(v3070)
  t457 = extract<55:48>(v3070)
  t458 = extract<47:40>(v3070)
  t459 = extract<39:32>(v3070)
  t460 = extract<31:24>(v3070)
  t461 = extract<23:16>(v3070)
  t462 = extract<15:8>(v3070)
  t463 = extract<31:0>(v4249)
  t464 = extract<31:0>(v4322)
  t465 = extract<63:56>(v4307)
  t466 = extract<55:48>(v4307)
  t467 = extract<47:40>(v4307)
  t468 = extract<39:32>(v4307)
  t469 = extract<31:24>(v4307)
  t470 = extract<23:16>(v4307)
  t471 = extract<15:8>(v4307)
  t472 = extract<31:0>(v4400)
  t473 = extract<63:56>(v4361)
  t474 = extract<55:48>(v4361)
  t475 = extract<47:40>(v4361)
  t476 = extract<39:32>(v4361)
  t477 = extract<31:24>(v4361)
  t478 = extract<23:16>(v4361)
  t479 = extract<15:8>(v4361)
  t480 = extract<31:0>(v4541)
  t481 = (v4587 - v4594)
  t482 = (((v4520 == 1) ? 0x1 : 0x0) & 0x1)
  t483 = zext<?>(v4608)
  t484 = (extract<31:0>(v4606) & v4609)
  t485 = extract<63:56>(v4613)
  t486 = extract<55:48>(v4613)
  t487 = extract<47:40>(v4613)
  t488 = extract<39:32>(v4613)
  t489 = extract<31:24>(v4612)
  t490 = extract<23:16>(v4612)
  t491 = extract<15:8>(v4612)
  t492 = extract<63:56>(v4655)
  t493 = extract<55:48>(v4655)
  t494 = extract<47:40>(v4655)
  t495 = extract<39:32>(v4655)
  t496 = extract<31:24>(v4655)
  t497 = extract<23:16>(v4655)
  t498 = extract<15:8>(v4655)
  t499 = extract<63:56>(v4828)
  t500 = extract<55:48>(v4828)
  t501 = extract<47:40>(v4828)
  t502 = extract<39:32>(v4828)
  t503 = extract<31:24>(v4828)
  t504 = extract<23:16>(v4828)
  t505 = extract<15:8>(v4828)
  t506 = extract<63:56>(v4841)
  t507 = extract<55:48>(v4841)
  t508 = extract<47:40>(v4841)
  t509 = extract<39:32>(v4841)
  t510 = extract<31:24>(v4841)
  t511 = extract<23:16>(v4841)
  t512 = extract<15:8>(v4841)
  t513 = extract<63:56>(v4854)
  t514 = extract<55:48>(v4854)
  t515 = extract<47:40>(v4854)
  t516 = extract<39:32>(v4854)
  t517 = extract<31:24>(v4854)
  t518 = extract<23:16>(v4854)
  t519 = extract<15:8>(v4854)
  t520 = extract<63:56>(v4882)
  t521 = extract<55:48>(v4882)
  t522 = extract<47:40>(v4882)
  t523 = extract<39:32>(v4882)
  t524 = extract<31:24>(v4882)
  t525 = extract<23:16>(v4882)
  t526 = extract<15:8>(v4882)
  t527 = extract<63:56>(v4895)
  t528 = extract<55:48>(v4895)
  t529 = extract<47:40>(v4895)
  t530 = extract<39:32>(v4895)
  t531 = extract<31:24>(v4895)
  t532 = extract<23:16>(v4895)
  t533 = extract<15:8>(v4895)
  t534 = extract<63:56>(v4908)
  t535 = extract<55:48>(v4908)
  t536 = extract<47:40>(v4908)
  t537 = extract<39:32>(v4908)
  t538 = extract<31:24>(v4908)
  t539 = extract<23:16>(v4908)
  t540 = extract<15:8>(v4908)
  t541 = extract<63:56>(v4921)
  t542 = extract<55:48>(v4921)
  t543 = extract<47:40>(v4921)
  t544 = extract<39:32>(v4921)
  t545 = extract<31:24>(v4921)
  t546 = extract<23:16>(v4921)
  t547 = extract<15:8>(v4921)
  t548 = (extract<31:0>(v5091) + 0x20)
  t549 = (v5093 & 0x3ffffff)
  t550 = (v5104 - 0x20)
  t551 = (extract<31:0>(v5129) + extract<31:0>(v5127))
  t552 = (v5131 & 0x3ffffff)
  t553 = (extract<31:0>(v5170) & extract<31:0>(v5127))
  t554 = (v5172 + extract<31:0>(v2897))
  t555 = extract<31:0>(v5661)
  t556 = (v5670 & 0x1fffff)
  t557 = extract<63:56>(v5743)
  t558 = extract<55:48>(v5743)
  t559 = extract<47:40>(v5743)
  t560 = extract<39:32>(v5743)
  t561 = extract<31:24>(v5743)
  t562 = extract<23:16>(v5743)
  t563 = extract<15:8>(v5743)
  t564 = extract<63:56>(v5778)
  t565 = extract<55:48>(v5778)
  t566 = extract<47:40>(v5778)
  t567 = extract<39:32>(v5778)
  t568 = extract<31:24>(v5778)
  t569 = extract<23:16>(v5778)
  t570 = extract<15:8>(v5778)
  t571 = (extract<31:0>(v5673) >> 0x15)
  t572 = extract<31:0>(v5841)
  t573 = (v5849 << 0x15)
  t574 = (v5712 + v5858)
  t575 = (0x6a8f2a9a + extract<31:0>(v6057))
  t576 = (v6059 + 0x3cfdc411)
  t577 = (0xa87b117c & v6068)
  t578 = extract<63:56>(v6171)
  t579 = extract<55:48>(v6171)
  t580 = extract<47:40>(v6171)
  t581 = extract<39:32>(v6171)
  t582 = extract<31:24>(v6171)
  t583 = extract<23:16>(v6171)
  t584 = extract<15:8>(v6171)
  t585 = (0x587cfd7c & v6068)
  t586 = (0x1227ebd5 - v6209)
  t587 = (v6293 + 0x445503e8)
  t588 = (v6459 >> 0x1f)
  t589 = extract<31:24>(v6468)
  t590 = extract<23:16>(v6468)
  t591 = extract<15:8>(v6468)
  t592 = extract<31:0>(v6887)
  t593 = extract<63:56>(v6936)
  t594 = extract<55:48>(v6936)
  t595 = extract<47:40>(v6936)
  t596 = extract<39:32>(v6936)
  t597 = extract<31:24>(v6936)
  t598 = extract<23:16>(v6936)
  t599 = extract<15:8>(v6936)
  t600 = extract<63:56>(v6766)
  t601 = extract<55:48>(v6766)
  t602 = extract<47:40>(v6766)
  t603 = extract<39:32>(v6766)
  t604 = extract<63:56>(v7081)
  t605 = extract<55:48>(v7081)
  t606 = extract<47:40>(v7081)
  t607 = extract<39:32>(v7081)
  t608 = extract<31:24>(v7081)
  t609 = extract<23:16>(v7081)
  t610 = extract<15:8>(v7081)
  t611 = extract<31:0>(v4882)
  t612 = extract<63:56>(v7327)
  t613 = extract<55:48>(v7327)
  t614 = extract<47:40>(v7327)
  t615 = extract<39:32>(v7327)
  t616 = extract<31:24>(v7327)
  t617 = extract<23:16>(v7327)
  t618 = extract<15:8>(v7327)
  t619 = extract<31:0>(v7348)
  t620 = (v7350 & 0x19d21fd)
  t621 = (v7353 + v7353)
  t622 = extract<31:0>((v7348 + v7346))
  t623 = (v7370 & 0x3ffffff)
  t624 = -(v7361)
  t625 = extract<31:0>((v7348 + v7384))
  t626 = (v7392 + 0x19d21fd)
  t627 = (v7395 & 0x3ffffff)
  t628 = (extract<31:0>(v7423) & 0x3455a76)
  t629 = (v7375 - 0x19d21fd)
  t630 = (v7404 - v7375)
  t631 = (extract<31:0>(v7414) + extract<31:0>(v7453))
  t632 = extract<31:0>((v7473 + v7481))
  t633 = (v7483 & 0x3ffffff)
  t634 = (v7483 - v7430)
  t635 = (v7498 - extract<31:0>(v7470))
  t636 = (0x3ffffff & v7507)
  t637 = (extract<31:0>(v7547) & 0x383)
  t638 = (v7490 - 0x3a2ad3b)
  t639 = (v7472 & 0x3ffffff)
  t640 = (extract<31:0>(v7593) & extract<31:0>(v7453))
  t641 = (v7595 | extract<31:0>(v7577))
  t642 = (v7516 - v7490)
  t643 = extract<31:24>(v5874)
  t644 = extract<23:16>(v5874)
  t645 = extract<15:8>(v5874)
  t646 = extract<7:0>(v5874)
  t647 = (v7430 | extract<31:0>(v7470))
  t648 = -(v7643)
  t649 = (v7651 & 0x3ffffff)
  t650 = (extract<31:0>(v7674) & extract<31:0>(v7470))
  t651 = (v7676 | extract<31:0>(v7632))
  t652 = (v7684 + v7554)
  t653 = (v7603 + extract<31:0>(v7540))
  t654 = (v7701 - v7692)
  t655 = (v7710 + 0x9c1)
  t656 = extract<63:56>(v7946)
  t657 = extract<55:48>(v7946)
  t658 = extract<47:40>(v7946)
  t659 = extract<39:32>(v7946)
  t660 = extract<31:24>(v7946)
  t661 = extract<23:16>(v7946)
  t662 = extract<15:8>(v7946)
  t663 = extract<63:56>(v8110)
  t664 = extract<55:48>(v8110)
  t665 = extract<47:40>(v8110)
  t666 = extract<39:32>(v8110)
  t667 = extract<31:24>(v8110)
  t668 = extract<23:16>(v8110)
  t669 = extract<15:8>(v8110)
  t670 = extract<63:56>(v8844)
  t671 = extract<55:48>(v8844)
  t672 = extract<47:40>(v8844)
  t673 = extract<39:32>(v8844)
  t674 = extract<31:24>(v8844)
  t675 = extract<23:16>(v8844)
  t676 = extract<15:8>(v8844)
  t677 = extract<63:56>(v8857)
  t678 = extract<55:48>(v8857)
  t679 = extract<47:40>(v8857)
  t680 = extract<39:32>(v8857)
  t681 = extract<31:24>(v8857)
  t682 = extract<23:16>(v8857)
  t683 = extract<15:8>(v8857)
  t684 = extract<63:56>(v8870)
  t685 = extract<55:48>(v8870)
  t686 = extract<47:40>(v8870)
  t687 = extract<39:32>(v8870)
  t688 = extract<31:24>(v8870)
  t689 = extract<23:16>(v8870)
  t690 = extract<15:8>(v8870)
  t691 = extract<63:56>(v8315)
  t692 = extract<55:48>(v8315)
  t693 = extract<47:40>(v8315)
  t694 = extract<39:32>(v8315)
  t695 = extract<31:24>(v8315)
  t696 = extract<23:16>(v8315)
  t697 = extract<15:8>(v8315)
  t698 = extract<63:56>(v8569)
  t699 = extract<55:48>(v8569)
  t700 = extract<47:40>(v8569)
  t701 = extract<39:32>(v8569)
  t702 = extract<31:24>(v8569)
  t703 = extract<23:16>(v8569)
  t704 = extract<15:8>(v8569)
  t705 = extract<63:56>(v8787)
  t706 = extract<55:48>(v8787)
  t707 = extract<47:40>(v8787)
  t708 = extract<39:32>(v8787)
  t709 = extract<31:24>(v8787)
  t710 = extract<23:16>(v8787)
  t711 = extract<15:8>(v8787)
  t712 = (extract<7:0>(v6468) ^ 0x1)
  t713 = zext<?>(v8946)
  t714 = (v8947 & 0x1)
  t715 = extract<63:56>(v9056)
  t716 = extract<55:48>(v9056)
  t717 = extract<47:40>(v9056)
  t718 = extract<39:32>(v9056)
  t719 = extract<31:24>(v9056)
  t720 = extract<23:16>(v9056)
  t721 = extract<15:8>(v9056)
  t722 = extract<63:56>(v9350)
  t723 = extract<55:48>(v9350)
  t724 = extract<47:40>(v9350)
  t725 = extract<39:32>(v9350)
  t726 = extract<31:24>(v9350)
  t727 = extract<23:16>(v9350)
  t728 = extract<15:8>(v9350)
  t729 = extract<63:56>(v9609)
  t730 = extract<55:48>(v9609)
  t731 = extract<47:40>(v9609)
  t732 = extract<39:32>(v9609)
  t733 = extract<31:24>(v9609)
  t734 = extract<23:16>(v9609)
  t735 = extract<15:8>(v9609)
  t736 = extract<63:56>(v9706)
  t737 = extract<55:48>(v9706)
  t738 = extract<47:40>(v9706)
  t739 = extract<39:32>(v9706)
  t740 = extract<31:24>(v9706)
  t741 = extract<23:16>(v9706)
  t742 = extract<15:8>(v9706)
  t743 = extract<63:56>(v9748)
  t744 = extract<55:48>(v9748)
  t745 = extract<47:40>(v9748)
  t746 = extract<39:32>(v9748)
  t747 = extract<31:24>(v9748)
  t748 = extract<23:16>(v9748)
  t749 = extract<15:8>(v9748)
  t750 = extract<63:56>(v10027)
  t751 = extract<55:48>(v10027)
  t752 = extract<47:40>(v10027)
  t753 = extract<39:32>(v10027)
  t754 = extract<31:24>(v10027)
  t755 = extract<23:16>(v10027)
  t756 = extract<15:8>(v10027)
  t757 = extract<63:56>(v10059)
  t758 = extract<55:48>(v10059)
  t759 = extract<47:40>(v10059)
  t760 = extract<39:32>(v10059)
  t761 = extract<31:24>(v10059)
  t762 = extract<23:16>(v10059)
  t763 = extract<15:8>(v10059)
  t764 = extract<63:56>(v10057)
  t765 = extract<55:48>(v10057)
  t766 = extract<47:40>(v10057)
  t767 = extract<39:32>(v10057)
  t768 = extract<31:24>(v10057)
  t769 = extract<23:16>(v10057)
  t770 = extract<15:8>(v10057)
  t771 = extract<7:0>(v10223)
  t772 = (0x2 * extract<7:0>(v10223))
  t773 = (0x3 * extract<7:0>(v10223))
  t774 = (0x4 * extract<7:0>(v10223))
  t775 = (0x5 * extract<7:0>(v10223))
  t776 = (0x6 * extract<7:0>(v10223))
  t777 = (0x7 * extract<7:0>(v10223))
  t778 = (0x8 * extract<7:0>(v10223))
  t779 = (0x9 * extract<7:0>(v10223))
  t780 = (0xa * extract<7:0>(v10223))
  t781 = (0xb * extract<7:0>(v10223))
  t782 = (0xc * extract<7:0>(v10223))
  t783 = (0xd * extract<7:0>(v10223))
  t784 = (0xe * extract<7:0>(v10223))
  t785 = (0xf * extract<7:0>(v10223))
  t786 = (0x10 * extract<7:0>(v10223))
  t787 = (0x11 * extract<7:0>(v10223))
  t788 = (0x12 * extract<7:0>(v10223))
  t789 = (0x13 * extract<7:0>(v10223))
  t790 = (0x14 * extract<7:0>(v10223))
  t791 = (0x15 * extract<7:0>(v10223))
  t792 = (0x16 * extract<7:0>(v10223))
  t793 = (0x17 * extract<7:0>(v10223))
  t794 = (0x18 * extract<7:0>(v10223))
  t795 = (0x19 * extract<7:0>(v10223))
  t796 = (0x1a * extract<7:0>(v10223))
  t797 = (0x1b * extract<7:0>(v10223))
  t798 = (0x1c * extract<7:0>(v10223))
  t799 = (0x1d * extract<7:0>(v10223))
  t800 = (0x1e * extract<7:0>(v10223))
  t801 = (0x1f * extract<7:0>(v10223))
  t802 = (0x20 * extract<7:0>(v10223))
  t803 = (0x21 * extract<7:0>(v10223))
  t804 = (0x22 * extract<7:0>(v10223))
  t805 = (0x23 * extract<7:0>(v10223))
  t806 = (0x24 * extract<7:0>(v10223))
  t807 = (0x25 * extract<7:0>(v10223))
  t808 = (0x26 * extract<7:0>(v10223))
  t809 = (0x27 * extract<7:0>(v10223))
  t810 = (0x28 * extract<7:0>(v10223))
  t811 = (0x29 * extract<7:0>(v10223))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021022f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410bd4bb: mov rbp, rsp
    rbp = v2770;

    // 0x1410bd4c5: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1410bd4cd: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1410bd4d5: mov r8, r12
    r8 = v2673;

    // 0x1410bd4df: lea r13d, [rax + 0x1c]
    r13 = t1;

    // 0x1410bd4e8: and r13d, ecx
    r13 = t2;

    // 0x1410bd4eb: mov rcx, rax
    rcx = v2792;

    // 0x1410bd4ee: mov rdi, rax
    rdi = v2792;

    // 0x1410bd4f8: shr rcx, 0x1a
    rcx = t3;

    // 0x1410bd506: setb al
    rax = t4;

    // 0x1410bd509: add ecx, eax
    rcx = t5;

    // 0x1410bd50b: mov rdx, rcx
    rdx = v2873;

    // 0x1410bd50e: shl rdx, 0x1a
    rdx = t6;

    // 0x1410bd512: or r13, rdx
    r13 = t7;

    // 0x1410bd515: shr rdi, 0x34
    rdi = t8;

    // 0x1410bd528: sete dl
    rdx = t9;

    // 0x1410bd52b: and edx, eax
    rdx = t10;

    // 0x1410bd52d: add edx, edi
    rdx = t11;

    // 0x1410bd52f: shl rdx, 0x34
    rdx = t12;

    // 0x1410bd53d: and r13, rax
    r13 = t13;

    // 0x1410bd540: or r13, rdx
    r13 = t14;

    // 0x1410bd555: mov rdx, rcx
    rdx = v2988;

    // 0x1410bd583: mov r12, rdx
    r12 = v2990;

    // 0x1410bd591: sub rcx, r13
    rcx = t15;

    // 0x1410bd597: imul rcx, rax
    rcx = v3060;

    // 0x1410bd5a2: mov rax, qword ptr [r8 + 0xf0]
    rax = v2406;

    // 0x1410bd5de: mov r8, rdx
    r8 = v3100;

    // 0x1410bd5e1: mov rdi, rdx
    rdi = v3100;

    // 0x1410bd5e4: xor r8, rax
    r8 = v3134;

    // 0x1410bd5eb: mov rdx, r8
    rdx = v3147;

    // 0x1410bd5fd: mov rsi, r8
    rsi = v3147;

    // 0x1410bd61c: mov r8, rdi
    r8 = v3138;

    // 0x1410bd61f: mov rax, rdi
    rax = v3138;

    // 0x1410bd622: xor rax, r10
    rax = v3208;

    // 0x1410bd629: mov rdx, rax
    rdx = v3221;

    // 0x1410bd630: mov rdi, rax
    rdi = v3221;

    // 0x1410bd64b: mov r11, r8
    r11 = v3210;

    // 0x1410bd64e: mov r14, r8
    r14 = v3210;

    // 0x1410bd655: xor r11, rax
    r11 = v3261;

    // 0x1410bd65c: mov rdx, r11
    rdx = v3285;

    // 0x1410bd663: mov r8, r11
    r8 = v3285;

    // 0x1410bd686: mov rbx, r14
    rbx = v3265;

    // 0x1410bd689: xor rbx, r10
    rbx = v3326;

    // 0x1410bd690: mov rdx, rbx
    rdx = v3337;

    // 0x1410bd697: mov r14, rbx
    r14 = v3337;

    // 0x1410bd720: mov rdi, r15
    rdi = v2794;

    // 0x1410bd72d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2673;

    // 0x1410bd738: mov rax, r8
    rax = v3577;

    // 0x1410bd73f: mov rcx, r8
    rcx = v3577;

    // 0x1410bd777: mov rcx, r8
    rcx = v3577;

    // 0x1410bd791: mov r15, rcx
    r15 = v3680;

    // 0x1410bd794: mov r9, rcx
    r9 = v3680;

    // 0x1410bd79e: mov rsi, r15
    rsi = v3718;

    // 0x1410bd7ad: mov rax, r15
    rax = v3718;

    // 0x1410bd7cb: mov rsi, r9
    rsi = v3709;

    // 0x1410bd7ce: mov r11, r9
    r11 = v3709;

    // 0x1410bd7d8: mov r14, rsi
    r14 = v3792;

    // 0x1410bd7df: mov r15, rsi
    r15 = v3792;

    // 0x1410bd80e: mov rsi, r11
    rsi = v3783;

    // 0x1410bd811: mov r12, r11
    r12 = v3783;

    // 0x1410bd81b: mov rax, rsi
    rax = v3865;

    // 0x1410bd822: mov rdi, rsi
    rdi = v3865;

    // 0x1410bd850: mov rsi, r12
    rsi = v3856;

    // 0x1410bd861: mov rdi, rsi
    rdi = v3947;

    // 0x1410bd868: mov r9, rsi
    r9 = v3947;

    // 0x1410bd916: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x1410bd924: mov rdi, rcx
    rdi = v4228;

    // 0x1410bd927: mov r10, rcx
    r10 = v4228;

    // 0x1410bd92a: xor rdi, rax
    rdi = t16;

    // 0x1410bd92d: imul rdi, rax
    rdi = t17;

    // 0x1410bd931: mov rsi, rdi
    rsi = v4243;

    // 0x1410bd934: shr rsi, 0x3c
    rsi = t18;

    // 0x1410bd938: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2794;

    // 0x1410bd947: mov rdx, rdi
    rdx = v4243;

    // 0x1410bd94d: shr rdx, cl
    rdx = t19;

    // 0x1410bd950: mov ecx, esi
    rcx = t20;

    // 0x1410bd952: shr rdx, cl
    rdx = t21;

    // 0x1410bd955: xor rdx, rdi
    rdx = t22;

    // 0x1410bd962: mov r8, r10
    r8 = v4234;

    // 0x1410bd965: mov r14, r10
    r14 = v4234;

    // 0x1410bd968: xor r8, rdi
    r8 = t23;

    // 0x1410bd96b: imul r8, rdi
    r8 = t24;

    // 0x1410bd96f: mov rsi, r8
    rsi = v4316;

    // 0x1410bd972: shr rsi, 0x3c
    rsi = t25;

    // 0x1410bd976: mov r10, r8
    r10 = v4316;

    // 0x1410bd97c: shr r10, cl
    r10 = t26;

    // 0x1410bd97f: mov ecx, esi
    rcx = t27;

    // 0x1410bd981: shr r10, cl
    r10 = t28;

    // 0x1410bd984: imul rdx, rax
    rdx = t29;

    // 0x1410bd988: xor r10, r8
    r10 = t30;

    // 0x1410bd98b: imul r10, rdi
    r10 = t31;

    // 0x1410bd98f: xor rdx, r10
    rdx = t32;

    // 0x1410bd99c: mov rdi, r14
    rdi = v4307;

    // 0x1410bd9a6: xor rdi, rax
    rdi = t33;

    // 0x1410bd9a9: imul rdi, rax
    rdi = t34;

    // 0x1410bd9ad: mov rsi, rdi
    rsi = v4394;

    // 0x1410bd9b0: shr rsi, 0x3c
    rsi = t35;

    // 0x1410bd9b4: mov r8, rdi
    r8 = v4394;

    // 0x1410bd9be: shr r8, cl
    r8 = t36;

    // 0x1410bd9c1: mov ecx, esi
    rcx = t37;

    // 0x1410bd9c3: shr r8, cl
    r8 = t38;

    // 0x1410bd9d0: xor rcx, rdx
    rcx = t39;

    // 0x1410bd9d3: xor r8, rdi
    r8 = t40;

    // 0x1410bd9d6: imul r8, rax
    r8 = t41;

    // 0x1410bd9da: xor r8, r10
    r8 = t42;

    // 0x1410bd9ee: xor rax, r8
    rax = t43;

    // 0x1410bd9fd: mov r11, qword ptr [rbp - 0x50]
    r11 = v3121;

    // 0x1410bda06: or rax, rcx
    rax = t44;

    // 0x1410bda09: sete al
    rax = t45;

    // 0x1410bda16: mov r8, r14
    r8 = v4307;

    // 0x1410bda19: xor r8, rdi
    r8 = t46;

    // 0x1410bda1c: imul r8, rdi
    r8 = t47;

    // 0x1410bda20: mov rsi, r8
    rsi = v4535;

    // 0x1410bda23: shr rsi, 0x3c
    rsi = t48;

    // 0x1410bda27: mov r9, r8
    r9 = v4535;

    // 0x1410bda2d: shr r9, cl
    r9 = t49;

    // 0x1410bda30: mov ecx, esi
    rcx = t50;

    // 0x1410bda32: shr r9, cl
    r9 = t51;

    // 0x1410bda35: xor r9, r8
    r9 = t52;

    // 0x1410bda38: imul r9, rdi
    r9 = t53;

    // 0x1410bda3c: and al, r11b
    rax = t54;

    // 0x1410bda3f: xor r9, r10
    r9 = t55;

    // 0x1410bda54: sete cl
    rcx = t56;

    // 0x1410bda57: movzx eax, al
    rax = t57;

    // 0x1410bda5a: and ecx, eax
    rcx = t58;

    // 0x1410bda60: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3522;

    // 0x1410bda6f: mov rdx, rcx
    rdx = v4613;

    // 0x1410bda72: or rdx, rax
    rdx = t59;

    // 0x1410bda75: mov rsi, rdx
    rsi = v4655;

    // 0x1410bda7c: mov cl, byte ptr [rbp - 0x60]
    rcx = t60;

    // 0x1410bda7f: mov dl, byte ptr [rbp - 0x30]
    rdx = t61;

    // 0x1410bda82: or cl, dl
    rcx = t60;

    // 0x1410bda9a: mov rcx, rsi
    rcx = v4662;

    // 0x1410bda9d: or rcx, rdx
    rcx = t62;

    // 0x1410bdaa3: or rcx, rax
    rcx = v4728;

    // 0x1410bdaa6: or rcx, r12
    rcx = t63;

    // 0x1410bdab3: imul rax, rcx
    rax = t64;

    // 0x1410bdac1: add rdx, rax
    rdx = t65;

    // 0x1410bdace: imul rax, rcx
    rax = t66;

    // 0x1410bdadc: add rcx, rax
    rcx = t67;

    // 0x1410bdadf: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1410bdb04: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1410bdb0b: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1410bdb16: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1410bdb1e: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1410bdb2c: mov r9, qword ptr [rax + 0xa8]
    r9 = v2315;

    // 0x1410bdb33: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1410bdb41: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1410bdb4f: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x1410bdb5d: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1410bdb6b: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1410bdb79: mov r10, qword ptr [rbp - 0x88]
    r10 = v3070;

    // 0x1410bdb86: mov r8, qword ptr [rbp - 0x58]
    r8 = v3210;

    // 0x1410bdbd8: mov r8, qword ptr [rbp - 0x40]
    r8 = v2794;

    // 0x1410bdbdf: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1410bdbe6: add eax, 0x20
    rax = t68;

    // 0x1410bdbee: and eax, ecx
    rax = t69;

    // 0x1410bdbf5: setb cl
    rcx = t70;

    // 0x1410bdbf8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2837;

    // 0x1410bdbfc: add edx, ecx
    rdx = t71;

    // 0x1410bdbfe: mov rdi, rdx
    rdi = v5132;

    // 0x1410bdc01: shl rdi, 0x1a
    rdi = t72;

    // 0x1410bdc05: or rdi, rax
    rdi = t73;

    // 0x1410bdc10: sete al
    rax = t74;

    // 0x1410bdc13: and eax, ecx
    rax = t75;

    // 0x1410bdc15: add eax, dword ptr [rbp - 0x90]
    rax = t76;

    // 0x1410bdc1b: shl rax, 0x34
    rax = t77;

    // 0x1410bdc29: and rdi, rcx
    rdi = t78;

    // 0x1410bdc2c: or rdi, rax
    rdi = t79;

    // 0x1410bdc33: mov rcx, rdi
    rcx = v5205;

    // 0x1410bdc36: sub rcx, rax
    rcx = t80;

    // 0x1410bdc43: add rcx, rdx
    rcx = t81;

    // 0x1410bdc57: mov r11, rsi
    r11 = v5236;

    // 0x1410bdc71: mov r10, qword ptr [rbp - 0x20]
    r10 = v3009;

    // 0x1410bdc75: imul rcx, r10
    rcx = v5226;

    // 0x1410bdc79: mov rax, r11
    rax = v5265;

    // 0x1410bdc7c: sub rax, rcx
    rax = t82;

    // 0x1410bdc7f: imul rax, qword ptr [rbp - 0x10]
    rax = v5302;

    // 0x1410bdc84: add rcx, rdx
    rcx = t83;

    // 0x1410bdca7: imul rcx, r10
    rcx = v5343;

    // 0x1410bdcc5: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3856;

    // 0x1410bdcdf: mov r10, r12
    r10 = v5377;

    // 0x1410bdce5: mov r12, rdx
    r12 = v5373;

    // 0x1410bdcec: mov r9, r10
    r9 = v5406;

    // 0x1410bdcef: mov r13, r10
    r13 = v5406;

    // 0x1410bdd19: mov rax, r9
    rax = v5500;

    // 0x1410bdd27: mov rcx, r13
    rcx = v5426;

    // 0x1410bdd70: or rcx, rdx
    rcx = v5636;

    // 0x1410bdd73: mov rsi, rcx
    rsi = v5650;

    // 0x1410bdd78: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4841;

    // 0x1410bdd7e: lea r13d, [rbx + rcx]
    r13 = t84;

    // 0x1410bdd82: mov r8, rcx
    r8 = v5661;

    // 0x1410bdd85: mov ecx, r13d
    rcx = t84;

    // 0x1410bdd88: sub r13d, eax
    r13 = t84;

    // 0x1410bdd8b: sub r13d, eax
    r13 = t84;

    // 0x1410bdd99: and ecx, r9d
    rcx = t85;

    // 0x1410bdd9c: and r13d, r9d
    r13 = t86;

    // 0x1410bdd9f: mov r9, rsi
    r9 = v5657;

    // 0x1410bdda9: sub rdi, rsi
    rdi = t87;

    // 0x1410bddac: mov r12, qword ptr [rbp - 0x20]
    r12 = v3009;

    // 0x1410bddb0: imul rdi, r12
    rdi = v5733;

    // 0x1410bddc5: sub rsi, rdi
    rsi = t88;

    // 0x1410bddc8: mov r9, qword ptr [rbp - 0x10]
    r9 = v2990;

    // 0x1410bddcc: imul rsi, r9
    rsi = v5768;

    // 0x1410bdddc: shr r8d, 0x15
    r8 = t89;

    // 0x1410bddec: adc r8w, si
    r8 = t90;

    // 0x1410bddf0: sub r8d, eax
    r8 = t91;

    // 0x1410bddf3: shl r8d, 0x15
    r8 = t92;

    // 0x1410bddf7: sub r13d, ebx
    r13 = t86;

    // 0x1410bddfa: add r13d, r8d
    r13 = t93;

    // 0x1410bddfd: imul r13d, r12d
    r13 = t93;

    // 0x1410bde01: add r13d, ebx
    r13 = t93;

    // 0x1410bde0e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2794;

    // 0x1410bde25: imul rdx, r12
    rdx = v5916;

    // 0x1410bde2c: imul r11, r9
    r11 = v5928;

    // 0x1410bde53: mov r9, rcx
    r9 = v5975;

    // 0x1410bde95: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4908;

    // 0x1410bde9c: add eax, esi
    rax = t94;

    // 0x1410bde9e: add eax, 0x3cfdc411
    rax = t95;

    // 0x1410bdea3: and ecx, eax
    rcx = t96;

    // 0x1410bdea5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4869;

    // 0x1410bdeac: sub rsi, rcx
    rsi = t97;

    // 0x1410bdeaf: add rdx, rsi
    rdx = t98;

    // 0x1410bdebf: add rdi, rsi
    rdi = t99;

    // 0x1410bdec2: imul rdx, r12
    rdx = v6095;

    // 0x1410bdec6: add rcx, rdx
    rcx = t100;

    // 0x1410bdec9: sub rdi, rdx
    rdi = t101;

    // 0x1410bded6: add rsi, rdi
    rsi = t102;

    // 0x1410bded9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3121;

    // 0x1410bdedd: imul r9, rdx
    r9 = v5983;

    // 0x1410bdee8: imul rsi, rdx
    rsi = v6142;

    // 0x1410bdeec: add rsi, rcx
    rsi = t103;

    // 0x1410bdef6: mov rcx, r8
    rcx = v5897;

    // 0x1410bdf07: and edx, eax
    rdx = t104;

    // 0x1410bdf13: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3856;

    // 0x1410bdf1a: mov r8, r11
    r8 = v6219;

    // 0x1410bdf24: mov rsi, r8
    rsi = v6230;

    // 0x1410bdf2d: mov r9, rcx
    r9 = v6190;

    // 0x1410bdf36: mov rdi, r8
    rdi = v6230;

    // 0x1410bdf46: mov r15, r9
    r15 = v6245;

    // 0x1410bdf4f: sub ecx, edx
    rcx = t105;

    // 0x1410bdf51: mov r10d, ecx
    r10 = t105;

    // 0x1410bdf65: mov rdx, r11
    rdx = v6219;

    // 0x1410bdf6f: mov rsi, rdx
    rsi = v6326;

    // 0x1410bdf76: mov r8, rdx
    r8 = v6326;

    // 0x1410bdfa4: mov r8, r11
    r8 = v6219;

    // 0x1410bdfa7: mov r14, r11
    r14 = v6219;

    // 0x1410bdfb1: mov rsi, r8
    rsi = v6399;

    // 0x1410bdfb8: mov r9, r8
    r9 = v6399;

    // 0x1410bdfdc: add r10d, 0x445503e8
    r10 = t106;

    // 0x1410bdfe3: shr r10d, 0x1f
    r10 = t107;

    // 0x1410bdfe7: mov r11d, r10d
    r11 = t107;

    // 0x1410be007: mov r8, r14
    r8 = v6390;

    // 0x1410be011: mov rsi, r8
    rsi = v6523;

    // 0x1410be018: mov r9, r8
    r9 = v6523;

    // 0x1410be051: mov r9, rax
    r9 = v6612;

    // 0x1410be061: mov rax, qword ptr [rbp - 0x68]
    rax = v3464;

    // 0x1410be06d: mov r10, rax
    r10 = v6650;

    // 0x1410be07e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3210;

    // 0x1410be082: xor rcx, rax
    rcx = v6670;

    // 0x1410be089: mov rsi, rcx
    rsi = v6681;

    // 0x1410be090: mov r8, rcx
    r8 = v6681;

    // 0x1410be093: mov rdx, rcx
    rdx = v6681;

    // 0x1410be0b2: mov rsi, r8
    rsi = v6727;

    // 0x1410be0bc: mov rax, rdi
    rax = v6603;

    // 0x1410be0bf: or eax, r11d
    rax = t107;

    // 0x1410be0d5: imul rdi, rax
    rdi = t108;

    // 0x1410be0d9: mov r15, rax
    r15 = v6749;

    // 0x1410be0e6: add r8, rdi
    r8 = t109;

    // 0x1410be0e9: imul r8, r9
    r8 = v6770;

    // 0x1410be0ed: sub rdi, r8
    rdi = t110;

    // 0x1410be0fd: add rbx, rdi
    rbx = t111;

    // 0x1410be104: sub rdi, rbx
    rdi = v6782;

    // 0x1410be111: add rdx, rdi
    rdx = t112;

    // 0x1410be114: mov r14, qword ptr [rbp - 0x30]
    r14 = v4713;

    // 0x1410be118: imul rdx, r14
    rdx = v6822;

    // 0x1410be11c: mov r9, rdi
    r9 = v6812;

    // 0x1410be11f: sub r9, rdx
    r9 = t113;

    // 0x1410be12c: add rsi, r9
    rsi = t114;

    // 0x1410be12f: mov rax, qword ptr [rbp - 0x78]
    rax = v4486;

    // 0x1410be133: imul rsi, rax
    rsi = v6848;

    // 0x1410be137: sub r9, rsi
    r9 = t115;

    // 0x1410be144: mov r10, qword ptr [rbp - 0x138]
    r10 = v4307;

    // 0x1410be14b: xor r10, r11
    r10 = t116;

    // 0x1410be14e: imul r10, r11
    r10 = t117;

    // 0x1410be152: mov rax, r10
    rax = v6881;

    // 0x1410be155: shr rax, 0x3c
    rax = t118;

    // 0x1410be159: mov r12, r10
    r12 = v6881;

    // 0x1410be15f: shr r12, cl
    r12 = t119;

    // 0x1410be162: mov ecx, eax
    rcx = t120;

    // 0x1410be164: shr r12, cl
    r12 = t121;

    // 0x1410be171: add rax, r9
    rax = t122;

    // 0x1410be174: xor r12, r10
    r12 = t123;

    // 0x1410be177: imul r12, r11
    r12 = t124;

    // 0x1410be17b: xor r12, qword ptr [rbp - 0x140]
    r12 = t125;

    // 0x1410be189: imul rax, qword ptr [rbp - 0x18]
    rax = v6917;

    // 0x1410be18e: add rdi, r12
    rdi = t126;

    // 0x1410be191: sub rdi, rdx
    rdi = t127;

    // 0x1410be194: sub rdi, rsi
    rdi = t128;

    // 0x1410be197: sub rdi, rax
    rdi = t129;

    // 0x1410be1a4: add rcx, rdi
    rcx = t130;

    // 0x1410be1b5: mov rdi, r15
    rdi = v6766;

    // 0x1410be1b8: imul rdi, r9
    rdi = t131;

    // 0x1410be1bc: add rdi, qword ptr [rbp - 0x70]
    rdi = t132;

    // 0x1410be1c0: add rdi, r8
    rdi = t133;

    // 0x1410be1c3: add rdi, rbx
    rdi = v7027;

    // 0x1410be1c6: add rdi, rdx
    rdi = t134;

    // 0x1410be1c9: add rdi, rsi
    rdi = t135;

    // 0x1410be1cc: add rdi, rax
    rdi = t136;

    // 0x1410be1d9: add rax, rdi
    rax = t137;

    // 0x1410be1dc: imul rcx, qword ptr [rbp - 0x80]
    rcx = t138;

    // 0x1410be1e1: add rax, rcx
    rax = t139;

    // 0x1410be1f2: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x1410be20d: mov rdx, r12
    rdx = v7124;

    // 0x1410be210: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4828;

    // 0x1410be217: sub rdx, rdi
    rdx = t140;

    // 0x1410be21a: imul rdx, r15
    rdx = t141;

    // 0x1410be21e: mov r9d, dword ptr [rbp - 0xd8]
    r9 = t142;

    // 0x1410be225: lea rax, [rdi + rdx]
    rax = t143;

    // 0x1410be229: sub r9, rax
    r9 = t144;

    // 0x1410be22c: imul r9, qword ptr [rbp - 0x10]
    r9 = v7153;

    // 0x1410be231: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6650;

    // 0x1410be235: or rsi, r14
    rsi = v6830;

    // 0x1410be238: lea rcx, [rdx + r9]
    rcx = t145;

    // 0x1410be23c: neg rcx
    rcx = t146;

    // 0x1410be23f: imul rcx, rsi
    rcx = v7176;

    // 0x1410be268: sub rsi, rdi
    rsi = t147;

    // 0x1410be26b: sub rsi, r9
    rsi = t148;

    // 0x1410be26e: sub rsi, rdx
    rsi = t149;

    // 0x1410be271: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4895;

    // 0x1410be278: sub rdx, rax
    rdx = t150;

    // 0x1410be27b: sub rdx, r9
    rdx = t151;

    // 0x1410be27e: add r9, rax
    r9 = t152;

    // 0x1410be281: sub rsi, rcx
    rsi = t153;

    // 0x1410be284: sub rdx, rcx
    rdx = t154;

    // 0x1410be287: add r9, rcx
    r9 = t155;

    // 0x1410be28a: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7279;

    // 0x1410be28f: sub rdx, rsi
    rdx = t156;

    // 0x1410be292: add r9, rsi
    r9 = t157;

    // 0x1410be295: imul rdx, qword ptr [rbp - 0x38]
    rdx = t158;

    // 0x1410be29a: add r9, rdx
    r9 = t159;

    // 0x1410be2a9: mov r14, qword ptr [rbp - 0x148]
    r14 = v4854;

    // 0x1410be2b0: mov ecx, r14d
    rcx = t160;

    // 0x1410be2b3: and ecx, eax
    rcx = t161;

    // 0x1410be2b5: add ecx, ecx
    rcx = t162;

    // 0x1410be2b7: lea edx, [r14 + rax]
    rdx = t163;

    // 0x1410be2c0: and edx, edi
    rdx = t164;

    // 0x1410be2c2: neg ecx
    rcx = t165;

    // 0x1410be2c4: lea esi, [r14 + rcx]
    rsi = t166;

    // 0x1410be2c8: add esi, 0x19d21fd
    rsi = t167;

    // 0x1410be2ce: and esi, edi
    rsi = t168;

    // 0x1410be2d0: mov r11, r14
    r11 = v7348;

    // 0x1410be2d3: shr r11, 0x1a
    r11 = t169;

    // 0x1410be2d7: mov rcx, r14
    rcx = v7348;

    // 0x1410be2da: shr rcx, 0x19
    rcx = t170;

    // 0x1410be2de: and ecx, 0x3455a76
    rcx = t171;

    // 0x1410be2e8: setb bl
    rbx = t172;

    // 0x1410be2f0: seta r9b
    r9 = t173;

    // 0x1410be2f4: add r11d, ebx
    r11 = t174;

    // 0x1410be2fc: lea r8d, [r11 + rax]
    r8 = t175;

    // 0x1410be300: mov edi, r8d
    rdi = t175;

    // 0x1410be309: and edi, r15d
    rdi = t176;

    // 0x1410be30c: sub r8d, ecx
    r8 = t177;

    // 0x1410be30f: sub r8d, r9d
    r8 = t178;

    // 0x1410be312: and r15d, r8d
    r15 = t179;

    // 0x1410be315: shl r8, 0x1a
    r8 = t180;

    // 0x1410be319: or rsi, r8
    rsi = t181;

    // 0x1410be31c: mov r8, r14
    r8 = v7348;

    // 0x1410be31f: shr r8, 0x34
    r8 = t182;

    // 0x1410be323: shr r14, 0x33
    r14 = t183;

    // 0x1410be327: and r14d, 0x383
    r14 = t184;

    // 0x1410be332: setb dl
    rdx = t185;

    // 0x1410be33e: sete al
    rax = t186;

    // 0x1410be341: and eax, ebx
    rax = t187;

    // 0x1410be343: or eax, edx
    rax = t188;

    // 0x1410be34a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5657;

    // 0x1410be351: mov r11, qword ptr [rbp - 0x100]
    r11 = v5743;

    // 0x1410be358: lea rdi, [r11 + rdi]
    rdi = t189;

    // 0x1410be35c: seta dl
    rdx = t190;

    // 0x1410be35f: mov r11, qword ptr [rbp - 0x110]
    r11 = v5778;

    // 0x1410be36a: or ecx, r9d
    rcx = t191;

    // 0x1410be36d: neg ecx
    rcx = t192;

    // 0x1410be377: sete dil
    rdi = t193;

    // 0x1410be37b: and edi, r9d
    rdi = t194;

    // 0x1410be37e: or edi, edx
    rdi = t195;

    // 0x1410be380: add edi, r14d
    rdi = t196;

    // 0x1410be383: add eax, r8d
    rax = t197;

    // 0x1410be386: sub eax, edi
    rax = t198;

    // 0x1410be392: and rsi, rcx
    rsi = t199;

    // 0x1410be395: add eax, 0x9c1
    rax = t200;

    // 0x1410be39a: shl rax, 0x34
    rax = t201;

    // 0x1410be39e: or rsi, rax
    rsi = t202;

    // 0x1410be3ae: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3856;

    // 0x1410be3b5: mov rcx, rbx
    rcx = v7760;

    // 0x1410be3d0: lea rcx, [rdx + rax]
    rcx = v7753;

    // 0x1410be3eb: mov r9, qword ptr [rbp - 0x68]
    r9 = v6650;

    // 0x1410be3ef: or r11, r9
    r11 = v7803;

    // 0x1410be3f2: mov r10, qword ptr [rbp - 0x28]
    r10 = v4841;

    // 0x1410be3f6: sub r10, rsi
    r10 = t203;

    // 0x1410be3f9: mov rcx, r11
    rcx = v7805;

    // 0x1410be400: add rsi, rcx
    rsi = v7744;

    // 0x1410be403: sub rdi, rsi
    rdi = t204;

    // 0x1410be410: add r8, rdi
    r8 = t205;

    // 0x1410be413: sub rax, rsi
    rax = t206;

    // 0x1410be416: add rax, rdx
    rax = v7854;

    // 0x1410be419: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4713;

    // 0x1410be41d: imul r8, rdi
    r8 = v7846;

    // 0x1410be421: sub rax, r8
    rax = t207;

    // 0x1410be42e: add rdx, rax
    rdx = t208;

    // 0x1410be431: add rsi, r8
    rsi = t209;

    // 0x1410be434: add r8, rcx
    r8 = v7872;

    // 0x1410be437: mov rcx, r10
    rcx = v7814;

    // 0x1410be43a: sub rcx, r8
    rcx = t210;

    // 0x1410be43d: mov rax, qword ptr [rbp - 0x78]
    rax = v4486;

    // 0x1410be441: imul rdx, rax
    rdx = v7886;

    // 0x1410be445: add rsi, rdx
    rsi = t211;

    // 0x1410be448: sub rcx, rdx
    rcx = t212;

    // 0x1410be44b: imul rcx, qword ptr [rbp - 0x38]
    rcx = t213;

    // 0x1410be450: add rcx, rsi
    rcx = t214;

    // 0x1410be461: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4867;

    // 0x1410be487: mov r8, rbx
    r8 = v7760;

    // 0x1410be48a: mov rdx, rbx
    rdx = v7760;

    // 0x1410be490: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6612;

    // 0x1410be494: or rcx, rdi
    rcx = v8001;

    // 0x1410be49b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6766;

    // 0x1410be49f: or rbx, rcx
    rbx = t215;

    // 0x1410be4a2: or rbx, r9
    rbx = v8023;

    // 0x1410be4a5: or rbx, rax
    rbx = t216;

    // 0x1410be4a8: imul rbx, rdx
    rbx = t217;

    // 0x1410be4cd: mov r13, r8
    r13 = v7989;

    // 0x1410be4de: mov rax, qword ptr [rbp - 0x128]
    rax = v5993;

    // 0x1410be4e5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6152;

    // 0x1410be4ec: mov r10, qword ptr [rbp - 0x118]
    r10 = v6171;

    // 0x1410be54b: sub rcx, rbx
    rcx = t218;

    // 0x1410be54e: sub rax, rbx
    rax = t219;

    // 0x1410be551: add rbx, r15
    rbx = t220;

    // 0x1410be554: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8257;

    // 0x1410be559: sub rax, rcx
    rax = t221;

    // 0x1410be55c: add rbx, rcx
    rbx = t222;

    // 0x1410be569: add r13, rbx
    r13 = t223;

    // 0x1410be56c: imul rax, qword ptr [rbp - 0x80]
    rax = t224;

    // 0x1410be571: add r13, rax
    r13 = t225;

    // 0x1410be582: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4882;

    // 0x1410be589: sub rbx, rax
    rbx = t226;

    // 0x1410be596: add rbx, rcx
    rbx = t227;

    // 0x1410be5a8: mov r8, rsi
    r8 = v8356;

    // 0x1410be5e0: or r8, r9
    r8 = v8436;

    // 0x1410be5f1: add rax, r11
    rax = v8325;

    // 0x1410be5fd: sub rbx, r11
    rbx = v8344;

    // 0x1410be600: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4713;

    // 0x1410be604: imul rdi, rdx
    rdi = v8479;

    // 0x1410be60b: sub rbx, rdi
    rbx = t228;

    // 0x1410be611: mov r14, qword ptr [rbp - 0x78]
    r14 = v4486;

    // 0x1410be615: imul rcx, r14
    rcx = v8509;

    // 0x1410be619: sub rbx, rcx
    rbx = t229;

    // 0x1410be62c: imul rbx, qword ptr [rbp - 0x38]
    rbx = t230;

    // 0x1410be631: add rax, rbx
    rax = t231;

    // 0x1410be63e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3085;

    // 0x1410be645: mov rbx, r9
    rbx = v8579;

    // 0x1410be64c: lea rsi, [r12 + rbx]
    rsi = v7124;

    // 0x1410be650: imul rsi, qword ptr [rbp - 0x20]
    rsi = t232;

    // 0x1410be655: mov r15, qword ptr [rbp - 0x68]
    r15 = v6650;

    // 0x1410be659: mov rdi, r15
    rdi = v8593;

    // 0x1410be65c: or rdi, qword ptr [rbp - 0x10]
    rdi = v6612;

    // 0x1410be66e: sub r8, rsi
    r8 = t233;

    // 0x1410be671: imul r8, rdi
    r8 = v8610;

    // 0x1410be675: add r8, rsi
    r8 = t234;

    // 0x1410be686: add r11, r8
    r11 = v8622;

    // 0x1410be690: sub rcx, r8
    rcx = t235;

    // 0x1410be693: sub rbx, r8
    rbx = t235;

    // 0x1410be696: imul rcx, rdx
    rcx = v8655;

    // 0x1410be69a: add r11, rcx
    r11 = t236;

    // 0x1410be6af: add rsi, rbx
    rsi = v8663;

    // 0x1410be6b2: add rdi, rbx
    rdi = v8663;

    // 0x1410be6b5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7210;

    // 0x1410be6b9: lea r8, [rdx + rbx]
    r8 = t237;

    // 0x1410be6bd: sub r8, rcx
    r8 = t238;

    // 0x1410be6c6: imul r8, r14
    r8 = v8711;

    // 0x1410be6ca: add r11, r8
    r11 = t239;

    // 0x1410be6cd: sub rsi, r8
    rsi = t240;

    // 0x1410be6d0: sub rdi, r8
    rdi = t240;

    // 0x1410be6d3: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8747;

    // 0x1410be6d8: add r11, rsi
    r11 = t241;

    // 0x1410be6db: sub rdi, rsi
    rdi = t242;

    // 0x1410be6de: imul rdi, qword ptr [rbp - 0x80]
    rdi = t243;

    // 0x1410be6e3: add rdi, r11
    rdi = t244;

    // 0x1410be6f0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7104;

    // 0x1410be6fa: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4908;

    // 0x1410be701: add r11, rcx
    r11 = t245;

    // 0x1410be704: mov edx, dword ptr [rbp - 0x88]
    rdx = t107;

    // 0x1410be70a: xor dl, 1
    rdx = t246;

    // 0x1410be70f: mov r8, qword ptr [rbp - 0x90]
    r8 = v6583;

    // 0x1410be71a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x1410be721: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7081;

    // 0x1410be728: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7327;

    // 0x1410be733: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7946;

    // 0x1410be74d: mov rax, qword ptr [rbp - 0x168]
    rax = v4785;

    // 0x1410be75b: mov rax, qword ptr [rbp - 0x160]
    rax = v4800;

    // 0x1410be769: mov rbx, r8
    rbx = v8842;

    // 0x1410be770: movzx eax, dl
    rax = t247;

    // 0x1410be773: and eax, esi
    rax = t248;

    // 0x1410be775: or rax, qword ptr [rbp - 0x60]
    rax = t249;

    // 0x1410be779: or rax, r15
    rax = v8958;

    // 0x1410be77c: mov r13, r15
    r13 = v8593;

    // 0x1410be77f: imul rax, r11
    rax = t250;

    // 0x1410be783: add r9, rax
    r9 = t251;

    // 0x1410be786: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7190;

    // 0x1410be78d: sub rdi, r9
    rdi = t252;

    // 0x1410be79a: add rsi, rdi
    rsi = t253;

    // 0x1410be79d: add rcx, qword ptr [rbp - 0xd0]
    rcx = v8799;

    // 0x1410be7a4: mov r15, r14
    r15 = v8533;

    // 0x1410be7a7: imul rsi, r14
    rsi = v8998;

    // 0x1410be7ab: sub rcx, rax
    rcx = t254;

    // 0x1410be7ae: sub rcx, rsi
    rcx = t255;

    // 0x1410be7b1: imul rcx, qword ptr [rbp - 0x38]
    rcx = t256;

    // 0x1410be7b6: add rax, r12
    rax = t257;

    // 0x1410be7b9: add rax, rsi
    rax = t258;

    // 0x1410be7bc: add rax, rcx
    rax = t259;

    // 0x1410be7d0: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4921;

    // 0x1410be7d7: mov r11, rdi
    r11 = v9077;

    // 0x1410be7da: imul r11, rax
    r11 = t260;

    // 0x1410be7de: add r12, r11
    r12 = t261;

    // 0x1410be7e1: mov r14, qword ptr [rbp - 0x20]
    r14 = v6766;

    // 0x1410be7e5: imul r12, r14
    r12 = t262;

    // 0x1410be7e9: mov rcx, r11
    rcx = v9081;

    // 0x1410be7ec: sub rcx, r12
    rcx = t263;

    // 0x1410be7ef: add rcx, qword ptr [rbp - 0xf0]
    rcx = t264;

    // 0x1410be800: imul r9, rdi
    r9 = t265;

    // 0x1410be80e: imul rsi, rdi
    rsi = t266;

    // 0x1410be815: imul rax, rdi
    rax = t267;

    // 0x1410be819: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9109;

    // 0x1410be81e: lea rdi, [r12 + rcx]
    rdi = t268;

    // 0x1410be822: sub rsi, rdi
    rsi = t269;

    // 0x1410be825: sub rax, rdi
    rax = t270;

    // 0x1410be828: sub r11, rdi
    r11 = t271;

    // 0x1410be82b: mov r8, qword ptr [rbp - 0x50]
    r8 = v7210;

    // 0x1410be82f: add r8, r11
    r8 = t272;

    // 0x1410be840: lea rdx, [r11 + r10]
    rdx = t273;

    // 0x1410be844: add rdi, r11
    rdi = t274;

    // 0x1410be847: add r12, r9
    r12 = t275;

    // 0x1410be84a: add r12, rcx
    r12 = t276;

    // 0x1410be851: sub rax, rsi
    rax = v9154;

    // 0x1410be854: mov rcx, r8
    rcx = v9172;

    // 0x1410be857: sub rcx, rsi
    rcx = v9224;

    // 0x1410be85a: sub rdx, rsi
    rdx = v9186;

    // 0x1410be85d: sub rdi, rsi
    rdi = v9188;

    // 0x1410be860: add r12, rsi
    r12 = v9204;

    // 0x1410be863: mov r8, qword ptr [rbp - 0x30]
    r8 = v4713;

    // 0x1410be867: imul rax, r8
    rax = v9216;

    // 0x1410be86b: sub rcx, rax
    rcx = t277;

    // 0x1410be86e: sub rdx, rax
    rdx = t278;

    // 0x1410be871: sub rdi, rax
    rdi = t279;

    // 0x1410be874: add r12, rax
    r12 = t280;

    // 0x1410be877: imul rcx, r15
    rcx = v9264;

    // 0x1410be87b: sub rdx, rcx
    rdx = t281;

    // 0x1410be87e: sub rdi, rcx
    rdi = t282;

    // 0x1410be881: add r12, rcx
    r12 = t283;

    // 0x1410be884: imul rdx, qword ptr [rbp - 0x18]
    rdx = v9300;

    // 0x1410be889: sub rdi, rdx
    rdi = t284;

    // 0x1410be88c: add r12, rdx
    r12 = t285;

    // 0x1410be88f: mov r9, qword ptr [rbp - 0x80]
    r9 = v4613;

    // 0x1410be893: imul rdi, r9
    rdi = t286;

    // 0x1410be897: add r12, rdi
    r12 = t287;

    // 0x1410be8a1: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4869;

    // 0x1410be8a8: mov rcx, r11
    rcx = v9369;

    // 0x1410be8ab: mov r10, qword ptr [rbp - 0x70]
    r10 = v4815;

    // 0x1410be8bc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2794;

    // 0x1410be8d3: mov rax, qword ptr [rbp - 0xb0]
    rax = v6727;

    // 0x1410be8dd: imul rdx, r14
    rdx = t288;

    // 0x1410be8e1: sub rax, rdx
    rax = t289;

    // 0x1410be8e4: mov rsi, rax
    rsi = v9426;

    // 0x1410be8f1: add rax, rsi
    rax = t290;

    // 0x1410be8f8: mov r12, r13
    r12 = v8972;

    // 0x1410be8fb: add rax, rdx
    rax = v9422;

    // 0x1410be90b: sub rcx, rax
    rcx = t291;

    // 0x1410be90e: add rcx, rdx
    rcx = t292;

    // 0x1410be91b: sub rdx, rax
    rdx = t293;

    // 0x1410be91e: imul rdx, r8
    rdx = v9487;

    // 0x1410be922: mov r13, r8
    r13 = v9258;

    // 0x1410be925: sub rcx, rdx
    rcx = t294;

    // 0x1410be932: add rsi, rcx
    rsi = t295;

    // 0x1410be935: mov rcx, r10
    rcx = v9373;

    // 0x1410be93b: imul rsi, r15
    rsi = v9511;

    // 0x1410be93f: mov rdi, rcx
    rdi = v9521;

    // 0x1410be942: sub rdi, rax
    rdi = t296;

    // 0x1410be945: sub rdi, rdx
    rdi = t297;

    // 0x1410be948: sub rdi, rsi
    rdi = t298;

    // 0x1410be955: add r8, rdi
    r8 = t299;

    // 0x1410be958: add rax, r10
    rax = t300;

    // 0x1410be95b: mov rdi, r10
    rdi = v9373;

    // 0x1410be95e: add rax, rdx
    rax = t301;

    // 0x1410be961: add rax, rsi
    rax = t302;

    // 0x1410be96e: add rdx, rax
    rdx = t303;

    // 0x1410be971: imul r8, r9
    r8 = t304;

    // 0x1410be975: add rdx, r8
    rdx = t305;

    // 0x1410be9a3: imul r10, r14
    r10 = t306;

    // 0x1410be9a7: add r10, r11
    r10 = t307;

    // 0x1410be9c4: imul rax, r9
    rax = t308;

    // 0x1410be9c8: add rcx, rax
    rcx = t309;

    // 0x1410be9f0: add rax, qword ptr [rbp - 0xb8]
    rax = t310;

    // 0x1410bea10: imul r8, r14
    r8 = t311;

    // 0x1410bea1e: add rax, r8
    rax = t312;

    // 0x1410bea21: imul rax, qword ptr [rbp - 0x10]
    rax = v9785;

    // 0x1410bea26: sub r8, rax
    r8 = t313;

    // 0x1410bea33: add rcx, r8
    rcx = t314;

    // 0x1410bea3a: sub r8, rcx
    r8 = v9797;

    // 0x1410bea47: add rdx, r8
    rdx = t315;

    // 0x1410bea4a: imul rdx, r13
    rdx = v9829;

    // 0x1410bea4e: sub r8, rdx
    r8 = t316;

    // 0x1410bea5b: add rsi, r8
    rsi = t317;

    // 0x1410bea5e: imul rsi, r15
    rsi = v9851;

    // 0x1410bea62: sub r8, rsi
    r8 = t318;

    // 0x1410bea6f: add rdi, r8
    rdi = t319;

    // 0x1410bea72: imul rdi, qword ptr [rbp - 0x18]
    rdi = v9873;

    // 0x1410bea77: sub r8, rdi
    r8 = t320;

    // 0x1410bea7a: mov r11, r8
    r11 = v9885;

    // 0x1410bea87: add r8, r11
    r8 = t321;

    // 0x1410bea8a: imul r8, r9
    r8 = t322;

    // 0x1410bea8e: add r10, rax
    r10 = t323;

    // 0x1410bea91: mov rax, r10
    rax = v9909;

    // 0x1410bea94: add rax, rcx
    rax = v9917;

    // 0x1410bea97: add rax, rdx
    rax = t324;

    // 0x1410bea9a: add rax, rsi
    rax = t325;

    // 0x1410bea9d: add rax, rdi
    rax = t326;

    // 0x1410beaa0: add rax, r8
    rax = t327;

    // 0x1410beaa3: add rax, qword ptr [rbp - 0x58]
    rax = t328;

    // 0x1410beaa7: mov rcx, rax
    rcx = v9959;

    // 0x1410beab4: add rax, rcx
    rax = t329;

    // 0x1410beab7: mov r12, rbx
    r12 = v8942;

    // 0x1410beac1: pop rbp
    rbp = v2057;

    // 0x14047eb74: mov rsp, r12
    rsp = v9979;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8857;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8870;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8315;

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
    r9 = v8569;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8787;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8916;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8929;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9056;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9350;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10063;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10007;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10007;

    // 0x1401b0898: imul rdx, rax
    rdx = t330;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10137;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t331;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10137;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t332;

    // 0x1401b08aa: shr rbx, cl
    rbx = t333;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t334;

    // 0x1401b08b0: imul rbx, rax
    rbx = t335;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t336;

    // 0x1401b08c1: imul rax, rbx
    rax = t337;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t338;

    // 0x1401b08d2: xor rcx, rax
    rcx = t339;

    // 0x1401b08df: imul rax, rbx
    rax = t340;

    // 0x1401b08ed: xor r8, rax
    r8 = t341;

    // 0x1401b08fa: imul rax, rbx
    rax = t342;

    // 0x1401b0905: sub r9, rax
    r9 = t343;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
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
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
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
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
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
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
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
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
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

    // 0x14045bb77: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140210240: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140210251: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410bd4ba: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410bd4d8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1410bd4df: lea r13d, [rax + 0x1c]
    *(bytes<0>*)<sym> = t428;

    // 0x1410bd4e8: and r13d, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x1410bd4f1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t430;
    *(uint8_t*)0x7fff001fed46 = t431;
    *(uint8_t*)0x7fff001fed45 = t432;
    *(uint8_t*)0x7fff001fed44 = t433;
    *(uint8_t*)0x7fff001fed43 = t434;
    *(uint8_t*)0x7fff001fed42 = t435;
    *(uint8_t*)0x7fff001fed41 = t436;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1410bd4fc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t437;
    *(uint8_t*)0x7fff001fedee = t438;
    *(uint8_t*)0x7fff001feded = t439;
    *(uint8_t*)0x7fff001fedec = t440;
    *(uint8_t*)0x7fff001fedeb = t441;
    *(uint8_t*)0x7fff001fedea = t442;
    *(uint8_t*)0x7fff001fede9 = t443;
    *(uint64_t*)0x7fff001fede8 = v2837;

    // 0x1410bd502: cmp r13d, 0x1c
    *(bytes<0>*)<sym> = t444;

    // 0x1410bd509: add ecx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x1410bd519: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t446;
    *(uint8_t*)0x7fff001feda6 = t447;
    *(uint8_t*)0x7fff001feda5 = t448;
    *(uint8_t*)0x7fff001feda4 = t449;
    *(uint8_t*)0x7fff001feda3 = t450;
    *(uint8_t*)0x7fff001feda2 = t451;
    *(uint8_t*)0x7fff001feda1 = t452;
    *(uint64_t*)0x7fff001feda0 = v2897;

    // 0x1410bd522: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t453;

    // 0x1410bd52b: and edx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x1410bd52d: add edx, edi
    *(bytes<0>*)<sym> = t455;

    // 0x1410bd54f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6276f74d2517e16c;

    // 0x1410bd564: cmp r15, rax
    *(bytes<0>*)<sym> = 0x872269b95bddc6b8;

    // 0x1410bd56a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x1410bd578: cmp r15, rax
    *(bytes<0>*)<sym> = 0x872269b95bddc6b7;

    // 0x1410bd586: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2990;

    // 0x1410bd59b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t456;
    *(uint8_t*)0x7fff001fedae = t457;
    *(uint8_t*)0x7fff001fedad = t458;
    *(uint8_t*)0x7fff001fedac = t459;
    *(uint8_t*)0x7fff001fedab = t460;
    *(uint8_t*)0x7fff001fedaa = t461;
    *(uint8_t*)0x7fff001feda9 = t462;
    *(uint64_t*)0x7fff001feda8 = v3070;

    // 0x1410bd5a9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3085;

    // 0x1410bd5ca: cmp r15, rax
    *(bytes<0>*)<sym> = 0x29b1f91a0ff7542c;

    // 0x1410bd5d0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3121;

    // 0x1410bd651: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3210;

    // 0x1410bd6bb: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3322;

    // 0x1410bd6da: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3446;

    // 0x1410bd6e1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3464;

    // 0x1410bd6f4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3486;

    // 0x1410bd6fb: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1410bd710: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3522;

    // 0x1410bd717: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1410bd723: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xf6;
    *(uint8_t*)0x7fff001fedf6 = 0xb;
    *(uint8_t*)0x7fff001fedf5 = 0x1d;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0x8a;
    *(uint8_t*)0x7fff001fedf2 = 0x77;
    *(uint8_t*)0x7fff001fedf1 = 0x29;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x1410bd75d: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xfffffffbff;

    // 0x1410bd769: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1410bd853: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3856;

    // 0x1410bd8a5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4046;

    // 0x1410bd8bf: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x80;
    *(uint64_t*)0x7fff001fecb8 = v4065;

    // 0x1410bd8f9: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x1410bd901: test esi, esi
    *(bytes<0>*)<sym> = 0x1f8000;

    // 0x1410bd906: cmp edx, eax
    *(bytes<0>*)<sym> = 0x803f;

    // 0x1410bd90c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x101;

    // 0x1410bd950: mov ecx, esi
    *(bytes<0>*)<sym> = t463;

    // 0x1410bd97f: mov ecx, esi
    *(bytes<0>*)<sym> = t464;

    // 0x1410bd99f: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t465;
    *(uint8_t*)0x7fff001fecfe = t466;
    *(uint8_t*)0x7fff001fecfd = t467;
    *(uint8_t*)0x7fff001fecfc = t468;
    *(uint8_t*)0x7fff001fecfb = t469;
    *(uint8_t*)0x7fff001fecfa = t470;
    *(uint8_t*)0x7fff001fecf9 = t471;
    *(uint64_t*)0x7fff001fecf8 = v4307;

    // 0x1410bd9ba: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1410bd9c1: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x1410bd9dd: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t473;
    *(uint8_t*)0x7fff001fecf6 = t474;
    *(uint8_t*)0x7fff001fecf5 = t475;
    *(uint8_t*)0x7fff001fecf4 = t476;
    *(uint8_t*)0x7fff001fecf3 = t477;
    *(uint8_t*)0x7fff001fecf2 = t478;
    *(uint8_t*)0x7fff001fecf1 = t479;
    *(uint64_t*)0x7fff001fecf0 = v4361;

    // 0x1410bd9f9: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4486;

    // 0x1410bda30: mov ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1410bda4c: cmp r9, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x1410bda57: movzx eax, al
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x1410bda5a: and ecx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1410bda5c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v4613;

    // 0x1410bda6b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4640;

    // 0x1410bda78: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v4655;

    // 0x1410bda96: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4713;

    // 0x1410bdaee: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4785;

    // 0x1410bdafd: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4800;

    // 0x1410bdb07: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe2;
    *(uint8_t*)0x7fff001fedc6 = 0x88;
    *(uint8_t*)0x7fff001fedc5 = 0xef;
    *(uint8_t*)0x7fff001fedc4 = 0x8e;
    *(uint8_t*)0x7fff001fedc3 = 0x75;
    *(uint8_t*)0x7fff001fedc2 = 0x93;
    *(uint8_t*)0x7fff001fedc1 = 0xfb;
    *(uint64_t*)0x7fff001fedc0 = v4815;

    // 0x1410bdb0f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t499;
    *(uint8_t*)0x7fff001fed06 = t500;
    *(uint8_t*)0x7fff001fed05 = t501;
    *(uint8_t*)0x7fff001fed04 = t502;
    *(uint8_t*)0x7fff001fed03 = t503;
    *(uint8_t*)0x7fff001fed02 = t504;
    *(uint8_t*)0x7fff001fed01 = t505;
    *(uint64_t*)0x7fff001fed00 = v4828;

    // 0x1410bdb1a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t506;
    *(uint8_t*)0x7fff001fee0e = t507;
    *(uint8_t*)0x7fff001fee0d = t508;
    *(uint8_t*)0x7fff001fee0c = t509;
    *(uint8_t*)0x7fff001fee0b = t510;
    *(uint8_t*)0x7fff001fee0a = t511;
    *(uint8_t*)0x7fff001fee09 = t512;
    *(uint64_t*)0x7fff001fee08 = v4841;

    // 0x1410bdb25: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v4854;

    // 0x1410bdb3a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v4869;

    // 0x1410bdb48: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t520;
    *(uint8_t*)0x7fff001fed5e = t521;
    *(uint8_t*)0x7fff001fed5d = t522;
    *(uint8_t*)0x7fff001fed5c = t523;
    *(uint8_t*)0x7fff001fed5b = t524;
    *(uint8_t*)0x7fff001fed5a = t525;
    *(uint8_t*)0x7fff001fed59 = t526;
    *(uint64_t*)0x7fff001fed58 = v4882;

    // 0x1410bdb56: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t527;
    *(uint8_t*)0x7fff001fed9e = t528;
    *(uint8_t*)0x7fff001fed9d = t529;
    *(uint8_t*)0x7fff001fed9c = t530;
    *(uint8_t*)0x7fff001fed9b = t531;
    *(uint8_t*)0x7fff001fed9a = t532;
    *(uint8_t*)0x7fff001fed99 = t533;
    *(uint64_t*)0x7fff001fed98 = v4895;

    // 0x1410bdb64: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t534;
    *(uint8_t*)0x7fff001fed56 = t535;
    *(uint8_t*)0x7fff001fed55 = t536;
    *(uint8_t*)0x7fff001fed54 = t537;
    *(uint8_t*)0x7fff001fed53 = t538;
    *(uint8_t*)0x7fff001fed52 = t539;
    *(uint8_t*)0x7fff001fed51 = t540;
    *(uint64_t*)0x7fff001fed50 = v4908;

    // 0x1410bdb72: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t541;
    *(uint8_t*)0x7fff001fecc6 = t542;
    *(uint8_t*)0x7fff001fecc5 = t543;
    *(uint8_t*)0x7fff001fecc4 = t544;
    *(uint8_t*)0x7fff001fecc3 = t545;
    *(uint8_t*)0x7fff001fecc2 = t546;
    *(uint8_t*)0x7fff001fecc1 = t547;
    *(uint64_t*)0x7fff001fecc0 = v4921;

    // 0x1410bdbb8: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410bdbbe: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410bdbe6: add eax, 0x20
    *(bytes<0>*)<sym> = t548;

    // 0x1410bdbee: and eax, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1410bdbf2: cmp eax, 0x20
    *(bytes<0>*)<sym> = t550;

    // 0x1410bdbfc: add edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x1410bdc0a: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t552;

    // 0x1410bdc13: and eax, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x1410bdc15: add eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t554;

    // 0x1410bdc50: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v4867;

    // 0x1410bdc6d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5275;

    // 0x1410bdcff: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410bdd10: test ecx, ecx
    *(bytes<0>*)<sym> = 0x401;

    // 0x1410bdd32: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410bdd3b: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410bdd4e: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x1410bdd7e: lea r13d, [rbx + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x1410bdd99: and ecx, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1410bdd9c: and r13d, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1410bdda2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v5657;

    // 0x1410bddb4: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t557;
    *(uint8_t*)0x7fff001fed36 = t558;
    *(uint8_t*)0x7fff001fed35 = t559;
    *(uint8_t*)0x7fff001fed34 = t560;
    *(uint8_t*)0x7fff001fed33 = t561;
    *(uint8_t*)0x7fff001fed32 = t562;
    *(uint8_t*)0x7fff001fed31 = t563;
    *(uint64_t*)0x7fff001fed30 = v5743;

    // 0x1410bddd0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t564;
    *(uint8_t*)0x7fff001fed26 = t565;
    *(uint8_t*)0x7fff001fed25 = t566;
    *(uint8_t*)0x7fff001fed24 = t567;
    *(uint8_t*)0x7fff001fed23 = t568;
    *(uint8_t*)0x7fff001fed22 = t569;
    *(uint8_t*)0x7fff001fed21 = t570;
    *(uint64_t*)0x7fff001fed20 = v5778;

    // 0x1410bdddc: shr r8d, 0x15
    *(bytes<0>*)<sym> = t571;

    // 0x1410bdde3: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410bddea: cmp ecx, edx
    *(bytes<0>*)<sym> = v5704;

    // 0x1410bddf0: sub r8d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x1410bddf3: shl r8d, 0x15
    *(bytes<0>*)<sym> = t573;

    // 0x1410bddfa: add r13d, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x1410bde5d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v5993;

    // 0x1410bde9c: add eax, esi
    *(bytes<0>*)<sym> = t575;

    // 0x1410bde9e: add eax, 0x3cfdc411
    *(bytes<0>*)<sym> = t576;

    // 0x1410bdea3: and ecx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1410bdee1: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v6152;

    // 0x1410bdeef: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t578;
    *(uint8_t*)0x7fff001fed1e = t579;
    *(uint8_t*)0x7fff001fed1d = t580;
    *(uint8_t*)0x7fff001fed1c = t581;
    *(uint8_t*)0x7fff001fed1b = t582;
    *(uint8_t*)0x7fff001fed1a = t583;
    *(uint8_t*)0x7fff001fed19 = t584;
    *(uint64_t*)0x7fff001fed18 = v6171;

    // 0x1410bdf07: and edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1410bdf4f: sub ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1410bdfdc: add r10d, 0x445503e8
    *(bytes<0>*)<sym> = t587;

    // 0x1410bdfe3: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t588;

    // 0x1410bdfea: mov dword ptr [rbp - 0x88], r10d
    *(uint8_t*)0x7fff001fedab = t589;
    *(uint8_t*)0x7fff001fedaa = t590;
    *(uint8_t*)0x7fff001feda9 = t591;
    *(uint32_t*)0x7fff001feda8 = v6468;

    // 0x1410bdff6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x97;
    *(uint8_t*)0x7fff001fedee = 0x5f;
    *(uint8_t*)0x7fff001feded = 0xbf;
    *(uint8_t*)0x7fff001fedec = 0xfa;
    *(uint8_t*)0x7fff001fedeb = 0x2f;
    *(uint8_t*)0x7fff001fedea = 0xde;
    *(uint8_t*)0x7fff001fede9 = 0xbf;
    *(uint64_t*)0x7fff001fede8 = v6492;

    // 0x1410be03e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x3e;
    *(uint8_t*)0x7fff001feda6 = 0x6f;
    *(uint8_t*)0x7fff001feda5 = 0xc3;
    *(uint8_t*)0x7fff001feda4 = 0x91;
    *(uint8_t*)0x7fff001feda3 = 0xf;
    *(uint8_t*)0x7fff001feda2 = 0x3c;
    *(uint8_t*)0x7fff001feda1 = 0x24;
    *(uint64_t*)0x7fff001feda0 = v6583;

    // 0x1410be054: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6612;

    // 0x1410be070: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6650;

    // 0x1410be0b5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0xda;
    *(uint8_t*)0x7fff001fed85 = 0x79;
    *(uint8_t*)0x7fff001fed84 = 0xd;
    *(uint8_t*)0x7fff001fed83 = 0x7b;
    *(uint8_t*)0x7fff001fed82 = 0x4c;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint64_t*)0x7fff001fed80 = v6727;

    // 0x1410be162: mov ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1410be182: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t593;
    *(uint8_t*)0x7fff001fed7e = t594;
    *(uint8_t*)0x7fff001fed7d = t595;
    *(uint8_t*)0x7fff001fed7c = t596;
    *(uint8_t*)0x7fff001fed7b = t597;
    *(uint8_t*)0x7fff001fed7a = t598;
    *(uint8_t*)0x7fff001fed79 = t599;
    *(uint64_t*)0x7fff001fed78 = v6936;

    // 0x1410be1b1: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t600;
    *(uint8_t*)0x7fff001fee16 = t601;
    *(uint8_t*)0x7fff001fee15 = t602;
    *(uint8_t*)0x7fff001fee14 = t603;
    *(uint8_t*)0x7fff001fee13 = t589;
    *(uint8_t*)0x7fff001fee12 = t590;
    *(uint8_t*)0x7fff001fee11 = t591;
    *(uint64_t*)0x7fff001fee10 = v6766;

    // 0x1410be1e4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t604;
    *(uint8_t*)0x7fff001fedde = t605;
    *(uint8_t*)0x7fff001feddd = t606;
    *(uint8_t*)0x7fff001feddc = t607;
    *(uint8_t*)0x7fff001feddb = t608;
    *(uint8_t*)0x7fff001fedda = t609;
    *(uint8_t*)0x7fff001fedd9 = t610;
    *(uint64_t*)0x7fff001fedd8 = v7081;

    // 0x1410be1f9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x74;
    *(uint8_t*)0x7fff001fed96 = 0x5d;
    *(uint8_t*)0x7fff001fed95 = 0xda;
    *(uint8_t*)0x7fff001fed94 = 0x15;
    *(uint8_t*)0x7fff001fed93 = 0x10;
    *(uint8_t*)0x7fff001fed92 = 0x51;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v7104;

    // 0x1410be21e: mov r9d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t611;

    // 0x1410be250: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x90;
    *(uint8_t*)0x7fff001fed8e = 0xa3;
    *(uint8_t*)0x7fff001fed8d = 0xe6;
    *(uint8_t*)0x7fff001fed8c = 0x5c;
    *(uint8_t*)0x7fff001fed8b = 0x95;
    *(uint8_t*)0x7fff001fed8a = 0x16;
    *(uint8_t*)0x7fff001fed89 = 0x12;
    *(uint64_t*)0x7fff001fed88 = v7190;

    // 0x1410be264: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xb5;
    *(uint8_t*)0x7fff001fede6 = 0xc2;
    *(uint8_t*)0x7fff001fede5 = 0xc4;
    *(uint8_t*)0x7fff001fede4 = 0x4b;
    *(uint8_t*)0x7fff001fede3 = 0xd;
    *(uint8_t*)0x7fff001fede2 = 0xd8;
    *(uint8_t*)0x7fff001fede1 = 0xe2;
    *(uint64_t*)0x7fff001fede0 = v7210;

    // 0x1410be29d: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t612;
    *(uint8_t*)0x7fff001fed9e = t613;
    *(uint8_t*)0x7fff001fed9d = t614;
    *(uint8_t*)0x7fff001fed9c = t615;
    *(uint8_t*)0x7fff001fed9b = t616;
    *(uint8_t*)0x7fff001fed9a = t617;
    *(uint8_t*)0x7fff001fed99 = t618;
    *(uint64_t*)0x7fff001fed98 = v7327;

    // 0x1410be2b0: mov ecx, r14d
    *(bytes<0>*)<sym> = t619;

    // 0x1410be2b3: and ecx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1410be2b5: add ecx, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x1410be2b7: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t622;

    // 0x1410be2c0: and edx, edi
    *(bytes<0>*)<sym> = t623;

    // 0x1410be2c2: neg ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1410be2c4: lea esi, [r14 + rcx]
    *(bytes<0>*)<sym> = t625;

    // 0x1410be2c8: add esi, 0x19d21fd
    *(bytes<0>*)<sym> = t626;

    // 0x1410be2ce: and esi, edi
    *(bytes<0>*)<sym> = t627;

    // 0x1410be2de: and ecx, 0x3455a76
    *(bytes<0>*)<sym> = t628;

    // 0x1410be2e6: cmp edx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1410be2ee: cmp esi, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1410be2f4: add r11d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x1410be2fc: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t632;

    // 0x1410be309: and edi, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x1410be30c: sub r8d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1410be30f: sub r8d, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x1410be312: and r15d, r8d
    *(bytes<0>*)<sym> = t636;

    // 0x1410be327: and r14d, 0x383
    *(bytes<0>*)<sym> = t637;

    // 0x1410be330: cmp edi, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1410be337: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t639;

    // 0x1410be341: and eax, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x1410be343: or eax, edx
    *(bytes<0>*)<sym> = t641;

    // 0x1410be347: cmp r15d, edi
    *(bytes<0>*)<sym> = t642;

    // 0x1410be366: mov dword ptr [r11 + rdi], r13d
    *(uint8_t*)0x7fff001fed3b = t643;
    *(uint8_t*)0x7fff001fed3a = t644;
    *(uint8_t*)0x7fff001fed39 = t645;
    *(uint8_t*)0x7fff001fed38 = t646;
    *(uint32_t*)0x7fff001fed38 = v5874;

    // 0x1410be36a: or ecx, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x1410be36d: neg ecx
    *(bytes<0>*)<sym> = t648;

    // 0x1410be371: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t649;

    // 0x1410be37b: and edi, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1410be37e: or edi, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1410be380: add edi, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x1410be383: add eax, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x1410be386: sub eax, edi
    *(bytes<0>*)<sym> = t654;

    // 0x1410be395: add eax, 0x9c1
    *(bytes<0>*)<sym> = t655;

    // 0x1410be453: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t656;
    *(uint8_t*)0x7fff001fee0e = t657;
    *(uint8_t*)0x7fff001fee0d = t658;
    *(uint8_t*)0x7fff001fee0c = t659;
    *(uint8_t*)0x7fff001fee0b = t660;
    *(uint8_t*)0x7fff001fee0a = t661;
    *(uint8_t*)0x7fff001fee09 = t662;
    *(uint64_t*)0x7fff001fee08 = v7946;

    // 0x1410be497: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8003;

    // 0x1410be4d6: cmp dx, r9w
    *(bytes<0>*)<sym> = 0xfc00;

    // 0x1410be4f3: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001ff00f = t663;
    *(uint8_t*)0x7fff001ff00e = t664;
    *(uint8_t*)0x7fff001ff00d = t665;
    *(uint8_t*)0x7fff001ff00c = t666;
    *(uint8_t*)0x7fff001ff00b = t667;
    *(uint8_t*)0x7fff001ff00a = t668;
    *(uint8_t*)0x7fff001ff009 = t669;
    *(uint64_t*)0x7fff001ff008 = v8110;

    // 0x1410be4fe: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x21;

    // 0x1410be517: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410be51f: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410be5c1: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x803f;

    // 0x1410be5c8: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1410be725: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t670;
    *(uint8_t*)0x7fff001fee46 = t671;
    *(uint8_t*)0x7fff001fee45 = t672;
    *(uint8_t*)0x7fff001fee44 = t673;
    *(uint8_t*)0x7fff001fee43 = t674;
    *(uint8_t*)0x7fff001fee42 = t675;
    *(uint8_t*)0x7fff001fee41 = t676;
    *(uint64_t*)0x7fff001fee40 = v8844;

    // 0x1410be72f: mov qword ptr [r8 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t677;
    *(uint8_t*)0x7fff001fee4e = t678;
    *(uint8_t*)0x7fff001fee4d = t679;
    *(uint8_t*)0x7fff001fee4c = t680;
    *(uint8_t*)0x7fff001fee4b = t681;
    *(uint8_t*)0x7fff001fee4a = t682;
    *(uint8_t*)0x7fff001fee49 = t683;
    *(uint64_t*)0x7fff001fee48 = v8857;

    // 0x1410be737: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t684;
    *(uint8_t*)0x7fff001fee76 = t685;
    *(uint8_t*)0x7fff001fee75 = t686;
    *(uint8_t*)0x7fff001fee74 = t687;
    *(uint8_t*)0x7fff001fee73 = t688;
    *(uint8_t*)0x7fff001fee72 = t689;
    *(uint8_t*)0x7fff001fee71 = t690;
    *(uint64_t*)0x7fff001fee70 = v8870;

    // 0x1410be73b: mov qword ptr [r8 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t691;
    *(uint8_t*)0x7fff001fee8e = t692;
    *(uint8_t*)0x7fff001fee8d = t693;
    *(uint8_t*)0x7fff001fee8c = t694;
    *(uint8_t*)0x7fff001fee8b = t695;
    *(uint8_t*)0x7fff001fee8a = t696;
    *(uint8_t*)0x7fff001fee89 = t697;
    *(uint64_t*)0x7fff001fee88 = v8315;

    // 0x1410be73f: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t698;
    *(uint8_t*)0x7fff001fef2e = t699;
    *(uint8_t*)0x7fff001fef2d = t700;
    *(uint8_t*)0x7fff001fef2c = t701;
    *(uint8_t*)0x7fff001fef2b = t702;
    *(uint8_t*)0x7fff001fef2a = t703;
    *(uint8_t*)0x7fff001fef29 = t704;
    *(uint64_t*)0x7fff001fef28 = v8569;

    // 0x1410be746: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v8787;

    // 0x1410be754: mov qword ptr [r8 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8916;

    // 0x1410be762: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8929;

    // 0x1410be770: movzx eax, dl
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x1410be773: and eax, esi
    *(bytes<0>*)<sym> = t714;

    // 0x1410be7bf: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t715;
    *(uint8_t*)0x7fff001fef96 = t716;
    *(uint8_t*)0x7fff001fef95 = t717;
    *(uint8_t*)0x7fff001fef94 = t718;
    *(uint8_t*)0x7fff001fef93 = t719;
    *(uint8_t*)0x7fff001fef92 = t720;
    *(uint8_t*)0x7fff001fef91 = t721;
    *(uint64_t*)0x7fff001fef90 = v9056;

    // 0x1410be89a: mov qword ptr [rbx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v9350;

    // 0x1410be978: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v9609;

    // 0x1410be9cb: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t736;
    *(uint8_t*)0x7fff001fefe6 = t737;
    *(uint8_t*)0x7fff001fefe5 = t738;
    *(uint8_t*)0x7fff001fefe4 = t739;
    *(uint8_t*)0x7fff001fefe3 = t740;
    *(uint8_t*)0x7fff001fefe2 = t741;
    *(uint8_t*)0x7fff001fefe1 = t742;
    *(uint64_t*)0x7fff001fefe0 = v9706;

    // 0x1410be9dc: mov qword ptr [rbx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9725;

    // 0x1410be9f7: mov qword ptr [rbx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t743;
    *(uint8_t*)0x7fff001feff6 = t744;
    *(uint8_t*)0x7fff001feff5 = t745;
    *(uint8_t*)0x7fff001feff4 = t746;
    *(uint8_t*)0x7fff001feff3 = t747;
    *(uint8_t*)0x7fff001feff2 = t748;
    *(uint8_t*)0x7fff001feff1 = t749;
    *(uint64_t*)0x7fff001feff0 = v9748;

    // 0x14047eb77: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x14047eb7c;

    // 0x14047eb84: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x14047eb88;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v10027;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v10059;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v10057;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;
```
