# Devirtualized pseudocode — chain bdll_1803e30e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e30e0` |
| seed | `0xcafeff0a6bc95e0c` |
| insns_emulated | `3538` |
| expected_insns | `840` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948934` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 869 |
| raw mem_writes | 6213 |
| stmts after lifting | 2024 |
| constant-only writes before fold | 963 |
| constant-only writes after fold  | 963 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 488 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948936
```

## CSE common sub-expressions

```
    t1 = (v2848 * v2818)
    t2 = (v2856 + v2805)
    t3 = (v2870 ^ v2868)
    t4 = (v2872 * v2868)
    t5 = (v2883 >> 0x3c)
    t6 = (v2892 >> 0x20)
    t7 = (v2894 >> (zext<64>(extract<7:0>(v2885)) & 0x3f))
    t8 = (v2831 - v2835)
    t9 = (v2901 ^ v2879)
   t10 = (v2916 * v2868)
   t11 = (v2929 ^ v2927)
   t12 = (v2931 * v2927)
   t13 = (v2942 >> 0x3c)
   t14 = (v2951 >> 0x20)
   t15 = (v2953 >> (zext<64>(extract<7:0>(v2944)) & 0x3f))
   t16 = (v2960 ^ v2938)
   t17 = (v2967 * v2927)
   t18 = (v2923 ^ v2974)
   t19 = (v2985 ^ v2978)
   t20 = (v2996 ^ v2994)
   t21 = (v2998 * v2994)
   t22 = (v3009 >> 0x3c)
   t23 = (v3018 >> 0x20)
   t24 = (v3020 >> (zext<64>(extract<7:0>(v3011)) & 0x3f))
   t25 = (v3027 ^ v3005)
   t26 = (v3034 * v2994)
   t27 = (v3041 ^ v2974)
   t28 = (v3052 ^ v3045)
   t29 = (v3054 | v2987)
   t30 = concat(0x0, ((v3073 == 1) ? 0x1 : 0x0))
   t31 = (v3079 ^ v3077)
   t32 = (v3081 * v3077)
   t33 = (v3092 >> 0x3c)
   t34 = (v3101 >> 0x20)
   t35 = (v3103 >> (zext<64>(extract<7:0>(v3094)) & 0x3f))
   t36 = (v3110 ^ v3088)
   t37 = (v3117 * v3077)
   t38 = (v3124 ^ v2974)
   t39 = concat(0x0, ((v3150 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3154)
   t41 = (v2908 * v3155)
   t42 = (v3162 + v2782)
   t43 = (v3194 + 0xffffffffffffff10)
   t44 = (v3221 - v3202)
   t45 = (v3233 + v3223)
   t46 = (v3285 - v3202)
   t47 = (v3289 - v3249)
   t48 = (v3249 + v3202)
   t49 = (v2860 ^ v3396)
   t50 = (v3398 * v3396)
   t51 = (v3409 >> 0x3c)
   t52 = (v3418 >> 0x20)
   t53 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t54 = (v3427 ^ v3405)
   t55 = (v3453 * v3396)
   t56 = (v3501 ^ v2974)
   t57 = (v3694 + v3505)
   t58 = (v3825 ^ v3823)
   t59 = (v3827 * v3823)
   t60 = (v3838 >> 0x3c)
   t61 = (v3847 >> 0x20)
   t62 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t63 = (v3865 ^ v3863)
   t64 = (v3867 * v3863)
   t65 = (v3878 >> 0x3c)
   t66 = (v3887 >> 0x20)
   t67 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t68 = (v3856 ^ v3834)
   t69 = (v3903 * v3823)
   t70 = (v3896 ^ v3874)
   t71 = (v3914 * v3863)
   t72 = (v3921 ^ v3910)
   t73 = (v3932 ^ v3925)
   t74 = (v3943 ^ v3941)
   t75 = (v3945 * v3941)
   t76 = (v3956 >> 0x3c)
   t77 = (v3965 >> 0x20)
   t78 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t79 = (v3974 ^ v3952)
   t80 = (v3981 * v3941)
   t81 = (v3988 ^ v3910)
   t82 = (v3999 ^ v3992)
   t83 = (v3696 * v3806)
   t84 = (v4034 - v4008)
   t85 = (v4001 | v3934)
   t86 = concat(extract<63:8>(v3952), ((v4053 == 1) ? 0x1 : 0x0))
   t87 = (v4059 ^ v4057)
   t88 = (v4061 * v4057)
   t89 = (v4072 >> 0x3c)
   t90 = (v4081 >> 0x20)
   t91 = (v4083 >> (zext<64>(extract<7:0>(v4074)) & 0x3f))
   t92 = (v4090 ^ v4068)
   t93 = (v4097 * v4057)
   t94 = concat(0x0, (0x1 & ((v4053 == 1) ? 0x1 : 0x0)))
   t95 = (v4104 ^ v3910)
   t96 = concat(0x0, ((v4137 == 1) ? 0x1 : 0x0))
   t97 = (v3819 ^ v4143)
   t98 = (v4145 * v4143)
   t99 = (v4156 >> 0x3c)
  t100 = (v4165 >> 0x20)
  t101 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
  t102 = zext<?>(v4182)
  t103 = zext<?>(v4185)
  t104 = (v4174 ^ v4152)
  t105 = (v4204 * v4143)
  t106 = (v4211 ^ v3910)
  t107 = (v4044 + v4008)
  t108 = (v4241 - v4233)
  t109 = (v4251 + v4243)
  t110 = (v4253 * v4186)
  t111 = (v4261 + v4233)
  t112 = (v4279 ^ v4275)
  t113 = (v4281 * v4275)
  t114 = (v4292 >> 0x3c)
  t115 = (v4301 >> 0x20)
  t116 = (v4303 >> (zext<64>(extract<7:0>(v4294)) & 0x3f))
  t117 = (v4319 ^ v4317)
  t118 = (v4321 * v4317)
  t119 = (v4332 >> 0x3c)
  t120 = (v4341 >> 0x20)
  t121 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
  t122 = (v4310 ^ v4288)
  t123 = (v4357 * v4275)
  t124 = (v4350 ^ v4328)
  t125 = (v4368 * v4317)
  t126 = (v4375 ^ v4364)
  t127 = (v4386 ^ v4379)
  t128 = (v4397 ^ v4395)
  t129 = (v4399 * v4395)
  t130 = (v4410 >> 0x3c)
  t131 = (v4419 >> 0x20)
  t132 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
  t133 = (v4428 ^ v4406)
  t134 = (v4435 * v4395)
  t135 = (v4442 ^ v4364)
  t136 = (v4453 ^ v4446)
  t137 = (v4475 - v4273)
  t138 = (v4455 | v4388)
  t139 = concat(extract<63:8>(v4388), ((v4511 == 1) ? 0x1 : 0x0))
  t140 = (v4517 ^ v4515)
  t141 = (v4519 * v4515)
  t142 = (v4530 >> 0x3c)
  t143 = (v4539 >> 0x20)
  t144 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
  t145 = concat(extract<63:8>(v4388), 0x0)
  t146 = (v4548 ^ v4526)
  t147 = (v4562 * v4515)
  t148 = (v4569 ^ v4364)
  t149 = concat(0x0, ((v4595 == 1) ? 0x1 : 0x0))
  t150 = (v4603 ^ v4601)
  t151 = (v4605 * v4601)
  t152 = (v4616 >> 0x3c)
  t153 = (v4625 >> 0x20)
  t154 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
  t155 = (v4634 ^ v4612)
  t156 = (v4663 * v4601)
  t157 = (v4670 ^ v4364)
  t158 = (v4692 - v4477)
  t159 = (v4734 + v4713)
  t160 = (v4748 ^ v4746)
  t161 = (v4750 * v4746)
  t162 = (v4761 >> 0x3c)
  t163 = (v4770 >> 0x20)
  t164 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
  t165 = (v4779 ^ v4757)
  t166 = (v4795 ^ v4793)
  t167 = (v4797 * v4793)
  t168 = (v4808 >> 0x3c)
  t169 = (v4817 >> 0x20)
  t170 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
  t171 = (v4786 * v4746)
  t172 = (v4826 ^ v4804)
  t173 = (v4837 * v4793)
  t174 = (v4844 ^ v4833)
  t175 = (v4857 ^ v4855)
  t176 = (v4859 * v4855)
  t177 = (v4870 >> 0x3c)
  t178 = (v4879 >> 0x20)
  t179 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
  t180 = (v4895 ^ v4848)
  t181 = (v4888 ^ v4866)
  t182 = (v4904 * v4855)
  t183 = (v4911 ^ v4833)
  t184 = (v4922 ^ v4915)
  t185 = (v4924 | v4897)
  t186 = (v4940 ^ v4938)
  t187 = (v4942 * v4938)
  t188 = (v4953 >> 0x3c)
  t189 = (v4962 >> 0x20)
  t190 = (v4964 >> (zext<64>(extract<7:0>(v4955)) & 0x3f))
  t191 = (v4971 ^ v4949)
  t192 = (v4978 * v4938)
  t193 = (v4985 ^ v4833)
  t194 = (v4996 ^ v4989)
  t195 = (v5032 - v5024)
  t196 = (v4998 | v4931)
  t197 = concat(0x0, ((v5053 == 1) ? 0x1 : 0x0))
  t198 = (v5208 - v4744)
  t199 = (v5210 + v5199)
  t200 = (v5226 + v5218)
  t201 = (v4744 ^ v5277)
  t202 = (v5279 * v5277)
  t203 = (v5290 >> 0x3c)
  t204 = (v5299 >> 0x20)
  t205 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
  t206 = (v5308 ^ v5286)
  t207 = (v5315 * v5277)
  t208 = (v5322 ^ v4833)
  t209 = (v5333 - v4477)
  t210 = (v5367 + v5359)
  t211 = (v5024 + v5057)
  t212 = (v5393 + v5385)
  t213 = (v5426 - v5428)
  t214 = (v5476 + v5483)
  t215 = (v5096 - v5485)
  t216 = (v5493 + v5501)
  t217 = (v5513 * v5503)
  t218 = (v5113 - v5485)
  t219 = (v5519 - v5515)
  t220 = (v5527 + v5501)
  t221 = (v5503 - v5515)
  t222 = (v5515 + v5485)
  t223 = (v5543 - v5561)
  t224 = (v5551 + v5561)
  t225 = (v5581 + v5573)
  t226 = (v5565 * v5611)
  t227 = (v5583 + v5618)
  t228 = (v5098 - v5641)
  t229 = (v5651 * v5643)
  t230 = (v5641 + v5653)
  t231 = (v5686 - v5483)
  t232 = -(v5657)
  t233 = (v5653 + v5714)
  t234 = (v5643 - v5718)
  t235 = (v5726 * v5734)
  t236 = (v5747 - v5657)
  t237 = (v5754 - v5714)
  t238 = (v5762 - v5741)
  t239 = (v5778 + v5770)
  t240 = (v5714 + v5657)
  t241 = (v5788 + v5741)
  t242 = (v5818 - v5820)
  t243 = (v5698 * v3799)
  t244 = (v5611 | v5559)
  t245 = (v5678 - v5842)
  t246 = (v5853 * v5846)
  t247 = (v5669 + v5483)
  t248 = (v5865 + v5842)
  t249 = (v5881 + v5873)
  t250 = (v5883 + v5861)
  t251 = (v6504 - v6502)
  t252 = (v6514 + v6506)
  t253 = (v6516 * v6524)
  t254 = (v6526 + v6502)
  t255 = (v6538 - v6530)
  t256 = (v6554 - v6530)
  t257 = (v6572 + v6564)
  t258 = (v6584 - v6530)
  t259 = (v6615 - v6613)
  t260 = (v6631 + v6623)
  t261 = (v6530 + v6613)
  t262 = (v6665 + v6657)
  t263 = (v6698 + v5326)
  t264 = (v6751 * v6753)
  t265 = (v6759 * v6753)
  t266 = (v6765 + v6761)
  t267 = (v6761 - v6775)
  t268 = (v6787 + v6779)
  t269 = (v6789 * v6524)
  t270 = (v6779 - v6797)
  t271 = (v6809 + v6801)
  t272 = (v6831 + v6823)
  t273 = (v6853 + v6845)
  t274 = (v6755 + v6712)
  t275 = (v6867 + v6775)
  t276 = (v6875 + v6797)
  t277 = (v6915 + v6907)
  t278 = (v6917 + v6307)
  t279 = (v7159 * v7157)
  t280 = (v7165 >> 0x20)
  t281 = (v7174 >> 0x3c)
  t282 = (v7167 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t283 = (v7183 ^ v7161)
  t284 = (v7194 * v7157)
  t285 = (v7203 ^ v7141)
  t286 = (v7201 * v7207)
  t287 = (v7192 ^ v7141)
  t288 = (v7237 ^ v7233)
  t289 = (v7190 * v7207)
  t290 = (v7149 ^ v7141)
  t291 = (v7255 ^ v7251)
  t292 = (v7147 * v7207)
  t293 = (v7269 ^ v7145)
  t294 = (v7155 * v7207)
  t295 = -(v7280)
  t296 = (v7296 * v7207)
  t297 = -(v7298)
  t298 = (v7314 * v7207)
  t299 = -(v7316)
  t300 = (v7153 * v7207)
  t301 = -(v7332)
  t302 = (v7151 * v7207)
  t303 = (v7352 - v7348)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2054)
  t347 = extract<55:48>(v2054)
  t348 = extract<47:40>(v2054)
  t349 = extract<39:32>(v2054)
  t350 = extract<31:24>(v2054)
  t351 = extract<23:16>(v2054)
  t352 = extract<15:8>(v2054)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2247)
  t361 = extract<55:48>(v2247)
  t362 = extract<47:40>(v2247)
  t363 = extract<39:32>(v2247)
  t364 = extract<31:24>(v2247)
  t365 = extract<23:16>(v2247)
  t366 = extract<15:8>(v2247)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2053)
  t375 = extract<55:48>(v2053)
  t376 = extract<47:40>(v2053)
  t377 = extract<39:32>(v2053)
  t378 = extract<31:24>(v2053)
  t379 = extract<23:16>(v2053)
  t380 = extract<15:8>(v2053)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = extract<63:56>(v2805)
  t389 = extract<55:48>(v2805)
  t390 = extract<47:40>(v2805)
  t391 = extract<39:32>(v2805)
  t392 = extract<31:24>(v2805)
  t393 = extract<23:16>(v2805)
  t394 = extract<15:8>(v2805)
  t395 = extract<63:56>(v2818)
  t396 = extract<55:48>(v2818)
  t397 = extract<47:40>(v2818)
  t398 = extract<39:32>(v2818)
  t399 = extract<31:24>(v2818)
  t400 = extract<23:16>(v2818)
  t401 = extract<15:8>(v2818)
  t402 = (v3128 - v3135)
  t403 = (extract<31:0>(v3152) & extract<31:0>(v3075))
  t404 = extract<63:56>(v3305)
  t405 = extract<55:48>(v3305)
  t406 = extract<47:40>(v3305)
  t407 = extract<39:32>(v3305)
  t408 = extract<31:24>(v3305)
  t409 = extract<23:16>(v3305)
  t410 = extract<15:8>(v3305)
  t411 = extract<63:56>(v3505)
  t412 = extract<55:48>(v3505)
  t413 = extract<47:40>(v3505)
  t414 = extract<39:32>(v3505)
  t415 = extract<31:24>(v3505)
  t416 = extract<23:16>(v3505)
  t417 = extract<15:8>(v3505)
  t418 = extract<63:56>(v3799)
  t419 = extract<55:48>(v3799)
  t420 = extract<47:40>(v3799)
  t421 = extract<39:32>(v3799)
  t422 = extract<31:24>(v3154)
  t423 = extract<23:16>(v3154)
  t424 = extract<15:8>(v3154)
  t425 = (v4115 - v4122)
  t426 = (0x1 & ((v4053 == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v4181)
  t428 = (extract<31:0>(v4141) & v4182)
  t429 = extract<63:56>(v4186)
  t430 = extract<55:48>(v4186)
  t431 = extract<47:40>(v4186)
  t432 = extract<39:32>(v4186)
  t433 = extract<31:24>(v4185)
  t434 = extract<23:16>(v4185)
  t435 = extract<15:8>(v4185)
  t436 = extract<63:56>(v4215)
  t437 = extract<55:48>(v4215)
  t438 = extract<47:40>(v4215)
  t439 = extract<39:32>(v4215)
  t440 = extract<31:24>(v4215)
  t441 = extract<23:16>(v4215)
  t442 = extract<15:8>(v4215)
  t443 = (v4573 - v4580)
  t444 = extract<63:56>(v4674)
  t445 = extract<55:48>(v4674)
  t446 = extract<47:40>(v4674)
  t447 = extract<39:32>(v4674)
  t448 = extract<31:24>(v4674)
  t449 = extract<23:16>(v4674)
  t450 = extract<15:8>(v4674)
  t451 = extract<63:56>(v4477)
  t452 = extract<55:48>(v4477)
  t453 = extract<47:40>(v4477)
  t454 = extract<39:32>(v4477)
  t455 = extract<31:24>(v4477)
  t456 = extract<23:16>(v4477)
  t457 = extract<15:8>(v4477)
  t458 = extract<63:56>(v5070)
  t459 = extract<55:48>(v5070)
  t460 = extract<47:40>(v5070)
  t461 = extract<39:32>(v5070)
  t462 = extract<31:24>(v5070)
  t463 = extract<23:16>(v5070)
  t464 = extract<15:8>(v5070)
  t465 = extract<63:56>(v5100)
  t466 = extract<55:48>(v5100)
  t467 = extract<47:40>(v5100)
  t468 = extract<39:32>(v5100)
  t469 = extract<31:24>(v5100)
  t470 = extract<23:16>(v5100)
  t471 = extract<15:8>(v5100)
  t472 = extract<63:56>(v5115)
  t473 = extract<55:48>(v5115)
  t474 = extract<47:40>(v5115)
  t475 = extract<39:32>(v5115)
  t476 = extract<31:24>(v5115)
  t477 = extract<23:16>(v5115)
  t478 = extract<15:8>(v5115)
  t479 = extract<63:56>(v5258)
  t480 = extract<55:48>(v5258)
  t481 = extract<47:40>(v5258)
  t482 = extract<39:32>(v5258)
  t483 = extract<31:24>(v5258)
  t484 = extract<23:16>(v5258)
  t485 = extract<15:8>(v5258)
  t486 = extract<63:56>(v5407)
  t487 = extract<55:48>(v5407)
  t488 = extract<47:40>(v5407)
  t489 = extract<39:32>(v5407)
  t490 = extract<31:24>(v5407)
  t491 = extract<23:16>(v5407)
  t492 = extract<15:8>(v5407)
  t493 = extract<63:56>(v5453)
  t494 = extract<55:48>(v5453)
  t495 = extract<47:40>(v5453)
  t496 = extract<39:32>(v5453)
  t497 = extract<31:24>(v5453)
  t498 = extract<23:16>(v5453)
  t499 = extract<15:8>(v5453)
  t500 = extract<63:56>(v5622)
  t501 = extract<55:48>(v5622)
  t502 = extract<47:40>(v5622)
  t503 = extract<39:32>(v5622)
  t504 = extract<31:24>(v5622)
  t505 = extract<23:16>(v5622)
  t506 = extract<15:8>(v5622)
  t507 = extract<63:56>(v6307)
  t508 = extract<55:48>(v6307)
  t509 = extract<47:40>(v6307)
  t510 = extract<39:32>(v6307)
  t511 = extract<31:24>(v6307)
  t512 = extract<23:16>(v6307)
  t513 = extract<15:8>(v6307)
  t514 = extract<63:56>(v6320)
  t515 = extract<55:48>(v6320)
  t516 = extract<47:40>(v6320)
  t517 = extract<39:32>(v6320)
  t518 = extract<31:24>(v6320)
  t519 = extract<23:16>(v6320)
  t520 = extract<15:8>(v6320)
  t521 = extract<63:56>(v6333)
  t522 = extract<55:48>(v6333)
  t523 = extract<47:40>(v6333)
  t524 = extract<39:32>(v6333)
  t525 = extract<31:24>(v6333)
  t526 = extract<23:16>(v6333)
  t527 = extract<15:8>(v6333)
  t528 = extract<63:56>(v6346)
  t529 = extract<55:48>(v6346)
  t530 = extract<47:40>(v6346)
  t531 = extract<39:32>(v6346)
  t532 = extract<31:24>(v6346)
  t533 = extract<23:16>(v6346)
  t534 = extract<15:8>(v6346)
  t535 = extract<63:56>(v5810)
  t536 = extract<55:48>(v5810)
  t537 = extract<47:40>(v5810)
  t538 = extract<39:32>(v5810)
  t539 = extract<31:24>(v5810)
  t540 = extract<23:16>(v5810)
  t541 = extract<15:8>(v5810)
  t542 = extract<63:56>(v5834)
  t543 = extract<55:48>(v5834)
  t544 = extract<47:40>(v5834)
  t545 = extract<39:32>(v5834)
  t546 = extract<31:24>(v5834)
  t547 = extract<23:16>(v5834)
  t548 = extract<15:8>(v5834)
  t549 = extract<63:56>(v5891)
  t550 = extract<55:48>(v5891)
  t551 = extract<47:40>(v5891)
  t552 = extract<39:32>(v5891)
  t553 = extract<31:24>(v5891)
  t554 = extract<23:16>(v5891)
  t555 = extract<15:8>(v5891)
  t556 = extract<63:56>(v6679)
  t557 = extract<55:48>(v6679)
  t558 = extract<47:40>(v6679)
  t559 = extract<39:32>(v6679)
  t560 = extract<31:24>(v6679)
  t561 = extract<23:16>(v6679)
  t562 = extract<15:8>(v6679)
  t563 = extract<63:56>(v6981)
  t564 = extract<55:48>(v6981)
  t565 = extract<47:40>(v6981)
  t566 = extract<39:32>(v6981)
  t567 = extract<31:24>(v6981)
  t568 = extract<23:16>(v6981)
  t569 = extract<15:8>(v6981)
  t570 = extract<63:56>(v6985)
  t571 = extract<55:48>(v6985)
  t572 = extract<47:40>(v6985)
  t573 = extract<39:32>(v6985)
  t574 = extract<31:24>(v6985)
  t575 = extract<23:16>(v6985)
  t576 = extract<15:8>(v6985)
  t577 = extract<63:56>(v7005)
  t578 = extract<55:48>(v7005)
  t579 = extract<47:40>(v7005)
  t580 = extract<39:32>(v7005)
  t581 = extract<31:24>(v7005)
  t582 = extract<23:16>(v7005)
  t583 = extract<15:8>(v7005)
  t584 = extract<63:56>(v7001)
  t585 = extract<55:48>(v7001)
  t586 = extract<47:40>(v7001)
  t587 = extract<39:32>(v7001)
  t588 = extract<31:24>(v7001)
  t589 = extract<23:16>(v7001)
  t590 = extract<15:8>(v7001)
  t591 = extract<63:56>(v6959)
  t592 = extract<55:48>(v6959)
  t593 = extract<47:40>(v6959)
  t594 = extract<39:32>(v6959)
  t595 = extract<31:24>(v6959)
  t596 = extract<23:16>(v6959)
  t597 = extract<15:8>(v6959)
  t598 = extract<63:56>(v7015)
  t599 = extract<55:48>(v7015)
  t600 = extract<47:40>(v7015)
  t601 = extract<39:32>(v7015)
  t602 = extract<31:24>(v7015)
  t603 = extract<23:16>(v7015)
  t604 = extract<15:8>(v7015)
  t605 = extract<63:56>(v6993)
  t606 = extract<55:48>(v6993)
  t607 = extract<47:40>(v6993)
  t608 = extract<39:32>(v6993)
  t609 = extract<31:24>(v6993)
  t610 = extract<23:16>(v6993)
  t611 = extract<15:8>(v6993)
  t612 = extract<63:56>(v7143)
  t613 = extract<55:48>(v7143)
  t614 = extract<47:40>(v7143)
  t615 = extract<39:32>(v7143)
  t616 = extract<31:24>(v7143)
  t617 = extract<23:16>(v7143)
  t618 = extract<15:8>(v7143)
  t619 = extract<7:0>(v7354)
  t620 = (0x2 * extract<7:0>(v7354))
  t621 = (0x3 * extract<7:0>(v7354))
  t622 = (0x4 * extract<7:0>(v7354))
  t623 = (0x5 * extract<7:0>(v7354))
  t624 = (0x6 * extract<7:0>(v7354))
  t625 = (0x7 * extract<7:0>(v7354))
  t626 = (0x8 * extract<7:0>(v7354))
  t627 = (0x9 * extract<7:0>(v7354))
  t628 = (0xa * extract<7:0>(v7354))
  t629 = (0xb * extract<7:0>(v7354))
  t630 = (0xc * extract<7:0>(v7354))
  t631 = (0xd * extract<7:0>(v7354))
  t632 = (0xe * extract<7:0>(v7354))
  t633 = (0xf * extract<7:0>(v7354))
  t634 = (0x10 * extract<7:0>(v7354))
  t635 = (0x11 * extract<7:0>(v7354))
  t636 = (0x12 * extract<7:0>(v7354))
  t637 = (0x13 * extract<7:0>(v7354))
  t638 = (0x14 * extract<7:0>(v7354))
  t639 = (0x15 * extract<7:0>(v7354))
  t640 = (0x16 * extract<7:0>(v7354))
  t641 = (0x17 * extract<7:0>(v7354))
  t642 = (0x18 * extract<7:0>(v7354))
  t643 = (0x19 * extract<7:0>(v7354))
  t644 = (0x1a * extract<7:0>(v7354))
  t645 = (0x1b * extract<7:0>(v7354))
  t646 = (0x1c * extract<7:0>(v7354))
  t647 = (0x1d * extract<7:0>(v7354))
  t648 = (0x1e * extract<7:0>(v7354))
  t649 = (0x1f * extract<7:0>(v7354))
  t650 = (0x20 * extract<7:0>(v7354))
  t651 = (0x21 * extract<7:0>(v7354))
  t652 = (0x22 * extract<7:0>(v7354))
  t653 = (0x23 * extract<7:0>(v7354))
  t654 = (0x24 * extract<7:0>(v7354))
  t655 = (0x25 * extract<7:0>(v7354))
  t656 = (0x26 * extract<7:0>(v7354))
  t657 = (0x27 * extract<7:0>(v7354))
  t658 = (0x28 * extract<7:0>(v7354))
  t659 = (0x29 * extract<7:0>(v7354))
  t660 = (0x2a * extract<7:0>(v7354))
  t661 = (0x2b * extract<7:0>(v7354))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18095b968: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b3909b: mov rbp, rsp
    rbp = v2770;

    // 0x180b390a9: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180b390b1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180b390bd: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180b390c9: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180b390d1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180b390fa: imul rdi, rdx
    rdi = t1;

    // 0x180b390fe: add rdi, rcx
    rdi = t2;

    // 0x180b3910b: mov r10, rdi
    r10 = v2860;

    // 0x180b3910e: xor r10, r9
    r10 = t3;

    // 0x180b39111: imul r10, r9
    r10 = t4;

    // 0x180b39115: mov rcx, r10
    rcx = v2879;

    // 0x180b39118: shr rcx, 0x3c
    rcx = t5;

    // 0x180b3911c: mov rax, r10
    rax = v2879;

    // 0x180b3911f: shr rax, 0x20
    rax = t6;

    // 0x180b39123: shr rax, cl
    rax = t7;

    // 0x180b39126: sub r8, rsi
    r8 = t8;

    // 0x180b39129: xor rax, r10
    rax = t9;

    // 0x180b3912c: imul rax, r9
    rax = t10;

    // 0x180b3913a: mov r10, rdi
    r10 = v2860;

    // 0x180b3913d: xor r10, rsi
    r10 = t11;

    // 0x180b39140: imul r10, rsi
    r10 = t12;

    // 0x180b39144: mov rcx, r10
    rcx = v2938;

    // 0x180b39147: shr rcx, 0x3c
    rcx = t13;

    // 0x180b3914b: mov r9, r10
    r9 = v2938;

    // 0x180b3914e: shr r9, 0x20
    r9 = t14;

    // 0x180b39152: shr r9, cl
    r9 = t15;

    // 0x180b39155: xor r9, r10
    r9 = t16;

    // 0x180b39158: imul r9, rsi
    r9 = t17;

    // 0x180b3915c: xor rax, r9
    rax = t18;

    // 0x180b39169: xor rsi, rax
    rsi = t19;

    // 0x180b39176: mov r10, rdi
    r10 = v2860;

    // 0x180b39179: xor r10, rax
    r10 = t20;

    // 0x180b3917c: imul r10, rax
    r10 = t21;

    // 0x180b39180: mov rcx, r10
    rcx = v3005;

    // 0x180b39183: shr rcx, 0x3c
    rcx = t22;

    // 0x180b39187: mov r11, r10
    r11 = v3005;

    // 0x180b3918a: shr r11, 0x20
    r11 = t23;

    // 0x180b3918e: shr r11, cl
    r11 = t24;

    // 0x180b39191: xor r11, r10
    r11 = t25;

    // 0x180b39194: imul r11, rax
    r11 = t26;

    // 0x180b39198: xor r11, r9
    r11 = t27;

    // 0x180b391a5: xor rcx, r11
    rcx = t28;

    // 0x180b391aa: or rcx, rsi
    rcx = t29;

    // 0x180b391ad: sete al
    rax = t30;

    // 0x180b391ba: mov r10, rdi
    r10 = v2860;

    // 0x180b391bd: xor r10, rsi
    r10 = t31;

    // 0x180b391c0: imul r10, rsi
    r10 = t32;

    // 0x180b391c4: mov rcx, r10
    rcx = v3088;

    // 0x180b391c7: shr rcx, 0x3c
    rcx = t33;

    // 0x180b391cb: mov r11, r10
    r11 = v3088;

    // 0x180b391ce: shr r11, 0x20
    r11 = t34;

    // 0x180b391d2: shr r11, cl
    r11 = t35;

    // 0x180b391d5: xor r11, r10
    r11 = t36;

    // 0x180b391d8: imul r11, rsi
    r11 = t37;

    // 0x180b391dc: xor r11, r9
    r11 = t38;

    // 0x180b391ee: sete sil
    rsi = t39;

    // 0x180b391f2: and esi, eax
    rsi = t40;

    // 0x180b391f4: imul r8, rsi
    r8 = t41;

    // 0x180b39219: add r8, rbp
    r8 = t42;

    // 0x180b3921c: add r8, -0xf0
    r8 = t43;

    // 0x180b39227: mov r10, r13
    r10 = v2803;

    // 0x180b3922a: sub r10, r8
    r10 = t44;

    // 0x180b3923a: add r11, r10
    r11 = t45;

    // 0x180b3923d: imul r11, r12
    r11 = v3241;

    // 0x180b39260: mov r15, rcx
    r15 = v3283;

    // 0x180b39263: mov r14, rcx
    r14 = v3283;

    // 0x180b39266: sub r15, r8
    r15 = t46;

    // 0x180b39269: sub r15, r11
    r15 = t47;

    // 0x180b3926c: add r11, r8
    r11 = t48;

    // 0x180b3929e: mov r8, r13
    r8 = v2803;

    // 0x180b392b1: xor rdi, r11
    rdi = t49;

    // 0x180b392b4: imul rdi, r11
    rdi = t50;

    // 0x180b392b8: mov rcx, rdi
    rcx = v3405;

    // 0x180b392bb: shr rcx, 0x3c
    rcx = t51;

    // 0x180b392bf: mov rbx, rdi
    rbx = v3405;

    // 0x180b392c2: shr rbx, 0x20
    rbx = t52;

    // 0x180b392c6: shr rbx, cl
    rbx = t53;

    // 0x180b392d6: mov r13, rcx
    r13 = v3436;

    // 0x180b392d9: xor rbx, rdi
    rbx = t54;

    // 0x180b392dc: mov r14, rbx
    r14 = v3446;

    // 0x180b392df: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x180b392e3: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x180b392f4: mov rbx, rcx
    rbx = v3457;

    // 0x180b392f7: mov r15, rcx
    r15 = v3457;

    // 0x180b392fa: xor rbx, rdi
    rbx = v3459;

    // 0x180b39301: mov rcx, rbx
    rcx = v3472;

    // 0x180b39308: mov r8, rbx
    r8 = v3472;

    // 0x180b3930f: shr r8, cl
    r8 = v3487;

    // 0x180b39312: imul r14, r11
    r14 = t55;

    // 0x180b39316: xor r14, r9
    r14 = t56;

    // 0x180b39331: mov r11, r15
    r11 = v3463;

    // 0x180b39334: xor r11, r9
    r11 = v3534;

    // 0x180b3933b: mov rcx, r11
    rcx = v3545;

    // 0x180b39342: mov rdi, r11
    rdi = v3545;

    // 0x180b39360: mov r11, r15
    r11 = v3463;

    // 0x180b3936a: xor r11, r9
    r11 = v3592;

    // 0x180b39371: mov rcx, r11
    rcx = v3614;

    // 0x180b39378: mov rbx, r11
    rbx = v3614;

    // 0x180b3937f: shr rbx, cl
    rbx = v3629;

    // 0x180b393b8: add rdi, r14
    rdi = t57;

    // 0x180b393cd: mov r11, r15
    r11 = v3463;

    // 0x180b393d0: xor r11, r9
    r11 = v3720;

    // 0x180b393d7: mov rcx, r11
    rcx = v3731;

    // 0x180b393de: mov r14, r11
    r14 = v3731;

    // 0x180b393e5: shr r14, cl
    r14 = v3746;

    // 0x180b39409: or ecx, esi
    rcx = t40;

    // 0x180b3940b: mov rdx, rcx
    rdx = v3799;

    // 0x180b39412: mov rsi, qword ptr [rax + 0x138]
    rsi = v2053;

    // 0x180b39419: mov r13, rax
    r13 = v3455;

    // 0x180b39426: mov r11, rsi
    r11 = v3819;

    // 0x180b39429: xor r11, r9
    r11 = t58;

    // 0x180b3942c: imul r11, r9
    r11 = t59;

    // 0x180b39430: mov rcx, r11
    rcx = v3834;

    // 0x180b39433: shr rcx, 0x3c
    rcx = t60;

    // 0x180b39437: mov r8, r11
    r8 = v3834;

    // 0x180b3943a: shr r8, 0x20
    r8 = t61;

    // 0x180b3943e: shr r8, cl
    r8 = t62;

    // 0x180b3944b: mov r14, rsi
    r14 = v3819;

    // 0x180b3944e: xor r14, rbx
    r14 = t63;

    // 0x180b39451: imul r14, rbx
    r14 = t64;

    // 0x180b39455: mov rcx, r14
    rcx = v3874;

    // 0x180b39458: shr rcx, 0x3c
    rcx = t65;

    // 0x180b3945c: mov r15, r14
    r15 = v3874;

    // 0x180b3945f: shr r15, 0x20
    r15 = t66;

    // 0x180b39463: shr r15, cl
    r15 = t67;

    // 0x180b39466: xor r8, r11
    r8 = t68;

    // 0x180b39469: imul r8, r9
    r8 = t69;

    // 0x180b3946d: xor r15, r14
    r15 = t70;

    // 0x180b39470: imul r15, rbx
    r15 = t71;

    // 0x180b39474: xor r15, r8
    r15 = t72;

    // 0x180b39481: xor r11, r15
    r11 = t73;

    // 0x180b3948e: mov rbx, rsi
    rbx = v3819;

    // 0x180b39491: xor rbx, r9
    rbx = t74;

    // 0x180b39494: imul rbx, r9
    rbx = t75;

    // 0x180b39498: mov rcx, rbx
    rcx = v3952;

    // 0x180b3949b: shr rcx, 0x3c
    rcx = t76;

    // 0x180b3949f: mov r14, rbx
    r14 = v3952;

    // 0x180b394a2: shr r14, 0x20
    r14 = t77;

    // 0x180b394a6: shr r14, cl
    r14 = t78;

    // 0x180b394a9: xor r14, rbx
    r14 = t79;

    // 0x180b394ac: imul r14, r9
    r14 = t80;

    // 0x180b394b0: xor r14, r8
    r14 = t81;

    // 0x180b394bd: xor rcx, r14
    rcx = t82;

    // 0x180b394c0: imul rdi, rdx
    rdi = t83;

    // 0x180b394c4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2833;

    // 0x180b394db: sub r9, rdi
    r9 = t84;

    // 0x180b394de: imul r9, rax
    r9 = v4036;

    // 0x180b394e2: or rcx, r11
    rcx = t85;

    // 0x180b394e5: sete bl
    rbx = t86;

    // 0x180b394f2: mov r14, rsi
    r14 = v3819;

    // 0x180b394f5: xor r14, r11
    r14 = t87;

    // 0x180b394f8: imul r14, r11
    r14 = t88;

    // 0x180b394fc: mov rcx, r14
    rcx = v4068;

    // 0x180b394ff: shr rcx, 0x3c
    rcx = t89;

    // 0x180b39503: mov r15, r14
    r15 = v4068;

    // 0x180b39506: shr r15, 0x20
    r15 = t90;

    // 0x180b3950a: shr r15, cl
    r15 = t91;

    // 0x180b3950d: xor r15, r14
    r15 = t92;

    // 0x180b39510: imul r15, r11
    r15 = t93;

    // 0x180b39514: and r12b, bl
    r12 = t94;

    // 0x180b39517: xor r15, r8
    r15 = t95;

    // 0x180b3952a: sete r11b
    r11 = t96;

    // 0x180b3952e: mov rbx, r11
    rbx = v4139;

    // 0x180b3953b: xor rsi, r11
    rsi = t97;

    // 0x180b3953e: imul rsi, r11
    rsi = t98;

    // 0x180b39542: mov rcx, rsi
    rcx = v4152;

    // 0x180b39545: shr rcx, 0x3c
    rcx = t99;

    // 0x180b39549: mov r14, rsi
    r14 = v4152;

    // 0x180b3954c: shr r14, 0x20
    r14 = t100;

    // 0x180b39550: shr r14, cl
    r14 = t101;

    // 0x180b39553: movzx eax, r12b
    rax = t102;

    // 0x180b39557: and ebx, eax
    rbx = t103;

    // 0x180b3955d: xor r14, rsi
    r14 = t104;

    // 0x180b39560: imul r14, r11
    r14 = t105;

    // 0x180b39564: xor r14, r8
    r14 = t106;

    // 0x180b3956e: add r9, rdi
    r9 = t107;

    // 0x180b39571: mov rax, r14
    rax = v4215;

    // 0x180b39574: sub rax, r9
    rax = t108;

    // 0x180b39581: add rcx, rax
    rcx = t109;

    // 0x180b39584: imul rcx, rbx
    rcx = t110;

    // 0x180b39588: add rcx, r9
    rcx = t111;

    // 0x180b3958b: mov r14, rcx
    r14 = v4265;

    // 0x180b39598: mov rbx, qword ptr [rbp - 8]
    rbx = v2818;

    // 0x180b3959c: mov rdi, rbx
    rdi = v4277;

    // 0x180b3959f: xor rdi, rsi
    rdi = t112;

    // 0x180b395a2: imul rdi, rsi
    rdi = t113;

    // 0x180b395a6: mov rcx, rdi
    rcx = v4288;

    // 0x180b395a9: shr rcx, 0x3c
    rcx = t114;

    // 0x180b395ad: mov rax, rdi
    rax = v4288;

    // 0x180b395b0: shr rax, 0x20
    rax = t115;

    // 0x180b395b4: shr rax, cl
    rax = t116;

    // 0x180b395c1: mov r9, rbx
    r9 = v4277;

    // 0x180b395c4: xor r9, r8
    r9 = t117;

    // 0x180b395c7: imul r9, r8
    r9 = t118;

    // 0x180b395cb: mov rcx, r9
    rcx = v4328;

    // 0x180b395ce: shr rcx, 0x3c
    rcx = t119;

    // 0x180b395d2: mov r11, r9
    r11 = v4328;

    // 0x180b395d5: shr r11, 0x20
    r11 = t120;

    // 0x180b395d9: shr r11, cl
    r11 = t121;

    // 0x180b395dc: xor rax, rdi
    rax = t122;

    // 0x180b395df: imul rax, rsi
    rax = t123;

    // 0x180b395e3: xor r11, r9
    r11 = t124;

    // 0x180b395e6: imul r11, r8
    r11 = t125;

    // 0x180b395ea: xor r11, rax
    r11 = t126;

    // 0x180b395f7: xor rsi, r11
    rsi = t127;

    // 0x180b39604: mov r8, rbx
    r8 = v4277;

    // 0x180b39607: xor r8, rdi
    r8 = t128;

    // 0x180b3960a: imul r8, rdi
    r8 = t129;

    // 0x180b3960e: mov rcx, r8
    rcx = v4406;

    // 0x180b39611: shr rcx, 0x3c
    rcx = t130;

    // 0x180b39615: mov r9, r8
    r9 = v4406;

    // 0x180b39618: shr r9, 0x20
    r9 = t131;

    // 0x180b3961c: shr r9, cl
    r9 = t132;

    // 0x180b3961f: xor r9, r8
    r9 = t133;

    // 0x180b39622: imul r9, rdi
    r9 = t134;

    // 0x180b39626: xor r9, rax
    r9 = t135;

    // 0x180b39633: xor rcx, r9
    rcx = t136;

    // 0x180b39638: mov r12, rdx
    r12 = v4012;

    // 0x180b3963e: mov r11, r13
    r11 = v3821;

    // 0x180b3964b: mov r15, r14
    r15 = v4273;

    // 0x180b3964e: sub rdx, r14
    rdx = t137;

    // 0x180b3965d: mov r14, rdx
    r14 = v4500;

    // 0x180b39660: or rcx, rsi
    rcx = t138;

    // 0x180b39663: sete sil
    rsi = t139;

    // 0x180b39671: mov r8, rbx
    r8 = v4277;

    // 0x180b39674: xor r8, rdi
    r8 = t140;

    // 0x180b39677: imul r8, rdi
    r8 = t141;

    // 0x180b3967b: mov rcx, r8
    rcx = v4526;

    // 0x180b3967e: shr rcx, 0x3c
    rcx = t142;

    // 0x180b39682: mov r9, r8
    r9 = v4526;

    // 0x180b39685: shr r9, 0x20
    r9 = t143;

    // 0x180b39689: shr r9, cl
    r9 = t144;

    // 0x180b3968c: and sil, r10b
    rsi = t145;

    // 0x180b3968f: xor r9, r8
    r9 = t146;

    // 0x180b39692: imul r9, rdi
    r9 = t147;

    // 0x180b39696: xor r9, rax
    r9 = t148;

    // 0x180b396a8: sete dil
    rdi = t149;

    // 0x180b396ac: mov r8, rdi
    r8 = v4597;

    // 0x180b396b9: mov rdx, rbx
    rdx = v4277;

    // 0x180b396bc: xor rdx, rdi
    rdx = t150;

    // 0x180b396bf: imul rdx, rdi
    rdx = t151;

    // 0x180b396c3: mov rcx, rdx
    rcx = v4612;

    // 0x180b396c6: shr rcx, 0x3c
    rcx = t152;

    // 0x180b396ca: mov r9, rdx
    r9 = v4612;

    // 0x180b396cd: shr r9, 0x20
    r9 = t153;

    // 0x180b396d1: shr r9, cl
    r9 = t154;

    // 0x180b396db: mov r10, r8
    r10 = v4643;

    // 0x180b396e2: xor r9, rdx
    r9 = t155;

    // 0x180b396e5: imul r9, rdi
    r9 = t156;

    // 0x180b396e9: xor r9, rax
    r9 = t157;

    // 0x180b396f3: mov rax, r9
    rax = v4674;

    // 0x180b396f6: sub rax, r15
    rax = t158;

    // 0x180b39700: sub rax, r14
    rax = v4694;

    // 0x180b39703: mov r9, r14
    r9 = v4504;

    // 0x180b39717: add r14, rax
    r14 = t159;

    // 0x180b3971a: mov r13, qword ptr [r13 + 8]
    r13 = v2059;

    // 0x180b39728: mov rdx, r13
    rdx = v4744;

    // 0x180b3972b: xor rdx, rax
    rdx = t160;

    // 0x180b3972e: imul rdx, rax
    rdx = t161;

    // 0x180b39732: mov rcx, rdx
    rcx = v4757;

    // 0x180b39735: shr rcx, 0x3c
    rcx = t162;

    // 0x180b39739: mov rsi, rdx
    rsi = v4757;

    // 0x180b3973c: shr rsi, 0x20
    rsi = t163;

    // 0x180b39740: shr rsi, cl
    rsi = t164;

    // 0x180b39743: xor rsi, rdx
    rsi = t165;

    // 0x180b39750: mov r8, r13
    r8 = v4744;

    // 0x180b39753: xor r8, rdi
    r8 = t166;

    // 0x180b39756: imul r8, rdi
    r8 = t167;

    // 0x180b3975a: mov rcx, r8
    rcx = v4804;

    // 0x180b3975d: shr rcx, 0x3c
    rcx = t168;

    // 0x180b39761: mov rdx, r8
    rdx = v4804;

    // 0x180b39764: shr rdx, 0x20
    rdx = t169;

    // 0x180b39768: shr rdx, cl
    rdx = t170;

    // 0x180b3976b: imul rsi, rax
    rsi = t171;

    // 0x180b3976f: xor rdx, r8
    rdx = t172;

    // 0x180b39772: imul rdx, rdi
    rdx = t173;

    // 0x180b39776: xor rdx, rsi
    rdx = t174;

    // 0x180b39783: mov rdi, r13
    rdi = v4744;

    // 0x180b39786: xor rdi, rax
    rdi = t175;

    // 0x180b39789: imul rdi, rax
    rdi = t176;

    // 0x180b3978d: mov rcx, rdi
    rcx = v4866;

    // 0x180b39790: shr rcx, 0x3c
    rcx = t177;

    // 0x180b39794: mov r8, rdi
    r8 = v4866;

    // 0x180b39797: shr r8, 0x20
    r8 = t178;

    // 0x180b3979b: shr r8, cl
    r8 = t179;

    // 0x180b397a8: xor rcx, rdx
    rcx = t180;

    // 0x180b397ab: xor r8, rdi
    r8 = t181;

    // 0x180b397ae: imul r8, rax
    r8 = t182;

    // 0x180b397b2: xor r8, rsi
    r8 = t183;

    // 0x180b397bf: xor rax, r8
    rax = t184;

    // 0x180b397c2: or rax, rcx
    rax = t185;

    // 0x180b397cf: mov rdi, r13
    rdi = v4744;

    // 0x180b397d2: xor rdi, rdx
    rdi = t186;

    // 0x180b397d5: imul rdi, rdx
    rdi = t187;

    // 0x180b397d9: mov rcx, rdi
    rcx = v4949;

    // 0x180b397dc: shr rcx, 0x3c
    rcx = t188;

    // 0x180b397e0: mov r8, rdi
    r8 = v4949;

    // 0x180b397e3: shr r8, 0x20
    r8 = t189;

    // 0x180b397e7: shr r8, cl
    r8 = t190;

    // 0x180b397ea: xor r8, rdi
    r8 = t191;

    // 0x180b397ed: imul r8, rdx
    r8 = t192;

    // 0x180b397f1: xor r8, rsi
    r8 = t193;

    // 0x180b397fe: xor rcx, r8
    rcx = t194;

    // 0x180b39805: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3356;

    // 0x180b3980c: mov r10, r12
    r10 = v4464;

    // 0x180b39816: add rdx, r15
    rdx = v4477;

    // 0x180b39823: sub r9, rdx
    r9 = t195;

    // 0x180b3982e: or rcx, rax
    rcx = t196;

    // 0x180b39831: mov rcx, r11
    rcx = v4473;

    // 0x180b39834: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x180b3983b: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x180b39846: mov rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x180b39851: mov rax, qword ptr [r11 + 0x78]
    rax = v2048;

    // 0x180b39855: mov r15, qword ptr [r11 + 0x80]
    r15 = v2049;

    // 0x180b3985c: mov r8, qword ptr [r11 + 0xa0]
    r8 = v2055;

    // 0x180b3986a: mov r11, qword ptr [r11 + 0xb8]
    r11 = v2054;

    // 0x180b39871: mov r12, qword ptr [rcx + 0xc8]
    r12 = v2051;

    // 0x180b3989b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3305;

    // 0x180b3989f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3324;

    // 0x180b398b5: mov r12, qword ptr [rbp - 0x18]
    r12 = v3679;

    // 0x180b398c5: sete cl
    rcx = t197;

    // 0x180b398ca: mov r12, rcx
    r12 = v5188;

    // 0x180b398da: mov r8, r10
    r8 = v5013;

    // 0x180b398dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2803;

    // 0x180b398e1: sub rdi, r13
    rdi = t198;

    // 0x180b398e4: add rdi, rcx
    rdi = t199;

    // 0x180b398f1: add rcx, rdi
    rcx = t200;

    // 0x180b398f8: or rbx, r12
    rbx = v5195;

    // 0x180b398ff: add rcx, r13
    rcx = v4744;

    // 0x180b39910: xor r13, rdi
    r13 = t201;

    // 0x180b39913: imul r13, rdi
    r13 = t202;

    // 0x180b39917: mov rcx, r13
    rcx = v5286;

    // 0x180b3991a: shr rcx, 0x3c
    rcx = t203;

    // 0x180b3991e: mov r10, r13
    r10 = v5286;

    // 0x180b39921: shr r10, 0x20
    r10 = t204;

    // 0x180b39925: shr r10, cl
    r10 = t205;

    // 0x180b39928: xor r10, r13
    r10 = t206;

    // 0x180b3992b: imul r10, rdi
    r10 = t207;

    // 0x180b3992f: xor r10, rsi
    r10 = t208;

    // 0x180b39932: mov rcx, r10
    rcx = v5326;

    // 0x180b39935: sub rcx, qword ptr [rbp - 0x88]
    rcx = t209;

    // 0x180b3993c: sub rcx, qword ptr [rbp - 0x90]
    rcx = v5335;

    // 0x180b39943: sub rcx, r14
    rcx = v5343;

    // 0x180b39946: sub rcx, r9
    rcx = v5351;

    // 0x180b39953: add rsi, rcx
    rsi = t210;

    // 0x180b39956: add rdx, qword ptr [rbp - 0x60]
    rdx = t211;

    // 0x180b3995a: add rdx, r9
    rdx = v5377;

    // 0x180b39967: add rcx, rdx
    rcx = t212;

    // 0x180b3996e: add rcx, rsi
    rcx = v5395;

    // 0x180b39975: mov rcx, r11
    rcx = v5113;

    // 0x180b39978: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5070;

    // 0x180b3997f: sub rcx, rdx
    rcx = t213;

    // 0x180b3998a: add rcx, rdx
    rcx = v5428;

    // 0x180b3999b: mov r12, r8
    r12 = v5206;

    // 0x180b399a1: mov r14, qword ptr [rbp - 0x78]
    r14 = v2805;

    // 0x180b399a5: add rdx, r14
    rdx = t214;

    // 0x180b399a8: sub rax, rdx
    rax = t215;

    // 0x180b399b5: add rax, r9
    rax = t216;

    // 0x180b399b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3799;

    // 0x180b399bc: mov rdi, rcx
    rdi = v5511;

    // 0x180b399bf: imul rdi, rax
    rdi = t217;

    // 0x180b399c3: sub r11, rdx
    r11 = t218;

    // 0x180b399c6: sub r11, rdi
    r11 = t219;

    // 0x180b399c9: add r11, r9
    r11 = t220;

    // 0x180b399cc: sub rax, rdi
    rax = t221;

    // 0x180b399cf: add rdi, rdx
    rdi = t222;

    // 0x180b399d2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4016;

    // 0x180b399d6: imul r11, rdx
    r11 = v5535;

    // 0x180b399da: sub rax, r11
    rax = t223;

    // 0x180b399dd: add rdi, r11
    rdi = t224;

    // 0x180b399ea: add rsi, rdi
    rsi = t225;

    // 0x180b399ed: mov r11, qword ptr [rbp - 0x70]
    r11 = v4487;

    // 0x180b399f1: or r11, qword ptr [rbp - 8]
    r11 = v4643;

    // 0x180b399f5: mov r9, rbx
    r9 = v5247;

    // 0x180b399f8: or r9, r11
    r9 = v5593;

    // 0x180b399fb: mov r8, qword ptr [rbp - 0x58]
    r8 = v4186;

    // 0x180b399ff: or r9, r8
    r9 = v5609;

    // 0x180b39a02: imul rax, r9
    rax = t226;

    // 0x180b39a06: add rsi, rax
    rsi = t227;

    // 0x180b39a0d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5100;

    // 0x180b39a14: sub r15, rsi
    r15 = t228;

    // 0x180b39a17: mov rax, rcx
    rax = v5511;

    // 0x180b39a1a: imul rax, r15
    rax = t229;

    // 0x180b39a1e: add rsi, rax
    rsi = t230;

    // 0x180b39a2b: mov rcx, r12
    rcx = v5474;

    // 0x180b39a3e: mov r12, r13
    r12 = v5678;

    // 0x180b39a41: sub r12, r14
    r12 = t231;

    // 0x180b39a44: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5158;

    // 0x180b39a4b: add r12, rdi
    r12 = v5688;

    // 0x180b39a4e: sub rdi, rsi
    rdi = t232;

    // 0x180b39a51: imul rdi, rdx
    rdi = v5706;

    // 0x180b39a55: add rax, rdi
    rax = t233;

    // 0x180b39a58: sub r15, rax
    r15 = t234;

    // 0x180b39a5b: or r11, r8
    r11 = v5609;

    // 0x180b39a5e: imul r15, r11
    r15 = t235;

    // 0x180b39a6f: sub rax, rsi
    rax = t236;

    // 0x180b39a72: sub rax, rdi
    rax = t237;

    // 0x180b39a75: sub rax, r15
    rax = t238;

    // 0x180b39a82: add r11, rax
    r11 = t239;

    // 0x180b39a85: add rdi, rsi
    rdi = t240;

    // 0x180b39a88: add rdi, r15
    rdi = t241;

    // 0x180b39a8b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5247;

    // 0x180b39a93: add rdi, r11
    rdi = v5796;

    // 0x180b39a96: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5128;

    // 0x180b39a9d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5115;

    // 0x180b39aa4: sub rcx, r8
    rcx = t242;

    // 0x180b39aab: add rcx, r8
    rcx = v5820;

    // 0x180b39aae: imul r12, qword ptr [rbp - 0x38]
    r12 = t243;

    // 0x180b39ab3: or r9, rdx
    r9 = t244;

    // 0x180b39ab6: sub r13, r12
    r13 = t245;

    // 0x180b39ab9: imul r13, r9
    r13 = t246;

    // 0x180b39abd: add rbx, r14
    rbx = t247;

    // 0x180b39ac0: add rbx, r12
    rbx = t248;

    // 0x180b39acd: add rax, rbx
    rax = t249;

    // 0x180b39ad0: add rax, r13
    rax = t250;

    // 0x180b39bbe: mov r12, r11
    r12 = v6225;

    // 0x180b39be5: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x180b39be9: mov r15, qword ptr [rbp - 0x20]
    r15 = v5407;

    // 0x180b39bf1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5258;

    // 0x180b39bfa: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5453;

    // 0x180b39c03: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5622;

    // 0x180b39c3d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3463;

    // 0x180b39c44: sub rax, rcx
    rax = v6402;

    // 0x180b39c47: add rax, r11
    rax = v6426;

    // 0x180b39c4e: add rax, rcx
    rax = v6424;

    // 0x180b39c59: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x180b39c5d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5141;

    // 0x180b39c64: sub rax, rcx
    rax = v6465;

    // 0x180b39c6b: mov r13, rsi
    r13 = v5804;

    // 0x180b39c6e: add rax, rcx
    rax = v6467;

    // 0x180b39c79: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3505;

    // 0x180b39c80: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4215;

    // 0x180b39c87: sub rdx, rcx
    rdx = t251;

    // 0x180b39c94: add rax, rdx
    rax = t252;

    // 0x180b39c97: mov r9, qword ptr [rbp - 0x58]
    r9 = v4186;

    // 0x180b39c9b: imul rax, r9
    rax = t253;

    // 0x180b39c9f: add rax, rcx
    rax = t254;

    // 0x180b39cac: sub rdx, rax
    rdx = t255;

    // 0x180b39caf: mov r11, qword ptr [rbp - 0x70]
    r11 = v4487;

    // 0x180b39cb7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4674;

    // 0x180b39cbe: sub rcx, rax
    rcx = t256;

    // 0x180b39cc1: sub rcx, rdx
    rcx = v6556;

    // 0x180b39cce: add rsi, rcx
    rsi = t257;

    // 0x180b39cdf: mov rbx, qword ptr [rbp - 8]
    rbx = v4643;

    // 0x180b39ce7: sub rdi, rax
    rdi = t258;

    // 0x180b39cea: sub rdi, rdx
    rdi = v6597;

    // 0x180b39ced: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5057;

    // 0x180b39cf1: sub rdi, rsi
    rdi = v6605;

    // 0x180b39cf4: sub rdi, rcx
    rdi = t259;

    // 0x180b39d01: add r8, rdi
    r8 = t260;

    // 0x180b39d04: add rax, rcx
    rax = t261;

    // 0x180b39d07: add rax, rdx
    rax = v6641;

    // 0x180b39d0a: add rax, rsi
    rax = v6649;

    // 0x180b39d17: add rdx, rax
    rdx = t262;

    // 0x180b39d1e: add rdx, r8
    rdx = v6667;

    // 0x180b39d33: add rax, r10
    rax = t263;

    // 0x180b39d3b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5083;

    // 0x180b39d52: add rdx, rax
    rdx = v6724;

    // 0x180b39d67: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3799;

    // 0x180b39d6b: imul rax, rcx
    rax = t264;

    // 0x180b39d79: imul rsi, rcx
    rsi = t265;

    // 0x180b39d87: add rdx, rsi
    rdx = t266;

    // 0x180b39d8a: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6767;

    // 0x180b39d8f: sub rsi, rdx
    rsi = t267;

    // 0x180b39d9c: add rdi, rsi
    rdi = t268;

    // 0x180b39d9f: imul rdi, r9
    rdi = t269;

    // 0x180b39da3: sub rsi, rdi
    rsi = t270;

    // 0x180b39db0: add r8, rsi
    r8 = t271;

    // 0x180b39db7: sub rsi, r8
    rsi = v6801;

    // 0x180b39dc4: add r9, rsi
    r9 = t272;

    // 0x180b39dcb: sub rsi, r9
    rsi = v6823;

    // 0x180b39dd8: add r10, rsi
    r10 = t273;

    // 0x180b39ddf: add rax, r14
    rax = t274;

    // 0x180b39de2: add rax, rdx
    rax = t275;

    // 0x180b39de5: add rax, rdi
    rax = t276;

    // 0x180b39de8: add rax, r8
    rax = v6883;

    // 0x180b39deb: add rax, r9
    rax = v6891;

    // 0x180b39dee: add rax, r10
    rax = v6899;

    // 0x180b39dfb: add rdx, rax
    rdx = t277;

    // 0x180b39dfe: add rdx, r15
    rdx = t278;

    // 0x180b39e08: pop rbp
    rbp = v2057;

    // 0x1803c5fe4: mov rsp, r12
    rsp = v6305;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6320;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6333;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6346;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5810;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5834;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5891;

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
    rax = v6446;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6483;

    // 0x180185c29: mov r15, rdx
    r15 = v6975;

    // 0x180185c2c: mov r8, rcx
    r8 = v6973;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7141;

    // 0x180185c78: imul rax, rdx
    rax = t279;

    // 0x180185c7c: mov rbp, rax
    rbp = v7161;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t280;

    // 0x180185c83: mov rcx, rax
    rcx = v7161;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t281;

    // 0x180185c8a: shr rbp, cl
    rbp = t282;

    // 0x180185ca1: xor rbp, rax
    rbp = t283;

    // 0x180185cae: imul rbp, rdx
    rbp = t284;

    // 0x180185cb2: xor rbp, r15
    rbp = t285;

    // 0x180185e2a: imul rax, rbp
    rax = t286;

    // 0x180185e2e: xor r14, r15
    r14 = t287;

    // 0x180185e31: xor r14, rax
    r14 = t288;

    // 0x180185e34: imul rsi, rbp
    rsi = t289;

    // 0x180185e38: xor rbx, r15
    rbx = t290;

    // 0x180185e3b: xor rbx, rsi
    rbx = t291;

    // 0x180185e3e: imul rdi, rbp
    rdi = t292;

    // 0x180185e42: xor rdi, r10
    rdi = t293;

    // 0x180185e45: imul r12, rbp
    r12 = t294;

    // 0x180185e50: neg r12
    r12 = t295;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t296;

    // 0x180185e6c: neg rax
    rax = t297;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t298;

    // 0x180185e88: neg rax
    rax = t299;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t300;

    // 0x180185e9a: neg r13
    r13 = t301;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t302;

    // 0x180185eac: sub rax, r9
    rax = t303;

    // 0x180185eaf: mov r8, r14
    r8 = v7244;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee7f = t311;
    *(uint8_t*)0x7fff001fee7e = t312;
    *(uint8_t*)0x7fff001fee7d = t313;
    *(uint8_t*)0x7fff001fee7c = t314;
    *(uint8_t*)0x7fff001fee7b = t315;
    *(uint8_t*)0x7fff001fee7a = t316;
    *(uint8_t*)0x7fff001fee79 = t317;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001feebf = t325;
    *(uint8_t*)0x7fff001feebe = t326;
    *(uint8_t*)0x7fff001feebd = t327;
    *(uint8_t*)0x7fff001feebc = t328;
    *(uint8_t*)0x7fff001feebb = t329;
    *(uint8_t*)0x7fff001feeba = t330;
    *(uint8_t*)0x7fff001feeb9 = t331;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t332;
    *(uint8_t*)0x7fff001feec6 = t333;
    *(uint8_t*)0x7fff001feec5 = t334;
    *(uint8_t*)0x7fff001feec4 = t335;
    *(uint8_t*)0x7fff001feec3 = t336;
    *(uint8_t*)0x7fff001feec2 = t337;
    *(uint8_t*)0x7fff001feec1 = t338;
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
    *(uint8_t*)0x7fff001feee7 = t339;
    *(uint8_t*)0x7fff001feee6 = t340;
    *(uint8_t*)0x7fff001feee5 = t341;
    *(uint8_t*)0x7fff001feee4 = t342;
    *(uint8_t*)0x7fff001feee3 = t343;
    *(uint8_t*)0x7fff001feee2 = t344;
    *(uint8_t*)0x7fff001feee1 = t345;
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
    *(uint8_t*)0x7fff001feeff = t346;
    *(uint8_t*)0x7fff001feefe = t347;
    *(uint8_t*)0x7fff001feefd = t348;
    *(uint8_t*)0x7fff001feefc = t349;
    *(uint8_t*)0x7fff001feefb = t350;
    *(uint8_t*)0x7fff001feefa = t351;
    *(uint8_t*)0x7fff001feef9 = t352;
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
    *(uint8_t*)0x7fff001fef0f = t353;
    *(uint8_t*)0x7fff001fef0e = t354;
    *(uint8_t*)0x7fff001fef0d = t355;
    *(uint8_t*)0x7fff001fef0c = t356;
    *(uint8_t*)0x7fff001fef0b = t357;
    *(uint8_t*)0x7fff001fef0a = t358;
    *(uint8_t*)0x7fff001fef09 = t359;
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
    *(uint8_t*)0x7fff001fef37 = t360;
    *(uint8_t*)0x7fff001fef36 = t361;
    *(uint8_t*)0x7fff001fef35 = t362;
    *(uint8_t*)0x7fff001fef34 = t363;
    *(uint8_t*)0x7fff001fef33 = t364;
    *(uint8_t*)0x7fff001fef32 = t365;
    *(uint8_t*)0x7fff001fef31 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t374;
    *(uint8_t*)0x7fff001fef7e = t375;
    *(uint8_t*)0x7fff001fef7d = t376;
    *(uint8_t*)0x7fff001fef7c = t377;
    *(uint8_t*)0x7fff001fef7b = t378;
    *(uint8_t*)0x7fff001fef7a = t379;
    *(uint8_t*)0x7fff001fef79 = t380;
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
    *(uint8_t*)0x7fff001fefbf = t381;
    *(uint8_t*)0x7fff001fefbe = t382;
    *(uint8_t*)0x7fff001fefbd = t383;
    *(uint8_t*)0x7fff001fefbc = t384;
    *(uint8_t*)0x7fff001fefbb = t385;
    *(uint8_t*)0x7fff001fefba = t386;
    *(uint8_t*)0x7fff001fefb9 = t387;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e30f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18095b979: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18095b98a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b3909a: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b390a5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180b390b9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint8_t*)0x7fff001fedbb = t392;
    *(uint8_t*)0x7fff001fedba = t393;
    *(uint8_t*)0x7fff001fedb9 = t394;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x180b390c5: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t395;
    *(uint8_t*)0x7fff001fee2e = t396;
    *(uint8_t*)0x7fff001fee2d = t397;
    *(uint8_t*)0x7fff001fee2c = t398;
    *(uint8_t*)0x7fff001fee2b = t399;
    *(uint8_t*)0x7fff001fee2a = t400;
    *(uint8_t*)0x7fff001fee29 = t401;
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x180b391eb: cmp r11, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x180b391f2: and esi, eax
    *(bytes<0>*)<sym> = t403;

    // 0x180b39205: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x693bb45c6ea127e0;

    // 0x180b39223: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2803;

    // 0x180b3924e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xc0;
    *(uint8_t*)0x7fff001fedee = 0xe9;
    *(uint8_t*)0x7fff001feded = 0x91;
    *(uint8_t*)0x7fff001fedec = 0xee;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0xae;
    *(uint8_t*)0x7fff001fede9 = 0x2f;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x180b39252: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe1d0811e9ba8a36c;

    // 0x180b3926f: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v3305;

    // 0x180b39277: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x180b39287: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd05df416c4a9a47e;

    // 0x180b3928d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3356;

    // 0x180b39319: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v3505;

    // 0x180b39363: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3463;

    // 0x180b393aa: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3679;

    // 0x180b393fc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd846ff37c119c295;

    // 0x180b3940e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t418;
    *(uint8_t*)0x7fff001fedfe = t419;
    *(uint8_t*)0x7fff001fedfd = t420;
    *(uint8_t*)0x7fff001fedfc = t421;
    *(uint8_t*)0x7fff001fedfb = t422;
    *(uint8_t*)0x7fff001fedfa = t423;
    *(uint8_t*)0x7fff001fedf9 = t424;
    *(uint64_t*)0x7fff001fedf8 = v3799;

    // 0x180b394cd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4016;

    // 0x180b39527: cmp r15, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x180b39553: movzx eax, r12b
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x180b39557: and ebx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x180b39559: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t429;
    *(uint8_t*)0x7fff001fedde = t430;
    *(uint8_t*)0x7fff001feddd = t431;
    *(uint8_t*)0x7fff001feddc = t432;
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint64_t*)0x7fff001fedd8 = v4186;

    // 0x180b39567: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t436;
    *(uint8_t*)0x7fff001fed5e = t437;
    *(uint8_t*)0x7fff001fed5d = t438;
    *(uint8_t*)0x7fff001fed5c = t439;
    *(uint8_t*)0x7fff001fed5b = t440;
    *(uint8_t*)0x7fff001fed5a = t441;
    *(uint8_t*)0x7fff001fed59 = t442;
    *(uint64_t*)0x7fff001fed58 = v4215;

    // 0x180b39655: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4487;

    // 0x180b396a5: cmp r9, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x180b396de: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4643;

    // 0x180b396ec: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v4674;

    // 0x180b396f9: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t451;
    *(uint8_t*)0x7fff001fedae = t452;
    *(uint8_t*)0x7fff001fedad = t453;
    *(uint8_t*)0x7fff001fedac = t454;
    *(uint8_t*)0x7fff001fedab = t455;
    *(uint8_t*)0x7fff001fedaa = t456;
    *(uint8_t*)0x7fff001feda9 = t457;
    *(uint64_t*)0x7fff001feda8 = v4477;

    // 0x180b39706: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4504;

    // 0x180b39837: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x9e;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0x26;
    *(uint8_t*)0x7fff001fedd4 = 0x99;
    *(uint8_t*)0x7fff001fedd3 = 0xb5;
    *(uint8_t*)0x7fff001fedd2 = 0x19;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v5057;

    // 0x180b3983f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t458;
    *(uint8_t*)0x7fff001fed9e = t459;
    *(uint8_t*)0x7fff001fed9d = t460;
    *(uint8_t*)0x7fff001fed9c = t461;
    *(uint8_t*)0x7fff001fed9b = t462;
    *(uint8_t*)0x7fff001fed9a = t463;
    *(uint8_t*)0x7fff001fed99 = t464;
    *(uint64_t*)0x7fff001fed98 = v5070;

    // 0x180b3984a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v5083;

    // 0x180b39863: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t465;
    *(uint8_t*)0x7fff001fed96 = t466;
    *(uint8_t*)0x7fff001fed95 = t467;
    *(uint8_t*)0x7fff001fed94 = t468;
    *(uint8_t*)0x7fff001fed93 = t469;
    *(uint8_t*)0x7fff001fed92 = t470;
    *(uint8_t*)0x7fff001fed91 = t471;
    *(uint64_t*)0x7fff001fed90 = v5100;

    // 0x180b39878: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t472;
    *(uint8_t*)0x7fff001fed7e = t473;
    *(uint8_t*)0x7fff001fed7d = t474;
    *(uint8_t*)0x7fff001fed7c = t475;
    *(uint8_t*)0x7fff001fed7b = t476;
    *(uint8_t*)0x7fff001fed7a = t477;
    *(uint8_t*)0x7fff001fed79 = t478;
    *(uint64_t*)0x7fff001fed78 = v5115;

    // 0x180b39886: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v5128;

    // 0x180b39894: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5141;

    // 0x180b398a7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5158;

    // 0x180b398bd: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x180b398f4: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x180b39902: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t479;
    *(uint8_t*)0x7fff001fee0e = t480;
    *(uint8_t*)0x7fff001fee0d = t481;
    *(uint8_t*)0x7fff001fee0c = t482;
    *(uint8_t*)0x7fff001fee0b = t483;
    *(uint8_t*)0x7fff001fee0a = t484;
    *(uint8_t*)0x7fff001fee09 = t485;
    *(uint64_t*)0x7fff001fee08 = v5258;

    // 0x180b39971: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t486;
    *(uint8_t*)0x7fff001fee16 = t487;
    *(uint8_t*)0x7fff001fee15 = t488;
    *(uint8_t*)0x7fff001fee14 = t489;
    *(uint8_t*)0x7fff001fee13 = t490;
    *(uint8_t*)0x7fff001fee12 = t491;
    *(uint8_t*)0x7fff001fee11 = t492;
    *(uint64_t*)0x7fff001fee10 = v5407;

    // 0x180b39982: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5247;

    // 0x180b3998d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = v5453;

    // 0x180b39a09: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v5622;

    // 0x180b39b5d: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b39b63: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b39ba4: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b39bab: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x12d48dc;

    // 0x180b39bcb: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b39be2: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x2f;

    // 0x180b39bed: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v6307;

    // 0x180b39bf5: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v6320;

    // 0x180b39bfe: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t521;
    *(uint8_t*)0x7fff001fee7e = t522;
    *(uint8_t*)0x7fff001fee7d = t523;
    *(uint8_t*)0x7fff001fee7c = t524;
    *(uint8_t*)0x7fff001fee7b = t525;
    *(uint8_t*)0x7fff001fee7a = t526;
    *(uint8_t*)0x7fff001fee79 = t527;
    *(uint64_t*)0x7fff001fee78 = v6333;

    // 0x180b39c07: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t528;
    *(uint8_t*)0x7fff001feebe = t529;
    *(uint8_t*)0x7fff001feebd = t530;
    *(uint8_t*)0x7fff001feebc = t531;
    *(uint8_t*)0x7fff001feebb = t532;
    *(uint8_t*)0x7fff001feeba = t533;
    *(uint8_t*)0x7fff001feeb9 = t534;
    *(uint64_t*)0x7fff001feeb8 = v6346;

    // 0x180b39c0c: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t535;
    *(uint8_t*)0x7fff001feec6 = t536;
    *(uint8_t*)0x7fff001feec5 = t537;
    *(uint8_t*)0x7fff001feec4 = t538;
    *(uint8_t*)0x7fff001feec3 = t539;
    *(uint8_t*)0x7fff001feec2 = t540;
    *(uint8_t*)0x7fff001feec1 = t541;
    *(uint64_t*)0x7fff001feec0 = v5810;

    // 0x180b39c14: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t542;
    *(uint8_t*)0x7fff001fef0e = t543;
    *(uint8_t*)0x7fff001fef0d = t544;
    *(uint8_t*)0x7fff001fef0c = t545;
    *(uint8_t*)0x7fff001fef0b = t546;
    *(uint8_t*)0x7fff001fef0a = t547;
    *(uint8_t*)0x7fff001fef09 = t548;
    *(uint64_t*)0x7fff001fef08 = v5834;

    // 0x180b39c21: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t549;
    *(uint8_t*)0x7fff001fef36 = t550;
    *(uint8_t*)0x7fff001fef35 = t551;
    *(uint8_t*)0x7fff001fef34 = t552;
    *(uint8_t*)0x7fff001fef33 = t553;
    *(uint8_t*)0x7fff001fef32 = t554;
    *(uint8_t*)0x7fff001fef31 = t555;
    *(uint64_t*)0x7fff001fef30 = v5891;

    // 0x180b39c51: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6446;

    // 0x180b39c71: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6483;

    // 0x180b39d21: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v6679;

    // 0x180b39d55: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6732;

    // 0x1803c5fe7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5fec;

    // 0x1803c5ff4: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x1803c5ff9;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t563;
    *(uint8_t*)0x7fff001feff6 = t564;
    *(uint8_t*)0x7fff001feff5 = t565;
    *(uint8_t*)0x7fff001feff4 = t566;
    *(uint8_t*)0x7fff001feff3 = t567;
    *(uint8_t*)0x7fff001feff2 = t568;
    *(uint8_t*)0x7fff001feff1 = t569;
    *(uint64_t*)0x7fff001feff0 = v6981;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t570;
    *(uint8_t*)0x7fff001fefee = t571;
    *(uint8_t*)0x7fff001fefed = t572;
    *(uint8_t*)0x7fff001fefec = t573;
    *(uint8_t*)0x7fff001fefeb = t574;
    *(uint8_t*)0x7fff001fefea = t575;
    *(uint8_t*)0x7fff001fefe9 = t576;
    *(uint64_t*)0x7fff001fefe8 = v6985;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t577;
    *(uint8_t*)0x7fff001fefe6 = t578;
    *(uint8_t*)0x7fff001fefe5 = t579;
    *(uint8_t*)0x7fff001fefe4 = t580;
    *(uint8_t*)0x7fff001fefe3 = t581;
    *(uint8_t*)0x7fff001fefe2 = t582;
    *(uint8_t*)0x7fff001fefe1 = t583;
    *(uint64_t*)0x7fff001fefe0 = v7005;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6995;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t584;
    *(uint8_t*)0x7fff001fefd6 = t585;
    *(uint8_t*)0x7fff001fefd5 = t586;
    *(uint8_t*)0x7fff001fefd4 = t587;
    *(uint8_t*)0x7fff001fefd3 = t588;
    *(uint8_t*)0x7fff001fefd2 = t589;
    *(uint8_t*)0x7fff001fefd1 = t590;
    *(uint64_t*)0x7fff001fefd0 = v7001;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t591;
    *(uint8_t*)0x7fff001fefce = t592;
    *(uint8_t*)0x7fff001fefcd = t593;
    *(uint8_t*)0x7fff001fefcc = t594;
    *(uint8_t*)0x7fff001fefcb = t595;
    *(uint8_t*)0x7fff001fefca = t596;
    *(uint8_t*)0x7fff001fefc9 = t597;
    *(uint64_t*)0x7fff001fefc8 = v6959;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t598;
    *(uint8_t*)0x7fff001fefc6 = t599;
    *(uint8_t*)0x7fff001fefc5 = t600;
    *(uint8_t*)0x7fff001fefc4 = t601;
    *(uint8_t*)0x7fff001fefc3 = t602;
    *(uint8_t*)0x7fff001fefc2 = t603;
    *(uint8_t*)0x7fff001fefc1 = t604;
    *(uint64_t*)0x7fff001fefc0 = v7015;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t605;
    *(uint8_t*)0x7fff001fefbe = t606;
    *(uint8_t*)0x7fff001fefbd = t607;
    *(uint8_t*)0x7fff001fefbc = t608;
    *(uint8_t*)0x7fff001fefbb = t609;
    *(uint8_t*)0x7fff001fefba = t610;
    *(uint8_t*)0x7fff001fefb9 = t611;
    *(uint64_t*)0x7fff001fefb8 = v6993;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7143;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t612;
    *(uint8_t*)0x7fff001fef9e = t613;
    *(uint8_t*)0x7fff001fef9d = t614;
    *(uint8_t*)0x7fff001fef9c = t615;
    *(uint8_t*)0x7fff001fef9b = t616;
    *(uint8_t*)0x7fff001fef9a = t617;
    *(uint8_t*)0x7fff001fef99 = t618;
    *(uint64_t*)0x7fff001fef98 = v7143;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t619;
    *(uint8_t*)0xa7a9e26ed394751e = t619;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t620;
    *(uint8_t*)0xa7a9e26ed394751e = t620;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t621;
    *(uint8_t*)0xa7a9e26ed394751e = t621;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t622;
    *(uint8_t*)0xa7a9e26ed394751e = t622;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t623;
    *(uint8_t*)0xa7a9e26ed394751e = t623;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t624;
    *(uint8_t*)0xa7a9e26ed394751e = t624;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t625;
    *(uint8_t*)0xa7a9e26ed394751e = t625;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t626;
    *(uint8_t*)0xa7a9e26ed394751e = t626;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t627;
    *(uint8_t*)0xa7a9e26ed394751e = t627;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t628;
    *(uint8_t*)0xa7a9e26ed394751e = t628;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t629;
    *(uint8_t*)0xa7a9e26ed394751e = t629;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t630;
    *(uint8_t*)0xa7a9e26ed394751e = t630;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t631;
    *(uint8_t*)0xa7a9e26ed394751e = t631;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t632;
    *(uint8_t*)0xa7a9e26ed394751e = t632;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t633;
    *(uint8_t*)0xa7a9e26ed394751e = t633;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t634;
    *(uint8_t*)0xa7a9e26ed394751e = t634;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t635;
    *(uint8_t*)0xa7a9e26ed394751e = t635;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t636;
    *(uint8_t*)0xa7a9e26ed394751e = t636;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t637;
    *(uint8_t*)0xa7a9e26ed394751e = t637;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t638;
    *(uint8_t*)0xa7a9e26ed394751e = t638;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t639;
    *(uint8_t*)0xa7a9e26ed394751e = t639;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t640;
    *(uint8_t*)0xa7a9e26ed394751e = t640;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t641;
    *(uint8_t*)0xa7a9e26ed394751e = t641;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t642;
    *(uint8_t*)0xa7a9e26ed394751e = t642;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t643;
    *(uint8_t*)0xa7a9e26ed394751e = t643;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t644;
    *(uint8_t*)0xa7a9e26ed394751e = t644;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t645;
    *(uint8_t*)0xa7a9e26ed394751e = t645;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t646;
    *(uint8_t*)0xa7a9e26ed394751e = t646;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t647;
    *(uint8_t*)0xa7a9e26ed394751e = t647;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t648;
    *(uint8_t*)0xa7a9e26ed394751e = t648;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t649;
    *(uint8_t*)0xa7a9e26ed394751e = t649;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t650;
    *(uint8_t*)0xa7a9e26ed394751e = t650;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t651;
    *(uint8_t*)0xa7a9e26ed394751e = t651;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t652;
    *(uint8_t*)0xa7a9e26ed394751e = t652;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t653;
    *(uint8_t*)0xa7a9e26ed394751e = t653;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t654;
    *(uint8_t*)0xa7a9e26ed394751e = t654;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t655;
    *(uint8_t*)0xa7a9e26ed394751e = t655;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t656;
    *(uint8_t*)0xa7a9e26ed394751e = t656;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t657;
    *(uint8_t*)0xa7a9e26ed394751e = t657;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t658;
    *(uint8_t*)0xa7a9e26ed394751e = t658;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t659;
    *(uint8_t*)0xa7a9e26ed394751e = t659;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t660;
    *(uint8_t*)0xa7a9e26ed394751e = t660;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t661;
    *(uint8_t*)0xa7a9e26ed394751e = t661;
```
