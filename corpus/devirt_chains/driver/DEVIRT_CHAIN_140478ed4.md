# Devirtualized pseudocode — chain driver_140478ed4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140478ed4` |
| seed | `0xc7c9e34169ea3eba` |
| insns_emulated | `3687` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcdd337c23154ca8c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 964 |
| raw mem_writes | 6342 |
| stmts after lifting | 2174 |
| constant-only writes before fold | 1068 |
| constant-only writes after fold  | 1068 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 523 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0xcdd337c23154b62c
   rcx = 0x10
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcdd337c23154ca8e
```

## CSE common sub-expressions

```
    t1 = (v3914 ^ v3912)
    t2 = (v3918 * v3912)
    t3 = (v3929 >> 0x3c)
    t4 = (v3938 >> 0x20)
    t5 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
    t6 = (v3947 ^ v3925)
    t7 = (v3972 * v3912)
    t8 = (v3985 ^ v3983)
    t9 = (v3987 * v3983)
   t10 = (v3998 >> 0x3c)
   t11 = (v4007 >> 0x20)
   t12 = (v4009 >> (zext<64>(extract<7:0>(v4000)) & 0x3f))
   t13 = (v4016 ^ v3994)
   t14 = (v4023 * v3983)
   t15 = (v4030 ^ v3979)
   t16 = (v4043 ^ v4041)
   t17 = (v4045 * v4041)
   t18 = (v4056 >> 0x3c)
   t19 = (v4065 >> 0x20)
   t20 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t21 = (v4081 ^ v4034)
   t22 = (v4074 ^ v4052)
   t23 = (v4103 * v4041)
   t24 = (v4110 ^ v3979)
   t25 = (v4123 ^ v4121)
   t26 = (v4138 * v4121)
   t27 = (v4149 >> 0x3c)
   t28 = (v4158 >> 0x20)
   t29 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t30 = (v4174 ^ v4114)
   t31 = (v4167 ^ v4145)
   t32 = (v4196 * v4121)
   t33 = (v4203 ^ v3979)
   t34 = (v4214 ^ v4207)
   t35 = (v4298 | v4090)
   t36 = (v4300 | v4223)
   t37 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t38 = (v4327 ^ v4325)
   t39 = (v4329 * v4325)
   t40 = (v4340 >> 0x3c)
   t41 = (v4349 >> 0x20)
   t42 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t43 = zext<?>(v4365)
   t44 = (v4358 ^ v4336)
   t45 = (v4384 * v4325)
   t46 = (v4391 ^ v3979)
   t47 = (v4421 - v4413)
   t48 = (v4431 + v4423)
   t49 = (v4433 * v4366)
   t50 = (v4449 ^ v4447)
   t51 = (v4451 * v4447)
   t52 = (v4462 >> 0x3c)
   t53 = (v4471 >> 0x20)
   t54 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t55 = (v4441 + v4413)
   t56 = (v4480 ^ v4458)
   t57 = (v4495 * v4447)
   t58 = (v4508 ^ v4506)
   t59 = (v4510 * v4506)
   t60 = (v4521 >> 0x3c)
   t61 = (v4530 >> 0x20)
   t62 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t63 = (v4539 ^ v4517)
   t64 = (v4546 * v4506)
   t65 = (v4502 ^ v4553)
   t66 = (v4564 ^ v4557)
   t67 = (v4575 ^ v4573)
   t68 = (v4577 * v4573)
   t69 = (v4588 >> 0x3c)
   t70 = (v4597 >> 0x20)
   t71 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t72 = (v4606 ^ v4584)
   t73 = (v4613 * v4573)
   t74 = (v4620 ^ v4553)
   t75 = (v4633 ^ v4631)
   t76 = (v4635 * v4631)
   t77 = (v4646 >> 0x3c)
   t78 = (v4655 >> 0x20)
   t79 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t80 = (v4671 ^ v4624)
   t81 = (v4673 | v4566)
   t82 = (v4664 ^ v4642)
   t83 = (v4687 * v4631)
   t84 = (v4694 ^ v4553)
   t85 = (v4705 ^ v4698)
   t86 = (v4727 - v4487)
   t87 = (v4707 | v4680)
   t88 = concat(0x0, ((v4766 == 1) ? 0x1 : 0x0))
   t89 = (v4772 ^ v4770)
   t90 = (v4774 * v4770)
   t91 = (v4785 >> 0x3c)
   t92 = (v4794 >> 0x20)
   t93 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t94 = zext<?>(v4810)
   t95 = (v4803 ^ v4781)
   t96 = (v4818 * v4770)
   t97 = (v4825 ^ v4553)
   t98 = (v4829 - v4487)
   t99 = (v4836 - v4750)
  t100 = (v4854 ^ v4852)
  t101 = (v4856 * v4852)
  t102 = (v4867 >> 0x3c)
  t103 = (v4876 >> 0x20)
  t104 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
  t105 = (v4892 + v4844)
  t106 = (v4885 ^ v4863)
  t107 = (v4902 * v4852)
  t108 = (v4915 ^ v4913)
  t109 = (v4917 * v4913)
  t110 = (v4928 >> 0x3c)
  t111 = (v4937 >> 0x20)
  t112 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
  t113 = (v4946 ^ v4924)
  t114 = (v4953 * v4913)
  t115 = (v4909 ^ v4960)
  t116 = (v4971 ^ v4964)
  t117 = (v4982 ^ v4980)
  t118 = (v4984 * v4980)
  t119 = (v4995 >> 0x3c)
  t120 = (v5004 >> 0x20)
  t121 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
  t122 = (v5013 ^ v4991)
  t123 = (v5020 * v4980)
  t124 = (v5027 ^ v4960)
  t125 = (v5040 ^ v5038)
  t126 = (v5042 * v5038)
  t127 = (v5053 >> 0x3c)
  t128 = (v5062 >> 0x20)
  t129 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
  t130 = (v5078 ^ v5031)
  t131 = (v5080 | v4973)
  t132 = (v5071 ^ v5049)
  t133 = (v5094 * v5038)
  t134 = (v5101 ^ v4960)
  t135 = (v5112 ^ v5105)
  t136 = (v4894 * v4811)
  t137 = (v4750 + v5121)
  t138 = (v5147 + v4487)
  t139 = (v5157 - v5149)
  t140 = (v5114 | v5087)
  t141 = concat(0x0, ((v5189 == 1) ? 0x1 : 0x0))
  t142 = (v5206 ^ v5204)
  t143 = (v5208 * v5204)
  t144 = (v5219 >> 0x3c)
  t145 = (v5228 >> 0x20)
  t146 = (v5230 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
  t147 = (v5237 ^ v5215)
  t148 = (v5244 * v5204)
  t149 = (v5251 ^ v4960)
  t150 = (v5255 - v4487)
  t151 = (v5262 - v4750)
  t152 = (v5270 - v5121)
  t153 = (v5294 + v5286)
  t154 = (v5149 + v5306)
  t155 = (v5335 + v5327)
  t156 = (v5381 - v5387)
  t157 = (v5389 + v5397)
  t158 = (v5463 | v4266)
  t159 = (v5455 * v5465)
  t160 = (v5515 - v5483)
  t161 = (v5531 + v5523)
  t162 = (v5541 - v5385)
  t163 = (v5543 - v5435)
  t164 = (v5562 - v5483)
  t165 = (v4811 | v4737)
  t166 = (v5533 * v5586)
  t167 = (v5570 - v5593)
  t168 = (v5399 - v5578)
  t169 = (v5618 - v5593)
  t170 = (v5616 + v5636)
  t171 = (v5655 + v5593)
  t172 = (v5608 + v5671)
  t173 = (v5752 & v5737)
  t174 = (v5754 + v5754)
  t175 = (v4445 + v5737)
  t176 = (v5769 - v5761)
  t177 = (v5781 - v5783)
  t178 = (v5771 & v5799)
  t179 = (v5808 >> 0x22)
  t180 = (v5739 >> 0x21)
  t181 = zext<?>(v5824)
  t182 = (v5773 & v5799)
  t183 = concat(0x0, (((~(v5848) & ~(v5852)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5856)
  t185 = zext<?>(v5872)
  t186 = zext<?>(v5881)
  t187 = zext<?>(v5890)
  t188 = (v5891 << 0x22)
  t189 = (v5899 | v5832)
  t190 = (v5924 - v5783)
  t191 = (v5945 * v5465)
  t192 = (v5961 + v5969)
  t193 = (v5953 - v5969)
  t194 = (v5981 * v6009)
  t195 = (v6027 + v5973)
  t196 = (v6084 & v6080)
  t197 = (v6082 >> 0x1b)
  t198 = (v6104 & v6080)
  t199 = (v6303 ^ v6290)
  t200 = (v6323 - v6305)
  t201 = concat(extract<63:8>(v6290), 0x1)
  t202 = concat(extract<63:8>(v6290), 0x69)
  t203 = (v6358 + v6305)
  t204 = (v6402 >> 0x36)
  t205 = (v6655 - v6648)
  t206 = (v6702 * v5465)
  t207 = (v6720 + v6728)
  t208 = (v6712 - v6728)
  t209 = (v6740 * v6009)
  t210 = (v6748 + v6732)
  t211 = (v7192 * v7210)
  t212 = (v7194 - v7212)
  t213 = (v7216 * v5586)
  t214 = (v7202 - v7212)
  t215 = (v7228 - v7224)
  t216 = (v7212 + v7176)
  t217 = (v7248 + v7224)
  t218 = (v7264 + v7256)
  t219 = (v7284 - v7282)
  t220 = (v7294 + v7286)
  t221 = (v7304 | v4083)
  t222 = (v7306 | v4176)
  t223 = concat(extract<63:8>(v7274), ((v7329 == 0) ? 0x1 : 0x0))
  t224 = concat(extract<63:8>(v7274), (((v7329 == 0) ? 0x1 : 0x0) & 0x68))
  t225 = zext<?>(v7455)
  t226 = (v7456 | v7458)
  t227 = (v7296 * v7460)
  t228 = (v7432 + v7467)
  t229 = (v7492 - v7494)
  t230 = (v7496 * v7460)
  t231 = (v7504 + v7494)
  t232 = (v7529 - v7527)
  t233 = (v7539 - v7527)
  t234 = (v7531 + v7549)
  t235 = (v7561 - v6648)
  t236 = (v7595 + v7603)
  t237 = (v7605 * v7210)
  t238 = (v7617 - v7613)
  t239 = (v7625 * v7458)
  t240 = (v7637 + v7613)
  t241 = (v7645 + v7633)
  t242 = (v7692 - v7672)
  t243 = (v7702 * v5586)
  t244 = (v7714 - v7672)
  t245 = (v7724 + v7710)
  t246 = (v7726 - v7710)
  t247 = (v7742 - v7710)
  t248 = (v7823 + v4395)
  t249 = (v7874 * v4366)
  t250 = (v7864 - v7882)
  t251 = (v7894 + v7886)
  t252 = (v7886 - v7904)
  t253 = (v7916 + v7908)
  t254 = (v7918 * v4811)
  t255 = (v7908 - v7926)
  t256 = (v7938 + v7930)
  t257 = (v7960 + v7952)
  t258 = (v7982 + v7882)
  t259 = (v7990 + v7904)
  t260 = (v7998 + v7926)
  t261 = (v8030 + v8022)
  t262 = (v8032 + v5351)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v2403)
  t327 = extract<55:48>(v2403)
  t328 = extract<47:40>(v2403)
  t329 = extract<39:32>(v2403)
  t330 = extract<31:24>(v2403)
  t331 = extract<23:16>(v2403)
  t332 = extract<15:8>(v2403)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v4083)
  t348 = extract<55:48>(v4083)
  t349 = extract<47:40>(v4083)
  t350 = extract<39:32>(v4083)
  t351 = extract<31:24>(v4083)
  t352 = extract<23:16>(v4083)
  t353 = extract<15:8>(v4083)
  t354 = extract<63:56>(v3916)
  t355 = extract<55:48>(v3916)
  t356 = extract<47:40>(v3916)
  t357 = extract<39:32>(v3916)
  t358 = extract<31:24>(v3916)
  t359 = extract<23:16>(v3916)
  t360 = extract<15:8>(v3916)
  t361 = extract<63:56>(v4176)
  t362 = extract<55:48>(v4176)
  t363 = extract<47:40>(v4176)
  t364 = extract<39:32>(v4176)
  t365 = extract<31:24>(v4176)
  t366 = extract<23:16>(v4176)
  t367 = extract<15:8>(v4176)
  t368 = extract<63:56>(v4216)
  t369 = extract<55:48>(v4216)
  t370 = extract<47:40>(v4216)
  t371 = extract<39:32>(v4216)
  t372 = extract<31:24>(v4216)
  t373 = extract<23:16>(v4216)
  t374 = extract<15:8>(v4216)
  t375 = (extract<31:0>(v4323) & 0x1)
  t376 = extract<63:56>(v4366)
  t377 = extract<55:48>(v4366)
  t378 = extract<47:40>(v4366)
  t379 = extract<39:32>(v4366)
  t380 = extract<31:24>(v4365)
  t381 = extract<23:16>(v4365)
  t382 = extract<15:8>(v4365)
  t383 = extract<63:56>(v4395)
  t384 = extract<55:48>(v4395)
  t385 = extract<47:40>(v4395)
  t386 = extract<39:32>(v4395)
  t387 = extract<31:24>(v4395)
  t388 = extract<23:16>(v4395)
  t389 = extract<15:8>(v4395)
  t390 = (extract<31:0>(v4768) & 0x1)
  t391 = extract<63:56>(v4811)
  t392 = extract<55:48>(v4811)
  t393 = extract<47:40>(v4811)
  t394 = extract<39:32>(v4811)
  t395 = extract<31:24>(v4810)
  t396 = extract<23:16>(v4810)
  t397 = extract<15:8>(v4810)
  t398 = extract<63:56>(v5351)
  t399 = extract<55:48>(v5351)
  t400 = extract<47:40>(v5351)
  t401 = extract<39:32>(v5351)
  t402 = extract<31:24>(v5351)
  t403 = extract<23:16>(v5351)
  t404 = extract<15:8>(v5351)
  t405 = extract<63:56>(v5465)
  t406 = extract<55:48>(v5465)
  t407 = extract<47:40>(v5465)
  t408 = extract<39:32>(v5465)
  t409 = extract<31:24>(v5465)
  t410 = extract<23:16>(v5465)
  t411 = extract<15:8>(v5465)
  t412 = extract<63:56>(v5543)
  t413 = extract<55:48>(v5543)
  t414 = extract<47:40>(v5543)
  t415 = extract<39:32>(v5543)
  t416 = extract<31:24>(v5543)
  t417 = extract<23:16>(v5543)
  t418 = extract<15:8>(v5543)
  t419 = extract<63:56>(v5586)
  t420 = extract<55:48>(v5586)
  t421 = extract<47:40>(v5586)
  t422 = extract<39:32>(v5586)
  t423 = extract<31:24>(v5586)
  t424 = extract<23:16>(v5586)
  t425 = extract<15:8>(v5586)
  t426 = extract<63:56>(v5718)
  t427 = extract<55:48>(v5718)
  t428 = extract<47:40>(v5718)
  t429 = extract<39:32>(v5718)
  t430 = extract<31:24>(v5718)
  t431 = extract<23:16>(v5718)
  t432 = extract<15:8>(v5718)
  t433 = extract<63:56>(v4445)
  t434 = extract<55:48>(v4445)
  t435 = extract<47:40>(v4445)
  t436 = extract<39:32>(v4445)
  t437 = extract<31:24>(v4445)
  t438 = extract<23:16>(v4445)
  t439 = extract<15:8>(v4445)
  t440 = (extract<31:0>(v5817) & 0x661bbca)
  t441 = (v5832 - v5801)
  t442 = (extract<31:0>(v5854) | v5824)
  t443 = (v5801 - v5737)
  t444 = (extract<31:0>(v5810) + zext<?>(v5866))
  t445 = (v5872 - v5856)
  t446 = (v5881 + 0x2330dde5)
  t447 = extract<63:56>(v5906)
  t448 = extract<55:48>(v5906)
  t449 = extract<47:40>(v5906)
  t450 = extract<39:32>(v5906)
  t451 = extract<31:24>(v5906)
  t452 = extract<23:16>(v5906)
  t453 = extract<15:8>(v5906)
  t454 = extract<63:56>(v5783)
  t455 = extract<55:48>(v5783)
  t456 = extract<47:40>(v5783)
  t457 = extract<39:32>(v5783)
  t458 = extract<31:24>(v5783)
  t459 = extract<23:16>(v5783)
  t460 = extract<15:8>(v5783)
  t461 = extract<63:56>(v6009)
  t462 = extract<55:48>(v6009)
  t463 = extract<47:40>(v6009)
  t464 = extract<39:32>(v6009)
  t465 = extract<31:24>(v6009)
  t466 = extract<23:16>(v6009)
  t467 = extract<15:8>(v6009)
  t468 = extract<63:56>(v6031)
  t469 = extract<55:48>(v6031)
  t470 = extract<47:40>(v6031)
  t471 = extract<39:32>(v6031)
  t472 = extract<31:24>(v6031)
  t473 = extract<23:16>(v6031)
  t474 = extract<15:8>(v6031)
  t475 = extract<63:56>(v6290)
  t476 = extract<55:48>(v6290)
  t477 = extract<47:40>(v6290)
  t478 = extract<39:32>(v6290)
  t479 = extract<31:24>(v6290)
  t480 = extract<23:16>(v6290)
  t481 = extract<15:8>(v6290)
  t482 = extract<63:56>(v6305)
  t483 = extract<55:48>(v6305)
  t484 = extract<47:40>(v6305)
  t485 = extract<39:32>(v6305)
  t486 = extract<31:24>(v6305)
  t487 = extract<23:16>(v6305)
  t488 = extract<15:8>(v6305)
  t489 = extract<63:56>(v6362)
  t490 = extract<55:48>(v6362)
  t491 = extract<47:40>(v6362)
  t492 = extract<39:32>(v6362)
  t493 = extract<31:24>(v6362)
  t494 = extract<23:16>(v6362)
  t495 = extract<15:8>(v6362)
  t496 = extract<63:56>(v6518)
  t497 = extract<55:48>(v6518)
  t498 = extract<47:40>(v6518)
  t499 = extract<39:32>(v6518)
  t500 = extract<31:24>(v6518)
  t501 = extract<23:16>(v6518)
  t502 = extract<15:8>(v6518)
  t503 = extract<63:56>(v6535)
  t504 = extract<55:48>(v6535)
  t505 = extract<47:40>(v6535)
  t506 = extract<39:32>(v6535)
  t507 = extract<31:24>(v6535)
  t508 = extract<23:16>(v6535)
  t509 = extract<15:8>(v6535)
  t510 = extract<63:56>(v6752)
  t511 = extract<55:48>(v6752)
  t512 = extract<47:40>(v6752)
  t513 = extract<39:32>(v6752)
  t514 = extract<31:24>(v6752)
  t515 = extract<23:16>(v6752)
  t516 = extract<15:8>(v6752)
  t517 = extract<63:56>(v7333)
  t518 = extract<55:48>(v7333)
  t519 = extract<47:40>(v7333)
  t520 = extract<39:32>(v7333)
  t521 = extract<31:24>(v7333)
  t522 = extract<23:16>(v7333)
  t523 = extract<15:8>(v7333)
  t524 = extract<63:56>(v7346)
  t525 = extract<55:48>(v7346)
  t526 = extract<47:40>(v7346)
  t527 = extract<39:32>(v7346)
  t528 = extract<31:24>(v7346)
  t529 = extract<23:16>(v7346)
  t530 = extract<15:8>(v7346)
  t531 = extract<63:56>(v7359)
  t532 = extract<55:48>(v7359)
  t533 = extract<47:40>(v7359)
  t534 = extract<39:32>(v7359)
  t535 = extract<31:24>(v7359)
  t536 = extract<23:16>(v7359)
  t537 = extract<15:8>(v7359)
  t538 = extract<63:56>(v7372)
  t539 = extract<55:48>(v7372)
  t540 = extract<47:40>(v7372)
  t541 = extract<39:32>(v7372)
  t542 = extract<31:24>(v7372)
  t543 = extract<23:16>(v7372)
  t544 = extract<15:8>(v7372)
  t545 = extract<63:56>(v7385)
  t546 = extract<55:48>(v7385)
  t547 = extract<47:40>(v7385)
  t548 = extract<39:32>(v7385)
  t549 = extract<31:24>(v7385)
  t550 = extract<23:16>(v7385)
  t551 = extract<15:8>(v7385)
  t552 = extract<63:56>(v6789)
  t553 = extract<55:48>(v6789)
  t554 = extract<47:40>(v6789)
  t555 = extract<39:32>(v6789)
  t556 = extract<31:24>(v6789)
  t557 = extract<23:16>(v6789)
  t558 = extract<15:8>(v6789)
  t559 = extract<63:56>(v7274)
  t560 = extract<55:48>(v7274)
  t561 = extract<47:40>(v7274)
  t562 = extract<39:32>(v7274)
  t563 = extract<31:24>(v7274)
  t564 = extract<23:16>(v7274)
  t565 = extract<15:8>(v7274)
  t566 = (((v7329 == 0) ? 0x1 : 0x0) & 0x68)
  t567 = zext<?>(v7454)
  t568 = extract<63:56>(v7471)
  t569 = extract<55:48>(v7471)
  t570 = extract<47:40>(v7471)
  t571 = extract<39:32>(v7471)
  t572 = extract<31:24>(v7471)
  t573 = extract<23:16>(v7471)
  t574 = extract<15:8>(v7471)
  t575 = extract<63:56>(v7508)
  t576 = extract<55:48>(v7508)
  t577 = extract<47:40>(v7508)
  t578 = extract<39:32>(v7508)
  t579 = extract<31:24>(v7508)
  t580 = extract<23:16>(v7508)
  t581 = extract<15:8>(v7508)
  t582 = extract<63:56>(v7653)
  t583 = extract<55:48>(v7653)
  t584 = extract<47:40>(v7653)
  t585 = extract<39:32>(v7653)
  t586 = extract<31:24>(v7653)
  t587 = extract<23:16>(v7653)
  t588 = extract<15:8>(v7653)
  t589 = extract<63:56>(v7802)
  t590 = extract<55:48>(v7802)
  t591 = extract<47:40>(v7802)
  t592 = extract<39:32>(v7802)
  t593 = extract<31:24>(v7802)
  t594 = extract<23:16>(v7802)
  t595 = extract<15:8>(v7802)
  t596 = extract<63:56>(v7831)
  t597 = extract<55:48>(v7831)
  t598 = extract<47:40>(v7831)
  t599 = extract<39:32>(v7831)
  t600 = extract<31:24>(v7831)
  t601 = extract<23:16>(v7831)
  t602 = extract<15:8>(v7831)
  t603 = extract<7:0>(v8106)
  t604 = (0x2 * extract<7:0>(v8106))
  t605 = (0x3 * extract<7:0>(v8106))
  t606 = (0x4 * extract<7:0>(v8106))
  t607 = (0x5 * extract<7:0>(v8106))
  t608 = (0x6 * extract<7:0>(v8106))
  t609 = (0x7 * extract<7:0>(v8106))
  t610 = (0x8 * extract<7:0>(v8106))
  t611 = (0x9 * extract<7:0>(v8106))
  t612 = (0xa * extract<7:0>(v8106))
  t613 = (0xb * extract<7:0>(v8106))
  t614 = (0xc * extract<7:0>(v8106))
  t615 = (0xd * extract<7:0>(v8106))
  t616 = (0xe * extract<7:0>(v8106))
  t617 = (0xf * extract<7:0>(v8106))
  t618 = (0x10 * extract<7:0>(v8106))
  t619 = (0x11 * extract<7:0>(v8106))
  t620 = (0x12 * extract<7:0>(v8106))
  t621 = (0x13 * extract<7:0>(v8106))
  t622 = (0x14 * extract<7:0>(v8106))
  t623 = (0x15 * extract<7:0>(v8106))
  t624 = (0x16 * extract<7:0>(v8106))
  t625 = (0x17 * extract<7:0>(v8106))
  t626 = (0x18 * extract<7:0>(v8106))
  t627 = (0x19 * extract<7:0>(v8106))
  t628 = (0x1a * extract<7:0>(v8106))
  t629 = (0x1b * extract<7:0>(v8106))
  t630 = (0x1c * extract<7:0>(v8106))
  t631 = (0x1d * extract<7:0>(v8106))
  t632 = (0x1e * extract<7:0>(v8106))
  t633 = (0x1f * extract<7:0>(v8106))
  t634 = (0x20 * extract<7:0>(v8106))
  t635 = (0x21 * extract<7:0>(v8106))
  t636 = (0x22 * extract<7:0>(v8106))
  t637 = (0x23 * extract<7:0>(v8106))
  t638 = (0x24 * extract<7:0>(v8106))
  t639 = (0x25 * extract<7:0>(v8106))
  t640 = (0x26 * extract<7:0>(v8106))
  t641 = (0x27 * extract<7:0>(v8106))
  t642 = (0x28 * extract<7:0>(v8106))
  t643 = (0x29 * extract<7:0>(v8106))
  t644 = (0x2a * extract<7:0>(v8106))
  t645 = (0x2b * extract<7:0>(v8106))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140237e6f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406b61a0: mov rbp, rsp
    rbp = v2770;

    // 0x1406b61aa: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1406b61d5: mov r8, rcx
    r8 = v2825;

    // 0x1406b61d8: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1406b61f4: mov rcx, rdx
    rcx = v2829;

    // 0x1406b61f7: mov rdi, rdx
    rdi = v2829;

    // 0x1406b626e: imul rsi, r13
    rsi = v2959;

    // 0x1406b62a4: imul rax, rdx
    rax = v3017;

    // 0x1406b62a8: mov r9, rdx
    r9 = v2988;

    // 0x1406b62dd: add rsi, rdx
    rsi = v3100;

    // 0x1406b6311: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406b6319: mov rcx, rax
    rcx = v3163;

    // 0x1406b631c: mov r14, rax
    r14 = v3163;

    // 0x1406b632d: mov rax, rcx
    rax = v3169;

    // 0x1406b6333: mov rsi, rax
    rsi = v3180;

    // 0x1406b6336: mov rdi, rdx
    rdi = v3181;

    // 0x1406b6342: imul r11, r13
    r11 = v3155;

    // 0x1406b6360: add rax, rsi
    rax = v3185;

    // 0x1406b636f: add rcx, rax
    rcx = v3237;

    // 0x1406b637f: add rsi, rsi
    rsi = v3249;

    // 0x1406b6382: mov rdi, rcx
    rdi = v3239;

    // 0x1406b6385: sub rcx, rsi
    rcx = v3239;

    // 0x1406b638b: mov r15, rax
    r15 = v3221;

    // 0x1406b639f: mov rsi, rax
    rsi = v3221;

    // 0x1406b63d6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1406b63e9: mov rdx, r15
    rdx = v3383;

    // 0x1406b640f: imul rcx, r9
    rcx = v3436;

    // 0x1406b643d: add rcx, rax
    rcx = v3509;

    // 0x1406b6451: mov rsi, r14
    rsi = v3167;

    // 0x1406b6454: xor rsi, rax
    rsi = v3540;

    // 0x1406b645b: mov rcx, rsi
    rcx = v3551;

    // 0x1406b6462: mov rdx, rsi
    rdx = v3551;

    // 0x1406b6476: mov r10, r14
    r10 = v3167;

    // 0x1406b6479: xor r10, rdi
    r10 = v3580;

    // 0x1406b6480: mov rcx, r10
    rcx = v3591;

    // 0x1406b6487: mov r11, r10
    r11 = v3591;

    // 0x1406b64b9: mov rdi, r14
    rdi = v3167;

    // 0x1406b64bc: xor rdi, rsi
    rdi = v3659;

    // 0x1406b64c3: mov rcx, rdi
    rcx = v3670;

    // 0x1406b64ca: mov r10, rdi
    r10 = v3670;

    // 0x1406b64f5: mov r10, r14
    r10 = v3167;

    // 0x1406b64fc: xor r10, rsi
    r10 = v3726;

    // 0x1406b6503: mov rcx, r10
    rcx = v3748;

    // 0x1406b650a: mov r11, r10
    r11 = v3748;

    // 0x1406b653e: mov r10, r14
    r10 = v3167;

    // 0x1406b6541: xor r10, rdi
    r10 = v3820;

    // 0x1406b6548: mov rcx, r10
    rcx = v3831;

    // 0x1406b654f: mov r11, r10
    r11 = v3831;

    // 0x1406b6575: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406b657a: mov r9, r12
    r9 = v2673;

    // 0x1406b658b: mov r10, rcx
    r10 = v3897;

    // 0x1406b658e: mov r14, rcx
    r14 = v3897;

    // 0x1406b6591: xor r10, rdi
    r10 = t1;

    // 0x1406b6594: imul r10, rdi
    r10 = t2;

    // 0x1406b6598: mov rcx, r10
    rcx = v3925;

    // 0x1406b659b: shr rcx, 0x3c
    rcx = t3;

    // 0x1406b659f: mov rdx, r10
    rdx = v3925;

    // 0x1406b65a2: shr rdx, 0x20
    rdx = t4;

    // 0x1406b65a6: shr rdx, cl
    rdx = t5;

    // 0x1406b65af: xor rdx, r10
    rdx = t6;

    // 0x1406b65b2: imul rdx, rdi
    rdx = t7;

    // 0x1406b65c0: mov r10, r14
    r10 = v3916;

    // 0x1406b65c3: xor r10, rsi
    r10 = t8;

    // 0x1406b65c6: imul r10, rsi
    r10 = t9;

    // 0x1406b65ca: mov rcx, r10
    rcx = v3994;

    // 0x1406b65cd: shr rcx, 0x3c
    rcx = t10;

    // 0x1406b65d1: mov rdi, r10
    rdi = v3994;

    // 0x1406b65d4: shr rdi, 0x20
    rdi = t11;

    // 0x1406b65d8: shr rdi, cl
    rdi = t12;

    // 0x1406b65db: xor rdi, r10
    rdi = t13;

    // 0x1406b65de: imul rdi, rsi
    rdi = t14;

    // 0x1406b65e2: xor rdi, rdx
    rdi = t15;

    // 0x1406b65ef: mov r11, r14
    r11 = v3916;

    // 0x1406b65f2: xor r11, r10
    r11 = t16;

    // 0x1406b65f5: imul r11, r10
    r11 = t17;

    // 0x1406b65f9: mov rcx, r11
    rcx = v4052;

    // 0x1406b65fc: shr rcx, 0x3c
    rcx = t18;

    // 0x1406b6600: mov rsi, r11
    rsi = v4052;

    // 0x1406b6603: shr rsi, 0x20
    rsi = t19;

    // 0x1406b6607: shr rsi, cl
    rsi = t20;

    // 0x1406b6614: xor rcx, rdi
    rcx = t21;

    // 0x1406b6617: mov r15, rcx
    r15 = v4083;

    // 0x1406b6621: xor rsi, r11
    rsi = t22;

    // 0x1406b6624: imul rsi, r10
    rsi = t23;

    // 0x1406b6628: xor rsi, rdx
    rsi = t24;

    // 0x1406b6635: mov r10, r14
    r10 = v3916;

    // 0x1406b6638: mov r12, r14
    r12 = v3916;

    // 0x1406b663f: xor r10, rdi
    r10 = t25;

    // 0x1406b6642: imul r10, rdi
    r10 = t26;

    // 0x1406b6646: mov rcx, r10
    rcx = v4145;

    // 0x1406b6649: shr rcx, 0x3c
    rcx = t27;

    // 0x1406b664d: mov r11, r10
    r11 = v4145;

    // 0x1406b6650: shr r11, 0x20
    r11 = t28;

    // 0x1406b6654: shr r11, cl
    r11 = t29;

    // 0x1406b6661: xor rcx, rsi
    rcx = t30;

    // 0x1406b6664: mov r14, rcx
    r14 = v4176;

    // 0x1406b666e: xor r11, r10
    r11 = t31;

    // 0x1406b6671: imul r11, rdi
    r11 = t32;

    // 0x1406b6675: xor r11, rdx
    r11 = t33;

    // 0x1406b6682: xor rcx, r11
    rcx = t34;

    // 0x1406b6685: mov r10, rcx
    r10 = v4216;

    // 0x1406b66b5: sub rsi, r8
    rsi = v4284;

    // 0x1406b66b8: imul rsi, rcx
    rsi = v4286;

    // 0x1406b66bc: mov rcx, r14
    rcx = v4183;

    // 0x1406b66bf: or rcx, r15
    rcx = t35;

    // 0x1406b66c4: or rcx, r10
    rcx = t36;

    // 0x1406b66c7: sete dil
    rdi = t37;

    // 0x1406b66cb: mov r11, rdi
    r11 = v4321;

    // 0x1406b66d8: mov r10, r12
    r10 = v4125;

    // 0x1406b66db: xor r10, rdi
    r10 = t38;

    // 0x1406b66de: imul r10, rdi
    r10 = t39;

    // 0x1406b66e2: mov rcx, r10
    rcx = v4336;

    // 0x1406b66e5: shr rcx, 0x3c
    rcx = t40;

    // 0x1406b66e9: mov rbx, r10
    rbx = v4336;

    // 0x1406b66ec: shr rbx, 0x20
    rbx = t41;

    // 0x1406b66f0: shr rbx, cl
    rbx = t42;

    // 0x1406b66f3: and r11d, r13d
    r11 = t43;

    // 0x1406b66fd: xor rbx, r10
    rbx = t44;

    // 0x1406b6700: imul rbx, rdi
    rbx = t45;

    // 0x1406b6704: xor rbx, rdx
    rbx = t46;

    // 0x1406b670e: add rsi, r8
    rsi = v4294;

    // 0x1406b6711: mov rcx, rbx
    rcx = v4395;

    // 0x1406b6714: sub rcx, rsi
    rcx = t47;

    // 0x1406b6721: add rax, rcx
    rax = t48;

    // 0x1406b6724: imul rax, r11
    rax = t49;

    // 0x1406b6728: mov r15, qword ptr [r9 + 0x88]
    r15 = v2058;

    // 0x1406b6739: mov r9, r15
    r9 = v4445;

    // 0x1406b673c: xor r9, rdx
    r9 = t50;

    // 0x1406b673f: imul r9, rdx
    r9 = t51;

    // 0x1406b6743: mov rcx, r9
    rcx = v4458;

    // 0x1406b6746: shr rcx, 0x3c
    rcx = t52;

    // 0x1406b674a: mov rdi, r9
    rdi = v4458;

    // 0x1406b674d: shr rdi, 0x20
    rdi = t53;

    // 0x1406b6751: shr rdi, cl
    rdi = t54;

    // 0x1406b6754: add rax, rsi
    rax = t55;

    // 0x1406b6757: xor rdi, r9
    rdi = t56;

    // 0x1406b675a: imul rdi, rdx
    rdi = t57;

    // 0x1406b6768: mov r9, r15
    r9 = v4445;

    // 0x1406b676b: xor r9, rdx
    r9 = t58;

    // 0x1406b676e: imul r9, rdx
    r9 = t59;

    // 0x1406b6772: mov rcx, r9
    rcx = v4517;

    // 0x1406b6775: shr rcx, 0x3c
    rcx = t60;

    // 0x1406b6779: mov rsi, r9
    rsi = v4517;

    // 0x1406b677c: shr rsi, 0x20
    rsi = t61;

    // 0x1406b6780: shr rsi, cl
    rsi = t62;

    // 0x1406b6783: xor rsi, r9
    rsi = t63;

    // 0x1406b6786: imul rsi, rdx
    rsi = t64;

    // 0x1406b678a: xor rdi, rsi
    rdi = t65;

    // 0x1406b6797: xor rdx, rdi
    rdx = t66;

    // 0x1406b67a4: mov r10, r15
    r10 = v4445;

    // 0x1406b67a7: xor r10, r9
    r10 = t67;

    // 0x1406b67aa: imul r10, r9
    r10 = t68;

    // 0x1406b67ae: mov rcx, r10
    rcx = v4584;

    // 0x1406b67b1: shr rcx, 0x3c
    rcx = t69;

    // 0x1406b67b5: mov rdi, r10
    rdi = v4584;

    // 0x1406b67b8: shr rdi, 0x20
    rdi = t70;

    // 0x1406b67bc: shr rdi, cl
    rdi = t71;

    // 0x1406b67bf: xor rdi, r10
    rdi = t72;

    // 0x1406b67c2: imul rdi, r9
    rdi = t73;

    // 0x1406b67c6: xor rdi, rsi
    rdi = t74;

    // 0x1406b67d3: mov r10, r15
    r10 = v4445;

    // 0x1406b67d6: xor r10, r9
    r10 = t75;

    // 0x1406b67d9: imul r10, r9
    r10 = t76;

    // 0x1406b67dd: mov rcx, r10
    rcx = v4642;

    // 0x1406b67e0: shr rcx, 0x3c
    rcx = t77;

    // 0x1406b67e4: mov r11, r10
    r11 = v4642;

    // 0x1406b67e7: shr r11, 0x20
    r11 = t78;

    // 0x1406b67eb: shr r11, cl
    r11 = t79;

    // 0x1406b67f8: xor rcx, rdi
    rcx = t80;

    // 0x1406b67fb: or rcx, rdx
    rcx = t81;

    // 0x1406b67fe: xor r11, r10
    r11 = t82;

    // 0x1406b6801: imul r11, r9
    r11 = t83;

    // 0x1406b6805: xor r11, rsi
    r11 = t84;

    // 0x1406b6812: xor rdi, r11
    rdi = t85;

    // 0x1406b6815: mov r8, qword ptr [rbp - 0x10]
    r8 = v2988;

    // 0x1406b681c: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x1406b682d: sub rdx, rax
    rdx = t86;

    // 0x1406b683b: imul rdx, r9
    rdx = v4729;

    // 0x1406b6842: or rdi, rcx
    rdi = t87;

    // 0x1406b6845: sete r12b
    r12 = t88;

    // 0x1406b6853: mov r10, r15
    r10 = v4445;

    // 0x1406b6856: xor r10, r9
    r10 = t89;

    // 0x1406b6859: imul r10, r9
    r10 = t90;

    // 0x1406b685d: mov rcx, r10
    rcx = v4781;

    // 0x1406b6860: shr rcx, 0x3c
    rcx = t91;

    // 0x1406b6864: mov rdi, r10
    rdi = v4781;

    // 0x1406b6867: shr rdi, 0x20
    rdi = t92;

    // 0x1406b686b: shr rdi, cl
    rdi = t93;

    // 0x1406b686e: and r12d, r8d
    r12 = t94;

    // 0x1406b6871: xor rdi, r10
    rdi = t95;

    // 0x1406b6874: imul rdi, r9
    rdi = t96;

    // 0x1406b6878: xor rdi, rsi
    rdi = t97;

    // 0x1406b687b: sub rdi, rax
    rdi = t98;

    // 0x1406b687e: sub rdi, rdx
    rdi = t99;

    // 0x1406b688b: mov r10, r15
    r10 = v4445;

    // 0x1406b688e: xor r10, r8
    r10 = t100;

    // 0x1406b6891: imul r10, r8
    r10 = t101;

    // 0x1406b6895: mov rcx, r10
    rcx = v4863;

    // 0x1406b6898: shr rcx, 0x3c
    rcx = t102;

    // 0x1406b689c: mov r9, r10
    r9 = v4863;

    // 0x1406b689f: shr r9, 0x20
    r9 = t103;

    // 0x1406b68a3: shr r9, cl
    r9 = t104;

    // 0x1406b68b0: add rsi, rdi
    rsi = t105;

    // 0x1406b68b3: xor r9, r10
    r9 = t106;

    // 0x1406b68b6: imul r9, r8
    r9 = t107;

    // 0x1406b68c4: mov r10, r15
    r10 = v4445;

    // 0x1406b68c7: xor r10, r8
    r10 = t108;

    // 0x1406b68ca: imul r10, r8
    r10 = t109;

    // 0x1406b68ce: mov rcx, r10
    rcx = v4924;

    // 0x1406b68d1: shr rcx, 0x3c
    rcx = t110;

    // 0x1406b68d5: mov rdi, r10
    rdi = v4924;

    // 0x1406b68d8: shr rdi, 0x20
    rdi = t111;

    // 0x1406b68dc: shr rdi, cl
    rdi = t112;

    // 0x1406b68df: xor rdi, r10
    rdi = t113;

    // 0x1406b68e2: imul rdi, r8
    rdi = t114;

    // 0x1406b68e6: xor r9, rdi
    r9 = t115;

    // 0x1406b68f3: xor r8, r9
    r8 = t116;

    // 0x1406b6900: mov r11, r15
    r11 = v4445;

    // 0x1406b6903: xor r11, r10
    r11 = t117;

    // 0x1406b6906: imul r11, r10
    r11 = t118;

    // 0x1406b690a: mov rcx, r11
    rcx = v4991;

    // 0x1406b690d: shr rcx, 0x3c
    rcx = t119;

    // 0x1406b6911: mov r9, r11
    r9 = v4991;

    // 0x1406b6914: shr r9, 0x20
    r9 = t120;

    // 0x1406b6918: shr r9, cl
    r9 = t121;

    // 0x1406b691b: xor r9, r11
    r9 = t122;

    // 0x1406b691e: imul r9, r10
    r9 = t123;

    // 0x1406b6922: xor r9, rdi
    r9 = t124;

    // 0x1406b692f: mov r11, r15
    r11 = v4445;

    // 0x1406b6932: xor r11, r10
    r11 = t125;

    // 0x1406b6935: imul r11, r10
    r11 = t126;

    // 0x1406b6939: mov rcx, r11
    rcx = v5049;

    // 0x1406b693c: shr rcx, 0x3c
    rcx = t127;

    // 0x1406b6940: mov rbx, r11
    rbx = v5049;

    // 0x1406b6943: shr rbx, 0x20
    rbx = t128;

    // 0x1406b6947: shr rbx, cl
    rbx = t129;

    // 0x1406b6954: xor rcx, r9
    rcx = t130;

    // 0x1406b6957: or rcx, r8
    rcx = t131;

    // 0x1406b695a: xor rbx, r11
    rbx = t132;

    // 0x1406b695d: imul rbx, r10
    rbx = t133;

    // 0x1406b6961: xor rbx, rdi
    rbx = t134;

    // 0x1406b696e: xor r10, rbx
    r10 = t135;

    // 0x1406b6971: imul rsi, r12
    rsi = t136;

    // 0x1406b697c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2827;

    // 0x1406b6986: lea r8, [rdx + rsi]
    r8 = t137;

    // 0x1406b698a: add r8, rax
    r8 = t138;

    // 0x1406b6997: sub r9, r8
    r9 = t139;

    // 0x1406b69a6: or r10, rcx
    r10 = t140;

    // 0x1406b69ae: sete cl
    rcx = t141;

    // 0x1406b69b4: mov r14, rcx
    r14 = v5195;

    // 0x1406b69c1: mov r11, r15
    r11 = v4445;

    // 0x1406b69c4: xor r11, r10
    r11 = t142;

    // 0x1406b69c7: imul r11, r10
    r11 = t143;

    // 0x1406b69cb: mov rcx, r11
    rcx = v5215;

    // 0x1406b69ce: shr rcx, 0x3c
    rcx = t144;

    // 0x1406b69d2: mov rbx, r11
    rbx = v5215;

    // 0x1406b69d5: shr rbx, 0x20
    rbx = t145;

    // 0x1406b69d9: shr rbx, cl
    rbx = t146;

    // 0x1406b69dc: xor rbx, r11
    rbx = t147;

    // 0x1406b69df: imul rbx, r10
    rbx = t148;

    // 0x1406b69e3: xor rbx, rdi
    rbx = t149;

    // 0x1406b69e6: sub rbx, rax
    rbx = t150;

    // 0x1406b69e9: sub rbx, rdx
    rbx = t151;

    // 0x1406b69ec: sub rbx, rsi
    rbx = t152;

    // 0x1406b69ef: sub rbx, r9
    rbx = v5278;

    // 0x1406b69fc: add rax, rbx
    rax = t153;

    // 0x1406b69ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x1406b6a03: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x1406b6a0d: add r8, rcx
    r8 = t154;

    // 0x1406b6a10: add r8, r9
    r8 = v5319;

    // 0x1406b6a1d: add rcx, r8
    rcx = t155;

    // 0x1406b6a24: mov r11, r14
    r11 = v5202;

    // 0x1406b6a27: add rcx, rax
    rcx = v5337;

    // 0x1406b6a38: mov rsi, r13
    rsi = v4718;

    // 0x1406b6a3e: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x1406b6a42: mov r13, r10
    r13 = v5304;

    // 0x1406b6a45: mov r14, qword ptr [rbp - 0x88]
    r14 = v2829;

    // 0x1406b6a50: sub rdx, rbx
    rdx = t156;

    // 0x1406b6a5d: add rdx, rax
    rdx = t157;

    // 0x1406b6a60: mov r9, qword ptr [rbp - 0x20]
    r9 = v3954;

    // 0x1406b6a7c: mov r10, rsi
    r10 = v5372;

    // 0x1406b6a7f: add r8, r9
    r8 = v5374;

    // 0x1406b6a82: mov rsi, rax
    rsi = v5415;

    // 0x1406b6a95: mov rax, qword ptr [rbp - 0x98]
    rax = v4366;

    // 0x1406b6a9c: or rax, qword ptr [rbp - 0xa0]
    rax = t158;

    // 0x1406b6aa7: imul rcx, rax
    rcx = t159;

    // 0x1406b6ac2: sub rdi, r9
    rdi = v5496;

    // 0x1406b6ac5: sub rdi, rcx
    rdi = t160;

    // 0x1406b6ad2: add rsi, rdi
    rsi = t161;

    // 0x1406b6ad5: mov rdi, qword ptr [r13 + 0xf8]
    rdi = v2053;

    // 0x1406b6adc: sub rdi, r14
    rdi = t162;

    // 0x1406b6ae6: sub rdi, r8
    rdi = t163;

    // 0x1406b6ae9: sub rdi, rcx
    rdi = t164;

    // 0x1406b6aec: add rcx, r9
    rcx = v5483;

    // 0x1406b6aef: or r12, qword ptr [rbp - 0x90]
    r12 = t165;

    // 0x1406b6af6: imul rsi, r12
    rsi = t166;

    // 0x1406b6afe: sub rdi, rsi
    rdi = t167;

    // 0x1406b6b01: mov rax, rcx
    rax = v5578;

    // 0x1406b6b04: sub rdx, rcx
    rdx = t168;

    // 0x1406b6b07: sub rdx, rsi
    rdx = t169;

    // 0x1406b6b1e: add rax, rcx
    rax = t170;

    // 0x1406b6b21: add rax, rsi
    rax = t171;

    // 0x1406b6b2e: add rdi, rcx
    rdi = t172;

    // 0x1406b6b31: mov r9, qword ptr [rbp - 0x70]
    r9 = v5167;

    // 0x1406b6b39: sub rdx, rdi
    rdx = v5626;

    // 0x1406b6b3c: add rax, rdi
    rax = v5663;

    // 0x1406b6b47: add rax, rdx
    rax = v5695;

    // 0x1406b6b5b: mov rdi, r15
    rdi = v4445;

    // 0x1406b6b62: mov rax, r15
    rax = v4445;

    // 0x1406b6b65: and rax, rdx
    rax = t173;

    // 0x1406b6b68: add rax, rax
    rax = t174;

    // 0x1406b6b6b: lea rcx, [r15 + rdx]
    rcx = t175;

    // 0x1406b6b6f: mov rsi, rcx
    rsi = v5769;

    // 0x1406b6b72: sub rcx, rax
    rcx = t176;

    // 0x1406b6b75: mov r15, qword ptr [r13 + 0x30]
    r15 = v2050;

    // 0x1406b6b79: mov r10, qword ptr [r13 + 0x100]
    r10 = v2055;

    // 0x1406b6b80: sub r15, r10
    r15 = t177;

    // 0x1406b6b83: mov rax, qword ptr [rbp - 0x20]
    rax = v3954;

    // 0x1406b6b95: and rsi, rbx
    rsi = t178;

    // 0x1406b6b98: mov r8, rdi
    r8 = v5739;

    // 0x1406b6b9b: shr r8, 0x22
    r8 = t179;

    // 0x1406b6b9f: shr rdi, 0x21
    rdi = t180;

    // 0x1406b6ba3: and edi, 0x661bbca
    rdi = t181;

    // 0x1406b6ba9: and rcx, rbx
    rcx = t182;

    // 0x1406b6bb1: seta bl
    rbx = t183;

    // 0x1406b6bb4: or ebx, edi
    rbx = t184;

    // 0x1406b6bb9: adc r8d, 0
    r8 = t185;

    // 0x1406b6bbd: sub r8d, ebx
    r8 = t186;

    // 0x1406b6bc0: add r8d, 0x2330dde5
    r8 = t187;

    // 0x1406b6bc7: shl r8, 0x22
    r8 = t188;

    // 0x1406b6bcb: or r8, rcx
    r8 = t189;

    // 0x1406b6bd5: mov rcx, r8
    rcx = v5906;

    // 0x1406b6bdf: sub rcx, r10
    rcx = t190;

    // 0x1406b6be2: sub rcx, rax
    rcx = v5937;

    // 0x1406b6be5: sub r15, rax
    r15 = v5785;

    // 0x1406b6be8: add rax, r10
    rax = v5783;

    // 0x1406b6beb: imul rcx, qword ptr [rbp - 0x18]
    rcx = t191;

    // 0x1406b6bf0: add rax, rcx
    rax = t192;

    // 0x1406b6bf3: sub r15, rcx
    r15 = t193;

    // 0x1406b6bf6: or r11, r9
    r11 = v5681;

    // 0x1406b6c00: mov rcx, r11
    rcx = v5989;

    // 0x1406b6c03: or rcx, r12
    rcx = v5586;

    // 0x1406b6c0a: imul r15, rcx
    r15 = t194;

    // 0x1406b6c0e: add r15, rax
    r15 = t195;

    // 0x1406b6c3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3916;

    // 0x1406b6c40: mov r8, rbx
    r8 = v6082;

    // 0x1406b6c43: and r8, rax
    r8 = t196;

    // 0x1406b6c46: mov r9, qword ptr [rbp - 0x30]
    r9 = v3167;

    // 0x1406b6c4a: mov r11, r9
    r11 = v6093;

    // 0x1406b6c50: shr rbx, 0x1b
    rbx = t197;

    // 0x1406b6c54: and rbx, rax
    rbx = t198;

    // 0x1406b6c5e: mov rax, r11
    rax = v6097;

    // 0x1406b6c65: mov rcx, rax
    rcx = v6134;

    // 0x1406b6c6f: mov rdx, r11
    rdx = v6097;

    // 0x1406b6c76: mov rax, rdx
    rax = v6153;

    // 0x1406b6c7d: mov rsi, r9
    rsi = v6125;

    // 0x1406b6c84: mov r10, rsi
    r10 = v6168;

    // 0x1406b6c8b: add r10, rcx
    r10 = v6138;

    // 0x1406b6c8e: mov r12, r10
    r12 = v6181;

    // 0x1406b6c91: add r10, rax
    r10 = v6159;

    // 0x1406b6cae: mov r15, r10
    r15 = v6191;

    // 0x1406b6cb4: add r15, r15
    r15 = v6219;

    // 0x1406b6cb7: mov rax, r10
    rax = v6191;

    // 0x1406b6cba: add r10, rcx
    r10 = v6215;

    // 0x1406b6cbd: mov rcx, r13
    rcx = v5383;

    // 0x1406b6cc0: mov r13, r10
    r13 = v6236;

    // 0x1406b6cc3: sub r10, r15
    r10 = v6236;

    // 0x1406b6ce0: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1406b6ceb: mov r15, qword ptr [rbp - 0x10]
    r15 = v6061;

    // 0x1406b6cef: xor r15, rax
    r15 = t199;

    // 0x1406b6cfa: sub rcx, r15
    rcx = t200;

    // 0x1406b6cfd: mov al, byte ptr [rbp - 0x38]
    rax = t201;

    // 0x1406b6d00: or al, byte ptr [rbp - 1]
    rax = t202;

    // 0x1406b6d0b: or r14, qword ptr [rbp - 0x78]
    r14 = v6344;

    // 0x1406b6d0f: imul rcx, r14
    rcx = v6325;

    // 0x1406b6d13: add rcx, r15
    rcx = t203;

    // 0x1406b6d2b: mov rax, qword ptr [rbp - 0x28]
    rax = v3916;

    // 0x1406b6d2f: shr rax, 0x36
    rax = t204;

    // 0x1406b6d37: mov r11, qword ptr [rbp - 0x30]
    r11 = v3167;

    // 0x1406b6d43: mov rbx, rdi
    rbx = v6208;

    // 0x1406b6d70: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x1406b6d74: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1406b6d86: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2883;

    // 0x1406b6d8d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6290;

    // 0x1406b6dc2: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3108;

    // 0x1406b6dc9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3521;

    // 0x1406b6de3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3916;

    // 0x1406b6de7: sub rcx, rbx
    rcx = t205;

    // 0x1406b6dea: mov rax, rcx
    rax = v6657;

    // 0x1406b6ded: mov rdx, rcx
    rdx = v6657;

    // 0x1406b6dff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x1406b6e09: sub rcx, rax
    rcx = v6684;

    // 0x1406b6e19: mov rcx, rdx
    rcx = v6667;

    // 0x1406b6e1c: sub rcx, rax
    rcx = v6710;

    // 0x1406b6e1f: add rax, rbx
    rax = v6648;

    // 0x1406b6e22: imul rsi, qword ptr [rbp - 0x18]
    rsi = t206;

    // 0x1406b6e27: add rax, rsi
    rax = t207;

    // 0x1406b6e2a: sub rcx, rsi
    rcx = t208;

    // 0x1406b6e2d: imul rcx, qword ptr [rbp - 0x60]
    rcx = t209;

    // 0x1406b6e32: add rcx, rax
    rcx = t210;

    // 0x1406b6e39: mov r9, qword ptr [rbp - 0x30]
    r9 = v3167;

    // 0x1406b6e40: mov r10, qword ptr [rbp - 0x68]
    r10 = v4445;

    // 0x1406b6e44: sub r10, rax
    r10 = v6775;

    // 0x1406b6e47: imul r10, r14
    r10 = v6777;

    // 0x1406b6e4b: add r10, rax
    r10 = v6785;

    // 0x1406b6e60: mov rax, r9
    rax = v6771;

    // 0x1406b6e74: mov r12, r8
    r12 = v6831;

    // 0x1406b6e82: add r12, rdi
    r12 = v6844;

    // 0x1406b6e8c: mov rcx, r14
    rcx = v6856;

    // 0x1406b6e93: add rcx, r12
    rcx = v6848;

    // 0x1406b6eb3: add r15, r15
    r15 = v6895;

    // 0x1406b6ec0: add rcx, rdx
    rcx = v6910;

    // 0x1406b6ec3: mov r11, rcx
    r11 = v6912;

    // 0x1406b6ec6: sub rcx, r15
    rcx = v6912;

    // 0x1406b6ed0: mov rax, qword ptr [rbp - 0x30]
    rax = v3167;

    // 0x1406b6ed4: mov rdx, rax
    rdx = v6934;

    // 0x1406b6f0c: mov r14, qword ptr [rbp - 0x20]
    r14 = v3954;

    // 0x1406b6f21: mov r15, rsi
    r15 = v6886;

    // 0x1406b6f7b: add r13, r14
    r13 = v6799;

    // 0x1406b6f8c: sub rdx, r14
    rdx = v7009;

    // 0x1406b6f8f: mov r8, qword ptr [rbp - 0x18]
    r8 = v5465;

    // 0x1406b6f93: imul rax, r8
    rax = t211;

    // 0x1406b6f97: sub r9, rax
    r9 = t212;

    // 0x1406b6f9a: imul r9, qword ptr [rbp - 0x58]
    r9 = t213;

    // 0x1406b6f9f: sub rdx, rax
    rdx = t214;

    // 0x1406b6fa2: sub rdx, r9
    rdx = t215;

    // 0x1406b6fad: add rax, r13
    rax = t216;

    // 0x1406b6fb0: add rax, r9
    rax = t217;

    // 0x1406b6fbd: add rcx, rax
    rcx = t218;

    // 0x1406b6fc0: add rcx, rdx
    rcx = v7266;

    // 0x1406b6fc3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5415;

    // 0x1406b6fca: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5543;

    // 0x1406b6fd1: sub rdx, r9
    rdx = t219;

    // 0x1406b6fde: add rax, rdx
    rax = t220;

    // 0x1406b6fe1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4216;

    // 0x1406b6fe8: or rdx, qword ptr [rbp - 0x120]
    rdx = t221;

    // 0x1406b6ffa: or rdx, qword ptr [rbp - 0x128]
    rdx = t222;

    // 0x1406b7001: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1406b7005: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5351;

    // 0x1406b700d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5718;

    // 0x1406b7019: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6031;

    // 0x1406b7025: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6362;

    // 0x1406b7031: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6752;

    // 0x1406b704a: setne cl
    rcx = t223;

    // 0x1406b7061: or cl, sil
    rcx = t223;

    // 0x1406b7064: and cl, dil
    rcx = t224;

    // 0x1406b7067: movzx ecx, cl
    rcx = t225;

    // 0x1406b706a: mov r13, qword ptr [rbp - 0x60]
    r13 = v6009;

    // 0x1406b706e: or rcx, r13
    rcx = t226;

    // 0x1406b7071: imul rax, rcx
    rax = t227;

    // 0x1406b7075: add rdx, rax
    rdx = t228;

    // 0x1406b7080: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5783;

    // 0x1406b7087: mov rax, r10
    rax = v7490;

    // 0x1406b708a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5906;

    // 0x1406b7091: sub rax, rdx
    rax = t229;

    // 0x1406b7094: imul rax, rcx
    rax = t230;

    // 0x1406b7098: add rax, rdx
    rax = t231;

    // 0x1406b70a3: mov rax, qword ptr [rbp - 0xf0]
    rax = v5387;

    // 0x1406b70aa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6290;

    // 0x1406b70ae: sub rcx, rax
    rcx = t232;

    // 0x1406b70b1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4445;

    // 0x1406b70b5: sub rdi, rax
    rdi = t233;

    // 0x1406b70c2: add rcx, rax
    rcx = t234;

    // 0x1406b70c5: mov rax, rcx
    rax = v7551;

    // 0x1406b70c8: mov r11, qword ptr [rbp - 0x38]
    r11 = v6518;

    // 0x1406b70cc: sub r11, rbx
    r11 = t235;

    // 0x1406b70cf: mov r9, r11
    r9 = v7563;

    // 0x1406b70d2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3954;

    // 0x1406b70fa: sub rdi, rdx
    rdi = v7541;

    // 0x1406b7107: add rdi, r14
    rdi = t236;

    // 0x1406b710a: imul rdi, r8
    rdi = t237;

    // 0x1406b710e: sub rax, rdx
    rax = v7559;

    // 0x1406b7111: sub rax, rdi
    rax = t238;

    // 0x1406b7114: imul rax, r13
    rax = t239;

    // 0x1406b7118: add rdx, qword ptr [rbp - 0x100]
    rdx = v5636;

    // 0x1406b711f: add rdx, rdi
    rdx = t240;

    // 0x1406b7122: add rdx, rax
    rdx = t241;

    // 0x1406b712d: add rbx, r9
    rbx = v6648;

    // 0x1406b7137: mov rdi, r10
    rdi = v7490;

    // 0x1406b713a: sub rdi, rbx
    rdi = t242;

    // 0x1406b713d: sub rdi, r15
    rdi = v7694;

    // 0x1406b7140: imul rdi, qword ptr [rbp - 0x58]
    rdi = t243;

    // 0x1406b7145: mov r8, qword ptr [rbp - 0x10]
    r8 = v6305;

    // 0x1406b7149: sub r8, rbx
    r8 = t244;

    // 0x1406b714c: lea rdx, [rbx + r15]
    rdx = v7672;

    // 0x1406b7150: sub r8, r15
    r8 = v7716;

    // 0x1406b7153: add r15, r9
    r15 = v7575;

    // 0x1406b7156: sub r11, r15
    r11 = v7563;

    // 0x1406b7159: add rdx, rdi
    rdx = t245;

    // 0x1406b715c: sub r8, rdi
    r8 = t246;

    // 0x1406b715f: sub r11, rdi
    r11 = t247;

    // 0x1406b7162: mov r10, qword ptr [rbp - 0x70]
    r10 = v5167;

    // 0x1406b716a: add rdx, r8
    rdx = v7750;

    // 0x1406b716d: sub r11, r8
    r11 = v7766;

    // 0x1406b7170: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5349;

    // 0x1406b7178: add r11, rdx
    r11 = v7780;

    // 0x1406b7194: add rdx, qword ptr [rbp - 0x138]
    rdx = t248;

    // 0x1406b71ad: add rdx, rcx
    rdx = v7850;

    // 0x1406b71b0: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7852;

    // 0x1406b71c8: imul rax, qword ptr [rbp - 0x98]
    rax = t249;

    // 0x1406b71d0: sub rcx, rax
    rcx = t250;

    // 0x1406b71dd: add rdi, rcx
    rdi = t251;

    // 0x1406b71e0: imul rdi, qword ptr [rbp - 0x90]
    rdi = v7896;

    // 0x1406b71e8: sub rcx, rdi
    rcx = t252;

    // 0x1406b71f5: add r8, rcx
    r8 = t253;

    // 0x1406b71f8: imul r8, qword ptr [rbp - 0x108]
    r8 = t254;

    // 0x1406b7200: sub rcx, r8
    rcx = t255;

    // 0x1406b720d: add r9, rcx
    r9 = t256;

    // 0x1406b7214: sub rcx, r9
    rcx = v7930;

    // 0x1406b7221: add r10, rcx
    r10 = t257;

    // 0x1406b7228: add rsi, qword ptr [rbp - 0x158]
    rsi = v3401;

    // 0x1406b7232: add rsi, rax
    rsi = t258;

    // 0x1406b7235: add rsi, rdi
    rsi = t259;

    // 0x1406b7238: add rsi, r8
    rsi = t260;

    // 0x1406b723b: add rsi, r9
    rsi = v8006;

    // 0x1406b723e: add rsi, r10
    rsi = v8014;

    // 0x1406b724b: add rcx, rsi
    rcx = t261;

    // 0x1406b724e: add rcx, qword ptr [rbp - 0x80]
    rcx = t262;

    // 0x1406b7259: pop rbp
    rbp = v2057;

    // 0x14045b409: mov rsp, r12
    rsp = v7331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7346;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7359;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7372;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7385;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6789;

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
    rax = v7274;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7471;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7508;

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
    rdi = v7653;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7802;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045b419: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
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
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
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
    *(uint8_t*)0x7fff001fee97 = t277;
    *(uint8_t*)0x7fff001fee96 = t278;
    *(uint8_t*)0x7fff001fee95 = t279;
    *(uint8_t*)0x7fff001fee94 = t280;
    *(uint8_t*)0x7fff001fee93 = t281;
    *(uint8_t*)0x7fff001fee92 = t282;
    *(uint8_t*)0x7fff001fee91 = t283;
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
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001fef2f = t298;
    *(uint8_t*)0x7fff001fef2e = t299;
    *(uint8_t*)0x7fff001fef2d = t300;
    *(uint8_t*)0x7fff001fef2c = t301;
    *(uint8_t*)0x7fff001fef2b = t302;
    *(uint8_t*)0x7fff001fef2a = t303;
    *(uint8_t*)0x7fff001fef29 = t304;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t305;
    *(uint8_t*)0x7fff001fef3e = t306;
    *(uint8_t*)0x7fff001fef3d = t307;
    *(uint8_t*)0x7fff001fef3c = t308;
    *(uint8_t*)0x7fff001fef3b = t309;
    *(uint8_t*)0x7fff001fef3a = t310;
    *(uint8_t*)0x7fff001fef39 = t311;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t312;
    *(uint8_t*)0x7fff001fef46 = t313;
    *(uint8_t*)0x7fff001fef45 = t314;
    *(uint8_t*)0x7fff001fef44 = t315;
    *(uint8_t*)0x7fff001fef43 = t316;
    *(uint8_t*)0x7fff001fef42 = t317;
    *(uint8_t*)0x7fff001fef41 = t318;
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
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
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
    *(uint8_t*)0x7fff001fef97 = t326;
    *(uint8_t*)0x7fff001fef96 = t327;
    *(uint8_t*)0x7fff001fef95 = t328;
    *(uint8_t*)0x7fff001fef94 = t329;
    *(uint8_t*)0x7fff001fef93 = t330;
    *(uint8_t*)0x7fff001fef92 = t331;
    *(uint8_t*)0x7fff001fef91 = t332;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t333;
    *(uint8_t*)0x7fff001fef9e = t334;
    *(uint8_t*)0x7fff001fef9d = t335;
    *(uint8_t*)0x7fff001fef9c = t336;
    *(uint8_t*)0x7fff001fef9b = t337;
    *(uint8_t*)0x7fff001fef9a = t338;
    *(uint8_t*)0x7fff001fef99 = t339;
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
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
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

    // 0x140478eeb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140237e80: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140237e91: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406b619f: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406b61bc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xee149355cccb8313;

    // 0x1406b61cf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xee149355cccb8314;

    // 0x1406b61fa: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2829;

    // 0x1406b6218: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2883;

    // 0x1406b6236: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7067356ee2516e3f;

    // 0x1406b6239: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1406b624a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7067356ee2516e40;

    // 0x1406b627e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x112a6b90ad1b84f2;

    // 0x1406b62ab: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x1406b62d3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2827;

    // 0x1406b62e0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x59;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x34;
    *(uint8_t*)0x7fff001fecf4 = 0xb8;
    *(uint8_t*)0x7fff001fecf3 = 0x1f;
    *(uint8_t*)0x7fff001fecf2 = 0x84;
    *(uint8_t*)0x7fff001fecf1 = 0xd8;
    *(uint64_t*)0x7fff001fecf0 = v3108;

    // 0x1406b63b1: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3308;

    // 0x1406b63bb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b63cf: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xcd;
    *(uint8_t*)0x7fff001fece6 = 0xd3;
    *(uint8_t*)0x7fff001fece5 = 0x37;
    *(uint8_t*)0x7fff001fece4 = 0xc2;
    *(uint8_t*)0x7fff001fece3 = 0x31;
    *(uint8_t*)0x7fff001fece2 = 0x54;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3383;

    // 0x1406b63e2: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3401;

    // 0x1406b6440: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xcd;
    *(uint8_t*)0x7fff001fed06 = 0xd3;
    *(uint8_t*)0x7fff001fed05 = 0x37;
    *(uint8_t*)0x7fff001fed04 = 0xc2;
    *(uint8_t*)0x7fff001fed03 = 0x31;
    *(uint8_t*)0x7fff001fed02 = 0x54;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3521;

    // 0x1406b64f8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3167;

    // 0x1406b656f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb7ea735a4ada5198;

    // 0x1406b657d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1406b65ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3954;

    // 0x1406b661a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t347;
    *(uint8_t*)0x7fff001fed16 = t348;
    *(uint8_t*)0x7fff001fed15 = t349;
    *(uint8_t*)0x7fff001fed14 = t350;
    *(uint8_t*)0x7fff001fed13 = t351;
    *(uint8_t*)0x7fff001fed12 = t352;
    *(uint8_t*)0x7fff001fed11 = t353;
    *(uint64_t*)0x7fff001fed10 = v4083;

    // 0x1406b663b: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v3916;

    // 0x1406b6667: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t361;
    *(uint8_t*)0x7fff001fed0e = t362;
    *(uint8_t*)0x7fff001fed0d = t363;
    *(uint8_t*)0x7fff001fed0c = t364;
    *(uint8_t*)0x7fff001fed0b = t365;
    *(uint8_t*)0x7fff001fed0a = t366;
    *(uint8_t*)0x7fff001fed09 = t367;
    *(uint64_t*)0x7fff001fed08 = v4176;

    // 0x1406b6688: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t368;
    *(uint8_t*)0x7fff001fed1e = t369;
    *(uint8_t*)0x7fff001fed1d = t370;
    *(uint8_t*)0x7fff001fed1c = t371;
    *(uint8_t*)0x7fff001fed1b = t372;
    *(uint8_t*)0x7fff001fed1a = t373;
    *(uint8_t*)0x7fff001fed19 = t374;
    *(uint64_t*)0x7fff001fed18 = v4216;

    // 0x1406b6693: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x98;
    *(uint8_t*)0x7fff001fedee = 0xf5;
    *(uint8_t*)0x7fff001feded = 0x58;
    *(uint8_t*)0x7fff001fedec = 0xac;
    *(uint8_t*)0x7fff001fedeb = 0xc4;
    *(uint8_t*)0x7fff001fedea = 0xb4;
    *(uint8_t*)0x7fff001fede9 = 0x6;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1406b669c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x68;

    // 0x1406b66a4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4266;

    // 0x1406b66f3: and r11d, r13d
    *(bytes<0>*)<sym> = t375;

    // 0x1406b66f6: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t376;
    *(uint8_t*)0x7fff001fed9e = t377;
    *(uint8_t*)0x7fff001fed9d = t378;
    *(uint8_t*)0x7fff001fed9c = t379;
    *(uint8_t*)0x7fff001fed9b = t380;
    *(uint8_t*)0x7fff001fed9a = t381;
    *(uint8_t*)0x7fff001fed99 = t382;
    *(uint64_t*)0x7fff001fed98 = v4366;

    // 0x1406b6707: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t383;
    *(uint8_t*)0x7fff001fecfe = t384;
    *(uint8_t*)0x7fff001fecfd = t385;
    *(uint8_t*)0x7fff001fecfc = t386;
    *(uint8_t*)0x7fff001fecfb = t387;
    *(uint8_t*)0x7fff001fecfa = t388;
    *(uint8_t*)0x7fff001fecf9 = t389;
    *(uint64_t*)0x7fff001fecf8 = v4395;

    // 0x1406b6834: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4737;

    // 0x1406b686e: and r12d, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x1406b6975: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t391;
    *(uint8_t*)0x7fff001fed2e = t392;
    *(uint8_t*)0x7fff001fed2d = t393;
    *(uint8_t*)0x7fff001fed2c = t394;
    *(uint8_t*)0x7fff001fed2b = t395;
    *(uint8_t*)0x7fff001fed2a = t396;
    *(uint8_t*)0x7fff001fed29 = t397;
    *(uint64_t*)0x7fff001fed28 = v4811;

    // 0x1406b699e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5167;

    // 0x1406b6a06: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x6e;
    *(uint8_t*)0x7fff001fed26 = 0xbc;
    *(uint8_t*)0x7fff001fed25 = 0xc5;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0xfe;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint64_t*)0x7fff001fed20 = v5306;

    // 0x1406b6a2a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t398;
    *(uint8_t*)0x7fff001fedb6 = t399;
    *(uint8_t*)0x7fff001fedb5 = t400;
    *(uint8_t*)0x7fff001fedb4 = t401;
    *(uint8_t*)0x7fff001fedb3 = t402;
    *(uint8_t*)0x7fff001fedb2 = t403;
    *(uint8_t*)0x7fff001fedb1 = t404;
    *(uint64_t*)0x7fff001fedb0 = v5351;

    // 0x1406b6a75: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x4c;
    *(uint8_t*)0x7fff001fed3e = 0x8f;
    *(uint8_t*)0x7fff001fed3d = 0x58;
    *(uint8_t*)0x7fff001fed3c = 0x90;
    *(uint8_t*)0x7fff001fed3b = 0xb8;
    *(uint8_t*)0x7fff001fed3a = 0x3;
    *(uint8_t*)0x7fff001fed39 = 0x3a;
    *(uint64_t*)0x7fff001fed38 = v5415;

    // 0x1406b6aa3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t405;
    *(uint8_t*)0x7fff001fee1e = t406;
    *(uint8_t*)0x7fff001fee1d = t407;
    *(uint8_t*)0x7fff001fee1c = t408;
    *(uint8_t*)0x7fff001fee1b = t409;
    *(uint8_t*)0x7fff001fee1a = t410;
    *(uint8_t*)0x7fff001fee19 = t411;
    *(uint64_t*)0x7fff001fee18 = v5465;

    // 0x1406b6abb: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x56;
    *(uint8_t*)0x7fff001fed46 = 0xc0;
    *(uint8_t*)0x7fff001fed45 = 0xfa;
    *(uint8_t*)0x7fff001fed44 = 0x39;
    *(uint8_t*)0x7fff001fed43 = 0xf3;
    *(uint8_t*)0x7fff001fed42 = 0x54;
    *(uint8_t*)0x7fff001fed41 = 0xfa;
    *(uint64_t*)0x7fff001fed40 = v5387;

    // 0x1406b6adf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t412;
    *(uint8_t*)0x7fff001fed4e = t413;
    *(uint8_t*)0x7fff001fed4d = t414;
    *(uint8_t*)0x7fff001fed4c = t415;
    *(uint8_t*)0x7fff001fed4b = t416;
    *(uint8_t*)0x7fff001fed4a = t417;
    *(uint8_t*)0x7fff001fed49 = t418;
    *(uint64_t*)0x7fff001fed48 = v5543;

    // 0x1406b6afa: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v5586;

    // 0x1406b6b17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x7c;
    *(uint8_t*)0x7fff001fed36 = 0xb4;
    *(uint8_t*)0x7fff001fed35 = 0x57;
    *(uint8_t*)0x7fff001fed34 = 0xe7;
    *(uint8_t*)0x7fff001fed33 = 0x66;
    *(uint8_t*)0x7fff001fed32 = 0xaf;
    *(uint8_t*)0x7fff001fed31 = 0x49;
    *(uint64_t*)0x7fff001fed30 = v5636;

    // 0x1406b6b3f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5349;

    // 0x1406b6b4a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t426;
    *(uint8_t*)0x7fff001fed56 = t427;
    *(uint8_t*)0x7fff001fed55 = t428;
    *(uint8_t*)0x7fff001fed54 = t429;
    *(uint8_t*)0x7fff001fed53 = t430;
    *(uint8_t*)0x7fff001fed52 = t431;
    *(uint8_t*)0x7fff001fed51 = t432;
    *(uint64_t*)0x7fff001fed50 = v5718;

    // 0x1406b6b5e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v4445;

    // 0x1406b6ba3: and edi, 0x661bbca
    *(bytes<0>*)<sym> = t440;

    // 0x1406b6bae: cmp rcx, rsi
    *(bytes<0>*)<sym> = t441;

    // 0x1406b6bb4: or ebx, edi
    *(bytes<0>*)<sym> = t442;

    // 0x1406b6bb6: cmp rsi, rdx
    *(bytes<0>*)<sym> = t443;

    // 0x1406b6bb9: adc r8d, 0
    *(bytes<0>*)<sym> = t444;

    // 0x1406b6bbd: sub r8d, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x1406b6bc0: add r8d, 0x2330dde5
    *(bytes<0>*)<sym> = t446;

    // 0x1406b6bce: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t447;
    *(uint8_t*)0x7fff001fed5e = t448;
    *(uint8_t*)0x7fff001fed5d = t449;
    *(uint8_t*)0x7fff001fed5c = t450;
    *(uint8_t*)0x7fff001fed5b = t451;
    *(uint8_t*)0x7fff001fed5a = t452;
    *(uint8_t*)0x7fff001fed59 = t453;
    *(uint64_t*)0x7fff001fed58 = v5906;

    // 0x1406b6bd8: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t454;
    *(uint8_t*)0x7fff001fed66 = t455;
    *(uint8_t*)0x7fff001fed65 = t456;
    *(uint8_t*)0x7fff001fed64 = t457;
    *(uint8_t*)0x7fff001fed63 = t458;
    *(uint8_t*)0x7fff001fed62 = t459;
    *(uint8_t*)0x7fff001fed61 = t460;
    *(uint64_t*)0x7fff001fed60 = v5783;

    // 0x1406b6bf9: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5989;

    // 0x1406b6c06: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t461;
    *(uint8_t*)0x7fff001fedd6 = t462;
    *(uint8_t*)0x7fff001fedd5 = t463;
    *(uint8_t*)0x7fff001fedd4 = t464;
    *(uint8_t*)0x7fff001fedd3 = t465;
    *(uint8_t*)0x7fff001fedd2 = t466;
    *(uint8_t*)0x7fff001fedd1 = t467;
    *(uint64_t*)0x7fff001fedd0 = v6009;

    // 0x1406b6c11: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t468;
    *(uint8_t*)0x7fff001fed6e = t469;
    *(uint8_t*)0x7fff001fed6d = t470;
    *(uint8_t*)0x7fff001fed6c = t471;
    *(uint8_t*)0x7fff001fed6b = t472;
    *(uint8_t*)0x7fff001fed6a = t473;
    *(uint8_t*)0x7fff001fed69 = t474;
    *(uint64_t*)0x7fff001fed68 = v6031;

    // 0x1406b6c33: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6061;

    // 0x1406b6c68: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6134;

    // 0x1406b6cd3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6258;

    // 0x1406b6ce7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t475;
    *(uint8_t*)0x7fff001fede6 = t476;
    *(uint8_t*)0x7fff001fede5 = t477;
    *(uint8_t*)0x7fff001fede4 = t478;
    *(uint8_t*)0x7fff001fede3 = t479;
    *(uint8_t*)0x7fff001fede2 = t480;
    *(uint8_t*)0x7fff001fede1 = t481;
    *(uint64_t*)0x7fff001fede0 = v6290;

    // 0x1406b6cf2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
    *(uint64_t*)0x7fff001fee20 = v6305;

    // 0x1406b6d16: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t489;
    *(uint8_t*)0x7fff001fed7e = t490;
    *(uint8_t*)0x7fff001fed7d = t491;
    *(uint8_t*)0x7fff001fed7c = t492;
    *(uint8_t*)0x7fff001fed7b = t493;
    *(uint8_t*)0x7fff001fed7a = t494;
    *(uint8_t*)0x7fff001fed79 = t495;
    *(uint64_t*)0x7fff001fed78 = v6362;

    // 0x1406b6d20: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b6d55: cmp qword ptr [rbp - 0xa8], r12
    *(bytes<0>*)<sym> = v6134;

    // 0x1406b6d6a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6208;

    // 0x1406b6d7b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t496;
    *(uint8_t*)0x7fff001fedfe = t497;
    *(uint8_t*)0x7fff001fedfd = t498;
    *(uint8_t*)0x7fff001fedfc = t499;
    *(uint8_t*)0x7fff001fedfb = t500;
    *(uint8_t*)0x7fff001fedfa = t501;
    *(uint8_t*)0x7fff001fedf9 = t502;
    *(uint64_t*)0x7fff001fedf8 = v6518;

    // 0x1406b6d91: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecd7 = t503;
    *(uint8_t*)0x7fff001fecd6 = t504;
    *(uint8_t*)0x7fff001fecd5 = t505;
    *(uint8_t*)0x7fff001fecd4 = t506;
    *(uint8_t*)0x7fff001fecd3 = t507;
    *(uint8_t*)0x7fff001fecd2 = t508;
    *(uint8_t*)0x7fff001fecd1 = t509;
    *(uint64_t*)0x7fff001fecd0 = v6535;

    // 0x1406b6daf: cmp r13, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = v6276;

    // 0x1406b6dd0: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xcd;
    *(uint8_t*)0x7fff001ff00e = 0xd3;
    *(uint8_t*)0x7fff001ff00d = 0x37;
    *(uint8_t*)0x7fff001ff00c = 0xc2;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v6612;

    // 0x1406b6e35: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v6752;

    // 0x1406b6f2a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6844;

    // 0x1406b6f30: cmp rsi, r12
    *(bytes<0>*)<sym> = v6886;

    // 0x1406b6f54: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b6f67: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b7009: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v7333;

    // 0x1406b7014: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v7346;

    // 0x1406b7020: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v7359;

    // 0x1406b702c: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t538;
    *(uint8_t*)0x7fff001fee8e = t539;
    *(uint8_t*)0x7fff001fee8d = t540;
    *(uint8_t*)0x7fff001fee8c = t541;
    *(uint8_t*)0x7fff001fee8b = t542;
    *(uint8_t*)0x7fff001fee8a = t543;
    *(uint8_t*)0x7fff001fee89 = t544;
    *(uint64_t*)0x7fff001fee88 = v7372;

    // 0x1406b7035: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
    *(uint64_t*)0x7fff001fee90 = v7385;

    // 0x1406b703a: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t552;
    *(uint8_t*)0x7fff001feece = t553;
    *(uint8_t*)0x7fff001feecd = t554;
    *(uint8_t*)0x7fff001feecc = t555;
    *(uint8_t*)0x7fff001feecb = t556;
    *(uint8_t*)0x7fff001feeca = t557;
    *(uint8_t*)0x7fff001feec9 = t558;
    *(uint64_t*)0x7fff001feec8 = v6789;

    // 0x1406b7042: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t559;
    *(uint8_t*)0x7fff001fef36 = t560;
    *(uint8_t*)0x7fff001fef35 = t561;
    *(uint8_t*)0x7fff001fef34 = t562;
    *(uint8_t*)0x7fff001fef33 = t563;
    *(uint8_t*)0x7fff001fef32 = t564;
    *(uint8_t*)0x7fff001fef31 = t565;
    *(uint64_t*)0x7fff001fef30 = v7274;

    // 0x1406b7067: movzx ecx, cl
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x1406b7078: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t568;
    *(uint8_t*)0x7fff001fef3e = t569;
    *(uint8_t*)0x7fff001fef3d = t570;
    *(uint8_t*)0x7fff001fef3c = t571;
    *(uint8_t*)0x7fff001fef3b = t572;
    *(uint8_t*)0x7fff001fef3a = t573;
    *(uint8_t*)0x7fff001fef39 = t574;
    *(uint64_t*)0x7fff001fef38 = v7471;

    // 0x1406b709b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t575;
    *(uint8_t*)0x7fff001fef46 = t576;
    *(uint8_t*)0x7fff001fef45 = t577;
    *(uint8_t*)0x7fff001fef44 = t578;
    *(uint8_t*)0x7fff001fef43 = t579;
    *(uint8_t*)0x7fff001fef42 = t580;
    *(uint8_t*)0x7fff001fef41 = t581;
    *(uint64_t*)0x7fff001fef40 = v7508;

    // 0x1406b7125: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t582;
    *(uint8_t*)0x7fff001fef9e = t583;
    *(uint8_t*)0x7fff001fef9d = t584;
    *(uint8_t*)0x7fff001fef9c = t585;
    *(uint8_t*)0x7fff001fef9b = t586;
    *(uint8_t*)0x7fff001fef9a = t587;
    *(uint8_t*)0x7fff001fef99 = t588;
    *(uint64_t*)0x7fff001fef98 = v7653;

    // 0x1406b717b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v7802;

    // 0x1406b719b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v7831;

    // 0x14045b40c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14045b411;

    // 0x14045b419: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14045b41d;

    // 0xcdd337c23154b62c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t603;
    *(uint8_t*)0xcdd337c23154b62c = t603;

    // 0xcdd337c23154b62e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t604;
    *(uint8_t*)0xcdd337c23154b62c = t604;

    // 0xcdd337c23154b630: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t605;
    *(uint8_t*)0xcdd337c23154b62c = t605;

    // 0xcdd337c23154b632: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t606;
    *(uint8_t*)0xcdd337c23154b62c = t606;

    // 0xcdd337c23154b634: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t607;
    *(uint8_t*)0xcdd337c23154b62c = t607;

    // 0xcdd337c23154b636: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t608;
    *(uint8_t*)0xcdd337c23154b62c = t608;

    // 0xcdd337c23154b638: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t609;
    *(uint8_t*)0xcdd337c23154b62c = t609;

    // 0xcdd337c23154b63a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t610;
    *(uint8_t*)0xcdd337c23154b62c = t610;

    // 0xcdd337c23154b63c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t611;
    *(uint8_t*)0xcdd337c23154b62c = t611;

    // 0xcdd337c23154b63e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t612;
    *(uint8_t*)0xcdd337c23154b62c = t612;

    // 0xcdd337c23154b640: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t613;
    *(uint8_t*)0xcdd337c23154b62c = t613;

    // 0xcdd337c23154b642: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t614;
    *(uint8_t*)0xcdd337c23154b62c = t614;

    // 0xcdd337c23154b644: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t615;
    *(uint8_t*)0xcdd337c23154b62c = t615;

    // 0xcdd337c23154b646: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t616;
    *(uint8_t*)0xcdd337c23154b62c = t616;

    // 0xcdd337c23154b648: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t617;
    *(uint8_t*)0xcdd337c23154b62c = t617;

    // 0xcdd337c23154b64a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t618;
    *(uint8_t*)0xcdd337c23154b62c = t618;

    // 0xcdd337c23154b64c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t619;
    *(uint8_t*)0xcdd337c23154b62c = t619;

    // 0xcdd337c23154b64e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t620;
    *(uint8_t*)0xcdd337c23154b62c = t620;

    // 0xcdd337c23154b650: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t621;
    *(uint8_t*)0xcdd337c23154b62c = t621;

    // 0xcdd337c23154b652: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t622;
    *(uint8_t*)0xcdd337c23154b62c = t622;

    // 0xcdd337c23154b654: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t623;
    *(uint8_t*)0xcdd337c23154b62c = t623;

    // 0xcdd337c23154b656: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t624;
    *(uint8_t*)0xcdd337c23154b62c = t624;

    // 0xcdd337c23154b658: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t625;
    *(uint8_t*)0xcdd337c23154b62c = t625;

    // 0xcdd337c23154b65a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t626;
    *(uint8_t*)0xcdd337c23154b62c = t626;

    // 0xcdd337c23154b65c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t627;
    *(uint8_t*)0xcdd337c23154b62c = t627;

    // 0xcdd337c23154b65e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t628;
    *(uint8_t*)0xcdd337c23154b62c = t628;

    // 0xcdd337c23154b660: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t629;
    *(uint8_t*)0xcdd337c23154b62c = t629;

    // 0xcdd337c23154b662: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t630;
    *(uint8_t*)0xcdd337c23154b62c = t630;

    // 0xcdd337c23154b664: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t631;
    *(uint8_t*)0xcdd337c23154b62c = t631;

    // 0xcdd337c23154b666: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t632;
    *(uint8_t*)0xcdd337c23154b62c = t632;

    // 0xcdd337c23154b668: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t633;
    *(uint8_t*)0xcdd337c23154b62c = t633;

    // 0xcdd337c23154b66a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t634;
    *(uint8_t*)0xcdd337c23154b62c = t634;

    // 0xcdd337c23154b66c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t635;
    *(uint8_t*)0xcdd337c23154b62c = t635;

    // 0xcdd337c23154b66e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t636;
    *(uint8_t*)0xcdd337c23154b62c = t636;

    // 0xcdd337c23154b670: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t637;
    *(uint8_t*)0xcdd337c23154b62c = t637;

    // 0xcdd337c23154b672: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t638;
    *(uint8_t*)0xcdd337c23154b62c = t638;

    // 0xcdd337c23154b674: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t639;
    *(uint8_t*)0xcdd337c23154b62c = t639;

    // 0xcdd337c23154b676: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t640;
    *(uint8_t*)0xcdd337c23154b62c = t640;

    // 0xcdd337c23154b678: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t641;
    *(uint8_t*)0xcdd337c23154b62c = t641;

    // 0xcdd337c23154b67a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t642;
    *(uint8_t*)0xcdd337c23154b62c = t642;

    // 0xcdd337c23154b67c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t643;
    *(uint8_t*)0xcdd337c23154b62c = t643;

    // 0xcdd337c23154b67e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t644;
    *(uint8_t*)0xcdd337c23154b62c = t644;

    // 0xcdd337c23154b680: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t645;
    *(uint8_t*)0xcdd337c23154b62c = t645;
```
