# Devirtualized pseudocode — chain bdll_1803fbd34

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fbd34` |
| seed | `0xb08b57f6ae5f651b` |
| insns_emulated | `875` |
| expected_insns | `781` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 781 |
| raw mem_writes | 1009 |
| stmts after lifting | 1790 |
| constant-only writes before fold | 899 |
| constant-only writes after fold  | 899 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 402 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3688 ^ v3686)
    t2 = (v3690 * v3686)
    t3 = (v3701 >> 0x3c)
    t4 = (v3710 >> 0x20)
    t5 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
    t6 = (v3728 ^ v3726)
    t7 = (v3730 * v3726)
    t8 = (v3741 >> 0x3c)
    t9 = (v3750 >> 0x20)
   t10 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t11 = (v3719 ^ v3697)
   t12 = (v3766 * v3686)
   t13 = (v3759 ^ v3737)
   t14 = (v3777 * v3726)
   t15 = (v3773 ^ v3784)
   t16 = (v3795 ^ v3788)
   t17 = (v3806 ^ v3804)
   t18 = (v3808 * v3804)
   t19 = (v3819 >> 0x3c)
   t20 = (v3828 >> 0x20)
   t21 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t22 = (v3837 ^ v3815)
   t23 = (v3844 * v3804)
   t24 = (v3851 ^ v3784)
   t25 = (v3862 ^ v3855)
   t26 = (v3864 | v3797)
   t27 = concat(extract<63:8>(v3737), ((v3910 == 1) ? 0x1 : 0x0))
   t28 = (v3927 ^ v3925)
   t29 = (v3940 * v3925)
   t30 = (v3951 >> 0x3c)
   t31 = (v3960 >> 0x20)
   t32 = (v3962 >> (zext<64>(extract<7:0>(v3953)) & 0x3f))
   t33 = (v3969 ^ v3947)
   t34 = (v3976 * v3925)
   t35 = concat(0x0, (0x1 & ((v3910 == 1) ? 0x1 : 0x0)))
   t36 = (v3983 ^ v3784)
   t37 = (v4001 ^ v3994)
   t38 = concat(0x0, ((v4015 == 1) ? 0x1 : 0x0))
   t39 = (v4034 ^ v4032)
   t40 = (v4036 * v4032)
   t41 = (v4047 >> 0x3c)
   t42 = (v4056 >> 0x20)
   t43 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t44 = zext<?>(v4073)
   t45 = zext<?>(v4076)
   t46 = (v4065 ^ v4043)
   t47 = (v4095 * v4032)
   t48 = (v4102 ^ v3784)
   t49 = (v4132 - v4124)
   t50 = (v4142 + v4134)
   t51 = (v4144 * v4077)
   t52 = (v4152 + v4124)
   t53 = (v4373 - v4156)
   t54 = (v4550 - v4156)
   t55 = (v4557 - v4383)
   t56 = (v4573 + v4565)
   t57 = (v4587 ^ v4583)
   t58 = (v4589 * v4583)
   t59 = (v4600 >> 0x3c)
   t60 = (v4609 >> 0x20)
   t61 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t62 = (v4618 ^ v4596)
   t63 = (v4634 ^ v4632)
   t64 = (v4636 * v4632)
   t65 = (v4647 >> 0x3c)
   t66 = (v4656 >> 0x20)
   t67 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
   t68 = (v4625 * v4583)
   t69 = (v4665 ^ v4643)
   t70 = (v4676 * v4632)
   t71 = (v4672 ^ v4683)
   t72 = (v4696 ^ v4694)
   t73 = (v4700 * v4694)
   t74 = (v4711 >> 0x3c)
   t75 = (v4720 >> 0x20)
   t76 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t77 = (v4736 ^ v4687)
   t78 = (v4729 ^ v4707)
   t79 = (v4745 * v4694)
   t80 = (v4752 ^ v4683)
   t81 = (v4763 ^ v4756)
   t82 = (v4765 | v4738)
   t83 = (v4781 ^ v4779)
   t84 = (v4783 * v4779)
   t85 = (v4794 >> 0x3c)
   t86 = (v4803 >> 0x20)
   t87 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
   t88 = (v4812 ^ v4790)
   t89 = (v4819 * v4779)
   t90 = (v4826 ^ v4683)
   t91 = (v4837 ^ v4830)
   t92 = (v4883 + v4156)
   t93 = (v4893 - v4885)
   t94 = (v4839 | v4772)
   t95 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t96 = (v4934 ^ v4930)
   t97 = (v4936 * v4930)
   t98 = (v4947 >> 0x3c)
   t99 = (v4956 >> 0x20)
  t100 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
  t101 = (v4965 ^ v4943)
  t102 = (v4972 * v4930)
  t103 = (v4979 ^ v4683)
  t104 = (v4983 - v4156)
  t105 = (v4990 - v4383)
  t106 = (v5022 + v5014)
  t107 = (v4885 + v3448)
  t108 = (v5048 + v5040)
  t109 = (v5112 ^ v4932)
  t110 = (v5121 - v5114)
  t111 = (v5194 - v5192)
  t112 = (v5204 | v3873)
  t113 = (v5196 * v5206)
  t114 = (v5192 + v5213)
  t115 = -(v5217)
  t116 = (v5213 + v5239)
  t117 = -(v5243)
  t118 = zext<?>(v5267)
  t119 = (v5268 - v5235)
  t120 = (v5272 - v5239)
  t121 = (v5239 + v5235)
  t122 = (v5356 & v5110)
  t123 = (v5358 + v5358)
  t124 = (v5354 + v5110)
  t125 = (v5373 - v5365)
  t126 = (v5270 >> 0x22)
  t127 = (v5396 >> 0x22)
  t128 = zext<?>(v5405)
  t129 = (v5385 & v5413)
  t130 = (v5375 & v5413)
  t131 = (v5429 >> 0x23)
  t132 = (v5387 >> 0x23)
  t133 = zext<?>(v5453)
  t134 = (v5377 & v5413)
  t135 = zext<?>(v5477)
  t136 = (v5478 << 0x23)
  t137 = (v5486 | v5462)
  t138 = (v5500 - v5502)
  t139 = (v5504 * v5206)
  t140 = -(v5502)
  t141 = (v5516 - v5512)
  t142 = (v5534 + v5512)
  t143 = (v5502 + v5538)
  t144 = -(v5538)
  t145 = (v5587 - v5589)
  t146 = (v5206 * v5591)
  t147 = (v5589 + v5599)
  t148 = (v5605 - v5599)
  t149 = (v5591 - v5599)
  t150 = (v5613 + v5637)
  t151 = (v5629 - v5637)
  t152 = (v5354 - v5493)
  t153 = concat(extract<63:8>(v5637), 0x0)
  t154 = (v5686 | v3905)
  t155 = concat(0x7fff001fee, ((v5693 == 0) ? 0x1 : 0x0))
  t156 = concat(0x7fff001fee, (((v5693 == 0) ? 0x1 : 0x0) & 0x24))
  t157 = zext<?>(v5780)
  t158 = (v5772 | v5781)
  t159 = (v5797 * v5790)
  t160 = (v5799 + v5493)
  t161 = (v5925 & v5923)
  t162 = (v5913 & v5923)
  t163 = (v5902 >> 0x29)
  t164 = zext<?>(v5972)
  t165 = (v5915 & v5923)
  t166 = (v6004 << 0x29)
  t167 = (v6006 | v5981)
  t168 = (v6022 & v6020)
  t169 = (v6013 >> 0x1f)
  t170 = (v6031 & v6020)
  t171 = (v6038 * 0x68552011)
  t172 = (v6049 << 0x1f)
  t173 = (v6024 * 0x68552011)
  t174 = (v6051 + v6058)
  t175 = (v6024 * 0xe97c00c)
  t176 = (v6074 << 0x1f)
  t177 = (v6076 + v6062)
  t178 = (v6091 & v6083)
  t179 = (v6093 + v6093)
  t180 = (v6108 + v6083)
  t181 = (v6110 - v6100)
  t182 = zext<?>(v6128)
  t183 = zext<?>(v6131)
  t184 = zext<?>(v6139)
  t185 = zext<?>(v6148)
  t186 = zext<?>(v6156)
  t187 = zext<?>(v6164)
  t188 = zext<?>(v6169)
  t189 = zext<?>(v6178)
  t190 = zext<?>(v6183)
  t191 = (v6045 >> 0x1f)
  t192 = zext<?>(v6199)
  t193 = (v6070 >> 0x1f)
  t194 = zext<?>(v6215)
  t195 = (v6062 & v6224)
  t196 = (v6224 & v6083)
  t197 = (v6083 & v5923)
  t198 = (v6118 & v5923)
  t199 = (v6254 >> 0x29)
  t200 = concat(0x0, (((~(v6272) & ~(v6276)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6288)
  t202 = (v6233 >> 0x28)
  t203 = zext<?>(v6306)
  t204 = zext<?>(v6314)
  t205 = zext<?>(v6322)
  t206 = zext<?>(v6330)
  t207 = zext<?>(v6346)
  t208 = (v6120 & v5923)
  t209 = zext<?>(v6370)
  t210 = zext<?>(v6394)
  t211 = (v6395 << 0x29)
  t212 = (v6403 | v6355)
  t213 = -(v6410)
  t214 = (v6447 + v6410)
  t215 = (v6474 * v5790)
  t216 = (v6507 + v4106)
  t217 = (v6558 * v4077)
  t218 = (v6552 - v6566)
  t219 = (v6578 + v6570)
  t220 = (v6570 - v6588)
  t221 = (v6600 + v6592)
  t222 = (v6624 + v6622)
  t223 = (v6638 + v6566)
  t224 = (v6646 + v6588)
  t225 = (v6678 + v6670)
  t226 = (v6680 + v5062)
  t227 = (v6842 * v6840)
  t228 = (v6848 >> 0x20)
  t229 = (v6857 >> 0x3c)
  t230 = (v6850 >> (zext<64>(extract<7:0>(v6859)) & 0x3f))
  t231 = (v6866 ^ v6844)
  t232 = (v6873 * v6840)
  t233 = (v6880 ^ v6728)
  t234 = (v6891 * v6884)
  t235 = (v6897 ^ v6893)
  t236 = (v6906 * v6884)
  t237 = (v6912 ^ v6908)
  t238 = (v6921 * v6884)
  t239 = (v6927 ^ v6923)
  t240 = (v6946 * v6838)
  t241 = extract<127:64>((zext<?>(v6946) * zext<?>(v6838)))
  t242 = extract<63:0>(bvudiv(concat(v6949, v6948), zext<?>(v6836)))
  t243 = extract<63:0>(bvurem(concat(v6949, v6948), zext<?>(v6836)))
  t244 = extract<63:56>(v2059)
  t245 = extract<55:48>(v2059)
  t246 = extract<47:40>(v2059)
  t247 = extract<39:32>(v2059)
  t248 = extract<31:24>(v2059)
  t249 = extract<23:16>(v2059)
  t250 = extract<15:8>(v2059)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2051)
  t294 = extract<55:48>(v2051)
  t295 = extract<47:40>(v2051)
  t296 = extract<39:32>(v2051)
  t297 = extract<31:24>(v2051)
  t298 = extract<23:16>(v2051)
  t299 = extract<15:8>(v2051)
  t300 = extract<63:56>(v2247)
  t301 = extract<55:48>(v2247)
  t302 = extract<47:40>(v2247)
  t303 = extract<39:32>(v2247)
  t304 = extract<31:24>(v2247)
  t305 = extract<23:16>(v2247)
  t306 = extract<15:8>(v2247)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v3461)
  t329 = extract<55:48>(v3461)
  t330 = extract<47:40>(v3461)
  t331 = extract<39:32>(v3461)
  t332 = extract<31:24>(v3461)
  t333 = extract<23:16>(v3461)
  t334 = extract<15:8>(v3461)
  t335 = extract<63:56>(v3474)
  t336 = extract<55:48>(v3474)
  t337 = extract<47:40>(v3474)
  t338 = extract<39:32>(v3474)
  t339 = extract<31:24>(v3474)
  t340 = extract<23:16>(v3474)
  t341 = extract<15:8>(v3474)
  t342 = extract<63:56>(v3487)
  t343 = extract<55:48>(v3487)
  t344 = extract<47:40>(v3487)
  t345 = extract<39:32>(v3487)
  t346 = extract<31:24>(v3487)
  t347 = extract<23:16>(v3487)
  t348 = extract<15:8>(v3487)
  t349 = extract<63:56>(v3500)
  t350 = extract<55:48>(v3500)
  t351 = extract<47:40>(v3500)
  t352 = extract<39:32>(v3500)
  t353 = extract<31:24>(v3500)
  t354 = extract<23:16>(v3500)
  t355 = extract<15:8>(v3500)
  t356 = extract<63:56>(v3513)
  t357 = extract<55:48>(v3513)
  t358 = extract<47:40>(v3513)
  t359 = extract<39:32>(v3513)
  t360 = extract<31:24>(v3513)
  t361 = extract<23:16>(v3513)
  t362 = extract<15:8>(v3513)
  t363 = extract<63:56>(v3537)
  t364 = extract<55:48>(v3537)
  t365 = extract<47:40>(v3537)
  t366 = extract<39:32>(v3537)
  t367 = extract<31:24>(v3537)
  t368 = extract<23:16>(v3537)
  t369 = extract<15:8>(v3537)
  t370 = extract<63:56>(v3552)
  t371 = extract<55:48>(v3552)
  t372 = extract<47:40>(v3552)
  t373 = extract<39:32>(v3552)
  t374 = extract<31:24>(v3552)
  t375 = extract<23:16>(v3552)
  t376 = extract<15:8>(v3552)
  t377 = extract<63:56>(v3578)
  t378 = extract<55:48>(v3578)
  t379 = extract<47:40>(v3578)
  t380 = extract<39:32>(v3578)
  t381 = extract<31:24>(v3578)
  t382 = extract<23:16>(v3578)
  t383 = extract<15:8>(v3578)
  t384 = extract<63:56>(v3905)
  t385 = extract<55:48>(v3905)
  t386 = extract<47:40>(v3905)
  t387 = extract<39:32>(v3905)
  t388 = extract<31:24>(v3905)
  t389 = extract<23:16>(v3905)
  t390 = extract<15:8>(v3905)
  t391 = extract<63:56>(v3550)
  t392 = extract<55:48>(v3550)
  t393 = extract<47:40>(v3550)
  t394 = extract<39:32>(v3550)
  t395 = extract<31:24>(v3550)
  t396 = extract<23:16>(v3550)
  t397 = extract<15:8>(v3550)
  t398 = extract<63:56>(v4010)
  t399 = extract<55:48>(v4010)
  t400 = extract<47:40>(v4010)
  t401 = extract<39:32>(v4010)
  t402 = extract<31:24>(v4010)
  t403 = extract<23:16>(v4010)
  t404 = extract<15:8>(v4010)
  t405 = (0x1 & ((v3910 == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v4072)
  t407 = (extract<31:0>(v4030) & v4073)
  t408 = extract<63:56>(v4077)
  t409 = extract<55:48>(v4077)
  t410 = extract<47:40>(v4077)
  t411 = extract<39:32>(v4077)
  t412 = extract<31:24>(v4076)
  t413 = extract<23:16>(v4076)
  t414 = extract<15:8>(v4076)
  t415 = extract<63:56>(v4106)
  t416 = extract<55:48>(v4106)
  t417 = extract<47:40>(v4106)
  t418 = extract<39:32>(v4106)
  t419 = extract<31:24>(v4106)
  t420 = extract<23:16>(v4106)
  t421 = extract<15:8>(v4106)
  t422 = extract<63:56>(v5062)
  t423 = extract<55:48>(v5062)
  t424 = extract<47:40>(v5062)
  t425 = extract<39:32>(v5062)
  t426 = extract<31:24>(v5062)
  t427 = extract<23:16>(v5062)
  t428 = extract<15:8>(v5062)
  t429 = extract<31:0>(v5110)
  t430 = (extract<31:0>(v5398) & extract<31:0>(v5389))
  t431 = (v5422 - v5415)
  t432 = ((extract<31:0>(v5438) + extract<31:0>(v5431)) + zext<?>(v5447))
  t433 = (v5422 - v5462)
  t434 = (v5453 - (v5405 + zext<?>(v5471)))
  t435 = extract<63:56>(v5697)
  t436 = extract<55:48>(v5697)
  t437 = extract<47:40>(v5697)
  t438 = extract<39:32>(v5697)
  t439 = extract<31:24>(v5697)
  t440 = extract<23:16>(v5697)
  t441 = extract<15:8>(v5697)
  t442 = extract<63:56>(v5184)
  t443 = extract<55:48>(v5184)
  t444 = extract<47:40>(v5184)
  t445 = extract<39:32>(v5184)
  t446 = extract<31:24>(v5184)
  t447 = extract<23:16>(v5184)
  t448 = extract<15:8>(v5184)
  t449 = extract<63:56>(v5352)
  t450 = extract<55:48>(v5352)
  t451 = extract<47:40>(v5352)
  t452 = extract<39:32>(v5352)
  t453 = extract<31:24>(v5352)
  t454 = extract<23:16>(v5352)
  t455 = extract<15:8>(v5352)
  t456 = extract<63:56>(v5579)
  t457 = extract<55:48>(v5579)
  t458 = extract<47:40>(v5579)
  t459 = extract<39:32>(v5579)
  t460 = extract<31:24>(v5579)
  t461 = extract<23:16>(v5579)
  t462 = extract<15:8>(v5579)
  t463 = extract<63:56>(v5661)
  t464 = extract<55:48>(v5661)
  t465 = extract<47:40>(v5661)
  t466 = extract<39:32>(v5661)
  t467 = extract<31:24>(v5661)
  t468 = extract<23:16>(v5661)
  t469 = extract<15:8>(v5661)
  t470 = (((v5693 == 0) ? 0x1 : 0x0) & 0x24)
  t471 = zext<?>(v5779)
  t472 = extract<63:56>(v5803)
  t473 = extract<55:48>(v5803)
  t474 = extract<47:40>(v5803)
  t475 = extract<39:32>(v5803)
  t476 = extract<31:24>(v5803)
  t477 = extract<23:16>(v5803)
  t478 = extract<15:8>(v5803)
  t479 = (v5934 - v5927)
  t480 = (extract<31:0>(v5941) + zext<?>(v5966))
  t481 = extract<31:0>(v6024)
  t482 = (v6128 << 0x1f)
  t483 = (v6131 - extract<31:0>(v6024))
  t484 = (v5972 >> 0x15)
  t485 = (v6148 & 0x3)
  t486 = (v6156 * 0x68552011)
  t487 = (v6139 + v6164)
  t488 = (extract<31:0>(v6038) * 0xe97c00c)
  t489 = (v6169 + v6178)
  t490 = (extract<31:0>(v6192) + v6183)
  t491 = (extract<31:0>(v6208) + v6199)
  t492 = (v6058 - v6226)
  t493 = (v6233 - v6226)
  t494 = ((extract<31:0>(v6278) + v6215) + zext<?>(v6282))
  t495 = (v6288 << 0x16)
  t496 = (extract<31:0>(v6297) | v6306)
  t497 = (v6288 << 0x15)
  t498 = (v6314 & 0x415f93)
  t499 = (v6247 - v6240)
  t500 = ((extract<31:0>(v6256) + v6322) + zext<?>(v6340))
  t501 = (v6247 - v6355)
  t502 = (v6346 - (v6330 + zext<?>(v6364)))
  t503 = extract<63:56>(v6381)
  t504 = extract<55:48>(v6381)
  t505 = extract<47:40>(v6381)
  t506 = extract<39:32>(v6381)
  t507 = extract<31:24>(v6381)
  t508 = extract<23:16>(v6381)
  t509 = extract<15:8>(v6381)
  t510 = (v6370 + 0x20afc9)
  t511 = extract<63:56>(v6451)
  t512 = extract<55:48>(v6451)
  t513 = extract<47:40>(v6451)
  t514 = extract<39:32>(v6451)
  t515 = extract<31:24>(v6451)
  t516 = extract<23:16>(v6451)
  t517 = extract<15:8>(v6451)
  t518 = extract<63:56>(v6486)
  t519 = extract<55:48>(v6486)
  t520 = extract<47:40>(v6486)
  t521 = extract<39:32>(v6486)
  t522 = extract<31:24>(v6486)
  t523 = extract<23:16>(v6486)
  t524 = extract<15:8>(v6486)
  t525 = extract<63:56>(v6515)
  t526 = extract<55:48>(v6515)
  t527 = extract<47:40>(v6515)
  t528 = extract<39:32>(v6515)
  t529 = extract<31:24>(v6515)
  t530 = extract<23:16>(v6515)
  t531 = extract<15:8>(v6515)
  t532 = extract<63:56>(v6764)
  t533 = extract<55:48>(v6764)
  t534 = extract<47:40>(v6764)
  t535 = extract<39:32>(v6764)
  t536 = extract<31:24>(v6764)
  t537 = extract<23:16>(v6764)
  t538 = extract<15:8>(v6764)
  t539 = extract<63:56>(v6722)
  t540 = extract<55:48>(v6722)
  t541 = extract<47:40>(v6722)
  t542 = extract<39:32>(v6722)
  t543 = extract<31:24>(v6722)
  t544 = extract<23:16>(v6722)
  t545 = extract<15:8>(v6722)
  t546 = extract<63:56>(v6756)
  t547 = extract<55:48>(v6756)
  t548 = extract<47:40>(v6756)
  t549 = extract<39:32>(v6756)
  t550 = extract<31:24>(v6756)
  t551 = extract<23:16>(v6756)
  t552 = extract<15:8>(v6756)
  t553 = (v6914 & v6899)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18147611f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d4e65: mov rbp, rsp
    rbp = v2783;

    // 0x1816d4e6f: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1816d4e74: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1816d4e9a: mov rax, rcx
    rax = v2820;

    // 0x1816d4eda: mov rdi, rsi
    rdi = v2906;

    // 0x1816d4f1d: add r10, rdx
    r10 = v2992;

    // 0x1816d4f2d: mov rdx, rcx
    rdx = v2820;

    // 0x1816d4f47: add rsi, rdi
    rsi = v3041;

    // 0x1816d4f80: mov r11, rdx
    r11 = v3084;

    // 0x1816d4f8a: mov rcx, r11
    rcx = v3109;

    // 0x1816d4f91: mov r9, r11
    r9 = v3109;

    // 0x1816d4f9b: add rdi, r8
    rdi = v3090;

    // 0x1816d4faf: mov r8, rdx
    r8 = v3084;

    // 0x1816d4fb9: mov rcx, r8
    rcx = v3168;

    // 0x1816d4fc0: mov r11, r8
    r11 = v3168;

    // 0x1816d4feb: mov rbx, rdx
    rbx = v3084;

    // 0x1816d4ff5: mov rcx, rbx
    rcx = v3236;

    // 0x1816d4ffc: mov rax, rbx
    rax = v3236;

    // 0x1816d501a: mov rbx, rdx
    rbx = v3084;

    // 0x1816d5024: mov rcx, rbx
    rcx = v3294;

    // 0x1816d502b: mov r14, rbx
    r14 = v3294;

    // 0x1816d5072: mov rcx, rdx
    rcx = v3384;

    // 0x1816d5079: mov rbx, rdx
    rbx = v3384;

    // 0x1816d509c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1816d50a4: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1816d50ad: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816d50b9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816d50c5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816d50d4: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1816d50e7: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1816d50f3: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1816d50fb: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1816d5107: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1816d5113: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1816d5122: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1816d517c: mov r12, r15
    r12 = v2807;

    // 0x1816d51a2: mov r9, r11
    r9 = v3550;

    // 0x1816d51a5: xor r9, r8
    r9 = t1;

    // 0x1816d51a8: imul r9, r8
    r9 = t2;

    // 0x1816d51ac: mov rcx, r9
    rcx = v3697;

    // 0x1816d51af: shr rcx, 0x3c
    rcx = t3;

    // 0x1816d51b3: mov rdi, r9
    rdi = v3697;

    // 0x1816d51b6: shr rdi, 0x20
    rdi = t4;

    // 0x1816d51ba: shr rdi, cl
    rdi = t5;

    // 0x1816d51c7: mov rbx, r11
    rbx = v3550;

    // 0x1816d51ca: xor rbx, r10
    rbx = t6;

    // 0x1816d51cd: imul rbx, r10
    rbx = t7;

    // 0x1816d51d1: mov rcx, rbx
    rcx = v3737;

    // 0x1816d51d4: shr rcx, 0x3c
    rcx = t8;

    // 0x1816d51d8: mov rsi, rbx
    rsi = v3737;

    // 0x1816d51db: shr rsi, 0x20
    rsi = t9;

    // 0x1816d51df: shr rsi, cl
    rsi = t10;

    // 0x1816d51e2: xor rdi, r9
    rdi = t11;

    // 0x1816d51e5: imul rdi, r8
    rdi = t12;

    // 0x1816d51e9: xor rsi, rbx
    rsi = t13;

    // 0x1816d51ec: imul rsi, r10
    rsi = t14;

    // 0x1816d51f0: xor rdi, rsi
    rdi = t15;

    // 0x1816d51fd: xor r9, rdi
    r9 = t16;

    // 0x1816d520a: mov r8, r11
    r8 = v3550;

    // 0x1816d520d: xor r8, rdi
    r8 = t17;

    // 0x1816d5210: imul r8, rdi
    r8 = t18;

    // 0x1816d5214: mov rcx, r8
    rcx = v3815;

    // 0x1816d5217: shr rcx, 0x3c
    rcx = t19;

    // 0x1816d521b: mov r10, r8
    r10 = v3815;

    // 0x1816d521e: shr r10, 0x20
    r10 = t20;

    // 0x1816d5222: shr r10, cl
    r10 = t21;

    // 0x1816d5225: xor r10, r8
    r10 = t22;

    // 0x1816d5228: imul r10, rdi
    r10 = t23;

    // 0x1816d522c: xor r10, rsi
    r10 = t24;

    // 0x1816d5239: xor rdi, r10
    rdi = t25;

    // 0x1816d524f: sub r8, rdx
    r8 = v3891;

    // 0x1816d5252: imul r8, rcx
    r8 = v3893;

    // 0x1816d5256: or rdi, r9
    rdi = t26;

    // 0x1816d5260: sete bl
    rbx = t27;

    // 0x1816d526d: mov r9, r11
    r9 = v3550;

    // 0x1816d5274: xor r9, rdi
    r9 = t28;

    // 0x1816d5277: imul r9, rdi
    r9 = t29;

    // 0x1816d527b: mov rcx, r9
    rcx = v3947;

    // 0x1816d527e: shr rcx, 0x3c
    rcx = t30;

    // 0x1816d5282: mov r10, r9
    r10 = v3947;

    // 0x1816d5285: shr r10, 0x20
    r10 = t31;

    // 0x1816d5289: shr r10, cl
    r10 = t32;

    // 0x1816d528c: xor r10, r9
    r10 = t33;

    // 0x1816d528f: imul r10, rdi
    r10 = t34;

    // 0x1816d5293: and al, bl
    rax = t35;

    // 0x1816d5295: xor r10, rsi
    r10 = t36;

    // 0x1816d52a4: xor rdi, r10
    rdi = t37;

    // 0x1816d52ae: sete cl
    rcx = t38;

    // 0x1816d52b1: mov r10, rcx
    r10 = v4028;

    // 0x1816d52be: mov r9, r11
    r9 = v3550;

    // 0x1816d52c1: xor r9, rdi
    r9 = t39;

    // 0x1816d52c4: imul r9, rdi
    r9 = t40;

    // 0x1816d52c8: mov rcx, r9
    rcx = v4043;

    // 0x1816d52cb: shr rcx, 0x3c
    rcx = t41;

    // 0x1816d52cf: mov r11, r9
    r11 = v4043;

    // 0x1816d52d2: shr r11, 0x20
    r11 = t42;

    // 0x1816d52d6: shr r11, cl
    r11 = t43;

    // 0x1816d52d9: movzx eax, al
    rax = t44;

    // 0x1816d52dc: and r10d, eax
    r10 = t45;

    // 0x1816d52e3: xor r11, r9
    r11 = t46;

    // 0x1816d52e6: imul r11, rdi
    r11 = t47;

    // 0x1816d52ea: xor r11, rsi
    r11 = t48;

    // 0x1816d52f4: add r8, rdx
    r8 = v3901;

    // 0x1816d52f7: mov rax, r11
    rax = v4106;

    // 0x1816d52fa: sub rax, r8
    rax = t49;

    // 0x1816d5307: add r14, rax
    r14 = t50;

    // 0x1816d530a: imul r14, r10
    r14 = t51;

    // 0x1816d530e: add r14, r8
    r14 = t52;

    // 0x1816d531b: mov rsi, r13
    rsi = v3636;

    // 0x1816d531e: xor rsi, rdx
    rsi = v4164;

    // 0x1816d5325: mov rcx, rsi
    rcx = v4175;

    // 0x1816d532c: mov rax, rsi
    rax = v4175;

    // 0x1816d5340: mov r8, r13
    r8 = v3636;

    // 0x1816d5343: xor r8, rdi
    r8 = v4204;

    // 0x1816d534a: mov rcx, r8
    rcx = v4215;

    // 0x1816d5351: mov r10, r8
    r10 = v4215;

    // 0x1816d5358: shr r10, cl
    r10 = v4230;

    // 0x1816d5383: mov rdi, r13
    rdi = v3636;

    // 0x1816d5386: xor rdi, rsi
    rdi = v4282;

    // 0x1816d538d: mov rcx, rdi
    rcx = v4293;

    // 0x1816d5394: mov r8, rdi
    r8 = v4293;

    // 0x1816d53cf: sub r15, r14
    r15 = t53;

    // 0x1816d53d2: imul r15, rsi
    r15 = v4375;

    // 0x1816d53e6: mov rdi, r13
    rdi = v3636;

    // 0x1816d53e9: xor rdi, rsi
    rdi = v4396;

    // 0x1816d53f0: mov rcx, rdi
    rcx = v4407;

    // 0x1816d53f7: mov r8, rdi
    r8 = v4407;

    // 0x1816d542b: mov r10, rdx
    r10 = v4479;

    // 0x1816d543c: mov rsi, r13
    rsi = v3636;

    // 0x1816d543f: xor rsi, rdx
    rsi = v4499;

    // 0x1816d5446: mov rcx, rsi
    rcx = v4510;

    // 0x1816d544d: mov r8, rsi
    r8 = v4510;

    // 0x1816d5461: sub r8, r14
    r8 = t54;

    // 0x1816d5464: sub r8, r15
    r8 = t55;

    // 0x1816d5471: add r11, r8
    r11 = t56;

    // 0x1816d547e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3461;

    // 0x1816d5482: mov rsi, rdi
    rsi = v4585;

    // 0x1816d5485: xor rsi, rdx
    rsi = t57;

    // 0x1816d5488: imul rsi, rdx
    rsi = t58;

    // 0x1816d548c: mov rcx, rsi
    rcx = v4596;

    // 0x1816d548f: shr rcx, 0x3c
    rcx = t59;

    // 0x1816d5493: mov rax, rsi
    rax = v4596;

    // 0x1816d5496: shr rax, 0x20
    rax = t60;

    // 0x1816d549a: shr rax, cl
    rax = t61;

    // 0x1816d549d: xor rax, rsi
    rax = t62;

    // 0x1816d54aa: mov rbx, rdi
    rbx = v4585;

    // 0x1816d54ad: xor rbx, rsi
    rbx = t63;

    // 0x1816d54b0: imul rbx, rsi
    rbx = t64;

    // 0x1816d54b4: mov rcx, rbx
    rcx = v4643;

    // 0x1816d54b7: shr rcx, 0x3c
    rcx = t65;

    // 0x1816d54bb: mov r8, rbx
    r8 = v4643;

    // 0x1816d54be: shr r8, 0x20
    r8 = t66;

    // 0x1816d54c2: shr r8, cl
    r8 = t67;

    // 0x1816d54c5: imul rax, rdx
    rax = t68;

    // 0x1816d54c9: xor r8, rbx
    r8 = t69;

    // 0x1816d54cc: imul r8, rsi
    r8 = t70;

    // 0x1816d54d0: xor rax, r8
    rax = t71;

    // 0x1816d54dd: mov rsi, rdi
    rsi = v4585;

    // 0x1816d54e0: mov r9, rdi
    r9 = v4585;

    // 0x1816d54e3: xor rsi, rdx
    rsi = t72;

    // 0x1816d54e6: imul rsi, rdx
    rsi = t73;

    // 0x1816d54ea: mov rcx, rsi
    rcx = v4707;

    // 0x1816d54ed: shr rcx, 0x3c
    rcx = t74;

    // 0x1816d54f1: mov rbx, rsi
    rbx = v4707;

    // 0x1816d54f4: shr rbx, 0x20
    rbx = t75;

    // 0x1816d54f8: shr rbx, cl
    rbx = t76;

    // 0x1816d5505: xor rcx, rax
    rcx = t77;

    // 0x1816d5508: xor rbx, rsi
    rbx = t78;

    // 0x1816d550b: imul rbx, rdx
    rbx = t79;

    // 0x1816d550f: xor rbx, r8
    rbx = t80;

    // 0x1816d551c: xor rdi, rbx
    rdi = t81;

    // 0x1816d551f: or rdi, rcx
    rdi = t82;

    // 0x1816d552c: mov rdx, r9
    rdx = v4698;

    // 0x1816d552f: xor rdx, rax
    rdx = t83;

    // 0x1816d5532: imul rdx, rax
    rdx = t84;

    // 0x1816d5536: mov rcx, rdx
    rcx = v4790;

    // 0x1816d5539: shr rcx, 0x3c
    rcx = t85;

    // 0x1816d553d: mov rbx, rdx
    rbx = v4790;

    // 0x1816d5540: shr rbx, 0x20
    rbx = t86;

    // 0x1816d5544: shr rbx, cl
    rbx = t87;

    // 0x1816d5547: xor rbx, rdx
    rbx = t88;

    // 0x1816d554a: imul rbx, rax
    rbx = t89;

    // 0x1816d554e: xor rbx, r8
    rbx = t90;

    // 0x1816d555b: xor rcx, rbx
    rcx = t91;

    // 0x1816d5562: mov rax, r12
    rax = v3653;

    // 0x1816d556a: mov r12, qword ptr [rbp - 0x30]
    r12 = v2906;

    // 0x1816d5578: lea rdx, [r15 + r11]
    rdx = v4383;

    // 0x1816d557c: add rdx, r14
    rdx = t92;

    // 0x1816d5589: sub rsi, rdx
    rsi = t93;

    // 0x1816d5592: or rcx, rdi
    rcx = t94;

    // 0x1816d5595: sete al
    rax = t95;

    // 0x1816d55a5: mov r9, qword ptr [rbp - 0x20]
    r9 = v3461;

    // 0x1816d55a9: mov rax, r9
    rax = v4932;

    // 0x1816d55ac: xor rax, r10
    rax = t96;

    // 0x1816d55af: imul rax, r10
    rax = t97;

    // 0x1816d55b3: mov rcx, rax
    rcx = v4943;

    // 0x1816d55b6: shr rcx, 0x3c
    rcx = t98;

    // 0x1816d55ba: mov rdi, rax
    rdi = v4943;

    // 0x1816d55bd: shr rdi, 0x20
    rdi = t99;

    // 0x1816d55c1: shr rdi, cl
    rdi = t100;

    // 0x1816d55c4: xor rdi, rax
    rdi = t101;

    // 0x1816d55c7: imul rdi, r10
    rdi = t102;

    // 0x1816d55cb: xor rdi, r8
    rdi = t103;

    // 0x1816d55ce: sub rdi, r14
    rdi = t104;

    // 0x1816d55d1: sub rdi, r15
    rdi = t105;

    // 0x1816d55d4: sub rdi, r11
    rdi = v4998;

    // 0x1816d55d7: sub rdi, rsi
    rdi = v5006;

    // 0x1816d55e4: add rax, rdi
    rax = t106;

    // 0x1816d55e7: add rdx, qword ptr [rbp - 0x68]
    rdx = t107;

    // 0x1816d55eb: add rdx, rsi
    rdx = v5032;

    // 0x1816d55f8: add rcx, rdx
    rcx = t108;

    // 0x1816d55ff: add rcx, rax
    rcx = v5050;

    // 0x1816d5617: or r8, qword ptr [rbp - 0x10]
    r8 = v2964;

    // 0x1816d561b: mov r11, qword ptr [rbp - 0x80]
    r11 = v3550;

    // 0x1816d561f: mov rax, r11
    rax = v5110;

    // 0x1816d5622: xor rax, r9
    rax = t109;

    // 0x1816d5625: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3474;

    // 0x1816d562c: sub rsi, rax
    rsi = t110;

    // 0x1816d562f: mov rcx, r12
    rcx = v4923;

    // 0x1816d5636: mov r15, qword ptr [rbp - 0x70]
    r15 = v4870;

    // 0x1816d563a: or rcx, r15
    rcx = v5144;

    // 0x1816d5641: or r8, rcx
    r8 = v5146;

    // 0x1816d5644: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4479;

    // 0x1816d5648: or r8, rdi
    r8 = v5171;

    // 0x1816d564f: add r8, rax
    r8 = v5114;

    // 0x1816d5652: mov rax, qword ptr [rbp - 0xa0]
    rax = v3487;

    // 0x1816d5659: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3537;

    // 0x1816d565d: sub rbx, rax
    rbx = t111;

    // 0x1816d5660: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4077;

    // 0x1816d5664: or rsi, qword ptr [rbp - 0x60]
    rsi = t112;

    // 0x1816d5668: imul rbx, rsi
    rbx = t113;

    // 0x1816d566c: add rax, rbx
    rax = t114;

    // 0x1816d566f: mov r9, qword ptr [rbp - 0x98]
    r9 = v3606;

    // 0x1816d5676: sub r9, rax
    r9 = t115;

    // 0x1816d5679: mov r10, rax
    r10 = v5217;

    // 0x1816d567c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4360;

    // 0x1816d5680: imul r9, rcx
    r9 = v5227;

    // 0x1816d5684: add rbx, r9
    rbx = t116;

    // 0x1816d5687: neg rbx
    rbx = t117;

    // 0x1816d568a: mov rax, rdi
    rax = v5171;

    // 0x1816d5691: mov r14, rbx
    r14 = v5251;

    // 0x1816d5694: mov edi, r11d
    rdi = t118;

    // 0x1816d5697: mov rbx, r11
    rbx = v5110;

    // 0x1816d569a: sub rdi, r10
    rdi = t119;

    // 0x1816d569d: sub rdi, r9
    rdi = t120;

    // 0x1816d56a0: sub rdi, rax
    rdi = v5280;

    // 0x1816d56a7: add r9, r10
    r9 = t121;

    // 0x1816d56aa: sub r14, rax
    r14 = v5265;

    // 0x1816d56ad: add r9, rax
    r9 = v5300;

    // 0x1816d56b0: sub r14, rdi
    r14 = v5308;

    // 0x1816d56b3: add r9, rdi
    r9 = v5316;

    // 0x1816d56ba: add r9, r14
    r9 = v5332;

    // 0x1816d56bd: mov r15, r9
    r15 = v5344;

    // 0x1816d56c0: mov r12, qword ptr [rbp - 0x28]
    r12 = v3552;

    // 0x1816d56c4: mov r9, r12
    r9 = v5354;

    // 0x1816d56c7: and r9, r11
    r9 = t122;

    // 0x1816d56ca: add r9, r9
    r9 = t123;

    // 0x1816d56cd: lea rax, [r12 + r11]
    rax = t124;

    // 0x1816d56d1: mov rdi, rax
    rdi = v5373;

    // 0x1816d56d4: sub rax, r9
    rax = t125;

    // 0x1816d56d7: mov r10, r11
    r10 = v5110;

    // 0x1816d56da: mov r9, r11
    r9 = v5110;

    // 0x1816d56dd: shr rbx, 0x22
    rbx = t126;

    // 0x1816d56e1: mov r11, r12
    r11 = v5354;

    // 0x1816d56e4: shr r11, 0x22
    r11 = t127;

    // 0x1816d56e8: and r11d, ebx
    r11 = t128;

    // 0x1816d56f5: and r10, rbx
    r10 = t129;

    // 0x1816d56f8: and rdi, rbx
    rdi = t130;

    // 0x1816d56fb: mov r14, r12
    r14 = v5354;

    // 0x1816d56fe: shr r14, 0x23
    r14 = t131;

    // 0x1816d5702: shr r9, 0x23
    r9 = t132;

    // 0x1816d5709: adc r9d, r14d
    r9 = t133;

    // 0x1816d570c: and rax, rbx
    rax = t134;

    // 0x1816d5712: sbb r9d, r11d
    r9 = t135;

    // 0x1816d5715: shl r9, 0x23
    r9 = t136;

    // 0x1816d5719: or r9, rax
    r9 = t137;

    // 0x1816d571c: mov rax, r9
    rax = v5493;

    // 0x1816d571f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3500;

    // 0x1816d5726: sub rax, rdi
    rax = t138;

    // 0x1816d5729: imul rax, rsi
    rax = t139;

    // 0x1816d572d: sub r13, rdi
    r13 = t140;

    // 0x1816d5730: sub r13, rax
    r13 = t141;

    // 0x1816d5733: mov r11, rcx
    r11 = v5237;

    // 0x1816d5736: imul r13, rcx
    r13 = v5524;

    // 0x1816d573a: add r13, rax
    r13 = t142;

    // 0x1816d573d: add rdi, r13
    rdi = t143;

    // 0x1816d5740: mov r14, qword ptr [rbp - 0x10]
    r14 = v5146;

    // 0x1816d5744: mov rax, r14
    rax = v5554;

    // 0x1816d5747: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4479;

    // 0x1816d574b: or rax, rcx
    rax = v5558;

    // 0x1816d574e: neg r13
    r13 = t144;

    // 0x1816d5755: add r13, rdi
    r13 = v5546;

    // 0x1816d5758: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3513;

    // 0x1816d575f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3591;

    // 0x1816d5766: sub r10, rdi
    r10 = t145;

    // 0x1816d5769: imul rsi, r10
    rsi = t146;

    // 0x1816d576d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3621;

    // 0x1816d5777: add rdi, rsi
    rdi = t147;

    // 0x1816d577a: sub rbx, rsi
    rbx = t148;

    // 0x1816d577d: sub r10, rsi
    r10 = t149;

    // 0x1816d5780: imul rbx, r11
    rbx = v5621;

    // 0x1816d5784: add rdi, rbx
    rdi = t150;

    // 0x1816d5787: sub r10, rbx
    r10 = t151;

    // 0x1816d578e: add r10, rdi
    r10 = v5641;

    // 0x1816d5791: sub r12, r9
    r12 = t152;

    // 0x1816d5794: mov bl, byte ptr [rbp - 1]
    rbx = t153;

    // 0x1816d5799: mov rax, qword ptr [rbp - 0xa8]
    rax = v4010;

    // 0x1816d57a0: or rax, qword ptr [rbp - 0xb0]
    rax = t154;

    // 0x1816d57a7: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1816d57ab: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5062;

    // 0x1816d57c8: setne al
    rax = t155;

    // 0x1816d57cb: or al, bl
    rax = t155;

    // 0x1816d57cd: and al, dl
    rax = t156;

    // 0x1816d57cf: mov rdx, r14
    rdx = v5554;

    // 0x1816d57d2: or rdx, r11
    rdx = v5532;

    // 0x1816d57d5: movzx eax, al
    rax = t157;

    // 0x1816d57d8: or rdx, rax
    rdx = t158;

    // 0x1816d57db: or rdx, rcx
    rdx = v5783;

    // 0x1816d57de: mov rax, r12
    rax = v5669;

    // 0x1816d57e1: imul rax, rdx
    rax = t159;

    // 0x1816d57e5: add rax, r9
    rax = t160;

    // 0x1816d57ec: mov r8, qword ptr [rbp - 0x50]
    r8 = v3565;

    // 0x1816d57f0: mov rax, r8
    rax = v5822;

    // 0x1816d5815: or rsi, rax
    rsi = v5842;

    // 0x1816d5818: or rdi, rsi
    rdi = v5865;

    // 0x1816d5827: or r8, rsi
    r8 = v5879;

    // 0x1816d582a: mov r10, qword ptr [rbp - 0x20]
    r10 = v3461;

    // 0x1816d582e: lea rax, [r8 + r10]
    rax = v5902;

    // 0x1816d5835: mov r9, rax
    r9 = v5904;

    // 0x1816d5838: sub rax, r8
    rax = v5904;

    // 0x1816d5845: mov r8, r10
    r8 = v5902;

    // 0x1816d5848: and r8, rsi
    r8 = t161;

    // 0x1816d584b: and r9, rsi
    r9 = t162;

    // 0x1816d584e: shr r10, 0x29
    r10 = t163;

    // 0x1816d585d: adc edi, r10d
    rdi = t164;

    // 0x1816d5860: and rax, rsi
    rax = t165;

    // 0x1816d5866: sbb edi, ebx
    rdi = t164;

    // 0x1816d5868: mov rbx, rdi
    rbx = v5996;

    // 0x1816d586b: shl rbx, 0x29
    rbx = t166;

    // 0x1816d586f: or rbx, rax
    rbx = t167;

    // 0x1816d5877: mov r15, rbx
    r15 = v6013;

    // 0x1816d587a: and r15, rax
    r15 = t168;

    // 0x1816d587d: shr rbx, 0x1f
    rbx = t169;

    // 0x1816d5881: and rbx, rax
    rbx = t170;

    // 0x1816d5884: imul r13, rbx, 0x68552011
    r13 = t171;

    // 0x1816d588b: mov r14, r13
    r14 = v6045;

    // 0x1816d588e: shl r14, 0x1f
    r14 = t172;

    // 0x1816d5892: imul r10, r15, 0x68552011
    r10 = t173;

    // 0x1816d5899: add r14, r10
    r14 = t174;

    // 0x1816d589c: imul rax, r15, 0xe97c00c
    rax = t175;

    // 0x1816d58a3: mov r11, rax
    r11 = v6070;

    // 0x1816d58a6: shl r11, 0x1f
    r11 = t176;

    // 0x1816d58aa: add r11, r14
    r11 = t177;

    // 0x1816d58b7: and r12, r11
    r12 = t178;

    // 0x1816d58ba: add r12, r12
    r12 = t179;

    // 0x1816d58c7: add r8, r11
    r8 = t180;

    // 0x1816d58ca: mov r9, r8
    r9 = v6110;

    // 0x1816d58cd: sub r8, r12
    r8 = t181;

    // 0x1816d58d0: mov r12d, r15d
    r12 = t182;

    // 0x1816d58d3: shl r12d, 0x1f
    r12 = t183;

    // 0x1816d58d7: sub r12d, r15d
    r12 = t184;

    // 0x1816d58da: shr edi, 0x15
    rdi = t185;

    // 0x1816d58dd: and edi, 3
    rdi = t186;

    // 0x1816d58e0: imul edi, edi, 0x68552011
    rdi = t187;

    // 0x1816d58e6: add r12d, edi
    r12 = t188;

    // 0x1816d58e9: imul edi, ebx, 0xe97c00c
    rdi = t189;

    // 0x1816d58ef: add r12d, edi
    r12 = t190;

    // 0x1816d58f2: shr r13, 0x1f
    r13 = t191;

    // 0x1816d58f6: add r13d, r12d
    r13 = t192;

    // 0x1816d58f9: shr rax, 0x1f
    rax = t193;

    // 0x1816d58fd: add eax, r13d
    rax = t194;

    // 0x1816d590a: and r14, rbx
    r14 = t195;

    // 0x1816d590d: and rbx, r11
    rbx = t196;

    // 0x1816d5910: and r11, rsi
    r11 = t197;

    // 0x1816d5913: and r9, rsi
    r9 = t198;

    // 0x1816d5916: mov rdi, rbx
    rdi = v6233;

    // 0x1816d5919: shr rdi, 0x29
    rdi = t199;

    // 0x1816d5923: seta r15b
    r15 = t200;

    // 0x1816d592a: adc r15d, eax
    r15 = t201;

    // 0x1816d592d: shr rbx, 0x28
    rbx = t202;

    // 0x1816d5931: mov eax, r15d
    rax = t201;

    // 0x1816d5934: shl r15d, 0x16
    r15 = t203;

    // 0x1816d5938: or ebx, r15d
    rbx = t204;

    // 0x1816d593b: shl eax, 0x15
    rax = t205;

    // 0x1816d593e: and ebx, 0x415f93
    rbx = t206;

    // 0x1816d5947: adc edi, eax
    rdi = t207;

    // 0x1816d5949: and r8, rsi
    r8 = t208;

    // 0x1816d594f: sbb edi, ebx
    rdi = t209;

    // 0x1816d5951: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1816d5955: mov rax, qword ptr [rbp - 0x28]
    rax = v5803;

    // 0x1816d5961: add edi, 0x20afc9
    rdi = t210;

    // 0x1816d5967: shl rdi, 0x29
    rdi = t211;

    // 0x1816d596b: or rdi, r8
    rdi = t212;

    // 0x1816d596e: mov rax, qword ptr [rbp - 0xe8]
    rax = v2876;

    // 0x1816d5975: or rax, qword ptr [rbp - 0x88]
    rax = v6417;

    // 0x1816d597c: or rax, qword ptr [rbp - 0x30]
    rax = v6419;

    // 0x1816d5980: mov rsi, rax
    rsi = v6426;

    // 0x1816d5983: mov r8, qword ptr [rbp - 0x50]
    r8 = v3565;

    // 0x1816d5987: mov rax, r8
    rax = v6435;

    // 0x1816d598a: sub rax, rdi
    rax = t213;

    // 0x1816d598d: imul rax, rsi
    rax = v6439;

    // 0x1816d5991: add rax, rdi
    rax = t214;

    // 0x1816d599f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3578;

    // 0x1816d59a6: sub rsi, rax
    rsi = v6472;

    // 0x1816d59a9: imul rsi, rdx
    rsi = t215;

    // 0x1816d59ad: add rsi, rax
    rsi = v6482;

    // 0x1816d59c6: add rax, qword ptr [rbp - 0xd8]
    rax = t216;

    // 0x1816d59df: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3873;

    // 0x1816d59e3: imul rax, rdx
    rax = v6534;

    // 0x1816d59f8: imul r8, rdx
    r8 = v6544;

    // 0x1816d5a09: imul rdx, qword ptr [rbp - 0x58]
    rdx = t217;

    // 0x1816d5a0e: sub r8, rdx
    r8 = t218;

    // 0x1816d5a1b: add rsi, r8
    rsi = t219;

    // 0x1816d5a1e: imul rsi, qword ptr [rbp - 0x40]
    rsi = v6580;

    // 0x1816d5a23: sub r8, rsi
    r8 = t220;

    // 0x1816d5a30: add rdi, r8
    rdi = t221;

    // 0x1816d5a37: sub r8, rdi
    r8 = v6592;

    // 0x1816d5a3a: mov r9, r8
    r9 = v6614;

    // 0x1816d5a47: add r8, r9
    r8 = t222;

    // 0x1816d5a56: add rax, rdx
    rax = t223;

    // 0x1816d5a59: add rax, rsi
    rax = t224;

    // 0x1816d5a5c: add rax, rdi
    rax = v6654;

    // 0x1816d5a5f: add rax, r8
    rax = v6662;

    // 0x1816d5a6c: add rcx, rax
    rcx = t225;

    // 0x1816d5a6f: add rcx, qword ptr [rbp - 0x18]
    rcx = t226;

    // 0x1816d5a7a: pop rbp
    rbp = v2057;

    // 0x1803919b6: mov rsp, r12
    rsp = v6379;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5184;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5352;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5579;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5661;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v6381;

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
    rax = v6451;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6486;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6738;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6736;

    // 0x18000fb89: mov rdx, r8
    rdx = v6728;

    // 0x18000fb8c: imul rdx, rax
    rdx = t227;

    // 0x18000fb90: mov r10, rdx
    r10 = v6844;

    // 0x18000fb93: shr r10, 0x20
    r10 = t228;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6844;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t229;

    // 0x18000fb9e: shr r10, cl
    r10 = t230;

    // 0x18000fba1: xor r10, rdx
    r10 = t231;

    // 0x18000fba4: imul r10, rax
    r10 = t232;

    // 0x18000fba8: xor r10, r8
    r10 = t233;

    // 0x18000fbb5: imul rax, r10
    rax = t234;

    // 0x18000fbc3: xor rcx, rax
    rcx = t235;

    // 0x18000fbd0: imul rax, r10
    rax = t236;

    // 0x18000fbde: xor r8, rax
    r8 = t237;

    // 0x18000fbeb: imul rax, r10
    rax = t238;

    // 0x18000fbf9: xor rsi, rax
    rsi = t239;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6899;

    // 0x18000fc04: mov rax, r10
    rax = v6936;

    // 0x18000fc07: mul r9
    rax = t240;
    rdx = t241;

    // 0x18000fc0a: div r11
    rax = t242;
    rdx = t243;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee7f = t251;
    *(uint8_t*)0x7fff001fee7e = t252;
    *(uint8_t*)0x7fff001fee7d = t253;
    *(uint8_t*)0x7fff001fee7c = t254;
    *(uint8_t*)0x7fff001fee7b = t255;
    *(uint8_t*)0x7fff001fee7a = t256;
    *(uint8_t*)0x7fff001fee79 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001feebf = t265;
    *(uint8_t*)0x7fff001feebe = t266;
    *(uint8_t*)0x7fff001feebd = t267;
    *(uint8_t*)0x7fff001feebc = t268;
    *(uint8_t*)0x7fff001feebb = t269;
    *(uint8_t*)0x7fff001feeba = t270;
    *(uint8_t*)0x7fff001feeb9 = t271;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t272;
    *(uint8_t*)0x7fff001feec6 = t273;
    *(uint8_t*)0x7fff001feec5 = t274;
    *(uint8_t*)0x7fff001feec4 = t275;
    *(uint8_t*)0x7fff001feec3 = t276;
    *(uint8_t*)0x7fff001feec2 = t277;
    *(uint8_t*)0x7fff001feec1 = t278;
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
    *(uint8_t*)0x7fff001feee7 = t279;
    *(uint8_t*)0x7fff001feee6 = t280;
    *(uint8_t*)0x7fff001feee5 = t281;
    *(uint8_t*)0x7fff001feee4 = t282;
    *(uint8_t*)0x7fff001feee3 = t283;
    *(uint8_t*)0x7fff001feee2 = t284;
    *(uint8_t*)0x7fff001feee1 = t285;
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
    *(uint8_t*)0x7fff001feeff = t286;
    *(uint8_t*)0x7fff001feefe = t287;
    *(uint8_t*)0x7fff001feefd = t288;
    *(uint8_t*)0x7fff001feefc = t289;
    *(uint8_t*)0x7fff001feefb = t290;
    *(uint8_t*)0x7fff001feefa = t291;
    *(uint8_t*)0x7fff001feef9 = t292;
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
    *(uint8_t*)0x7fff001fef0f = t293;
    *(uint8_t*)0x7fff001fef0e = t294;
    *(uint8_t*)0x7fff001fef0d = t295;
    *(uint8_t*)0x7fff001fef0c = t296;
    *(uint8_t*)0x7fff001fef0b = t297;
    *(uint8_t*)0x7fff001fef0a = t298;
    *(uint8_t*)0x7fff001fef09 = t299;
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
    *(uint8_t*)0x7fff001fef37 = t300;
    *(uint8_t*)0x7fff001fef36 = t301;
    *(uint8_t*)0x7fff001fef35 = t302;
    *(uint8_t*)0x7fff001fef34 = t303;
    *(uint8_t*)0x7fff001fef33 = t304;
    *(uint8_t*)0x7fff001fef32 = t305;
    *(uint8_t*)0x7fff001fef31 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef7f = t314;
    *(uint8_t*)0x7fff001fef7e = t315;
    *(uint8_t*)0x7fff001fef7d = t316;
    *(uint8_t*)0x7fff001fef7c = t317;
    *(uint8_t*)0x7fff001fef7b = t318;
    *(uint8_t*)0x7fff001fef7a = t319;
    *(uint8_t*)0x7fff001fef79 = t320;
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
    *(uint8_t*)0x7fff001fefbf = t321;
    *(uint8_t*)0x7fff001fefbe = t322;
    *(uint8_t*)0x7fff001fefbd = t323;
    *(uint8_t*)0x7fff001fefbc = t324;
    *(uint8_t*)0x7fff001fefbb = t325;
    *(uint8_t*)0x7fff001fefba = t326;
    *(uint8_t*)0x7fff001fefb9 = t327;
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

    // 0x1803fbd4b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181476130: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18147613e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181476153: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1816d4e64: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d4e93: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1816d4eb9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffccd314b9c8b1b1;

    // 0x1816d4ec0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2876;

    // 0x1816d4ed3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffccd314b9c8b1b2;

    // 0x1816d4edd: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2906;

    // 0x1816d4eed: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5f1b407318b2034;

    // 0x1816d4ef4: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1816d4f03: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5f1b407318b2033;

    // 0x1816d4f0a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2964;

    // 0x1816d5099: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9cbf6492eebb7996;

    // 0x1816d50a0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0x83;
    *(uint8_t*)0x7fff001fedcc = 0x96;
    *(uint8_t*)0x7fff001fedcb = 0x71;
    *(uint8_t*)0x7fff001fedca = 0x70;
    *(uint8_t*)0x7fff001fedc9 = 0x2b;
    *(uint64_t*)0x7fff001fedc8 = v3448;

    // 0x1816d50a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t328;
    *(uint8_t*)0x7fff001fee16 = t329;
    *(uint8_t*)0x7fff001fee15 = t330;
    *(uint8_t*)0x7fff001fee14 = t331;
    *(uint8_t*)0x7fff001fee13 = t332;
    *(uint8_t*)0x7fff001fee12 = t333;
    *(uint8_t*)0x7fff001fee11 = t334;
    *(uint64_t*)0x7fff001fee10 = v3461;

    // 0x1816d50b2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t335;
    *(uint8_t*)0x7fff001feda6 = t336;
    *(uint8_t*)0x7fff001feda5 = t337;
    *(uint8_t*)0x7fff001feda4 = t338;
    *(uint8_t*)0x7fff001feda3 = t339;
    *(uint8_t*)0x7fff001feda2 = t340;
    *(uint8_t*)0x7fff001feda1 = t341;
    *(uint64_t*)0x7fff001feda0 = v3474;

    // 0x1816d50be: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t342;
    *(uint8_t*)0x7fff001fed96 = t343;
    *(uint8_t*)0x7fff001fed95 = t344;
    *(uint8_t*)0x7fff001fed94 = t345;
    *(uint8_t*)0x7fff001fed93 = t346;
    *(uint8_t*)0x7fff001fed92 = t347;
    *(uint8_t*)0x7fff001fed91 = t348;
    *(uint64_t*)0x7fff001fed90 = v3487;

    // 0x1816d50cd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t349;
    *(uint8_t*)0x7fff001fed7e = t350;
    *(uint8_t*)0x7fff001fed7d = t351;
    *(uint8_t*)0x7fff001fed7c = t352;
    *(uint8_t*)0x7fff001fed7b = t353;
    *(uint8_t*)0x7fff001fed7a = t354;
    *(uint8_t*)0x7fff001fed79 = t355;
    *(uint64_t*)0x7fff001fed78 = v3500;

    // 0x1816d50dc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t356;
    *(uint8_t*)0x7fff001fed66 = t357;
    *(uint8_t*)0x7fff001fed65 = t358;
    *(uint8_t*)0x7fff001fed64 = t359;
    *(uint8_t*)0x7fff001fed63 = t360;
    *(uint8_t*)0x7fff001fed62 = t361;
    *(uint8_t*)0x7fff001fed61 = t362;
    *(uint64_t*)0x7fff001fed60 = v3513;

    // 0x1816d50e3: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1816d50ef: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v3537;

    // 0x1816d5103: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t370;
    *(uint8_t*)0x7fff001fee0e = t371;
    *(uint8_t*)0x7fff001fee0d = t372;
    *(uint8_t*)0x7fff001fee0c = t373;
    *(uint8_t*)0x7fff001fee0b = t374;
    *(uint8_t*)0x7fff001fee0a = t375;
    *(uint8_t*)0x7fff001fee09 = t376;
    *(uint64_t*)0x7fff001fee08 = v3552;

    // 0x1816d510f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3565;

    // 0x1816d511b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v3578;

    // 0x1816d512a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x2b;
    *(uint8_t*)0x7fff001fed76 = 0xa8;
    *(uint8_t*)0x7fff001fed75 = 0x3c;
    *(uint8_t*)0x7fff001fed74 = 0x6;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0x13;
    *(uint8_t*)0x7fff001fed71 = 0x12;
    *(uint64_t*)0x7fff001fed70 = v3591;

    // 0x1816d513f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3606;

    // 0x1816d5154: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3621;

    // 0x1816d517f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1751486913458d97;

    // 0x1816d5182: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816d5192: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1751486913458d98;

    // 0x1816d5241: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3873;

    // 0x1816d5259: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t384;
    *(uint8_t*)0x7fff001fed86 = t385;
    *(uint8_t*)0x7fff001fed85 = t386;
    *(uint8_t*)0x7fff001fed84 = t387;
    *(uint8_t*)0x7fff001fed83 = t388;
    *(uint8_t*)0x7fff001fed82 = t389;
    *(uint8_t*)0x7fff001fed81 = t390;
    *(uint64_t*)0x7fff001fed80 = v3905;

    // 0x1816d5270: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t391;
    *(uint8_t*)0x7fff001fedb6 = t392;
    *(uint8_t*)0x7fff001fedb5 = t393;
    *(uint8_t*)0x7fff001fedb4 = t394;
    *(uint8_t*)0x7fff001fedb3 = t395;
    *(uint8_t*)0x7fff001fedb2 = t396;
    *(uint8_t*)0x7fff001fedb1 = t397;
    *(uint64_t*)0x7fff001fedb0 = v3550;

    // 0x1816d52a7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v4010;

    // 0x1816d52d9: movzx eax, al
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x1816d52dc: and r10d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x1816d52df: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t408;
    *(uint8_t*)0x7fff001fedde = t409;
    *(uint8_t*)0x7fff001feddd = t410;
    *(uint8_t*)0x7fff001feddc = t411;
    *(uint8_t*)0x7fff001feddb = t412;
    *(uint8_t*)0x7fff001fedda = t413;
    *(uint8_t*)0x7fff001fedd9 = t414;
    *(uint64_t*)0x7fff001fedd8 = v4077;

    // 0x1816d52ed: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v4106;

    // 0x1816d53c1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4360;

    // 0x1816d541a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcffe9c9c43898045;

    // 0x1816d542e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4479;

    // 0x1816d5574: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4870;

    // 0x1816d5602: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v5062;

    // 0x1816d5610: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5085;

    // 0x1816d5632: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4923;

    // 0x1816d563d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5146;

    // 0x1816d5694: mov edi, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x1816d56e8: and r11d, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x1816d5706: cmp rdi, r10
    *(bytes<0>*)<sym> = t431;

    // 0x1816d5709: adc r9d, r14d
    *(bytes<0>*)<sym> = t432;

    // 0x1816d570f: cmp rdi, rax
    *(bytes<0>*)<sym> = t433;

    // 0x1816d5712: sbb r9d, r11d
    *(bytes<0>*)<sym> = t434;

    // 0x1816d57af: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t435;
    *(uint8_t*)0x7fff001fee46 = t436;
    *(uint8_t*)0x7fff001fee45 = t437;
    *(uint8_t*)0x7fff001fee44 = t438;
    *(uint8_t*)0x7fff001fee43 = t439;
    *(uint8_t*)0x7fff001fee42 = t440;
    *(uint8_t*)0x7fff001fee41 = t441;
    *(uint64_t*)0x7fff001fee40 = v5697;

    // 0x1816d57b2: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t442;
    *(uint8_t*)0x7fff001fee7e = t443;
    *(uint8_t*)0x7fff001fee7d = t444;
    *(uint8_t*)0x7fff001fee7c = t445;
    *(uint8_t*)0x7fff001fee7b = t446;
    *(uint8_t*)0x7fff001fee7a = t447;
    *(uint8_t*)0x7fff001fee79 = t448;
    *(uint64_t*)0x7fff001fee78 = v5184;

    // 0x1816d57b6: mov qword ptr [rax + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t449;
    *(uint8_t*)0x7fff001feebe = t450;
    *(uint8_t*)0x7fff001feebd = t451;
    *(uint8_t*)0x7fff001feebc = t452;
    *(uint8_t*)0x7fff001feebb = t453;
    *(uint8_t*)0x7fff001feeba = t454;
    *(uint8_t*)0x7fff001feeb9 = t455;
    *(uint64_t*)0x7fff001feeb8 = v5352;

    // 0x1816d57ba: mov qword ptr [rax + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t456;
    *(uint8_t*)0x7fff001feec6 = t457;
    *(uint8_t*)0x7fff001feec5 = t458;
    *(uint8_t*)0x7fff001feec4 = t459;
    *(uint8_t*)0x7fff001feec3 = t460;
    *(uint8_t*)0x7fff001feec2 = t461;
    *(uint8_t*)0x7fff001feec1 = t462;
    *(uint64_t*)0x7fff001feec0 = v5579;

    // 0x1816d57c1: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t463;
    *(uint8_t*)0x7fff001feee6 = t464;
    *(uint8_t*)0x7fff001feee5 = t465;
    *(uint8_t*)0x7fff001feee4 = t466;
    *(uint8_t*)0x7fff001feee3 = t467;
    *(uint8_t*)0x7fff001feee2 = t468;
    *(uint8_t*)0x7fff001feee1 = t469;
    *(uint64_t*)0x7fff001feee0 = v5661;

    // 0x1816d57d5: movzx eax, al
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x1816d57e8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t472;
    *(uint8_t*)0x7fff001fee0e = t473;
    *(uint8_t*)0x7fff001fee0d = t474;
    *(uint8_t*)0x7fff001fee0c = t475;
    *(uint8_t*)0x7fff001fee0b = t476;
    *(uint8_t*)0x7fff001fee0a = t477;
    *(uint8_t*)0x7fff001fee09 = t478;
    *(uint64_t*)0x7fff001fee08 = v5803;

    // 0x1816d585a: cmp r9, r8
    *(bytes<0>*)<sym> = t479;

    // 0x1816d585d: adc edi, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x1816d5863: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d58d0: mov r12d, r15d
    *(bytes<0>*)<sym> = t481;

    // 0x1816d58d3: shl r12d, 0x1f
    *(bytes<0>*)<sym> = t482;

    // 0x1816d58d7: sub r12d, r15d
    *(bytes<0>*)<sym> = t483;

    // 0x1816d58da: shr edi, 0x15
    *(bytes<0>*)<sym> = t484;

    // 0x1816d58dd: and edi, 3
    *(bytes<0>*)<sym> = t485;

    // 0x1816d58e0: imul edi, edi, 0x68552011
    *(bytes<0>*)<sym> = t486;

    // 0x1816d58e6: add r12d, edi
    *(bytes<0>*)<sym> = t487;

    // 0x1816d58e9: imul edi, ebx, 0xe97c00c
    *(bytes<0>*)<sym> = t488;

    // 0x1816d58ef: add r12d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1816d58f6: add r13d, r12d
    *(bytes<0>*)<sym> = t490;

    // 0x1816d58fd: add eax, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1816d5920: cmp r10, r14
    *(bytes<0>*)<sym> = t492;

    // 0x1816d5927: cmp rbx, r14
    *(bytes<0>*)<sym> = t493;

    // 0x1816d592a: adc r15d, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1816d5934: shl r15d, 0x16
    *(bytes<0>*)<sym> = t495;

    // 0x1816d5938: or ebx, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x1816d593b: shl eax, 0x15
    *(bytes<0>*)<sym> = t497;

    // 0x1816d593e: and ebx, 0x415f93
    *(bytes<0>*)<sym> = t498;

    // 0x1816d5944: cmp r9, r11
    *(bytes<0>*)<sym> = t499;

    // 0x1816d5947: adc edi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1816d594c: cmp r9, r8
    *(bytes<0>*)<sym> = t501;

    // 0x1816d594f: sbb edi, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1816d5959: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v6381;

    // 0x1816d5961: add edi, 0x20afc9
    *(bytes<0>*)<sym> = t510;

    // 0x1816d5994: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v6451;

    // 0x1816d59b0: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t518;
    *(uint8_t*)0x7fff001fefbe = t519;
    *(uint8_t*)0x7fff001fefbd = t520;
    *(uint8_t*)0x7fff001fefbc = t521;
    *(uint8_t*)0x7fff001fefbb = t522;
    *(uint8_t*)0x7fff001fefba = t523;
    *(uint8_t*)0x7fff001fefb9 = t524;
    *(uint64_t*)0x7fff001fefb8 = v6486;

    // 0x1816d59cd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t525;
    *(uint8_t*)0x7fff001fefde = t526;
    *(uint8_t*)0x7fff001fefdd = t527;
    *(uint8_t*)0x7fff001fefdc = t528;
    *(uint8_t*)0x7fff001fefdb = t529;
    *(uint8_t*)0x7fff001fefda = t530;
    *(uint8_t*)0x7fff001fefd9 = t531;
    *(uint64_t*)0x7fff001fefd8 = v6515;

    // 0x1803919b9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1803919be;

    // 0x1803919c6: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1803919cb;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t532;
    *(uint8_t*)0x7fff001feff6 = t533;
    *(uint8_t*)0x7fff001feff5 = t534;
    *(uint8_t*)0x7fff001feff4 = t535;
    *(uint8_t*)0x7fff001feff3 = t536;
    *(uint8_t*)0x7fff001feff2 = t537;
    *(uint8_t*)0x7fff001feff1 = t538;
    *(uint64_t*)0x7fff001feff0 = v6764;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t539;
    *(uint8_t*)0x7fff001fefee = t540;
    *(uint8_t*)0x7fff001fefed = t541;
    *(uint8_t*)0x7fff001fefec = t542;
    *(uint8_t*)0x7fff001fefeb = t543;
    *(uint8_t*)0x7fff001fefea = t544;
    *(uint8_t*)0x7fff001fefe9 = t545;
    *(uint64_t*)0x7fff001fefe8 = v6722;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe4 = t549;
    *(uint8_t*)0x7fff001fefe3 = t550;
    *(uint8_t*)0x7fff001fefe2 = t551;
    *(uint8_t*)0x7fff001fefe1 = t552;
    *(uint64_t*)0x7fff001fefe0 = v6756;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t553;
```
