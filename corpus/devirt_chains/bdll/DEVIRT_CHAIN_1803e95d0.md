# Devirtualized pseudocode — chain bdll_1803e95d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e95d0` |
| seed | `0xc6957286364839f2` |
| insns_emulated | `991` |
| expected_insns | `899` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 1079 |
| stmts after lifting | 1967 |
| constant-only writes before fold | 978 |
| constant-only writes after fold  | 978 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 456 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2861 - v2857)
    t2 = (v3593 - v2949)
    t3 = (v3721 + v3728)
    t4 = (v3730 - v3712)
    t5 = (v3757 + v3749)
    t6 = (v3812 + v3769)
    t7 = (v4030 + v4021)
    t8 = (v4046 + v4038)
    t9 = (v4048 - v4071)
   t10 = (v4083 + v4071)
   t11 = -(v4087)
   t12 = (v4105 + v4095)
   t13 = (v4273 - v4275)
   t14 = (v4275 - v3637)
   t15 = (v4312 + v4302)
   t16 = (v4329 + v4319)
   t17 = (v4341 + v4327)
   t18 = (v4348 - v4356)
   t19 = (v4379 + v4360)
   t20 = (v4389 + v4356)
   t21 = (v4405 ^ v4401)
   t22 = (v4407 * v4401)
   t23 = (v4418 >> 0x3c)
   t24 = (v4427 >> 0x20)
   t25 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t26 = (v4436 ^ v4414)
   t27 = (v4452 ^ v4450)
   t28 = (v4456 * v4450)
   t29 = (v4467 >> 0x3c)
   t30 = (v4476 >> 0x20)
   t31 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t32 = (v4443 * v4401)
   t33 = (v4485 ^ v4463)
   t34 = (v4496 * v4450)
   t35 = (v4509 ^ v4507)
   t36 = (v4511 * v4507)
   t37 = (v4522 >> 0x3c)
   t38 = (v4531 >> 0x20)
   t39 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t40 = (v4540 ^ v4518)
   t41 = (v4547 * v4507)
   t42 = (v4393 + v2782)
   t43 = (v4558 + 0xffffffffffffffd0)
   t44 = -(v4393)
   t45 = (v4503 ^ v4492)
   t46 = (v4609 + v4591)
   t47 = (v4554 ^ v4492)
   t48 = (v4626 ^ v4619)
   t49 = concat(0x0, ((v4640 == 0) ? 0x1 : 0x0))
   t50 = (v4653 ^ v4651)
   t51 = (v4657 * v4651)
   t52 = (v4668 >> 0x3c)
   t53 = (v4677 >> 0x20)
   t54 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t55 = (v4686 ^ v4664)
   t56 = (v4693 * v4651)
   t57 = (v4700 ^ v4492)
   t58 = (v4711 ^ v4704)
   t59 = concat(0x0, ((v4725 == 0) ? 0x1 : 0x0))
   t60 = (v4720 | v4635)
   t61 = concat(0x0, ((v4748 == 1) ? 0x1 : 0x0))
   t62 = (v4754 ^ v4752)
   t63 = (v4756 * v4752)
   t64 = (v4767 >> 0x3c)
   t65 = (v4776 >> 0x20)
   t66 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t67 = (v4785 ^ v4763)
   t68 = (v4792 * v4752)
   t69 = (v4799 ^ v4492)
   t70 = concat(0x0, ((v4825 == 0) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4840)
   t73 = (v4865 ^ v4861)
   t74 = (v4867 * v4861)
   t75 = (v4878 >> 0x3c)
   t76 = (v4887 >> 0x20)
   t77 = (v4889 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
   t78 = (v4905 ^ v4903)
   t79 = (v4909 * v4903)
   t80 = (v4920 >> 0x3c)
   t81 = (v4929 >> 0x20)
   t82 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t83 = (v4896 ^ v4874)
   t84 = (v4945 * v4861)
   t85 = (v4938 ^ v4916)
   t86 = (v4956 * v4903)
   t87 = (v4952 ^ v4963)
   t88 = (v4974 ^ v4967)
   t89 = (v4987 ^ v4983)
   t90 = (v4989 * v4983)
   t91 = (v5000 >> 0x3c)
   t92 = (v5009 >> 0x20)
   t93 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t94 = (v5018 ^ v4996)
   t95 = (v5025 * v4983)
   t96 = (v5032 ^ v4963)
   t97 = (v5043 ^ v5036)
   t98 = (v4611 * v4848)
   t99 = (v5091 - v5052)
  t100 = (v5045 | v4976)
  t101 = concat(extract<63:8>(v5105), ((v5110 == 1) ? 0x1 : 0x0))
  t102 = (v5116 ^ v5114)
  t103 = (v5120 * v5114)
  t104 = (v5131 >> 0x3c)
  t105 = (v5140 >> 0x20)
  t106 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t107 = (v5149 ^ v5127)
  t108 = (v5156 * v5114)
  t109 = concat(0x0, (0x1 & ((v5110 == 1) ? 0x1 : 0x0)))
  t110 = (v5163 ^ v4963)
  t111 = concat(0x0, ((v5196 == 1) ? 0x1 : 0x0))
  t112 = (v5204 ^ v5202)
  t113 = (v5206 * v5202)
  t114 = (v5217 >> 0x3c)
  t115 = (v5226 >> 0x20)
  t116 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
  t117 = zext<?>(v5243)
  t118 = zext<?>(v5246)
  t119 = (v5235 ^ v5213)
  t120 = (v5265 * v5202)
  t121 = (v5272 ^ v4963)
  t122 = (v5101 + v5052)
  t123 = (v5276 - v5283)
  t124 = (v5299 + v5291)
  t125 = (v5301 * v5247)
  t126 = (v5309 + v5283)
  t127 = (v5537 - v5313)
  t128 = (v5751 - v5313)
  t129 = (v5753 - v5564)
  t130 = (v5786 ^ v5782)
  t131 = (v5788 * v5782)
  t132 = (v5799 >> 0x3c)
  t133 = (v5808 >> 0x20)
  t134 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t135 = (v5824 + v5761)
  t136 = (v5817 ^ v5795)
  t137 = (v5834 * v5782)
  t138 = (v5847 ^ v5845)
  t139 = (v5849 * v5845)
  t140 = (v5860 >> 0x3c)
  t141 = (v5869 >> 0x20)
  t142 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
  t143 = (v5878 ^ v5856)
  t144 = (v5885 * v5845)
  t145 = (v5841 ^ v5892)
  t146 = (v5903 ^ v5896)
  t147 = (v5914 ^ v5912)
  t148 = (v5916 * v5912)
  t149 = (v5927 >> 0x3c)
  t150 = (v5936 >> 0x20)
  t151 = (v5938 >> (zext<64>(extract<7:0>(v5929)) & 0x3f))
  t152 = (v5945 ^ v5923)
  t153 = (v5952 * v5912)
  t154 = (v5959 ^ v5892)
  t155 = (v5972 ^ v5970)
  t156 = (v5974 * v5970)
  t157 = (v5985 >> 0x3c)
  t158 = (v5994 >> 0x20)
  t159 = (v5996 >> (zext<64>(extract<7:0>(v5987)) & 0x3f))
  t160 = (v6010 ^ v5963)
  t161 = (v6012 | v5905)
  t162 = (v6003 ^ v5981)
  t163 = (v6026 * v5970)
  t164 = (v6033 ^ v5892)
  t165 = (v6044 ^ v6037)
  t166 = (v6083 + v5313)
  t167 = (v6093 - v6085)
  t168 = (v6046 | v6019)
  t169 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
  t170 = (v6142 ^ v6140)
  t171 = (v6144 * v6140)
  t172 = (v6155 >> 0x3c)
  t173 = (v6164 >> 0x20)
  t174 = (v6166 >> (zext<64>(extract<7:0>(v6157)) & 0x3f))
  t175 = zext<?>(v6180)
  t176 = (v6173 ^ v6151)
  t177 = (v6188 * v6140)
  t178 = (v6195 ^ v5892)
  t179 = (v6199 - v5313)
  t180 = (v6206 - v5564)
  t181 = (v6222 - v6116)
  t182 = (v6238 + v6230)
  t183 = (v6085 + v2792)
  t184 = (v6248 + v6116)
  t185 = (v6264 + v6256)
  t186 = (v6240 * v6181)
  t187 = (v6266 + v6274)
  t188 = (v6312 - v5784)
  t189 = (v6326 * v6316)
  t190 = (v6314 + v6328)
  t191 = (v6346 | v6353)
  t192 = (v6136 - v6332)
  t193 = (v6362 * v6355)
  t194 = (v6328 + v6370)
  t195 = (v6370 + v6332)
  t196 = (v6316 - v6385)
  t197 = (v6278 | v6103)
  t198 = -(v6413)
  t199 = (v6436 * v6429)
  t200 = (v6421 + v6444)
  t201 = (v6480 - v6478)
  t202 = zext<?>(v6523)
  t203 = zext<?>(v6526)
  t204 = zext<?>(v6534)
  t205 = zext<?>(v6537)
  t206 = zext<?>(v6552)
  t207 = zext<?>(v6562)
  t208 = (v6563 | v6448)
  t209 = (v6570 * v6482)
  t210 = (v6577 + v6478)
  t211 = (v6600 * v6324)
  t212 = (v6608 + v6604)
  t213 = (v6604 - v6618)
  t214 = (v6630 + v6622)
  t215 = (v6632 * v6353)
  t216 = (v6640 | v6344)
  t217 = (v6665 * v6602)
  t218 = (v6675 - v6669)
  t219 = (v6683 * v6646)
  t220 = (v6669 + v6691)
  t221 = (v6705 - v6697)
  t222 = (v6725 + v6723)
  t223 = (v6691 + v6695)
  t224 = (v6697 + v6745)
  t225 = (v6735 + v6745)
  t226 = (v6765 - v6749)
  t227 = -(v6781)
  t228 = (v6797 * v6805)
  t229 = (v6789 + v6807)
  t230 = (v6830 - v6832)
  t231 = (v6842 * v6844)
  t232 = (v6844 * v6834)
  t233 = (v6832 + v6850)
  t234 = (v6862 - v6854)
  t235 = (v6864 * v6355)
  t236 = (v6850 + v6872)
  t237 = (v6834 - v6876)
  t238 = (v6894 - v6854)
  t239 = (v6913 - v6872)
  t240 = (v6929 + v6921)
  t241 = (v6872 + v6854)
  t242 = (v6931 * v6805)
  t243 = (v6947 + v6955)
  t244 = (v6646 * v4000)
  t245 = (v6982 - v6978)
  t246 = (v6994 + v6978)
  t247 = -(v6998)
  t248 = (v7023 * v7016)
  t249 = (v7031 + v7008)
  t250 = (v7056 - v7054)
  t251 = (v7066 + v7058)
  t252 = (v7054 + v2792)
  t253 = (v7084 + v7076)
  t254 = (v6622 - v6642)
  t255 = (v7125 + v7117)
  t256 = (v7117 - v7135)
  t257 = (v7147 + v7139)
  t258 = (v7169 + v7161)
  t259 = (v7161 - v7179)
  t260 = (v7191 + v7183)
  t261 = (v7193 * v6181)
  t262 = (v6846 + v2818)
  t263 = (v7205 + v6618)
  t264 = (v7213 + v6642)
  t265 = (v7221 + v7135)
  t266 = (v7237 + v7179)
  t267 = (v7245 + v7201)
  t268 = (v7261 + v7253)
  t269 = (v7263 + v6291)
  t270 = (v7425 * v7423)
  t271 = (v7431 >> 0x20)
  t272 = (v7440 >> 0x3c)
  t273 = (v7433 >> (zext<64>(extract<7:0>(v7442)) & 0x3f))
  t274 = (v7449 ^ v7427)
  t275 = (v7456 * v7423)
  t276 = (v7463 ^ v7421)
  t277 = (v7474 * v7467)
  t278 = (v7480 ^ v7476)
  t279 = (v7467 * v7497)
  t280 = (v7503 ^ v7499)
  t281 = (v7522 * v7419)
  t282 = extract<127:64>((zext<?>(v7522) * zext<?>(v7419)))
  t283 = extract<63:0>(bvudiv(concat(v7525, v7524), zext<?>(v7311)))
  t284 = extract<63:0>(bvurem(concat(v7525, v7524), zext<?>(v7311)))
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2247)
  t342 = extract<55:48>(v2247)
  t343 = extract<47:40>(v2247)
  t344 = extract<39:32>(v2247)
  t345 = extract<31:24>(v2247)
  t346 = extract<23:16>(v2247)
  t347 = extract<15:8>(v2247)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2805)
  t370 = extract<55:48>(v2805)
  t371 = extract<47:40>(v2805)
  t372 = extract<39:32>(v2805)
  t373 = extract<31:24>(v2805)
  t374 = extract<23:16>(v2805)
  t375 = extract<15:8>(v2805)
  t376 = extract<63:56>(v2831)
  t377 = extract<55:48>(v2831)
  t378 = extract<47:40>(v2831)
  t379 = extract<39:32>(v2831)
  t380 = extract<31:24>(v2831)
  t381 = extract<23:16>(v2831)
  t382 = extract<15:8>(v2831)
  t383 = extract<63:56>(v2844)
  t384 = extract<55:48>(v2844)
  t385 = extract<47:40>(v2844)
  t386 = extract<39:32>(v2844)
  t387 = extract<31:24>(v2844)
  t388 = extract<23:16>(v2844)
  t389 = extract<15:8>(v2844)
  t390 = extract<63:56>(v2951)
  t391 = extract<55:48>(v2951)
  t392 = extract<47:40>(v2951)
  t393 = extract<39:32>(v2951)
  t394 = extract<31:24>(v2951)
  t395 = extract<23:16>(v2951)
  t396 = extract<15:8>(v2951)
  t397 = extract<63:56>(v2964)
  t398 = extract<55:48>(v2964)
  t399 = extract<47:40>(v2964)
  t400 = extract<39:32>(v2964)
  t401 = extract<31:24>(v2964)
  t402 = extract<23:16>(v2964)
  t403 = extract<15:8>(v2964)
  t404 = extract<63:56>(v2990)
  t405 = extract<55:48>(v2990)
  t406 = extract<47:40>(v2990)
  t407 = extract<39:32>(v2990)
  t408 = extract<31:24>(v2990)
  t409 = extract<23:16>(v2990)
  t410 = extract<15:8>(v2990)
  t411 = extract<63:56>(v3003)
  t412 = extract<55:48>(v3003)
  t413 = extract<47:40>(v3003)
  t414 = extract<39:32>(v3003)
  t415 = extract<31:24>(v3003)
  t416 = extract<23:16>(v3003)
  t417 = extract<15:8>(v3003)
  t418 = extract<63:56>(v3029)
  t419 = extract<55:48>(v3029)
  t420 = extract<47:40>(v3029)
  t421 = extract<39:32>(v3029)
  t422 = extract<31:24>(v3029)
  t423 = extract<23:16>(v3029)
  t424 = extract<15:8>(v3029)
  t425 = extract<63:56>(v3730)
  t426 = extract<55:48>(v3730)
  t427 = extract<47:40>(v3730)
  t428 = extract<39:32>(v3730)
  t429 = extract<31:24>(v3730)
  t430 = extract<23:16>(v3730)
  t431 = extract<15:8>(v3730)
  t432 = extract<63:56>(v3816)
  t433 = extract<55:48>(v3816)
  t434 = extract<47:40>(v3816)
  t435 = extract<39:32>(v3816)
  t436 = extract<31:24>(v3816)
  t437 = extract<23:16>(v3816)
  t438 = extract<15:8>(v3816)
  t439 = extract<63:56>(v4048)
  t440 = extract<55:48>(v4048)
  t441 = extract<47:40>(v4048)
  t442 = extract<39:32>(v4048)
  t443 = extract<31:24>(v4048)
  t444 = extract<23:16>(v4048)
  t445 = extract<15:8>(v4048)
  t446 = extract<63:56>(v4109)
  t447 = extract<55:48>(v4109)
  t448 = extract<47:40>(v4109)
  t449 = extract<39:32>(v4109)
  t450 = extract<31:24>(v4109)
  t451 = extract<23:16>(v4109)
  t452 = extract<15:8>(v4109)
  t453 = extract<63:56>(v4289)
  t454 = extract<55:48>(v4289)
  t455 = extract<47:40>(v4289)
  t456 = extract<39:32>(v4289)
  t457 = extract<31:24>(v4289)
  t458 = extract<23:16>(v4289)
  t459 = extract<15:8>(v4289)
  t460 = extract<63:56>(v4560)
  t461 = extract<55:48>(v4560)
  t462 = extract<47:40>(v4560)
  t463 = extract<39:32>(v4560)
  t464 = extract<31:24>(v4560)
  t465 = extract<23:16>(v4560)
  t466 = extract<15:8>(v4560)
  t467 = extract<63:56>(v4591)
  t468 = extract<55:48>(v4591)
  t469 = extract<47:40>(v4591)
  t470 = extract<39:32>(v4591)
  t471 = extract<31:24>(v4591)
  t472 = extract<23:16>(v4591)
  t473 = extract<15:8>(v4591)
  t474 = ((v4640 == 0) ? 0x1 : 0x0)
  t475 = extract<31:0>(v4642)
  t476 = ((v4725 == 0) ? 0x1 : 0x0)
  t477 = extract<31:0>(v4727)
  t478 = (v4803 - v4810)
  t479 = ((v4825 == 0) ? 0x1 : 0x0)
  t480 = extract<31:0>(v4827)
  t481 = (extract<31:0>(v4838) & extract<31:0>(v4750))
  t482 = extract<63:56>(v4841)
  t483 = extract<55:48>(v4841)
  t484 = extract<47:40>(v4841)
  t485 = extract<39:32>(v4841)
  t486 = extract<31:24>(v4840)
  t487 = extract<23:16>(v4840)
  t488 = extract<15:8>(v4840)
  t489 = (v5174 - v5181)
  t490 = (0x1 & ((v5110 == 1) ? 0x1 : 0x0))
  t491 = zext<?>(v5242)
  t492 = (extract<31:0>(v5200) & v5243)
  t493 = extract<63:56>(v5247)
  t494 = extract<55:48>(v5247)
  t495 = extract<47:40>(v5247)
  t496 = extract<39:32>(v5247)
  t497 = extract<31:24>(v5246)
  t498 = extract<23:16>(v5246)
  t499 = extract<15:8>(v5246)
  t500 = extract<63:56>(v5564)
  t501 = extract<55:48>(v5564)
  t502 = extract<47:40>(v5564)
  t503 = extract<39:32>(v5564)
  t504 = extract<31:24>(v5564)
  t505 = extract<23:16>(v5564)
  t506 = extract<15:8>(v5564)
  t507 = (extract<31:0>(v6138) & 0x1)
  t508 = extract<63:56>(v6181)
  t509 = extract<55:48>(v6181)
  t510 = extract<47:40>(v6181)
  t511 = extract<39:32>(v6181)
  t512 = extract<31:24>(v6180)
  t513 = extract<23:16>(v6180)
  t514 = extract<15:8>(v6180)
  t515 = extract<63:56>(v6291)
  t516 = extract<55:48>(v6291)
  t517 = extract<47:40>(v6291)
  t518 = extract<39:32>(v6291)
  t519 = extract<31:24>(v6291)
  t520 = extract<23:16>(v6291)
  t521 = extract<15:8>(v6291)
  t522 = extract<63:56>(v6355)
  t523 = extract<55:48>(v6355)
  t524 = extract<47:40>(v6355)
  t525 = extract<39:32>(v6355)
  t526 = extract<31:24>(v6355)
  t527 = extract<23:16>(v6355)
  t528 = extract<15:8>(v6355)
  t529 = extract<63:56>(v6429)
  t530 = extract<55:48>(v6429)
  t531 = extract<47:40>(v6429)
  t532 = extract<39:32>(v6429)
  t533 = extract<31:24>(v6429)
  t534 = extract<23:16>(v6429)
  t535 = extract<15:8>(v6429)
  t536 = extract<63:56>(v6299)
  t537 = extract<55:48>(v6299)
  t538 = extract<47:40>(v6299)
  t539 = extract<39:32>(v6299)
  t540 = extract<31:24>(v6299)
  t541 = extract<23:16>(v6299)
  t542 = extract<15:8>(v6299)
  t543 = extract<63:56>(v6461)
  t544 = extract<55:48>(v6461)
  t545 = extract<47:40>(v6461)
  t546 = extract<39:32>(v6461)
  t547 = extract<31:24>(v6461)
  t548 = extract<23:16>(v6461)
  t549 = extract<15:8>(v6461)
  t550 = (v6523 | extract<31:0>(v4727))
  t551 = (v6534 | v6526)
  t552 = (v6537 | extract<31:0>(v6355))
  t553 = (0x1 & v6552)
  t554 = extract<63:56>(v6581)
  t555 = extract<55:48>(v6581)
  t556 = extract<47:40>(v6581)
  t557 = extract<39:32>(v6581)
  t558 = extract<31:24>(v6581)
  t559 = extract<23:16>(v6581)
  t560 = extract<15:8>(v6581)
  t561 = extract<63:56>(v6811)
  t562 = extract<55:48>(v6811)
  t563 = extract<47:40>(v6811)
  t564 = extract<39:32>(v6811)
  t565 = extract<31:24>(v6811)
  t566 = extract<23:16>(v6811)
  t567 = extract<15:8>(v6811)
  t568 = extract<63:56>(v6959)
  t569 = extract<55:48>(v6959)
  t570 = extract<47:40>(v6959)
  t571 = extract<39:32>(v6959)
  t572 = extract<31:24>(v6959)
  t573 = extract<23:16>(v6959)
  t574 = extract<15:8>(v6959)
  t575 = extract<63:56>(v7035)
  t576 = extract<55:48>(v7035)
  t577 = extract<47:40>(v7035)
  t578 = extract<39:32>(v7035)
  t579 = extract<31:24>(v7035)
  t580 = extract<23:16>(v7035)
  t581 = extract<15:8>(v7035)
  t582 = extract<63:56>(v7098)
  t583 = extract<55:48>(v7098)
  t584 = extract<47:40>(v7098)
  t585 = extract<39:32>(v7098)
  t586 = extract<31:24>(v7098)
  t587 = extract<23:16>(v7098)
  t588 = extract<15:8>(v7098)
  t589 = extract<63:56>(v7347)
  t590 = extract<55:48>(v7347)
  t591 = extract<47:40>(v7347)
  t592 = extract<39:32>(v7347)
  t593 = extract<31:24>(v7347)
  t594 = extract<23:16>(v7347)
  t595 = extract<15:8>(v7347)
  t596 = extract<63:56>(v7305)
  t597 = extract<55:48>(v7305)
  t598 = extract<47:40>(v7305)
  t599 = extract<39:32>(v7305)
  t600 = extract<31:24>(v7305)
  t601 = extract<23:16>(v7305)
  t602 = extract<15:8>(v7305)
  t603 = extract<63:56>(v7339)
  t604 = extract<55:48>(v7339)
  t605 = extract<47:40>(v7339)
  t606 = extract<39:32>(v7339)
  t607 = extract<31:24>(v7339)
  t608 = extract<23:16>(v7339)
  t609 = extract<15:8>(v7339)
  t610 = (v7333 & v7482)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013c6a2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805df50e: mov rbp, rsp
    rbp = v2770;

    // 0x1805df518: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805df520: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805df529: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805df532: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805df53e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805df54d: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1805df555: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1805df561: sub r10, r8
    r10 = t1;

    // 0x1805df576: mov rax, rdx
    rax = v2888;

    // 0x1805df59e: mov r9, rax
    r9 = v2890;

    // 0x1805df5a8: imul r10, rax
    r10 = v2863;

    // 0x1805df5ac: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1805df5b4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1805df5c0: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1805df5de: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1805df5ea: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1805df5f9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1805df605: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1805df62a: mov r14, r15
    r14 = v3042;

    // 0x1805df645: or r10, r14
    r10 = v3059;

    // 0x1805df64b: mov r14, r15
    r14 = v3042;

    // 0x1805df672: or r11, r14
    r11 = v3159;

    // 0x1805df675: mov r10, r15
    r10 = v3042;

    // 0x1805df68b: btr r11, 0x3f
    r11 = v3180;

    // 0x1805df697: add r11, rax
    r11 = v3227;

    // 0x1805df69a: imul r11, rsi
    r11 = v3235;

    // 0x1805df6cf: mov r14, r15
    r14 = v3042;

    // 0x1805df6ea: or r8, r14
    r8 = v3291;

    // 0x1805df6ed: mov r14, r15
    r14 = v3042;

    // 0x1805df714: add r10, rax
    r10 = v3396;

    // 0x1805df71e: add r10, r11
    r10 = v3243;

    // 0x1805df74b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2818;

    // 0x1805df75f: imul r11, rbx
    r11 = v3460;

    // 0x1805df771: mov r11, r9
    r11 = v2930;

    // 0x1805df774: imul r10, r9
    r10 = v3510;

    // 0x1805df7b3: imul r10, rbx
    r10 = v3563;

    // 0x1805df7ba: mov rax, rdx
    rax = v3225;

    // 0x1805df7bd: sub rax, rdi
    rax = t2;

    // 0x1805df7c0: imul rax, qword ptr [rbp - 0x10]
    rax = v3595;

    // 0x1805df7d6: mov rdi, r14
    rdi = v3468;

    // 0x1805df7dc: mov r13, rdx
    r13 = v3225;

    // 0x1805df7ff: mov r9, rsi
    r9 = v2909;

    // 0x1805df802: imul r8, rsi
    r8 = v3649;

    // 0x1805df816: imul rdi, rbx
    rdi = v3690;

    // 0x1805df837: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2990;

    // 0x1805df83b: add r8, rdx
    r8 = t3;

    // 0x1805df845: sub r8, rax
    r8 = t4;

    // 0x1805df852: add r10, r8
    r10 = t5;

    // 0x1805df874: mov rsi, r11
    rsi = v3518;

    // 0x1805df877: imul rdi, r11
    rdi = v3798;

    // 0x1805df87b: imul r10, rbx
    r10 = v3759;

    // 0x1805df87f: add r10, r8
    r10 = t6;

    // 0x1805df8b0: imul rdi, r9
    rdi = v3863;

    // 0x1805df8d4: imul r8, rbx
    r8 = v3902;

    // 0x1805df8fe: imul r10, r11
    r10 = v3941;

    // 0x1805df90f: mov r8, rcx
    r8 = v2859;

    // 0x1805df915: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3016;

    // 0x1805df919: sub rax, rcx
    rax = v3981;

    // 0x1805df93d: mov r11, r8
    r11 = v3979;

    // 0x1805df940: sub rdx, rcx
    rdx = v3728;

    // 0x1805df943: add rdx, rax
    rdx = t7;

    // 0x1805df950: add r8, rdx
    r8 = t8;

    // 0x1805df957: mov rax, r10
    rax = v4000;

    // 0x1805df95a: mov r10, r9
    r10 = v3674;

    // 0x1805df95d: imul rax, r9
    rax = v4067;

    // 0x1805df961: sub r8, rax
    r8 = t9;

    // 0x1805df964: imul r8, rbx
    r8 = v4075;

    // 0x1805df968: add r8, rax
    r8 = t10;

    // 0x1805df96b: lea rax, [r8 + rcx]
    rax = v4087;

    // 0x1805df96f: neg r8
    r8 = t11;

    // 0x1805df972: imul r8, rsi
    r8 = v4097;

    // 0x1805df976: add r8, rax
    r8 = t12;

    // 0x1805df994: mov rax, r13
    rax = v3637;

    // 0x1805df9aa: imul r8, r9
    r8 = v4159;

    // 0x1805df9d8: imul r9, rsi
    r9 = v4209;

    // 0x1805df9dc: mov r14, rsi
    r14 = v3806;

    // 0x1805df9fa: mov rax, r13
    rax = v3637;

    // 0x1805df9fd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3029;

    // 0x1805dfa01: sub rax, rcx
    rax = t13;

    // 0x1805dfa04: imul rax, qword ptr [rbp - 0x10]
    rax = v4277;

    // 0x1805dfa09: mov rax, qword ptr [rax + rcx]
    rax = v3816;

    // 0x1805dfa11: sub rcx, r13
    rcx = t14;

    // 0x1805dfa21: add rax, rcx
    rax = t15;

    // 0x1805dfa24: mov rdx, rcx
    rdx = v4302;

    // 0x1805dfa31: add rcx, rax
    rcx = t16;

    // 0x1805dfa41: add rax, rdx
    rax = t17;

    // 0x1805dfa44: imul rcx, r10
    rcx = v4331;

    // 0x1805dfa48: sub rax, rcx
    rax = t18;

    // 0x1805dfa5c: add r12, rax
    r12 = t19;

    // 0x1805dfa5f: imul r12, rbx
    r12 = v4381;

    // 0x1805dfa63: add r12, rcx
    r12 = t20;

    // 0x1805dfa70: mov r8, qword ptr [rbp - 0x28]
    r8 = v2951;

    // 0x1805dfa74: mov rax, r8
    rax = v4403;

    // 0x1805dfa77: xor rax, rdx
    rax = t21;

    // 0x1805dfa7a: imul rax, rdx
    rax = t22;

    // 0x1805dfa7e: mov rcx, rax
    rcx = v4414;

    // 0x1805dfa81: shr rcx, 0x3c
    rcx = t23;

    // 0x1805dfa85: mov rsi, rax
    rsi = v4414;

    // 0x1805dfa88: shr rsi, 0x20
    rsi = t24;

    // 0x1805dfa8c: shr rsi, cl
    rsi = t25;

    // 0x1805dfa8f: xor rsi, rax
    rsi = t26;

    // 0x1805dfa9c: mov rdi, r8
    rdi = v4403;

    // 0x1805dfa9f: mov r9, r8
    r9 = v4403;

    // 0x1805dfaa2: xor rdi, rax
    rdi = t27;

    // 0x1805dfaa5: imul rdi, rax
    rdi = t28;

    // 0x1805dfaa9: mov rcx, rdi
    rcx = v4463;

    // 0x1805dfaac: shr rcx, 0x3c
    rcx = t29;

    // 0x1805dfab0: mov r8, rdi
    r8 = v4463;

    // 0x1805dfab3: shr r8, 0x20
    r8 = t30;

    // 0x1805dfab7: shr r8, cl
    r8 = t31;

    // 0x1805dfaba: imul rsi, rdx
    rsi = t32;

    // 0x1805dfabe: xor r8, rdi
    r8 = t33;

    // 0x1805dfac1: imul r8, rax
    r8 = t34;

    // 0x1805dfacf: mov rdx, r9
    rdx = v4454;

    // 0x1805dfad2: xor rdx, rax
    rdx = t35;

    // 0x1805dfad5: imul rdx, rax
    rdx = t36;

    // 0x1805dfad9: mov rcx, rdx
    rcx = v4518;

    // 0x1805dfadc: shr rcx, 0x3c
    rcx = t37;

    // 0x1805dfae0: mov rdi, rdx
    rdi = v4518;

    // 0x1805dfae3: shr rdi, 0x20
    rdi = t38;

    // 0x1805dfae7: shr rdi, cl
    rdi = t39;

    // 0x1805dfaea: xor rdi, rdx
    rdi = t40;

    // 0x1805dfaed: imul rdi, rax
    rdi = t41;

    // 0x1805dfaf1: lea rax, [r12 + rbp]
    rax = t42;

    // 0x1805dfaf5: add rax, -0x30
    rax = t43;

    // 0x1805dfafd: neg r12
    r12 = t44;

    // 0x1805dfb00: imul r12, r14
    r12 = v4579;

    // 0x1805dfb04: xor r8, rsi
    r8 = t45;

    // 0x1805dfb18: add rdx, r8
    rdx = t46;

    // 0x1805dfb1b: xor rdi, rsi
    rdi = t47;

    // 0x1805dfb2a: xor r8, rdi
    r8 = t48;

    // 0x1805dfb2d: setne al
    rax = t49;

    // 0x1805dfb3d: mov rdi, r9
    rdi = v4454;

    // 0x1805dfb40: mov r14, r9
    r14 = v4454;

    // 0x1805dfb43: xor rdi, rax
    rdi = t50;

    // 0x1805dfb46: imul rdi, rax
    rdi = t51;

    // 0x1805dfb4a: mov rcx, rdi
    rcx = v4664;

    // 0x1805dfb4d: shr rcx, 0x3c
    rcx = t52;

    // 0x1805dfb51: mov r9, rdi
    r9 = v4664;

    // 0x1805dfb54: shr r9, 0x20
    r9 = t53;

    // 0x1805dfb58: shr r9, cl
    r9 = t54;

    // 0x1805dfb5b: xor r9, rdi
    r9 = t55;

    // 0x1805dfb5e: imul r9, rax
    r9 = t56;

    // 0x1805dfb62: xor r9, rsi
    r9 = t57;

    // 0x1805dfb71: xor rax, r9
    rax = t58;

    // 0x1805dfb74: setne cl
    rcx = t59;

    // 0x1805dfb7c: or rax, r8
    rax = t60;

    // 0x1805dfb7f: sete dil
    rdi = t61;

    // 0x1805dfb8d: mov r8, r14
    r8 = v4655;

    // 0x1805dfb90: xor r8, rax
    r8 = t62;

    // 0x1805dfb93: imul r8, rax
    r8 = t63;

    // 0x1805dfb97: mov rcx, r8
    rcx = v4763;

    // 0x1805dfb9a: shr rcx, 0x3c
    rcx = t64;

    // 0x1805dfb9e: mov r9, r8
    r9 = v4763;

    // 0x1805dfba1: shr r9, 0x20
    r9 = t65;

    // 0x1805dfba5: shr r9, cl
    r9 = t66;

    // 0x1805dfba8: xor r9, r8
    r9 = t67;

    // 0x1805dfbab: imul r9, rax
    r9 = t68;

    // 0x1805dfbaf: xor r9, rsi
    r9 = t69;

    // 0x1805dfbc1: setne cl
    rcx = t70;

    // 0x1805dfbcc: sete al
    rax = t71;

    // 0x1805dfbcf: and eax, edi
    rax = t72;

    // 0x1805dfbd1: mov r13, rax
    r13 = v4841;

    // 0x1805dfbe2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4289;

    // 0x1805dfbe6: mov r9, rsi
    r9 = v4863;

    // 0x1805dfbe9: xor r9, r8
    r9 = t73;

    // 0x1805dfbec: imul r9, r8
    r9 = t74;

    // 0x1805dfbf0: mov rcx, r9
    rcx = v4874;

    // 0x1805dfbf3: shr rcx, 0x3c
    rcx = t75;

    // 0x1805dfbf7: mov rdi, r9
    rdi = v4874;

    // 0x1805dfbfa: shr rdi, 0x20
    rdi = t76;

    // 0x1805dfbfe: shr rdi, cl
    rdi = t77;

    // 0x1805dfc0b: mov r10, rsi
    r10 = v4863;

    // 0x1805dfc0e: mov r14, rsi
    r14 = v4863;

    // 0x1805dfc11: xor r10, rax
    r10 = t78;

    // 0x1805dfc14: imul r10, rax
    r10 = t79;

    // 0x1805dfc18: mov rcx, r10
    rcx = v4916;

    // 0x1805dfc1b: shr rcx, 0x3c
    rcx = t80;

    // 0x1805dfc1f: mov rsi, r10
    rsi = v4916;

    // 0x1805dfc22: shr rsi, 0x20
    rsi = t81;

    // 0x1805dfc26: shr rsi, cl
    rsi = t82;

    // 0x1805dfc29: xor rdi, r9
    rdi = t83;

    // 0x1805dfc2c: imul rdi, r8
    rdi = t84;

    // 0x1805dfc30: xor rsi, r10
    rsi = t85;

    // 0x1805dfc33: imul rsi, rax
    rsi = t86;

    // 0x1805dfc37: xor rdi, rsi
    rdi = t87;

    // 0x1805dfc44: xor r8, rdi
    r8 = t88;

    // 0x1805dfc51: mov r10, r14
    r10 = v4907;

    // 0x1805dfc54: mov rdi, r14
    rdi = v4907;

    // 0x1805dfc57: xor rdi, rax
    rdi = t89;

    // 0x1805dfc5a: imul rdi, rax
    rdi = t90;

    // 0x1805dfc5e: mov rcx, rdi
    rcx = v4996;

    // 0x1805dfc61: shr rcx, 0x3c
    rcx = t91;

    // 0x1805dfc65: mov r9, rdi
    r9 = v4996;

    // 0x1805dfc68: shr r9, 0x20
    r9 = t92;

    // 0x1805dfc6c: shr r9, cl
    r9 = t93;

    // 0x1805dfc6f: xor r9, rdi
    r9 = t94;

    // 0x1805dfc72: imul r9, rax
    r9 = t95;

    // 0x1805dfc76: xor r9, rsi
    r9 = t96;

    // 0x1805dfc83: xor rax, r9
    rax = t97;

    // 0x1805dfc86: imul rdx, r13
    rdx = t98;

    // 0x1805dfc8d: mov r14, r11
    r14 = v4028;

    // 0x1805dfc94: mov r11, qword ptr [rbp - 0x18]
    r11 = v3674;

    // 0x1805dfcac: sub rdi, rdx
    rdi = t99;

    // 0x1805dfcaf: imul rdi, rcx
    rdi = v5093;

    // 0x1805dfcb3: or rax, r8
    rax = t100;

    // 0x1805dfcb6: sete al
    rax = t101;

    // 0x1805dfcc3: mov r9, r10
    r9 = v4985;

    // 0x1805dfcc6: mov r13, r10
    r13 = v4985;

    // 0x1805dfcc9: xor r9, r8
    r9 = t102;

    // 0x1805dfccc: imul r9, r8
    r9 = t103;

    // 0x1805dfcd0: mov rcx, r9
    rcx = v5127;

    // 0x1805dfcd3: shr rcx, 0x3c
    rcx = t104;

    // 0x1805dfcd7: mov r10, r9
    r10 = v5127;

    // 0x1805dfcda: shr r10, 0x20
    r10 = t105;

    // 0x1805dfcde: shr r10, cl
    r10 = t106;

    // 0x1805dfce1: xor r10, r9
    r10 = t107;

    // 0x1805dfce4: imul r10, r8
    r10 = t108;

    // 0x1805dfce8: and r11b, al
    r11 = t109;

    // 0x1805dfceb: xor r10, rsi
    r10 = t110;

    // 0x1805dfcfd: sete cl
    rcx = t111;

    // 0x1805dfd00: mov r10, rcx
    r10 = v5198;

    // 0x1805dfd0d: mov r8, r13
    r8 = v5118;

    // 0x1805dfd10: xor r8, rax
    r8 = t112;

    // 0x1805dfd13: imul r8, rax
    r8 = t113;

    // 0x1805dfd17: mov rcx, r8
    rcx = v5213;

    // 0x1805dfd1a: shr rcx, 0x3c
    rcx = t114;

    // 0x1805dfd1e: mov r9, r8
    r9 = v5213;

    // 0x1805dfd21: shr r9, 0x20
    r9 = t115;

    // 0x1805dfd25: shr r9, cl
    r9 = t116;

    // 0x1805dfd28: movzx ecx, r11b
    rcx = t117;

    // 0x1805dfd2c: and r10d, ecx
    r10 = t118;

    // 0x1805dfd36: xor r9, r8
    r9 = t119;

    // 0x1805dfd39: imul r9, rax
    r9 = t120;

    // 0x1805dfd3d: xor r9, rsi
    r9 = t121;

    // 0x1805dfd40: add rdi, rdx
    rdi = t122;

    // 0x1805dfd43: sub r9, rdi
    r9 = t123;

    // 0x1805dfd50: add r11, r9
    r11 = t124;

    // 0x1805dfd53: imul r11, r10
    r11 = t125;

    // 0x1805dfd57: add r11, rdi
    r11 = t126;

    // 0x1805dfd64: mov rsi, r15
    rsi = v3042;

    // 0x1805dfd67: xor rsi, rdx
    rsi = v5321;

    // 0x1805dfd6e: mov rcx, rsi
    rcx = v5332;

    // 0x1805dfd75: mov rax, rsi
    rax = v5332;

    // 0x1805dfd8c: mov rdi, r15
    rdi = v3042;

    // 0x1805dfd8f: xor rdi, rsi
    rdi = v5368;

    // 0x1805dfd96: mov rcx, rdi
    rcx = v5379;

    // 0x1805dfd9d: mov r13, rdi
    r13 = v5379;

    // 0x1805dfdbf: mov rsi, r15
    rsi = v3042;

    // 0x1805dfdc2: xor rsi, rdx
    rsi = v5430;

    // 0x1805dfdc9: mov rcx, rsi
    rcx = v5441;

    // 0x1805dfdd0: mov rdi, rsi
    rdi = v5441;

    // 0x1805dfe1b: sub rsi, r11
    rsi = t127;

    // 0x1805dfe28: imul rsi, rax
    rsi = v5539;

    // 0x1805dfe2c: mov r8, rsi
    r8 = v5560;

    // 0x1805dfe2f: mov rax, rcx
    rax = v5472;

    // 0x1805dfe42: mov rsi, r15
    rsi = v3042;

    // 0x1805dfe45: xor rsi, rdx
    rsi = v5577;

    // 0x1805dfe4c: mov rcx, rsi
    rcx = v5588;

    // 0x1805dfe53: mov rdi, rsi
    rdi = v5588;

    // 0x1805dfe82: mov rdi, rcx
    rdi = v5669;

    // 0x1805dfe8f: xor r15, rdx
    r15 = v5673;

    // 0x1805dfe96: mov rcx, r15
    rcx = v5682;

    // 0x1805dfe9d: mov rsi, r15
    rsi = v5682;

    // 0x1805dfea4: shr rsi, cl
    rsi = v5697;

    // 0x1805dfeac: mov rbx, rdi
    rbx = v5713;

    // 0x1805dfec0: mov rax, rsi
    rax = v5733;

    // 0x1805dfec3: sub rax, r11
    rax = t128;

    // 0x1805dfec6: sub rax, r8
    rax = t129;

    // 0x1805dfec9: mov r10, r8
    r10 = v5564;

    // 0x1805dfedd: mov r14, qword ptr [rbp - 0x28]
    r14 = v2951;

    // 0x1805dfee1: mov rdi, r14
    rdi = v5784;

    // 0x1805dfee4: xor rdi, rdx
    rdi = t130;

    // 0x1805dfee7: imul rdi, rdx
    rdi = t131;

    // 0x1805dfeeb: mov rcx, rdi
    rcx = v5795;

    // 0x1805dfeee: shr rcx, 0x3c
    rcx = t132;

    // 0x1805dfef2: mov rsi, rdi
    rsi = v5795;

    // 0x1805dfef5: shr rsi, 0x20
    rsi = t133;

    // 0x1805dfef9: shr rsi, cl
    rsi = t134;

    // 0x1805dff06: add r13, rax
    r13 = t135;

    // 0x1805dff09: xor rsi, rdi
    rsi = t136;

    // 0x1805dff0c: imul rsi, rdx
    rsi = t137;

    // 0x1805dff1a: mov rdi, r14
    rdi = v5784;

    // 0x1805dff1d: xor rdi, rax
    rdi = t138;

    // 0x1805dff20: imul rdi, rax
    rdi = t139;

    // 0x1805dff24: mov rcx, rdi
    rcx = v5856;

    // 0x1805dff27: shr rcx, 0x3c
    rcx = t140;

    // 0x1805dff2b: mov r9, rdi
    r9 = v5856;

    // 0x1805dff2e: shr r9, 0x20
    r9 = t141;

    // 0x1805dff32: shr r9, cl
    r9 = t142;

    // 0x1805dff35: xor r9, rdi
    r9 = t143;

    // 0x1805dff38: imul r9, rax
    r9 = t144;

    // 0x1805dff3c: xor rsi, r9
    rsi = t145;

    // 0x1805dff49: xor rdi, rsi
    rdi = t146;

    // 0x1805dff56: mov r15, r14
    r15 = v5784;

    // 0x1805dff59: xor r15, rax
    r15 = t147;

    // 0x1805dff5c: imul r15, rax
    r15 = t148;

    // 0x1805dff60: mov rcx, r15
    rcx = v5923;

    // 0x1805dff63: shr rcx, 0x3c
    rcx = t149;

    // 0x1805dff67: mov rsi, r15
    rsi = v5923;

    // 0x1805dff6a: shr rsi, 0x20
    rsi = t150;

    // 0x1805dff6e: shr rsi, cl
    rsi = t151;

    // 0x1805dff71: xor rsi, r15
    rsi = t152;

    // 0x1805dff74: imul rsi, rax
    rsi = t153;

    // 0x1805dff78: xor rsi, r9
    rsi = t154;

    // 0x1805dff85: mov rax, r14
    rax = v5784;

    // 0x1805dff88: xor rax, r8
    rax = t155;

    // 0x1805dff8b: imul rax, r8
    rax = t156;

    // 0x1805dff8f: mov rcx, rax
    rcx = v5981;

    // 0x1805dff92: shr rcx, 0x3c
    rcx = t157;

    // 0x1805dff96: mov r15, rax
    r15 = v5981;

    // 0x1805dff99: shr r15, 0x20
    r15 = t158;

    // 0x1805dff9d: shr r15, cl
    r15 = t159;

    // 0x1805dffaa: xor rcx, rsi
    rcx = t160;

    // 0x1805dffad: or rcx, rdi
    rcx = t161;

    // 0x1805dffb0: xor r15, rax
    r15 = t162;

    // 0x1805dffb3: imul r15, r8
    r15 = t163;

    // 0x1805dffb7: xor r15, r9
    r15 = t164;

    // 0x1805dffc4: xor rsi, r15
    rsi = t165;

    // 0x1805dffc7: mov r15, rbx
    r15 = v5720;

    // 0x1805dffd5: mov rax, qword ptr [rbp - 0x68]
    rax = v4028;

    // 0x1805dffdc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3806;

    // 0x1805dffe3: lea rdx, [r10 + r13]
    rdx = v5769;

    // 0x1805dffe7: add rdx, r11
    rdx = t166;

    // 0x1805dfff4: sub rdi, rdx
    rdi = t167;

    // 0x1805dffff: imul rdi, rax
    rdi = v6095;

    // 0x1805e0006: or rsi, rcx
    rsi = t168;

    // 0x1805e0009: mov rax, qword ptr [rbp - 0x40]
    rax = v4560;

    // 0x1805e000d: mov rsi, qword ptr [r12 + rax]
    rsi = v3816;

    // 0x1805e0011: sete r10b
    r10 = t169;

    // 0x1805e001f: mov rax, r14
    rax = v5784;

    // 0x1805e0022: xor rax, r8
    rax = t170;

    // 0x1805e0025: imul rax, r8
    rax = t171;

    // 0x1805e0029: mov rcx, rax
    rcx = v6151;

    // 0x1805e002c: shr rcx, 0x3c
    rcx = t172;

    // 0x1805e0030: mov r12, rax
    r12 = v6151;

    // 0x1805e0033: shr r12, 0x20
    r12 = t173;

    // 0x1805e0037: shr r12, cl
    r12 = t174;

    // 0x1805e003a: and r10d, ebx
    r10 = t175;

    // 0x1805e003d: xor r12, rax
    r12 = t176;

    // 0x1805e0040: imul r12, r8
    r12 = t177;

    // 0x1805e0044: xor r12, r9
    r12 = t178;

    // 0x1805e0047: sub r12, r11
    r12 = t179;

    // 0x1805e004a: sub r12, qword ptr [rbp - 0x88]
    r12 = t180;

    // 0x1805e0051: sub r12, r13
    r12 = v6214;

    // 0x1805e0054: sub r12, rdi
    r12 = t181;

    // 0x1805e0061: add rax, r12
    rax = t182;

    // 0x1805e0064: add rdx, qword ptr [rbp - 0x80]
    rdx = t183;

    // 0x1805e0068: add rdx, rdi
    rdx = t184;

    // 0x1805e0075: add rcx, rdx
    rcx = t185;

    // 0x1805e0078: imul rax, r10
    rax = t186;

    // 0x1805e007c: mov r9, r10
    r9 = v6181;

    // 0x1805e0083: add rcx, rax
    rcx = t187;

    // 0x1805e0086: mov rax, rcx
    rax = v6291;

    // 0x1805e008d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x1805e0091: mov r8, r14
    r8 = v5784;

    // 0x1805e0094: sub rdi, r14
    rdi = t188;

    // 0x1805e0097: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4841;

    // 0x1805e009b: mov rdx, rcx
    rdx = v6324;

    // 0x1805e009e: imul rdx, rdi
    rdx = t189;

    // 0x1805e00a2: add r8, rdx
    r8 = t190;

    // 0x1805e00a5: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5547;

    // 0x1805e00ac: mov r14, rbx
    r14 = v6340;

    // 0x1805e00af: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5073;

    // 0x1805e00b9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5247;

    // 0x1805e00c0: or r14, r11
    r14 = t191;

    // 0x1805e00c3: sub rsi, r8
    rsi = t192;

    // 0x1805e00c6: imul rsi, r14
    rsi = t193;

    // 0x1805e00ce: add rdx, rsi
    rdx = t194;

    // 0x1805e00d1: add rsi, r8
    rsi = t195;

    // 0x1805e00d4: sub rdi, rdx
    rdi = t196;

    // 0x1805e00db: add rdx, rdi
    rdx = v6385;

    // 0x1805e00de: add rsi, rdi
    rsi = v6393;

    // 0x1805e00e1: or r9, qword ptr [rbp - 0x18]
    r9 = t197;

    // 0x1805e00e5: neg rdx
    rdx = t198;

    // 0x1805e00e8: imul rdx, r9
    rdx = t199;

    // 0x1805e00ec: mov r8, r9
    r8 = v6429;

    // 0x1805e00f3: add rsi, rdx
    rsi = t200;

    // 0x1805e00f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5651;

    // 0x1805e0104: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2831;

    // 0x1805e010b: mov r9, qword ptr [rbp - 0x100]
    r9 = v3003;

    // 0x1805e0112: sub r9, rdi
    r9 = t201;

    // 0x1805e011c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1805e012f: mov eax, dword ptr [rbp - 0x5c]
    rax = t202;

    // 0x1805e0132: or eax, dword ptr [rbp - 0x58]
    rax = t203;

    // 0x1805e0135: mov esi, dword ptr [rbp - 0x54]
    rsi = t204;

    // 0x1805e0138: or esi, eax
    rsi = t205;

    // 0x1805e013d: or esi, r14d
    rsi = t206;

    // 0x1805e0143: and edx, esi
    rdx = t207;

    // 0x1805e0145: or rdx, r8
    rdx = t208;

    // 0x1805e0148: imul rdx, r9
    rdx = t209;

    // 0x1805e014c: add rdx, rdi
    rdx = t210;

    // 0x1805e015e: mov rdx, rcx
    rdx = v6324;

    // 0x1805e0161: imul rsi, rcx
    rsi = t211;

    // 0x1805e016f: add r15, rsi
    r15 = t212;

    // 0x1805e0172: imul r15, r10
    r15 = v6610;

    // 0x1805e0176: sub rsi, r15
    rsi = t213;

    // 0x1805e0183: add r13, rsi
    r13 = t214;

    // 0x1805e0186: mov r9, r11
    r9 = v6353;

    // 0x1805e0189: imul r13, r11
    r13 = t215;

    // 0x1805e018d: or r9, r10
    r9 = t216;

    // 0x1805e0190: mov r10, qword ptr [rbp - 0x120]
    r10 = v2844;

    // 0x1805e0197: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4260;

    // 0x1805e019e: sub r10, rcx
    r10 = v6653;

    // 0x1805e01a1: mov rdi, r10
    rdi = v6657;

    // 0x1805e01a4: mov r14, r10
    r14 = v6657;

    // 0x1805e01a7: imul rdi, rdx
    rdi = t217;

    // 0x1805e01ab: mov rax, qword ptr [rbp - 0xf0]
    rax = v3769;

    // 0x1805e01b2: sub rax, rcx
    rax = v6673;

    // 0x1805e01b5: sub rax, rdi
    rax = t218;

    // 0x1805e01b8: imul rax, r9
    rax = t219;

    // 0x1805e01bc: lea r10, [rdi + rcx]
    r10 = v6669;

    // 0x1805e01c0: add rdi, rax
    rdi = t220;

    // 0x1805e01c3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3730;

    // 0x1805e01ca: sub r11, rdi
    r11 = t221;

    // 0x1805e01cd: sub r11, rcx
    r11 = v6707;

    // 0x1805e01d0: mov rcx, r11
    rcx = v6715;

    // 0x1805e01dd: add r11, rcx
    r11 = t222;

    // 0x1805e01e0: add rax, r10
    rax = t223;

    // 0x1805e01e3: mov r8, rbx
    r8 = v6340;

    // 0x1805e01e6: imul r11, rbx
    r11 = v6727;

    // 0x1805e01ea: add rdi, r11
    rdi = t224;

    // 0x1805e01ed: add rax, r11
    rax = t225;

    // 0x1805e01f0: mov r10, r14
    r10 = v6667;

    // 0x1805e01f3: sub r10, rdi
    r10 = t226;

    // 0x1805e01f6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5720;

    // 0x1805e0201: add rdi, r10
    rdi = v6749;

    // 0x1805e0204: add rax, r10
    rax = v6757;

    // 0x1805e0207: neg rdi
    rdi = t227;

    // 0x1805e020a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6429;

    // 0x1805e020e: imul rdi, rdx
    rdi = t228;

    // 0x1805e0212: add rax, rdi
    rax = t229;

    // 0x1805e021d: mov r11, qword ptr [rbp - 0x118]
    r11 = v2964;

    // 0x1805e0224: mov r14, qword ptr [rbp - 0x110]
    r14 = v2977;

    // 0x1805e022b: sub r11, r14
    r11 = t230;

    // 0x1805e0238: mov r10, qword ptr [rbp - 0x20]
    r10 = v4841;

    // 0x1805e023c: imul rdi, r10
    rdi = t231;

    // 0x1805e0240: imul r10, r11
    r10 = t232;

    // 0x1805e0244: add r14, r10
    r14 = t233;

    // 0x1805e0247: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4289;

    // 0x1805e024b: sub rcx, r14
    rcx = t234;

    // 0x1805e024e: imul rcx, qword ptr [rbp - 0x28]
    rcx = t235;

    // 0x1805e0253: add r10, rcx
    r10 = t236;

    // 0x1805e0256: sub r11, r10
    r11 = t237;

    // 0x1805e026b: sub rax, r14
    rax = t238;

    // 0x1805e026e: sub rax, r11
    rax = v6905;

    // 0x1805e0271: sub rax, rcx
    rax = t239;

    // 0x1805e027e: add r10, rax
    r10 = t240;

    // 0x1805e0281: add rcx, r14
    rcx = t241;

    // 0x1805e0284: add rcx, r11
    rcx = v6939;

    // 0x1805e0287: imul r10, rdx
    r10 = t242;

    // 0x1805e028b: add rcx, r10
    rcx = t243;

    // 0x1805e0296: imul r9, qword ptr [rbp - 0xe8]
    r9 = t244;

    // 0x1805e029e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4048;

    // 0x1805e02a2: sub rcx, r9
    rcx = t245;

    // 0x1805e02a5: mov r10, r8
    r10 = v6743;

    // 0x1805e02a8: imul rcx, r8
    rcx = v6984;

    // 0x1805e02ac: add rcx, r9
    rcx = t246;

    // 0x1805e02af: mov rax, qword ptr [rbp - 0x70]
    rax = v3016;

    // 0x1805e02b3: add rax, rcx
    rax = v6998;

    // 0x1805e02b6: or rdx, rbx
    rdx = v6805;

    // 0x1805e02b9: neg rcx
    rcx = t247;

    // 0x1805e02bc: imul rcx, rdx
    rcx = t248;

    // 0x1805e02c0: add rcx, rax
    rcx = t249;

    // 0x1805e02cb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4591;

    // 0x1805e02d2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5733;

    // 0x1805e02d9: sub r8, rcx
    r8 = t250;

    // 0x1805e02e6: add rax, r8
    rax = t251;

    // 0x1805e02e9: add rcx, qword ptr [rbp - 0x80]
    rcx = t252;

    // 0x1805e02f7: add r8, rcx
    r8 = t253;

    // 0x1805e02fe: add r8, rax
    r8 = v7086;

    // 0x1805e0309: sub rsi, r13
    rsi = t254;

    // 0x1805e0316: add rax, rsi
    rax = t255;

    // 0x1805e0319: imul rax, r10
    rax = v7127;

    // 0x1805e031d: sub rsi, rax
    rsi = t256;

    // 0x1805e032a: add r8, rsi
    r8 = t257;

    // 0x1805e0331: sub rsi, r8
    rsi = v7139;

    // 0x1805e033e: add r9, rsi
    r9 = t258;

    // 0x1805e0341: imul r9, qword ptr [rbp - 0x18]
    r9 = v7171;

    // 0x1805e0346: sub rsi, r9
    rsi = t259;

    // 0x1805e0353: add r10, rsi
    r10 = t260;

    // 0x1805e0356: imul r10, qword ptr [rbp - 0x38]
    r10 = t261;

    // 0x1805e035b: add rdi, qword ptr [rbp - 0x78]
    rdi = t262;

    // 0x1805e035f: add rdi, r15
    rdi = t263;

    // 0x1805e0362: add rdi, r13
    rdi = t264;

    // 0x1805e0365: add rdi, rax
    rdi = t265;

    // 0x1805e0368: add rdi, r8
    rdi = v7229;

    // 0x1805e036b: add rdi, r9
    rdi = t266;

    // 0x1805e036e: add rdi, r10
    rdi = t267;

    // 0x1805e037b: add rax, rdi
    rax = t268;

    // 0x1805e037e: add rax, qword ptr [rbp - 0x40]
    rax = t269;

    // 0x1805e0389: pop rbp
    rbp = v2057;

    // 0x1803cab1b: mov rsp, r12
    rsp = v6497;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6461;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6581;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6811;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6959;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v7035;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7321;

    // 0x18014a178: mov rax, rcx
    rax = v7319;

    // 0x18014a185: mov rsi, rcx
    rsi = v7319;

    // 0x18014a188: imul rsi, r11
    rsi = t270;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7427;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t271;

    // 0x18014a193: mov rcx, rsi
    rcx = v7427;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t272;

    // 0x18014a19a: shr rdx, cl
    rdx = t273;

    // 0x18014a19d: xor rdx, rsi
    rdx = t274;

    // 0x18014a1a0: imul rdx, r11
    rdx = t275;

    // 0x18014a1a4: xor rdx, rax
    rdx = t276;

    // 0x18014a1b1: imul rax, rdx
    rax = t277;

    // 0x18014a1bf: xor rcx, rax
    rcx = t278;

    // 0x18014a1d1: imul rdx, rax
    rdx = t279;

    // 0x18014a1df: xor rsi, rdx
    rsi = t280;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7482;

    // 0x18014a1ea: mov rax, r11
    rax = v7512;

    // 0x18014a1ed: mul r10
    rax = t281;
    rdx = t282;

    // 0x18014a1f0: div r8
    rax = t283;
    rdx = t284;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t313;
    *(uint8_t*)0x7fff001feec6 = t314;
    *(uint8_t*)0x7fff001feec5 = t315;
    *(uint8_t*)0x7fff001feec4 = t316;
    *(uint8_t*)0x7fff001feec3 = t317;
    *(uint8_t*)0x7fff001feec2 = t318;
    *(uint8_t*)0x7fff001feec1 = t319;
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
    *(uint8_t*)0x7fff001feee7 = t320;
    *(uint8_t*)0x7fff001feee6 = t321;
    *(uint8_t*)0x7fff001feee5 = t322;
    *(uint8_t*)0x7fff001feee4 = t323;
    *(uint8_t*)0x7fff001feee3 = t324;
    *(uint8_t*)0x7fff001feee2 = t325;
    *(uint8_t*)0x7fff001feee1 = t326;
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
    *(uint8_t*)0x7fff001feeff = t327;
    *(uint8_t*)0x7fff001feefe = t328;
    *(uint8_t*)0x7fff001feefd = t329;
    *(uint8_t*)0x7fff001feefc = t330;
    *(uint8_t*)0x7fff001feefb = t331;
    *(uint8_t*)0x7fff001feefa = t332;
    *(uint8_t*)0x7fff001feef9 = t333;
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
    *(uint8_t*)0x7fff001fef0f = t334;
    *(uint8_t*)0x7fff001fef0e = t335;
    *(uint8_t*)0x7fff001fef0d = t336;
    *(uint8_t*)0x7fff001fef0c = t337;
    *(uint8_t*)0x7fff001fef0b = t338;
    *(uint8_t*)0x7fff001fef0a = t339;
    *(uint8_t*)0x7fff001fef09 = t340;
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
    *(uint8_t*)0x7fff001fef37 = t341;
    *(uint8_t*)0x7fff001fef36 = t342;
    *(uint8_t*)0x7fff001fef35 = t343;
    *(uint8_t*)0x7fff001fef34 = t344;
    *(uint8_t*)0x7fff001fef33 = t345;
    *(uint8_t*)0x7fff001fef32 = t346;
    *(uint8_t*)0x7fff001fef31 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef7f = t355;
    *(uint8_t*)0x7fff001fef7e = t356;
    *(uint8_t*)0x7fff001fef7d = t357;
    *(uint8_t*)0x7fff001fef7c = t358;
    *(uint8_t*)0x7fff001fef7b = t359;
    *(uint8_t*)0x7fff001fef7a = t360;
    *(uint8_t*)0x7fff001fef79 = t361;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t362;
    *(uint8_t*)0x7fff001fefbe = t363;
    *(uint8_t*)0x7fff001fefbd = t364;
    *(uint8_t*)0x7fff001fefbc = t365;
    *(uint8_t*)0x7fff001fefbb = t366;
    *(uint8_t*)0x7fff001fefba = t367;
    *(uint8_t*)0x7fff001fefb9 = t368;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e95e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013c6b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013c6c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805df50d: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805df51c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x75;
    *(uint8_t*)0x7fff001fedb6 = 0x6d;
    *(uint8_t*)0x7fff001fedb5 = 0xdb;
    *(uint8_t*)0x7fff001fedb4 = 0xcb;
    *(uint8_t*)0x7fff001fedb3 = 0x67;
    *(uint8_t*)0x7fff001fedb2 = 0x43;
    *(uint8_t*)0x7fff001fedb1 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1805df525: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1805df52e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1805df537: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t376;
    *(uint8_t*)0x7fff001fed2e = t377;
    *(uint8_t*)0x7fff001fed2d = t378;
    *(uint8_t*)0x7fff001fed2c = t379;
    *(uint8_t*)0x7fff001fed2b = t380;
    *(uint8_t*)0x7fff001fed2a = t381;
    *(uint8_t*)0x7fff001fed29 = t382;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x1805df546: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t383;
    *(uint8_t*)0x7fff001fed16 = t384;
    *(uint8_t*)0x7fff001fed15 = t385;
    *(uint8_t*)0x7fff001fed14 = t386;
    *(uint8_t*)0x7fff001fed13 = t387;
    *(uint8_t*)0x7fff001fed12 = t388;
    *(uint8_t*)0x7fff001fed11 = t389;
    *(uint64_t*)0x7fff001fed10 = v2844;

    // 0x1805df570: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5e93498c44193a;

    // 0x1805df585: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x585852b4a60e27ae;

    // 0x1805df596: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x585852b4a60e27ad;

    // 0x1805df5a4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x1805df5bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v2951;

    // 0x1805df5c8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v2964;

    // 0x1805df5d7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2977;

    // 0x1805df5e6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t404;
    *(uint8_t*)0x7fff001fedee = t405;
    *(uint8_t*)0x7fff001feded = t406;
    *(uint8_t*)0x7fff001fedec = t407;
    *(uint8_t*)0x7fff001fedeb = t408;
    *(uint8_t*)0x7fff001fedea = t409;
    *(uint8_t*)0x7fff001fede9 = t410;
    *(uint64_t*)0x7fff001fede8 = v2990;

    // 0x1805df5f2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v3003;

    // 0x1805df601: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3016;

    // 0x1805df60d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t418;
    *(uint8_t*)0x7fff001fee16 = t419;
    *(uint8_t*)0x7fff001fee15 = t420;
    *(uint8_t*)0x7fff001fee14 = t421;
    *(uint8_t*)0x7fff001fee13 = t422;
    *(uint8_t*)0x7fff001fee12 = t423;
    *(uint8_t*)0x7fff001fee11 = t424;
    *(uint64_t*)0x7fff001fee10 = v3029;

    // 0x1805df637: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1805df657: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805df67c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805df6a8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x13f5639c2287d4f9;

    // 0x1805df6ab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805df6bb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x13f5639c2287d4fa;

    // 0x1805df6dc: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1805df6f4: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805df778: mov qword ptr [r10 + rax], r8
    *(uint64_t*)0x7fff001fee00 = v3492;

    // 0x1805df7c5: mov qword ptr [rax + rdi], r8
    *(uint64_t*)0x7fff001fee00 = v3585;

    // 0x1805df83e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t425;
    *(uint8_t*)0x7fff001fed3e = t426;
    *(uint8_t*)0x7fff001fed3d = t427;
    *(uint8_t*)0x7fff001fed3c = t428;
    *(uint8_t*)0x7fff001fed3b = t429;
    *(uint8_t*)0x7fff001fed3a = t430;
    *(uint8_t*)0x7fff001fed39 = t431;
    *(uint64_t*)0x7fff001fed38 = v3730;

    // 0x1805df862: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x75;
    *(uint8_t*)0x7fff001fed46 = 0x1f;
    *(uint8_t*)0x7fff001fed45 = 0xa9;
    *(uint8_t*)0x7fff001fed44 = 0xab;
    *(uint8_t*)0x7fff001fed43 = 0x2b;
    *(uint8_t*)0x7fff001fed42 = 0xb4;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint64_t*)0x7fff001fed40 = v3769;

    // 0x1805df882: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0x7fff001fee07 = t432;
    *(uint8_t*)0x7fff001fee06 = t433;
    *(uint8_t*)0x7fff001fee05 = t434;
    *(uint8_t*)0x7fff001fee04 = t435;
    *(uint8_t*)0x7fff001fee03 = t436;
    *(uint8_t*)0x7fff001fee02 = t437;
    *(uint8_t*)0x7fff001fee01 = t438;
    *(uint64_t*)0x7fff001fee00 = v3816;

    // 0x1805df929: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x6c;
    *(uint8_t*)0x7fff001fed4e = 0xa0;
    *(uint8_t*)0x7fff001fed4d = 0x56;
    *(uint8_t*)0x7fff001fed4c = 0x2d;
    *(uint8_t*)0x7fff001fed4b = 0xf2;
    *(uint8_t*)0x7fff001fed4a = 0x6e;
    *(uint8_t*)0x7fff001fed49 = 0x11;
    *(uint64_t*)0x7fff001fed48 = v4000;

    // 0x1805df953: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t439;
    *(uint8_t*)0x7fff001fedee = t440;
    *(uint8_t*)0x7fff001feded = t441;
    *(uint8_t*)0x7fff001fedec = t442;
    *(uint8_t*)0x7fff001fedeb = t443;
    *(uint8_t*)0x7fff001fedea = t444;
    *(uint8_t*)0x7fff001fede9 = t445;
    *(uint64_t*)0x7fff001fede8 = v4048;

    // 0x1805df983: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x180320bef = t446;
    *(uint8_t*)0x180320bee = t447;
    *(uint8_t*)0x180320bed = t448;
    *(uint8_t*)0x180320bec = t449;
    *(uint8_t*)0x180320beb = t450;
    *(uint8_t*)0x180320bea = t451;
    *(uint8_t*)0x180320be9 = t452;
    *(uint64_t*)0x180320be8 = v4109;

    // 0x1805df9ae: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3674;

    // 0x1805df9df: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3806;

    // 0x1805df9f3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4260;

    // 0x1805dfa0d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v4289;

    // 0x1805dfa4b: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1805dfaf9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t460;
    *(uint8_t*)0x7fff001fedf6 = t461;
    *(uint8_t*)0x7fff001fedf5 = t462;
    *(uint8_t*)0x7fff001fedf4 = t463;
    *(uint8_t*)0x7fff001fedf3 = t464;
    *(uint8_t*)0x7fff001fedf2 = t465;
    *(uint8_t*)0x7fff001fedf1 = t466;
    *(uint64_t*)0x7fff001fedf0 = v4560;

    // 0x1805dfb07: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t467;
    *(uint8_t*)0x7fff001fed5e = t468;
    *(uint8_t*)0x7fff001fed5d = t469;
    *(uint8_t*)0x7fff001fed5c = t470;
    *(uint8_t*)0x7fff001fed5b = t471;
    *(uint8_t*)0x7fff001fed5a = t472;
    *(uint8_t*)0x7fff001fed59 = t473;
    *(uint64_t*)0x7fff001fed58 = v4591;

    // 0x1805dfb30: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint32_t*)0x7fff001fedd4 = t475;

    // 0x1805dfb77: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t476;
    *(uint32_t*)0x7fff001fedd8 = t477;

    // 0x1805dfbbe: cmp r9, rax
    *(bytes<0>*)<sym> = t478;

    // 0x1805dfbc4: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t479;
    *(uint32_t*)0x7fff001feddc = t480;

    // 0x1805dfbcf: and eax, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1805dfbd4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v4841;

    // 0x1805dfc90: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xc9;
    *(uint8_t*)0x7fff001fedce = 0xcc;
    *(uint8_t*)0x7fff001fedcd = 0x23;
    *(uint8_t*)0x7fff001fedcc = 0xe8;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0x3c;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v4028;

    // 0x1805dfc9b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5073;

    // 0x1805dfcfa: cmp r10, rax
    *(bytes<0>*)<sym> = t489;

    // 0x1805dfd28: movzx ecx, r11b
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1805dfd2c: and r10d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1805dfd2f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v5247;

    // 0x1805dfde7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0x6a;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0x8f;
    *(uint8_t*)0x7fff001fed8b = 0xeb;
    *(uint8_t*)0x7fff001fed8a = 0xc1;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v5472;

    // 0x1805dfe05: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x6b;
    *(uint8_t*)0x7fff001fed86 = 0xec;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0x90;
    *(uint8_t*)0x7fff001fed83 = 0xe;
    *(uint8_t*)0x7fff001fed82 = 0xf4;
    *(uint8_t*)0x7fff001fed81 = 0x2d;
    *(uint64_t*)0x7fff001fed80 = v5510;

    // 0x1805dfe21: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5547;

    // 0x1805dfe78: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x3b;
    *(uint8_t*)0x7fff001fed96 = 0xac;
    *(uint8_t*)0x7fff001fed95 = 0x1b;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0x72;
    *(uint8_t*)0x7fff001fed92 = 0x84;
    *(uint8_t*)0x7fff001fed91 = 0x31;
    *(uint64_t*)0x7fff001fed90 = v5651;

    // 0x1805dfeb9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xf6;
    *(uint8_t*)0x7fff001fed6d = 0xef;
    *(uint8_t*)0x7fff001fed6c = 0xc6;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x98;
    *(uint8_t*)0x7fff001fed69 = 0x89;
    *(uint64_t*)0x7fff001fed68 = v5733;

    // 0x1805dfecc: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t500;
    *(uint8_t*)0x7fff001fedae = t501;
    *(uint8_t*)0x7fff001fedad = t502;
    *(uint8_t*)0x7fff001fedac = t503;
    *(uint8_t*)0x7fff001fedab = t504;
    *(uint8_t*)0x7fff001fedaa = t505;
    *(uint8_t*)0x7fff001feda9 = t506;
    *(uint64_t*)0x7fff001feda8 = v5564;

    // 0x1805dffca: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5720;

    // 0x1805dfffb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6103;

    // 0x1805e003a: and r10d, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x1805e007f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v6181;

    // 0x1805e0089: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t515;
    *(uint8_t*)0x7fff001fedf6 = t516;
    *(uint8_t*)0x7fff001fedf5 = t517;
    *(uint8_t*)0x7fff001fedf4 = t518;
    *(uint8_t*)0x7fff001fedf3 = t519;
    *(uint8_t*)0x7fff001fedf2 = t520;
    *(uint8_t*)0x7fff001fedf1 = t521;
    *(uint64_t*)0x7fff001fedf0 = v6291;

    // 0x1805e00ca: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v6355;

    // 0x1805e00ef: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t529;
    *(uint8_t*)0x7fff001fede6 = t530;
    *(uint8_t*)0x7fff001fede5 = t531;
    *(uint8_t*)0x7fff001fede4 = t532;
    *(uint8_t*)0x7fff001fede3 = t533;
    *(uint8_t*)0x7fff001fede2 = t534;
    *(uint8_t*)0x7fff001fede1 = t535;
    *(uint64_t*)0x7fff001fede0 = v6429;

    // 0x1805e0123: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t536;
    *(uint8_t*)0x7fff001fee46 = t537;
    *(uint8_t*)0x7fff001fee45 = t538;
    *(uint8_t*)0x7fff001fee44 = t539;
    *(uint8_t*)0x7fff001fee43 = t540;
    *(uint8_t*)0x7fff001fee42 = t541;
    *(uint8_t*)0x7fff001fee41 = t542;
    *(uint64_t*)0x7fff001fee40 = v6299;

    // 0x1805e0127: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t543;
    *(uint8_t*)0x7fff001fee7e = t544;
    *(uint8_t*)0x7fff001fee7d = t545;
    *(uint8_t*)0x7fff001fee7c = t546;
    *(uint8_t*)0x7fff001fee7b = t547;
    *(uint8_t*)0x7fff001fee7a = t548;
    *(uint8_t*)0x7fff001fee79 = t549;
    *(uint64_t*)0x7fff001fee78 = v6461;

    // 0x1805e012f: mov eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t475;

    // 0x1805e0132: or eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t550;

    // 0x1805e0135: mov esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t480;

    // 0x1805e0138: or esi, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1805e013d: or esi, r14d
    *(bytes<0>*)<sym> = t552;

    // 0x1805e0143: and edx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x1805e014f: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v6581;

    // 0x1805e0215: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t561;
    *(uint8_t*)0x7fff001feec6 = t562;
    *(uint8_t*)0x7fff001feec5 = t563;
    *(uint8_t*)0x7fff001feec4 = t564;
    *(uint8_t*)0x7fff001feec3 = t565;
    *(uint8_t*)0x7fff001feec2 = t566;
    *(uint8_t*)0x7fff001feec1 = t567;
    *(uint64_t*)0x7fff001feec0 = v6811;

    // 0x1805e028e: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v6959;

    // 0x1805e02c3: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v7035;

    // 0x1805e0301: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v7098;

    // 0x1803cab1e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1803cab23;

    // 0x1803cab2b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1803cab30;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t589;
    *(uint8_t*)0x7fff001feff6 = t590;
    *(uint8_t*)0x7fff001feff5 = t591;
    *(uint8_t*)0x7fff001feff4 = t592;
    *(uint8_t*)0x7fff001feff3 = t593;
    *(uint8_t*)0x7fff001feff2 = t594;
    *(uint8_t*)0x7fff001feff1 = t595;
    *(uint64_t*)0x7fff001feff0 = v7347;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t596;
    *(uint8_t*)0x7fff001fefee = t597;
    *(uint8_t*)0x7fff001fefed = t598;
    *(uint8_t*)0x7fff001fefec = t599;
    *(uint8_t*)0x7fff001fefeb = t600;
    *(uint8_t*)0x7fff001fefea = t601;
    *(uint8_t*)0x7fff001fefe9 = t602;
    *(uint64_t*)0x7fff001fefe8 = v7305;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t603;
    *(uint8_t*)0x7fff001fefe6 = t604;
    *(uint8_t*)0x7fff001fefe5 = t605;
    *(uint8_t*)0x7fff001fefe4 = t606;
    *(uint8_t*)0x7fff001fefe3 = t607;
    *(uint8_t*)0x7fff001fefe2 = t608;
    *(uint8_t*)0x7fff001fefe1 = t609;
    *(uint64_t*)0x7fff001fefe0 = v7339;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7333;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t610;
```
