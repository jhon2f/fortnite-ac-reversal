# Devirtualized pseudocode — chain bdll_1803ca83b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca83b` |
| seed | `0xccaf1ad87647a3b0` |
| insns_emulated | `4000` |
| expected_insns | `1561` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaade02e5c52dd7f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1532 |
| raw mem_writes | 6137 |
| stmts after lifting | 3107 |
| constant-only writes before fold | 1681 |
| constant-only writes after fold  | 1681 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 1124 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.15 |

## Final register state (meta.final_regs)

```
   rax = 0xaade02e5c52dc5d4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xa3e08f6ab83ac306
   rsp = 0x7fff001fef18
   rip = 0xaade02e5c52dd7f8
```

## CSE common sub-expressions

```
    t1 = (v3858 ^ v3856)
    t2 = (v3860 * v3856)
    t3 = (v3871 >> 0x3c)
    t4 = (v3880 >> 0x20)
    t5 = (v3882 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
    t6 = (v3889 ^ v3867)
    t7 = (v3920 * v3856)
    t8 = (v3933 ^ v3931)
    t9 = (v3935 * v3931)
   t10 = (v3946 >> 0x3c)
   t11 = (v3955 >> 0x20)
   t12 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t13 = (v3964 ^ v3942)
   t14 = (v3971 * v3931)
   t15 = (v3978 ^ v3927)
   t16 = (v3991 ^ v3989)
   t17 = (v3993 * v3989)
   t18 = (v4004 >> 0x3c)
   t19 = (v4013 >> 0x20)
   t20 = (v4015 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
   t21 = (v4029 ^ v3982)
   t22 = (v4022 ^ v4000)
   t23 = (v4038 * v3989)
   t24 = (v4045 ^ v3927)
   t25 = (v4056 ^ v4049)
   t26 = (v4058 | v4031)
   t27 = concat(0x0, ((v4087 == 1) ? 0x1 : 0x0))
   t28 = (v4093 ^ v4091)
   t29 = (v4095 * v4091)
   t30 = (v4106 >> 0x3c)
   t31 = (v4115 >> 0x20)
   t32 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
   t33 = (v4124 ^ v4102)
   t34 = (v4131 * v4091)
   t35 = (v4138 ^ v3927)
   t36 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4163)
   t38 = zext<?>(v4171)
   t39 = (v4067 * v4179)
   t40 = (v4402 - v4385)
   t41 = (v4619 - v4611)
   t42 = (v4629 + v4621)
   t43 = (v4653 ^ v4651)
   t44 = (v4655 * v4651)
   t45 = (v4666 >> 0x3c)
   t46 = (v4675 >> 0x20)
   t47 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t48 = (v4684 ^ v4662)
   t49 = (v4700 ^ v4698)
   t50 = (v4702 * v4698)
   t51 = (v4713 >> 0x3c)
   t52 = (v4722 >> 0x20)
   t53 = (v4724 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
   t54 = (v4691 * v4651)
   t55 = (v4731 ^ v4709)
   t56 = (v4742 * v4698)
   t57 = (v4738 ^ v4749)
   t58 = (v4762 ^ v4760)
   t59 = (v4764 * v4760)
   t60 = (v4775 >> 0x3c)
   t61 = (v4784 >> 0x20)
   t62 = (v4786 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
   t63 = (v4800 ^ v4753)
   t64 = (v4793 ^ v4771)
   t65 = (v4809 * v4760)
   t66 = (v4816 ^ v4749)
   t67 = (v4827 ^ v4820)
   t68 = (v4829 | v4802)
   t69 = (v4845 ^ v4843)
   t70 = (v4858 * v4843)
   t71 = (v4869 >> 0x3c)
   t72 = (v4878 >> 0x20)
   t73 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t74 = (v4887 ^ v4865)
   t75 = (v4894 * v4843)
   t76 = (v4901 ^ v4749)
   t77 = (v4912 ^ v4905)
   t78 = (v4930 - v4643)
   t79 = (v4914 | v4836)
   t80 = concat(0x0, ((v4962 == 1) ? 0x1 : 0x0))
   t81 = (v3439 ^ v4988)
   t82 = (v4990 * v4988)
   t83 = (v5001 >> 0x3c)
   t84 = (v5010 >> 0x20)
   t85 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
   t86 = (v5019 ^ v4997)
   t87 = (v5026 * v4988)
   t88 = (v5033 ^ v4749)
   t89 = (v5055 - v4643)
   t90 = (v5073 + v5065)
   t91 = (v5087 ^ v5083)
   t92 = (v5089 * v5083)
   t93 = (v5100 >> 0x3c)
   t94 = (v5109 >> 0x20)
   t95 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
   t96 = (v5118 ^ v5096)
   t97 = (v5134 ^ v5132)
   t98 = (v5136 * v5132)
   t99 = (v5147 >> 0x3c)
  t100 = (v5156 >> 0x20)
  t101 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
  t102 = (v5125 * v5083)
  t103 = (v5165 ^ v5143)
  t104 = (v5176 * v5132)
  t105 = (v5183 ^ v5172)
  t106 = (v5196 ^ v5194)
  t107 = (v5198 * v5194)
  t108 = (v5209 >> 0x3c)
  t109 = (v5218 >> 0x20)
  t110 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
  t111 = (v5234 ^ v5187)
  t112 = (v5227 ^ v5205)
  t113 = (v5243 * v5194)
  t114 = (v5250 ^ v5172)
  t115 = (v5261 ^ v5254)
  t116 = (v5295 - v5287)
  t117 = (v5263 | v5236)
  t118 = concat(extract<63:8>(v5322), ((v5327 == 1) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v5322), 0x0)
  t120 = (v5340 ^ v5338)
  t121 = (v5342 * v5338)
  t122 = (v5353 >> 0x3c)
  t123 = (v5362 >> 0x20)
  t124 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
  t125 = (v5371 ^ v5349)
  t126 = (v5378 * v5338)
  t127 = (v5385 ^ v5172)
  t128 = concat(0x0, ((v5404 == 1) ? 0x1 : 0x0))
  t129 = (v5085 ^ v5457)
  t130 = (v5459 * v5457)
  t131 = (v5470 >> 0x3c)
  t132 = (v5479 >> 0x20)
  t133 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t134 = (v5488 ^ v5466)
  t135 = (v5495 * v5457)
  t136 = (v5502 ^ v5172)
  t137 = (v5524 - v4643)
  t138 = (v5558 + v5550)
  t139 = (v5287 + v3426)
  t140 = (v5576 + v5599)
  t141 = (v5639 * v5641)
  t142 = (v5641 - v5632)
  t143 = (v5647 + v5655)
  t144 = (v5657 * v5659)
  t145 = (v5655 - v5661)
  t146 = (v5665 + v5647)
  t147 = (v5673 - v5632)
  t148 = (v5661 + v5632)
  t149 = (v5643 + v5683)
  t150 = (v5761 + v5753)
  t151 = (v5843 ^ v5881)
  t152 = (v5890 - v5883)
  t153 = (v5900 * v5892)
  t154 = (v5862 ^ v5881)
  t155 = (v5924 - v5883)
  t156 = (v5883 + v5902)
  t157 = (v5926 - v5902)
  t158 = (v5892 - v5902)
  t159 = (v6016 - v6014)
  t160 = (v6059 * v6061)
  t161 = (v6075 * v6067)
  t162 = -(v6077)
  t163 = (v6014 + v6083)
  t164 = (v6063 + v6083)
  t165 = (v6067 - v6077)
  t166 = (v6520 * v6512)
  t167 = (v6605 & 0xffffffffffffff00)
  t168 = -(v6522)
  t169 = (v6614 + v6622)
  t170 = (v6512 - v6657)
  t171 = (v6622 + v5410)
  t172 = (v6870 - v6872)
  t173 = (v6882 + v6872)
  t174 = zext<?>(v6927)
  t175 = (v6989 + v5037)
  t176 = (v7027 + v7019)
  t177 = (v7183 + v5506)
  t178 = (v7236 * v7238)
  t179 = (v7244 * v7238)
  t180 = (v7250 + v7246)
  t181 = (v7272 + v7264)
  t182 = (v7274 + 0x464c8)
  t183 = (v7302 + v7294)
  t184 = (v7240 + v7197)
  t185 = (v7348 + v7340)
  t186 = (v7350 + v5609)
  t187 = (v8448 ^ v8446)
  t188 = (v8450 * v8446)
  t189 = (v8461 >> 0x3c)
  t190 = (v8470 >> 0x20)
  t191 = (v8472 >> (zext<64>(extract<7:0>(v8463)) & 0x3f))
  t192 = (v8479 ^ v8457)
  t193 = (v8506 * v8446)
  t194 = (v8519 ^ v8517)
  t195 = (v8521 * v8517)
  t196 = (v8532 >> 0x3c)
  t197 = (v8541 >> 0x20)
  t198 = (v8543 >> (zext<64>(extract<7:0>(v8534)) & 0x3f))
  t199 = (v8550 ^ v8528)
  t200 = (v8557 * v8517)
  t201 = (v8513 ^ v8564)
  t202 = (v8575 ^ v8568)
  t203 = (v8586 ^ v8584)
  t204 = (v8588 * v8584)
  t205 = (v8599 >> 0x3c)
  t206 = (v8608 >> 0x20)
  t207 = (v8610 >> (zext<64>(extract<7:0>(v8601)) & 0x3f))
  t208 = (v8617 ^ v8595)
  t209 = (v8624 * v8584)
  t210 = (v8631 ^ v8564)
  t211 = (v8644 ^ v8642)
  t212 = (v8646 * v8642)
  t213 = (v8657 >> 0x3c)
  t214 = (v8666 >> 0x20)
  t215 = (v8668 >> (zext<64>(extract<7:0>(v8659)) & 0x3f))
  t216 = (v8682 ^ v8635)
  t217 = (v8684 | v8577)
  t218 = (v8675 ^ v8653)
  t219 = (v8698 * v8642)
  t220 = (v8705 ^ v8564)
  t221 = (v8716 ^ v8709)
  t222 = (v8718 | v8691)
  t223 = concat(0x0, ((v8772 == 1) ? 0x1 : 0x0))
  t224 = (v8294 ^ v8798)
  t225 = (v8800 * v8798)
  t226 = (v8811 >> 0x3c)
  t227 = (v8820 >> 0x20)
  t228 = (v8822 >> (zext<64>(extract<7:0>(v8813)) & 0x3f))
  t229 = (v8829 ^ v8807)
  t230 = (v8836 * v8798)
  t231 = (v8843 ^ v8564)
  t232 = (v8883 + v8875)
  t233 = (v9925 + v9917)
  t234 = (v9960 ^ v10018)
  t235 = (v10104 ^ v10018)
  t236 = (v10121 - v10114)
  t237 = (v10112 - v10168)
  t238 = concat(extract<63:8>(v10114), 0x1)
  t239 = concat(extract<63:8>(v10151), 0x1)
  t240 = (v10267 + v10168)
  t241 = (v10292 - v10299)
  t242 = (v10301 - v10309)
  t243 = (v10319 + v10311)
  t244 = (v10309 + v10299)
  t245 = (v10375 + v10367)
  t246 = (v10408 + v8847)
  t247 = (v10299 + v10422)
  t248 = (v10432 + v10424)
  t249 = (v10604 + v9939)
  t250 = (v10838 * v10836)
  t251 = (v10844 >> 0x20)
  t252 = (v10853 >> 0x3c)
  t253 = (v10846 >> (zext<64>(extract<7:0>(v10855)) & 0x3f))
  t254 = (v10862 ^ v10840)
  t255 = (v10873 * v10836)
  t256 = (v10880 ^ v10830)
  t257 = (v10917 * v10884)
  t258 = -(v10919)
  t259 = (v10935 * v10884)
  t260 = -(v10937)
  t261 = (v10834 * v10884)
  t262 = -(v10970)
  t263 = (v10982 * v10884)
  t264 = (v10988 ^ v10830)
  t265 = (v10990 ^ v10984)
  t266 = (v10869 * v10884)
  t267 = (v11008 - v11004)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2247)
  t325 = extract<55:48>(v2247)
  t326 = extract<47:40>(v2247)
  t327 = extract<39:32>(v2247)
  t328 = extract<31:24>(v2247)
  t329 = extract<23:16>(v2247)
  t330 = extract<15:8>(v2247)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v3441)
  t353 = extract<55:48>(v3441)
  t354 = extract<47:40>(v3441)
  t355 = extract<39:32>(v3441)
  t356 = extract<31:24>(v3441)
  t357 = extract<23:16>(v3441)
  t358 = extract<15:8>(v3441)
  t359 = extract<63:56>(v3454)
  t360 = extract<55:48>(v3454)
  t361 = extract<47:40>(v3454)
  t362 = extract<39:32>(v3454)
  t363 = extract<31:24>(v3454)
  t364 = extract<23:16>(v3454)
  t365 = extract<15:8>(v3454)
  t366 = extract<63:56>(v3467)
  t367 = extract<55:48>(v3467)
  t368 = extract<47:40>(v3467)
  t369 = extract<39:32>(v3467)
  t370 = extract<31:24>(v3467)
  t371 = extract<23:16>(v3467)
  t372 = extract<15:8>(v3467)
  t373 = extract<63:56>(v3480)
  t374 = extract<55:48>(v3480)
  t375 = extract<47:40>(v3480)
  t376 = extract<39:32>(v3480)
  t377 = extract<31:24>(v3480)
  t378 = extract<23:16>(v3480)
  t379 = extract<15:8>(v3480)
  t380 = extract<63:56>(v3493)
  t381 = extract<55:48>(v3493)
  t382 = extract<47:40>(v3493)
  t383 = extract<39:32>(v3493)
  t384 = extract<31:24>(v3493)
  t385 = extract<23:16>(v3493)
  t386 = extract<15:8>(v3493)
  t387 = extract<63:56>(v3506)
  t388 = extract<55:48>(v3506)
  t389 = extract<47:40>(v3506)
  t390 = extract<39:32>(v3506)
  t391 = extract<31:24>(v3506)
  t392 = extract<23:16>(v3506)
  t393 = extract<15:8>(v3506)
  t394 = (v4142 - v4149)
  t395 = (extract<31:0>(v4161) & extract<31:0>(v4089))
  t396 = (v4163 | 0x1)
  t397 = extract<63:56>(v4172)
  t398 = extract<55:48>(v4172)
  t399 = extract<47:40>(v4172)
  t400 = extract<39:32>(v4172)
  t401 = extract<31:24>(v4171)
  t402 = extract<23:16>(v4171)
  t403 = extract<15:8>(v4171)
  t404 = extract<63:56>(v3439)
  t405 = extract<55:48>(v3439)
  t406 = extract<47:40>(v3439)
  t407 = extract<39:32>(v3439)
  t408 = extract<31:24>(v3439)
  t409 = extract<23:16>(v3439)
  t410 = extract<15:8>(v3439)
  t411 = extract<63:56>(v5037)
  t412 = extract<55:48>(v5037)
  t413 = extract<47:40>(v5037)
  t414 = extract<39:32>(v5037)
  t415 = extract<31:24>(v5037)
  t416 = extract<23:16>(v5037)
  t417 = extract<15:8>(v5037)
  t418 = (v5389 - v5396)
  t419 = extract<63:56>(v5506)
  t420 = extract<55:48>(v5506)
  t421 = extract<47:40>(v5506)
  t422 = extract<39:32>(v5506)
  t423 = extract<31:24>(v5506)
  t424 = extract<23:16>(v5506)
  t425 = extract<15:8>(v5506)
  t426 = extract<63:56>(v5609)
  t427 = extract<55:48>(v5609)
  t428 = extract<47:40>(v5609)
  t429 = extract<39:32>(v5609)
  t430 = extract<31:24>(v5609)
  t431 = extract<23:16>(v5609)
  t432 = extract<15:8>(v5609)
  t433 = extract<63:56>(v5906)
  t434 = extract<55:48>(v5906)
  t435 = extract<47:40>(v5906)
  t436 = extract<39:32>(v5906)
  t437 = extract<31:24>(v5906)
  t438 = extract<23:16>(v5906)
  t439 = extract<15:8>(v5906)
  t440 = extract<63:56>(v5995)
  t441 = extract<55:48>(v5995)
  t442 = extract<47:40>(v5995)
  t443 = extract<39:32>(v5995)
  t444 = extract<31:24>(v5995)
  t445 = extract<23:16>(v5995)
  t446 = extract<15:8>(v5995)
  t447 = extract<63:56>(v6030)
  t448 = extract<55:48>(v6030)
  t449 = extract<47:40>(v6030)
  t450 = extract<39:32>(v6030)
  t451 = extract<31:24>(v6030)
  t452 = extract<23:16>(v6030)
  t453 = extract<15:8>(v6030)
  t454 = extract<63:56>(v6542)
  t455 = extract<55:48>(v6542)
  t456 = extract<47:40>(v6542)
  t457 = extract<39:32>(v6542)
  t458 = extract<31:24>(v6542)
  t459 = extract<23:16>(v6542)
  t460 = extract<15:8>(v6542)
  t461 = extract<63:56>(v6555)
  t462 = extract<55:48>(v6555)
  t463 = extract<47:40>(v6555)
  t464 = extract<39:32>(v6555)
  t465 = extract<31:24>(v6555)
  t466 = extract<23:16>(v6555)
  t467 = extract<15:8>(v6555)
  t468 = extract<63:56>(v5824)
  t469 = extract<55:48>(v5824)
  t470 = extract<47:40>(v5824)
  t471 = extract<39:32>(v5824)
  t472 = extract<31:24>(v5824)
  t473 = extract<23:16>(v5824)
  t474 = extract<15:8>(v5824)
  t475 = extract<63:56>(v6579)
  t476 = extract<55:48>(v6579)
  t477 = extract<47:40>(v6579)
  t478 = extract<39:32>(v6579)
  t479 = extract<31:24>(v6579)
  t480 = extract<23:16>(v6579)
  t481 = extract<15:8>(v6579)
  t482 = extract<63:56>(v6272)
  t483 = extract<55:48>(v6272)
  t484 = extract<47:40>(v6272)
  t485 = extract<39:32>(v6272)
  t486 = extract<31:24>(v6272)
  t487 = extract<23:16>(v6272)
  t488 = extract<15:8>(v6272)
  t489 = extract<63:56>(v6644)
  t490 = extract<55:48>(v6644)
  t491 = extract<47:40>(v6644)
  t492 = extract<39:32>(v6644)
  t493 = extract<31:24>(v6644)
  t494 = extract<23:16>(v6644)
  t495 = extract<15:8>(v6644)
  t496 = extract<63:56>(v6849)
  t497 = extract<55:48>(v6849)
  t498 = extract<47:40>(v6849)
  t499 = extract<39:32>(v6849)
  t500 = extract<31:24>(v6849)
  t501 = extract<23:16>(v6849)
  t502 = extract<15:8>(v6849)
  t503 = extract<63:56>(v6886)
  t504 = extract<55:48>(v6886)
  t505 = extract<47:40>(v6886)
  t506 = extract<39:32>(v6886)
  t507 = extract<31:24>(v6886)
  t508 = extract<23:16>(v6886)
  t509 = extract<15:8>(v6886)
  t510 = extract<31:0>(v3493)
  t511 = extract<63:56>(v7374)
  t512 = extract<55:48>(v7374)
  t513 = extract<47:40>(v7374)
  t514 = extract<39:32>(v7374)
  t515 = extract<31:24>(v7374)
  t516 = extract<23:16>(v7374)
  t517 = extract<15:8>(v7374)
  t518 = extract<63:56>(v8268)
  t519 = extract<55:48>(v8268)
  t520 = extract<47:40>(v8268)
  t521 = extract<39:32>(v8268)
  t522 = extract<31:24>(v8268)
  t523 = extract<23:16>(v8268)
  t524 = extract<15:8>(v8268)
  t525 = extract<63:56>(v8281)
  t526 = extract<55:48>(v8281)
  t527 = extract<47:40>(v8281)
  t528 = extract<39:32>(v8281)
  t529 = extract<31:24>(v8281)
  t530 = extract<23:16>(v8281)
  t531 = extract<15:8>(v8281)
  t532 = extract<63:56>(v8296)
  t533 = extract<55:48>(v8296)
  t534 = extract<47:40>(v8296)
  t535 = extract<39:32>(v8296)
  t536 = extract<31:24>(v8296)
  t537 = extract<23:16>(v8296)
  t538 = extract<15:8>(v8296)
  t539 = extract<63:56>(v8309)
  t540 = extract<55:48>(v8309)
  t541 = extract<47:40>(v8309)
  t542 = extract<39:32>(v8309)
  t543 = extract<31:24>(v8309)
  t544 = extract<23:16>(v8309)
  t545 = extract<15:8>(v8309)
  t546 = extract<63:56>(v8322)
  t547 = extract<55:48>(v8322)
  t548 = extract<47:40>(v8322)
  t549 = extract<39:32>(v8322)
  t550 = extract<31:24>(v8322)
  t551 = extract<23:16>(v8322)
  t552 = extract<15:8>(v8322)
  t553 = extract<63:56>(v8847)
  t554 = extract<55:48>(v8847)
  t555 = extract<47:40>(v8847)
  t556 = extract<39:32>(v8847)
  t557 = extract<31:24>(v8847)
  t558 = extract<23:16>(v8847)
  t559 = extract<15:8>(v8847)
  t560 = extract<63:56>(v9939)
  t561 = extract<55:48>(v9939)
  t562 = extract<47:40>(v9939)
  t563 = extract<39:32>(v9939)
  t564 = extract<31:24>(v9939)
  t565 = extract<23:16>(v9939)
  t566 = extract<15:8>(v9939)
  t567 = extract<63:56>(v9801)
  t568 = extract<55:48>(v9801)
  t569 = extract<47:40>(v9801)
  t570 = extract<39:32>(v9801)
  t571 = extract<31:24>(v9801)
  t572 = extract<23:16>(v9801)
  t573 = extract<15:8>(v9801)
  t574 = extract<63:56>(v10151)
  t575 = extract<55:48>(v10151)
  t576 = extract<47:40>(v10151)
  t577 = extract<39:32>(v10151)
  t578 = extract<31:24>(v10151)
  t579 = extract<23:16>(v10151)
  t580 = extract<15:8>(v10151)
  t581 = extract<63:56>(v10271)
  t582 = extract<55:48>(v10271)
  t583 = extract<47:40>(v10271)
  t584 = extract<39:32>(v10271)
  t585 = extract<31:24>(v10271)
  t586 = extract<23:16>(v10271)
  t587 = extract<15:8>(v10271)
  t588 = extract<63:56>(v10389)
  t589 = extract<55:48>(v10389)
  t590 = extract<47:40>(v10389)
  t591 = extract<39:32>(v10389)
  t592 = extract<31:24>(v10389)
  t593 = extract<23:16>(v10389)
  t594 = extract<15:8>(v10389)
  t595 = extract<63:56>(v10442)
  t596 = extract<55:48>(v10442)
  t597 = extract<47:40>(v10442)
  t598 = extract<39:32>(v10442)
  t599 = extract<31:24>(v10442)
  t600 = extract<23:16>(v10442)
  t601 = extract<15:8>(v10442)
  t602 = extract<63:56>(v10670)
  t603 = extract<55:48>(v10670)
  t604 = extract<47:40>(v10670)
  t605 = extract<39:32>(v10670)
  t606 = extract<31:24>(v10670)
  t607 = extract<23:16>(v10670)
  t608 = extract<15:8>(v10670)
  t609 = extract<63:56>(v10674)
  t610 = extract<55:48>(v10674)
  t611 = extract<47:40>(v10674)
  t612 = extract<39:32>(v10674)
  t613 = extract<31:24>(v10674)
  t614 = extract<23:16>(v10674)
  t615 = extract<15:8>(v10674)
  t616 = extract<63:56>(v10694)
  t617 = extract<55:48>(v10694)
  t618 = extract<47:40>(v10694)
  t619 = extract<39:32>(v10694)
  t620 = extract<31:24>(v10694)
  t621 = extract<23:16>(v10694)
  t622 = extract<15:8>(v10694)
  t623 = extract<63:56>(v10690)
  t624 = extract<55:48>(v10690)
  t625 = extract<47:40>(v10690)
  t626 = extract<39:32>(v10690)
  t627 = extract<31:24>(v10690)
  t628 = extract<23:16>(v10690)
  t629 = extract<15:8>(v10690)
  t630 = extract<63:56>(v10648)
  t631 = extract<55:48>(v10648)
  t632 = extract<47:40>(v10648)
  t633 = extract<39:32>(v10648)
  t634 = extract<31:24>(v10648)
  t635 = extract<23:16>(v10648)
  t636 = extract<15:8>(v10648)
  t637 = extract<63:56>(v10704)
  t638 = extract<55:48>(v10704)
  t639 = extract<47:40>(v10704)
  t640 = extract<39:32>(v10704)
  t641 = extract<31:24>(v10704)
  t642 = extract<23:16>(v10704)
  t643 = extract<15:8>(v10704)
  t644 = extract<63:56>(v10682)
  t645 = extract<55:48>(v10682)
  t646 = extract<47:40>(v10682)
  t647 = extract<39:32>(v10682)
  t648 = extract<31:24>(v10682)
  t649 = extract<23:16>(v10682)
  t650 = extract<15:8>(v10682)
  t651 = extract<63:56>(v10953)
  t652 = extract<55:48>(v10953)
  t653 = extract<47:40>(v10953)
  t654 = extract<39:32>(v10953)
  t655 = extract<31:24>(v10953)
  t656 = extract<23:16>(v10953)
  t657 = extract<15:8>(v10953)
  t658 = extract<63:56>(v11004)
  t659 = extract<55:48>(v11004)
  t660 = extract<47:40>(v11004)
  t661 = extract<39:32>(v11004)
  t662 = extract<31:24>(v11004)
  t663 = extract<23:16>(v11004)
  t664 = extract<15:8>(v11004)
  t665 = extract<7:0>(v11021)
  t666 = (0x2 * extract<7:0>(v11021))
  t667 = (0x3 * extract<7:0>(v11021))
  t668 = (0x4 * extract<7:0>(v11021))
  t669 = (0x5 * extract<7:0>(v11021))
  t670 = (0x6 * extract<7:0>(v11021))
  t671 = (0x7 * extract<7:0>(v11021))
  t672 = (0x8 * extract<7:0>(v11021))
  t673 = (0x9 * extract<7:0>(v11021))
  t674 = (0xa * extract<7:0>(v11021))
  t675 = (0xb * extract<7:0>(v11021))
  t676 = (0xc * extract<7:0>(v11021))
  t677 = (0xd * extract<7:0>(v11021))
  t678 = (0xe * extract<7:0>(v11021))
  t679 = (0xf * extract<7:0>(v11021))
  t680 = (0x10 * extract<7:0>(v11021))
  t681 = (0x11 * extract<7:0>(v11021))
  t682 = (0x12 * extract<7:0>(v11021))
  t683 = (0x13 * extract<7:0>(v11021))
  t684 = (0x14 * extract<7:0>(v11021))
  t685 = (0x15 * extract<7:0>(v11021))
  t686 = (0x16 * extract<7:0>(v11021))
  t687 = (0x17 * extract<7:0>(v11021))
  t688 = (0x18 * extract<7:0>(v11021))
  t689 = (0x19 * extract<7:0>(v11021))
  t690 = (0x1a * extract<7:0>(v11021))
  t691 = (0x1b * extract<7:0>(v11021))
  t692 = (0x1c * extract<7:0>(v11021))
  t693 = (0x1d * extract<7:0>(v11021))
  t694 = (0x1e * extract<7:0>(v11021))
  t695 = (0x1f * extract<7:0>(v11021))
  t696 = (0x20 * extract<7:0>(v11021))
  t697 = (0x21 * extract<7:0>(v11021))
  t698 = (0x22 * extract<7:0>(v11021))
  t699 = (0x23 * extract<7:0>(v11021))
  t700 = (0x24 * extract<7:0>(v11021))
  t701 = (0x25 * extract<7:0>(v11021))
  t702 = (0x26 * extract<7:0>(v11021))
  t703 = (0x27 * extract<7:0>(v11021))
  t704 = (0x28 * extract<7:0>(v11021))
  t705 = (0x29 * extract<7:0>(v11021))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18003113f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810b15eb: mov rbp, rsp
    rbp = v2770;

    // 0x1810b15f5: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1810b1601: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1810b1609: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1810b1631: mov r8, rdi
    r8 = v2835;

    // 0x1810b165c: mov rdi, rsi
    rdi = v2807;

    // 0x1810b166e: or rcx, r8
    rcx = v2894;

    // 0x1810b167b: mov rsi, rdx
    rsi = v2922;

    // 0x1810b168e: imul r10, rcx
    r10 = v2936;

    // 0x1810b16a9: mov rcx, r11
    rcx = v2805;

    // 0x1810b16ac: mov r8, r11
    r8 = v2805;

    // 0x1810b16dc: mov r11, r12
    r11 = v2673;

    // 0x1810b1701: mov rdx, rdi
    rdx = v2890;

    // 0x1810b1714: mov r12, rsi
    r12 = v3078;

    // 0x1810b172b: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2411;

    // 0x1810b1746: mov r14, rdi
    r14 = v3129;

    // 0x1810b1749: xor r14, r11
    r14 = v3131;

    // 0x1810b1750: mov rcx, r14
    rcx = v3142;

    // 0x1810b1757: mov rsi, r14
    rsi = v3142;

    // 0x1810b176e: mov r13, rcx
    r13 = v3173;

    // 0x1810b1782: mov r14, rdi
    r14 = v3129;

    // 0x1810b1785: xor r14, rax
    r14 = v3194;

    // 0x1810b178c: mov rcx, r14
    rcx = v3205;

    // 0x1810b1793: mov r11, r14
    r11 = v3205;

    // 0x1810b17be: mov rsi, rdi
    rsi = v3129;

    // 0x1810b17c1: xor rsi, rax
    rsi = v3261;

    // 0x1810b17c8: mov rcx, rsi
    rcx = v3272;

    // 0x1810b17cf: mov r15, rsi
    r15 = v3272;

    // 0x1810b1832: or rcx, r14
    rcx = v3254;

    // 0x1810b1835: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x1810b1839: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1810b1840: mov r14, qword ptr [rdx + 8]
    r14 = v2059;

    // 0x1810b1844: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x1810b184c: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x1810b1854: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x1810b1862: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v2054;

    // 0x1810b186d: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x1810b1878: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x1810b18a7: mov rdx, rdi
    rdx = v3129;

    // 0x1810b18aa: xor rdx, r10
    rdx = v3536;

    // 0x1810b18b1: mov rcx, rdx
    rcx = v3547;

    // 0x1810b18b8: mov r9, rdx
    r9 = v3547;

    // 0x1810b18c9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3038;

    // 0x1810b18fc: mov r9, qword ptr [rbp - 0x50]
    r9 = v2890;

    // 0x1810b1903: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x1810b1910: imul r12, r10
    r12 = v3402;

    // 0x1810b1937: mov r15, qword ptr [rbp - 0x30]
    r15 = v2867;

    // 0x1810b1945: sub r13, rcx
    r13 = v3725;

    // 0x1810b1948: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2835;

    // 0x1810b1950: sub rdx, rcx
    rdx = v3703;

    // 0x1810b1953: sub rdx, r13
    rdx = v3747;

    // 0x1810b1966: add r12, rcx
    r12 = v3773;

    // 0x1810b1969: add r12, r13
    r12 = v3781;

    // 0x1810b1971: add r12, rax
    r12 = v3789;

    // 0x1810b197e: xor rdi, r8
    rdi = v3809;

    // 0x1810b1985: mov rcx, rdi
    rcx = v3818;

    // 0x1810b198c: mov rax, rdi
    rax = v3818;

    // 0x1810b1999: mov r9, rax
    r9 = v3847;

    // 0x1810b19a6: mov rdi, r14
    rdi = v3439;

    // 0x1810b19a9: xor rdi, rdx
    rdi = t1;

    // 0x1810b19ac: imul rdi, rdx
    rdi = t2;

    // 0x1810b19b0: mov rcx, rdi
    rcx = v3867;

    // 0x1810b19b3: shr rcx, 0x3c
    rcx = t3;

    // 0x1810b19b7: mov rax, rdi
    rax = v3867;

    // 0x1810b19ba: shr rax, 0x20
    rax = t4;

    // 0x1810b19be: shr rax, cl
    rax = t5;

    // 0x1810b19c8: mov r11, r9
    r11 = v3900;

    // 0x1810b19d2: xor rax, rdi
    rax = t6;

    // 0x1810b19d5: imul rax, rdx
    rax = t7;

    // 0x1810b19e3: mov rdi, r14
    rdi = v3439;

    // 0x1810b19e6: xor rdi, rdx
    rdi = t8;

    // 0x1810b19e9: imul rdi, rdx
    rdi = t9;

    // 0x1810b19ed: mov rcx, rdi
    rcx = v3942;

    // 0x1810b19f0: shr rcx, 0x3c
    rcx = t10;

    // 0x1810b19f4: mov r8, rdi
    r8 = v3942;

    // 0x1810b19f7: shr r8, 0x20
    r8 = t11;

    // 0x1810b19fb: shr r8, cl
    r8 = t12;

    // 0x1810b19fe: xor r8, rdi
    r8 = t13;

    // 0x1810b1a01: imul r8, rdx
    r8 = t14;

    // 0x1810b1a05: xor r8, rax
    r8 = t15;

    // 0x1810b1a12: mov rdi, r14
    rdi = v3439;

    // 0x1810b1a15: xor rdi, rdx
    rdi = t16;

    // 0x1810b1a18: imul rdi, rdx
    rdi = t17;

    // 0x1810b1a1c: mov rcx, rdi
    rcx = v4000;

    // 0x1810b1a1f: shr rcx, 0x3c
    rcx = t18;

    // 0x1810b1a23: mov r9, rdi
    r9 = v4000;

    // 0x1810b1a26: shr r9, 0x20
    r9 = t19;

    // 0x1810b1a2a: shr r9, cl
    r9 = t20;

    // 0x1810b1a37: xor rcx, r8
    rcx = t21;

    // 0x1810b1a3a: xor r9, rdi
    r9 = t22;

    // 0x1810b1a3d: imul r9, rdx
    r9 = t23;

    // 0x1810b1a41: xor r9, rax
    r9 = t24;

    // 0x1810b1a4e: xor rdx, r9
    rdx = t25;

    // 0x1810b1a60: or rdx, rcx
    rdx = t26;

    // 0x1810b1a63: sete bl
    rbx = t27;

    // 0x1810b1a70: mov rdi, r14
    rdi = v3439;

    // 0x1810b1a73: xor rdi, rdx
    rdi = t28;

    // 0x1810b1a76: imul rdi, rdx
    rdi = t29;

    // 0x1810b1a7a: mov rcx, rdi
    rcx = v4102;

    // 0x1810b1a7d: shr rcx, 0x3c
    rcx = t30;

    // 0x1810b1a81: mov r9, rdi
    r9 = v4102;

    // 0x1810b1a84: shr r9, 0x20
    r9 = t31;

    // 0x1810b1a88: shr r9, cl
    r9 = t32;

    // 0x1810b1a8b: xor r9, rdi
    r9 = t33;

    // 0x1810b1a8e: imul r9, rdx
    r9 = t34;

    // 0x1810b1a92: xor r9, rax
    r9 = t35;

    // 0x1810b1aa7: sete al
    rax = t36;

    // 0x1810b1aaa: and eax, ebx
    rax = t37;

    // 0x1810b1aac: or eax, r10d
    rax = t38;

    // 0x1810b1aaf: mov rbx, rax
    rbx = v4172;

    // 0x1810b1ad6: mov rdx, r9
    rdx = v4196;

    // 0x1810b1ad9: xor rdx, r11
    rdx = v4200;

    // 0x1810b1ae0: mov rcx, rdx
    rcx = v4211;

    // 0x1810b1ae7: mov rax, rdx
    rax = v4211;

    // 0x1810b1afe: mov rdi, r9
    rdi = v4196;

    // 0x1810b1b01: xor rdi, rdx
    rdi = v4247;

    // 0x1810b1b08: mov rcx, rdi
    rcx = v4258;

    // 0x1810b1b0f: mov r10, rdi
    r10 = v4258;

    // 0x1810b1b31: mov rdi, r9
    rdi = v4196;

    // 0x1810b1b34: xor rdi, rdx
    rdi = v4309;

    // 0x1810b1b3b: mov rcx, rdi
    rcx = v4320;

    // 0x1810b1b42: mov r11, rdi
    r11 = v4320;

    // 0x1810b1b70: imul r8, rbx
    r8 = t39;

    // 0x1810b1b74: mov r13, r15
    r13 = v3711;

    // 0x1810b1b7a: mov r15, qword ptr [rbp - 0x50]
    r15 = v2890;

    // 0x1810b1b8b: sub rax, r8
    rax = t40;

    // 0x1810b1ba9: mov rdi, r9
    rdi = v4196;

    // 0x1810b1bac: xor rdi, rdx
    rdi = v4438;

    // 0x1810b1bb3: mov rcx, rdi
    rcx = v4449;

    // 0x1810b1bba: mov r11, rdi
    r11 = v4449;

    // 0x1810b1be3: mov r11, rdx
    r11 = v4520;

    // 0x1810b1bf0: xor r9, rdx
    r9 = v4524;

    // 0x1810b1bf7: mov rcx, r9
    rcx = v4533;

    // 0x1810b1bfe: mov rdi, r9
    rdi = v4533;

    // 0x1810b1c26: add rax, r8
    rax = v4385;

    // 0x1810b1c29: mov rcx, rdi
    rcx = v4593;

    // 0x1810b1c2c: sub rcx, rax
    rcx = t41;

    // 0x1810b1c39: add rdi, rcx
    rdi = t42;

    // 0x1810b1c40: add rdi, rax
    rdi = v4611;

    // 0x1810b1c4d: mov rdx, r14
    rdx = v3439;

    // 0x1810b1c50: xor rdx, r9
    rdx = t43;

    // 0x1810b1c53: imul rdx, r9
    rdx = t44;

    // 0x1810b1c57: mov rcx, rdx
    rcx = v4662;

    // 0x1810b1c5a: shr rcx, 0x3c
    rcx = t45;

    // 0x1810b1c5e: mov rax, rdx
    rax = v4662;

    // 0x1810b1c61: shr rax, 0x20
    rax = t46;

    // 0x1810b1c65: shr rax, cl
    rax = t47;

    // 0x1810b1c68: xor rax, rdx
    rax = t48;

    // 0x1810b1c75: mov r10, r14
    r10 = v3439;

    // 0x1810b1c78: xor r10, rdx
    r10 = t49;

    // 0x1810b1c7b: imul r10, rdx
    r10 = t50;

    // 0x1810b1c7f: mov rcx, r10
    rcx = v4709;

    // 0x1810b1c82: shr rcx, 0x3c
    rcx = t51;

    // 0x1810b1c86: mov r8, r10
    r8 = v4709;

    // 0x1810b1c89: shr r8, 0x20
    r8 = t52;

    // 0x1810b1c8d: shr r8, cl
    r8 = t53;

    // 0x1810b1c90: imul rax, r9
    rax = t54;

    // 0x1810b1c94: xor r8, r10
    r8 = t55;

    // 0x1810b1c97: imul r8, rdx
    r8 = t56;

    // 0x1810b1c9b: xor rax, r8
    rax = t57;

    // 0x1810b1ca8: mov r9, r14
    r9 = v3439;

    // 0x1810b1cab: xor r9, rdx
    r9 = t58;

    // 0x1810b1cae: imul r9, rdx
    r9 = t59;

    // 0x1810b1cb2: mov rcx, r9
    rcx = v4771;

    // 0x1810b1cb5: shr rcx, 0x3c
    rcx = t60;

    // 0x1810b1cb9: mov r10, r9
    r10 = v4771;

    // 0x1810b1cbc: shr r10, 0x20
    r10 = t61;

    // 0x1810b1cc0: shr r10, cl
    r10 = t62;

    // 0x1810b1ccd: xor rcx, rax
    rcx = t63;

    // 0x1810b1cd0: xor r10, r9
    r10 = t64;

    // 0x1810b1cd3: imul r10, rdx
    r10 = t65;

    // 0x1810b1cd7: xor r10, r8
    r10 = t66;

    // 0x1810b1ce4: xor rax, r10
    rax = t67;

    // 0x1810b1ce7: or rax, rcx
    rax = t68;

    // 0x1810b1cf4: mov r9, r14
    r9 = v3439;

    // 0x1810b1cfe: xor r9, rdx
    r9 = t69;

    // 0x1810b1d01: imul r9, rdx
    r9 = t70;

    // 0x1810b1d05: mov rcx, r9
    rcx = v4865;

    // 0x1810b1d08: shr rcx, 0x3c
    rcx = t71;

    // 0x1810b1d0c: mov r10, r9
    r10 = v4865;

    // 0x1810b1d0f: shr r10, 0x20
    r10 = t72;

    // 0x1810b1d13: shr r10, cl
    r10 = t73;

    // 0x1810b1d16: xor r10, r9
    r10 = t74;

    // 0x1810b1d19: imul r10, rdx
    r10 = t75;

    // 0x1810b1d1d: xor r10, r8
    r10 = t76;

    // 0x1810b1d2a: xor rcx, r10
    rcx = t77;

    // 0x1810b1d3c: sub r13, rdi
    r13 = t78;

    // 0x1810b1d4a: or rcx, rax
    rcx = t79;

    // 0x1810b1d52: sete al
    rax = t80;

    // 0x1810b1d57: mov rsi, rax
    rsi = v4968;

    // 0x1810b1d68: xor r14, rax
    r14 = t81;

    // 0x1810b1d6b: imul r14, rax
    r14 = t82;

    // 0x1810b1d6f: mov rcx, r14
    rcx = v4997;

    // 0x1810b1d72: shr rcx, 0x3c
    rcx = t83;

    // 0x1810b1d76: mov r9, r14
    r9 = v4997;

    // 0x1810b1d79: shr r9, 0x20
    r9 = t84;

    // 0x1810b1d7d: shr r9, cl
    r9 = t85;

    // 0x1810b1d80: xor r9, r14
    r9 = t86;

    // 0x1810b1d83: imul r9, rax
    r9 = t87;

    // 0x1810b1d87: xor r9, r8
    r9 = t88;

    // 0x1810b1d91: mov rax, r9
    rax = v5037;

    // 0x1810b1d94: sub rax, rdi
    rax = t89;

    // 0x1810b1d97: sub rax, r13
    rax = v5057;

    // 0x1810b1da4: add rdx, rax
    rdx = t90;

    // 0x1810b1db1: mov r14, qword ptr [rbp - 0x38]
    r14 = v3480;

    // 0x1810b1db5: mov r9, r14
    r9 = v5085;

    // 0x1810b1db8: xor r9, rax
    r9 = t91;

    // 0x1810b1dbb: imul r9, rax
    r9 = t92;

    // 0x1810b1dbf: mov rcx, r9
    rcx = v5096;

    // 0x1810b1dc2: shr rcx, 0x3c
    rcx = t93;

    // 0x1810b1dc6: mov r8, r9
    r8 = v5096;

    // 0x1810b1dc9: shr r8, 0x20
    r8 = t94;

    // 0x1810b1dcd: shr r8, cl
    r8 = t95;

    // 0x1810b1dd0: xor r8, r9
    r8 = t96;

    // 0x1810b1ddd: mov r11, r14
    r11 = v5085;

    // 0x1810b1de0: xor r11, r10
    r11 = t97;

    // 0x1810b1de3: imul r11, r10
    r11 = t98;

    // 0x1810b1de7: mov rcx, r11
    rcx = v5143;

    // 0x1810b1dea: shr rcx, 0x3c
    rcx = t99;

    // 0x1810b1dee: mov r9, r11
    r9 = v5143;

    // 0x1810b1df1: shr r9, 0x20
    r9 = t100;

    // 0x1810b1df5: shr r9, cl
    r9 = t101;

    // 0x1810b1df8: imul r8, rax
    r8 = t102;

    // 0x1810b1dfc: xor r9, r11
    r9 = t103;

    // 0x1810b1dff: imul r9, r10
    r9 = t104;

    // 0x1810b1e03: xor r9, r8
    r9 = t105;

    // 0x1810b1e10: mov r10, r14
    r10 = v5085;

    // 0x1810b1e13: xor r10, rax
    r10 = t106;

    // 0x1810b1e16: imul r10, rax
    r10 = t107;

    // 0x1810b1e1a: mov rcx, r10
    rcx = v5205;

    // 0x1810b1e1d: shr rcx, 0x3c
    rcx = t108;

    // 0x1810b1e21: mov r11, r10
    r11 = v5205;

    // 0x1810b1e24: shr r11, 0x20
    r11 = t109;

    // 0x1810b1e28: shr r11, cl
    r11 = t110;

    // 0x1810b1e35: xor rcx, r9
    rcx = t111;

    // 0x1810b1e38: xor r11, r10
    r11 = t112;

    // 0x1810b1e3b: imul r11, rax
    r11 = t113;

    // 0x1810b1e3f: xor r11, r8
    r11 = t114;

    // 0x1810b1e4c: xor r9, r11
    r9 = t115;

    // 0x1810b1e56: mov r10, qword ptr [rbp - 8]
    r10 = v2973;

    // 0x1810b1e61: add rsi, rdi
    rsi = v4643;

    // 0x1810b1e6e: sub rax, rsi
    rax = t116;

    // 0x1810b1e7d: or r9, rcx
    r9 = t117;

    // 0x1810b1e80: sete r9b
    r9 = t118;

    // 0x1810b1e84: and r9b, r10b
    r9 = t119;

    // 0x1810b1e91: mov r11, r14
    r11 = v5085;

    // 0x1810b1e94: xor r11, r10
    r11 = t120;

    // 0x1810b1e97: imul r11, r10
    r11 = t121;

    // 0x1810b1e9b: mov rcx, r11
    rcx = v5349;

    // 0x1810b1e9e: shr rcx, 0x3c
    rcx = t122;

    // 0x1810b1ea2: mov rbx, r11
    rbx = v5349;

    // 0x1810b1ea5: shr rbx, 0x20
    rbx = t123;

    // 0x1810b1ea9: shr rbx, cl
    rbx = t124;

    // 0x1810b1eac: xor rbx, r11
    rbx = t125;

    // 0x1810b1eaf: imul rbx, r10
    rbx = t126;

    // 0x1810b1eb3: xor rbx, r8
    rbx = t127;

    // 0x1810b1eca: mov r10, qword ptr [rbp - 0x40]
    r10 = v3343;

    // 0x1810b1ece: mov r10, qword ptr [r10 + rcx]
    r10 = v3578;

    // 0x1810b1ed9: mov r10, qword ptr [rbp - 0x20]
    r10 = v3358;

    // 0x1810b1edd: mov rcx, qword ptr [r10 + rcx]
    rcx = v3578;

    // 0x1810b1ef9: sete r10b
    r10 = t128;

    // 0x1810b1f04: mov r11, r10
    r11 = v5448;

    // 0x1810b1f11: xor r14, r9
    r14 = t129;

    // 0x1810b1f14: imul r14, r9
    r14 = t130;

    // 0x1810b1f18: mov rcx, r14
    rcx = v5466;

    // 0x1810b1f1b: shr rcx, 0x3c
    rcx = t131;

    // 0x1810b1f1f: mov rbx, r14
    rbx = v5466;

    // 0x1810b1f22: shr rbx, 0x20
    rbx = t132;

    // 0x1810b1f26: shr rbx, cl
    rbx = t133;

    // 0x1810b1f29: xor rbx, r14
    rbx = t134;

    // 0x1810b1f2c: imul rbx, r9
    rbx = t135;

    // 0x1810b1f30: xor rbx, r8
    rbx = t136;

    // 0x1810b1f37: mov rcx, rbx
    rcx = v5506;

    // 0x1810b1f3a: sub rcx, rdi
    rcx = t137;

    // 0x1810b1f3d: sub rcx, r13
    rcx = v5526;

    // 0x1810b1f40: sub rcx, rdx
    rcx = v5534;

    // 0x1810b1f43: sub rcx, rax
    rcx = v5542;

    // 0x1810b1f50: add rdx, rcx
    rdx = t138;

    // 0x1810b1f53: add rsi, qword ptr [rbp - 0x80]
    rsi = t139;

    // 0x1810b1f57: add rsi, rax
    rsi = v5568;

    // 0x1810b1f6f: add rsi, rax
    rsi = t140;

    // 0x1810b1f72: add rsi, rdx
    rsi = v5601;

    // 0x1810b1f83: mov r9, r15
    r9 = v4393;

    // 0x1810b1f93: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3441;

    // 0x1810b1f97: imul rdx, rdi
    rdx = t141;

    // 0x1810b1f9b: sub rdi, rcx
    rdi = t142;

    // 0x1810b1fa8: lea rsi, [rdi + rax]
    rsi = t143;

    // 0x1810b1fac: mov r10, qword ptr [rbp - 0x58]
    r10 = v4172;

    // 0x1810b1fb0: imul rsi, r10
    rsi = t144;

    // 0x1810b1fb4: sub rax, rsi
    rax = t145;

    // 0x1810b1fb7: mov r8, rax
    r8 = v5665;

    // 0x1810b1fba: add rax, rdi
    rax = t146;

    // 0x1810b1fbd: sub r8, rcx
    r8 = t147;

    // 0x1810b1fc0: add rsi, rcx
    rsi = t148;

    // 0x1810b1fc3: add rdx, r8
    rdx = t149;

    // 0x1810b1fc6: lea rcx, [r8 + r12]
    rcx = v5683;

    // 0x1810b1fca: mov r15, qword ptr [rbp - 0x10]
    r15 = v4412;

    // 0x1810b1fd2: sub rdx, rcx
    rdx = v5699;

    // 0x1810b1fd5: sub rax, rcx
    rax = v5675;

    // 0x1810b1fd8: add rsi, rcx
    rsi = v5691;

    // 0x1810b1fdb: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4564;

    // 0x1810b1fe6: sub rax, rdx
    rax = v5723;

    // 0x1810b1fe9: add rsi, rdx
    rsi = v5731;

    // 0x1810b1ff6: add r13, rsi
    r13 = t150;

    // 0x1810b1ff9: mov rdx, r11
    rdx = v5455;

    // 0x1810b1ffc: or rdx, qword ptr [rbp - 0x68]
    rdx = v5305;

    // 0x1810b2000: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4968;

    // 0x1810b2004: or rcx, qword ptr [rbp - 0x30]
    rcx = v4940;

    // 0x1810b200c: or rcx, rdx
    rcx = v5773;

    // 0x1810b200f: mov rbx, rdx
    rbx = v5773;

    // 0x1810b201d: add r13, rax
    r13 = v5763;

    // 0x1810b205b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3506;

    // 0x1810b205f: xor rdx, rsi
    rdx = t151;

    // 0x1810b2062: mov r11, qword ptr [rbp - 0x18]
    r11 = v3454;

    // 0x1810b2066: sub r11, rdx
    r11 = t152;

    // 0x1810b2069: mov rax, r10
    rax = v5659;

    // 0x1810b206c: imul rax, r11
    rax = t153;

    // 0x1810b2070: xor r9, rsi
    r9 = t154;

    // 0x1810b2077: mov rsi, r9
    rsi = v5906;

    // 0x1810b207a: sub rsi, rdx
    rsi = t155;

    // 0x1810b207d: add rdx, rax
    rdx = t156;

    // 0x1810b2080: sub rsi, rax
    rsi = t157;

    // 0x1810b2083: sub r11, rax
    r11 = t158;

    // 0x1810b208a: mov r9, r15
    r9 = v5709;

    // 0x1810b208d: add rdx, rsi
    rdx = v5934;

    // 0x1810b2090: sub r11, rsi
    r11 = v5950;

    // 0x1810b2093: mov r15, r8
    r15 = v5739;

    // 0x1810b2096: mov rax, r8
    rax = v5739;

    // 0x1810b2099: or rax, rcx
    rax = v5800;

    // 0x1810b20a0: add r11, rdx
    r11 = v5964;

    // 0x1810b20a7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3439;

    // 0x1810b20ae: mov rax, qword ptr [rbp - 8]
    rax = v5425;

    // 0x1810b20b2: sub rax, rdx
    rax = t159;

    // 0x1810b20b9: add rax, rdx
    rax = v6014;

    // 0x1810b20c0: mov rbx, r12
    rbx = v5440;

    // 0x1810b20d0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3467;

    // 0x1810b20d7: imul rax, rsi
    rax = t160;

    // 0x1810b20db: sub rsi, rbx
    rsi = v6061;

    // 0x1810b20de: mov r8, r10
    r8 = v5659;

    // 0x1810b20e1: imul r8, rsi
    r8 = t161;

    // 0x1810b20e5: mov rdi, r12
    rdi = v6051;

    // 0x1810b20e8: sub rdi, r8
    rdi = t162;

    // 0x1810b20eb: add rdx, rdi
    rdx = t163;

    // 0x1810b20ee: add rax, rdi
    rax = t164;

    // 0x1810b20f5: sub rsi, r8
    rsi = t165;

    // 0x1810b20f8: sub rsi, rdx
    rsi = v6111;

    // 0x1810b20fb: sub rax, rdx
    rax = v6099;

    // 0x1810b2102: sub rsi, rax
    rsi = v6119;

    // 0x1810b2109: add r8, rbx
    r8 = v6077;

    // 0x1810b210c: add r8, rdx
    r8 = v6151;

    // 0x1810b210f: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3521;

    // 0x1810b2140: mov r14, r10
    r14 = v6217;

    // 0x1810b2143: xor r14, rdi
    r14 = v6224;

    // 0x1810b214a: mov rcx, r14
    rcx = v6235;

    // 0x1810b2151: mov rdx, r14
    rdx = v6235;

    // 0x1810b215b: add r8, rax
    r8 = v6159;

    // 0x1810b215e: add r8, rsi
    r8 = v6264;

    // 0x1810b2172: mov rdi, r10
    rdi = v6217;

    // 0x1810b2175: xor rdi, rax
    rdi = v6291;

    // 0x1810b217c: mov rcx, rdi
    rcx = v6302;

    // 0x1810b2183: mov rsi, rdi
    rsi = v6302;

    // 0x1810b21a1: mov r14, r10
    r14 = v6217;

    // 0x1810b21a4: xor r14, r9
    r14 = v6349;

    // 0x1810b21ab: mov rcx, r14
    rcx = v6360;

    // 0x1810b21b2: mov rax, r14
    rax = v6360;

    // 0x1810b21dd: xor r10, rsi
    r10 = v6416;

    // 0x1810b21e4: mov rcx, r10
    rcx = v6425;

    // 0x1810b21eb: mov r9, r10
    r9 = v6425;

    // 0x1810b221c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3493;

    // 0x1810b2220: mov r11, rdx
    r11 = v6497;

    // 0x1810b222a: sub r11, rbx
    r11 = v6499;

    // 0x1810b222d: mov r14, qword ptr [rbp - 0x58]
    r14 = v4172;

    // 0x1810b2231: imul r14, r11
    r14 = t166;

    // 0x1810b223a: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x1810b223e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5609;

    // 0x1810b2245: mov rcx, qword ptr [rbp - 8]
    rcx = v6030;

    // 0x1810b2251: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5995;

    // 0x1810b2264: mov rax, rdx
    rax = v6497;

    // 0x1810b2267: and rax, 0xffffffffffffff00
    rax = t167;

    // 0x1810b226d: add rsi, rax
    rsi = v6607;

    // 0x1810b2270: sub r12, r14
    r12 = t168;

    // 0x1810b2273: add rsi, r12
    rsi = t169;

    // 0x1810b2276: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4412;

    // 0x1810b227e: lea rax, [r14 + rbx]
    rax = v6522;

    // 0x1810b2286: add r14, rsi
    r14 = v6522;

    // 0x1810b2289: sub r11, r14
    r11 = t170;

    // 0x1810b228c: add r12, qword ptr [rbp - 0xc8]
    r12 = t171;

    // 0x1810b229d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2890;

    // 0x1810b22ae: or r14, qword ptr [rbp - 0x100]
    r14 = v2894;

    // 0x1810b22b5: or r14, qword ptr [rbp - 0x68]
    r14 = v6703;

    // 0x1810b22c3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3426;

    // 0x1810b22d1: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5448;

    // 0x1810b22d8: or r14, r13
    r14 = v6710;

    // 0x1810b22db: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5782;

    // 0x1810b22df: or r14, rcx
    r14 = v6739;

    // 0x1810b22e2: or r14, r15
    r14 = v6748;

    // 0x1810b22e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3116;

    // 0x1810b22ec: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5862;

    // 0x1810b22f3: sub r9, r8
    r9 = v6764;

    // 0x1810b2308: sub rdx, r9
    rdx = v6780;

    // 0x1810b2313: or r15, rcx
    r15 = v6746;

    // 0x1810b231a: sub r12, r11
    r12 = v6673;

    // 0x1810b231d: sub r12, rsi
    r12 = v6811;

    // 0x1810b2320: add rsi, qword ptr [rbp - 0x18]
    rsi = v6644;

    // 0x1810b2324: add rsi, r11
    rsi = v6827;

    // 0x1810b2327: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5773;

    // 0x1810b2332: add rsi, r12
    rsi = v6835;

    // 0x1810b2335: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x1810b2341: mov rax, qword ptr [rbp - 0x70]
    rax = v3506;

    // 0x1810b2345: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5906;

    // 0x1810b2349: sub rax, rsi
    rax = t172;

    // 0x1810b234c: imul r14, rax
    r14 = v6874;

    // 0x1810b2350: add r14, rsi
    r14 = t173;

    // 0x1810b235b: add rdx, r9
    rdx = v6774;

    // 0x1810b235e: mov rax, rdx
    rax = v6905;

    // 0x1810b2368: mov ecx, dword ptr [rbp - 0x78]
    rcx = t174;

    // 0x1810b236b: sub rcx, rdx
    rcx = v6928;

    // 0x1810b2372: sub rcx, r8
    rcx = v6930;

    // 0x1810b2375: add rsi, rax
    rsi = v6923;

    // 0x1810b2378: sub rcx, rax
    rcx = v6940;

    // 0x1810b237f: add rcx, rsi
    rcx = v6948;

    // 0x1810b238a: mov rax, rbx
    rax = v6719;

    // 0x1810b238d: sub rax, rdi
    rax = v6987;

    // 0x1810b23a2: add rax, qword ptr [rbp - 0xd8]
    rax = t175;

    // 0x1810b23a9: sub rax, rcx
    rax = v7011;

    // 0x1810b23b6: add rsi, rax
    rsi = t176;

    // 0x1810b23be: add rcx, rdi
    rcx = v6796;

    // 0x1810b23c1: mov rax, qword ptr [rbp - 0xa0]
    rax = v6049;

    // 0x1810b23c8: sub rax, rcx
    rax = v7049;

    // 0x1810b23cb: sub rax, rsi
    rax = v7051;

    // 0x1810b23ce: mov rdx, rax
    rdx = v7059;

    // 0x1810b23db: add rax, rdx
    rax = v7069;

    // 0x1810b23de: add rcx, rsi
    rcx = v7037;

    // 0x1810b23eb: add rdx, rcx
    rdx = v7087;

    // 0x1810b23f2: add rdx, rax
    rdx = v7089;

    // 0x1810b23fd: mov rax, qword ptr [rbp - 0xf8]
    rax = v3900;

    // 0x1810b240a: mov rsi, rax
    rsi = v7122;

    // 0x1810b242b: add rcx, rax
    rcx = v7152;

    // 0x1810b2440: add rax, qword ptr [rbp - 0x40]
    rax = t177;

    // 0x1810b2448: mov r9, qword ptr [rbp - 0x90]
    r9 = v2792;

    // 0x1810b245f: add rcx, rax
    rcx = v7209;

    // 0x1810b2474: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4172;

    // 0x1810b2478: imul rax, rdx
    rax = t178;

    // 0x1810b2486: imul rcx, rdx
    rcx = t179;

    // 0x1810b2494: add rdx, rcx
    rdx = t180;

    // 0x1810b249c: sub rcx, rdx
    rcx = v7246;

    // 0x1810b24a9: add rsi, rcx
    rsi = t181;

    // 0x1810b24ac: add rsi, 0x464c8
    rsi = t182;

    // 0x1810b24b7: sub rcx, rsi
    rcx = v7264;

    // 0x1810b24c4: add rdi, rcx
    rdi = t183;

    // 0x1810b24cb: add rax, r9
    rax = t184;

    // 0x1810b24ce: add rax, rdx
    rax = v7316;

    // 0x1810b24d1: add rax, rsi
    rax = v7324;

    // 0x1810b24d4: add rax, rdi
    rax = v7332;

    // 0x1810b24e1: add rcx, rax
    rcx = t185;

    // 0x1810b24e4: add rcx, qword ptr [rbp - 0x20]
    rcx = t186;

    // 0x1810b24ef: pop rbp
    rbp = v2057;

    // 0x18110e644: mov rbp, rsp
    rbp = v7379;

    // 0x18110e64e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18110e65a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18110e662: mov r13, qword ptr [r12 + 0x170]
    r13 = v6968;

    // 0x18110e66a: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v7164;

    // 0x18110e68e: mov rdx, r8
    rdx = v7418;

    // 0x18110e6b3: add rsi, rcx
    rsi = v7461;

    // 0x18110e6c0: mov r9, rdx
    r9 = v7446;

    // 0x18110e6f0: mov rax, r9
    rax = v7503;

    // 0x18110e713: mov r15, r13
    r15 = v7416;

    // 0x18110e716: xor r15, r14
    r15 = v7589;

    // 0x18110e71d: mov rcx, r15
    rcx = v7600;

    // 0x18110e724: mov r10, r15
    r10 = v7600;

    // 0x18110e74c: mov r14, r13
    r14 = v7416;

    // 0x18110e74f: xor r14, rbx
    r14 = v7650;

    // 0x18110e756: mov rcx, r14
    rcx = v7661;

    // 0x18110e75d: mov r11, r14
    r11 = v7661;

    // 0x18110e788: mov rbx, r13
    rbx = v7416;

    // 0x18110e78b: xor rbx, r10
    rbx = v7717;

    // 0x18110e792: mov rcx, rbx
    rcx = v7728;

    // 0x18110e799: mov r15, rbx
    r15 = v7728;

    // 0x18110e7c3: or rcx, r14
    rcx = v7710;

    // 0x18110e7d3: mov r14, r13
    r14 = v7416;

    // 0x18110e7d6: xor r14, r10
    r14 = v7811;

    // 0x18110e7dd: mov rcx, r14
    rcx = v7822;

    // 0x18110e7e4: mov r15, r14
    r15 = v7822;

    // 0x18110e82d: imul r9, rcx
    r9 = v7631;

    // 0x18110e84b: mov rax, r13
    rax = v7416;

    // 0x18110e84e: mov rbx, r13
    rbx = v7416;

    // 0x18110e851: xor rbx, r9
    rbx = v7950;

    // 0x18110e858: mov rcx, rbx
    rcx = v7963;

    // 0x18110e85f: mov r8, rbx
    r8 = v7963;

    // 0x18110e887: mov r9, r13
    r9 = v7416;

    // 0x18110e88a: xor r9, rdi
    r9 = v8013;

    // 0x18110e891: mov rcx, r9
    rcx = v8024;

    // 0x18110e898: mov rbx, r9
    rbx = v8024;

    // 0x18110e8ac: mov r11, r12
    r11 = v6857;

    // 0x18110e8af: mov r12, r13
    r12 = v7416;

    // 0x18110e8b2: xor r12, r15
    r12 = v8053;

    // 0x18110e8b9: mov rcx, r12
    rcx = v8066;

    // 0x18110e8c0: mov r13, r12
    r13 = v8066;

    // 0x18110e8f6: mov r15, rax
    r15 = v7952;

    // 0x18110e8f9: xor r15, r9
    r15 = v8133;

    // 0x18110e900: mov rcx, r15
    rcx = v8155;

    // 0x18110e907: mov r12, r15
    r12 = v8155;

    // 0x18110e950: mov rcx, qword ptr [r11]
    rcx = v6542;

    // 0x18110e957: mov rcx, qword ptr [r11 + 8]
    rcx = v6555;

    // 0x18110e962: mov rdi, qword ptr [r11 + 0x38]
    rdi = v5824;

    // 0x18110e966: mov rcx, qword ptr [r11 + 0x78]
    rcx = v6579;

    // 0x18110e971: mov rcx, qword ptr [r11 + 0x80]
    rcx = v6272;

    // 0x18110e97f: mov rcx, qword ptr [r11 + 0x120]
    rcx = v6886;

    // 0x18110e98d: mov r13, qword ptr [r11 + 0x198]
    r13 = v7101;

    // 0x18110e9b7: mov r11, rax
    r11 = v7952;

    // 0x18110e9ba: xor r11, rsi
    r11 = v8354;

    // 0x18110e9c1: mov rcx, r11
    rcx = v8365;

    // 0x18110e9c8: mov r12, r11
    r12 = v8365;

    // 0x18110e9f6: mov r10, rdx
    r10 = v8442;

    // 0x18110ea03: mov rsi, rdi
    rsi = v8294;

    // 0x18110ea06: xor rsi, rdx
    rsi = t187;

    // 0x18110ea09: imul rsi, rdx
    rsi = t188;

    // 0x18110ea0d: mov rcx, rsi
    rcx = v8457;

    // 0x18110ea10: shr rcx, 0x3c
    rcx = t189;

    // 0x18110ea14: mov r8, rsi
    r8 = v8457;

    // 0x18110ea17: shr r8, 0x20
    r8 = t190;

    // 0x18110ea1b: shr r8, cl
    r8 = t191;

    // 0x18110ea21: mov rbx, r10
    rbx = v8486;

    // 0x18110ea28: xor r8, rsi
    r8 = t192;

    // 0x18110ea2b: imul r8, rdx
    r8 = t193;

    // 0x18110ea39: mov r10, rdi
    r10 = v8294;

    // 0x18110ea3c: xor r10, rsi
    r10 = t194;

    // 0x18110ea3f: imul r10, rsi
    r10 = t195;

    // 0x18110ea43: mov rcx, r10
    rcx = v8528;

    // 0x18110ea46: shr rcx, 0x3c
    rcx = t196;

    // 0x18110ea4a: mov rdx, r10
    rdx = v8528;

    // 0x18110ea4d: shr rdx, 0x20
    rdx = t197;

    // 0x18110ea51: shr rdx, cl
    rdx = t198;

    // 0x18110ea54: xor rdx, r10
    rdx = t199;

    // 0x18110ea57: imul rdx, rsi
    rdx = t200;

    // 0x18110ea5b: xor r8, rdx
    r8 = t201;

    // 0x18110ea68: xor rsi, r8
    rsi = t202;

    // 0x18110ea75: mov r11, rdi
    r11 = v8294;

    // 0x18110ea78: xor r11, r10
    r11 = t203;

    // 0x18110ea7b: imul r11, r10
    r11 = t204;

    // 0x18110ea7f: mov rcx, r11
    rcx = v8595;

    // 0x18110ea82: shr rcx, 0x3c
    rcx = t205;

    // 0x18110ea86: mov r8, r11
    r8 = v8595;

    // 0x18110ea89: shr r8, 0x20
    r8 = t206;

    // 0x18110ea8d: shr r8, cl
    r8 = t207;

    // 0x18110ea90: xor r8, r11
    r8 = t208;

    // 0x18110ea93: imul r8, r10
    r8 = t209;

    // 0x18110ea97: xor r8, rdx
    r8 = t210;

    // 0x18110eaa4: mov r11, rdi
    r11 = v8294;

    // 0x18110eaa7: xor r11, r10
    r11 = t211;

    // 0x18110eaaa: imul r11, r10
    r11 = t212;

    // 0x18110eaae: mov rcx, r11
    rcx = v8653;

    // 0x18110eab1: shr rcx, 0x3c
    rcx = t213;

    // 0x18110eab5: mov r14, r11
    r14 = v8653;

    // 0x18110eab8: shr r14, 0x20
    r14 = t214;

    // 0x18110eabc: shr r14, cl
    r14 = t215;

    // 0x18110eac9: xor rcx, r8
    rcx = t216;

    // 0x18110eacc: or rcx, rsi
    rcx = t217;

    // 0x18110eacf: xor r14, r11
    r14 = t218;

    // 0x18110ead2: imul r14, r10
    r14 = t219;

    // 0x18110ead6: xor r14, rdx
    r14 = t220;

    // 0x18110eae3: xor r8, r14
    r8 = t221;

    // 0x18110eaea: mov r11, qword ptr [rbp - 0x48]
    r11 = v7503;

    // 0x18110eaf1: mov rax, qword ptr [rbp - 0x10]
    rax = v7448;

    // 0x18110eb06: sub rsi, r9
    rsi = v8753;

    // 0x18110eb0d: or r8, rcx
    r8 = t222;

    // 0x18110eb15: sete cl
    rcx = t223;

    // 0x18110eb1a: mov r8, rcx
    r8 = v8778;

    // 0x18110eb2b: xor rdi, rax
    rdi = t224;

    // 0x18110eb2e: imul rdi, rax
    rdi = t225;

    // 0x18110eb32: mov rcx, rdi
    rcx = v8807;

    // 0x18110eb35: shr rcx, 0x3c
    rcx = t226;

    // 0x18110eb39: mov r10, rdi
    r10 = v8807;

    // 0x18110eb3c: shr r10, 0x20
    r10 = t227;

    // 0x18110eb40: shr r10, cl
    r10 = t228;

    // 0x18110eb43: xor r10, rdi
    r10 = t229;

    // 0x18110eb46: imul r10, rax
    r10 = t230;

    // 0x18110eb4a: xor r10, rdx
    r10 = t231;

    // 0x18110eb51: add rsi, r9
    rsi = v8725;

    // 0x18110eb54: mov rax, r10
    rax = v8847;

    // 0x18110eb57: sub rax, rsi
    rax = v8873;

    // 0x18110eb64: add rbx, rax
    rbx = t232;

    // 0x18110eb75: mov r10, r11
    r10 = v8729;

    // 0x18110eb99: mov r8, r13
    r8 = v8335;

    // 0x18110eba3: mov rcx, r8
    rcx = v8936;

    // 0x18110ebaa: mov rdi, r8
    rdi = v8936;

    // 0x18110ebb4: add rbx, rsi
    rbx = v8865;

    // 0x18110ebc8: mov r8, r13
    r8 = v8335;

    // 0x18110ebd2: mov rcx, r8
    rcx = v8995;

    // 0x18110ebd9: mov rdx, r8
    rdx = v8995;

    // 0x18110ebfa: mov r11, rcx
    r11 = v9044;

    // 0x18110ec0b: mov rdi, r13
    rdi = v8335;

    // 0x18110ec15: mov rcx, rdi
    rcx = v9075;

    // 0x18110ec1c: mov r8, rdi
    r8 = v9075;

    // 0x18110ec41: mov rsi, r10
    rsi = v8899;

    // 0x18110ec4e: mov r12, r10
    r12 = v8899;

    // 0x18110ec5d: sub r14, rbx
    r14 = v9168;

    // 0x18110ec6b: mov rcx, r11
    rcx = v9051;

    // 0x18110ec7f: mov r8, r13
    r8 = v8335;

    // 0x18110ec8d: mov rcx, r8
    rcx = v9228;

    // 0x18110ec94: mov r11, r8
    r11 = v9228;

    // 0x18110ecc1: mov r9, rax
    r9 = v9309;

    // 0x18110ecce: mov r8, r13
    r8 = v8335;

    // 0x18110ecd8: mov rcx, r8
    rcx = v9324;

    // 0x18110ecdf: mov rsi, r8
    rsi = v9324;

    // 0x18110ecfe: sub rsi, rbx
    rsi = v9384;

    // 0x18110ed01: sub rsi, r14
    rsi = v9391;

    // 0x18110ed0e: mov r15, qword ptr [rbp - 0x68]
    r15 = v7952;

    // 0x18110ed12: mov rdi, r15
    rdi = v9409;

    // 0x18110ed15: xor rdi, rax
    rdi = v9407;

    // 0x18110ed1c: mov rcx, rdi
    rcx = v9420;

    // 0x18110ed23: mov rdx, rdi
    rdx = v9420;

    // 0x18110ed4b: mov rsi, r15
    rsi = v9409;

    // 0x18110ed4e: xor rsi, rax
    rsi = v9470;

    // 0x18110ed55: mov rcx, rsi
    rcx = v9481;

    // 0x18110ed5c: mov rdi, rsi
    rdi = v9481;

    // 0x18110ed87: mov r11, r15
    r11 = v9409;

    // 0x18110ed8a: xor r11, rdi
    r11 = v9537;

    // 0x18110ed91: mov rcx, r11
    rcx = v9548;

    // 0x18110ed98: mov rsi, r11
    rsi = v9548;

    // 0x18110edb6: mov rax, r15
    rax = v9409;

    // 0x18110edb9: xor rax, rdi
    rax = v9595;

    // 0x18110edc0: mov rcx, rax
    rcx = v9606;

    // 0x18110edc7: mov r11, rax
    r11 = v9606;

    // 0x18110edce: shr r11, cl
    r11 = v9621;

    // 0x18110edfc: mov r8, qword ptr [rbp - 0x88]
    r8 = v7534;

    // 0x18110ee06: mov r9, r12
    r9 = v9159;

    // 0x18110ee10: add rax, rbx
    rax = v8965;

    // 0x18110ee1d: sub rsi, rax
    rsi = v9705;

    // 0x18110ee40: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8281;

    // 0x18110ee47: sub rdi, r15
    rdi = v9762;

    // 0x18110ee56: or rdx, r12
    rdx = v9783;

    // 0x18110ee59: imul rdx, rdi
    rdx = v9764;

    // 0x18110ee5d: add rdx, r15
    rdx = v9797;

    // 0x18110ee6a: xor r15, rdi
    r15 = v9809;

    // 0x18110ee71: mov rcx, r15
    rcx = v9818;

    // 0x18110ee78: mov r11, r15
    r11 = v9818;

    // 0x18110ee90: mov rcx, r11
    rcx = v9858;

    // 0x18110ee93: sub rcx, rbx
    rcx = v9865;

    // 0x18110ee96: sub rcx, r14
    rcx = v9867;

    // 0x18110ee99: sub rcx, r10
    rcx = v9875;

    // 0x18110ee9c: sub rcx, rsi
    rcx = v9883;

    // 0x18110eeac: add rax, qword ptr [rbp - 0x30]
    rax = v8268;

    // 0x18110eeb0: add rax, rsi
    rax = v9909;

    // 0x18110eebd: add r13, rax
    r13 = t233;

    // 0x18110eec4: add r13, rdi
    r13 = v9927;

    // 0x18110eed1: mov r10, r9
    r10 = v9686;

    // 0x18110eee4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8296;

    // 0x18110eeeb: mov r8, qword ptr [rbp - 0x98]
    r8 = v8339;

    // 0x18110eef2: sub r14, r8
    r14 = v9968;

    // 0x18110eef5: mov r15, qword ptr [rbp - 0x80]
    r15 = v8735;

    // 0x18110eef9: or r15, qword ptr [rbp - 0x10]
    r15 = v8778;

    // 0x18110eefd: mov rax, qword ptr [rbp - 0x28]
    rax = v9178;

    // 0x18110ef01: or rax, qword ptr [rbp - 0x38]
    rax = v8486;

    // 0x18110ef05: or rax, qword ptr [rbp - 0x20]
    rax = v9355;

    // 0x18110ef09: or rax, r15
    rax = v9982;

    // 0x18110ef0c: mov rdi, rax
    rdi = v10005;

    // 0x18110ef13: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8322;

    // 0x18110ef1a: xor rsi, rbx
    rsi = t234;

    // 0x18110ef1d: sub rsi, r8
    rsi = v10020;

    // 0x18110ef20: add r8, rdi
    r8 = v10014;

    // 0x18110ef23: sub rsi, rdi
    rsi = v10027;

    // 0x18110ef26: sub r14, rdi
    r14 = v9972;

    // 0x18110ef29: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9715;

    // 0x18110ef31: add r8, rsi
    r8 = v10061;

    // 0x18110ef34: sub r14, rsi
    r14 = v10051;

    // 0x18110ef3b: add r14, r8
    r14 = v10065;

    // 0x18110ef58: mov r8, rbx
    r8 = v10018;

    // 0x18110ef5b: xor rdi, rbx
    rdi = t235;

    // 0x18110ef5e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8309;

    // 0x18110ef65: sub rbx, rdi
    rbx = t236;

    // 0x18110ef68: mov rsi, rcx
    rsi = v10059;

    // 0x18110ef6b: or rsi, r12
    rsi = v9755;

    // 0x18110ef6e: or rax, rsi
    rax = v10133;

    // 0x18110ef75: add rax, rdi
    rax = v10114;

    // 0x18110ef78: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9291;

    // 0x18110ef80: mov r9, qword ptr [rbp - 0x50]
    r9 = v8335;

    // 0x18110ef84: sub r8, r9
    r8 = t237;

    // 0x18110ef87: mov dil, byte ptr [rbp - 2]
    rdi = t238;

    // 0x18110ef95: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8055;

    // 0x18110efae: setne al
    rax = t239;

    // 0x18110efb1: or al, dil
    rax = t239;

    // 0x18110efb4: and al, cl
    rax = t239;

    // 0x18110efb9: or rax, rsi
    rax = v10258;

    // 0x18110efbc: imul rax, r8
    rax = v10170;

    // 0x18110efc0: add rax, r9
    rax = t240;

    // 0x18110efd7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8268;

    // 0x18110efdb: sub rax, rsi
    rax = t241;

    // 0x18110efde: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8215;

    // 0x18110efe5: sub rax, rdi
    rax = t242;

    // 0x18110eff2: add rdx, rax
    rdx = t243;

    // 0x18110effc: sub r11, rdx
    r11 = v10333;

    // 0x18110f00c: add rdi, rsi
    rdi = t244;

    // 0x18110f00f: add rdi, rdx
    rdi = v10359;

    // 0x18110f01c: add rdx, rdi
    rdx = t245;

    // 0x18110f023: add rdx, rax
    rdx = v10377;

    // 0x18110f037: add rax, qword ptr [rbp - 0x60]
    rax = t246;

    // 0x18110f040: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7401;

    // 0x18110f047: add rsi, r11
    rsi = t247;

    // 0x18110f054: add rdx, rsi
    rdx = t248;

    // 0x18110f057: add rdx, rax
    rdx = v10434;

    // 0x18110f06b: mov r10, qword ptr [rbp - 0x38]
    r10 = v8486;

    // 0x18110f07d: add rdx, rax
    rdx = v10469;

    // 0x18110f084: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9355;

    // 0x18110f088: or rcx, qword ptr [rbp - 0x28]
    rcx = v9178;

    // 0x18110f08c: sub rax, rdx
    rax = v10465;

    // 0x18110f099: add rsi, rax
    rsi = v10500;

    // 0x18110f0a0: sub rax, rsi
    rax = v10492;

    // 0x18110f0ad: add rdi, rax
    rdi = v10522;

    // 0x18110f0c3: sub rax, rdi
    rax = v10514;

    // 0x18110f0c6: add rax, r8
    rax = v10536;

    // 0x18110f0cd: add r10, r11
    r10 = v10422;

    // 0x18110f0d0: add r10, rdx
    r10 = v10562;

    // 0x18110f0d3: add r10, rsi
    r10 = v10570;

    // 0x18110f0d6: add r10, rdi
    r10 = v10578;

    // 0x18110f0d9: add r10, rax
    r10 = v10586;

    // 0x18110f0e9: add rax, r13
    rax = t249;

    // 0x18110f0ec: mov r12, rbx
    r12 = v10196;

    // 0x18110f0f6: pop rbp
    rbp = v7374;

    // 0x1803dd925: mov rsp, r12
    rsp = v10620;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9801;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5824;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10085;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10151;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6849;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10271;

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
    rax = v6968;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v10664;

    // 0x1801a268a: mov rax, rcx
    rax = v10662;

    // 0x1801a26a1: mov r8, rbx
    r8 = v10830;

    // 0x1801a26a4: imul r8, rdx
    r8 = t250;

    // 0x1801a26a8: mov r13, r8
    r13 = v10840;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t251;

    // 0x1801a26af: mov rcx, r8
    rcx = v10840;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t252;

    // 0x1801a26b6: shr r13, cl
    r13 = t253;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t254;

    // 0x1801a26d0: imul r13, rdx
    r13 = t255;

    // 0x1801a26d4: xor r13, rbx
    r13 = t256;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t257;

    // 0x1801a2706: neg rax
    rax = t258;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t259;

    // 0x1801a2722: neg rax
    rax = t260;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t261;

    // 0x1801a2739: mov rdx, r9
    rdx = v10953;

    // 0x1801a273c: neg rdx
    rdx = t262;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t263;

    // 0x1801a275b: xor rsi, rbx
    rsi = t264;

    // 0x1801a275e: xor rsi, rax
    rsi = t265;

    // 0x1801a2761: imul r10, r13
    r10 = t266;

    // 0x1801a2774: sub rax, r10
    rax = t267;

    // 0x1801a2777: mov r8, rsi
    r8 = v10997;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee7f = t275;
    *(uint8_t*)0x7fff001fee7e = t276;
    *(uint8_t*)0x7fff001fee7d = t277;
    *(uint8_t*)0x7fff001fee7c = t278;
    *(uint8_t*)0x7fff001fee7b = t279;
    *(uint8_t*)0x7fff001fee7a = t280;
    *(uint8_t*)0x7fff001fee79 = t281;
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
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001feebf = t289;
    *(uint8_t*)0x7fff001feebe = t290;
    *(uint8_t*)0x7fff001feebd = t291;
    *(uint8_t*)0x7fff001feebc = t292;
    *(uint8_t*)0x7fff001feebb = t293;
    *(uint8_t*)0x7fff001feeba = t294;
    *(uint8_t*)0x7fff001feeb9 = t295;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t296;
    *(uint8_t*)0x7fff001feec6 = t297;
    *(uint8_t*)0x7fff001feec5 = t298;
    *(uint8_t*)0x7fff001feec4 = t299;
    *(uint8_t*)0x7fff001feec3 = t300;
    *(uint8_t*)0x7fff001feec2 = t301;
    *(uint8_t*)0x7fff001feec1 = t302;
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
    *(uint8_t*)0x7fff001feee7 = t303;
    *(uint8_t*)0x7fff001feee6 = t304;
    *(uint8_t*)0x7fff001feee5 = t305;
    *(uint8_t*)0x7fff001feee4 = t306;
    *(uint8_t*)0x7fff001feee3 = t307;
    *(uint8_t*)0x7fff001feee2 = t308;
    *(uint8_t*)0x7fff001feee1 = t309;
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
    *(uint8_t*)0x7fff001feeff = t310;
    *(uint8_t*)0x7fff001feefe = t311;
    *(uint8_t*)0x7fff001feefd = t312;
    *(uint8_t*)0x7fff001feefc = t313;
    *(uint8_t*)0x7fff001feefb = t314;
    *(uint8_t*)0x7fff001feefa = t315;
    *(uint8_t*)0x7fff001feef9 = t316;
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
    *(uint8_t*)0x7fff001fef0f = t317;
    *(uint8_t*)0x7fff001fef0e = t318;
    *(uint8_t*)0x7fff001fef0d = t319;
    *(uint8_t*)0x7fff001fef0c = t320;
    *(uint8_t*)0x7fff001fef0b = t321;
    *(uint8_t*)0x7fff001fef0a = t322;
    *(uint8_t*)0x7fff001fef09 = t323;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t324;
    *(uint8_t*)0x7fff001fef36 = t325;
    *(uint8_t*)0x7fff001fef35 = t326;
    *(uint8_t*)0x7fff001fef34 = t327;
    *(uint8_t*)0x7fff001fef33 = t328;
    *(uint8_t*)0x7fff001fef32 = t329;
    *(uint8_t*)0x7fff001fef31 = t330;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef7f = t338;
    *(uint8_t*)0x7fff001fef7e = t339;
    *(uint8_t*)0x7fff001fef7d = t340;
    *(uint8_t*)0x7fff001fef7c = t341;
    *(uint8_t*)0x7fff001fef7b = t342;
    *(uint8_t*)0x7fff001fef7a = t343;
    *(uint8_t*)0x7fff001fef79 = t344;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t345;
    *(uint8_t*)0x7fff001fefbe = t346;
    *(uint8_t*)0x7fff001fefbd = t347;
    *(uint8_t*)0x7fff001fefbc = t348;
    *(uint8_t*)0x7fff001fefbb = t349;
    *(uint8_t*)0x7fff001fefba = t350;
    *(uint8_t*)0x7fff001fefb9 = t351;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca852: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180031150: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180031161: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810b15ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810b15fa: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1810b162a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7dfbafb6c25335c8;

    // 0x1810b1634: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x1810b1644: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe9501b604b7722f6;

    // 0x1810b164b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2867;

    // 0x1810b1659: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe9501b604b7722f5;

    // 0x1810b1667: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2894;

    // 0x1810b16a2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6012c23d886304bc;

    // 0x1810b16df: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1810b16f0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x1810b1724: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2890;

    // 0x1810b1732: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3116;

    // 0x1810b17f0: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2973;

    // 0x1810b17fc: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3343;

    // 0x1810b1804: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3358;

    // 0x1810b183c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3426;

    // 0x1810b1848: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t352;
    *(uint8_t*)0x7fff001fedee = t353;
    *(uint8_t*)0x7fff001feded = t354;
    *(uint8_t*)0x7fff001fedec = t355;
    *(uint8_t*)0x7fff001fedeb = t356;
    *(uint8_t*)0x7fff001fedea = t357;
    *(uint8_t*)0x7fff001fede9 = t358;
    *(uint64_t*)0x7fff001fede8 = v3441;

    // 0x1810b1850: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t359;
    *(uint8_t*)0x7fff001fee1e = t360;
    *(uint8_t*)0x7fff001fee1d = t361;
    *(uint8_t*)0x7fff001fee1c = t362;
    *(uint8_t*)0x7fff001fee1b = t363;
    *(uint8_t*)0x7fff001fee1a = t364;
    *(uint8_t*)0x7fff001fee19 = t365;
    *(uint64_t*)0x7fff001fee18 = v3454;

    // 0x1810b185b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t366;
    *(uint8_t*)0x7fff001fed4e = t367;
    *(uint8_t*)0x7fff001fed4d = t368;
    *(uint8_t*)0x7fff001fed4c = t369;
    *(uint8_t*)0x7fff001fed4b = t370;
    *(uint8_t*)0x7fff001fed4a = t371;
    *(uint8_t*)0x7fff001fed49 = t372;
    *(uint64_t*)0x7fff001fed48 = v3467;

    // 0x1810b1869: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t373;
    *(uint8_t*)0x7fff001fedfe = t374;
    *(uint8_t*)0x7fff001fedfd = t375;
    *(uint8_t*)0x7fff001fedfc = t376;
    *(uint8_t*)0x7fff001fedfb = t377;
    *(uint8_t*)0x7fff001fedfa = t378;
    *(uint8_t*)0x7fff001fedf9 = t379;
    *(uint64_t*)0x7fff001fedf8 = v3480;

    // 0x1810b1874: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t380;
    *(uint8_t*)0x7fff001fedbe = t381;
    *(uint8_t*)0x7fff001fedbd = t382;
    *(uint8_t*)0x7fff001fedbc = t383;
    *(uint8_t*)0x7fff001fedbb = t384;
    *(uint8_t*)0x7fff001fedba = t385;
    *(uint8_t*)0x7fff001fedb9 = t386;
    *(uint64_t*)0x7fff001fedb8 = v3493;

    // 0x1810b187f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t387;
    *(uint8_t*)0x7fff001fedc6 = t388;
    *(uint8_t*)0x7fff001fedc5 = t389;
    *(uint8_t*)0x7fff001fedc4 = t390;
    *(uint8_t*)0x7fff001fedc3 = t391;
    *(uint8_t*)0x7fff001fedc2 = t392;
    *(uint8_t*)0x7fff001fedc1 = t393;
    *(uint64_t*)0x7fff001fedc0 = v3506;

    // 0x1810b1892: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3521;

    // 0x1810b18cd: mov qword ptr [rbx + rsi], rcx
    *(uint64_t*)0x7fff001fed98 = v3578;

    // 0x1810b18e8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b19cb: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xbb;
    *(uint8_t*)0x7fff001fed3e = 0x62;
    *(uint8_t*)0x7fff001fed3d = 0x8f;
    *(uint8_t*)0x7fff001fed3c = 0x55;
    *(uint8_t*)0x7fff001fed3b = 0xd8;
    *(uint8_t*)0x7fff001fed3a = 0xd3;
    *(uint8_t*)0x7fff001fed39 = 0x53;
    *(uint64_t*)0x7fff001fed38 = v3900;

    // 0x1810b1a9f: cmp r9, rax
    *(bytes<0>*)<sym> = t394;

    // 0x1810b1aaa: and eax, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1810b1aac: or eax, r10d
    *(bytes<0>*)<sym> = t396;

    // 0x1810b1ab2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t397;
    *(uint8_t*)0x7fff001fedde = t398;
    *(uint8_t*)0x7fff001feddd = t399;
    *(uint8_t*)0x7fff001feddc = t400;
    *(uint8_t*)0x7fff001feddb = t401;
    *(uint8_t*)0x7fff001fedda = t402;
    *(uint8_t*)0x7fff001fedd9 = t403;
    *(uint64_t*)0x7fff001fedd8 = v4172;

    // 0x1810b1b91: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4412;

    // 0x1810b1bdd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3d7398889ff2cbef;

    // 0x1810b1c0e: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4564;

    // 0x1810b1c1f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xdb;
    *(uint8_t*)0x7fff001fed56 = 0x32;
    *(uint8_t*)0x7fff001fed55 = 0xc3;
    *(uint8_t*)0x7fff001fed54 = 0x64;
    *(uint8_t*)0x7fff001fed53 = 0x91;
    *(uint8_t*)0x7fff001fed52 = 0x25;
    *(uint8_t*)0x7fff001fed51 = 0xca;
    *(uint64_t*)0x7fff001fed50 = v4593;

    // 0x1810b1cf7: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v3439;

    // 0x1810b1d42: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4940;

    // 0x1810b1d5a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4968;

    // 0x1810b1d8a: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t411;
    *(uint8_t*)0x7fff001fed5e = t412;
    *(uint8_t*)0x7fff001fed5d = t413;
    *(uint8_t*)0x7fff001fed5c = t414;
    *(uint8_t*)0x7fff001fed5b = t415;
    *(uint8_t*)0x7fff001fed5a = t416;
    *(uint8_t*)0x7fff001fed59 = t417;
    *(uint64_t*)0x7fff001fed58 = v5037;

    // 0x1810b1e75: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5305;

    // 0x1810b1ec0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x1810b1ed2: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v5410;

    // 0x1810b1ee1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5425;

    // 0x1810b1f33: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t419;
    *(uint8_t*)0x7fff001fedf6 = t420;
    *(uint8_t*)0x7fff001fedf5 = t421;
    *(uint8_t*)0x7fff001fedf4 = t422;
    *(uint8_t*)0x7fff001fedf3 = t423;
    *(uint8_t*)0x7fff001fedf2 = t424;
    *(uint8_t*)0x7fff001fedf1 = t425;
    *(uint64_t*)0x7fff001fedf0 = v5506;

    // 0x1810b1f5e: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v5448;

    // 0x1810b1f75: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v5609;

    // 0x1810b2008: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5782;

    // 0x1810b2012: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5773;

    // 0x1810b2054: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5862;

    // 0x1810b2073: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v5906;

    // 0x1810b20a3: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
    *(uint64_t*)0x7fff001fee18 = v5995;

    // 0x1810b20bc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t447;
    *(uint8_t*)0x7fff001fee2e = t448;
    *(uint8_t*)0x7fff001fee2d = t449;
    *(uint8_t*)0x7fff001fee2c = t450;
    *(uint8_t*)0x7fff001fee2b = t451;
    *(uint8_t*)0x7fff001fee2a = t452;
    *(uint8_t*)0x7fff001fee29 = t453;
    *(uint64_t*)0x7fff001fee28 = v6030;

    // 0x1810b2223: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v6049;

    // 0x1810b2242: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v6542;

    // 0x1810b2249: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v6555;

    // 0x1810b224d: mov qword ptr [rax + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
    *(uint64_t*)0x7fff001fee78 = v5824;

    // 0x1810b2255: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t475;
    *(uint8_t*)0x7fff001feebe = t476;
    *(uint8_t*)0x7fff001feebd = t477;
    *(uint8_t*)0x7fff001feebc = t478;
    *(uint8_t*)0x7fff001feebb = t479;
    *(uint8_t*)0x7fff001feeba = t480;
    *(uint8_t*)0x7fff001feeb9 = t481;
    *(uint64_t*)0x7fff001feeb8 = v6579;

    // 0x1810b2259: mov qword ptr [rax + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t482;
    *(uint8_t*)0x7fff001feec6 = t483;
    *(uint8_t*)0x7fff001feec5 = t484;
    *(uint8_t*)0x7fff001feec4 = t485;
    *(uint8_t*)0x7fff001feec3 = t486;
    *(uint8_t*)0x7fff001feec2 = t487;
    *(uint8_t*)0x7fff001feec1 = t488;
    *(uint64_t*)0x7fff001feec0 = v6272;

    // 0x1810b2282: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t489;
    *(uint8_t*)0x7fff001fee1e = t490;
    *(uint8_t*)0x7fff001fee1d = t491;
    *(uint8_t*)0x7fff001fee1c = t492;
    *(uint8_t*)0x7fff001fee1b = t493;
    *(uint8_t*)0x7fff001fee1a = t494;
    *(uint8_t*)0x7fff001fee19 = t495;
    *(uint64_t*)0x7fff001fee18 = v6644;

    // 0x1810b2339: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v6849;

    // 0x1810b2353: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v6886;

    // 0x1810b2368: mov ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t510;

    // 0x1810b2382: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6968;

    // 0x1810b23f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7101;

    // 0x1810b242e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7164;

    // 0x1810b2462: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7217;

    // 0x18110e643: push rbp
    *(uint8_t*)0x7fff001fee37 = t511;
    *(uint8_t*)0x7fff001fee36 = t512;
    *(uint8_t*)0x7fff001fee35 = t513;
    *(uint8_t*)0x7fff001fee34 = t514;
    *(uint8_t*)0x7fff001fee33 = t515;
    *(uint8_t*)0x7fff001fee32 = t516;
    *(uint8_t*)0x7fff001fee31 = t517;
    *(uint64_t*)0x7fff001fee30 = v7374;

    // 0x18110e653: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v7401;

    // 0x18110e68b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf82640938d19a11e;

    // 0x18110e694: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7448;

    // 0x18110e6c3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x78959450ad2b25c3;

    // 0x18110e6c6: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18110e6d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x78959450ad2b25c4;

    // 0x18110e6dc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7534;

    // 0x18110e6f3: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x26;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x17;
    *(uint8_t*)0x7fff001fedeb = 0x4c;
    *(uint8_t*)0x7fff001fedea = 0xe4;
    *(uint8_t*)0x7fff001fede9 = 0xe0;
    *(uint64_t*)0x7fff001fede8 = v7503;

    // 0x18110e7ad: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x95;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0xf9;
    *(uint8_t*)0x7fff001fed64 = 0x1e;
    *(uint8_t*)0x7fff001fed63 = 0xd6;
    *(uint8_t*)0x7fff001fed62 = 0x26;
    *(uint8_t*)0x7fff001fed61 = 0xa3;
    *(uint64_t*)0x7fff001fed60 = v7697;

    // 0x18110e802: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110e80f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7883;

    // 0x18110e8f2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7952;

    // 0x18110e92f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x9f;
    *(uint8_t*)0x7fff001fed6e = 0x5d;
    *(uint8_t*)0x7fff001fed6d = 0x17;
    *(uint8_t*)0x7fff001fed6c = 0x5f;
    *(uint8_t*)0x7fff001fed6b = 0xb3;
    *(uint8_t*)0x7fff001fed6a = 0xc9;
    *(uint8_t*)0x7fff001fed69 = 0xd4;
    *(uint64_t*)0x7fff001fed68 = v8215;

    // 0x18110e949: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v8055;

    // 0x18110e953: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v8268;

    // 0x18110e95b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t525;
    *(uint8_t*)0x7fff001feda6 = t526;
    *(uint8_t*)0x7fff001feda5 = t527;
    *(uint8_t*)0x7fff001feda4 = t528;
    *(uint8_t*)0x7fff001feda3 = t529;
    *(uint8_t*)0x7fff001feda2 = t530;
    *(uint8_t*)0x7fff001feda1 = t531;
    *(uint64_t*)0x7fff001feda0 = v8281;

    // 0x18110e96a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v8296;

    // 0x18110e978: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t539;
    *(uint8_t*)0x7fff001fed7e = t540;
    *(uint8_t*)0x7fff001fed7d = t541;
    *(uint8_t*)0x7fff001fed7c = t542;
    *(uint8_t*)0x7fff001fed7b = t543;
    *(uint8_t*)0x7fff001fed7a = t544;
    *(uint8_t*)0x7fff001fed79 = t545;
    *(uint64_t*)0x7fff001fed78 = v8309;

    // 0x18110e986: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t546;
    *(uint8_t*)0x7fff001fed86 = t547;
    *(uint8_t*)0x7fff001fed85 = t548;
    *(uint8_t*)0x7fff001fed84 = t549;
    *(uint8_t*)0x7fff001fed83 = t550;
    *(uint8_t*)0x7fff001fed82 = t551;
    *(uint8_t*)0x7fff001fed81 = t552;
    *(uint64_t*)0x7fff001fed80 = v8322;

    // 0x18110e9a2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8339;

    // 0x18110e9d6: mov qword ptr [r10 + rax], r14
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xe4;
    *(uint8_t*)0x7fff001fedf4 = 0xf9;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0x2b;
    *(uint8_t*)0x7fff001fedf1 = 0x41;
    *(uint64_t*)0x7fff001fedf0 = v7994;

    // 0x18110e9f0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9dda96e544aa0f7e;

    // 0x18110ea24: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8486;

    // 0x18110eaf8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8735;

    // 0x18110eb1d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8778;

    // 0x18110eb4d: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t553;
    *(uint8_t*)0x7fff001fedd6 = t554;
    *(uint8_t*)0x7fff001fedd5 = t555;
    *(uint8_t*)0x7fff001fedd4 = t556;
    *(uint8_t*)0x7fff001fedd3 = t557;
    *(uint8_t*)0x7fff001fedd2 = t558;
    *(uint8_t*)0x7fff001fedd1 = t559;
    *(uint64_t*)0x7fff001fedd0 = v8847;

    // 0x18110eb78: cmp r11, rax
    *(bytes<0>*)<sym> = 0x80d1593d318fd551;

    // 0x18110eb7b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18110eb89: cmp r11, rax
    *(bytes<0>*)<sym> = 0x80d1593d318fd552;

    // 0x18110ebfd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0x32;
    *(uint8_t*)0x7fff001fedc5 = 0x57;
    *(uint8_t*)0x7fff001fedc4 = 0x73;
    *(uint8_t*)0x7fff001fedc3 = 0x3b;
    *(uint8_t*)0x7fff001fedc2 = 0xaf;
    *(uint8_t*)0x7fff001fedc1 = 0x76;
    *(uint64_t*)0x7fff001fedc0 = v9044;

    // 0x18110ec3d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x4b;
    *(uint8_t*)0x7fff001fedbe = 0x31;
    *(uint8_t*)0x7fff001fedbd = 0xa7;
    *(uint8_t*)0x7fff001fedbc = 0xf8;
    *(uint8_t*)0x7fff001fedbb = 0xbd;
    *(uint8_t*)0x7fff001fedba = 0xd7;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v9124;

    // 0x18110ec49: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x72;

    // 0x18110ec63: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9178;

    // 0x18110ec82: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x40;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x67;
    *(uint8_t*)0x7fff001fede4 = 0xc;
    *(uint8_t*)0x7fff001fede3 = 0xa3;
    *(uint8_t*)0x7fff001fede2 = 0x65;
    *(uint8_t*)0x7fff001fede1 = 0xf9;
    *(uint64_t*)0x7fff001fede0 = v8335;

    // 0x18110ecba: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x49;
    *(uint8_t*)0x7fff001fedde = 0xc9;
    *(uint8_t*)0x7fff001feddd = 0xe4;
    *(uint8_t*)0x7fff001feddc = 0x82;
    *(uint8_t*)0x7fff001feddb = 0x12;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0xd;
    *(uint64_t*)0x7fff001fedd8 = v9291;

    // 0x18110ecf0: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9355;

    // 0x18110ee24: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9715;

    // 0x18110ef9c: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t560;
    *(uint8_t*)0x7fff001fee46 = t561;
    *(uint8_t*)0x7fff001fee45 = t562;
    *(uint8_t*)0x7fff001fee44 = t563;
    *(uint8_t*)0x7fff001fee43 = t564;
    *(uint8_t*)0x7fff001fee42 = t565;
    *(uint8_t*)0x7fff001fee41 = t566;
    *(uint64_t*)0x7fff001fee40 = v9939;

    // 0x18110ef9f: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v9801;

    // 0x18110efa3: mov qword ptr [rbx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10085;

    // 0x18110efa7: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t574;
    *(uint8_t*)0x7fff001feec6 = t575;
    *(uint8_t*)0x7fff001feec5 = t576;
    *(uint8_t*)0x7fff001feec4 = t577;
    *(uint8_t*)0x7fff001feec3 = t578;
    *(uint8_t*)0x7fff001feec2 = t579;
    *(uint8_t*)0x7fff001feec1 = t580;
    *(uint64_t*)0x7fff001feec0 = v10151;

    // 0x18110efc3: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t581;
    *(uint8_t*)0x7fff001fef66 = t582;
    *(uint8_t*)0x7fff001fef65 = t583;
    *(uint8_t*)0x7fff001fef64 = t584;
    *(uint8_t*)0x7fff001fef63 = t585;
    *(uint8_t*)0x7fff001fef62 = t586;
    *(uint8_t*)0x7fff001fef61 = t587;
    *(uint64_t*)0x7fff001fef60 = v10271;

    // 0x18110f026: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v10389;

    // 0x18110f05a: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v10442;

    // 0x1803dd928: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd92d;

    // 0x1803dd935: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd93a;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t602;
    *(uint8_t*)0x7fff001feff6 = t603;
    *(uint8_t*)0x7fff001feff5 = t604;
    *(uint8_t*)0x7fff001feff4 = t605;
    *(uint8_t*)0x7fff001feff3 = t606;
    *(uint8_t*)0x7fff001feff2 = t607;
    *(uint8_t*)0x7fff001feff1 = t608;
    *(uint64_t*)0x7fff001feff0 = v10670;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t609;
    *(uint8_t*)0x7fff001fefee = t610;
    *(uint8_t*)0x7fff001fefed = t611;
    *(uint8_t*)0x7fff001fefec = t612;
    *(uint8_t*)0x7fff001fefeb = t613;
    *(uint8_t*)0x7fff001fefea = t614;
    *(uint8_t*)0x7fff001fefe9 = t615;
    *(uint64_t*)0x7fff001fefe8 = v10674;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t616;
    *(uint8_t*)0x7fff001fefe6 = t617;
    *(uint8_t*)0x7fff001fefe5 = t618;
    *(uint8_t*)0x7fff001fefe4 = t619;
    *(uint8_t*)0x7fff001fefe3 = t620;
    *(uint8_t*)0x7fff001fefe2 = t621;
    *(uint8_t*)0x7fff001fefe1 = t622;
    *(uint64_t*)0x7fff001fefe0 = v10694;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10684;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t623;
    *(uint8_t*)0x7fff001fefd6 = t624;
    *(uint8_t*)0x7fff001fefd5 = t625;
    *(uint8_t*)0x7fff001fefd4 = t626;
    *(uint8_t*)0x7fff001fefd3 = t627;
    *(uint8_t*)0x7fff001fefd2 = t628;
    *(uint8_t*)0x7fff001fefd1 = t629;
    *(uint64_t*)0x7fff001fefd0 = v10690;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t630;
    *(uint8_t*)0x7fff001fefce = t631;
    *(uint8_t*)0x7fff001fefcd = t632;
    *(uint8_t*)0x7fff001fefcc = t633;
    *(uint8_t*)0x7fff001fefcb = t634;
    *(uint8_t*)0x7fff001fefca = t635;
    *(uint8_t*)0x7fff001fefc9 = t636;
    *(uint64_t*)0x7fff001fefc8 = v10648;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t637;
    *(uint8_t*)0x7fff001fefc6 = t638;
    *(uint8_t*)0x7fff001fefc5 = t639;
    *(uint8_t*)0x7fff001fefc4 = t640;
    *(uint8_t*)0x7fff001fefc3 = t641;
    *(uint8_t*)0x7fff001fefc2 = t642;
    *(uint8_t*)0x7fff001fefc1 = t643;
    *(uint64_t*)0x7fff001fefc0 = v10704;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t644;
    *(uint8_t*)0x7fff001fefbe = t645;
    *(uint8_t*)0x7fff001fefbd = t646;
    *(uint8_t*)0x7fff001fefbc = t647;
    *(uint8_t*)0x7fff001fefbb = t648;
    *(uint8_t*)0x7fff001fefba = t649;
    *(uint8_t*)0x7fff001fefb9 = t650;
    *(uint64_t*)0x7fff001fefb8 = v10682;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10832;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t651;
    *(uint8_t*)0x7fff001fef5e = t652;
    *(uint8_t*)0x7fff001fef5d = t653;
    *(uint8_t*)0x7fff001fef5c = t654;
    *(uint8_t*)0x7fff001fef5b = t655;
    *(uint8_t*)0x7fff001fef5a = t656;
    *(uint8_t*)0x7fff001fef59 = t657;
    *(uint64_t*)0x7fff001fef58 = v10953;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t658;
    *(uint8_t*)0x7fff001fefa6 = t659;
    *(uint8_t*)0x7fff001fefa5 = t660;
    *(uint8_t*)0x7fff001fefa4 = t661;
    *(uint8_t*)0x7fff001fefa3 = t662;
    *(uint8_t*)0x7fff001fefa2 = t663;
    *(uint8_t*)0x7fff001fefa1 = t664;
    *(uint64_t*)0x7fff001fefa0 = v11004;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0xaade02e5c52dc5d4: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t665;
    *(uint8_t*)0xaade02e5c52dc5d4 = t665;

    // 0xaade02e5c52dc5d6: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t666;
    *(uint8_t*)0xaade02e5c52dc5d4 = t666;

    // 0xaade02e5c52dc5d8: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t667;
    *(uint8_t*)0xaade02e5c52dc5d4 = t667;

    // 0xaade02e5c52dc5da: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t668;
    *(uint8_t*)0xaade02e5c52dc5d4 = t668;

    // 0xaade02e5c52dc5dc: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t669;
    *(uint8_t*)0xaade02e5c52dc5d4 = t669;

    // 0xaade02e5c52dc5de: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t670;
    *(uint8_t*)0xaade02e5c52dc5d4 = t670;

    // 0xaade02e5c52dc5e0: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t671;
    *(uint8_t*)0xaade02e5c52dc5d4 = t671;

    // 0xaade02e5c52dc5e2: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t672;
    *(uint8_t*)0xaade02e5c52dc5d4 = t672;

    // 0xaade02e5c52dc5e4: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t673;
    *(uint8_t*)0xaade02e5c52dc5d4 = t673;

    // 0xaade02e5c52dc5e6: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t674;
    *(uint8_t*)0xaade02e5c52dc5d4 = t674;

    // 0xaade02e5c52dc5e8: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t675;
    *(uint8_t*)0xaade02e5c52dc5d4 = t675;

    // 0xaade02e5c52dc5ea: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t676;
    *(uint8_t*)0xaade02e5c52dc5d4 = t676;

    // 0xaade02e5c52dc5ec: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t677;
    *(uint8_t*)0xaade02e5c52dc5d4 = t677;

    // 0xaade02e5c52dc5ee: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t678;
    *(uint8_t*)0xaade02e5c52dc5d4 = t678;

    // 0xaade02e5c52dc5f0: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t679;
    *(uint8_t*)0xaade02e5c52dc5d4 = t679;

    // 0xaade02e5c52dc5f2: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t680;
    *(uint8_t*)0xaade02e5c52dc5d4 = t680;

    // 0xaade02e5c52dc5f4: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t681;
    *(uint8_t*)0xaade02e5c52dc5d4 = t681;

    // 0xaade02e5c52dc5f6: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t682;
    *(uint8_t*)0xaade02e5c52dc5d4 = t682;

    // 0xaade02e5c52dc5f8: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t683;
    *(uint8_t*)0xaade02e5c52dc5d4 = t683;

    // 0xaade02e5c52dc5fa: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t684;
    *(uint8_t*)0xaade02e5c52dc5d4 = t684;

    // 0xaade02e5c52dc5fc: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t685;
    *(uint8_t*)0xaade02e5c52dc5d4 = t685;

    // 0xaade02e5c52dc5fe: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t686;
    *(uint8_t*)0xaade02e5c52dc5d4 = t686;

    // 0xaade02e5c52dc600: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t687;
    *(uint8_t*)0xaade02e5c52dc5d4 = t687;

    // 0xaade02e5c52dc602: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t688;
    *(uint8_t*)0xaade02e5c52dc5d4 = t688;

    // 0xaade02e5c52dc604: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t689;
    *(uint8_t*)0xaade02e5c52dc5d4 = t689;

    // 0xaade02e5c52dc606: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t690;
    *(uint8_t*)0xaade02e5c52dc5d4 = t690;

    // 0xaade02e5c52dc608: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t691;
    *(uint8_t*)0xaade02e5c52dc5d4 = t691;

    // 0xaade02e5c52dc60a: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t692;
    *(uint8_t*)0xaade02e5c52dc5d4 = t692;

    // 0xaade02e5c52dc60c: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t693;
    *(uint8_t*)0xaade02e5c52dc5d4 = t693;

    // 0xaade02e5c52dc60e: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t694;
    *(uint8_t*)0xaade02e5c52dc5d4 = t694;

    // 0xaade02e5c52dc610: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t695;
    *(uint8_t*)0xaade02e5c52dc5d4 = t695;

    // 0xaade02e5c52dc612: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t696;
    *(uint8_t*)0xaade02e5c52dc5d4 = t696;

    // 0xaade02e5c52dc614: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t697;
    *(uint8_t*)0xaade02e5c52dc5d4 = t697;

    // 0xaade02e5c52dc616: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t698;
    *(uint8_t*)0xaade02e5c52dc5d4 = t698;

    // 0xaade02e5c52dc618: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t699;
    *(uint8_t*)0xaade02e5c52dc5d4 = t699;

    // 0xaade02e5c52dc61a: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t700;
    *(uint8_t*)0xaade02e5c52dc5d4 = t700;

    // 0xaade02e5c52dc61c: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t701;
    *(uint8_t*)0xaade02e5c52dc5d4 = t701;

    // 0xaade02e5c52dc61e: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t702;
    *(uint8_t*)0xaade02e5c52dc5d4 = t702;

    // 0xaade02e5c52dc620: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t703;
    *(uint8_t*)0xaade02e5c52dc5d4 = t703;

    // 0xaade02e5c52dc622: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t704;
    *(uint8_t*)0xaade02e5c52dc5d4 = t704;

    // 0xaade02e5c52dc624: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t705;
    *(uint8_t*)0xaade02e5c52dc5d4 = t705;
```
