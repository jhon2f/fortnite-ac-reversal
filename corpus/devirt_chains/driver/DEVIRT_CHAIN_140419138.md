# Devirtualized pseudocode — chain driver_140419138

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419138` |
| seed | `0x70dcdb1bfa771f2c` |
| insns_emulated | `3469` |
| expected_insns | `823` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b432f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 767 |
| raw mem_writes | 6382 |
| stmts after lifting | 2065 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 575 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0xffffffffffffffc0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b432fb
```

## CSE common sub-expressions

```
    t1 = (v2990 - v2835)
    t2 = (v3012 + v3005)
    t3 = (v3020 - v2857)
    t4 = (v3028 - v2956)
    t5 = (v3044 + v3036)
    t6 = (v3938 ^ v3936)
    t7 = (v3940 * v3936)
    t8 = (v3951 >> 0x3c)
    t9 = (v3960 >> 0x20)
   t10 = (v3962 >> (zext<64>(extract<7:0>(v3953)) & 0x3f))
   t11 = (v3969 ^ v3947)
   t12 = (v3986 * v3936)
   t13 = (v3999 ^ v3997)
   t14 = (v4001 * v3997)
   t15 = (v4012 >> 0x3c)
   t16 = (v4021 >> 0x20)
   t17 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
   t18 = (v4030 ^ v4008)
   t19 = (v4037 * v3997)
   t20 = (v4044 ^ v3993)
   t21 = (v4055 + v4048)
   t22 = (v4067 ^ v4065)
   t23 = (v4069 * v4065)
   t24 = (v4080 >> 0x3c)
   t25 = (v4089 >> 0x20)
   t26 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t27 = (v4098 ^ v4076)
   t28 = (v4105 * v4065)
   t29 = (v4112 ^ v3993)
   t30 = (v4125 ^ v4123)
   t31 = (v4140 * v4123)
   t32 = (v4151 >> 0x3c)
   t33 = (v4160 >> 0x20)
   t34 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t35 = (v4176 ^ v4116)
   t36 = (v4169 ^ v4147)
   t37 = (v4185 * v4123)
   t38 = (v4192 ^ v3993)
   t39 = (v4203 ^ v4196)
   t40 = (v4205 | v4178)
   t41 = concat(0x0, ((v4326 == 1) ? 0x1 : 0x0))
   t42 = (v4332 ^ v4330)
   t43 = (v4334 * v4330)
   t44 = (v4345 >> 0x3c)
   t45 = (v4354 >> 0x20)
   t46 = (v4356 >> (zext<64>(extract<7:0>(v4347)) & 0x3f))
   t47 = (v4363 ^ v4341)
   t48 = (v4370 * v4330)
   t49 = (v4377 ^ v3993)
   t50 = concat(0x0, ((v4396 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4402)
   t52 = (v4425 ^ v4421)
   t53 = (v4427 * v4421)
   t54 = (v4438 >> 0x3c)
   t55 = (v4447 >> 0x20)
   t56 = (v4449 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
   t57 = (v4465 ^ v4463)
   t58 = (v4467 * v4463)
   t59 = (v4478 >> 0x3c)
   t60 = (v4487 >> 0x20)
   t61 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t62 = (v4456 ^ v4434)
   t63 = (v4503 * v4421)
   t64 = (v4496 ^ v4474)
   t65 = (v4514 * v4463)
   t66 = (v4510 ^ v4521)
   t67 = (v4532 ^ v4525)
   t68 = (v4543 ^ v4541)
   t69 = (v4545 * v4541)
   t70 = (v4556 >> 0x3c)
   t71 = (v4565 >> 0x20)
   t72 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t73 = (v4574 ^ v4552)
   t74 = (v4581 * v4541)
   t75 = (v4588 ^ v4521)
   t76 = (v4599 ^ v4592)
   t77 = (v4610 ^ v4608)
   t78 = (v4612 * v4608)
   t79 = (v4623 >> 0x3c)
   t80 = (v4632 >> 0x20)
   t81 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t82 = (v4601 | v4534)
   t83 = (v4641 ^ v4619)
   t84 = (v4655 * v4608)
   t85 = (v4662 ^ v4521)
   t86 = (v4673 ^ v4666)
   t87 = (v4057 * v4403)
   t88 = (v4710 - v4682)
   t89 = (v4675 | v4648)
   t90 = concat(0x0, ((v4736 == 1) ? 0x1 : 0x0))
   t91 = (v4423 ^ v4740)
   t92 = (v4742 * v4740)
   t93 = (v4753 >> 0x3c)
   t94 = (v4762 >> 0x20)
   t95 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t96 = zext<?>(v4778)
   t97 = (v4771 ^ v4749)
   t98 = (v4797 * v4740)
   t99 = (v4804 ^ v4521)
  t100 = (v4720 + v4682)
  t101 = (v4834 - v4826)
  t102 = (v4844 + v4836)
  t103 = (v4846 * v4779)
  t104 = (v4854 + v4826)
  t105 = (v4870 ^ v4866)
  t106 = (v4872 * v4866)
  t107 = (v4883 >> 0x3c)
  t108 = (v4892 >> 0x20)
  t109 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
  t110 = (v4901 ^ v4879)
  t111 = (v4917 ^ v4915)
  t112 = (v4919 * v4915)
  t113 = (v4930 >> 0x3c)
  t114 = (v4939 >> 0x20)
  t115 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t116 = (v4908 * v4866)
  t117 = (v4948 ^ v4926)
  t118 = (v4959 * v4915)
  t119 = (v4955 ^ v4966)
  t120 = (v4979 ^ v4977)
  t121 = (v4981 * v4977)
  t122 = (v4992 >> 0x3c)
  t123 = (v5001 >> 0x20)
  t124 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
  t125 = (v5017 ^ v4970)
  t126 = (v5010 ^ v4988)
  t127 = (v5026 * v4977)
  t128 = (v5033 ^ v4966)
  t129 = (v5044 ^ v5037)
  t130 = (v5046 | v5019)
  t131 = (v5062 ^ v5060)
  t132 = (v5066 * v5060)
  t133 = (v5077 >> 0x3c)
  t134 = (v5086 >> 0x20)
  t135 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
  t136 = (v5095 ^ v5073)
  t137 = (v5102 * v5060)
  t138 = (v5109 ^ v4966)
  t139 = (v5120 ^ v5113)
  t140 = (v5140 - v4858)
  t141 = (v5122 | v5053)
  t142 = concat(0x0, ((v5172 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5178)
  t144 = (v5201 ^ v5199)
  t145 = (v5203 * v5199)
  t146 = (v5214 >> 0x3c)
  t147 = (v5223 >> 0x20)
  t148 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t149 = (v5232 ^ v5210)
  t150 = (v5239 * v5199)
  t151 = (v5246 ^ v4966)
  t152 = (v5250 - v4858)
  t153 = (v5291 - v5163)
  t154 = (v5347 + v5299)
  t155 = (v5502 * v5186)
  t156 = (v5504 + v5163)
  t157 = (v5532 + v4858)
  t158 = (v5542 - v5534)
  t159 = (v5771 - v4858)
  t160 = (v5799 - v5163)
  t161 = (v5807 - v5504)
  t162 = (v5831 + v5823)
  t163 = (v5534 + v5841)
  t164 = (v5859 + v5851)
  t165 = (v5916 - v5909)
  t166 = (v5918 + v5939)
  t167 = (v5949 | v5951)
  t168 = (v5960 | v5953)
  t169 = (v5962 * v5941)
  t170 = -(v6002)
  t171 = (v6002 - v5991)
  t172 = (v6035 - v5926)
  t173 = (v6043 + v5939)
  t174 = (v6159 + v4808)
  t175 = (v6161 * v5951)
  t176 = (v5841 + v6169)
  t177 = (v6196 - v6188)
  t178 = (v6212 + v6204)
  t179 = (v6235 * v5953)
  t180 = (v6247 + v6243)
  t181 = (v6243 - v6259)
  t182 = (v6282 + v6274)
  t183 = (v6284 * v6292)
  t184 = (v6274 - v6294)
  t185 = (v6306 + v6298)
  t186 = -(v3634)
  t187 = -(v3647)
  t188 = -(v3660)
  t189 = -(v3673)
  t190 = (v5941 - v5991)
  t191 = (v5991 + v5909)
  t192 = (v6480 - v6496)
  t193 = (v6488 + v6496)
  t194 = (v6516 + v6508)
  t195 = (v6500 * v6473)
  t196 = (v6518 + v6526)
  t197 = (v6623 * v6364)
  t198 = (v6631 + v6621)
  t199 = (v6715 - v6596)
  t200 = (v6717 + v6061)
  t201 = (v6733 - v6596)
  t202 = (v6745 * v6735)
  t203 = (v6725 - v6747)
  t204 = (v6761 + v6759)
  t205 = (v6747 + v6743)
  t206 = (v6735 - v6747)
  t207 = (v6775 + v6771)
  t208 = (v6777 - v6771)
  t209 = (v6793 * v6473)
  t210 = (v6801 + v6785)
  t211 = (v6169 + v6855)
  t212 = (v6923 * v5953)
  t213 = (v6925 + v3481)
  t214 = (v6929 + v6259)
  t215 = (v6937 + v6294)
  t216 = (v6961 + v6953)
  t217 = (v6963 + v6540)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v2990)
  t303 = extract<55:48>(v2990)
  t304 = extract<47:40>(v2990)
  t305 = extract<39:32>(v2990)
  t306 = extract<31:24>(v2990)
  t307 = extract<23:16>(v2990)
  t308 = extract<15:8>(v2990)
  t309 = extract<63:56>(v3606)
  t310 = extract<55:48>(v3606)
  t311 = extract<47:40>(v3606)
  t312 = extract<39:32>(v3606)
  t313 = extract<31:24>(v3606)
  t314 = extract<23:16>(v3606)
  t315 = extract<15:8>(v3606)
  t316 = extract<63:56>(v3634)
  t317 = extract<55:48>(v3634)
  t318 = extract<47:40>(v3634)
  t319 = extract<39:32>(v3634)
  t320 = extract<31:24>(v3634)
  t321 = extract<23:16>(v3634)
  t322 = extract<15:8>(v3634)
  t323 = extract<63:56>(v3647)
  t324 = extract<55:48>(v3647)
  t325 = extract<47:40>(v3647)
  t326 = extract<39:32>(v3647)
  t327 = extract<31:24>(v3647)
  t328 = extract<23:16>(v3647)
  t329 = extract<15:8>(v3647)
  t330 = extract<63:56>(v3660)
  t331 = extract<55:48>(v3660)
  t332 = extract<47:40>(v3660)
  t333 = extract<39:32>(v3660)
  t334 = extract<31:24>(v3660)
  t335 = extract<23:16>(v3660)
  t336 = extract<15:8>(v3660)
  t337 = extract<63:56>(v3673)
  t338 = extract<55:48>(v3673)
  t339 = extract<47:40>(v3673)
  t340 = extract<39:32>(v3673)
  t341 = extract<31:24>(v3673)
  t342 = extract<23:16>(v3673)
  t343 = extract<15:8>(v3673)
  t344 = extract<63:56>(v3686)
  t345 = extract<55:48>(v3686)
  t346 = extract<47:40>(v3686)
  t347 = extract<39:32>(v3686)
  t348 = extract<31:24>(v3686)
  t349 = extract<23:16>(v3686)
  t350 = extract<15:8>(v3686)
  t351 = extract<63:56>(v3632)
  t352 = extract<55:48>(v3632)
  t353 = extract<47:40>(v3632)
  t354 = extract<39:32>(v3632)
  t355 = extract<31:24>(v3632)
  t356 = extract<23:16>(v3632)
  t357 = extract<15:8>(v3632)
  t358 = (v4381 - v4388)
  t359 = (extract<31:0>(v4400) & extract<31:0>(v4328))
  t360 = extract<63:56>(v4403)
  t361 = extract<55:48>(v4403)
  t362 = extract<47:40>(v4403)
  t363 = extract<39:32>(v4403)
  t364 = extract<31:24>(v4402)
  t365 = extract<23:16>(v4402)
  t366 = extract<15:8>(v4402)
  t367 = (extract<31:0>(v4738) & 0x1)
  t368 = extract<63:56>(v4779)
  t369 = extract<55:48>(v4779)
  t370 = extract<47:40>(v4779)
  t371 = extract<39:32>(v4779)
  t372 = extract<31:24>(v4778)
  t373 = extract<23:16>(v4778)
  t374 = extract<15:8>(v4778)
  t375 = extract<63:56>(v4808)
  t376 = extract<55:48>(v4808)
  t377 = extract<47:40>(v4808)
  t378 = extract<39:32>(v4808)
  t379 = extract<31:24>(v4808)
  t380 = extract<23:16>(v4808)
  t381 = extract<15:8>(v4808)
  t382 = (extract<31:0>(v5176) & 0x1)
  t383 = extract<63:56>(v5179)
  t384 = extract<55:48>(v5179)
  t385 = extract<47:40>(v5179)
  t386 = extract<39:32>(v5179)
  t387 = extract<31:24>(v5178)
  t388 = extract<23:16>(v5178)
  t389 = extract<15:8>(v5178)
  t390 = extract<63:56>(v5504)
  t391 = extract<55:48>(v5504)
  t392 = extract<47:40>(v5504)
  t393 = extract<39:32>(v5504)
  t394 = extract<31:24>(v5504)
  t395 = extract<23:16>(v5504)
  t396 = extract<15:8>(v5504)
  t397 = extract<63:56>(v5886)
  t398 = extract<55:48>(v5886)
  t399 = extract<47:40>(v5886)
  t400 = extract<39:32>(v5886)
  t401 = extract<31:24>(v5886)
  t402 = extract<23:16>(v5886)
  t403 = extract<15:8>(v5886)
  t404 = extract<63:56>(v5962)
  t405 = extract<55:48>(v5962)
  t406 = extract<47:40>(v5962)
  t407 = extract<39:32>(v5962)
  t408 = extract<31:24>(v5962)
  t409 = extract<23:16>(v5962)
  t410 = extract<15:8>(v5962)
  t411 = extract<63:56>(v5953)
  t412 = extract<55:48>(v5953)
  t413 = extract<47:40>(v5953)
  t414 = extract<39:32>(v5953)
  t415 = extract<31:24>(v5953)
  t416 = extract<23:16>(v5953)
  t417 = extract<15:8>(v5953)
  t418 = extract<63:56>(v6016)
  t419 = extract<55:48>(v6016)
  t420 = extract<47:40>(v6016)
  t421 = extract<39:32>(v6016)
  t422 = extract<31:24>(v6016)
  t423 = extract<23:16>(v6016)
  t424 = extract<15:8>(v6016)
  t425 = extract<63:56>(v6214)
  t426 = extract<55:48>(v6214)
  t427 = extract<47:40>(v6214)
  t428 = extract<39:32>(v6214)
  t429 = extract<31:24>(v6214)
  t430 = extract<23:16>(v6214)
  t431 = extract<15:8>(v6214)
  t432 = extract<63:56>(v6259)
  t433 = extract<55:48>(v6259)
  t434 = extract<47:40>(v6259)
  t435 = extract<39:32>(v6259)
  t436 = extract<31:24>(v6259)
  t437 = extract<23:16>(v6259)
  t438 = extract<15:8>(v6259)
  t439 = extract<63:56>(v6540)
  t440 = extract<55:48>(v6540)
  t441 = extract<47:40>(v6540)
  t442 = extract<39:32>(v6540)
  t443 = extract<31:24>(v6540)
  t444 = extract<23:16>(v6540)
  t445 = extract<15:8>(v6540)
  t446 = extract<63:56>(v6530)
  t447 = extract<55:48>(v6530)
  t448 = extract<47:40>(v6530)
  t449 = extract<39:32>(v6530)
  t450 = extract<31:24>(v6530)
  t451 = extract<23:16>(v6530)
  t452 = extract<15:8>(v6530)
  t453 = extract<63:56>(v6583)
  t454 = extract<55:48>(v6583)
  t455 = extract<47:40>(v6583)
  t456 = extract<39:32>(v6583)
  t457 = extract<31:24>(v6583)
  t458 = extract<23:16>(v6583)
  t459 = extract<15:8>(v6583)
  t460 = extract<63:56>(v6600)
  t461 = extract<55:48>(v6600)
  t462 = extract<47:40>(v6600)
  t463 = extract<39:32>(v6600)
  t464 = extract<31:24>(v6600)
  t465 = extract<23:16>(v6600)
  t466 = extract<15:8>(v6600)
  t467 = extract<63:56>(v6635)
  t468 = extract<55:48>(v6635)
  t469 = extract<47:40>(v6635)
  t470 = extract<39:32>(v6635)
  t471 = extract<31:24>(v6635)
  t472 = extract<23:16>(v6635)
  t473 = extract<15:8>(v6635)
  t474 = extract<63:56>(v6654)
  t475 = extract<55:48>(v6654)
  t476 = extract<47:40>(v6654)
  t477 = extract<39:32>(v6654)
  t478 = extract<31:24>(v6654)
  t479 = extract<23:16>(v6654)
  t480 = extract<15:8>(v6654)
  t481 = extract<63:56>(v6675)
  t482 = extract<55:48>(v6675)
  t483 = extract<47:40>(v6675)
  t484 = extract<39:32>(v6675)
  t485 = extract<31:24>(v6675)
  t486 = extract<23:16>(v6675)
  t487 = extract<15:8>(v6675)
  t488 = extract<63:56>(v6696)
  t489 = extract<55:48>(v6696)
  t490 = extract<47:40>(v6696)
  t491 = extract<39:32>(v6696)
  t492 = extract<31:24>(v6696)
  t493 = extract<23:16>(v6696)
  t494 = extract<15:8>(v6696)
  t495 = extract<63:56>(v6805)
  t496 = extract<55:48>(v6805)
  t497 = extract<47:40>(v6805)
  t498 = extract<39:32>(v6805)
  t499 = extract<31:24>(v6805)
  t500 = extract<23:16>(v6805)
  t501 = extract<15:8>(v6805)
  t502 = extract<63:56>(v6871)
  t503 = extract<55:48>(v6871)
  t504 = extract<47:40>(v6871)
  t505 = extract<39:32>(v6871)
  t506 = extract<31:24>(v6871)
  t507 = extract<23:16>(v6871)
  t508 = extract<15:8>(v6871)
  t509 = extract<7:0>(v7039)
  t510 = (0x2 * extract<7:0>(v7039))
  t511 = (0x3 * extract<7:0>(v7039))
  t512 = (0x4 * extract<7:0>(v7039))
  t513 = (0x5 * extract<7:0>(v7039))
  t514 = (0x6 * extract<7:0>(v7039))
  t515 = (0x7 * extract<7:0>(v7039))
  t516 = (0x8 * extract<7:0>(v7039))
  t517 = (0x9 * extract<7:0>(v7039))
  t518 = (0xa * extract<7:0>(v7039))
  t519 = (0xb * extract<7:0>(v7039))
  t520 = (0xc * extract<7:0>(v7039))
  t521 = (0xd * extract<7:0>(v7039))
  t522 = (0xe * extract<7:0>(v7039))
  t523 = (0xf * extract<7:0>(v7039))
  t524 = (0x10 * extract<7:0>(v7039))
  t525 = (0x11 * extract<7:0>(v7039))
  t526 = (0x12 * extract<7:0>(v7039))
  t527 = (0x13 * extract<7:0>(v7039))
  t528 = (0x14 * extract<7:0>(v7039))
  t529 = (0x15 * extract<7:0>(v7039))
  t530 = (0x16 * extract<7:0>(v7039))
  t531 = (0x17 * extract<7:0>(v7039))
  t532 = (0x18 * extract<7:0>(v7039))
  t533 = (0x19 * extract<7:0>(v7039))
  t534 = (0x1a * extract<7:0>(v7039))
  t535 = (0x1b * extract<7:0>(v7039))
  t536 = (0x1c * extract<7:0>(v7039))
  t537 = (0x1d * extract<7:0>(v7039))
  t538 = (0x1e * extract<7:0>(v7039))
  t539 = (0x1f * extract<7:0>(v7039))
  t540 = (0x20 * extract<7:0>(v7039))
  t541 = (0x21 * extract<7:0>(v7039))
  t542 = (0x22 * extract<7:0>(v7039))
  t543 = (0x23 * extract<7:0>(v7039))
  t544 = (0x24 * extract<7:0>(v7039))
  t545 = (0x25 * extract<7:0>(v7039))
  t546 = (0x26 * extract<7:0>(v7039))
  t547 = (0x27 * extract<7:0>(v7039))
  t548 = (0x28 * extract<7:0>(v7039))
  t549 = (0x29 * extract<7:0>(v7039))
  t550 = (0x2a * extract<7:0>(v7039))
  t551 = (0x2b * extract<7:0>(v7039))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14107be28: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c1cc0c: mov rbp, rsp
    rbp = v2770;

    // 0x140c1cc16: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140c1cc1e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140c1cc64: imul rax, rcx
    rax = v2849;

    // 0x140c1ccb4: imul rsi, rcx
    rsi = v2948;

    // 0x140c1ccce: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140c1ccea: sub r9, rdx
    r9 = t1;

    // 0x140c1cced: add r9, rdi
    r9 = t2;

    // 0x140c1ccf0: sub r9, rax
    r9 = t3;

    // 0x140c1ccf3: sub r9, rsi
    r9 = t4;

    // 0x140c1cd00: add rdi, r9
    rdi = t5;

    // 0x140c1cd06: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140c1cd15: add rax, rdi
    rax = v3068;

    // 0x140c1cd1d: mov rcx, r9
    rcx = v3062;

    // 0x140c1cd20: mov r14, r9
    r14 = v3062;

    // 0x140c1cd26: mov r15, r9
    r15 = v3062;

    // 0x140c1cd3e: mov rdx, rsi
    rdx = v3124;

    // 0x140c1cd4c: mov r11, rbx
    r11 = v3137;

    // 0x140c1cd5a: add r11, r9
    r11 = v3150;

    // 0x140c1cd5d: mov r10, r11
    r10 = v3154;

    // 0x140c1cd60: add r11, rdx
    r11 = v3130;

    // 0x140c1cd81: add rdx, r11
    rdx = v3200;

    // 0x140c1cd84: mov rdi, rdx
    rdi = v3202;

    // 0x140c1cd87: sub rdx, r12
    rdx = v3202;

    // 0x140c1cdd4: mov r15, r11
    r15 = v3164;

    // 0x140c1cde7: mov rcx, rbx
    rcx = v3303;

    // 0x140c1ce38: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x140c1ce3f: mov rdx, qword ptr [r11 + 0xc0]
    rdx = v2390;

    // 0x140c1ce50: mov rdx, rcx
    rdx = v3461;

    // 0x140c1ce63: imul rdi, qword ptr [rbp - 0x20]
    rdi = v3514;

    // 0x140c1ce72: mov r10, r13
    r10 = v2794;

    // 0x140c1cea0: add rdx, r9
    rdx = v3573;

    // 0x140c1cea3: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x140c1ceaa: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x140c1cebd: mov r12, qword ptr [r11 + 0x50]
    r12 = v2054;

    // 0x140c1cec1: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x140c1cecf: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x140c1cedd: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x140c1ceeb: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x140c1cef9: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x140c1cf9f: mov r13, rcx
    r13 = v3855;

    // 0x140c1cff6: mov r10, r12
    r10 = v3632;

    // 0x140c1cff9: xor r10, r9
    r10 = t6;

    // 0x140c1cffc: imul r10, r9
    r10 = t7;

    // 0x140c1d000: mov rcx, r10
    rcx = v3947;

    // 0x140c1d003: shr rcx, 0x3c
    rcx = t8;

    // 0x140c1d007: mov rdi, r10
    rdi = v3947;

    // 0x140c1d00a: shr rdi, 0x20
    rdi = t9;

    // 0x140c1d00e: shr rdi, cl
    rdi = t10;

    // 0x140c1d01e: xor rdi, r10
    rdi = t11;

    // 0x140c1d021: imul rdi, r9
    rdi = t12;

    // 0x140c1d02f: mov r9, r12
    r9 = v3632;

    // 0x140c1d032: xor r9, rsi
    r9 = t13;

    // 0x140c1d035: imul r9, rsi
    r9 = t14;

    // 0x140c1d039: mov rcx, r9
    rcx = v4008;

    // 0x140c1d03c: shr rcx, 0x3c
    rcx = t15;

    // 0x140c1d040: mov r10, r9
    r10 = v4008;

    // 0x140c1d043: shr r10, 0x20
    r10 = t16;

    // 0x140c1d047: shr r10, cl
    r10 = t17;

    // 0x140c1d04a: xor r10, r9
    r10 = t18;

    // 0x140c1d04d: imul r10, rsi
    r10 = t19;

    // 0x140c1d051: xor r10, rdi
    r10 = t20;

    // 0x140c1d05e: add rsi, r10
    rsi = t21;

    // 0x140c1d06b: mov r11, r12
    r11 = v3632;

    // 0x140c1d06e: xor r11, r10
    r11 = t22;

    // 0x140c1d071: imul r11, r10
    r11 = t23;

    // 0x140c1d075: mov rcx, r11
    rcx = v4076;

    // 0x140c1d078: shr rcx, 0x3c
    rcx = t24;

    // 0x140c1d07c: mov r9, r11
    r9 = v4076;

    // 0x140c1d07f: shr r9, 0x20
    r9 = t25;

    // 0x140c1d083: shr r9, cl
    r9 = t26;

    // 0x140c1d086: xor r9, r11
    r9 = t27;

    // 0x140c1d089: imul r9, r10
    r9 = t28;

    // 0x140c1d08d: xor r9, rdi
    r9 = t29;

    // 0x140c1d09a: mov r11, r12
    r11 = v3632;

    // 0x140c1d09d: mov r8, r12
    r8 = v3632;

    // 0x140c1d0a4: xor r11, r10
    r11 = t30;

    // 0x140c1d0a7: imul r11, r10
    r11 = t31;

    // 0x140c1d0ab: mov rcx, r11
    rcx = v4147;

    // 0x140c1d0ae: shr rcx, 0x3c
    rcx = t32;

    // 0x140c1d0b2: mov rbx, r11
    rbx = v4147;

    // 0x140c1d0b5: shr rbx, 0x20
    rbx = t33;

    // 0x140c1d0b9: shr rbx, cl
    rbx = t34;

    // 0x140c1d0c6: xor rcx, r9
    rcx = t35;

    // 0x140c1d0c9: xor rbx, r11
    rbx = t36;

    // 0x140c1d0cc: imul rbx, r10
    rbx = t37;

    // 0x140c1d0d0: xor rbx, rdi
    rbx = t38;

    // 0x140c1d0dd: xor r9, rbx
    r9 = t39;

    // 0x140c1d0e0: mov r11, qword ptr [rbp - 8]
    r11 = v2977;

    // 0x140c1d0e8: mov r12, r15
    r12 = v4214;

    // 0x140c1d0eb: mov r10, qword ptr [rbp - 0x18]
    r10 = v3779;

    // 0x140c1d0f7: mov r10, qword ptr [rbp - 0x10]
    r10 = v3817;

    // 0x140c1d125: or r9, rcx
    r9 = t40;

    // 0x140c1d128: sete bl
    rbx = t41;

    // 0x140c1d135: mov r10, r8
    r10 = v4127;

    // 0x140c1d138: xor r10, r9
    r10 = t42;

    // 0x140c1d13b: imul r10, r9
    r10 = t43;

    // 0x140c1d13f: mov rcx, r10
    rcx = v4341;

    // 0x140c1d142: shr rcx, 0x3c
    rcx = t44;

    // 0x140c1d146: mov r11, r10
    r11 = v4341;

    // 0x140c1d149: shr r11, 0x20
    r11 = t45;

    // 0x140c1d14d: shr r11, cl
    r11 = t46;

    // 0x140c1d150: xor r11, r10
    r11 = t47;

    // 0x140c1d153: imul r11, r9
    r11 = t48;

    // 0x140c1d157: xor r11, rdi
    r11 = t49;

    // 0x140c1d16c: sete al
    rax = t50;

    // 0x140c1d16f: and eax, ebx
    rax = t51;

    // 0x140c1d182: mov r13, qword ptr [rbp - 0x30]
    r13 = v3606;

    // 0x140c1d186: mov r11, r13
    r11 = v4423;

    // 0x140c1d189: xor r11, r9
    r11 = t52;

    // 0x140c1d18c: imul r11, r9
    r11 = t53;

    // 0x140c1d190: mov rcx, r11
    rcx = v4434;

    // 0x140c1d193: shr rcx, 0x3c
    rcx = t54;

    // 0x140c1d197: mov r10, r11
    r10 = v4434;

    // 0x140c1d19a: shr r10, 0x20
    r10 = t55;

    // 0x140c1d19e: shr r10, cl
    r10 = t56;

    // 0x140c1d1ab: mov r14, r13
    r14 = v4423;

    // 0x140c1d1ae: xor r14, rbx
    r14 = t57;

    // 0x140c1d1b1: imul r14, rbx
    r14 = t58;

    // 0x140c1d1b5: mov rcx, r14
    rcx = v4474;

    // 0x140c1d1b8: shr rcx, 0x3c
    rcx = t59;

    // 0x140c1d1bc: mov rdi, r14
    rdi = v4474;

    // 0x140c1d1bf: shr rdi, 0x20
    rdi = t60;

    // 0x140c1d1c3: shr rdi, cl
    rdi = t61;

    // 0x140c1d1c6: xor r10, r11
    r10 = t62;

    // 0x140c1d1c9: imul r10, r9
    r10 = t63;

    // 0x140c1d1cd: xor rdi, r14
    rdi = t64;

    // 0x140c1d1d0: imul rdi, rbx
    rdi = t65;

    // 0x140c1d1d4: xor r10, rdi
    r10 = t66;

    // 0x140c1d1e1: xor r9, r10
    r9 = t67;

    // 0x140c1d1ee: mov r11, r13
    r11 = v4423;

    // 0x140c1d1f1: xor r11, r10
    r11 = t68;

    // 0x140c1d1f4: imul r11, r10
    r11 = t69;

    // 0x140c1d1f8: mov rcx, r11
    rcx = v4552;

    // 0x140c1d1fb: shr rcx, 0x3c
    rcx = t70;

    // 0x140c1d1ff: mov rbx, r11
    rbx = v4552;

    // 0x140c1d202: shr rbx, 0x20
    rbx = t71;

    // 0x140c1d206: shr rbx, cl
    rbx = t72;

    // 0x140c1d209: xor rbx, r11
    rbx = t73;

    // 0x140c1d20c: imul rbx, r10
    rbx = t74;

    // 0x140c1d210: xor rbx, rdi
    rbx = t75;

    // 0x140c1d21d: xor r10, rbx
    r10 = t76;

    // 0x140c1d22a: mov rbx, r13
    rbx = v4423;

    // 0x140c1d22d: xor rbx, r11
    rbx = t77;

    // 0x140c1d230: imul rbx, r11
    rbx = t78;

    // 0x140c1d234: mov rcx, rbx
    rcx = v4619;

    // 0x140c1d237: shr rcx, 0x3c
    rcx = t79;

    // 0x140c1d23b: mov r14, rbx
    r14 = v4619;

    // 0x140c1d23e: shr r14, 0x20
    r14 = t80;

    // 0x140c1d242: shr r14, cl
    r14 = t81;

    // 0x140c1d245: or r10, r9
    r10 = t82;

    // 0x140c1d248: xor r14, rbx
    r14 = t83;

    // 0x140c1d24b: imul r14, r11
    r14 = t84;

    // 0x140c1d24f: xor r14, rdi
    r14 = t85;

    // 0x140c1d25c: xor rcx, r14
    rcx = t86;

    // 0x140c1d25f: imul rsi, rax
    rsi = t87;

    // 0x140c1d263: mov r15, qword ptr [rbp - 0x38]
    r15 = v3528;

    // 0x140c1d26a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2822;

    // 0x140c1d281: sub r9, rsi
    r9 = t88;

    // 0x140c1d284: imul r9, rax
    r9 = v4712;

    // 0x140c1d28b: or rcx, r10
    rcx = t89;

    // 0x140c1d28e: sete r8b
    r8 = t90;

    // 0x140c1d29c: xor r13, r10
    r13 = t91;

    // 0x140c1d29f: imul r13, r10
    r13 = t92;

    // 0x140c1d2a3: mov rcx, r13
    rcx = v4749;

    // 0x140c1d2a6: shr rcx, 0x3c
    rcx = t93;

    // 0x140c1d2aa: mov rax, r13
    rax = v4749;

    // 0x140c1d2ad: shr rax, 0x20
    rax = t94;

    // 0x140c1d2b1: shr rax, cl
    rax = t95;

    // 0x140c1d2b4: and r8d, edx
    r8 = t96;

    // 0x140c1d2bb: xor rax, r13
    rax = t97;

    // 0x140c1d2be: imul rax, r10
    rax = t98;

    // 0x140c1d2c2: xor rax, rdi
    rax = t99;

    // 0x140c1d2cc: add r9, rsi
    r9 = t100;

    // 0x140c1d2cf: mov rcx, rax
    rcx = v4808;

    // 0x140c1d2d2: sub rcx, r9
    rcx = t101;

    // 0x140c1d2df: add r10, rcx
    r10 = t102;

    // 0x140c1d2e2: imul r10, r8
    r10 = t103;

    // 0x140c1d2e6: add r10, r9
    r10 = t104;

    // 0x140c1d2f3: mov r8, qword ptr [rbp - 0x88]
    r8 = v3634;

    // 0x140c1d2fa: mov rsi, r8
    rsi = v4868;

    // 0x140c1d2fd: xor rsi, r9
    rsi = t105;

    // 0x140c1d300: imul rsi, r9
    rsi = t106;

    // 0x140c1d304: mov rcx, rsi
    rcx = v4879;

    // 0x140c1d307: shr rcx, 0x3c
    rcx = t107;

    // 0x140c1d30b: mov rdi, rsi
    rdi = v4879;

    // 0x140c1d30e: shr rdi, 0x20
    rdi = t108;

    // 0x140c1d312: shr rdi, cl
    rdi = t109;

    // 0x140c1d315: xor rdi, rsi
    rdi = t110;

    // 0x140c1d322: mov r14, r8
    r14 = v4868;

    // 0x140c1d325: xor r14, rbx
    r14 = t111;

    // 0x140c1d328: imul r14, rbx
    r14 = t112;

    // 0x140c1d32c: mov rcx, r14
    rcx = v4926;

    // 0x140c1d32f: shr rcx, 0x3c
    rcx = t113;

    // 0x140c1d333: mov rsi, r14
    rsi = v4926;

    // 0x140c1d336: shr rsi, 0x20
    rsi = t114;

    // 0x140c1d33a: shr rsi, cl
    rsi = t115;

    // 0x140c1d33d: imul rdi, r9
    rdi = t116;

    // 0x140c1d341: xor rsi, r14
    rsi = t117;

    // 0x140c1d344: imul rsi, rbx
    rsi = t118;

    // 0x140c1d348: xor rdi, rsi
    rdi = t119;

    // 0x140c1d355: mov rbx, r8
    rbx = v4868;

    // 0x140c1d358: xor rbx, r9
    rbx = t120;

    // 0x140c1d35b: imul rbx, r9
    rbx = t121;

    // 0x140c1d35f: mov rcx, rbx
    rcx = v4988;

    // 0x140c1d362: shr rcx, 0x3c
    rcx = t122;

    // 0x140c1d366: mov r14, rbx
    r14 = v4988;

    // 0x140c1d369: shr r14, 0x20
    r14 = t123;

    // 0x140c1d36d: shr r14, cl
    r14 = t124;

    // 0x140c1d37a: xor rcx, rdi
    rcx = t125;

    // 0x140c1d37d: xor r14, rbx
    r14 = t126;

    // 0x140c1d380: imul r14, r9
    r14 = t127;

    // 0x140c1d384: xor r14, rsi
    r14 = t128;

    // 0x140c1d391: xor rdi, r14
    rdi = t129;

    // 0x140c1d394: or rdi, rcx
    rdi = t130;

    // 0x140c1d3a1: mov rbx, r8
    rbx = v4868;

    // 0x140c1d3a4: mov rax, r8
    rax = v4868;

    // 0x140c1d3a7: xor rbx, r9
    rbx = t131;

    // 0x140c1d3aa: imul rbx, r9
    rbx = t132;

    // 0x140c1d3ae: mov rcx, rbx
    rcx = v5073;

    // 0x140c1d3b1: shr rcx, 0x3c
    rcx = t133;

    // 0x140c1d3b5: mov r14, rbx
    r14 = v5073;

    // 0x140c1d3b8: shr r14, 0x20
    r14 = t134;

    // 0x140c1d3bc: shr r14, cl
    r14 = t135;

    // 0x140c1d3bf: xor r14, rbx
    r14 = t136;

    // 0x140c1d3c2: imul r14, r9
    r14 = t137;

    // 0x140c1d3c6: xor r14, rsi
    r14 = t138;

    // 0x140c1d3d3: xor rcx, r14
    rcx = t139;

    // 0x140c1d3d6: mov r8, qword ptr [rbp - 0x20]
    r8 = v2908;

    // 0x140c1d3ea: sub r13, r10
    r13 = t140;

    // 0x140c1d3f7: imul r13, rdx
    r13 = v5142;

    // 0x140c1d3fb: or rcx, rdi
    rcx = t141;

    // 0x140c1d403: sete cl
    rcx = t142;

    // 0x140c1d406: and ecx, r8d
    rcx = t143;

    // 0x140c1d409: mov r11, rcx
    r11 = v5179;

    // 0x140c1d41a: mov rbx, rax
    rbx = v5064;

    // 0x140c1d41d: xor rbx, r9
    rbx = t144;

    // 0x140c1d420: imul rbx, r9
    rbx = t145;

    // 0x140c1d424: mov rcx, rbx
    rcx = v5210;

    // 0x140c1d427: shr rcx, 0x3c
    rcx = t146;

    // 0x140c1d42b: mov rdi, rbx
    rdi = v5210;

    // 0x140c1d42e: shr rdi, 0x20
    rdi = t147;

    // 0x140c1d432: shr rdi, cl
    rdi = t148;

    // 0x140c1d435: xor rdi, rbx
    rdi = t149;

    // 0x140c1d438: imul rdi, r9
    rdi = t150;

    // 0x140c1d43c: xor rdi, rsi
    rdi = t151;

    // 0x140c1d44e: mov rax, qword ptr [rbp - 0x18]
    rax = v4222;

    // 0x140c1d45a: mov rax, qword ptr [rbp - 0x10]
    rax = v4239;

    // 0x140c1d462: sub rdi, r10
    rdi = t152;

    // 0x140c1d465: sub rdi, r13
    rdi = t153;

    // 0x140c1d472: mov rsi, r8
    rsi = v5289;

    // 0x140c1d475: xor rsi, rdx
    rsi = v5307;

    // 0x140c1d47c: mov rcx, rsi
    rcx = v5318;

    // 0x140c1d483: mov rax, rsi
    rax = v5318;

    // 0x140c1d497: add rbx, rdi
    rbx = t154;

    // 0x140c1d4ab: mov rsi, r8
    rsi = v5289;

    // 0x140c1d4ae: xor rsi, rdx
    rsi = v5368;

    // 0x140c1d4b5: mov rcx, rsi
    rcx = v5379;

    // 0x140c1d4bc: mov rdi, rsi
    rdi = v5379;

    // 0x140c1d4e7: mov rdi, r8
    rdi = v5289;

    // 0x140c1d4ea: xor rdi, rsi
    rdi = v5435;

    // 0x140c1d4f1: mov rcx, rdi
    rcx = v5446;

    // 0x140c1d4f8: mov r9, rdi
    r9 = v5446;

    // 0x140c1d519: mov rsi, rbx
    rsi = v5349;

    // 0x140c1d51c: imul rsi, r11
    rsi = t155;

    // 0x140c1d524: mov rdi, qword ptr [rbp - 8]
    rdi = v2977;

    // 0x140c1d52d: mov r9, r15
    r9 = v4686;

    // 0x140c1d530: lea r11, [rsi + r13]
    r11 = t156;

    // 0x140c1d534: add r11, r10
    r11 = t157;

    // 0x140c1d541: sub r12, r11
    r12 = t158;

    // 0x140c1d55c: mov rsi, r8
    rsi = v5289;

    // 0x140c1d563: xor rsi, rdx
    rsi = v5567;

    // 0x140c1d56a: mov rcx, rsi
    rcx = v5589;

    // 0x140c1d571: mov r15, rsi
    r15 = v5589;

    // 0x140c1d578: shr r15, cl
    r15 = v5604;

    // 0x140c1d59e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4254;

    // 0x140c1d5ad: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4269;

    // 0x140c1d5b5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4284;

    // 0x140c1d5c1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4299;

    // 0x140c1d5db: xor r8, rsi
    r8 = v5713;

    // 0x140c1d5e2: mov rcx, r8
    rcx = v5722;

    // 0x140c1d5e9: mov rdx, r8
    rdx = v5722;

    // 0x140c1d613: sub rdx, r10
    rdx = t159;

    // 0x140c1d616: sub rdx, r13
    rdx = t160;

    // 0x140c1d619: sub rdx, qword ptr [rbp - 0x40]
    rdx = t161;

    // 0x140c1d61d: sub rdx, r12
    rdx = v5815;

    // 0x140c1d62a: add rax, rdx
    rax = t162;

    // 0x140c1d62d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3593;

    // 0x140c1d631: add r11, r10
    r11 = t163;

    // 0x140c1d634: add r11, r12
    r11 = v5843;

    // 0x140c1d641: add rcx, r11
    rcx = t164;

    // 0x140c1d644: mov rsi, rdi
    rsi = v5753;

    // 0x140c1d64f: add rcx, rax
    rcx = v5861;

    // 0x140c1d660: mov rdi, r9
    rdi = v5530;

    // 0x140c1d666: mov r9, qword ptr [rbp - 0x30]
    r9 = v3606;

    // 0x140c1d66a: sub r9, rax
    r9 = t165;

    // 0x140c1d66d: mov r11, rax
    r11 = v5909;

    // 0x140c1d681: add r9, rcx
    r9 = t166;

    // 0x140c1d684: mov r13, qword ptr [rbp - 0x98]
    r13 = v4692;

    // 0x140c1d68b: mov r8, qword ptr [rbp - 0x68]
    r8 = v4779;

    // 0x140c1d68f: or r13, r8
    r13 = t167;

    // 0x140c1d692: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4403;

    // 0x140c1d699: or rdx, r13
    rdx = t168;

    // 0x140c1d6aa: imul rdx, r9
    rdx = t169;

    // 0x140c1d6ae: or r14, rsi
    r14 = v5869;

    // 0x140c1d6b1: mov rax, qword ptr [rbp - 0x70]
    rax = v3632;

    // 0x140c1d6b5: sub r15, rax
    r15 = t170;

    // 0x140c1d6bc: add r15, rax
    r15 = v6002;

    // 0x140c1d6c3: sub rax, rdx
    rax = t171;

    // 0x140c1d6c6: sub rax, r11
    rax = t172;

    // 0x140c1d6c9: add rax, rcx
    rax = t173;

    // 0x140c1d705: or rbx, qword ptr [rbp - 0x80]
    rbx = v2878;

    // 0x140c1d709: mov rdi, qword ptr [rbp - 8]
    rdi = v5698;

    // 0x140c1d72b: add rdi, qword ptr [rbp - 0xe0]
    rdi = t174;

    // 0x140c1d732: imul rdi, r8
    rdi = t175;

    // 0x140c1d736: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3481;

    // 0x140c1d745: add r10, rdi
    r10 = t176;

    // 0x140c1d74b: sub rsi, r10
    rsi = t177;

    // 0x140c1d758: add rcx, rsi
    rcx = t178;

    // 0x140c1d770: imul r10, r13
    r10 = t179;

    // 0x140c1d77e: add rsi, r10
    rsi = t180;

    // 0x140c1d781: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5150;

    // 0x140c1d788: imul rsi, r11
    rsi = v6249;

    // 0x140c1d790: sub r10, rsi
    r10 = t181;

    // 0x140c1d79d: add r15, r10
    r15 = t182;

    // 0x140c1d7a0: mov r12, qword ptr [rbp - 0x28]
    r12 = v5179;

    // 0x140c1d7a4: imul r15, r12
    r15 = t183;

    // 0x140c1d7a8: sub r10, r15
    r10 = t184;

    // 0x140c1d7b5: add rcx, r10
    rcx = t185;

    // 0x140c1d7b8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3619;

    // 0x140c1d7bf: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5664;

    // 0x140c1d7cd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5289;

    // 0x140c1d7d1: sub rsi, qword ptr [rbp - 0x88]
    rsi = t186;

    // 0x140c1d7e0: or rbx, r12
    rbx = v6292;

    // 0x140c1d7e3: or rbx, r14
    rbx = v6357;

    // 0x140c1d7e6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5683;

    // 0x140c1d7ea: sub rsi, qword ptr [rbp - 0xb0]
    rsi = t187;

    // 0x140c1d7f5: mov r12, qword ptr [rbp - 0x20]
    r12 = v5259;

    // 0x140c1d7f9: sub r12, qword ptr [rbp - 0xb8]
    r12 = t188;

    // 0x140c1d808: mov r12, qword ptr [rbp - 0x18]
    r12 = v5274;

    // 0x140c1d80c: sub r12, qword ptr [rbp - 0xc0]
    r12 = t189;

    // 0x140c1d81b: mov r13, qword ptr [rbp - 0x38]
    r13 = v6140;

    // 0x140c1d823: mov r12, qword ptr [rbp - 8]
    r12 = v6214;

    // 0x140c1d837: or r14, qword ptr [rbp - 0x28]
    r14 = v5179;

    // 0x140c1d83b: sub r9, rdx
    r9 = t190;

    // 0x140c1d83e: add rdx, qword ptr [rbp - 0xd0]
    rdx = t191;

    // 0x140c1d845: imul rax, r11
    rax = v6051;

    // 0x140c1d849: sub r9, rax
    r9 = t192;

    // 0x140c1d84c: add rdx, rax
    rdx = t193;

    // 0x140c1d859: add rax, rdx
    rax = t194;

    // 0x140c1d85c: imul r9, r14
    r9 = t195;

    // 0x140c1d860: add rax, r9
    rax = t196;

    // 0x140c1d863: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2673;

    // 0x140c1d86a: mov r12, qword ptr [rbp - 0x48]
    r12 = v5886;

    // 0x140c1d875: add r8, r10
    r8 = v6316;

    // 0x140c1d87c: mov rax, qword ptr [rbp - 0x40]
    rax = v6016;

    // 0x140c1d884: mov r9, qword ptr [rbp - 0x88]
    r9 = v3634;

    // 0x140c1d88b: mov rax, qword ptr [rbp - 0x10]
    rax = v6342;

    // 0x140c1d88f: add rax, r9
    rax = v6596;

    // 0x140c1d899: mov rax, qword ptr [rbp - 0x108]
    rax = v3062;

    // 0x140c1d8a0: mov r10, qword ptr [rbp - 0x100]
    r10 = v3461;

    // 0x140c1d8aa: imul rax, rbx
    rax = t197;

    // 0x140c1d8ae: add rax, r10
    rax = t198;

    // 0x140c1d8b8: add rsi, qword ptr [rbp - 0xb0]
    rsi = v3647;

    // 0x140c1d8c6: mov rax, qword ptr [rbp - 0x20]
    rax = v6395;

    // 0x140c1d8ca: add rax, qword ptr [rbp - 0xb8]
    rax = v3660;

    // 0x140c1d8d8: mov rax, qword ptr [rbp - 0x18]
    rax = v6420;

    // 0x140c1d8dc: add rax, qword ptr [rbp - 0xc0]
    rax = v3673;

    // 0x140c1d8ea: mov rax, qword ptr [rbp - 0x110]
    rax = v2990;

    // 0x140c1d8f1: sub rax, r9
    rax = t199;

    // 0x140c1d8f4: add rax, qword ptr [rbp - 0x70]
    rax = t200;

    // 0x140c1d8f8: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3686;

    // 0x140c1d8ff: sub r10, r9
    r10 = t201;

    // 0x140c1d902: mov rbx, r9
    rbx = v6596;

    // 0x140c1d905: mov r9, qword ptr [rbp - 0x90]
    r9 = v5962;

    // 0x140c1d90c: imul r9, r10
    r9 = t202;

    // 0x140c1d910: sub rax, r9
    rax = t203;

    // 0x140c1d913: mov rcx, rax
    rcx = v6751;

    // 0x140c1d920: add rax, rcx
    rax = t204;

    // 0x140c1d923: imul rax, r11
    rax = v6763;

    // 0x140c1d927: lea rcx, [r9 + rbx]
    rcx = t205;

    // 0x140c1d92b: sub r10, r9
    r10 = t206;

    // 0x140c1d92e: add rcx, rax
    rcx = t207;

    // 0x140c1d931: sub r10, rax
    r10 = t208;

    // 0x140c1d934: imul r10, r14
    r10 = t209;

    // 0x140c1d938: add r10, rcx
    r10 = t210;

    // 0x140c1d950: add rax, r13
    rax = v6826;

    // 0x140c1d968: add rdi, rax
    rdi = t211;

    // 0x140c1d96b: add rdi, qword ptr [rbp - 8]
    rdi = v6863;

    // 0x140c1d976: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5780;

    // 0x140c1d97f: add rax, rcx
    rax = v6855;

    // 0x140c1d999: imul rax, qword ptr [rbp - 0x98]
    rax = t212;

    // 0x140c1d9a1: add rax, qword ptr [rbp - 0xa8]
    rax = t213;

    // 0x140c1d9a8: add rax, qword ptr [rbp - 0x78]
    rax = t214;

    // 0x140c1d9ac: add rax, r15
    rax = t215;

    // 0x140c1d9af: add rax, qword ptr [rbp - 0x68]
    rax = v6945;

    // 0x140c1d9bd: add rcx, rax
    rcx = t216;

    // 0x140c1d9c0: add rcx, r12
    rcx = t217;

    // 0x140c1d9c3: mov r12, rdx
    r12 = v6538;

    // 0x140c1d9cd: pop rbp
    rbp = v2057;

    // 0x14042d2a9: mov rsp, r12
    rsp = v6979;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6530;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6564;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6583;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6600;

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
    rax = v6635;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6654;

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
    rbx = v6675;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6696;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6805;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042d2b9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x14041914f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14107be39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14107be4a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c1cc0b: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c1cc3f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x580bfceb56ac48c6;

    // 0x140c1cc45: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2822;

    // 0x140c1cc74: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x3d7d828ffaf2a95b;

    // 0x140c1cc7a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2878;

    // 0x140c1cc8a: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x3d7d828ffaf2a95c;

    // 0x140c1cc90: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x140c1ccc4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xde3b30950582ad22;

    // 0x140c1ccca: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2977;

    // 0x140c1ccd6: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t302;
    *(uint8_t*)0x7fff001fed26 = t303;
    *(uint8_t*)0x7fff001fed25 = t304;
    *(uint8_t*)0x7fff001fed24 = t305;
    *(uint8_t*)0x7fff001fed23 = t306;
    *(uint8_t*)0x7fff001fed22 = t307;
    *(uint8_t*)0x7fff001fed21 = t308;
    *(uint64_t*)0x7fff001fed20 = v2990;

    // 0x140c1cd29: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3062;

    // 0x140c1cd63: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140c1cdf1: cmp r9, r10
    *(bytes<0>*)<sym> = v3150;

    // 0x140c1cdf8: cmp rbx, r10
    *(bytes<0>*)<sym> = v3303;

    // 0x140c1ce16: cmp rdi, r15
    *(bytes<0>*)<sym> = v3321;

    // 0x140c1ce1f: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c1ce31: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xb7;
    *(uint8_t*)0x7fff001fed36 = 0x50;
    *(uint8_t*)0x7fff001fed35 = 0x25;
    *(uint8_t*)0x7fff001fed34 = 0xaa;
    *(uint8_t*)0x7fff001fed33 = 0x16;
    *(uint8_t*)0x7fff001fed32 = 0xb4;
    *(uint8_t*)0x7fff001fed31 = 0x1e;
    *(uint64_t*)0x7fff001fed30 = v3461;

    // 0x140c1ce46: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3481;

    // 0x140c1cea6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3593;

    // 0x140c1ceae: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v3606;

    // 0x140c1ceb6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3619;

    // 0x140c1cec8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t316;
    *(uint8_t*)0x7fff001fedae = t317;
    *(uint8_t*)0x7fff001fedad = t318;
    *(uint8_t*)0x7fff001fedac = t319;
    *(uint8_t*)0x7fff001fedab = t320;
    *(uint8_t*)0x7fff001fedaa = t321;
    *(uint8_t*)0x7fff001feda9 = t322;
    *(uint64_t*)0x7fff001feda8 = v3634;

    // 0x140c1ced6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t323;
    *(uint8_t*)0x7fff001fed86 = t324;
    *(uint8_t*)0x7fff001fed85 = t325;
    *(uint8_t*)0x7fff001fed84 = t326;
    *(uint8_t*)0x7fff001fed83 = t327;
    *(uint8_t*)0x7fff001fed82 = t328;
    *(uint8_t*)0x7fff001fed81 = t329;
    *(uint64_t*)0x7fff001fed80 = v3647;

    // 0x140c1cee4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t330;
    *(uint8_t*)0x7fff001fed7e = t331;
    *(uint8_t*)0x7fff001fed7d = t332;
    *(uint8_t*)0x7fff001fed7c = t333;
    *(uint8_t*)0x7fff001fed7b = t334;
    *(uint8_t*)0x7fff001fed7a = t335;
    *(uint8_t*)0x7fff001fed79 = t336;
    *(uint64_t*)0x7fff001fed78 = v3660;

    // 0x140c1cef2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v3673;

    // 0x140c1cf00: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t344;
    *(uint8_t*)0x7fff001fed3e = t345;
    *(uint8_t*)0x7fff001fed3d = t346;
    *(uint8_t*)0x7fff001fed3c = t347;
    *(uint8_t*)0x7fff001fed3b = t348;
    *(uint8_t*)0x7fff001fed3a = t349;
    *(uint8_t*)0x7fff001fed39 = t350;
    *(uint64_t*)0x7fff001fed38 = v3686;

    // 0x140c1cf11: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v3585;

    // 0x140c1cf1f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3528;

    // 0x140c1cf5d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3779;

    // 0x140c1cf7e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3817;

    // 0x140c1d0a0: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v3632;

    // 0x140c1d0f3: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4222;

    // 0x140c1d0ff: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4239;

    // 0x140c1d107: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4254;

    // 0x140c1d10f: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4269;

    // 0x140c1d117: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4284;

    // 0x140c1d11f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4299;

    // 0x140c1d164: cmp r11, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x140c1d16f: and eax, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x140c1d171: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v4403;

    // 0x140c1d270: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4692;

    // 0x140c1d2b4: and r8d, edx
    *(bytes<0>*)<sym> = t367;

    // 0x140c1d2b7: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t368;
    *(uint8_t*)0x7fff001fedce = t369;
    *(uint8_t*)0x7fff001fedcd = t370;
    *(uint8_t*)0x7fff001fedcc = t371;
    *(uint8_t*)0x7fff001fedcb = t372;
    *(uint8_t*)0x7fff001fedca = t373;
    *(uint8_t*)0x7fff001fedc9 = t374;
    *(uint64_t*)0x7fff001fedc8 = v4779;

    // 0x140c1d2c5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t375;
    *(uint8_t*)0x7fff001fed56 = t376;
    *(uint8_t*)0x7fff001fed55 = t377;
    *(uint8_t*)0x7fff001fed54 = t378;
    *(uint8_t*)0x7fff001fed53 = t379;
    *(uint8_t*)0x7fff001fed52 = t380;
    *(uint8_t*)0x7fff001fed51 = t381;
    *(uint64_t*)0x7fff001fed50 = v4808;

    // 0x140c1d3f0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5150;

    // 0x140c1d406: and ecx, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x140c1d40c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v5179;

    // 0x140c1d44a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5259;

    // 0x140c1d456: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5274;

    // 0x140c1d520: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t390;
    *(uint8_t*)0x7fff001fedf6 = t391;
    *(uint8_t*)0x7fff001fedf5 = t392;
    *(uint8_t*)0x7fff001fedf4 = t393;
    *(uint8_t*)0x7fff001fedf3 = t394;
    *(uint8_t*)0x7fff001fedf2 = t395;
    *(uint8_t*)0x7fff001fedf1 = t396;
    *(uint64_t*)0x7fff001fedf0 = v5504;

    // 0x140c1d55f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5289;

    // 0x140c1d594: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x78d59d1cf6fe7554;

    // 0x140c1d5a6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5664;

    // 0x140c1d5bd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5683;

    // 0x140c1d5c9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5698;

    // 0x140c1d60f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0x58;
    *(uint8_t*)0x7fff001fedd5 = 0x6a;
    *(uint8_t*)0x7fff001fedd4 = 0x2e;
    *(uint8_t*)0x7fff001fedd3 = 0xc1;
    *(uint8_t*)0x7fff001fedd2 = 0xc6;
    *(uint8_t*)0x7fff001fedd1 = 0xfb;
    *(uint64_t*)0x7fff001fedd0 = v5780;

    // 0x140c1d647: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5753;

    // 0x140c1d652: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t397;
    *(uint8_t*)0x7fff001fedee = t398;
    *(uint8_t*)0x7fff001feded = t399;
    *(uint8_t*)0x7fff001fedec = t400;
    *(uint8_t*)0x7fff001fedeb = t401;
    *(uint8_t*)0x7fff001fedea = t402;
    *(uint8_t*)0x7fff001fede9 = t403;
    *(uint64_t*)0x7fff001fede8 = v5886;

    // 0x140c1d670: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x54;
    *(uint8_t*)0x7fff001fed66 = 0xe3;
    *(uint8_t*)0x7fff001fed65 = 0xf6;
    *(uint8_t*)0x7fff001fed64 = 0x44;
    *(uint8_t*)0x7fff001fed63 = 0xc5;
    *(uint8_t*)0x7fff001fed62 = 0xc2;
    *(uint8_t*)0x7fff001fed61 = 0x9;
    *(uint64_t*)0x7fff001fed60 = v5909;

    // 0x140c1d69c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t404;
    *(uint8_t*)0x7fff001feda6 = t405;
    *(uint8_t*)0x7fff001feda5 = t406;
    *(uint8_t*)0x7fff001feda4 = t407;
    *(uint8_t*)0x7fff001feda3 = t408;
    *(uint8_t*)0x7fff001feda2 = t409;
    *(uint8_t*)0x7fff001feda1 = t410;
    *(uint64_t*)0x7fff001feda0 = v5962;

    // 0x140c1d6a3: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t411;
    *(uint8_t*)0x7fff001fed9e = t412;
    *(uint8_t*)0x7fff001fed9d = t413;
    *(uint8_t*)0x7fff001fed9c = t414;
    *(uint8_t*)0x7fff001fed9b = t415;
    *(uint8_t*)0x7fff001fed9a = t416;
    *(uint8_t*)0x7fff001fed99 = t417;
    *(uint64_t*)0x7fff001fed98 = v5953;

    // 0x140c1d6bf: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v6016;

    // 0x140c1d6d9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xb6;
    *(uint8_t*)0x7fff001fedc6 = 0x61;
    *(uint8_t*)0x7fff001fedc5 = 0xab;
    *(uint8_t*)0x7fff001fedc4 = 0xbd;
    *(uint8_t*)0x7fff001fedc3 = 0xf0;
    *(uint8_t*)0x7fff001fedc2 = 0x62;
    *(uint8_t*)0x7fff001fedc1 = 0x3a;
    *(uint64_t*)0x7fff001fedc0 = v6061;

    // 0x140c1d6ea: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xa3;
    *(uint8_t*)0x7fff001fee06 = 0x83;
    *(uint8_t*)0x7fff001fee05 = 0x31;
    *(uint8_t*)0x7fff001fee04 = 0x3c;
    *(uint8_t*)0x7fff001fee03 = 0x24;
    *(uint8_t*)0x7fff001fee02 = 0xf9;
    *(uint8_t*)0x7fff001fee01 = 0xc1;
    *(uint64_t*)0x7fff001fee00 = v6081;

    // 0x140c1d71d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0xb5;
    *(uint8_t*)0x7fff001fedfd = 0x68;
    *(uint8_t*)0x7fff001fedfc = 0xda;
    *(uint8_t*)0x7fff001fedfb = 0x14;
    *(uint8_t*)0x7fff001fedfa = 0x79;
    *(uint8_t*)0x7fff001fedf9 = 0xbd;
    *(uint64_t*)0x7fff001fedf8 = v6140;

    // 0x140c1d741: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x68;
    *(uint8_t*)0x7fff001fedb6 = 0x5f;
    *(uint8_t*)0x7fff001fedb5 = 0x8d;
    *(uint8_t*)0x7fff001fedb4 = 0x31;
    *(uint8_t*)0x7fff001fedb3 = 0xcc;
    *(uint8_t*)0x7fff001fedb2 = 0xa5;
    *(uint8_t*)0x7fff001fedb1 = 0x48;
    *(uint64_t*)0x7fff001fedb0 = v6175;

    // 0x140c1d75b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t425;
    *(uint8_t*)0x7fff001fee2e = t426;
    *(uint8_t*)0x7fff001fee2d = t427;
    *(uint8_t*)0x7fff001fee2c = t428;
    *(uint8_t*)0x7fff001fee2b = t429;
    *(uint8_t*)0x7fff001fee2a = t430;
    *(uint8_t*)0x7fff001fee29 = t431;
    *(uint64_t*)0x7fff001fee28 = v6214;

    // 0x140c1d78c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t432;
    *(uint8_t*)0x7fff001fedbe = t433;
    *(uint8_t*)0x7fff001fedbd = t434;
    *(uint8_t*)0x7fff001fedbc = t435;
    *(uint8_t*)0x7fff001fedbb = t436;
    *(uint8_t*)0x7fff001fedba = t437;
    *(uint8_t*)0x7fff001fedb9 = t438;
    *(uint64_t*)0x7fff001fedb8 = v6259;

    // 0x140c1d7dc: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6342;

    // 0x140c1d804: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6395;

    // 0x140c1d817: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6420;

    // 0x140c1d82b: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6443;

    // 0x140c1d833: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6458;

    // 0x140c1d86e: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t439;
    *(uint8_t*)0x7fff001fee46 = t440;
    *(uint8_t*)0x7fff001fee45 = t441;
    *(uint8_t*)0x7fff001fee44 = t442;
    *(uint8_t*)0x7fff001fee43 = t443;
    *(uint8_t*)0x7fff001fee42 = t444;
    *(uint8_t*)0x7fff001fee41 = t445;
    *(uint64_t*)0x7fff001fee40 = v6540;

    // 0x140c1d871: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t446;
    *(uint8_t*)0x7fff001fee4e = t447;
    *(uint8_t*)0x7fff001fee4d = t448;
    *(uint8_t*)0x7fff001fee4c = t449;
    *(uint8_t*)0x7fff001fee4b = t450;
    *(uint8_t*)0x7fff001fee4a = t451;
    *(uint8_t*)0x7fff001fee49 = t452;
    *(uint64_t*)0x7fff001fee48 = v6530;

    // 0x140c1d878: mov qword ptr [rdx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6564;

    // 0x140c1d880: mov qword ptr [rdx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
    *(uint64_t*)0x7fff001fee90 = v6583;

    // 0x140c1d892: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
    *(uint64_t*)0x7fff001feec8 = v6600;

    // 0x140c1d8b1: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
    *(uint64_t*)0x7fff001fef30 = v6635;

    // 0x140c1d8bf: mov qword ptr [rdx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t474;
    *(uint8_t*)0x7fff001fef46 = t475;
    *(uint8_t*)0x7fff001fef45 = t476;
    *(uint8_t*)0x7fff001fef44 = t477;
    *(uint8_t*)0x7fff001fef43 = t478;
    *(uint8_t*)0x7fff001fef42 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
    *(uint64_t*)0x7fff001fef40 = v6654;

    // 0x140c1d8d1: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t481;
    *(uint8_t*)0x7fff001fef96 = t482;
    *(uint8_t*)0x7fff001fef95 = t483;
    *(uint8_t*)0x7fff001fef94 = t484;
    *(uint8_t*)0x7fff001fef93 = t485;
    *(uint8_t*)0x7fff001fef92 = t486;
    *(uint8_t*)0x7fff001fef91 = t487;
    *(uint64_t*)0x7fff001fef90 = v6675;

    // 0x140c1d8e3: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t488;
    *(uint8_t*)0x7fff001fef9e = t489;
    *(uint8_t*)0x7fff001fef9d = t490;
    *(uint8_t*)0x7fff001fef9c = t491;
    *(uint8_t*)0x7fff001fef9b = t492;
    *(uint8_t*)0x7fff001fef9a = t493;
    *(uint8_t*)0x7fff001fef99 = t494;
    *(uint64_t*)0x7fff001fef98 = v6696;

    // 0x140c1d93b: mov qword ptr [rdx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v6805;

    // 0x140c1d953: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x94;
    *(uint8_t*)0x7fff001fefde = 0x4a;
    *(uint8_t*)0x7fff001fefdd = 0x97;
    *(uint8_t*)0x7fff001fefdc = 0x25;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x86;
    *(uint8_t*)0x7fff001fefd9 = 0x42;
    *(uint64_t*)0x7fff001fefd8 = v6834;

    // 0x140c1d96f: mov qword ptr [rdx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t502;
    *(uint8_t*)0x7fff001fefe6 = t503;
    *(uint8_t*)0x7fff001fefe5 = t504;
    *(uint8_t*)0x7fff001fefe4 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v6871;

    // 0x140c1d988: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x48;
    *(uint8_t*)0x7fff001fefe9 = 0xe1;
    *(uint64_t*)0x7fff001fefe8 = v6904;

    // 0x14042d2ac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14042d2b1;

    // 0x14042d2b9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14042d2bd;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t509;
    *(uint8_t*)0xb75025aa16b41ec9 = t509;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t510;
    *(uint8_t*)0xb75025aa16b41ec9 = t510;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t511;
    *(uint8_t*)0xb75025aa16b41ec9 = t511;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t512;
    *(uint8_t*)0xb75025aa16b41ec9 = t512;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t513;
    *(uint8_t*)0xb75025aa16b41ec9 = t513;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t514;
    *(uint8_t*)0xb75025aa16b41ec9 = t514;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t515;
    *(uint8_t*)0xb75025aa16b41ec9 = t515;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t516;
    *(uint8_t*)0xb75025aa16b41ec9 = t516;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t517;
    *(uint8_t*)0xb75025aa16b41ec9 = t517;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t518;
    *(uint8_t*)0xb75025aa16b41ec9 = t518;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t519;
    *(uint8_t*)0xb75025aa16b41ec9 = t519;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t520;
    *(uint8_t*)0xb75025aa16b41ec9 = t520;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t521;
    *(uint8_t*)0xb75025aa16b41ec9 = t521;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t522;
    *(uint8_t*)0xb75025aa16b41ec9 = t522;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t523;
    *(uint8_t*)0xb75025aa16b41ec9 = t523;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t524;
    *(uint8_t*)0xb75025aa16b41ec9 = t524;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t525;
    *(uint8_t*)0xb75025aa16b41ec9 = t525;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t526;
    *(uint8_t*)0xb75025aa16b41ec9 = t526;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t527;
    *(uint8_t*)0xb75025aa16b41ec9 = t527;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t528;
    *(uint8_t*)0xb75025aa16b41ec9 = t528;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t529;
    *(uint8_t*)0xb75025aa16b41ec9 = t529;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t530;
    *(uint8_t*)0xb75025aa16b41ec9 = t530;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t531;
    *(uint8_t*)0xb75025aa16b41ec9 = t531;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t532;
    *(uint8_t*)0xb75025aa16b41ec9 = t532;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t533;
    *(uint8_t*)0xb75025aa16b41ec9 = t533;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t534;
    *(uint8_t*)0xb75025aa16b41ec9 = t534;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t535;
    *(uint8_t*)0xb75025aa16b41ec9 = t535;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t536;
    *(uint8_t*)0xb75025aa16b41ec9 = t536;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t537;
    *(uint8_t*)0xb75025aa16b41ec9 = t537;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t538;
    *(uint8_t*)0xb75025aa16b41ec9 = t538;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t539;
    *(uint8_t*)0xb75025aa16b41ec9 = t539;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t540;
    *(uint8_t*)0xb75025aa16b41ec9 = t540;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t541;
    *(uint8_t*)0xb75025aa16b41ec9 = t541;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t542;
    *(uint8_t*)0xb75025aa16b41ec9 = t542;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t543;
    *(uint8_t*)0xb75025aa16b41ec9 = t543;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t544;
    *(uint8_t*)0xb75025aa16b41ec9 = t544;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t545;
    *(uint8_t*)0xb75025aa16b41ec9 = t545;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t546;
    *(uint8_t*)0xb75025aa16b41ec9 = t546;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t547;
    *(uint8_t*)0xb75025aa16b41ec9 = t547;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t548;
    *(uint8_t*)0xb75025aa16b41ec9 = t548;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t549;
    *(uint8_t*)0xb75025aa16b41ec9 = t549;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t550;
    *(uint8_t*)0xb75025aa16b41ec9 = t550;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t551;
    *(uint8_t*)0xb75025aa16b41ec9 = t551;
```
