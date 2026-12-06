# Devirtualized pseudocode — chain bdll_1803f6342

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f6342` |
| seed | `0xbffb4a4fa4290153` |
| insns_emulated | `1221` |
| expected_insns | `768` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1074 |
| raw mem_writes | 1234 |
| stmts after lifting | 2308 |
| constant-only writes before fold | 1448 |
| constant-only writes after fold  | 1448 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 898 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xf7885a7a6643b9a8
   r13 = 0xfdb084af30ecdd60
   rsp = 0x7fff001fee80
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3257 * v2055)
    t2 = zext<?>(v3279)
    t3 = zext<?>(v3282)
    t4 = zext<?>(v3290)
    t5 = zext<?>(v3293)
    t6 = (v3303 >> 0x16)
    t7 = (v3338 >> 0x16)
    t8 = zext<?>(v3347)
    t9 = zext<?>(v3350)
   t10 = concat(0x0, (((~(v3367) & ~(v3371)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3375)
   t12 = zext<?>(v3378)
   t13 = (v3379 << 0x16)
   t14 = (v3294 | v3389)
   t15 = zext<?>(v3403)
   t16 = (v3411 >> 0x2c)
   t17 = (v3265 >> 0x2c)
   t18 = zext<?>(v3438)
   t19 = concat(0x0, (((~(v3456) & ~(v3460)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3476 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3480)
   t22 = zext<?>(v3488)
   t23 = zext<?>(v3496)
   t24 = (v3497 << 0x2c)
   t25 = (v3396 & v3512)
   t26 = (v3514 | v3505)
   t27 = (v3530 ^ v3528)
   t28 = (v3532 * v3528)
   t29 = (v3543 >> 0x3c)
   t30 = (v3552 >> 0x20)
   t31 = (v3554 >> (zext<64>(extract<7:0>(v3545)) & 0x3f))
   t32 = (v3570 ^ v3568)
   t33 = (v3572 * v3568)
   t34 = (v3583 >> 0x3c)
   t35 = (v3592 >> 0x20)
   t36 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t37 = (v3561 ^ v3539)
   t38 = (v3608 * v3528)
   t39 = (v3601 ^ v3579)
   t40 = (v3619 * v3568)
   t41 = (v3626 ^ v3615)
   t42 = (v3698 + v3650)
   t43 = (v3936 ^ v3934)
   t44 = (v3938 * v3934)
   t45 = (v3949 >> 0x3c)
   t46 = (v3958 >> 0x20)
   t47 = (v3960 >> (zext<64>(extract<7:0>(v3951)) & 0x3f))
   t48 = (v3967 ^ v3945)
   t49 = (v3974 * v3934)
   t50 = (v3981 ^ v3615)
   t51 = concat(0x782339e1d715d2, ((v4007 == 1) ? 0x1 : 0x0))
   t52 = (v4013 ^ v4011)
   t53 = (v4015 * v4011)
   t54 = (v4026 >> 0x3c)
   t55 = (v4035 >> 0x20)
   t56 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t57 = (v4044 ^ v4022)
   t58 = (v4058 * v4011)
   t59 = (v4065 ^ v3615)
   t60 = concat(0x0, ((v4084 == 1) ? 0x1 : 0x0))
   t61 = (v4090 ^ v4088)
   t62 = (v4092 * v4088)
   t63 = (v4103 >> 0x3c)
   t64 = (v4112 >> 0x20)
   t65 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t66 = (v4121 ^ v4099)
   t67 = (v4128 * v4088)
   t68 = (v4135 ^ v3615)
   t69 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t70 = (v4216 ^ v4214)
   t71 = (v4218 * v4214)
   t72 = (v4229 >> 0x3c)
   t73 = (v4238 >> 0x20)
   t74 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t75 = (v4247 ^ v4225)
   t76 = (v4254 * v4214)
   t77 = (v4267 ^ v4265)
   t78 = (v4269 * v4265)
   t79 = (v4280 >> 0x3c)
   t80 = (v4289 >> 0x20)
   t81 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t82 = (v4298 ^ v4276)
   t83 = (v4305 * v4265)
   t84 = (v4312 ^ v4261)
   t85 = (v4323 ^ v4316)
   t86 = (v4334 ^ v4332)
   t87 = (v4336 * v4332)
   t88 = (v4347 >> 0x3c)
   t89 = (v4356 >> 0x20)
   t90 = (v4358 >> (zext<64>(extract<7:0>(v4349)) & 0x3f))
   t91 = (v4365 ^ v4343)
   t92 = (v4372 * v4332)
   t93 = (v4379 ^ v4261)
   t94 = (v4392 ^ v4390)
   t95 = (v4405 * v4390)
   t96 = (v4416 >> 0x3c)
   t97 = (v4425 >> 0x20)
   t98 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t99 = (v4441 ^ v4383)
  t100 = (v4443 | v4325)
  t101 = (v4434 ^ v4412)
  t102 = (v4457 * v4390)
  t103 = (v4464 ^ v4261)
  t104 = (v4475 ^ v4468)
  t105 = (v4477 | v4450)
  t106 = concat(0x0, ((v4544 == 1) ? 0x1 : 0x0))
  t107 = (v4568 ^ v4566)
  t108 = (v4570 * v4566)
  t109 = (v4581 >> 0x3c)
  t110 = (v4592 >> 0x20)
  t111 = (v4594 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
  t112 = (v4601 ^ v4577)
  t113 = (v4608 * v4566)
  t114 = (v4615 ^ v4261)
  t115 = (v4663 + v4655)
  t116 = (v4745 ^ v4741)
  t117 = (v4747 * v4741)
  t118 = (v4758 >> 0x3c)
  t119 = (v4767 >> 0x20)
  t120 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
  t121 = (v4776 ^ v4754)
  t122 = (v4793 * v4741)
  t123 = (v4806 ^ v4804)
  t124 = (v4808 * v4804)
  t125 = (v4819 >> 0x3c)
  t126 = (v4828 >> 0x20)
  t127 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
  t128 = (v4837 ^ v4815)
  t129 = (v4844 * v4804)
  t130 = (v4851 ^ v4800)
  t131 = (v4864 ^ v4862)
  t132 = (v4866 * v4862)
  t133 = (v4877 >> 0x3c)
  t134 = (v4886 >> 0x20)
  t135 = (v4888 >> (zext<64>(extract<7:0>(v4879)) & 0x3f))
  t136 = (v4902 ^ v4855)
  t137 = (v4895 ^ v4873)
  t138 = (v4911 * v4862)
  t139 = (v4918 ^ v4800)
  t140 = (v4929 ^ v4922)
  t141 = (v4931 | v4904)
  t142 = (v4947 ^ v4945)
  t143 = (v4949 * v4945)
  t144 = (v4960 >> 0x3c)
  t145 = (v4969 >> 0x20)
  t146 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
  t147 = (v4978 ^ v4956)
  t148 = (v4985 * v4945)
  t149 = (v4992 ^ v4800)
  t150 = (v5003 ^ v4996)
  t151 = (v5005 | v4938)
  t152 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
  t153 = (v5078 ^ v5076)
  t154 = (v5080 * v5076)
  t155 = (v5091 >> 0x3c)
  t156 = (v5100 >> 0x20)
  t157 = (v5102 >> (zext<64>(extract<7:0>(v5093)) & 0x3f))
  t158 = (v5109 ^ v5087)
  t159 = (v5116 * v5076)
  t160 = (v5123 ^ v4800)
  t161 = (v5176 + v5168)
  t162 = zext<?>(v5266)
  t163 = zext<?>(v5271)
  t164 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5298)
  t166 = (v5301 << 0x16)
  t167 = (v5272 | v5303)
  t168 = concat(0x0, ((v5329 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v5333)
  t170 = zext<?>(v5343)
  t171 = (v5344 << 0x2c)
  t172 = (v5310 & v5359)
  t173 = (v5361 | v5352)
  t174 = (v5375 * v5368)
  t175 = (v5383 ^ v5381)
  t176 = (v5385 * v5381)
  t177 = (v5396 >> 0x3c)
  t178 = (v5405 >> 0x20)
  t179 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
  t180 = (v5414 ^ v5392)
  t181 = (v3521 ^ v5428)
  t182 = (v5430 * v5428)
  t183 = (v5441 >> 0x3c)
  t184 = (v5450 >> 0x20)
  t185 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
  t186 = (v5421 * v5381)
  t187 = (v5459 ^ v5437)
  t188 = (v5470 * v5428)
  t189 = (v5477 ^ v5466)
  t190 = (v5488 ^ v5481)
  t191 = (v5497 + v5490)
  t192 = (v5377 - v4743)
  t193 = zext<?>(v5523)
  t194 = zext<?>(v5534)
  t195 = zext<?>(v5539)
  t196 = zext<?>(v5547)
  t197 = (v5555 >> 0x16)
  t198 = zext<?>(v5564)
  t199 = zext<?>(v5567)
  t200 = concat(0x0, (((~(v5586) & ~(v5590)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v5594)
  t202 = zext<?>(v5603)
  t203 = zext<?>(v5612)
  t204 = (v5604 << 0x16)
  t205 = (v5548 | v5620)
  t206 = (v5499 >> 0x2c)
  t207 = zext<?>(v5641)
  t208 = concat(0x0, (((~(v5659) & ~(v5663)) == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((v5679 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v5683)
  t211 = zext<?>(v5691)
  t212 = zext<?>(v5699)
  t213 = (v5627 & v5708)
  t214 = (v5700 << 0x2c)
  t215 = (v5710 | v5717)
  t216 = (v5731 * v5724)
  t217 = (v5733 - v5526)
  t218 = (v5846 - v5872)
  t219 = (v5926 + v5918)
  t220 = (v5918 + v2247)
  t221 = (v5844 - v6092)
  t222 = (v6152 + v3630)
  t223 = (v6311 + v6303)
  t224 = (v6372 + v4619)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2247)
  t282 = extract<55:48>(v2247)
  t283 = extract<47:40>(v2247)
  t284 = extract<39:32>(v2247)
  t285 = extract<31:24>(v2247)
  t286 = extract<23:16>(v2247)
  t287 = extract<15:8>(v2247)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<31:0>(v3265)
  t310 = (v3279 & 0x3fffff)
  t311 = extract<31:0>((v3265 + v3208))
  t312 = (v3290 & 0x3fffff)
  t313 = extract<63:56>(v3208)
  t314 = extract<55:48>(v3208)
  t315 = extract<47:40>(v3208)
  t316 = extract<39:32>(v3208)
  t317 = extract<31:24>(v3208)
  t318 = extract<23:16>(v3208)
  t319 = extract<15:8>(v3208)
  t320 = extract<63:56>(v3318)
  t321 = extract<55:48>(v3318)
  t322 = extract<47:40>(v3318)
  t323 = extract<39:32>(v3318)
  t324 = extract<31:24>(v3318)
  t325 = extract<23:16>(v3318)
  t326 = extract<15:8>(v3318)
  t327 = extract<31:0>(v3340)
  t328 = (v3347 & 0x3fffff)
  t329 = (v3282 - v3293)
  t330 = extract<31:0>((v3373 + v3325))
  t331 = (extract<31:0>(v3340) + v3375)
  t332 = (v3378 & 0x3fffff)
  t333 = extract<63:56>(v3413)
  t334 = extract<55:48>(v3413)
  t335 = extract<47:40>(v3413)
  t336 = extract<39:32>(v3413)
  t337 = extract<31:24>(v3413)
  t338 = extract<23:16>(v3413)
  t339 = extract<15:8>(v3413)
  t340 = (extract<31:0>(v3431) + extract<31:0>(v3413))
  t341 = (v3350 - v3403)
  t342 = (v3375 & 0x3fffff)
  t343 = (extract<31:0>(v3478) & extract<31:0>(v3373))
  t344 = (v3480 | extract<31:0>(v3462))
  t345 = (v3488 + v3438)
  t346 = extract<63:56>(v3630)
  t347 = extract<55:48>(v3630)
  t348 = extract<47:40>(v3630)
  t349 = extract<39:32>(v3630)
  t350 = extract<31:24>(v3630)
  t351 = extract<23:16>(v3630)
  t352 = extract<15:8>(v3630)
  t353 = (v3992 - v3999)
  t354 = (v4069 - v4076)
  t355 = (v4139 - v4153)
  t356 = extract<63:56>(v4212)
  t357 = extract<55:48>(v4212)
  t358 = extract<47:40>(v4212)
  t359 = extract<39:32>(v4212)
  t360 = extract<31:24>(v4212)
  t361 = extract<23:16>(v4212)
  t362 = extract<15:8>(v4212)
  t363 = extract<63:56>(v4619)
  t364 = extract<55:48>(v4619)
  t365 = extract<47:40>(v4619)
  t366 = extract<39:32>(v4619)
  t367 = extract<31:24>(v4619)
  t368 = extract<23:16>(v4619)
  t369 = extract<15:8>(v4619)
  t370 = extract<31:0>((v4743 + v5264))
  t371 = (v5266 & 0x3fffff)
  t372 = (v5271 - 0x110)
  t373 = extract<31:0>((v5294 + v5296))
  t374 = (v5298 & 0x3fffff)
  t375 = (extract<31:0>(v5331) & extract<31:0>(v5294))
  t376 = (v5333 + extract<31:0>(v5341))
  t377 = extract<31:0>((v5499 + v5507))
  t378 = extract<31:0>(v5499)
  t379 = (v5534 & 0x3fffff)
  t380 = (v5523 & 0x3fffff)
  t381 = extract<31:0>(v5557)
  t382 = (v5564 & 0x3fffff)
  t383 = (v5539 - v5547)
  t384 = (extract<31:0>(v5296) + extract<31:0>(v5592))
  t385 = (extract<31:0>(v5557) + v5594)
  t386 = (0x3fffff & v5603)
  t387 = (extract<31:0>(v5634) + extract<31:0>(v5341))
  t388 = (v5567 - v5612)
  t389 = (v5594 & 0x3fffff)
  t390 = (extract<31:0>(v5681) & extract<31:0>(v5592))
  t391 = (v5683 | extract<31:0>(v5665))
  t392 = (v5691 + v5641)
  t393 = extract<63:56>(v5831)
  t394 = extract<55:48>(v5831)
  t395 = extract<47:40>(v5831)
  t396 = extract<39:32>(v5831)
  t397 = extract<31:24>(v5831)
  t398 = extract<23:16>(v5831)
  t399 = extract<15:8>(v5831)
  t400 = extract<63:56>(v5810)
  t401 = extract<55:48>(v5810)
  t402 = extract<47:40>(v5810)
  t403 = extract<39:32>(v5810)
  t404 = extract<31:24>(v5810)
  t405 = extract<23:16>(v5810)
  t406 = extract<15:8>(v5810)
  t407 = extract<63:56>(v5886)
  t408 = extract<55:48>(v5886)
  t409 = extract<47:40>(v5886)
  t410 = extract<39:32>(v5886)
  t411 = extract<31:24>(v5886)
  t412 = extract<23:16>(v5886)
  t413 = extract<15:8>(v5886)
  t414 = extract<63:56>(v6106)
  t415 = extract<55:48>(v6106)
  t416 = extract<47:40>(v6106)
  t417 = extract<39:32>(v6106)
  t418 = extract<31:24>(v6106)
  t419 = extract<23:16>(v6106)
  t420 = extract<15:8>(v6106)
  t421 = extract<63:56>(v6088)
  t422 = extract<55:48>(v6088)
  t423 = extract<47:40>(v6088)
  t424 = extract<39:32>(v6088)
  t425 = extract<31:24>(v6088)
  t426 = extract<23:16>(v6088)
  t427 = extract<15:8>(v6088)
  t428 = extract<63:56>(v6565)
  t429 = extract<55:48>(v6565)
  t430 = extract<47:40>(v6565)
  t431 = extract<39:32>(v6565)
  t432 = extract<31:24>(v6565)
  t433 = extract<23:16>(v6565)
  t434 = extract<15:8>(v6565)
  t435 = extract<63:56>(v6569)
  t436 = extract<55:48>(v6569)
  t437 = extract<47:40>(v6569)
  t438 = extract<39:32>(v6569)
  t439 = extract<31:24>(v6569)
  t440 = extract<23:16>(v6569)
  t441 = extract<15:8>(v6569)
  t442 = extract<63:56>(v6589)
  t443 = extract<55:48>(v6589)
  t444 = extract<47:40>(v6589)
  t445 = extract<39:32>(v6589)
  t446 = extract<31:24>(v6589)
  t447 = extract<23:16>(v6589)
  t448 = extract<15:8>(v6589)
  t449 = extract<63:56>(v6585)
  t450 = extract<55:48>(v6585)
  t451 = extract<47:40>(v6585)
  t452 = extract<39:32>(v6585)
  t453 = extract<31:24>(v6585)
  t454 = extract<23:16>(v6585)
  t455 = extract<15:8>(v6585)
  t456 = extract<63:56>(v6543)
  t457 = extract<55:48>(v6543)
  t458 = extract<47:40>(v6543)
  t459 = extract<39:32>(v6543)
  t460 = extract<31:24>(v6543)
  t461 = extract<23:16>(v6543)
  t462 = extract<15:8>(v6543)
  t463 = extract<63:56>(v6599)
  t464 = extract<55:48>(v6599)
  t465 = extract<47:40>(v6599)
  t466 = extract<39:32>(v6599)
  t467 = extract<31:24>(v6599)
  t468 = extract<23:16>(v6599)
  t469 = extract<15:8>(v6599)
  t470 = extract<63:56>(v6577)
  t471 = extract<55:48>(v6577)
  t472 = extract<47:40>(v6577)
  t473 = extract<39:32>(v6577)
  t474 = extract<31:24>(v6577)
  t475 = extract<23:16>(v6577)
  t476 = extract<15:8>(v6577)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808dc9c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807539a6: mov r13, r12
    r13 = v2673;

    // 0x1807539a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807539bb: mov r8, rax
    r8 = v2792;

    // 0x1807539be: xor r8, rsi
    r8 = v2794;

    // 0x1807539c5: mov rcx, r8
    rcx = v2805;

    // 0x1807539cc: mov rdi, r8
    rdi = v2805;

    // 0x1807539e0: mov r10, rax
    r10 = v2792;

    // 0x1807539e3: xor r10, r9
    r10 = v2834;

    // 0x1807539ea: mov rcx, r10
    rcx = v2845;

    // 0x1807539f1: mov rdx, r10
    rdx = v2845;

    // 0x180753a23: mov r8, rax
    r8 = v2792;

    // 0x180753a26: xor r8, rdi
    r8 = v2913;

    // 0x180753a2d: mov rcx, r8
    rcx = v2924;

    // 0x180753a34: mov r9, r8
    r9 = v2924;

    // 0x180753a5f: mov r9, rax
    r9 = v2792;

    // 0x180753a62: xor r9, rdi
    r9 = v2980;

    // 0x180753a69: mov rcx, r9
    rcx = v2991;

    // 0x180753a70: mov r10, r9
    r10 = v2991;

    // 0x180753aa4: mov r9, rax
    r9 = v2792;

    // 0x180753aa7: xor r9, r8
    r9 = v3063;

    // 0x180753aae: mov rcx, r9
    rcx = v3074;

    // 0x180753ab5: mov r10, r9
    r10 = v3074;

    // 0x180753abf: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180753b1d: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x180753b36: sub r14, rsi
    r14 = v3230;

    // 0x180753b4a: mov r8, r11
    r8 = v3103;

    // 0x180753b5a: imul rcx, qword ptr [r12 + 0xa0]
    rcx = t1;

    // 0x180753b63: add r14, rsi
    r14 = v3155;

    // 0x180753b6b: mov edi, ecx
    rdi = t2;

    // 0x180753b6d: and edi, esi
    rdi = t3;

    // 0x180753b6f: lea ebp, [rcx + r9]
    rbp = t4;

    // 0x180753b73: and ebp, esi
    rbp = t5;

    // 0x180753b7b: mov rsi, r9
    rsi = v3208;

    // 0x180753b7e: mov r15, r9
    r15 = v3208;

    // 0x180753b86: shr rsi, 0x16
    rsi = t6;

    // 0x180753b8a: mov r10, rsi
    r10 = v3318;

    // 0x180753b92: mov r9, rcx
    r9 = v3265;

    // 0x180753b95: shr r9, 0x16
    r9 = t7;

    // 0x180753b99: mov ebx, r9d
    rbx = t8;

    // 0x180753b9c: and ebx, r11d
    rbx = t9;

    // 0x180753ba3: seta sil
    rsi = t10;

    // 0x180753ba7: lea edi, [rsi + r10]
    rdi = t11;

    // 0x180753bab: add r9d, edi
    r9 = t12;

    // 0x180753bae: mov r10d, r9d
    r10 = t12;

    // 0x180753bb1: shl r9, 0x16
    r9 = t13;

    // 0x180753bb5: or rbp, r9
    rbp = t14;

    // 0x180753bb8: and r10d, r11d
    r10 = t15;

    // 0x180753bbb: mov r9, r15
    r9 = v3305;

    // 0x180753bbe: shr r9, 0x2c
    r9 = t16;

    // 0x180753bc7: shr rcx, 0x2c
    rcx = t17;

    // 0x180753bcb: add ecx, r9d
    rcx = t18;

    // 0x180753bd4: seta r9b
    r9 = t19;

    // 0x180753be1: sete r10b
    r10 = t20;

    // 0x180753be5: and r10d, esi
    r10 = t21;

    // 0x180753be8: or r10d, r9d
    r10 = t22;

    // 0x180753beb: add r10d, ecx
    r10 = t23;

    // 0x180753bee: shl r10, 0x2c
    r10 = t24;

    // 0x180753bfc: and rbp, rcx
    rbp = t25;

    // 0x180753bff: or rbp, r10
    rbp = t26;

    // 0x180753c0c: mov r9, rbp
    r9 = v3521;

    // 0x180753c0f: xor r9, rsi
    r9 = t27;

    // 0x180753c12: imul r9, rsi
    r9 = t28;

    // 0x180753c16: mov rcx, r9
    rcx = v3539;

    // 0x180753c19: shr rcx, 0x3c
    rcx = t29;

    // 0x180753c1d: mov rdi, r9
    rdi = v3539;

    // 0x180753c20: shr rdi, 0x20
    rdi = t30;

    // 0x180753c24: shr rdi, cl
    rdi = t31;

    // 0x180753c31: mov r11, rbp
    r11 = v3521;

    // 0x180753c34: xor r11, r10
    r11 = t32;

    // 0x180753c37: imul r11, r10
    r11 = t33;

    // 0x180753c3b: mov rcx, r11
    rcx = v3579;

    // 0x180753c3e: shr rcx, 0x3c
    rcx = t34;

    // 0x180753c42: mov rbx, r11
    rbx = v3579;

    // 0x180753c45: shr rbx, 0x20
    rbx = t35;

    // 0x180753c49: shr rbx, cl
    rbx = t36;

    // 0x180753c4c: xor rdi, r9
    rdi = t37;

    // 0x180753c4f: imul rdi, rsi
    rdi = t38;

    // 0x180753c53: xor rbx, r11
    rbx = t39;

    // 0x180753c56: imul rbx, r10
    rbx = t40;

    // 0x180753c5a: xor rbx, rdi
    rbx = t41;

    // 0x180753c62: mov r9, rbx
    r9 = v3630;

    // 0x180753c65: sub r9, r14
    r9 = v3648;

    // 0x180753c72: mov r11, rax
    r11 = v2792;

    // 0x180753c75: xor r11, r10
    r11 = v3658;

    // 0x180753c7c: mov rcx, r11
    rcx = v3669;

    // 0x180753c83: mov rsi, r11
    rsi = v3669;

    // 0x180753c97: add rbx, r9
    rbx = t42;

    // 0x180753cab: mov r10, rax
    r10 = v2792;

    // 0x180753cae: xor r10, r9
    r10 = v3719;

    // 0x180753cb5: mov rcx, r10
    rcx = v3730;

    // 0x180753cbc: mov r11, r10
    r11 = v3730;

    // 0x180753ce7: mov r11, rax
    r11 = v2792;

    // 0x180753cea: xor r11, r10
    r11 = v3786;

    // 0x180753cf1: mov rcx, r11
    rcx = v3797;

    // 0x180753cf8: mov r15, r11
    r15 = v3797;

    // 0x180753d23: xor rax, r11
    rax = v3853;

    // 0x180753d2a: mov rcx, rax
    rcx = v3862;

    // 0x180753d31: mov r15, rax
    r15 = v3862;

    // 0x180753d65: mov r9, rbp
    r9 = v3521;

    // 0x180753d68: xor r9, rsi
    r9 = t43;

    // 0x180753d6b: imul r9, rsi
    r9 = t44;

    // 0x180753d6f: mov rcx, r9
    rcx = v3945;

    // 0x180753d72: shr rcx, 0x3c
    rcx = t45;

    // 0x180753d76: mov r10, r9
    r10 = v3945;

    // 0x180753d79: shr r10, 0x20
    r10 = t46;

    // 0x180753d7d: shr r10, cl
    r10 = t47;

    // 0x180753d80: xor r10, r9
    r10 = t48;

    // 0x180753d83: imul r10, rsi
    r10 = t49;

    // 0x180753d89: xor r10, rdi
    r10 = t50;

    // 0x180753d99: sete al
    rax = t51;

    // 0x180753da6: mov r9, rbp
    r9 = v3521;

    // 0x180753da9: xor r9, rsi
    r9 = t52;

    // 0x180753dac: imul r9, rsi
    r9 = t53;

    // 0x180753db0: mov rcx, r9
    rcx = v4022;

    // 0x180753db3: shr rcx, 0x3c
    rcx = t54;

    // 0x180753db7: mov r10, r9
    r10 = v4022;

    // 0x180753dba: shr r10, 0x20
    r10 = t55;

    // 0x180753dbe: shr r10, cl
    r10 = t56;

    // 0x180753dc3: xor r10, r9
    r10 = t57;

    // 0x180753dc6: imul r10, rsi
    r10 = t58;

    // 0x180753dca: xor r10, rdi
    r10 = t59;

    // 0x180753dda: sete dl
    rdx = t60;

    // 0x180753de7: mov r9, rbp
    r9 = v3521;

    // 0x180753dea: xor r9, rsi
    r9 = t61;

    // 0x180753ded: imul r9, rsi
    r9 = t62;

    // 0x180753df1: mov rcx, r9
    rcx = v4099;

    // 0x180753df4: shr rcx, 0x3c
    rcx = t63;

    // 0x180753df8: mov r10, r9
    r10 = v4099;

    // 0x180753dfb: shr r10, 0x20
    r10 = t64;

    // 0x180753dff: shr r10, cl
    r10 = t65;

    // 0x180753e02: xor r10, r9
    r10 = t66;

    // 0x180753e05: imul r10, rsi
    r10 = t67;

    // 0x180753e09: xor r10, rdi
    r10 = t68;

    // 0x180753e20: sete cl
    rcx = t69;

    // 0x180753e43: mov r11, rcx
    r11 = v4208;

    // 0x180753e46: mov r12, qword ptr [r12 + 0x38]
    r12 = v2050;

    // 0x180753e55: mov rsi, r12
    rsi = v4212;

    // 0x180753e58: xor rsi, rdx
    rsi = t70;

    // 0x180753e5b: imul rsi, rdx
    rsi = t71;

    // 0x180753e5f: mov rcx, rsi
    rcx = v4225;

    // 0x180753e62: shr rcx, 0x3c
    rcx = t72;

    // 0x180753e66: mov rax, rsi
    rax = v4225;

    // 0x180753e69: shr rax, 0x20
    rax = t73;

    // 0x180753e6d: shr rax, cl
    rax = t74;

    // 0x180753e70: xor rax, rsi
    rax = t75;

    // 0x180753e73: imul rax, rdx
    rax = t76;

    // 0x180753e81: mov rsi, r12
    rsi = v4212;

    // 0x180753e84: xor rsi, rdx
    rsi = t77;

    // 0x180753e87: imul rsi, rdx
    rsi = t78;

    // 0x180753e8b: mov rcx, rsi
    rcx = v4276;

    // 0x180753e8e: shr rcx, 0x3c
    rcx = t79;

    // 0x180753e92: mov rdi, rsi
    rdi = v4276;

    // 0x180753e95: shr rdi, 0x20
    rdi = t80;

    // 0x180753e99: shr rdi, cl
    rdi = t81;

    // 0x180753e9c: xor rdi, rsi
    rdi = t82;

    // 0x180753e9f: imul rdi, rdx
    rdi = t83;

    // 0x180753ea3: xor rdi, rax
    rdi = t84;

    // 0x180753eb0: xor rdx, rdi
    rdx = t85;

    // 0x180753ebd: mov r9, r12
    r9 = v4212;

    // 0x180753ec0: xor r9, rdi
    r9 = t86;

    // 0x180753ec3: imul r9, rdi
    r9 = t87;

    // 0x180753ec7: mov rcx, r9
    rcx = v4343;

    // 0x180753eca: shr rcx, 0x3c
    rcx = t88;

    // 0x180753ece: mov rsi, r9
    rsi = v4343;

    // 0x180753ed1: shr rsi, 0x20
    rsi = t89;

    // 0x180753ed5: shr rsi, cl
    rsi = t90;

    // 0x180753ed8: xor rsi, r9
    rsi = t91;

    // 0x180753edb: imul rsi, rdi
    rsi = t92;

    // 0x180753edf: xor rsi, rax
    rsi = t93;

    // 0x180753eec: mov r9, r12
    r9 = v4212;

    // 0x180753ef4: xor r9, rdi
    r9 = t94;

    // 0x180753ef7: imul r9, rdi
    r9 = t95;

    // 0x180753efb: mov rcx, r9
    rcx = v4412;

    // 0x180753efe: shr rcx, 0x3c
    rcx = t96;

    // 0x180753f02: mov r10, r9
    r10 = v4412;

    // 0x180753f05: shr r10, 0x20
    r10 = t97;

    // 0x180753f09: shr r10, cl
    r10 = t98;

    // 0x180753f16: xor rcx, rsi
    rcx = t99;

    // 0x180753f19: or rcx, rdx
    rcx = t100;

    // 0x180753f1c: xor r10, r9
    r10 = t101;

    // 0x180753f1f: imul r10, rdi
    r10 = t102;

    // 0x180753f23: xor r10, rax
    r10 = t103;

    // 0x180753f30: xor rdx, r10
    rdx = t104;

    // 0x180753f36: mov r15, r8
    r15 = v3253;

    // 0x180753f4a: sub r10, rdi
    r10 = v4497;

    // 0x180753f5f: or rdx, rcx
    rdx = t105;

    // 0x180753f62: sete sil
    rsi = t106;

    // 0x180753f78: mov rsi, r12
    rsi = v4212;

    // 0x180753f7b: xor rsi, rdx
    rsi = t107;

    // 0x180753f7e: imul rsi, rdx
    rsi = t108;

    // 0x180753f82: mov rcx, rsi
    rcx = v4577;

    // 0x180753f85: shr rcx, 0x3c
    rcx = t109;

    // 0x180753f89: mov r12, r13
    r12 = v2790;

    // 0x180753f8c: mov r8, rsi
    r8 = v4577;

    // 0x180753f8f: shr r8, 0x20
    r8 = t110;

    // 0x180753f93: shr r8, cl
    r8 = t111;

    // 0x180753f96: xor r8, rsi
    r8 = t112;

    // 0x180753f99: imul r8, rdx
    r8 = t113;

    // 0x180753f9d: xor r8, rax
    r8 = t114;

    // 0x180753fa5: mov rax, r8
    rax = v4619;

    // 0x180753fa8: sub rax, r14
    rax = v4637;

    // 0x180753fab: sub rax, rbx
    rax = v4639;

    // 0x180753fae: sub rax, r10
    rax = v4647;

    // 0x180753fbb: add r9, rax
    r9 = t115;

    // 0x180753fd1: mov r11, r15
    r11 = v4486;

    // 0x180753fe9: sub rdi, rax
    rdi = v4507;

    // 0x180753ff6: mov r15, qword ptr [rsp + 0x50]
    r15 = v3208;

    // 0x180753ffb: mov rax, r15
    rax = v4743;

    // 0x180753ffe: xor rax, rsi
    rax = t116;

    // 0x180754001: imul rax, rsi
    rax = t117;

    // 0x180754005: mov rcx, rax
    rcx = v4754;

    // 0x180754008: shr rcx, 0x3c
    rcx = t118;

    // 0x18075400c: mov rdx, rax
    rdx = v4754;

    // 0x18075400f: shr rdx, 0x20
    rdx = t119;

    // 0x180754013: shr rdx, cl
    rdx = t120;

    // 0x180754020: add r8, rdi
    r8 = v4783;

    // 0x180754023: xor rdx, rax
    rdx = t121;

    // 0x180754026: imul rdx, rsi
    rdx = t122;

    // 0x180754034: mov rsi, r15
    rsi = v4743;

    // 0x180754037: xor rsi, rax
    rsi = t123;

    // 0x18075403a: imul rsi, rax
    rsi = t124;

    // 0x18075403e: mov rcx, rsi
    rcx = v4815;

    // 0x180754041: shr rcx, 0x3c
    rcx = t125;

    // 0x180754045: mov rdi, rsi
    rdi = v4815;

    // 0x180754048: shr rdi, 0x20
    rdi = t126;

    // 0x18075404c: shr rdi, cl
    rdi = t127;

    // 0x18075404f: xor rdi, rsi
    rdi = t128;

    // 0x180754052: imul rdi, rax
    rdi = t129;

    // 0x180754056: xor rdi, rdx
    rdi = t130;

    // 0x180754063: mov r13, r15
    r13 = v4743;

    // 0x180754066: xor r13, rax
    r13 = t131;

    // 0x180754069: imul r13, rax
    r13 = t132;

    // 0x18075406d: mov rcx, r13
    rcx = v4873;

    // 0x180754070: shr rcx, 0x3c
    rcx = t133;

    // 0x180754074: mov rsi, r13
    rsi = v4873;

    // 0x180754077: shr rsi, 0x20
    rsi = t134;

    // 0x18075407b: shr rsi, cl
    rsi = t135;

    // 0x180754088: xor rcx, rdi
    rcx = t136;

    // 0x18075408b: xor rsi, r13
    rsi = t137;

    // 0x18075408e: imul rsi, rax
    rsi = t138;

    // 0x180754092: xor rsi, rdx
    rsi = t139;

    // 0x18075409f: xor rdi, rsi
    rdi = t140;

    // 0x1807540a2: or rdi, rcx
    rdi = t141;

    // 0x1807540af: mov rsi, r15
    rsi = v4743;

    // 0x1807540b2: xor rsi, rax
    rsi = t142;

    // 0x1807540b5: imul rsi, rax
    rsi = t143;

    // 0x1807540b9: mov rcx, rsi
    rcx = v4956;

    // 0x1807540bc: shr rcx, 0x3c
    rcx = t144;

    // 0x1807540c0: mov r13, rsi
    r13 = v4956;

    // 0x1807540c3: shr r13, 0x20
    r13 = t145;

    // 0x1807540c7: shr r13, cl
    r13 = t146;

    // 0x1807540ca: xor r13, rsi
    r13 = t147;

    // 0x1807540cd: imul r13, rax
    r13 = t148;

    // 0x1807540d1: xor r13, rdx
    r13 = t149;

    // 0x1807540de: xor rax, r13
    rax = t150;

    // 0x1807540e4: mov rsi, qword ptr [rsp + 8]
    rsi = v4707;

    // 0x1807540fa: or rax, rdi
    rax = t151;

    // 0x1807540fd: sete cl
    rcx = t152;

    // 0x180754102: mov r11, rsi
    r11 = v5056;

    // 0x180754114: mov rsi, r15
    rsi = v4743;

    // 0x180754117: xor rsi, rax
    rsi = t153;

    // 0x18075411a: imul rsi, rax
    rsi = t154;

    // 0x18075411e: mov rcx, rsi
    rcx = v5087;

    // 0x180754121: shr rcx, 0x3c
    rcx = t155;

    // 0x180754125: mov rdi, rsi
    rdi = v5087;

    // 0x180754128: shr rdi, 0x20
    rdi = t156;

    // 0x18075412c: shr rdi, cl
    rdi = t157;

    // 0x18075412f: xor rdi, rsi
    rdi = t158;

    // 0x180754132: imul rdi, rax
    rdi = t159;

    // 0x180754136: xor rdi, rdx
    rdi = t160;

    // 0x180754139: mov rax, rdi
    rax = v5127;

    // 0x18075413c: sub rax, r14
    rax = v5134;

    // 0x18075413f: sub rax, rbx
    rax = v5136;

    // 0x180754142: sub rax, r10
    rax = v5144;

    // 0x180754145: sub rax, r9
    rax = v5152;

    // 0x180754148: sub rax, r8
    rax = v5160;

    // 0x180754155: add rcx, rax
    rcx = t161;

    // 0x180754158: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180754161: add r14, rax
    r14 = v5186;

    // 0x180754164: add r14, rbx
    r14 = v5199;

    // 0x180754167: add r14, qword ptr [rsp]
    r14 = v5207;

    // 0x18075416b: add r14, r8
    r14 = v5215;

    // 0x18075417f: add rax, rcx
    rax = v5233;

    // 0x18075418b: lea eax, [r15 + rcx]
    rax = t162;

    // 0x180754194: and eax, edx
    rax = t163;

    // 0x18075419a: setb dl
    rdx = t164;

    // 0x18075419d: mov r9, qword ptr [rsp + 0x18]
    r9 = v3318;

    // 0x1807541a2: lea ecx, [rdx + r9]
    rcx = t165;

    // 0x1807541a6: mov rsi, rcx
    rsi = v5299;

    // 0x1807541a9: shl rsi, 0x16
    rsi = t166;

    // 0x1807541ad: or rax, rsi
    rax = t167;

    // 0x1807541b8: sete sil
    rsi = t168;

    // 0x1807541bc: and esi, edx
    rsi = t169;

    // 0x1807541be: mov r11, qword ptr [rsp + 0x10]
    r11 = v3413;

    // 0x1807541c3: add esi, r11d
    rsi = t170;

    // 0x1807541c6: shl rsi, 0x2c
    rsi = t171;

    // 0x1807541d4: and rax, rcx
    rax = t172;

    // 0x1807541d7: or rax, rsi
    rax = t173;

    // 0x1807541e4: imul rdx, rax
    rdx = t174;

    // 0x1807541f2: mov rsi, rbp
    rsi = v3521;

    // 0x1807541f5: xor rsi, rax
    rsi = t175;

    // 0x1807541f8: imul rsi, rax
    rsi = t176;

    // 0x1807541fc: mov rcx, rsi
    rcx = v5392;

    // 0x1807541ff: shr rcx, 0x3c
    rcx = t177;

    // 0x180754203: mov r8, rsi
    r8 = v5392;

    // 0x180754206: shr r8, 0x20
    r8 = t178;

    // 0x18075420a: shr r8, cl
    r8 = t179;

    // 0x18075420d: xor r8, rsi
    r8 = t180;

    // 0x18075421a: xor rbp, rsi
    rbp = t181;

    // 0x18075421d: imul rbp, rsi
    rbp = t182;

    // 0x180754221: mov rcx, rbp
    rcx = v5437;

    // 0x180754224: shr rcx, 0x3c
    rcx = t183;

    // 0x180754228: mov r10, rbp
    r10 = v5437;

    // 0x18075422b: shr r10, 0x20
    r10 = t184;

    // 0x18075422f: shr r10, cl
    r10 = t185;

    // 0x180754232: imul r8, rax
    r8 = t186;

    // 0x180754236: xor r10, rbp
    r10 = t187;

    // 0x180754239: imul r10, rsi
    r10 = t188;

    // 0x18075423d: xor r10, r8
    r10 = t189;

    // 0x18075424a: xor rax, r10
    rax = t190;

    // 0x180754257: add rsi, rax
    rsi = t191;

    // 0x18075425a: mov r14, r15
    r14 = v4743;

    // 0x18075425d: sub rdx, r15
    rdx = t192;

    // 0x180754260: mov r15, qword ptr [rsp + 0x68]
    r15 = v3212;

    // 0x180754269: lea ecx, [rsi + r14]
    rcx = t193;

    // 0x18075426d: add r14, rdx
    r14 = v5507;

    // 0x180754270: mov ebx, esi
    rbx = t194;

    // 0x180754277: and ebx, eax
    rbx = t195;

    // 0x180754279: and ecx, eax
    rcx = t196;

    // 0x18075427b: mov r8, rsi
    r8 = v5499;

    // 0x18075427e: shr r8, 0x16
    r8 = t197;

    // 0x180754282: mov r10d, r8d
    r10 = t198;

    // 0x180754285: and r10d, eax
    r10 = t199;

    // 0x180754292: seta al
    rax = t200;

    // 0x180754295: add r9d, eax
    r9 = t201;

    // 0x180754298: add r8d, r9d
    r8 = t202;

    // 0x18075429b: and r13d, r8d
    r13 = t203;

    // 0x18075429e: shl r8, 0x16
    r8 = t204;

    // 0x1807542a2: or rcx, r8
    rcx = t205;

    // 0x1807542a5: shr rsi, 0x2c
    rsi = t206;

    // 0x1807542a9: add esi, r11d
    rsi = t207;

    // 0x1807542b1: seta bl
    rbx = t208;

    // 0x1807542be: sete r8b
    r8 = t209;

    // 0x1807542c2: and r8d, eax
    r8 = t210;

    // 0x1807542c5: or r8d, ebx
    r8 = t211;

    // 0x1807542c8: add r8d, esi
    r8 = t212;

    // 0x1807542d5: and rcx, rax
    rcx = t213;

    // 0x1807542d8: shl r8, 0x2c
    r8 = t214;

    // 0x1807542dc: or rcx, r8
    rcx = t215;

    // 0x1807542e9: imul rax, rcx
    rax = t216;

    // 0x1807542ed: sub rax, r14
    rax = t217;

    // 0x1807542f0: mov r9, qword ptr [rsp + 0x58]
    r9 = v4169;

    // 0x1807542f9: add r14, rax
    r14 = v5526;

    // 0x1807542fc: add rax, rdx
    rax = v5519;

    // 0x1807542ff: mov r11, qword ptr [rsp + 0x40]
    r11 = v4515;

    // 0x180754304: or r11, qword ptr [rsp + 0x28]
    r11 = v4548;

    // 0x180754309: mov rbp, qword ptr [rsp + 0x20]
    rbp = v5023;

    // 0x18075430e: mov rdx, rbp
    rdx = v5776;

    // 0x180754311: mov rsi, qword ptr [rsp + 8]
    rsi = v5056;

    // 0x180754316: or rdx, rsi
    rdx = v5780;

    // 0x180754319: mov rcx, r11
    rcx = v5769;

    // 0x18075431c: or rcx, rdx
    rcx = v5782;

    // 0x180754326: add rax, r14
    rax = v5751;

    // 0x180754329: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180754333: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180754340: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180754348: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180754350: mov rcx, qword ptr [rsp]
    rcx = v5245;

    // 0x18075435d: mov rax, qword ptr [rsp + 0x48]
    rax = v4212;

    // 0x180754362: sub r10, rax
    r10 = t218;

    // 0x180754369: add r10, rax
    r10 = v5872;

    // 0x18075437b: mov r13, qword ptr [rsp + 0x30]
    r13 = v4486;

    // 0x180754390: mov rbx, qword ptr [r12 + 0x78]
    rbx = v2048;

    // 0x180754395: add rbx, r10
    rbx = t219;

    // 0x180754398: mov r14, r11
    r14 = v5769;

    // 0x18075439b: or r14, r15
    r14 = v5517;

    // 0x18075439e: or r14, r9
    r14 = v5745;

    // 0x1807543a1: add r10, qword ptr [r12 + 0xf0]
    r10 = t220;

    // 0x1807543ad: sub r10, r14
    r10 = v5952;

    // 0x1807543b0: add r14, rax
    r14 = v5909;

    // 0x1807543c4: add rax, r10
    rax = v5982;

    // 0x1807543d6: mov r10, r13
    r10 = v5907;

    // 0x1807543e9: or r10, qword ptr [rsp + 0x78]
    r10 = v3176;

    // 0x1807543ee: or r10, rbp
    r10 = v6037;

    // 0x1807543f1: or r10, rsi
    r10 = v6044;

    // 0x1807543f4: or r10, r11
    r10 = v6051;

    // 0x1807543f7: or r10, r9
    r10 = v6058;

    // 0x180754404: imul rbx, r10
    rbx = v6072;

    // 0x180754415: imul r14, r8
    r14 = v5844;

    // 0x180754419: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5831;

    // 0x18075441e: sub r8, rcx
    r8 = t221;

    // 0x180754425: add r8, rcx
    r8 = v6092;

    // 0x180754442: imul rdx, r10
    rdx = v6136;

    // 0x18075445d: add rdx, qword ptr [rsp + 0x70]
    rdx = t222;

    // 0x180754466: mov rcx, qword ptr [rsp + 0x38]
    rcx = v5186;

    // 0x18075446e: sub rax, rdx
    rax = v6168;

    // 0x180754488: mov r10, qword ptr [rsp + 0x80]
    r10 = v3137;

    // 0x18075449e: lea r14, [rbx + r13]
    r14 = v6202;

    // 0x1807544a6: sub rbx, r14
    rbx = v6198;

    // 0x1807544b3: add r15, rbx
    r15 = v6218;

    // 0x1807544c7: sub rbx, r15
    rbx = v6210;

    // 0x1807544d4: add rbp, rbx
    rbp = v6248;

    // 0x1807544db: sub rbx, rbp
    rbx = v6240;

    // 0x1807544e8: add rax, rbx
    rax = v6270;

    // 0x1807544f9: sub rdi, rdx
    rdi = v5127;

    // 0x1807544fc: sub rdi, r8
    rdi = v6295;

    // 0x180754509: add rsi, rdi
    rsi = t223;

    // 0x18075450c: add rdx, rcx
    rdx = v6166;

    // 0x18075450f: add rdx, r8
    rdx = v6321;

    // 0x18075451f: mov r8, qword ptr [rsp + 8]
    r8 = v5056;

    // 0x180754528: add rdi, rsi
    rdi = v6339;

    // 0x18075453d: add rdx, qword ptr [rsp + 0x60]
    rdx = t224;

    // 0x180754548: mov rdi, qword ptr [rsp + 0x18]
    rdi = v5818;

    // 0x18075455d: add rsi, rdx
    rsi = v6398;

    // 0x180754576: sub rbx, rax
    rbx = v6262;

    // 0x180754579: add rbx, r13
    rbx = v6202;

    // 0x180754580: add rdx, rdi
    rdx = v6386;

    // 0x180754583: add rdx, r14
    rdx = v6451;

    // 0x180754586: add rdx, r15
    rdx = v6459;

    // 0x180754589: add rdx, rbp
    rdx = v6467;

    // 0x18075458c: add rdx, rax
    rdx = v6475;

    // 0x18075458f: add rdx, rbx
    rdx = v6483;

    // 0x1807545aa: pop rbp
    rbp = v2057;

    // 0x1803aeb9c: mov rsp, r12
    rsp = v4590;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5810;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5886;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5994;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6106;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6088;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6232;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1801b0cfe: mov rdi, rcx
    rdi = v6557;

    // 0x1801b0d0b: mov rdx, rcx
    rdx = v6557;

    // 0x1801b0d12: mov r13, rdx
    r13 = v6731;

    // 0x1801b0d19: mov rcx, rdx
    rcx = v6731;

    // 0x1801b0db6: mov rcx, rbx
    rcx = v6896;

    // 0x1801b0dbb: mov r8, r15
    r8 = v6882;

    // 0x1802925d0: mov rax, rcx
    rax = v6898;

    // 0x1802925d3: mov r9, rcx
    r9 = v6898;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x1801b0e13: xor ebx, 0xd907f612
    rbx = 0xd;

    // 0x1801b0e7d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v7005;

    // 0x1801b0e89: mov rsi, qword ptr [rsp + 0x30]
    rsi = v6896;

    // 0x1801b0e92: add r14, r12
    r14 = v7091;

    // 0x1801b0e95: mov rcx, r10
    rcx = v7100;

    // 0x1801b0e7d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v7005;

    // 0x1801b0e89: mov rsi, qword ptr [rsp + 0x30]
    rsi = v6896;

    // 0x1801b0e95: mov rcx, r10
    rcx = v7100;

    // 0x1801b0e7d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v7005;

    // 0x1801b0e89: mov rsi, qword ptr [rsp + 0x30]
    rsi = v6896;

    // 0x1801b0e95: mov rcx, r10
    rcx = v7100;

    // 0x1801b0e7d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v7005;

    // 0x1801b0e89: mov rsi, qword ptr [rsp + 0x30]
    rsi = v6896;

    // 0x1801b0e95: mov rcx, r10
    rcx = v7100;

    // 0x1801b0e7d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v7005;

    // 0x1801b0e89: mov rsi, qword ptr [rsp + 0x30]
    rsi = v6896;

    // 0x1801b0e95: mov rcx, r10
    rcx = v7100;

    // 0x1801b0e7d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v7005;

    // 0x1801b0e89: mov rsi, qword ptr [rsp + 0x30]
    rsi = v6896;

    // 0x1801b0e95: mov rcx, r10
    rcx = v7100;

    // 0x1801b0ea0: movabs r14, 0xb0f04c14e66c4b64
    r14 = 0xb0f04c14e66c4b64;

    // 0x1801b0eea: mov rcx, rdi
    rcx = v7841;

    // 0x1801a1b59: mov rsi, rdx
    rsi = v7818;

    // 0x1801a1b5c: mov rdi, rcx
    rdi = v7843;

    // 0x1801a1b6d: mov r12, rdx
    r12 = v7967;

    // 0x1801a1b74: mov rcx, rdx
    rcx = v7967;

    // 0x1801a1b85: xor r12, rsi
    r12 = 0xf7885a7a6643b9a8;

    // 0x1801a1b96: mov rcx, rdi
    rcx = v7963;

    // 0x18022df34: mov rax, rcx
    rax = v8033;

    // 0x18022df50: mov rax, rcx
    rax = v8254;

    // 0x1801a1bc6: cmovb rcx, rax
    rcx = v8276;

    // 0x1801a1be8: movabs rbp, 0x8210dca0a581a152
    rbp = 0x8210dca0a581a152;

    // 0x1801a1c40: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801a1c4f: neg r13
    r13 = 0xfdb084af30ecdd60;

    // 0x1801a1c71: xor rdi, rax
    rdi = 0x8b9895ff4e87db2b;

    // 0x1801a1c87: mov r8, rdi
    r8 = v8424;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fee80;

    // 0x18000fb79: mov r11, rdx
    r11 = v8407;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8373;

    // 0x18000fb89: mov rdx, r8
    rdx = v8456;

    // 0x18000fb90: mov r10, rdx
    r10 = v8514;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8514;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8569;

    // 0x18000fc04: mov rax, r10
    rax = v8606;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee7f = t232;
    *(uint8_t*)0x7fff001fee7e = t233;
    *(uint8_t*)0x7fff001fee7d = t234;
    *(uint8_t*)0x7fff001fee7c = t235;
    *(uint8_t*)0x7fff001fee7b = t236;
    *(uint8_t*)0x7fff001fee7a = t237;
    *(uint8_t*)0x7fff001fee79 = t238;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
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
    *(uint8_t*)0x7fff001feebf = t246;
    *(uint8_t*)0x7fff001feebe = t247;
    *(uint8_t*)0x7fff001feebd = t248;
    *(uint8_t*)0x7fff001feebc = t249;
    *(uint8_t*)0x7fff001feebb = t250;
    *(uint8_t*)0x7fff001feeba = t251;
    *(uint8_t*)0x7fff001feeb9 = t252;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t253;
    *(uint8_t*)0x7fff001feec6 = t254;
    *(uint8_t*)0x7fff001feec5 = t255;
    *(uint8_t*)0x7fff001feec4 = t256;
    *(uint8_t*)0x7fff001feec3 = t257;
    *(uint8_t*)0x7fff001feec2 = t258;
    *(uint8_t*)0x7fff001feec1 = t259;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t260;
    *(uint8_t*)0x7fff001feee6 = t261;
    *(uint8_t*)0x7fff001feee5 = t262;
    *(uint8_t*)0x7fff001feee4 = t263;
    *(uint8_t*)0x7fff001feee3 = t264;
    *(uint8_t*)0x7fff001feee2 = t265;
    *(uint8_t*)0x7fff001feee1 = t266;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t267;
    *(uint8_t*)0x7fff001feefe = t268;
    *(uint8_t*)0x7fff001feefd = t269;
    *(uint8_t*)0x7fff001feefc = t270;
    *(uint8_t*)0x7fff001feefb = t271;
    *(uint8_t*)0x7fff001feefa = t272;
    *(uint8_t*)0x7fff001feef9 = t273;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t274;
    *(uint8_t*)0x7fff001fef0e = t275;
    *(uint8_t*)0x7fff001fef0d = t276;
    *(uint8_t*)0x7fff001fef0c = t277;
    *(uint8_t*)0x7fff001fef0b = t278;
    *(uint8_t*)0x7fff001fef0a = t279;
    *(uint8_t*)0x7fff001fef09 = t280;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t281;
    *(uint8_t*)0x7fff001fef36 = t282;
    *(uint8_t*)0x7fff001fef35 = t283;
    *(uint8_t*)0x7fff001fef34 = t284;
    *(uint8_t*)0x7fff001fef33 = t285;
    *(uint8_t*)0x7fff001fef32 = t286;
    *(uint8_t*)0x7fff001fef31 = t287;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t295;
    *(uint8_t*)0x7fff001fef7e = t296;
    *(uint8_t*)0x7fff001fef7d = t297;
    *(uint8_t*)0x7fff001fef7c = t298;
    *(uint8_t*)0x7fff001fef7b = t299;
    *(uint8_t*)0x7fff001fef7a = t300;
    *(uint8_t*)0x7fff001fef79 = t301;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t302;
    *(uint8_t*)0x7fff001fefbe = t303;
    *(uint8_t*)0x7fff001fefbd = t304;
    *(uint8_t*)0x7fff001fefbc = t305;
    *(uint8_t*)0x7fff001fefbb = t306;
    *(uint8_t*)0x7fff001fefba = t307;
    *(uint8_t*)0x7fff001fefb9 = t308;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f6359: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808dc9d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808dc9e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18075399e: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180753adb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x997db1c5209b4fd7;

    // 0x180753ae8: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3137;

    // 0x180753b00: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd92b420532e23261;

    // 0x180753b06: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3176;

    // 0x180753b17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd92b420532e23262;

    // 0x180753b27: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x180753b6b: mov edi, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x180753b6d: and edi, esi
    *(bytes<0>*)<sym> = t310;

    // 0x180753b6f: lea ebp, [rcx + r9]
    *(bytes<0>*)<sym> = t311;

    // 0x180753b73: and ebp, esi
    *(bytes<0>*)<sym> = t312;

    // 0x180753b81: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fedff = t313;
    *(uint8_t*)0x7fff001fedfe = t314;
    *(uint8_t*)0x7fff001fedfd = t315;
    *(uint8_t*)0x7fff001fedfc = t316;
    *(uint8_t*)0x7fff001fedfb = t317;
    *(uint8_t*)0x7fff001fedfa = t318;
    *(uint8_t*)0x7fff001fedf9 = t319;
    *(uint64_t*)0x7fff001fedf8 = v3208;

    // 0x180753b8d: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001fedc7 = t320;
    *(uint8_t*)0x7fff001fedc6 = t321;
    *(uint8_t*)0x7fff001fedc5 = t322;
    *(uint8_t*)0x7fff001fedc4 = t323;
    *(uint8_t*)0x7fff001fedc3 = t324;
    *(uint8_t*)0x7fff001fedc2 = t325;
    *(uint8_t*)0x7fff001fedc1 = t326;
    *(uint64_t*)0x7fff001fedc0 = v3318;

    // 0x180753b99: mov ebx, r9d
    *(bytes<0>*)<sym> = t327;

    // 0x180753b9c: and ebx, r11d
    *(bytes<0>*)<sym> = t328;

    // 0x180753ba1: cmp edi, ebp
    *(bytes<0>*)<sym> = t329;

    // 0x180753ba7: lea edi, [rsi + r10]
    *(bytes<0>*)<sym> = t330;

    // 0x180753bab: add r9d, edi
    *(bytes<0>*)<sym> = t331;

    // 0x180753bb8: and r10d, r11d
    *(bytes<0>*)<sym> = t332;

    // 0x180753bc2: mov qword ptr [rsp + 0x10], r9
    *(uint8_t*)0x7fff001fedbf = t333;
    *(uint8_t*)0x7fff001fedbe = t334;
    *(uint8_t*)0x7fff001fedbd = t335;
    *(uint8_t*)0x7fff001fedbc = t336;
    *(uint8_t*)0x7fff001fedbb = t337;
    *(uint8_t*)0x7fff001fedba = t338;
    *(uint8_t*)0x7fff001fedb9 = t339;
    *(uint64_t*)0x7fff001fedb8 = v3413;

    // 0x180753bcb: add ecx, r9d
    *(bytes<0>*)<sym> = t340;

    // 0x180753bd1: cmp ebx, r10d
    *(bytes<0>*)<sym> = t341;

    // 0x180753bdb: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t342;

    // 0x180753be5: and r10d, esi
    *(bytes<0>*)<sym> = t343;

    // 0x180753be8: or r10d, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x180753beb: add r10d, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x180753c5d: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee1f = t346;
    *(uint8_t*)0x7fff001fee1e = t347;
    *(uint8_t*)0x7fff001fee1d = t348;
    *(uint8_t*)0x7fff001fee1c = t349;
    *(uint8_t*)0x7fff001fee1b = t350;
    *(uint8_t*)0x7fff001fee1a = t351;
    *(uint8_t*)0x7fff001fee19 = t352;
    *(uint64_t*)0x7fff001fee18 = v3630;

    // 0x180753d96: cmp r10, rax
    *(bytes<0>*)<sym> = t353;

    // 0x180753dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x180753e18: cmp r10, rax
    *(bytes<0>*)<sym> = t355;

    // 0x180753e28: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4169;

    // 0x180753e3d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa377d85809763c18;

    // 0x180753eef: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fedf7 = t356;
    *(uint8_t*)0x7fff001fedf6 = t357;
    *(uint8_t*)0x7fff001fedf5 = t358;
    *(uint8_t*)0x7fff001fedf4 = t359;
    *(uint8_t*)0x7fff001fedf3 = t360;
    *(uint8_t*)0x7fff001fedf2 = t361;
    *(uint8_t*)0x7fff001fedf1 = t362;
    *(uint64_t*)0x7fff001fedf0 = v4212;

    // 0x180753f54: mov qword ptr [rsp + 0x40], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4515;

    // 0x180753f69: mov qword ptr [rsp + 0x28], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4548;

    // 0x180753fa0: mov qword ptr [rsp + 0x60], r8
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v4619;

    // 0x180753fce: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5b563eabf6456160;

    // 0x180753fd4: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001feddf = 0x2d;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0x36;
    *(uint8_t*)0x7fff001feddc = 0x1c;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0x7c;
    *(uint8_t*)0x7fff001fedd9 = 0x99;
    *(uint64_t*)0x7fff001fedd8 = v4486;

    // 0x180753fdc: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedb0 = v4707;

    // 0x180753fe5: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001feda8 = v4720;

    // 0x1807540ef: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5023;

    // 0x180754105: mov qword ptr [rsp + 8], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5056;

    // 0x18075415c: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0x46;
    *(uint8_t*)0x7fff001fede3 = 0xd3;
    *(uint8_t*)0x7fff001fede2 = 0x8;
    *(uint8_t*)0x7fff001fede1 = 0x60;
    *(uint64_t*)0x7fff001fede0 = v5186;

    // 0x180754182: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fedaf = 0x23;
    *(uint8_t*)0x7fff001fedae = 0x1f;
    *(uint8_t*)0x7fff001fedad = 0x58;
    *(uint8_t*)0x7fff001fedac = 0x97;
    *(uint8_t*)0x7fff001fedab = 0xc0;
    *(uint8_t*)0x7fff001fedaa = 0x49;
    *(uint8_t*)0x7fff001feda9 = 0x9e;
    *(uint64_t*)0x7fff001feda8 = v5245;

    // 0x18075418b: lea eax, [r15 + rcx]
    *(bytes<0>*)<sym> = t370;

    // 0x180754194: and eax, edx
    *(bytes<0>*)<sym> = t371;

    // 0x180754198: cmp eax, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1807541a2: lea ecx, [rdx + r9]
    *(bytes<0>*)<sym> = t373;

    // 0x1807541b2: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t374;

    // 0x1807541bc: and esi, edx
    *(bytes<0>*)<sym> = t375;

    // 0x1807541c3: add esi, r11d
    *(bytes<0>*)<sym> = t376;

    // 0x180754269: lea ecx, [rsi + r14]
    *(bytes<0>*)<sym> = t377;

    // 0x180754270: mov ebx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x180754277: and ebx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x180754279: and ecx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x180754282: mov r10d, r8d
    *(bytes<0>*)<sym> = t381;

    // 0x180754285: and r10d, eax
    *(bytes<0>*)<sym> = t382;

    // 0x180754290: cmp ebx, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x180754295: add r9d, eax
    *(bytes<0>*)<sym> = t384;

    // 0x180754298: add r8d, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x18075429b: and r13d, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x1807542a9: add esi, r11d
    *(bytes<0>*)<sym> = t387;

    // 0x1807542ae: cmp r10d, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x1807542b7: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t389;

    // 0x1807542c2: and r8d, eax
    *(bytes<0>*)<sym> = t390;

    // 0x1807542c5: or r8d, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1807542c8: add r8d, esi
    *(bytes<0>*)<sym> = t392;

    // 0x18075432e: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v5818;

    // 0x18075433b: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fedbf = t393;
    *(uint8_t*)0x7fff001fedbe = t394;
    *(uint8_t*)0x7fff001fedbd = t395;
    *(uint8_t*)0x7fff001fedbc = t396;
    *(uint8_t*)0x7fff001fedbb = t397;
    *(uint8_t*)0x7fff001fedba = t398;
    *(uint8_t*)0x7fff001fedb9 = t399;
    *(uint64_t*)0x7fff001fedb8 = v5831;

    // 0x180754354: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x23;
    *(uint8_t*)0x7fff001fee46 = 0x1f;
    *(uint8_t*)0x7fff001fee45 = 0x58;
    *(uint8_t*)0x7fff001fee44 = 0x97;
    *(uint8_t*)0x7fff001fee43 = 0xc0;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0x9e;
    *(uint64_t*)0x7fff001fee40 = v5848;

    // 0x180754358: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
    *(uint64_t*)0x7fff001fee48 = v5810;

    // 0x18075436c: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t407;
    *(uint8_t*)0x7fff001fee7e = t408;
    *(uint8_t*)0x7fff001fee7d = t409;
    *(uint8_t*)0x7fff001fee7c = t410;
    *(uint8_t*)0x7fff001fee7b = t411;
    *(uint8_t*)0x7fff001fee7a = t412;
    *(uint8_t*)0x7fff001fee79 = t413;
    *(uint64_t*)0x7fff001fee78 = v5886;

    // 0x1807543c7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x26;
    *(uint8_t*)0x7fff001feebe = 0xd8;
    *(uint8_t*)0x7fff001feebd = 0x52;
    *(uint8_t*)0x7fff001feebc = 0x54;
    *(uint8_t*)0x7fff001feebb = 0x9d;
    *(uint8_t*)0x7fff001feeba = 0xdb;
    *(uint8_t*)0x7fff001feeb9 = 0x1d;
    *(uint64_t*)0x7fff001feeb8 = v5994;

    // 0x180754428: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t414;
    *(uint8_t*)0x7fff001feec6 = t415;
    *(uint8_t*)0x7fff001feec5 = t416;
    *(uint8_t*)0x7fff001feec4 = t417;
    *(uint8_t*)0x7fff001feec3 = t418;
    *(uint8_t*)0x7fff001feec2 = t419;
    *(uint8_t*)0x7fff001feec1 = t420;
    *(uint64_t*)0x7fff001feec0 = v6106;

    // 0x180754430: mov qword ptr [r12 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t421;
    *(uint8_t*)0x7fff001feefe = t422;
    *(uint8_t*)0x7fff001feefd = t423;
    *(uint8_t*)0x7fff001feefc = t424;
    *(uint8_t*)0x7fff001feefb = t425;
    *(uint8_t*)0x7fff001feefa = t426;
    *(uint8_t*)0x7fff001feef9 = t427;
    *(uint64_t*)0x7fff001feef8 = v6088;

    // 0x1807544f1: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6232;

    // 0x18075452b: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6353;

    // 0x180754560: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6406;

    // 0x1803aeb9f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1803aeba4;

    // 0x1803aebac: call 0x1801b0ceb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1803aebb1;

    // 0x1801b0ceb: push r15
    *(uint8_t*)0x7fff001feff7 = t428;
    *(uint8_t*)0x7fff001feff6 = t429;
    *(uint8_t*)0x7fff001feff5 = t430;
    *(uint8_t*)0x7fff001feff4 = t431;
    *(uint8_t*)0x7fff001feff3 = t432;
    *(uint8_t*)0x7fff001feff2 = t433;
    *(uint8_t*)0x7fff001feff1 = t434;
    *(uint64_t*)0x7fff001feff0 = v6565;

    // 0x1801b0ced: push r14
    *(uint8_t*)0x7fff001fefef = t435;
    *(uint8_t*)0x7fff001fefee = t436;
    *(uint8_t*)0x7fff001fefed = t437;
    *(uint8_t*)0x7fff001fefec = t438;
    *(uint8_t*)0x7fff001fefeb = t439;
    *(uint8_t*)0x7fff001fefea = t440;
    *(uint8_t*)0x7fff001fefe9 = t441;
    *(uint64_t*)0x7fff001fefe8 = v6569;

    // 0x1801b0cef: push r13
    *(uint8_t*)0x7fff001fefe7 = t442;
    *(uint8_t*)0x7fff001fefe6 = t443;
    *(uint8_t*)0x7fff001fefe5 = t444;
    *(uint8_t*)0x7fff001fefe4 = t445;
    *(uint8_t*)0x7fff001fefe3 = t446;
    *(uint8_t*)0x7fff001fefe2 = t447;
    *(uint8_t*)0x7fff001fefe1 = t448;
    *(uint64_t*)0x7fff001fefe0 = v6589;

    // 0x1801b0cf1: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6579;

    // 0x1801b0cf3: push rsi
    *(uint8_t*)0x7fff001fefd7 = t449;
    *(uint8_t*)0x7fff001fefd6 = t450;
    *(uint8_t*)0x7fff001fefd5 = t451;
    *(uint8_t*)0x7fff001fefd4 = t452;
    *(uint8_t*)0x7fff001fefd3 = t453;
    *(uint8_t*)0x7fff001fefd2 = t454;
    *(uint8_t*)0x7fff001fefd1 = t455;
    *(uint64_t*)0x7fff001fefd0 = v6585;

    // 0x1801b0cf4: push rdi
    *(uint8_t*)0x7fff001fefcf = t456;
    *(uint8_t*)0x7fff001fefce = t457;
    *(uint8_t*)0x7fff001fefcd = t458;
    *(uint8_t*)0x7fff001fefcc = t459;
    *(uint8_t*)0x7fff001fefcb = t460;
    *(uint8_t*)0x7fff001fefca = t461;
    *(uint8_t*)0x7fff001fefc9 = t462;
    *(uint64_t*)0x7fff001fefc8 = v6543;

    // 0x1801b0cf5: push rbp
    *(uint8_t*)0x7fff001fefc7 = t463;
    *(uint8_t*)0x7fff001fefc6 = t464;
    *(uint8_t*)0x7fff001fefc5 = t465;
    *(uint8_t*)0x7fff001fefc4 = t466;
    *(uint8_t*)0x7fff001fefc3 = t467;
    *(uint8_t*)0x7fff001fefc2 = t468;
    *(uint8_t*)0x7fff001fefc1 = t469;
    *(uint64_t*)0x7fff001fefc0 = v6599;

    // 0x1801b0cf6: push rbx
    *(uint8_t*)0x7fff001fefbf = t470;
    *(uint8_t*)0x7fff001fefbe = t471;
    *(uint8_t*)0x7fff001fefbd = t472;
    *(uint8_t*)0x7fff001fefbc = t473;
    *(uint8_t*)0x7fff001fefbb = t474;
    *(uint8_t*)0x7fff001fefba = t475;
    *(uint8_t*)0x7fff001fefb9 = t476;
    *(uint64_t*)0x7fff001fefb8 = v6577;

    // 0x1801b0d45: cmp byte ptr [rcx + rax], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801b0d82: mov dword ptr [r8], edx
    *(uint8_t*)0x180330e57 = 0x0;
    *(uint8_t*)0x180330e56 = 0x0;
    *(uint8_t*)0x180330e55 = 0x0;
    *(uint8_t*)0x180330e54 = 0x1;
    *(uint32_t*)0x180330e54 = 0x1;

    // 0x1801b0d87: mov dword ptr [rsp + 0x2c], eax
    *(uint8_t*)0x7fff001fef5f = 0x27;
    *(uint8_t*)0x7fff001fef5e = 0xcc;
    *(uint8_t*)0x7fff001fef5d = 0xa9;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint32_t*)0x7fff001fef5c = 0x27cca901;

    // 0x1801b0d8b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x9;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x18029268a: movdqu xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x18029268e: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x1801b0ddb: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x2f;
    *(uint8_t*)0x7fff001fef69 = 0x30;
    *(uint64_t*)0x7fff001fef68 = v7005;

    // 0x1801b0de0: mov qword ptr [rsp + 0x30], rbx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xef;
    *(uint64_t*)0x7fff001fef60 = v6896;

    // 0x1801b0e8e: mov dword ptr [rsi + r14*4], ecx
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x76;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint32_t*)0x7fff001fefa0 = 0x76006e;

    // 0x1801b0e9b: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1801b0e8e: mov dword ptr [rsi + r14*4], ecx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x70;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x61;
    *(uint32_t*)0x7fff001fefa4 = 0x700061;

    // 0x1801b0e9b: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x1801b0e8e: mov dword ptr [rsi + r14*4], ecx
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x36;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint32_t*)0x7fff001fefa8 = 0x360069;

    // 0x1801b0e9b: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x1801b0e8e: mov dword ptr [rsi + r14*4], ecx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x2e;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x34;
    *(uint32_t*)0x7fff001fefac = 0x2e0034;

    // 0x1801b0e9b: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x2;

    // 0x1801b0e8e: mov dword ptr [rsi + r14*4], ecx
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x6c;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint32_t*)0x7fff001fefb0 = 0x6c0064;

    // 0x1801b0e9b: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x3;

    // 0x1801b0e8e: mov dword ptr [rsi + r14*4], ecx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x6c;
    *(uint32_t*)0x7fff001fefb4 = 0x6c;

    // 0x1801b0e9b: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801b0ec2: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fef77 = 0x26;
    *(uint8_t*)0x7fff001fef76 = 0xd8;
    *(uint8_t*)0x7fff001fef75 = 0x52;
    *(uint8_t*)0x7fff001fef74 = 0x54;
    *(uint8_t*)0x7fff001fef73 = 0x9d;
    *(uint8_t*)0x7fff001fef72 = 0xdb;
    *(uint8_t*)0x7fff001fef71 = 0x1d;
    *(uint64_t*)0x7fff001fef70 = v6725;

    // 0x1801b0eed: call r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x1b;
    *(uint8_t*)0x7fff001fef29 = 0xe;
    *(uint64_t*)0x7fff001fef28 = 0x1801b0ef0;

    // 0x1801a1b49: push r15
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6882;

    // 0x1801a1b4b: push r14
    *(uint8_t*)0x7fff001fef1f = 0xb0;
    *(uint8_t*)0x7fff001fef1e = 0xf0;
    *(uint8_t*)0x7fff001fef1d = 0x4c;
    *(uint8_t*)0x7fff001fef1c = 0x14;
    *(uint8_t*)0x7fff001fef1b = 0xe6;
    *(uint8_t*)0x7fff001fef1a = 0x6c;
    *(uint8_t*)0x7fff001fef19 = 0x4b;
    *(uint64_t*)0x7fff001fef18 = v7790;

    // 0x1801a1b4d: push r13
    *(uint8_t*)0x7fff001fef17 = 0xe;
    *(uint8_t*)0x7fff001fef16 = 0xe;
    *(uint8_t*)0x7fff001fef15 = 0x67;
    *(uint8_t*)0x7fff001fef14 = 0x49;
    *(uint8_t*)0x7fff001fef13 = 0xcb;
    *(uint8_t*)0x7fff001fef12 = 0xc0;
    *(uint8_t*)0x7fff001fef11 = 0x59;
    *(uint64_t*)0x7fff001fef10 = v6771;

    // 0x1801a1b4f: push r12
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v7091;

    // 0x1801a1b51: push rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v7755;

    // 0x1801a1b52: push rdi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xef;
    *(uint64_t*)0x7fff001feef8 = v7841;

    // 0x1801a1b53: push rbp
    *(uint8_t*)0x7fff001feef7 = t463;
    *(uint8_t*)0x7fff001feef6 = t464;
    *(uint8_t*)0x7fff001feef5 = t465;
    *(uint8_t*)0x7fff001feef4 = t466;
    *(uint8_t*)0x7fff001feef3 = t467;
    *(uint8_t*)0x7fff001feef2 = t468;
    *(uint8_t*)0x7fff001feef1 = t469;
    *(uint64_t*)0x7fff001feef0 = v6599;

    // 0x1801a1b54: push rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v7072;

    // 0x1801a1b88: mov qword ptr [rsp + 0x20], 0
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = 0x0;

    // 0x1801a1b91: test rdi, rdi
    *(bytes<0>*)<sym> = v7963;

    // 0x18022df30: cmp word ptr [rcx], 0
    *(bytes<0>*)<sym> = 0x6e;

    // 0x18022df44: cmp word ptr [rcx], 0
    *(bytes<0>*)<sym> = 0x76;
    *(bytes<0>*)<sym> = 0x61;
    *(bytes<0>*)<sym> = 0x70;
    *(bytes<0>*)<sym> = 0x69;
    *(bytes<0>*)<sym> = 0x36;
    *(bytes<0>*)<sym> = 0x34;
    *(bytes<0>*)<sym> = 0x2e;
    *(bytes<0>*)<sym> = 0x64;
    *(bytes<0>*)<sym> = 0x6c;
    *(bytes<0>*)<sym> = 0x6c;
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801a1bc3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffffffff001a;

    // 0x1801a1c01: mov word ptr [rdx], cx
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x16;
    *(uint16_t*)0x7fff001feed8 = 0x16;

    // 0x1801a1c04: mov word ptr [rdx + 2], ax
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x18;
    *(uint16_t*)0x7fff001feeda = 0x18;

    // 0x1801a1c08: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v7963;

    // 0x1801a1c7f: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001feecf = 0xfa;
    *(uint8_t*)0x7fff001feece = 0xa6;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0xfb;
    *(uint8_t*)0x7fff001feecb = 0x8a;
    *(uint8_t*)0x7fff001feeca = 0x9f;
    *(uint8_t*)0x7fff001feec9 = 0x65;
    *(uint64_t*)0x7fff001feec8 = v8431;

    // 0x1801a1c8a: call rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x80;
    *(uint8_t*)0x7fff001fee9a = 0x1a;
    *(uint8_t*)0x7fff001fee99 = 0x1c;
    *(uint64_t*)0x7fff001fee98 = 0x1801a1c8c;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fee97 = 0xc2;
    *(uint8_t*)0x7fff001fee96 = 0x31;
    *(uint8_t*)0x7fff001fee95 = 0x55;
    *(uint8_t*)0x7fff001fee94 = 0xf9;
    *(uint8_t*)0x7fff001fee93 = 0xf4;
    *(uint8_t*)0x7fff001fee92 = 0x1;
    *(uint8_t*)0x7fff001fee91 = 0xc7;
    *(uint64_t*)0x7fff001fee90 = v7961;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fee8f = 0x8b;
    *(uint8_t*)0x7fff001fee8e = 0x98;
    *(uint8_t*)0x7fff001fee8d = 0x95;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x4e;
    *(uint8_t*)0x7fff001fee8a = 0x87;
    *(uint8_t*)0x7fff001fee89 = 0xdb;
    *(uint64_t*)0x7fff001fee88 = v8424;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v7072;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
