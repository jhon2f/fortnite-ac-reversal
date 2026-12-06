# Devirtualized pseudocode — chain driver_1403964a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403964a6` |
| seed | `0xed0012aa61e8ff47` |
| insns_emulated | `3192` |
| expected_insns | `738` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2989181089e89238` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 698 |
| raw mem_writes | 5836 |
| stmts after lifting | 1834 |
| constant-only writes before fold | 876 |
| constant-only writes after fold  | 876 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 402 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x2989181089e87f88
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2989181089e8923a
```

## CSE common sub-expressions

```
    t1 = (v4019 ^ v4015)
    t2 = (v4021 * v4015)
    t3 = (v4032 >> 0x3c)
    t4 = (v4041 >> 0x20)
    t5 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
    t6 = (v4059 ^ v4057)
    t7 = (v4061 * v4057)
    t8 = (v4072 >> 0x3c)
    t9 = (v4081 >> 0x20)
   t10 = (v4083 >> (zext<64>(extract<7:0>(v4074)) & 0x3f))
   t11 = (v4050 ^ v4028)
   t12 = (v4097 * v4015)
   t13 = (v4090 ^ v4068)
   t14 = (v4108 * v4057)
   t15 = (v4121 ^ v4119)
   t16 = (v4123 * v4119)
   t17 = (v4134 >> 0x3c)
   t18 = (v4143 >> 0x20)
   t19 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t20 = (v4152 ^ v4130)
   t21 = (v4159 * v4119)
   t22 = (v4166 ^ v4104)
   t23 = (v4179 ^ v4177)
   t24 = (v4181 * v4177)
   t25 = (v4192 >> 0x3c)
   t26 = (v4201 >> 0x20)
   t27 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t28 = (v4217 ^ v4170)
   t29 = (v4210 ^ v4188)
   t30 = (v4226 * v4177)
   t31 = (v4233 ^ v4104)
   t32 = (v4246 ^ v4244)
   t33 = (v4248 * v4244)
   t34 = (v4259 >> 0x3c)
   t35 = (v4268 >> 0x20)
   t36 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t37 = (v4284 ^ v4237)
   t38 = (v4277 ^ v4255)
   t39 = (v4293 * v4244)
   t40 = (v4115 ^ v4104)
   t41 = (v4300 ^ v4104)
   t42 = (v3997 - v4318)
   t43 = (v4328 + v4318)
   t44 = (v4340 + v4304)
   t45 = concat(0x0, ((v4365 == 1) ? 0x1 : 0x0))
   t46 = (v4286 | v4219)
   t47 = concat(0x0, ((v4381 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4385)
   t49 = (v4408 ^ v4406)
   t50 = (v4410 * v4406)
   t51 = (v4421 >> 0x3c)
   t52 = (v4430 >> 0x20)
   t53 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
   t54 = (v4448 ^ v4446)
   t55 = (v4450 * v4446)
   t56 = (v4461 >> 0x3c)
   t57 = (v4470 >> 0x20)
   t58 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t59 = (v4439 ^ v4417)
   t60 = (v4486 * v4406)
   t61 = (v4479 ^ v4457)
   t62 = (v4497 * v4446)
   t63 = (v4504 ^ v4493)
   t64 = (v4515 ^ v4508)
   t65 = (v4526 ^ v4524)
   t66 = (v4528 * v4524)
   t67 = (v4539 >> 0x3c)
   t68 = (v4548 >> 0x20)
   t69 = (v4550 >> (zext<64>(extract<7:0>(v4541)) & 0x3f))
   t70 = (v4557 ^ v4535)
   t71 = (v4564 * v4524)
   t72 = (v4571 ^ v4493)
   t73 = (v4582 ^ v4575)
   t74 = (v4342 * v4393)
   t75 = (v4621 - v4591)
   t76 = (v4584 | v4517)
   t77 = concat(extract<63:8>(v4508), ((v4640 == 1) ? 0x1 : 0x0))
   t78 = (v4646 ^ v4644)
   t79 = (v4648 * v4644)
   t80 = (v4659 >> 0x3c)
   t81 = (v4668 >> 0x20)
   t82 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
   t83 = (v4677 ^ v4655)
   t84 = (v4684 * v4644)
   t85 = concat(extract<63:8>(v4508), (((v4640 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v4691 ^ v4493)
   t87 = concat(0x0, ((v4724 == 1) ? 0x1 : 0x0))
   t88 = (v4732 ^ v4730)
   t89 = (v4734 * v4730)
   t90 = (v4745 >> 0x3c)
   t91 = (v4754 >> 0x20)
   t92 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
   t93 = zext<?>(v4771)
   t94 = zext<?>(v4776)
   t95 = (v4763 ^ v4741)
   t96 = (v4795 * v4730)
   t97 = (v4802 ^ v4493)
   t98 = (v4631 + v4591)
   t99 = (v4821 - v4813)
  t100 = (v4842 + v4823)
  t101 = (v4844 * v4777)
  t102 = (v4871 ^ v4867)
  t103 = (v4873 * v4867)
  t104 = (v4884 >> 0x3c)
  t105 = (v4893 >> 0x20)
  t106 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
  t107 = (v4813 + v4852)
  t108 = (v4911 - v4909)
  t109 = (v4902 ^ v4880)
  t110 = (v4921 * v4867)
  t111 = (v4934 ^ v4932)
  t112 = (v4936 * v4932)
  t113 = (v4947 >> 0x3c)
  t114 = (v4956 >> 0x20)
  t115 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
  t116 = (v4965 ^ v4943)
  t117 = (v4972 * v4932)
  t118 = (v4979 ^ v4928)
  t119 = (v4992 ^ v4990)
  t120 = (v4994 * v4990)
  t121 = (v5005 >> 0x3c)
  t122 = (v5014 >> 0x20)
  t123 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
  t124 = (v5030 ^ v4983)
  t125 = (v5023 ^ v5001)
  t126 = (v5039 * v4990)
  t127 = (v5046 ^ v4928)
  t128 = (v5057 ^ v5050)
  t129 = (v5059 | v5032)
  t130 = concat(extract<63:8>(v5105), ((v5110 == 1) ? 0x1 : 0x0))
  t131 = (v5116 ^ v5114)
  t132 = (v5120 * v5114)
  t133 = (v5131 >> 0x3c)
  t134 = (v5140 >> 0x20)
  t135 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t136 = concat(extract<63:8>(v5105), (((v5110 == 1) ? 0x1 : 0x0) & 0x1))
  t137 = (v5149 ^ v5127)
  t138 = (v5178 * v5114)
  t139 = (v5185 ^ v4928)
  t140 = concat(0x0, ((v5204 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5211)
  t142 = zext<?>(v5214)
  t143 = (v4304 - v2846)
  t144 = (v5232 + v5224)
  t145 = (v5244 | v5246)
  t146 = (v5234 * v5255)
  t147 = (v5261 - v5257)
  t148 = (v5271 + v5257)
  t149 = (v4806 - v5275)
  t150 = (v5302 + v5294)
  t151 = zext<?>(v5336)
  t152 = (v5353 - v5355)
  t153 = (v5367 | v5255)
  t154 = (v5369 | v5222)
  t155 = (v5376 | v5248)
  t156 = (v5357 * v5383)
  t157 = (v5390 + v5355)
  t158 = (v5355 - v5118)
  t159 = (v5415 * v5432)
  t160 = (v5452 + v5413)
  t161 = (v5464 ^ v5466)
  t162 = (v5468 * v5466)
  t163 = (v5479 >> 0x3c)
  t164 = (v5488 >> 0x20)
  t165 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t166 = (v5304 * v5351)
  t167 = (v5519 * v5255)
  t168 = (v5525 + v5521)
  t169 = (v5527 * v5248)
  t170 = (v5521 - v5535)
  t171 = (v5547 + v5539)
  t172 = (v5497 ^ v5475)
  t173 = (v5561 * v5568)
  t174 = (v5570 ^ v4928)
  t175 = (v5581 - v5583)
  t176 = (v5585 - v5593)
  t177 = (v5595 - v5603)
  t178 = (v5613 + v5605)
  t179 = (v5583 + v2792)
  t180 = (v5623 + v5593)
  t181 = (v5631 + v5603)
  t182 = (v5647 + v5639)
  t183 = (v5615 * v5439)
  t184 = (v5649 + v5657)
  t185 = (v5704 - v5697)
  t186 = (v5714 + v5706)
  t187 = (v5716 * v5432)
  t188 = (v5726 + v5734)
  t189 = (v5781 * v5383)
  t190 = (v5801 + v5809)
  t191 = (v5832 - v5834)
  t192 = (v5836 * v5383)
  t193 = (v5844 + v5834)
  t194 = (v5871 * v5432)
  t195 = (v5879 + v5869)
  t196 = (v5904 + v2956)
  t197 = (v5912 * v5383)
  t198 = (v5920 + v3249)
  t199 = (v5952 - v5945)
  t200 = (v5962 + v5954)
  t201 = (v5964 * v5432)
  t202 = (v5978 + v5972)
  t203 = zext<?>(v6047)
  t204 = zext<?>(v6052)
  t205 = zext<?>(v6061)
  t206 = zext<?>(v6072)
  t207 = zext<?>(v6081)
  t208 = zext<?>(v6092)
  t209 = zext<?>(v6097)
  t210 = zext<?>(v6106)
  t211 = zext<?>(v6117)
  t212 = zext<?>(v6122)
  t213 = zext<?>(v6125)
  t214 = zext<?>(v6164)
  t215 = zext<?>(v6176)
  t216 = zext<?>(v6185)
  t217 = zext<?>(v6194)
  t218 = zext<?>(v6203)
  t219 = zext<?>(v6208)
  t220 = zext<?>(v6217)
  t221 = zext<?>(v6226)
  t222 = zext<?>(v6237)
  t223 = zext<?>(v6242)
  t224 = zext<?>(v6251)
  t225 = (v5574 - v6269)
  t226 = (v6271 - v6267)
  t227 = (v6279 - v6287)
  t228 = (v6297 + v6289)
  t229 = (v6309 + v6269)
  t230 = (v6319 + v6287)
  t231 = (v6335 + v6327)
  t232 = (v6299 * v6235)
  t233 = (v6337 + v6345)
  t234 = (v6357 * v6370)
  t235 = (v5539 - v5557)
  t236 = (v6376 + v6370)
  t237 = (v6384 * v6235)
  t238 = (v6372 + v6317)
  t239 = (v6396 + v5535)
  t240 = (v6404 + v5557)
  t241 = (v6412 + v6392)
  t242 = (v6428 + v6420)
  t243 = (v6430 + v5661)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2805)
  t329 = extract<55:48>(v2805)
  t330 = extract<47:40>(v2805)
  t331 = extract<39:32>(v2805)
  t332 = extract<31:24>(v2805)
  t333 = extract<23:16>(v2805)
  t334 = extract<15:8>(v2805)
  t335 = extract<63:56>(v2818)
  t336 = extract<55:48>(v2818)
  t337 = extract<47:40>(v2818)
  t338 = extract<39:32>(v2818)
  t339 = extract<31:24>(v2818)
  t340 = extract<23:16>(v2818)
  t341 = extract<15:8>(v2818)
  t342 = extract<63:56>(v2831)
  t343 = extract<55:48>(v2831)
  t344 = extract<47:40>(v2831)
  t345 = extract<39:32>(v2831)
  t346 = extract<31:24>(v2831)
  t347 = extract<23:16>(v2831)
  t348 = extract<15:8>(v2831)
  t349 = extract<63:56>(v2921)
  t350 = extract<55:48>(v2921)
  t351 = extract<47:40>(v2921)
  t352 = extract<39:32>(v2921)
  t353 = extract<31:24>(v2921)
  t354 = extract<23:16>(v2921)
  t355 = extract<15:8>(v2921)
  t356 = extract<63:56>(v2956)
  t357 = extract<55:48>(v2956)
  t358 = extract<47:40>(v2956)
  t359 = extract<39:32>(v2956)
  t360 = extract<31:24>(v2956)
  t361 = extract<23:16>(v2956)
  t362 = extract<15:8>(v2956)
  t363 = extract<63:56>(v2969)
  t364 = extract<55:48>(v2969)
  t365 = extract<47:40>(v2969)
  t366 = extract<39:32>(v2969)
  t367 = extract<31:24>(v2969)
  t368 = extract<23:16>(v2969)
  t369 = extract<15:8>(v2969)
  t370 = extract<63:56>(v2982)
  t371 = extract<55:48>(v2982)
  t372 = extract<47:40>(v2982)
  t373 = extract<39:32>(v2982)
  t374 = extract<31:24>(v2982)
  t375 = extract<23:16>(v2982)
  t376 = extract<15:8>(v2982)
  t377 = extract<63:56>(v2995)
  t378 = extract<55:48>(v2995)
  t379 = extract<47:40>(v2995)
  t380 = extract<39:32>(v2995)
  t381 = extract<31:24>(v2995)
  t382 = extract<23:16>(v2995)
  t383 = extract<15:8>(v2995)
  t384 = extract<63:56>(v3760)
  t385 = extract<55:48>(v3760)
  t386 = extract<47:40>(v3760)
  t387 = extract<39:32>(v3760)
  t388 = extract<31:24>(v3760)
  t389 = extract<23:16>(v3760)
  t390 = extract<15:8>(v3760)
  t391 = (v4311 - v4350)
  t392 = (extract<31:0>(v4367) & extract<31:0>(v4383))
  t393 = extract<63:56>(v4386)
  t394 = extract<55:48>(v4386)
  t395 = extract<47:40>(v4386)
  t396 = extract<39:32>(v4386)
  t397 = extract<31:24>(v4385)
  t398 = extract<23:16>(v4385)
  t399 = extract<15:8>(v4385)
  t400 = (v4702 - v4709)
  t401 = (((v4640 == 1) ? 0x1 : 0x0) & 0x1)
  t402 = zext<?>(v4770)
  t403 = (extract<31:0>(v4774) & v4771)
  t404 = extract<63:56>(v4777)
  t405 = extract<55:48>(v4777)
  t406 = extract<47:40>(v4777)
  t407 = extract<39:32>(v4777)
  t408 = extract<31:24>(v4776)
  t409 = extract<23:16>(v4776)
  t410 = extract<15:8>(v4776)
  t411 = extract<63:56>(v4813)
  t412 = extract<55:48>(v4813)
  t413 = extract<47:40>(v4813)
  t414 = extract<39:32>(v4813)
  t415 = extract<31:24>(v4813)
  t416 = extract<23:16>(v4813)
  t417 = extract<15:8>(v4813)
  t418 = extract<63:56>(v4852)
  t419 = extract<55:48>(v4852)
  t420 = extract<47:40>(v4852)
  t421 = extract<39:32>(v4852)
  t422 = extract<31:24>(v4852)
  t423 = extract<23:16>(v4852)
  t424 = extract<15:8>(v4852)
  t425 = extract<63:56>(v5090)
  t426 = extract<55:48>(v5090)
  t427 = extract<47:40>(v5090)
  t428 = extract<39:32>(v5090)
  t429 = extract<31:24>(v5090)
  t430 = extract<23:16>(v5090)
  t431 = extract<15:8>(v5090)
  t432 = extract<63:56>(v4332)
  t433 = extract<55:48>(v4332)
  t434 = extract<47:40>(v4332)
  t435 = extract<39:32>(v4332)
  t436 = extract<31:24>(v4332)
  t437 = extract<23:16>(v4332)
  t438 = extract<15:8>(v4332)
  t439 = (v5189 - v5196)
  t440 = (((v5110 == 1) ? 0x1 : 0x0) & 0x1)
  t441 = zext<?>(v5210)
  t442 = (extract<31:0>(v5208) & v5211)
  t443 = extract<63:56>(v5275)
  t444 = extract<55:48>(v5275)
  t445 = extract<47:40>(v5275)
  t446 = extract<39:32>(v5275)
  t447 = extract<31:24>(v5275)
  t448 = extract<23:16>(v5275)
  t449 = extract<15:8>(v5275)
  t450 = (0x1 | v4776)
  t451 = extract<31:24>(v5336)
  t452 = extract<23:16>(v5336)
  t453 = extract<15:8>(v5336)
  t454 = extract<63:56>(v5394)
  t455 = extract<55:48>(v5394)
  t456 = extract<47:40>(v5394)
  t457 = extract<39:32>(v5394)
  t458 = extract<31:24>(v5394)
  t459 = extract<23:16>(v5394)
  t460 = extract<15:8>(v5394)
  t461 = extract<63:56>(v5222)
  t462 = extract<55:48>(v5222)
  t463 = extract<47:40>(v5222)
  t464 = extract<39:32>(v5222)
  t465 = extract<31:24>(v5214)
  t466 = extract<23:16>(v5214)
  t467 = extract<15:8>(v5214)
  t468 = extract<63:56>(v5504)
  t469 = extract<55:48>(v5504)
  t470 = extract<47:40>(v5504)
  t471 = extract<39:32>(v5504)
  t472 = extract<31:24>(v5504)
  t473 = extract<23:16>(v5504)
  t474 = extract<15:8>(v5504)
  t475 = extract<63:56>(v5661)
  t476 = extract<55:48>(v5661)
  t477 = extract<47:40>(v5661)
  t478 = extract<39:32>(v5661)
  t479 = extract<31:24>(v5661)
  t480 = extract<23:16>(v5661)
  t481 = extract<15:8>(v5661)
  t482 = extract<63:56>(v5456)
  t483 = extract<55:48>(v5456)
  t484 = extract<47:40>(v5456)
  t485 = extract<39:32>(v5456)
  t486 = extract<31:24>(v5456)
  t487 = extract<23:16>(v5456)
  t488 = extract<15:8>(v5456)
  t489 = extract<63:56>(v5738)
  t490 = extract<55:48>(v5738)
  t491 = extract<47:40>(v5738)
  t492 = extract<39:32>(v5738)
  t493 = extract<31:24>(v5738)
  t494 = extract<23:16>(v5738)
  t495 = extract<15:8>(v5738)
  t496 = extract<63:56>(v5757)
  t497 = extract<55:48>(v5757)
  t498 = extract<47:40>(v5757)
  t499 = extract<39:32>(v5757)
  t500 = extract<31:24>(v5757)
  t501 = extract<23:16>(v5757)
  t502 = extract<15:8>(v5757)
  t503 = extract<63:56>(v5813)
  t504 = extract<55:48>(v5813)
  t505 = extract<47:40>(v5813)
  t506 = extract<39:32>(v5813)
  t507 = extract<31:24>(v5813)
  t508 = extract<23:16>(v5813)
  t509 = extract<15:8>(v5813)
  t510 = extract<63:56>(v5848)
  t511 = extract<55:48>(v5848)
  t512 = extract<47:40>(v5848)
  t513 = extract<39:32>(v5848)
  t514 = extract<31:24>(v5848)
  t515 = extract<23:16>(v5848)
  t516 = extract<15:8>(v5848)
  t517 = extract<63:56>(v5883)
  t518 = extract<55:48>(v5883)
  t519 = extract<47:40>(v5883)
  t520 = extract<39:32>(v5883)
  t521 = extract<31:24>(v5883)
  t522 = extract<23:16>(v5883)
  t523 = extract<15:8>(v5883)
  t524 = extract<63:56>(v5924)
  t525 = extract<55:48>(v5924)
  t526 = extract<47:40>(v5924)
  t527 = extract<39:32>(v5924)
  t528 = extract<31:24>(v5924)
  t529 = extract<23:16>(v5924)
  t530 = extract<15:8>(v5924)
  t531 = extract<63:56>(v5986)
  t532 = extract<55:48>(v5986)
  t533 = extract<47:40>(v5986)
  t534 = extract<39:32>(v5986)
  t535 = extract<31:24>(v5986)
  t536 = extract<23:16>(v5986)
  t537 = extract<15:8>(v5986)
  t538 = (v4385 * 0x4d3fbc54)
  t539 = (0x25876d5e + v6047)
  t540 = (0x4d3fbc54 - v6047)
  t541 = (0x80ac77b4 - v6052)
  t542 = (v6072 + 0x90128157)
  t543 = (v6081 * v5336)
  t544 = (v6061 - v6092)
  t545 = (v6092 + v6052)
  t546 = (v6097 * v5214)
  t547 = extract<31:0>((v6118 + v6107))
  t548 = (v6122 + 0x6fed7ea9)
  t549 = extract<31:24>(v6125)
  t550 = extract<23:16>(v6125)
  t551 = extract<15:8>(v6125)
  t552 = (v4385 * 0xbbb73d83)
  t553 = (0x9c3b6628 + v6164)
  t554 = (0xbde528d1 - v6176)
  t555 = (v6185 + 0x29ae8a2e)
  t556 = (v6194 * v5336)
  t557 = (0xbbb73d83 - v6164)
  t558 = (v6208 - v6203)
  t559 = (v6203 + v6176)
  t560 = (v6217 * v5214)
  t561 = (v6226 + v6237)
  t562 = (v6242 + 0xd65175d2)
  t563 = extract<31:24>(v6251)
  t564 = extract<23:16>(v6251)
  t565 = extract<15:8>(v6251)
  t566 = extract<7:0>(v6251)
  t567 = extract<63:56>(v6349)
  t568 = extract<55:48>(v6349)
  t569 = extract<47:40>(v6349)
  t570 = extract<39:32>(v6349)
  t571 = extract<31:24>(v6349)
  t572 = extract<23:16>(v6349)
  t573 = extract<15:8>(v6349)
  t574 = extract<7:0>(v6504)
  t575 = (0x2 * extract<7:0>(v6504))
  t576 = (0x3 * extract<7:0>(v6504))
  t577 = (0x4 * extract<7:0>(v6504))
  t578 = (0x5 * extract<7:0>(v6504))
  t579 = (0x6 * extract<7:0>(v6504))
  t580 = (0x7 * extract<7:0>(v6504))
  t581 = (0x8 * extract<7:0>(v6504))
  t582 = (0x9 * extract<7:0>(v6504))
  t583 = (0xa * extract<7:0>(v6504))
  t584 = (0xb * extract<7:0>(v6504))
  t585 = (0xc * extract<7:0>(v6504))
  t586 = (0xd * extract<7:0>(v6504))
  t587 = (0xe * extract<7:0>(v6504))
  t588 = (0xf * extract<7:0>(v6504))
  t589 = (0x10 * extract<7:0>(v6504))
  t590 = (0x11 * extract<7:0>(v6504))
  t591 = (0x12 * extract<7:0>(v6504))
  t592 = (0x13 * extract<7:0>(v6504))
  t593 = (0x14 * extract<7:0>(v6504))
  t594 = (0x15 * extract<7:0>(v6504))
  t595 = (0x16 * extract<7:0>(v6504))
  t596 = (0x17 * extract<7:0>(v6504))
  t597 = (0x18 * extract<7:0>(v6504))
  t598 = (0x19 * extract<7:0>(v6504))
  t599 = (0x1a * extract<7:0>(v6504))
  t600 = (0x1b * extract<7:0>(v6504))
  t601 = (0x1c * extract<7:0>(v6504))
  t602 = (0x1d * extract<7:0>(v6504))
  t603 = (0x1e * extract<7:0>(v6504))
  t604 = (0x1f * extract<7:0>(v6504))
  t605 = (0x20 * extract<7:0>(v6504))
  t606 = (0x21 * extract<7:0>(v6504))
  t607 = (0x22 * extract<7:0>(v6504))
  t608 = (0x23 * extract<7:0>(v6504))
  t609 = (0x24 * extract<7:0>(v6504))
  t610 = (0x25 * extract<7:0>(v6504))
  t611 = (0x26 * extract<7:0>(v6504))
  t612 = (0x27 * extract<7:0>(v6504))
  t613 = (0x28 * extract<7:0>(v6504))
  t614 = (0x29 * extract<7:0>(v6504))
  t615 = (0x2a * extract<7:0>(v6504))
  t616 = (0x2b * extract<7:0>(v6504))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14119d3a2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d983dc: mov rbp, rsp
    rbp = v2770;

    // 0x140d983e6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d983ee: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d983f7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140d98403: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140d9840f: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140d98417: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140d98423: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140d98455: mov rcx, rdx
    rcx = v2891;

    // 0x140d98458: mov r10, rdx
    r10 = v2891;

    // 0x140d9846b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d98477: imul rdx, rdi
    rdx = v2913;

    // 0x140d98481: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140d98489: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140d98498: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140d984a7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d984b6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d984e4: mov rax, r10
    rax = v2901;

    // 0x140d984fb: imul rcx, rdi
    rcx = v3053;

    // 0x140d98534: imul r10, rdi
    r10 = v3144;

    // 0x140d9855b: mov r14, rdx
    r14 = v3187;

    // 0x140d98582: mov r11, rdx
    r11 = v3229;

    // 0x140d98595: mov r9, rcx
    r9 = v3249;

    // 0x140d9859f: mov rsi, r8
    rsi = v2954;

    // 0x140d985b0: mov rax, rsi
    rax = v3272;

    // 0x140d985b6: mov rdi, rax
    rdi = v3283;

    // 0x140d985d2: mov rax, r8
    rax = v2954;

    // 0x140d985ee: mov rcx, rax
    rcx = v3343;

    // 0x140d985f3: imul r11, r14
    r11 = v3237;

    // 0x140d98605: add rcx, rdi
    rcx = v3288;

    // 0x140d9860a: mov r9, rdx
    r9 = v3400;

    // 0x140d98633: mov rax, rcx
    rax = v3392;

    // 0x140d9863a: mov r11, rcx
    r11 = v3392;

    // 0x140d98691: mov r9, rcx
    r9 = v3392;

    // 0x140d986a0: mov rdi, rcx
    rdi = v3392;

    // 0x140d986ed: mov r12, qword ptr [rbp - 0x28]
    r12 = v2831;

    // 0x140d986f1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3095;

    // 0x140d98706: mov r14, qword ptr [rbp - 0x58]
    r14 = v3594;

    // 0x140d98733: mov r12, qword ptr [rbp - 0x38]
    r12 = v3400;

    // 0x140d9877f: btr r14, 0x3f
    r14 = v3844;

    // 0x140d98784: or r14, rax
    r14 = v3995;

    // 0x140d98795: mov r8, qword ptr [rbp - 0x60]
    r8 = v2921;

    // 0x140d98799: mov rsi, r8
    rsi = v4017;

    // 0x140d9879c: xor rsi, rdx
    rsi = t1;

    // 0x140d9879f: imul rsi, rdx
    rsi = t2;

    // 0x140d987a3: mov rcx, rsi
    rcx = v4028;

    // 0x140d987a6: shr rcx, 0x3c
    rcx = t3;

    // 0x140d987aa: mov rax, rsi
    rax = v4028;

    // 0x140d987ad: shr rax, 0x20
    rax = t4;

    // 0x140d987b1: shr rax, cl
    rax = t5;

    // 0x140d987be: mov r9, r8
    r9 = v4017;

    // 0x140d987c1: xor r9, rdi
    r9 = t6;

    // 0x140d987c4: imul r9, rdi
    r9 = t7;

    // 0x140d987c8: mov rcx, r9
    rcx = v4068;

    // 0x140d987cb: shr rcx, 0x3c
    rcx = t8;

    // 0x140d987cf: mov r13, r9
    r13 = v4068;

    // 0x140d987d2: shr r13, 0x20
    r13 = t9;

    // 0x140d987d6: shr r13, cl
    r13 = t10;

    // 0x140d987d9: xor rax, rsi
    rax = t11;

    // 0x140d987dc: imul rax, rdx
    rax = t12;

    // 0x140d987e0: xor r13, r9
    r13 = t13;

    // 0x140d987e3: imul r13, rdi
    r13 = t14;

    // 0x140d987f1: mov rsi, r8
    rsi = v4017;

    // 0x140d987f4: xor rsi, rdx
    rsi = t15;

    // 0x140d987f7: imul rsi, rdx
    rsi = t16;

    // 0x140d987fb: mov rcx, rsi
    rcx = v4130;

    // 0x140d987fe: shr rcx, 0x3c
    rcx = t17;

    // 0x140d98802: mov rdi, rsi
    rdi = v4130;

    // 0x140d98805: shr rdi, 0x20
    rdi = t18;

    // 0x140d98809: shr rdi, cl
    rdi = t19;

    // 0x140d9880c: xor rdi, rsi
    rdi = t20;

    // 0x140d9880f: imul rdi, rdx
    rdi = t21;

    // 0x140d98813: xor rdi, rax
    rdi = t22;

    // 0x140d98820: mov r10, r8
    r10 = v4017;

    // 0x140d98823: xor r10, r9
    r10 = t23;

    // 0x140d98826: imul r10, r9
    r10 = t24;

    // 0x140d9882a: mov rcx, r10
    rcx = v4188;

    // 0x140d9882d: shr rcx, 0x3c
    rcx = t25;

    // 0x140d98831: mov rsi, r10
    rsi = v4188;

    // 0x140d98834: shr rsi, 0x20
    rsi = t26;

    // 0x140d98838: shr rsi, cl
    rsi = t27;

    // 0x140d98845: xor rdx, rdi
    rdx = t28;

    // 0x140d98848: xor rsi, r10
    rsi = t29;

    // 0x140d9884b: imul rsi, r9
    rsi = t30;

    // 0x140d9884f: xor rsi, rax
    rsi = t31;

    // 0x140d9885c: mov r9, r8
    r9 = v4017;

    // 0x140d9885f: xor r9, rdi
    r9 = t32;

    // 0x140d98862: imul r9, rdi
    r9 = t33;

    // 0x140d98866: mov rcx, r9
    rcx = v4255;

    // 0x140d98869: shr rcx, 0x3c
    rcx = t34;

    // 0x140d9886d: mov r10, r9
    r10 = v4255;

    // 0x140d98870: shr r10, 0x20
    r10 = t35;

    // 0x140d98874: shr r10, cl
    r10 = t36;

    // 0x140d98881: xor rcx, rsi
    rcx = t37;

    // 0x140d98884: xor r10, r9
    r10 = t38;

    // 0x140d98887: imul r10, rdi
    r10 = t39;

    // 0x140d9888b: xor r13, rax
    r13 = t40;

    // 0x140d9888e: xor r10, rax
    r10 = t41;

    // 0x140d98891: mov r12, qword ptr [rbp - 0x98]
    r12 = v2982;

    // 0x140d98898: sub r14, r12
    r14 = t42;

    // 0x140d9889b: imul r14, qword ptr [rbp - 0x20]
    r14 = v4320;

    // 0x140d988a0: add r14, r12
    r14 = t43;

    // 0x140d988ad: add rsi, r13
    rsi = t44;

    // 0x140d988bf: sete dil
    rdi = t45;

    // 0x140d988c5: or rcx, rdx
    rcx = t46;

    // 0x140d988c8: sete al
    rax = t47;

    // 0x140d988cb: and edi, eax
    rdi = t48;

    // 0x140d988cd: mov r15, rdi
    r15 = v4386;

    // 0x140d988de: mov rdi, r8
    rdi = v4017;

    // 0x140d988e1: xor rdi, rax
    rdi = t49;

    // 0x140d988e4: imul rdi, rax
    rdi = t50;

    // 0x140d988e8: mov rcx, rdi
    rcx = v4417;

    // 0x140d988eb: shr rcx, 0x3c
    rcx = t51;

    // 0x140d988ef: mov rdx, rdi
    rdx = v4417;

    // 0x140d988f2: shr rdx, 0x20
    rdx = t52;

    // 0x140d988f6: shr rdx, cl
    rdx = t53;

    // 0x140d98903: mov r11, r8
    r11 = v4017;

    // 0x140d98906: xor r11, r10
    r11 = t54;

    // 0x140d98909: imul r11, r10
    r11 = t55;

    // 0x140d9890d: mov rcx, r11
    rcx = v4457;

    // 0x140d98910: shr rcx, 0x3c
    rcx = t56;

    // 0x140d98914: mov rbx, r11
    rbx = v4457;

    // 0x140d98917: shr rbx, 0x20
    rbx = t57;

    // 0x140d9891b: shr rbx, cl
    rbx = t58;

    // 0x140d9891e: xor rdx, rdi
    rdx = t59;

    // 0x140d98921: imul rdx, rax
    rdx = t60;

    // 0x140d98925: xor rbx, r11
    rbx = t61;

    // 0x140d98928: imul rbx, r10
    rbx = t62;

    // 0x140d9892c: xor rbx, rdx
    rbx = t63;

    // 0x140d98939: xor rax, rbx
    rax = t64;

    // 0x140d98946: mov r10, r8
    r10 = v4017;

    // 0x140d98949: xor r10, rdi
    r10 = t65;

    // 0x140d9894c: imul r10, rdi
    r10 = t66;

    // 0x140d98950: mov rcx, r10
    rcx = v4535;

    // 0x140d98953: shr rcx, 0x3c
    rcx = t67;

    // 0x140d98957: mov r11, r10
    r11 = v4535;

    // 0x140d9895a: shr r11, 0x20
    r11 = t68;

    // 0x140d9895e: shr r11, cl
    r11 = t69;

    // 0x140d98961: xor r11, r10
    r11 = t70;

    // 0x140d98964: imul r11, rdi
    r11 = t71;

    // 0x140d98968: xor r11, rdx
    r11 = t72;

    // 0x140d98975: xor rcx, r11
    rcx = t73;

    // 0x140d98978: imul rsi, r15
    rsi = t74;

    // 0x140d9897c: mov r10, qword ptr [rbp - 0x50]
    r10 = v2859;

    // 0x140d98983: mov r15, r10
    r15 = v4595;

    // 0x140d98986: mov r11, qword ptr [rbp - 0x18]
    r11 = v2887;

    // 0x140d9899b: sub r9, rsi
    r9 = t75;

    // 0x140d9899e: imul r9, rdi
    r9 = v4623;

    // 0x140d989a2: or rcx, rax
    rcx = t76;

    // 0x140d989a5: sete bl
    rbx = t77;

    // 0x140d989b2: mov rdi, r8
    rdi = v4017;

    // 0x140d989b5: xor rdi, rax
    rdi = t78;

    // 0x140d989b8: imul rdi, rax
    rdi = t79;

    // 0x140d989bc: mov rcx, rdi
    rcx = v4655;

    // 0x140d989bf: shr rcx, 0x3c
    rcx = t80;

    // 0x140d989c3: mov r10, rdi
    r10 = v4655;

    // 0x140d989c6: shr r10, 0x20
    r10 = t81;

    // 0x140d989ca: shr r10, cl
    r10 = t82;

    // 0x140d989cd: xor r10, rdi
    r10 = t83;

    // 0x140d989d0: imul r10, rax
    r10 = t84;

    // 0x140d989d4: and bl, r11b
    rbx = t85;

    // 0x140d989d7: xor r10, rdx
    r10 = t86;

    // 0x140d989e9: sete cl
    rcx = t87;

    // 0x140d989ec: mov rax, rcx
    rax = v4726;

    // 0x140d989f9: mov r10, r8
    r10 = v4017;

    // 0x140d989fc: xor r10, rdi
    r10 = t88;

    // 0x140d989ff: imul r10, rdi
    r10 = t89;

    // 0x140d98a03: mov rcx, r10
    rcx = v4741;

    // 0x140d98a06: shr rcx, 0x3c
    rcx = t90;

    // 0x140d98a0a: mov r11, r10
    r11 = v4741;

    // 0x140d98a0d: shr r11, 0x20
    r11 = t91;

    // 0x140d98a11: shr r11, cl
    r11 = t92;

    // 0x140d98a14: movzx ecx, bl
    rcx = t93;

    // 0x140d98a17: mov r8, rax
    r8 = v4728;

    // 0x140d98a1a: and r8d, ecx
    r8 = t94;

    // 0x140d98a24: xor r11, r10
    r11 = t95;

    // 0x140d98a27: imul r11, rdi
    r11 = t96;

    // 0x140d98a2b: xor r11, rdx
    r11 = t97;

    // 0x140d98a2e: add r9, rsi
    r9 = t98;

    // 0x140d98a31: mov rcx, r11
    rcx = v4806;

    // 0x140d98a34: sub rcx, r9
    rcx = t99;

    // 0x140d98a45: add rax, rcx
    rax = t100;

    // 0x140d98a48: imul rax, r8
    rax = t101;

    // 0x140d98a5a: mov r8, r12
    r8 = v4318;

    // 0x140d98a5d: mov rsi, r12
    rsi = v4318;

    // 0x140d98a60: xor rsi, rdx
    rsi = t102;

    // 0x140d98a63: imul rsi, rdx
    rsi = t103;

    // 0x140d98a67: mov rcx, rsi
    rcx = v4880;

    // 0x140d98a6a: shr rcx, 0x3c
    rcx = t104;

    // 0x140d98a6e: mov r12, rsi
    r12 = v4880;

    // 0x140d98a71: shr r12, 0x20
    r12 = t105;

    // 0x140d98a75: shr r12, cl
    r12 = t106;

    // 0x140d98a78: lea rcx, [r9 + rax]
    rcx = t107;

    // 0x140d98a86: sub r9, rcx
    r9 = t108;

    // 0x140d98a89: xor r12, rsi
    r12 = t109;

    // 0x140d98a8c: imul r12, rdx
    r12 = t110;

    // 0x140d98a9a: mov rdi, r8
    rdi = v4869;

    // 0x140d98a9d: xor rdi, rsi
    rdi = t111;

    // 0x140d98aa0: imul rdi, rsi
    rdi = t112;

    // 0x140d98aa4: mov rcx, rdi
    rcx = v4943;

    // 0x140d98aa7: shr rcx, 0x3c
    rcx = t113;

    // 0x140d98aab: mov rdx, rdi
    rdx = v4943;

    // 0x140d98aae: shr rdx, 0x20
    rdx = t114;

    // 0x140d98ab2: shr rdx, cl
    rdx = t115;

    // 0x140d98ab5: xor rdx, rdi
    rdx = t116;

    // 0x140d98ab8: imul rdx, rsi
    rdx = t117;

    // 0x140d98abc: xor rdx, r12
    rdx = t118;

    // 0x140d98ac9: mov rdi, r8
    rdi = v4869;

    // 0x140d98acc: xor rdi, rsi
    rdi = t119;

    // 0x140d98acf: imul rdi, rsi
    rdi = t120;

    // 0x140d98ad3: mov rcx, rdi
    rcx = v5001;

    // 0x140d98ad6: shr rcx, 0x3c
    rcx = t121;

    // 0x140d98ada: mov r10, rdi
    r10 = v5001;

    // 0x140d98add: shr r10, 0x20
    r10 = t122;

    // 0x140d98ae1: shr r10, cl
    r10 = t123;

    // 0x140d98aee: xor rcx, rdx
    rcx = t124;

    // 0x140d98af1: xor r10, rdi
    r10 = t125;

    // 0x140d98af4: imul r10, rsi
    r10 = t126;

    // 0x140d98af8: xor r10, r12
    r10 = t127;

    // 0x140d98b05: xor rdx, r10
    rdx = t128;

    // 0x140d98b0b: mov rax, qword ptr [rbp - 0x20]
    rax = v3187;

    // 0x140d98b18: imul r9, rsi
    r9 = v4913;

    // 0x140d98b23: or rdx, rcx
    rdx = t129;

    // 0x140d98b26: sete dl
    rdx = t130;

    // 0x140d98b33: mov rdi, r8
    rdi = v4869;

    // 0x140d98b36: mov r9, r8
    r9 = v4869;

    // 0x140d98b39: xor rdi, rsi
    rdi = t131;

    // 0x140d98b3c: imul rdi, rsi
    rdi = t132;

    // 0x140d98b40: mov rcx, rdi
    rcx = v5127;

    // 0x140d98b43: shr rcx, 0x3c
    rcx = t133;

    // 0x140d98b47: mov r10, rdi
    r10 = v5127;

    // 0x140d98b4a: shr r10, 0x20
    r10 = t134;

    // 0x140d98b4e: shr r10, cl
    r10 = t135;

    // 0x140d98b51: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3358;

    // 0x140d98b55: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3373;

    // 0x140d98b60: and dl, al
    rdx = t136;

    // 0x140d98b62: xor r10, rdi
    r10 = t137;

    // 0x140d98b65: imul r10, rsi
    r10 = t138;

    // 0x140d98b69: xor r10, r12
    r10 = t139;

    // 0x140d98b7e: sete al
    rax = t140;

    // 0x140d98b81: movzx ecx, dl
    rcx = t141;

    // 0x140d98b84: and eax, ecx
    rax = t142;

    // 0x140d98b86: mov rsi, rax
    rsi = v5215;

    // 0x140d98b89: sub r13, qword ptr [rbp - 0x68]
    r13 = t143;

    // 0x140d98b97: add rcx, r13
    rcx = t144;

    // 0x140d98b9a: mov r13, qword ptr [rbp - 0x88]
    r13 = v4777;

    // 0x140d98ba1: mov rbx, r13
    rbx = v5242;

    // 0x140d98ba4: mov rax, qword ptr [rbp - 0x38]
    rax = v4603;

    // 0x140d98ba8: or rbx, rax
    rbx = t145;

    // 0x140d98bab: mov r14, qword ptr [rbp - 0x10]
    r14 = v4386;

    // 0x140d98baf: imul rcx, r14
    rcx = t146;

    // 0x140d98bba: sub rdi, rcx
    rdi = t147;

    // 0x140d98bbd: imul rdi, rax
    rdi = v5263;

    // 0x140d98bc1: add rdi, rcx
    rdi = t148;

    // 0x140d98bc8: sub r11, rdi
    r11 = t149;

    // 0x140d98bd5: add r8, r11
    r8 = t150;

    // 0x140d98bd8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2859;

    // 0x140d98be3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2887;

    // 0x140d98bed: or ecx, r13d
    rcx = t151;

    // 0x140d98bf3: mov r11, r13
    r11 = v5242;

    // 0x140d98bf6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2831;

    // 0x140d98bfa: mov r13, qword ptr [rbp - 0x48]
    r13 = v2805;

    // 0x140d98bfe: sub rcx, r13
    rcx = t152;

    // 0x140d98c01: mov r15, qword ptr [rbp - 0x80]
    r15 = v5077;

    // 0x140d98c05: mov rdi, r15
    rdi = v5365;

    // 0x140d98c08: or rdi, r14
    rdi = t153;

    // 0x140d98c0b: or rdi, rsi
    rdi = t154;

    // 0x140d98c0e: or rdi, rbx
    rdi = t155;

    // 0x140d98c11: imul rcx, rdi
    rcx = t156;

    // 0x140d98c15: add rcx, r13
    rcx = t157;

    // 0x140d98c1c: mov rcx, r9
    rcx = v5118;

    // 0x140d98c1f: sub r13, r9
    r13 = t158;

    // 0x140d98c2a: or r9, rsi
    r9 = v5222;

    // 0x140d98c2d: mov r10, rsi
    r10 = v5222;

    // 0x140d98c34: imul r13, r9
    r13 = t159;

    // 0x140d98c38: add r13, rcx
    r13 = t160;

    // 0x140d98c3b: mov rax, rcx
    rax = v5413;

    // 0x140d98c48: xor rax, rcx
    rax = t161;

    // 0x140d98c4b: imul rax, rcx
    rax = t162;

    // 0x140d98c4f: mov rcx, rax
    rcx = v5475;

    // 0x140d98c52: shr rcx, 0x3c
    rcx = t163;

    // 0x140d98c56: mov rdx, rax
    rdx = v5475;

    // 0x140d98c59: shr rdx, 0x20
    rdx = t164;

    // 0x140d98c5d: shr rdx, cl
    rdx = t165;

    // 0x140d98c60: imul r8, r11
    r8 = t166;

    // 0x140d98c72: imul rsi, r14
    rsi = t167;

    // 0x140d98c80: add r14, rsi
    r14 = t168;

    // 0x140d98c83: imul r14, rbx
    r14 = t169;

    // 0x140d98c87: sub rsi, r14
    rsi = t170;

    // 0x140d98c94: add rbx, rsi
    rbx = t171;

    // 0x140d98c97: imul rbx, r15
    rbx = v5549;

    // 0x140d98c9b: xor rdx, rax
    rdx = t172;

    // 0x140d98ca8: imul rdx, rax
    rdx = t173;

    // 0x140d98cac: xor rdx, r12
    rdx = t174;

    // 0x140d98caf: mov rax, rdx
    rax = v5574;

    // 0x140d98cb2: mov r8, qword ptr [rbp - 0x78]
    r8 = v4813;

    // 0x140d98cb6: sub rax, r8
    rax = t175;

    // 0x140d98cb9: mov r11, qword ptr [rbp - 0x30]
    r11 = v4852;

    // 0x140d98cbd: sub rax, r11
    rax = t176;

    // 0x140d98cc0: mov r12, qword ptr [rbp - 0x90]
    r12 = v5090;

    // 0x140d98cc7: sub rax, r12
    rax = t177;

    // 0x140d98cd4: add rcx, rax
    rcx = t178;

    // 0x140d98cd7: add r8, qword ptr [rbp - 0x70]
    r8 = t179;

    // 0x140d98cdb: add r8, r11
    r8 = t180;

    // 0x140d98cde: add r8, r12
    r8 = t181;

    // 0x140d98ceb: add r11, r8
    r11 = t182;

    // 0x140d98cee: imul rcx, r10
    rcx = t183;

    // 0x140d98cf2: add r11, rcx
    r11 = t184;

    // 0x140d98cf5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x140d98d0f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2859;

    // 0x140d98d16: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2818;

    // 0x140d98d1d: sub r15, rax
    r15 = t185;

    // 0x140d98d2a: add rcx, r15
    rcx = t186;

    // 0x140d98d3a: imul rcx, r9
    rcx = t187;

    // 0x140d98d3e: add r15, rcx
    r15 = t188;

    // 0x140d98d46: mov rax, qword ptr [rbp - 0x28]
    rax = v5394;

    // 0x140d98d6c: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2844;

    // 0x140d98d83: imul rcx, rdi
    rcx = t189;

    // 0x140d98d87: add r15, rcx
    r15 = t190;

    // 0x140d98d92: mov rax, qword ptr [rbp - 0x60]
    rax = v2921;

    // 0x140d98d96: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2969;

    // 0x140d98d9d: sub rax, rcx
    rax = t191;

    // 0x140d98da0: imul rax, rdi
    rax = t192;

    // 0x140d98da4: add rax, rcx
    rax = t193;

    // 0x140d98daf: mov rax, qword ptr [rbp - 0xb8]
    rax = v2954;

    // 0x140d98db6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3997;

    // 0x140d98dbd: imul rax, r9
    rax = t194;

    // 0x140d98dc1: add rax, rcx
    rax = t195;

    // 0x140d98dcc: mov rax, qword ptr [rbp - 0xc8]
    rax = v3125;

    // 0x140d98dd6: add rax, qword ptr [rbp - 0xd8]
    rax = t196;

    // 0x140d98ddd: imul rax, rdi
    rax = t197;

    // 0x140d98de1: add rax, qword ptr [rbp - 0xb0]
    rax = t198;

    // 0x140d98dfd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2995;

    // 0x140d98e04: sub rdi, rax
    rdi = t199;

    // 0x140d98e11: add rcx, rdi
    rcx = t200;

    // 0x140d98e14: imul rcx, r9
    rcx = t201;

    // 0x140d98e25: add rdi, rcx
    rdi = t202;

    // 0x140d98e5a: mov r15, qword ptr [rbp - 0x10]
    r15 = v4386;

    // 0x140d98e5e: mov r8d, r15d
    r8 = t48;

    // 0x140d98e61: imul r8d, edi
    r8 = t203;

    // 0x140d98e65: add ecx, r8d
    rcx = t204;

    // 0x140d98e68: sub edi, r8d
    rdi = t205;

    // 0x140d98e6e: sub r8d, ecx
    r8 = t206;

    // 0x140d98e71: add r8d, 0x90128157
    r8 = t207;

    // 0x140d98e78: mov r13d, dword ptr [rbp - 0x18]
    r13 = t151;

    // 0x140d98e7c: imul r8d, r13d
    r8 = t208;

    // 0x140d98e80: sub edi, r8d
    rdi = t209;

    // 0x140d98e83: add r8d, ecx
    r8 = t210;

    // 0x140d98e86: mov r9, qword ptr [rbp - 0x40]
    r9 = v5222;

    // 0x140d98e8a: imul edi, r9d
    rdi = t211;

    // 0x140d98e8e: lea ecx, [rdi + r8]
    rcx = t212;

    // 0x140d98e92: add ecx, 0x6fed7ea9
    rcx = t213;

    // 0x140d98ea0: mov r8, r10
    r8 = v5695;

    // 0x140d98eb2: mov edi, r15d
    rdi = t48;

    // 0x140d98eb5: mov r10, r15
    r10 = v6043;

    // 0x140d98eb8: imul edi, ecx
    rdi = t214;

    // 0x140d98ebf: add r8d, edi
    r8 = t215;

    // 0x140d98ec2: sub eax, r8d
    rax = t216;

    // 0x140d98ec5: add eax, 0x29ae8a2e
    rax = t217;

    // 0x140d98eca: imul eax, r13d
    rax = t218;

    // 0x140d98ece: sub ecx, edi
    rcx = t219;

    // 0x140d98ed0: sub ecx, eax
    rcx = t220;

    // 0x140d98ed2: add eax, r8d
    rax = t221;

    // 0x140d98ed5: mov r15, r9
    r15 = v6115;

    // 0x140d98ed8: imul ecx, r15d
    rcx = t222;

    // 0x140d98edc: add eax, ecx
    rax = t223;

    // 0x140d98ede: add eax, 0xd65175d2
    rax = t224;

    // 0x140d98eeb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2846;

    // 0x140d98eef: mov r9, qword ptr [rbp - 0x20]
    r9 = v5275;

    // 0x140d98ef3: sub rdx, r9
    rdx = t225;

    // 0x140d98ef6: sub rdx, rcx
    rdx = t226;

    // 0x140d98ef9: mov r8, qword ptr [rbp - 0x48]
    r8 = v5504;

    // 0x140d98efd: sub rdx, r8
    rdx = t227;

    // 0x140d98f0a: add rax, rdx
    rax = t228;

    // 0x140d98f0d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x140d98f14: mov rdx, rcx
    rdx = v6267;

    // 0x140d98f17: add rdi, r9
    rdi = t229;

    // 0x140d98f1a: add rdi, r8
    rdi = t230;

    // 0x140d98f27: add rcx, rdi
    rcx = t231;

    // 0x140d98f2a: imul rax, r15
    rax = t232;

    // 0x140d98f2e: add rcx, rax
    rcx = t233;

    // 0x140d98f31: mov rax, r10
    rax = v6162;

    // 0x140d98f46: imul rax, rcx
    rax = t234;

    // 0x140d98f4a: sub rsi, rbx
    rsi = t235;

    // 0x140d98f4d: add rsi, rcx
    rsi = t236;

    // 0x140d98f50: imul rsi, r15
    rsi = t237;

    // 0x140d98f54: add rax, rdx
    rax = t238;

    // 0x140d98f57: add rax, r14
    rax = t239;

    // 0x140d98f5a: add rax, rbx
    rax = t240;

    // 0x140d98f5d: add rax, rsi
    rax = t241;

    // 0x140d98f6a: add rcx, rax
    rcx = t242;

    // 0x140d98f6d: add rcx, r11
    rcx = t243;

    // 0x140d98f77: pop rbp
    rbp = v2057;

    // 0x1403ece89: mov rsp, r12
    rsp = v5669;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5456;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5738;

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
    rsi = v5757;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5848;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5883;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5924;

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
    rdx = v5986;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ece99: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x1403964bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14119d3b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14119d3c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d983db: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d983ea: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x81;
    *(uint8_t*)0x7fff001fedc6 = 0x20;
    *(uint8_t*)0x7fff001fedc5 = 0x40;
    *(uint8_t*)0x7fff001fedc4 = 0x58;
    *(uint8_t*)0x7fff001fedc3 = 0x59;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0x26;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140d983f3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140d983fc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t335;
    *(uint8_t*)0x7fff001fed4e = t336;
    *(uint8_t*)0x7fff001fed4d = t337;
    *(uint8_t*)0x7fff001fed4c = t338;
    *(uint8_t*)0x7fff001fed4b = t339;
    *(uint8_t*)0x7fff001fed4a = t340;
    *(uint8_t*)0x7fff001fed49 = t341;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x140d9840b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x140d9841f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x140d98444: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x721b909f8d2965c0;

    // 0x140d98473: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v2921;

    // 0x140d98491: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v2956;

    // 0x140d984a0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t363;
    *(uint8_t*)0x7fff001fed66 = t364;
    *(uint8_t*)0x7fff001fed65 = t365;
    *(uint8_t*)0x7fff001fed64 = t366;
    *(uint8_t*)0x7fff001fed63 = t367;
    *(uint8_t*)0x7fff001fed62 = t368;
    *(uint8_t*)0x7fff001fed61 = t369;
    *(uint64_t*)0x7fff001fed60 = v2969;

    // 0x140d984af: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v2982;

    // 0x140d984be: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v2995;

    // 0x140d984cf: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed47 = t356;
    *(uint8_t*)0x7fff001fed46 = t357;
    *(uint8_t*)0x7fff001fed45 = t358;
    *(uint8_t*)0x7fff001fed44 = t359;
    *(uint8_t*)0x7fff001fed43 = t360;
    *(uint8_t*)0x7fff001fed42 = t361;
    *(uint8_t*)0x7fff001fed41 = t362;
    *(uint64_t*)0x7fff001fed40 = v2956;

    // 0x140d984dd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xe6;
    *(uint8_t*)0x7fff001fede6 = 0xf3;
    *(uint8_t*)0x7fff001fede5 = 0xc4;
    *(uint8_t*)0x7fff001fede4 = 0x26;
    *(uint8_t*)0x7fff001fede3 = 0xcd;
    *(uint8_t*)0x7fff001fede2 = 0x9f;
    *(uint8_t*)0x7fff001fede1 = 0x1d;
    *(uint64_t*)0x7fff001fede0 = v2859;

    // 0x140d984f7: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2887;

    // 0x140d98502: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x140d9850c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3095;

    // 0x140d9852a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x77;
    *(uint8_t*)0x7fff001fed6e = 0x99;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0xf1;
    *(uint8_t*)0x7fff001fed6b = 0x8b;
    *(uint8_t*)0x7fff001fed6a = 0x8a;
    *(uint8_t*)0x7fff001fed69 = 0x14;
    *(uint64_t*)0x7fff001fed68 = v3125;

    // 0x140d98542: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2fe9236e0785121d;

    // 0x140d98545: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140d98555: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2fe9236e0785121e;

    // 0x140d9855e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3187;

    // 0x140d98598: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x88;
    *(uint8_t*)0x7fff001fed86 = 0x66;
    *(uint8_t*)0x7fff001fed85 = 0xaf;
    *(uint8_t*)0x7fff001fed84 = 0xd;
    *(uint8_t*)0x7fff001fed83 = 0x74;
    *(uint8_t*)0x7fff001fed82 = 0x95;
    *(uint8_t*)0x7fff001fed81 = 0xdb;
    *(uint64_t*)0x7fff001fed80 = v3249;

    // 0x140d985cb: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2954;

    // 0x140d985f7: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3358;

    // 0x140d985fe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xed;
    *(uint64_t*)0x7fff001fed90 = v3373;

    // 0x140d9860d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3400;

    // 0x140d9864b: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d98654: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d98660: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140d9866e: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140d98687: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3594;

    // 0x140d986b0: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d986c1: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d986dc: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d986f5: mov qword ptr [rsi + r14], r12
    *(uint8_t*)0x7fff001fed47 = t384;
    *(uint8_t*)0x7fff001fed46 = t385;
    *(uint8_t*)0x7fff001fed45 = t386;
    *(uint8_t*)0x7fff001fed44 = t387;
    *(uint8_t*)0x7fff001fed43 = t388;
    *(uint8_t*)0x7fff001fed42 = t389;
    *(uint8_t*)0x7fff001fed41 = t390;
    *(uint64_t*)0x7fff001fed40 = v3760;

    // 0x140d98742: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9874c: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d98756: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d98767: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d98787: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x29;
    *(uint8_t*)0x7fff001fedde = 0x89;
    *(uint8_t*)0x7fff001feddd = 0x18;
    *(uint8_t*)0x7fff001feddc = 0x10;
    *(uint8_t*)0x7fff001feddb = 0x89;
    *(uint8_t*)0x7fff001fedda = 0xe8;
    *(uint8_t*)0x7fff001fedd9 = 0x7f;
    *(uint64_t*)0x7fff001fedd8 = v3997;

    // 0x140d988bc: cmp r10, rax
    *(bytes<0>*)<sym> = t391;

    // 0x140d988cb: and edi, eax
    *(bytes<0>*)<sym> = t392;

    // 0x140d988d0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v4386;

    // 0x140d9898d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4603;

    // 0x140d989e6: cmp r10, rax
    *(bytes<0>*)<sym> = t400;

    // 0x140d98a14: movzx ecx, bl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x140d98a1a: and r8d, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x140d98a1d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t404;
    *(uint8_t*)0x7fff001fedae = t405;
    *(uint8_t*)0x7fff001fedad = t406;
    *(uint8_t*)0x7fff001fedac = t407;
    *(uint8_t*)0x7fff001fedab = t408;
    *(uint8_t*)0x7fff001fedaa = t409;
    *(uint8_t*)0x7fff001feda9 = t410;
    *(uint64_t*)0x7fff001feda8 = v4777;

    // 0x140d98a37: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t411;
    *(uint8_t*)0x7fff001fedbe = t412;
    *(uint8_t*)0x7fff001fedbd = t413;
    *(uint8_t*)0x7fff001fedbc = t414;
    *(uint8_t*)0x7fff001fedbb = t415;
    *(uint8_t*)0x7fff001fedba = t416;
    *(uint8_t*)0x7fff001fedb9 = t417;
    *(uint64_t*)0x7fff001fedb8 = v4813;

    // 0x140d98a4c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v4852;

    // 0x140d98b14: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5077;

    // 0x140d98b1c: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t425;
    *(uint8_t*)0x7fff001feda6 = t426;
    *(uint8_t*)0x7fff001feda5 = t427;
    *(uint8_t*)0x7fff001feda4 = t428;
    *(uint8_t*)0x7fff001feda3 = t429;
    *(uint8_t*)0x7fff001feda2 = t430;
    *(uint8_t*)0x7fff001feda1 = t431;
    *(uint64_t*)0x7fff001feda0 = v5090;

    // 0x140d98b5c: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = t432;
    *(uint8_t*)0x7fff001ff00e = t433;
    *(uint8_t*)0x7fff001ff00d = t434;
    *(uint8_t*)0x7fff001ff00c = t435;
    *(uint8_t*)0x7fff001ff00b = t436;
    *(uint8_t*)0x7fff001ff00a = t437;
    *(uint8_t*)0x7fff001ff009 = t438;
    *(uint64_t*)0x7fff001ff008 = v4332;

    // 0x140d98b76: cmp r10, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x140d98b81: movzx ecx, dl
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x140d98b84: and eax, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x140d98bc4: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v5275;

    // 0x140d98bed: or ecx, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x140d98bf0: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t451;
    *(uint8_t*)0x7fff001fee1a = t452;
    *(uint8_t*)0x7fff001fee19 = t453;
    *(uint32_t*)0x7fff001fee18 = v5336;

    // 0x140d98c18: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t454;
    *(uint8_t*)0x7fff001fee0e = t455;
    *(uint8_t*)0x7fff001fee0d = t456;
    *(uint8_t*)0x7fff001fee0c = t457;
    *(uint8_t*)0x7fff001fee0b = t458;
    *(uint8_t*)0x7fff001fee0a = t459;
    *(uint8_t*)0x7fff001fee09 = t460;
    *(uint64_t*)0x7fff001fee08 = v5394;

    // 0x140d98c30: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t461;
    *(uint8_t*)0x7fff001fedf6 = t462;
    *(uint8_t*)0x7fff001fedf5 = t463;
    *(uint8_t*)0x7fff001fedf4 = t464;
    *(uint8_t*)0x7fff001fedf3 = t465;
    *(uint8_t*)0x7fff001fedf2 = t466;
    *(uint8_t*)0x7fff001fedf1 = t467;
    *(uint64_t*)0x7fff001fedf0 = v5222;

    // 0x140d98c64: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v5504;

    // 0x140d98cfc: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t475;
    *(uint8_t*)0x7fff001fee46 = t476;
    *(uint8_t*)0x7fff001fee45 = t477;
    *(uint8_t*)0x7fff001fee44 = t478;
    *(uint8_t*)0x7fff001fee43 = t479;
    *(uint8_t*)0x7fff001fee42 = t480;
    *(uint8_t*)0x7fff001fee41 = t481;
    *(uint64_t*)0x7fff001fee40 = v5661;

    // 0x140d98d00: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v5456;

    // 0x140d98d41: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t489;
    *(uint8_t*)0x7fff001fee76 = t490;
    *(uint8_t*)0x7fff001fee75 = t491;
    *(uint8_t*)0x7fff001fee74 = t492;
    *(uint8_t*)0x7fff001fee73 = t493;
    *(uint8_t*)0x7fff001fee72 = t494;
    *(uint8_t*)0x7fff001fee71 = t495;
    *(uint64_t*)0x7fff001fee70 = v5738;

    // 0x140d98d4a: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t496;
    *(uint8_t*)0x7fff001feece = t497;
    *(uint8_t*)0x7fff001feecd = t498;
    *(uint8_t*)0x7fff001feecc = t499;
    *(uint8_t*)0x7fff001feecb = t500;
    *(uint8_t*)0x7fff001feeca = t501;
    *(uint8_t*)0x7fff001feec9 = t502;
    *(uint64_t*)0x7fff001feec8 = v5757;

    // 0x140d98d8a: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t503;
    *(uint8_t*)0x7fff001feeee = t504;
    *(uint8_t*)0x7fff001feeed = t505;
    *(uint8_t*)0x7fff001feeec = t506;
    *(uint8_t*)0x7fff001feeeb = t507;
    *(uint8_t*)0x7fff001feeea = t508;
    *(uint8_t*)0x7fff001feee9 = t509;
    *(uint64_t*)0x7fff001feee8 = v5813;

    // 0x140d98da7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t510;
    *(uint8_t*)0x7fff001fef2e = t511;
    *(uint8_t*)0x7fff001fef2d = t512;
    *(uint8_t*)0x7fff001fef2c = t513;
    *(uint8_t*)0x7fff001fef2b = t514;
    *(uint8_t*)0x7fff001fef2a = t515;
    *(uint8_t*)0x7fff001fef29 = t516;
    *(uint64_t*)0x7fff001fef28 = v5848;

    // 0x140d98dc4: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
    *(uint64_t*)0x7fff001fef30 = v5883;

    // 0x140d98de8: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v5924;

    // 0x140d98e28: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t531;
    *(uint8_t*)0x7fff001fefb6 = t532;
    *(uint8_t*)0x7fff001fefb5 = t533;
    *(uint8_t*)0x7fff001fefb4 = t534;
    *(uint8_t*)0x7fff001fefb3 = t535;
    *(uint8_t*)0x7fff001fefb2 = t536;
    *(uint8_t*)0x7fff001fefb1 = t537;
    *(uint64_t*)0x7fff001fefb0 = v5986;

    // 0x140d98e61: imul r8d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x140d98e65: add ecx, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x140d98e68: sub edi, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x140d98e6e: sub r8d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x140d98e71: add r8d, 0x90128157
    *(bytes<0>*)<sym> = t542;

    // 0x140d98e7c: imul r8d, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x140d98e80: sub edi, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x140d98e83: add r8d, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x140d98e8a: imul edi, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140d98e8e: lea ecx, [rdi + r8]
    *(bytes<0>*)<sym> = t547;

    // 0x140d98e92: add ecx, 0x6fed7ea9
    *(bytes<0>*)<sym> = t548;

    // 0x140d98e98: mov dword ptr [r12 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t549;
    *(uint8_t*)0x7fff001fefda = t550;
    *(uint8_t*)0x7fff001fefd9 = t551;
    *(uint32_t*)0x7fff001fefd8 = v6125;

    // 0x140d98eb8: imul edi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x140d98ebf: add r8d, edi
    *(bytes<0>*)<sym> = t553;

    // 0x140d98ec2: sub eax, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x140d98ec5: add eax, 0x29ae8a2e
    *(bytes<0>*)<sym> = t555;

    // 0x140d98eca: imul eax, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x140d98ece: sub ecx, edi
    *(bytes<0>*)<sym> = t557;

    // 0x140d98ed0: sub ecx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x140d98ed2: add eax, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x140d98ed8: imul ecx, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x140d98edc: add eax, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x140d98ede: add eax, 0xd65175d2
    *(bytes<0>*)<sym> = t562;

    // 0x140d98ee3: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t563;
    *(uint8_t*)0x7fff001fefde = t564;
    *(uint8_t*)0x7fff001fefdd = t565;
    *(uint8_t*)0x7fff001fefdc = t566;
    *(uint32_t*)0x7fff001fefdc = v6251;

    // 0x140d98f34: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v6349;

    // 0x1403ece8c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1403ece91;

    // 0x1403ece99: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1403ece9d;

    // 0x2989181089e87f88: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t574;
    *(uint8_t*)0x2989181089e87f88 = t574;

    // 0x2989181089e87f8a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t575;
    *(uint8_t*)0x2989181089e87f88 = t575;

    // 0x2989181089e87f8c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t576;
    *(uint8_t*)0x2989181089e87f88 = t576;

    // 0x2989181089e87f8e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t577;
    *(uint8_t*)0x2989181089e87f88 = t577;

    // 0x2989181089e87f90: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t578;
    *(uint8_t*)0x2989181089e87f88 = t578;

    // 0x2989181089e87f92: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t579;
    *(uint8_t*)0x2989181089e87f88 = t579;

    // 0x2989181089e87f94: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t580;
    *(uint8_t*)0x2989181089e87f88 = t580;

    // 0x2989181089e87f96: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t581;
    *(uint8_t*)0x2989181089e87f88 = t581;

    // 0x2989181089e87f98: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t582;
    *(uint8_t*)0x2989181089e87f88 = t582;

    // 0x2989181089e87f9a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t583;
    *(uint8_t*)0x2989181089e87f88 = t583;

    // 0x2989181089e87f9c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t584;
    *(uint8_t*)0x2989181089e87f88 = t584;

    // 0x2989181089e87f9e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t585;
    *(uint8_t*)0x2989181089e87f88 = t585;

    // 0x2989181089e87fa0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t586;
    *(uint8_t*)0x2989181089e87f88 = t586;

    // 0x2989181089e87fa2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t587;
    *(uint8_t*)0x2989181089e87f88 = t587;

    // 0x2989181089e87fa4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t588;
    *(uint8_t*)0x2989181089e87f88 = t588;

    // 0x2989181089e87fa6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t589;
    *(uint8_t*)0x2989181089e87f88 = t589;

    // 0x2989181089e87fa8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t590;
    *(uint8_t*)0x2989181089e87f88 = t590;

    // 0x2989181089e87faa: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t591;
    *(uint8_t*)0x2989181089e87f88 = t591;

    // 0x2989181089e87fac: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t592;
    *(uint8_t*)0x2989181089e87f88 = t592;

    // 0x2989181089e87fae: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t593;
    *(uint8_t*)0x2989181089e87f88 = t593;

    // 0x2989181089e87fb0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t594;
    *(uint8_t*)0x2989181089e87f88 = t594;

    // 0x2989181089e87fb2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t595;
    *(uint8_t*)0x2989181089e87f88 = t595;

    // 0x2989181089e87fb4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t596;
    *(uint8_t*)0x2989181089e87f88 = t596;

    // 0x2989181089e87fb6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t597;
    *(uint8_t*)0x2989181089e87f88 = t597;

    // 0x2989181089e87fb8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t598;
    *(uint8_t*)0x2989181089e87f88 = t598;

    // 0x2989181089e87fba: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t599;
    *(uint8_t*)0x2989181089e87f88 = t599;

    // 0x2989181089e87fbc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t600;
    *(uint8_t*)0x2989181089e87f88 = t600;

    // 0x2989181089e87fbe: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t601;
    *(uint8_t*)0x2989181089e87f88 = t601;

    // 0x2989181089e87fc0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t602;
    *(uint8_t*)0x2989181089e87f88 = t602;

    // 0x2989181089e87fc2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t603;
    *(uint8_t*)0x2989181089e87f88 = t603;

    // 0x2989181089e87fc4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t604;
    *(uint8_t*)0x2989181089e87f88 = t604;

    // 0x2989181089e87fc6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t605;
    *(uint8_t*)0x2989181089e87f88 = t605;

    // 0x2989181089e87fc8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t606;
    *(uint8_t*)0x2989181089e87f88 = t606;

    // 0x2989181089e87fca: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t607;
    *(uint8_t*)0x2989181089e87f88 = t607;

    // 0x2989181089e87fcc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t608;
    *(uint8_t*)0x2989181089e87f88 = t608;

    // 0x2989181089e87fce: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t609;
    *(uint8_t*)0x2989181089e87f88 = t609;

    // 0x2989181089e87fd0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t610;
    *(uint8_t*)0x2989181089e87f88 = t610;

    // 0x2989181089e87fd2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t611;
    *(uint8_t*)0x2989181089e87f88 = t611;

    // 0x2989181089e87fd4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t612;
    *(uint8_t*)0x2989181089e87f88 = t612;

    // 0x2989181089e87fd6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t613;
    *(uint8_t*)0x2989181089e87f88 = t613;

    // 0x2989181089e87fd8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t614;
    *(uint8_t*)0x2989181089e87f88 = t614;

    // 0x2989181089e87fda: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t615;
    *(uint8_t*)0x2989181089e87f88 = t615;

    // 0x2989181089e87fdc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t616;
    *(uint8_t*)0x2989181089e87f88 = t616;
```
