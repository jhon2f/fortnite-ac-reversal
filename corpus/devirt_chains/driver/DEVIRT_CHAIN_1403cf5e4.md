# Devirtualized pseudocode — chain driver_1403cf5e4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf5e4` |
| seed | `0x4d65dd269c83f174` |
| insns_emulated | `2919` |
| expected_insns | `2858` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140399a30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2595 |
| raw mem_writes | 2618 |
| stmts after lifting | 5213 |
| constant-only writes before fold | 2968 |
| constant-only writes after fold  | 2968 |
| byte-stores coalesced | 272 |
| stmts killed by DCE | 2259 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3129 ^ v3127)
    t2 = (v3131 * v3127)
    t3 = (v3142 >> 0x3c)
    t4 = (v3151 >> 0x20)
    t5 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
    t6 = (v3160 ^ v3138)
    t7 = (v3176 ^ v3174)
    t8 = (v3178 * v3174)
    t9 = (v3189 >> 0x3c)
   t10 = (v3198 >> 0x20)
   t11 = (v3200 >> (zext<64>(extract<7:0>(v3191)) & 0x3f))
   t12 = (v3167 * v3127)
   t13 = (v3207 ^ v3185)
   t14 = (v3218 * v3174)
   t15 = (v3225 ^ v3214)
   t16 = (v3238 ^ v3236)
   t17 = (v3242 * v3236)
   t18 = (v3253 >> 0x3c)
   t19 = (v3262 >> 0x20)
   t20 = (v3264 >> (zext<64>(extract<7:0>(v3255)) & 0x3f))
   t21 = (v3278 + v3229)
   t22 = (v3271 ^ v3249)
   t23 = (v3288 * v3236)
   t24 = (v3295 ^ v3214)
   t25 = (v3306 ^ v3299)
   t26 = (v3317 ^ v3315)
   t27 = (v3330 * v3315)
   t28 = (v3341 >> 0x3c)
   t29 = (v3350 >> 0x20)
   t30 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t31 = (v3359 ^ v3337)
   t32 = (v3366 * v3315)
   t33 = (v3373 ^ v3214)
   t34 = (v3384 ^ v3377)
   t35 = (v3386 | v3308)
   t36 = concat(0x0, ((v3405 == 1) ? 0x1 : 0x0))
   t37 = (v3411 ^ v3409)
   t38 = (v3413 * v3409)
   t39 = (v3424 >> 0x3c)
   t40 = (v3433 >> 0x20)
   t41 = (v3435 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t42 = (v3442 ^ v3420)
   t43 = (v3449 * v3409)
   t44 = (v3456 ^ v3214)
   t45 = concat(0x0, ((v3482 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3486)
   t47 = (v3487 * v3280)
   t48 = (v3792 - v3536)
   t49 = (v3794 + 0x420b3)
   t50 = (v3927 + v3536)
   t51 = (v3536 + v3810)
   t52 = (v3967 - v3959)
   t53 = (v4019 + v3969)
   t54 = (v4197 - v4189)
   t55 = (v4437 - v4189)
   t56 = (v4439 - v4220)
   t57 = (v4461 ^ v4459)
   t58 = (v4463 * v4459)
   t59 = (v4474 >> 0x3c)
   t60 = (v4483 >> 0x20)
   t61 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t62 = (v4499 + v4447)
   t63 = (v4513 + v4189)
   t64 = (v4534 - v4526)
   t65 = (v4492 ^ v4470)
   t66 = (v4544 * v4459)
   t67 = (v4557 ^ v4555)
   t68 = (v4559 * v4555)
   t69 = (v4570 >> 0x3c)
   t70 = (v4579 >> 0x20)
   t71 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t72 = (v4588 ^ v4566)
   t73 = (v4595 * v4555)
   t74 = (v4551 ^ v4602)
   t75 = (v4615 ^ v4613)
   t76 = (v4617 * v4613)
   t77 = (v4628 >> 0x3c)
   t78 = (v4637 >> 0x20)
   t79 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
   t80 = (v4653 ^ v4606)
   t81 = (v4646 ^ v4624)
   t82 = (v4662 * v4613)
   t83 = (v4669 ^ v4602)
   t84 = (v4680 ^ v4673)
   t85 = (v4682 | v4655)
   t86 = concat(0x2ebdcf, ((v4724 == 1) ? 0x1 : 0x0))
   t87 = (v4730 ^ v4728)
   t88 = (v4743 * v4728)
   t89 = (v4754 >> 0x3c)
   t90 = (v4763 >> 0x20)
   t91 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t92 = (v4772 ^ v4750)
   t93 = (v4786 * v4728)
   t94 = (v4793 ^ v4602)
   t95 = concat(0x0, ((v4812 == 1) ? 0x1 : 0x0))
   t96 = (v4457 ^ v4840)
   t97 = (v4842 * v4840)
   t98 = (v4853 >> 0x3c)
   t99 = (v4862 >> 0x20)
  t100 = (v4864 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
  t101 = (v4871 ^ v4849)
  t102 = (v4878 * v4840)
  t103 = (v4885 ^ v4602)
  t104 = (v4907 - v4189)
  t105 = (v4909 - v4220)
  t106 = (v4941 + v4933)
  t107 = (v3810 + v3940)
  t108 = (v4959 + v4513)
  t109 = (v4975 + v4987)
  t110 = zext<?>(v5022)
  t111 = zext<?>(v5025)
  t112 = zext<?>(v5033)
  t113 = zext<?>(v5036)
  t114 = zext<?>(v5044)
  t115 = zext<?>(v5053)
  t116 = zext<?>(v5056)
  t117 = zext<?>(v5064)
  t118 = zext<?>(v5073)
  t119 = zext<?>(v5076)
  t120 = zext<?>(v5085)
  t121 = (v5093 >> 0x1e)
  t122 = zext<?>(v5102)
  t123 = zext<?>(v5105)
  t124 = (v5113 >> 0x1d)
  t125 = zext<?>(v5122)
  t126 = concat(0x0, (((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5155)
  t128 = zext<?>(v5166)
  t129 = zext<?>(v5175)
  t130 = (v5176 << 0x1e)
  t131 = (v5186 | v5086)
  t132 = zext<?>(v5200)
  t133 = zext<?>(v5208)
  t134 = (v5216 >> 0x3c)
  t135 = (v5225 >> 0x3b)
  t136 = concat(extract<63:8>(v5227), (extract<7:0>(v5227) & 0xa))
  t137 = zext<?>(v5241)
  t138 = zext<?>(v5250)
  t139 = concat(0x3fffff, ((v5264 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v5201), (((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v5201), ((((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0) | ((((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0))))
  t143 = concat(extract<63:8>(v5201), (((((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0) | ((((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5227) & 0xa)))
  t144 = concat(extract<63:8>(v5218), (extract<7:0>(v5218) + zext<?>(v5337)))
  t145 = (v5351 & v5193)
  t146 = concat(extract<63:8>(v5218), ((extract<7:0>(v5218) + zext<?>(v5337)) - (((((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0) | ((((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5227) & 0xa))))
  t147 = concat(extract<63:8>(v5218), (((extract<7:0>(v5218) + zext<?>(v5337)) - (((((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0) | ((((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5227) & 0xa))) + 0xd))
  t148 = zext<?>(v5377)
  t149 = (v5378 << 0x3c)
  t150 = (v5353 | v5380)
  t151 = concat(extract<63:8>(v5380), 0x0)
  t152 = concat(extract<63:8>(v5387), 0x1)
  t153 = (v5287 - v5394)
  t154 = (v5507 - v5489)
  t155 = (v5514 - v5501)
  t156 = (v5541 + v5533)
  t157 = (v5491 - v5501)
  t158 = (v5501 + v5489)
  t159 = (v5620 - v5612)
  t160 = (v5630 + v5622)
  t161 = concat(extract<63:8>(v5622), 0x1)
  t162 = concat(extract<63:8>(v5622), 0x7b)
  t163 = (v5642 + v5688)
  t164 = (v5709 - v5702)
  t165 = (v5719 + v5711)
  t166 = concat(extract<63:8>(v5595), 0x1)
  t167 = concat(extract<63:8>(v5595), 0x0)
  t168 = (v5882 ^ v5018)
  t169 = (v5302 - v5890)
  t170 = (v5905 + v5890)
  t171 = (v5018 - v6119)
  t172 = (v6129 + v6119)
  t173 = (v6159 - v6161)
  t174 = (v6185 + v6161)
  t175 = (v6000 + v4889)
  t176 = (v6242 - v6020)
  t177 = (v6266 + v6258)
  t178 = (v6337 + v3940)
  t179 = (v6510 + v4997)
  t180 = (v7913 - v7867)
  t181 = (v7931 + v7923)
  t182 = (v10068 ^ v10064)
  t183 = (v10070 * v10064)
  t184 = (v10081 >> 0x3c)
  t185 = (v10090 >> 0x20)
  t186 = (v10092 >> (zext<64>(extract<7:0>(v10083)) & 0x3f))
  t187 = (v10099 ^ v10077)
  t188 = (v10115 ^ v10113)
  t189 = (v10117 * v10113)
  t190 = (v10128 >> 0x3c)
  t191 = (v10137 >> 0x20)
  t192 = (v10139 >> (zext<64>(extract<7:0>(v10130)) & 0x3f))
  t193 = (v10106 * v10064)
  t194 = (v10146 ^ v10124)
  t195 = (v10157 * v10113)
  t196 = (v10164 ^ v10153)
  t197 = (v10177 ^ v10175)
  t198 = (v10179 * v10175)
  t199 = (v10190 >> 0x3c)
  t200 = (v10199 >> 0x20)
  t201 = (v10201 >> (zext<64>(extract<7:0>(v10192)) & 0x3f))
  t202 = (v10215 ^ v10168)
  t203 = (v10208 ^ v10186)
  t204 = (v10224 * v10175)
  t205 = (v10231 ^ v10153)
  t206 = (v10242 ^ v10235)
  t207 = (v10244 | v10217)
  t208 = concat(0x6c1c580d52915c, ((v10302 == 1) ? 0x1 : 0x0))
  t209 = (v10308 ^ v10306)
  t210 = (v10312 * v10306)
  t211 = (v10323 >> 0x3c)
  t212 = (v10332 >> 0x20)
  t213 = (v10334 >> (zext<64>(extract<7:0>(v10325)) & 0x3f))
  t214 = (v10341 ^ v10319)
  t215 = (v10348 * v10306)
  t216 = (v10355 ^ v10153)
  t217 = concat(0x0, ((v10388 == 1) ? 0x1 : 0x0))
  t218 = (v10396 ^ v10394)
  t219 = (v10398 * v10394)
  t220 = (v10409 >> 0x3c)
  t221 = (v10418 >> 0x20)
  t222 = (v10420 >> (zext<64>(extract<7:0>(v10411)) & 0x3f))
  t223 = (v10427 ^ v10405)
  t224 = (v10456 * v10394)
  t225 = (v10463 ^ v10153)
  t226 = (v10553 + v10503)
  t227 = (v11345 + v11337)
  t228 = zext<?>(v11386)
  t229 = zext<?>(v11389)
  t230 = zext<?>(v11399)
  t231 = zext<?>(v11402)
  t232 = zext<?>(v11410)
  t233 = zext<?>(v11419)
  t234 = zext<?>(v11428)
  t235 = zext<?>(v11436)
  t236 = zext<?>(v11445)
  t237 = zext<?>(v11454)
  t238 = zext<?>(v11463)
  t239 = (v11471 >> 0x16)
  t240 = zext<?>(v11480)
  t241 = zext<?>(v11483)
  t242 = (v11491 >> 0x15)
  t243 = zext<?>(v11502)
  t244 = concat(0x0, (((~(v11519) & ~(v11523)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v11535)
  t246 = zext<?>(v11546)
  t247 = zext<?>(v11555)
  t248 = (v11556 << 0x16)
  t249 = (v11464 | v11566)
  t250 = zext<?>(v11580)
  t251 = zext<?>(v11588)
  t252 = (v11596 >> 0x2c)
  t253 = (v11605 >> 0x2b)
  t254 = zext<?>(v11614)
  t255 = concat(0x0, (((~(v11631) & ~(v11635)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v11639)
  t257 = zext<?>(v11647)
  t258 = concat(0x0, ((v11668 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v11672)
  t260 = zext<?>(v11680)
  t261 = zext<?>(v11688)
  t262 = zext<?>(v11704)
  t263 = zext<?>(v11713)
  t264 = (v11722 & v11573)
  t265 = zext<?>(v11731)
  t266 = (v11732 << 0x2c)
  t267 = (v11724 | v11740)
  t268 = (v11796 - v11747)
  t269 = (v11747 + v11806)
  t270 = -(v11810)
  t271 = (v11798 - v11915)
  t272 = (v11985 ^ v6886)
  t273 = (v12000 - v11493)
  t274 = (v12016 - v11493)
  t275 = zext<?>(v12204)
  t276 = zext<?>(v12384)
  t277 = zext<?>(v12392)
  t278 = zext<?>(v12423)
  t279 = zext<?>(v12426)
  t280 = zext<?>(v12434)
  t281 = (v12483 >> 0x1c)
  t282 = zext<?>(v12503)
  t283 = zext<?>(v12506)
  t284 = zext<?>(v12516)
  t285 = zext<?>(v12524)
  t286 = concat(0x0, (((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0))
  t287 = (v12382 >> 0x38)
  t288 = zext<?>(v12585)
  t289 = concat(0x0, extract<7:0>(v12571))
  t290 = concat(extract<63:8>(v12586), 0x0)
  t291 = zext<?>(v12603)
  t292 = zext<?>(v12618)
  t293 = (v12612 << 0x1c)
  t294 = zext<?>(v12642)
  t295 = concat(extract<63:8>(v12507), 0x0)
  t296 = concat(extract<63:8>(v12643), (((~(v12701) & ~(v12705)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v12709)
  t298 = zext<?>(v12718)
  t299 = concat(extract<63:8>(v12619), ((v12732 == 1) ? 0x1 : 0x0))
  t300 = concat(0x0, ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0)))
  t301 = concat(extract<63:8>(v12643), ((((~(v12701) & ~(v12705)) == 1) ? 0x1 : 0x0) | ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0))))
  t302 = concat(0x0, -(((((~(v12701) & ~(v12705)) == 1) ? 0x1 : 0x0) | ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0)))))
  t303 = zext<?>(v12759)
  t304 = (v12760 << 0x38)
  t305 = (v12633 & v12769)
  t306 = (v12771 - v6821)
  t307 = (v12778 + v12762)
  t308 = concat(0x0, (((~(v12809) & ~(v12813)) == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v12823)
  t310 = (v12824 << 0x1c)
  t311 = zext<?>(v12850)
  t312 = zext<?>(v12858)
  t313 = zext<?>(v12867)
  t314 = concat(extract<63:8>(v12619), (((~(v12877) & ~(v12881)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v12904)
  t316 = concat(extract<63:8>(v12905), ((v12918 == 1) ? 0x1 : 0x0))
  t317 = concat(0x0, ((((~(v12809) & ~(v12813)) == 1) ? 0x1 : 0x0) & ((v12918 == 1) ? 0x1 : 0x0)))
  t318 = concat(0x0, (((((~(v12809) & ~(v12813)) == 1) ? 0x1 : 0x0) & ((v12918 == 1) ? 0x1 : 0x0)) | (((~(v12877) & ~(v12881)) == 1) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v12619), (((~(v12946) & ~(v12950)) == 1) ? 0x1 : 0x0))
  t320 = concat(extract<63:8>(v12619), ((((~(v12946) & ~(v12950)) == 1) ? 0x1 : 0x0) | ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0))))
  t321 = (v12841 & v13039)
  t322 = concat(0x0, ((((((~(v12809) & ~(v12813)) == 1) ? 0x1 : 0x0) & ((v12918 == 1) ? 0x1 : 0x0)) | (((~(v12877) & ~(v12881)) == 1) ? 0x1 : 0x0)) - ((((~(v12946) & ~(v12950)) == 1) ? 0x1 : 0x0) | ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0)))))
  t323 = zext<?>(v13057)
  t324 = (v13058 << 0x38)
  t325 = (v13041 - v13067)
  t326 = (v13069 + v13060)
  t327 = zext<?>(v13207)
  t328 = zext<?>(v13210)
  t329 = zext<?>(v13218)
  t330 = zext<?>(v13226)
  t331 = zext<?>(v13229)
  t332 = zext<?>(v13237)
  t333 = zext<?>(v13240)
  t334 = zext<?>(v13243)
  t335 = zext<?>(v13252)
  t336 = zext<?>(v13262)
  t337 = zext<?>(v13270)
  t338 = concat(0x0, (((~(v13289) & ~(v13293)) == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v13316)
  t340 = zext<?>(v13336)
  t341 = zext<?>(v13344)
  t342 = (v13423 - v13421)
  t343 = (v13460 + v13421)
  t344 = (v13593 + v13585)
  t345 = (v13603 - v13345)
  t346 = (v13345 + v13615)
  t347 = -(v13619)
  t348 = (v13605 - v13615)
  t349 = (v13752 + v10476)
  t350 = (v13924 + v12954)
  t351 = (v13926 + v13916)
  t352 = zext<?>(v14040)
  t353 = zext<?>(v14191)
  t354 = zext<?>(v14252)
  t355 = zext<?>(v14313)
  t356 = zext<?>(v14644)
  t357 = zext<?>(v14735)
  t358 = (v14788 + v14786)
  t359 = (v14809 + v14786)
  t360 = (v14790 + 0x140003dc3)
  t361 = (v14838 + v14830)
  t362 = (v14876 ^ v14874)
  t363 = concat(extract<63:8>(v13956), (((~(v14889) & ~(v14893)) == 1) ? 0x1 : 0x0))
  t364 = concat(0x94e096606f0559, ((v14919 == 1) ? 0x1 : 0x0))
  t365 = concat(0x94e096606f0559, (((v14919 == 1) ? 0x1 : 0x0) | (((~(v14889) & ~(v14893)) == 1) ? 0x1 : 0x0)))
  t366 = zext<?>(v14939)
  t367 = (v14878 + 0x7fff001ff000)
  t368 = (v14950 - v14942)
  t369 = (v14960 + v14952)
  t370 = (v14962 * v14940)
  t371 = (v14970 + v14942)
  t372 = concat(0x0, (((~(v15787) & ~(v15791)) == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v16006)
  t374 = zext<?>(v16009)
  t375 = (v16051 * v16010)
  t376 = -(v16059)
  t377 = (v16296 + v16470)
  t378 = concat(0xae23376245a544, (((~(v14905) & ~(v14909)) == 1) ? 0x1 : 0x0))
  t379 = concat(extract<63:8>(v16490), (extract<7:0>(v16490) & (((~(v14905) & ~(v14909)) == 1) ? 0x1 : 0x0)))
  t380 = (v16509 + v16501)
  t381 = zext<?>(v16520)
  t382 = (v16511 * v16521)
  t383 = (v16768 - v16760)
  t384 = (v16770 - v16538)
  t385 = (v16797 + v16789)
  t386 = (v16824 - v16811)
  t387 = (v16876 + v16826)
  t388 = concat(extract<63:8>(v16826), (((~(v14889) & ~(v14893)) == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v17033)
  t390 = concat(extract<63:8>(v17034), ((((~(v14889) & ~(v14893)) == 1) ? 0x1 : 0x0) & v15782))
  t391 = zext<?>(v17044)
  t392 = (v16878 * v17045)
  t393 = concat(extract<63:8>(v17034), 0x0)
  t394 = (v17264 + v16501)
  t395 = (v17271 - v16538)
  t396 = (v17287 - v17058)
  t397 = (v17303 + v17295)
  t398 = (v16760 + v15746)
  t399 = (v17313 + v16811)
  t400 = (v17321 + v17058)
  t401 = (v17337 + v17329)
  t402 = (v17183 + v17351)
  t403 = concat(0x6ced658cd544ac, ((v17384 == 1) ? 0x1 : 0x0))
  t404 = (v17392 ^ v17380)
  t405 = (v17155 - v17394)
  t406 = (v17409 + v17401)
  t407 = concat(extract<63:8>(v17329), ((v14919 == 1) ? 0x1 : 0x0))
  t408 = concat(0x0, (0x1 | ((v14919 == 1) ? 0x1 : 0x0)))
  t409 = concat(0x0, ((0x1 | ((v14919 == 1) ? 0x1 : 0x0)) | 0x1))
  t410 = zext<?>(v17464)
  t411 = concat(extract<63:8>(v17465), (extract<7:0>(v17380) ^ 0x1))
  t412 = zext<?>(v17475)
  t413 = concat(extract<63:8>(v17478), (v17474 | ((v14919 == 1) ? 0x1 : 0x0)))
  t414 = concat(0x0, (((0x1 | ((v14919 == 1) ? 0x1 : 0x0)) | 0x1) & (v17474 | ((v14919 == 1) ? 0x1 : 0x0))))
  t415 = zext<?>(v17506)
  t416 = (v17507 | v17498)
  t417 = (v17509 * v17411)
  t418 = (v17520 + v17394)
  t419 = (v17522 + v17516)
  t420 = concat(extract<63:8>(v17538), (v17043 | ((v14919 == 1) ? 0x1 : 0x0)))
  t421 = zext<?>(v17548)
  t422 = (v17434 | v17551)
  t423 = (v17565 * v17558)
  t424 = (v17571 + v17567)
  t425 = zext<?>(v17587)
  t426 = (v17597 | v17551)
  t427 = (v17613 * v17604)
  t428 = (v17621 + v17611)
  t429 = concat(extract<63:8>(v17476), (v17474 | ((v17384 == 1) ? 0x1 : 0x0)))
  t430 = concat(extract<63:8>(v17351), 0x1)
  t431 = concat(extract<63:8>(v17351), (0x1 | ((v17384 == 1) ? 0x1 : 0x0)))
  t432 = concat(extract<63:8>(v17351), ((0x1 | ((v17384 == 1) ? 0x1 : 0x0)) & (v17474 | ((v17384 == 1) ? 0x1 : 0x0))))
  t433 = (v17498 | v17732)
  t434 = zext<?>(v17742)
  t435 = (v17745 | v17734)
  t436 = (v17752 * v17648)
  t437 = (v17824 + v17816)
  t438 = (v17808 * v17496)
  t439 = (v17826 + v17834)
  t440 = (v17866 * v17859)
  t441 = (v17874 * v17859)
  t442 = (v17886 + v17882)
  t443 = (v17888 * v17732)
  t444 = (v17882 - v17896)
  t445 = (v17908 + v17900)
  t446 = (v17930 + v17922)
  t447 = (v17932 * v17496)
  t448 = (v17922 - v17940)
  t449 = (v17954 + v17952)
  t450 = (v17896 + v17868)
  t451 = (v17976 + v17940)
  t452 = (v18000 + v17992)
  t453 = (v18002 + v17359)
  t454 = extract<63:56>(v2048)
  t455 = extract<55:48>(v2048)
  t456 = extract<47:40>(v2048)
  t457 = extract<39:32>(v2048)
  t458 = extract<31:24>(v2048)
  t459 = extract<23:16>(v2048)
  t460 = extract<15:8>(v2048)
  t461 = extract<63:56>(v2050)
  t462 = extract<55:48>(v2050)
  t463 = extract<47:40>(v2050)
  t464 = extract<39:32>(v2050)
  t465 = extract<31:24>(v2050)
  t466 = extract<23:16>(v2050)
  t467 = extract<15:8>(v2050)
  t468 = extract<63:56>(v2054)
  t469 = extract<55:48>(v2054)
  t470 = extract<47:40>(v2054)
  t471 = extract<39:32>(v2054)
  t472 = extract<31:24>(v2054)
  t473 = extract<23:16>(v2054)
  t474 = extract<15:8>(v2054)
  t475 = extract<63:56>(v2058)
  t476 = extract<55:48>(v2058)
  t477 = extract<47:40>(v2058)
  t478 = extract<39:32>(v2058)
  t479 = extract<31:24>(v2058)
  t480 = extract<23:16>(v2058)
  t481 = extract<15:8>(v2058)
  t482 = extract<63:56>(v2056)
  t483 = extract<55:48>(v2056)
  t484 = extract<47:40>(v2056)
  t485 = extract<39:32>(v2056)
  t486 = extract<31:24>(v2056)
  t487 = extract<23:16>(v2056)
  t488 = extract<15:8>(v2056)
  t489 = extract<63:56>(v2051)
  t490 = extract<55:48>(v2051)
  t491 = extract<47:40>(v2051)
  t492 = extract<39:32>(v2051)
  t493 = extract<31:24>(v2051)
  t494 = extract<23:16>(v2051)
  t495 = extract<15:8>(v2051)
  t496 = extract<63:56>(v2053)
  t497 = extract<55:48>(v2053)
  t498 = extract<47:40>(v2053)
  t499 = extract<39:32>(v2053)
  t500 = extract<31:24>(v2053)
  t501 = extract<23:16>(v2053)
  t502 = extract<15:8>(v2053)
  t503 = extract<63:56>(v2055)
  t504 = extract<55:48>(v2055)
  t505 = extract<47:40>(v2055)
  t506 = extract<39:32>(v2055)
  t507 = extract<31:24>(v2055)
  t508 = extract<23:16>(v2055)
  t509 = extract<15:8>(v2055)
  t510 = extract<63:56>(v2057)
  t511 = extract<55:48>(v2057)
  t512 = extract<47:40>(v2057)
  t513 = extract<39:32>(v2057)
  t514 = extract<31:24>(v2057)
  t515 = extract<23:16>(v2057)
  t516 = extract<15:8>(v2057)
  t517 = extract<63:56>(v2403)
  t518 = extract<55:48>(v2403)
  t519 = extract<47:40>(v2403)
  t520 = extract<39:32>(v2403)
  t521 = extract<31:24>(v2403)
  t522 = extract<23:16>(v2403)
  t523 = extract<15:8>(v2403)
  t524 = extract<63:56>(v2059)
  t525 = extract<55:48>(v2059)
  t526 = extract<47:40>(v2059)
  t527 = extract<39:32>(v2059)
  t528 = extract<31:24>(v2059)
  t529 = extract<23:16>(v2059)
  t530 = extract<15:8>(v2059)
  t531 = extract<63:56>(v2049)
  t532 = extract<55:48>(v2049)
  t533 = extract<47:40>(v2049)
  t534 = extract<39:32>(v2049)
  t535 = extract<31:24>(v2049)
  t536 = extract<23:16>(v2049)
  t537 = extract<15:8>(v2049)
  t538 = extract<63:56>(v3240)
  t539 = extract<55:48>(v3240)
  t540 = extract<47:40>(v3240)
  t541 = extract<39:32>(v3240)
  t542 = extract<31:24>(v3240)
  t543 = extract<23:16>(v3240)
  t544 = extract<15:8>(v3240)
  t545 = (v3460 - v3467)
  t546 = (extract<31:0>(v3484) & extract<31:0>(v3407))
  t547 = extract<63:56>(v3940)
  t548 = extract<55:48>(v3940)
  t549 = extract<47:40>(v3940)
  t550 = extract<39:32>(v3940)
  t551 = extract<31:24>(v3940)
  t552 = extract<23:16>(v3940)
  t553 = extract<15:8>(v3940)
  t554 = extract<63:56>(v4513)
  t555 = extract<55:48>(v4513)
  t556 = extract<47:40>(v4513)
  t557 = extract<39:32>(v4513)
  t558 = extract<31:24>(v4513)
  t559 = extract<23:16>(v4513)
  t560 = extract<15:8>(v4513)
  t561 = extract<63:56>(v4457)
  t562 = extract<55:48>(v4457)
  t563 = extract<47:40>(v4457)
  t564 = extract<39:32>(v4457)
  t565 = extract<31:24>(v4457)
  t566 = extract<23:16>(v4457)
  t567 = extract<15:8>(v4457)
  t568 = (v4797 - v4804)
  t569 = extract<63:56>(v4889)
  t570 = extract<55:48>(v4889)
  t571 = extract<47:40>(v4889)
  t572 = extract<39:32>(v4889)
  t573 = extract<31:24>(v4889)
  t574 = extract<23:16>(v4889)
  t575 = extract<15:8>(v4889)
  t576 = extract<63:56>(v4997)
  t577 = extract<55:48>(v4997)
  t578 = extract<47:40>(v4997)
  t579 = extract<39:32>(v4997)
  t580 = extract<31:24>(v4997)
  t581 = extract<23:16>(v4997)
  t582 = extract<15:8>(v4997)
  t583 = extract<31:0>(v5018)
  t584 = (v5022 & 0x3fffffff)
  t585 = (v5033 & 0x174bd737)
  t586 = (v5036 + v5036)
  t587 = extract<31:0>((0x374bd737 + v5018))
  t588 = (v5053 & 0x3fffffff)
  t589 = -(v5044)
  t590 = extract<31:0>((v5018 + v5065))
  t591 = (v5073 + 0x374bd737)
  t592 = (v5076 & 0x3fffffff)
  t593 = extract<31:0>(v5095)
  t594 = (v5102 & 0x3fffffff)
  t595 = (extract<31:0>(v5115) & 0x1d86ac39)
  t596 = (v5085 - v5056)
  t597 = (v5056 - v5025)
  t598 = ((extract<31:0>(v5095) + 0xec3561c) + zext<?>(v5149))
  t599 = (v5155 - v5122)
  t600 = (v5166 - extract<31:0>(v5145))
  t601 = (v5175 & 0x3fffffff)
  t602 = (v5155 & 0x3fffffff)
  t603 = (v5122 + extract<31:0>(v5145))
  t604 = -(v5241)
  t605 = (v5250 & 0x3fffffff)
  t606 = (v5200 - v5208)
  t607 = extract<63:56>(v5289)
  t608 = extract<55:48>(v5289)
  t609 = extract<47:40>(v5289)
  t610 = extract<39:32>(v5289)
  t611 = extract<31:24>(v5289)
  t612 = extract<23:16>(v5289)
  t613 = extract<15:8>(v5289)
  t614 = (v5208 - v5105)
  t615 = (((extract<7:0>(v5218) + zext<?>(v5337)) - (((((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0) | ((((~(v5139) & ~(v5143)) == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5227) & 0xa))) + 0xd)
  t616 = zext<?>(v5376)
  t617 = extract<63:56>(v5489)
  t618 = extract<55:48>(v5489)
  t619 = extract<47:40>(v5489)
  t620 = extract<39:32>(v5489)
  t621 = extract<31:24>(v5489)
  t622 = extract<23:16>(v5489)
  t623 = extract<15:8>(v5489)
  t624 = extract<63:56>(v5776)
  t625 = extract<55:48>(v5776)
  t626 = extract<47:40>(v5776)
  t627 = extract<39:32>(v5776)
  t628 = extract<31:24>(v5776)
  t629 = extract<23:16>(v5776)
  t630 = extract<15:8>(v5776)
  t631 = extract<63:56>(v5595)
  t632 = extract<55:48>(v5595)
  t633 = extract<47:40>(v5595)
  t634 = extract<39:32>(v5595)
  t635 = extract<31:24>(v5595)
  t636 = extract<23:16>(v5595)
  t637 = extract<15:8>(v5595)
  t638 = extract<63:56>(v5692)
  t639 = extract<55:48>(v5692)
  t640 = extract<47:40>(v5692)
  t641 = extract<39:32>(v5692)
  t642 = extract<31:24>(v5692)
  t643 = extract<23:16>(v5692)
  t644 = extract<15:8>(v5692)
  t645 = extract<63:56>(v5909)
  t646 = extract<55:48>(v5909)
  t647 = extract<47:40>(v5909)
  t648 = extract<39:32>(v5909)
  t649 = extract<31:24>(v5909)
  t650 = extract<23:16>(v5909)
  t651 = extract<15:8>(v5909)
  t652 = extract<63:56>(v6133)
  t653 = extract<55:48>(v6133)
  t654 = extract<47:40>(v6133)
  t655 = extract<39:32>(v6133)
  t656 = extract<31:24>(v6133)
  t657 = extract<23:16>(v6133)
  t658 = extract<15:8>(v6133)
  t659 = extract<63:56>(v6189)
  t660 = extract<55:48>(v6189)
  t661 = extract<47:40>(v6189)
  t662 = extract<39:32>(v6189)
  t663 = extract<31:24>(v6189)
  t664 = extract<23:16>(v6189)
  t665 = extract<15:8>(v6189)
  t666 = extract<63:56>(v6345)
  t667 = extract<55:48>(v6345)
  t668 = extract<47:40>(v6345)
  t669 = extract<39:32>(v6345)
  t670 = extract<31:24>(v6345)
  t671 = extract<23:16>(v6345)
  t672 = extract<15:8>(v6345)
  t673 = extract<63:56>(v6536)
  t674 = extract<55:48>(v6536)
  t675 = extract<47:40>(v6536)
  t676 = extract<39:32>(v6536)
  t677 = extract<31:24>(v6536)
  t678 = extract<23:16>(v6536)
  t679 = extract<15:8>(v6536)
  t680 = extract<63:56>(v6563)
  t681 = extract<55:48>(v6563)
  t682 = extract<47:40>(v6563)
  t683 = extract<39:32>(v6563)
  t684 = extract<31:24>(v6563)
  t685 = extract<23:16>(v6563)
  t686 = extract<15:8>(v6563)
  t687 = extract<63:56>(v6754)
  t688 = extract<55:48>(v6754)
  t689 = extract<47:40>(v6754)
  t690 = extract<39:32>(v6754)
  t691 = extract<31:24>(v6754)
  t692 = extract<23:16>(v6754)
  t693 = extract<15:8>(v6754)
  t694 = extract<63:56>(v6767)
  t695 = extract<55:48>(v6767)
  t696 = extract<47:40>(v6767)
  t697 = extract<39:32>(v6767)
  t698 = extract<31:24>(v6767)
  t699 = extract<23:16>(v6767)
  t700 = extract<15:8>(v6767)
  t701 = extract<63:56>(v6793)
  t702 = extract<55:48>(v6793)
  t703 = extract<47:40>(v6793)
  t704 = extract<39:32>(v6793)
  t705 = extract<31:24>(v6793)
  t706 = extract<23:16>(v6793)
  t707 = extract<15:8>(v6793)
  t708 = extract<63:56>(v6821)
  t709 = extract<55:48>(v6821)
  t710 = extract<47:40>(v6821)
  t711 = extract<39:32>(v6821)
  t712 = extract<31:24>(v6821)
  t713 = extract<23:16>(v6821)
  t714 = extract<15:8>(v6821)
  t715 = extract<63:56>(v6847)
  t716 = extract<55:48>(v6847)
  t717 = extract<47:40>(v6847)
  t718 = extract<39:32>(v6847)
  t719 = extract<31:24>(v6847)
  t720 = extract<23:16>(v6847)
  t721 = extract<15:8>(v6847)
  t722 = extract<63:56>(v6860)
  t723 = extract<55:48>(v6860)
  t724 = extract<47:40>(v6860)
  t725 = extract<39:32>(v6860)
  t726 = extract<31:24>(v6860)
  t727 = extract<23:16>(v6860)
  t728 = extract<15:8>(v6860)
  t729 = extract<63:56>(v6873)
  t730 = extract<55:48>(v6873)
  t731 = extract<47:40>(v6873)
  t732 = extract<39:32>(v6873)
  t733 = extract<31:24>(v6873)
  t734 = extract<23:16>(v6873)
  t735 = extract<15:8>(v6873)
  t736 = extract<63:56>(v6886)
  t737 = extract<55:48>(v6886)
  t738 = extract<47:40>(v6886)
  t739 = extract<39:32>(v6886)
  t740 = extract<31:24>(v6886)
  t741 = extract<23:16>(v6886)
  t742 = extract<15:8>(v6886)
  t743 = extract<63:56>(v6899)
  t744 = extract<55:48>(v6899)
  t745 = extract<47:40>(v6899)
  t746 = extract<39:32>(v6899)
  t747 = extract<31:24>(v6899)
  t748 = extract<23:16>(v6899)
  t749 = extract<15:8>(v6899)
  t750 = extract<31:24>(v8625)
  t751 = extract<23:16>(v8625)
  t752 = extract<15:8>(v8625)
  t753 = extract<31:0>(v8625)
  t754 = (v10366 - v10373)
  t755 = extract<63:56>(v10476)
  t756 = extract<55:48>(v10476)
  t757 = extract<47:40>(v10476)
  t758 = extract<39:32>(v10476)
  t759 = extract<31:24>(v10476)
  t760 = extract<23:16>(v10476)
  t761 = extract<15:8>(v10476)
  t762 = extract<63:56>(v11363)
  t763 = extract<55:48>(v11363)
  t764 = extract<47:40>(v11363)
  t765 = extract<39:32>(v11363)
  t766 = extract<31:24>(v11363)
  t767 = extract<23:16>(v11363)
  t768 = extract<15:8>(v11363)
  t769 = extract<31:0>(v11384)
  t770 = (v11386 & 0x3fffff)
  t771 = (v11399 & 0x1d7f85)
  t772 = (v11402 + v11402)
  t773 = (0x1d7f85 + extract<31:0>(v11384))
  t774 = (v11419 & 0x3fffff)
  t775 = -(v11410)
  t776 = (v11436 + extract<31:0>(v11384))
  t777 = (v11445 + 0x1d7f85)
  t778 = (v11454 & 0x3fffff)
  t779 = extract<31:0>(v11473)
  t780 = (v11480 & 0x3fffff)
  t781 = (extract<31:0>(v11495) & 0x2899a6)
  t782 = (v11463 - v11428)
  t783 = (v11428 - v11389)
  t784 = ((extract<31:0>(v11473) + 0x144cd3) + zext<?>(v11529))
  t785 = (v11535 - v11502)
  t786 = (v11546 - extract<31:0>(v11525))
  t787 = (v11555 & 0x3fffff)
  t788 = (v11535 & 0x3fffff)
  t789 = (extract<31:0>(v11607) & 0xa4f86)
  t790 = (v11580 - v11588)
  t791 = (v11502 | extract<31:0>(v11525))
  t792 = -(v11639)
  t793 = (v11647 & 0x3fffff)
  t794 = (extract<31:0>(v11670) & extract<31:0>(v11525))
  t795 = (v11672 | extract<31:0>(v11637))
  t796 = (v11680 | v11614)
  t797 = (v11588 - v11483)
  t798 = (extract<31:0>(v11598) + zext<?>(v11698))
  t799 = (v11704 - v11688)
  t800 = (v11713 + 0xd27c3)
  t801 = extract<63:56>(v11955)
  t802 = extract<55:48>(v11955)
  t803 = extract<47:40>(v11955)
  t804 = extract<39:32>(v11955)
  t805 = extract<31:24>(v11955)
  t806 = extract<23:16>(v11955)
  t807 = extract<15:8>(v11955)
  t808 = extract<31:0>(v6821)
  t809 = extract<31:0>(v12382)
  t810 = (v12423 & 0xfffffff)
  t811 = (v12392 & 0xfffffff)
  t812 = extract<31:24>(v12434)
  t813 = extract<23:16>(v12434)
  t814 = extract<15:8>(v12434)
  t815 = extract<7:0>(v12434)
  t816 = extract<63:56>(v12485)
  t817 = extract<55:48>(v12485)
  t818 = extract<47:40>(v12485)
  t819 = extract<39:32>(v12485)
  t820 = extract<31:24>(v12485)
  t821 = extract<23:16>(v12485)
  t822 = extract<15:8>(v12485)
  t823 = extract<31:0>(v12485)
  t824 = (v12503 & 0xfffffff)
  t825 = -(v12434)
  t826 = extract<31:0>(v12571)
  t827 = -(extract<31:0>(v12569))
  t828 = (v12603 & 0xfffffff)
  t829 = (v12524 & 0xfffffff)
  t830 = (v12618 - v12642)
  t831 = (v12516 + extract<31:0>(v12569))
  t832 = -(v12709)
  t833 = (v12718 & 0xfffffff)
  t834 = -(((((~(v12701) & ~(v12705)) == 1) ? 0x1 : 0x0) | ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0))))
  t835 = zext<?>(v12758)
  t836 = (v12603 + extract<31:0>(v12821))
  t837 = (v12823 & 0xfffffff)
  t838 = (v12524 + extract<31:0>(v12821))
  t839 = (v12858 & 0xfffffff)
  t840 = -(v12867)
  t841 = (extract<31:0>(v12902) + extract<31:0>(v12821))
  t842 = (v12904 & 0xfffffff)
  t843 = (v12850 - v12867)
  t844 = extract<63:56>(v12954)
  t845 = extract<55:48>(v12954)
  t846 = extract<47:40>(v12954)
  t847 = extract<39:32>(v12954)
  t848 = extract<31:24>(v12954)
  t849 = extract<23:16>(v12954)
  t850 = extract<15:8>(v12954)
  t851 = extract<63:56>(v12967)
  t852 = extract<55:48>(v12967)
  t853 = extract<47:40>(v12967)
  t854 = extract<39:32>(v12967)
  t855 = extract<31:24>(v12967)
  t856 = extract<23:16>(v12967)
  t857 = extract<15:8>(v12967)
  t858 = extract<63:56>(v12060)
  t859 = extract<55:48>(v12060)
  t860 = extract<47:40>(v12060)
  t861 = extract<39:32>(v12060)
  t862 = extract<31:24>(v12060)
  t863 = extract<23:16>(v12060)
  t864 = extract<15:8>(v12060)
  t865 = ((((((~(v12809) & ~(v12813)) == 1) ? 0x1 : 0x0) & ((v12918 == 1) ? 0x1 : 0x0)) | (((~(v12877) & ~(v12881)) == 1) ? 0x1 : 0x0)) - ((((~(v12946) & ~(v12950)) == 1) ? 0x1 : 0x0) | ((((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0) & ((v12732 == 1) ? 0x1 : 0x0))))
  t866 = zext<?>(v13056)
  t867 = extract<31:0>(v13067)
  t868 = (v13207 & 0x7ff)
  t869 = (v13210 << 0x3)
  t870 = (v13226 & 0x7f800)
  t871 = extract<31:0>((v13219 + (v13230 * 0x8)))
  t872 = (v13240 + 0x30)
  t873 = (v13243 & 0x3ffff8)
  t874 = (extract<31:0>(v13260) >> 0x13)
  t875 = (v13262 & 0x3ff)
  t876 = (v13218 - v13237)
  t877 = extract<63:56>(v13131)
  t878 = extract<55:48>(v13131)
  t879 = extract<47:40>(v13131)
  t880 = extract<39:32>(v13131)
  t881 = extract<31:24>(v13131)
  t882 = extract<23:16>(v13131)
  t883 = extract<15:8>(v13131)
  t884 = (v13252 - v13237)
  t885 = ((extract<31:0>(v13295) + v13270) + zext<?>(v13310))
  t886 = (v13316 << 0x16)
  t887 = (v13336 | v13252)
  t888 = extract<63:56>(v13464)
  t889 = extract<55:48>(v13464)
  t890 = extract<47:40>(v13464)
  t891 = extract<39:32>(v13464)
  t892 = extract<31:24>(v13464)
  t893 = extract<23:16>(v13464)
  t894 = extract<15:8>(v13464)
  t895 = extract<63:56>(v13688)
  t896 = extract<55:48>(v13688)
  t897 = extract<47:40>(v13688)
  t898 = extract<39:32>(v13688)
  t899 = extract<31:24>(v13688)
  t900 = extract<23:16>(v13688)
  t901 = extract<15:8>(v13688)
  t902 = extract<63:56>(v13760)
  t903 = extract<55:48>(v13760)
  t904 = extract<47:40>(v13760)
  t905 = extract<39:32>(v13760)
  t906 = extract<31:24>(v13760)
  t907 = extract<23:16>(v13760)
  t908 = extract<15:8>(v13760)
  t909 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13697, v13698, v13699, v13700, v13701, v13702, v13703, v13704)
  t910 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t911 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v13473, v13474, v13475, v13476, v13477, v13478, v13479, v13480)
  t912 = concat(v13298, v13299, v13300, v13301, v13302, v13303, v13304, v13305, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t913 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12981, v12982, v12983, v12984, v12985, v12986, v12987, v12988)
  t914 = concat(v12970, v12971, v12972, v12973, v12974, v12975, v12976, v12977, v12957, v12958, v12959, v12960, v12961, v12962, v12963, v12964)
  t915 = extract<63:56>(v14790)
  t916 = extract<55:48>(v14790)
  t917 = extract<47:40>(v14790)
  t918 = extract<39:32>(v14790)
  t919 = extract<31:24>(v14790)
  t920 = extract<23:16>(v14790)
  t921 = extract<15:8>(v14790)
  t922 = extract<63:56>(v14811)
  t923 = extract<55:48>(v14811)
  t924 = extract<47:40>(v14811)
  t925 = extract<39:32>(v14811)
  t926 = extract<31:24>(v14811)
  t927 = extract<23:16>(v14811)
  t928 = extract<15:8>(v14811)
  t929 = extract<63:56>(v13950)
  t930 = extract<55:48>(v13950)
  t931 = extract<47:40>(v13950)
  t932 = extract<39:32>(v13950)
  t933 = extract<31:24>(v13950)
  t934 = extract<23:16>(v13950)
  t935 = extract<15:8>(v13950)
  t936 = (v14874 - v14885)
  t937 = (v14874 - v14901)
  t938 = (v14874 - v14915)
  t939 = ((v14919 == 1) ? 0x1 : 0x0)
  t940 = (((v14919 == 1) ? 0x1 : 0x0) | (((~(v14889) & ~(v14893)) == 1) ? 0x1 : 0x0))
  t941 = zext<?>(v14938)
  t942 = extract<63:56>(v14974)
  t943 = extract<55:48>(v14974)
  t944 = extract<47:40>(v14974)
  t945 = extract<39:32>(v14974)
  t946 = extract<31:24>(v14974)
  t947 = extract<23:16>(v14974)
  t948 = extract<15:8>(v14974)
  t949 = extract<63:56>(v15746)
  t950 = extract<55:48>(v15746)
  t951 = extract<47:40>(v15746)
  t952 = extract<39:32>(v15746)
  t953 = extract<31:24>(v15746)
  t954 = extract<23:16>(v15746)
  t955 = extract<15:8>(v15746)
  t956 = extract<63:56>(v14874)
  t957 = extract<55:48>(v14874)
  t958 = extract<47:40>(v14874)
  t959 = extract<39:32>(v14874)
  t960 = extract<31:24>(v14874)
  t961 = extract<23:16>(v14874)
  t962 = extract<15:8>(v14874)
  t963 = (v14874 - v15765)
  t964 = extract<31:0>(v14874)
  t965 = (v16006 & extract<31:0>(v15793))
  t966 = extract<63:56>(v16010)
  t967 = extract<55:48>(v16010)
  t968 = extract<47:40>(v16010)
  t969 = extract<39:32>(v16010)
  t970 = extract<31:24>(v16009)
  t971 = extract<23:16>(v16009)
  t972 = extract<15:8>(v16009)
  t973 = (extract<7:0>(v16490) & (((~(v14905) & ~(v14909)) == 1) ? 0x1 : 0x0))
  t974 = zext<?>(v16519)
  t975 = extract<63:56>(v16521)
  t976 = extract<55:48>(v16521)
  t977 = extract<47:40>(v16521)
  t978 = extract<39:32>(v16521)
  t979 = extract<31:24>(v16520)
  t980 = extract<23:16>(v16520)
  t981 = extract<15:8>(v16520)
  t982 = extract<63:56>(v16538)
  t983 = extract<55:48>(v16538)
  t984 = extract<47:40>(v16538)
  t985 = extract<39:32>(v16538)
  t986 = extract<31:24>(v16538)
  t987 = extract<23:16>(v16538)
  t988 = extract<15:8>(v16538)
  t989 = extract<63:56>(v16811)
  t990 = extract<55:48>(v16811)
  t991 = extract<47:40>(v16811)
  t992 = extract<39:32>(v16811)
  t993 = extract<31:24>(v16811)
  t994 = extract<23:16>(v16811)
  t995 = extract<15:8>(v16811)
  t996 = extract<31:0>(v17031)
  t997 = ((((~(v14889) & ~(v14893)) == 1) ? 0x1 : 0x0) & v15782)
  t998 = zext<?>(v17043)
  t999 = extract<63:56>(v17045)
  t1000 = extract<55:48>(v17045)
  t1001 = extract<47:40>(v17045)
  t1002 = extract<39:32>(v17045)
  t1003 = extract<31:24>(v17044)
  t1004 = extract<23:16>(v17044)
  t1005 = extract<15:8>(v17044)
  t1006 = extract<63:56>(v17157)
  t1007 = extract<55:48>(v17157)
  t1008 = extract<47:40>(v17157)
  t1009 = extract<39:32>(v17157)
  t1010 = extract<31:24>(v17157)
  t1011 = extract<23:16>(v17157)
  t1012 = extract<15:8>(v17157)
  t1013 = extract<63:56>(v17359)
  t1014 = extract<55:48>(v17359)
  t1015 = extract<47:40>(v17359)
  t1016 = extract<39:32>(v17359)
  t1017 = extract<31:24>(v17359)
  t1018 = extract<23:16>(v17359)
  t1019 = extract<15:8>(v17359)
  t1020 = (v17380 - v17378)
  t1021 = extract<31:0>(v17380)
  t1022 = (extract<7:0>(v17380) ^ 0x1)
  t1023 = zext<?>(v17474)
  t1024 = (((0x1 | ((v14919 == 1) ? 0x1 : 0x0)) | 0x1) & (v17474 | ((v14919 == 1) ? 0x1 : 0x0)))
  t1025 = zext<?>(v17505)
  t1026 = (v17043 | ((v14919 == 1) ? 0x1 : 0x0))
  t1027 = zext<?>(v17547)
  t1028 = (v17475 & 0x1)
  t1029 = extract<63:56>(v17351)
  t1030 = extract<55:48>(v17351)
  t1031 = extract<47:40>(v17351)
  t1032 = extract<39:32>(v17351)
  t1033 = extract<31:24>(v17351)
  t1034 = extract<23:16>(v17351)
  t1035 = extract<15:8>(v17351)
  t1036 = extract<63:56>(v17530)
  t1037 = extract<55:48>(v17530)
  t1038 = extract<47:40>(v17530)
  t1039 = extract<39:32>(v17530)
  t1040 = extract<31:24>(v17530)
  t1041 = extract<23:16>(v17530)
  t1042 = extract<15:8>(v17530)
  t1043 = extract<63:56>(v17633)
  t1044 = extract<55:48>(v17633)
  t1045 = extract<47:40>(v17633)
  t1046 = extract<39:32>(v17633)
  t1047 = extract<31:24>(v17633)
  t1048 = extract<23:16>(v17633)
  t1049 = extract<15:8>(v17633)
  t1050 = ((0x1 | ((v17384 == 1) ? 0x1 : 0x0)) & (v17474 | ((v17384 == 1) ? 0x1 : 0x0)))
  t1051 = zext<?>(v17741)
  t1052 = extract<63:56>(v17763)
  t1053 = extract<55:48>(v17763)
  t1054 = extract<47:40>(v17763)
  t1055 = extract<39:32>(v17763)
  t1056 = extract<31:24>(v17763)
  t1057 = extract<23:16>(v17763)
  t1058 = extract<15:8>(v17763)
  t1059 = extract<63:56>(v17838)
  t1060 = extract<55:48>(v17838)
  t1061 = extract<47:40>(v17838)
  t1062 = extract<39:32>(v17838)
  t1063 = extract<31:24>(v17838)
  t1064 = extract<23:16>(v17838)
  t1065 = extract<15:8>(v17838)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426a5f57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140abf396: mov rbp, rsp
    rbp = v2770;

    // 0x140abf3a0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140abf3a8: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140abf40e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140abf432: imul rdx, rdi
    rdx = v2825;

    // 0x140abf45b: mov rbx, r10
    rbx = v2955;

    // 0x140abf45e: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140abf473: mov r10, r8
    r10 = v2794;

    // 0x140abf497: add r14, r8
    r14 = v3021;

    // 0x140abf4b8: mov r13, r10
    r13 = v2970;

    // 0x140abf4df: add rdx, rdi
    rdx = v3100;

    // 0x140abf4f0: mov r8, r11
    r8 = v2959;

    // 0x140abf4f3: xor r8, rdi
    r8 = t1;

    // 0x140abf4f6: imul r8, rdi
    r8 = t2;

    // 0x140abf4fa: mov rcx, r8
    rcx = v3138;

    // 0x140abf4fd: shr rcx, 0x3c
    rcx = t3;

    // 0x140abf501: mov rdx, r8
    rdx = v3138;

    // 0x140abf504: shr rdx, 0x20
    rdx = t4;

    // 0x140abf508: shr rdx, cl
    rdx = t5;

    // 0x140abf50b: xor rdx, r8
    rdx = t6;

    // 0x140abf518: mov r10, r11
    r10 = v2959;

    // 0x140abf51b: xor r10, r9
    r10 = t7;

    // 0x140abf51e: imul r10, r9
    r10 = t8;

    // 0x140abf522: mov rcx, r10
    rcx = v3185;

    // 0x140abf525: shr rcx, 0x3c
    rcx = t9;

    // 0x140abf529: mov r8, r10
    r8 = v3185;

    // 0x140abf52c: shr r8, 0x20
    r8 = t10;

    // 0x140abf530: shr r8, cl
    r8 = t11;

    // 0x140abf533: imul rdx, rdi
    rdx = t12;

    // 0x140abf537: xor r8, r10
    r8 = t13;

    // 0x140abf53a: imul r8, r9
    r8 = t14;

    // 0x140abf53e: xor r8, rdx
    r8 = t15;

    // 0x140abf54b: mov r10, r11
    r10 = v2959;

    // 0x140abf54e: mov rbx, r11
    rbx = v2959;

    // 0x140abf551: xor r10, rdi
    r10 = t16;

    // 0x140abf554: imul r10, rdi
    r10 = t17;

    // 0x140abf558: mov rcx, r10
    rcx = v3249;

    // 0x140abf55b: shr rcx, 0x3c
    rcx = t18;

    // 0x140abf55f: mov r11, r10
    r11 = v3249;

    // 0x140abf562: shr r11, 0x20
    r11 = t19;

    // 0x140abf566: shr r11, cl
    r11 = t20;

    // 0x140abf573: add r9, r8
    r9 = t21;

    // 0x140abf576: xor r11, r10
    r11 = t22;

    // 0x140abf579: imul r11, rdi
    r11 = t23;

    // 0x140abf57d: xor r11, rdx
    r11 = t24;

    // 0x140abf58a: xor r8, r11
    r8 = t25;

    // 0x140abf597: mov r10, rbx
    r10 = v3240;

    // 0x140abf5a1: xor r10, rdi
    r10 = t26;

    // 0x140abf5a4: imul r10, rdi
    r10 = t27;

    // 0x140abf5a8: mov rcx, r10
    rcx = v3337;

    // 0x140abf5ab: shr rcx, 0x3c
    rcx = t28;

    // 0x140abf5af: mov r11, r10
    r11 = v3337;

    // 0x140abf5b2: shr r11, 0x20
    r11 = t29;

    // 0x140abf5b6: shr r11, cl
    r11 = t30;

    // 0x140abf5b9: xor r11, r10
    r11 = t31;

    // 0x140abf5bc: imul r11, rdi
    r11 = t32;

    // 0x140abf5c0: xor r11, rdx
    r11 = t33;

    // 0x140abf5cd: xor rcx, r11
    rcx = t34;

    // 0x140abf5d2: or rcx, r8
    rcx = t35;

    // 0x140abf5d5: sete dil
    rdi = t36;

    // 0x140abf5e3: mov r10, rbx
    r10 = v3240;

    // 0x140abf5e6: xor r10, r8
    r10 = t37;

    // 0x140abf5e9: imul r10, r8
    r10 = t38;

    // 0x140abf5ed: mov rcx, r10
    rcx = v3420;

    // 0x140abf5f0: shr rcx, 0x3c
    rcx = t39;

    // 0x140abf5f4: mov r11, r10
    r11 = v3420;

    // 0x140abf5f7: shr r11, 0x20
    r11 = t40;

    // 0x140abf5fb: shr r11, cl
    r11 = t41;

    // 0x140abf5fe: xor r11, r10
    r11 = t42;

    // 0x140abf601: imul r11, r8
    r11 = t43;

    // 0x140abf605: xor r11, rdx
    r11 = t44;

    // 0x140abf618: sete r15b
    r15 = t45;

    // 0x140abf61c: and r15d, edi
    r15 = t46;

    // 0x140abf62e: mov r11, rdi
    r11 = v3494;

    // 0x140abf638: mov rcx, r11
    rcx = v3507;

    // 0x140abf63f: mov r8, r11
    r8 = v3507;

    // 0x140abf649: imul r15, r9
    r15 = t47;

    // 0x140abf65e: mov r10, rdi
    r10 = v3494;

    // 0x140abf668: mov rcx, r10
    rcx = v3562;

    // 0x140abf66f: mov r11, r10
    r11 = v3562;

    // 0x140abf676: shr r11, cl
    r11 = v3577;

    // 0x140abf69a: mov rbx, rdi
    rbx = v3494;

    // 0x140abf6a4: mov rcx, rbx
    rcx = v3629;

    // 0x140abf6ab: mov r10, rbx
    r10 = v3629;

    // 0x140abf6c9: mov rbx, rdi
    rbx = v3494;

    // 0x140abf6d3: mov rcx, rbx
    rcx = v3687;

    // 0x140abf6da: mov r14, rbx
    r14 = v3687;

    // 0x140abf729: sub r14, r15
    r14 = t48;

    // 0x140abf72c: add r14, 0x420b3
    r14 = t49;

    // 0x140abf733: imul r14, r10
    r14 = v3802;

    // 0x140abf748: mov rbx, rcx
    rbx = v3829;

    // 0x140abf763: mov rcx, rdi
    rcx = v3858;

    // 0x140abf76a: mov r9, rdi
    r9 = v3858;

    // 0x140abf771: shr r9, cl
    r9 = v3873;

    // 0x140abf789: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140abf794: add rcx, r15
    rcx = t50;

    // 0x140abf79b: add r15, r14
    r15 = t51;

    // 0x140abf79e: mov rdi, r9
    rdi = v3898;

    // 0x140abf7a1: sub rdi, r15
    rdi = t52;

    // 0x140abf7a4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140abf7b6: mov r10, rax
    r10 = v3977;

    // 0x140abf7b9: xor r10, r8
    r10 = v3979;

    // 0x140abf7c0: mov rcx, r10
    rcx = v3990;

    // 0x140abf7c7: mov rsi, r10
    rsi = v3990;

    // 0x140abf7db: add r12, rdi
    r12 = t53;

    // 0x140abf7ef: mov r8, rax
    r8 = v3977;

    // 0x140abf7f2: xor r8, rdi
    r8 = v4040;

    // 0x140abf7f9: mov rcx, r8
    rcx = v4051;

    // 0x140abf800: mov r10, r8
    r10 = v4051;

    // 0x140abf81e: mov r8, rax
    r8 = v3977;

    // 0x140abf821: xor r8, rdi
    r8 = v4098;

    // 0x140abf828: mov rcx, r8
    rcx = v4109;

    // 0x140abf82f: mov r11, r8
    r11 = v4109;

    // 0x140abf86b: add r15, r12
    r15 = v3959;

    // 0x140abf878: sub r13, r15
    r13 = t54;

    // 0x140abf882: imul r13, rdi
    r13 = v4199;

    // 0x140abf89d: mov rdx, rax
    rdx = v3977;

    // 0x140abf8a7: mov r8, rax
    r8 = v3977;

    // 0x140abf8aa: xor r8, rdi
    r8 = v4244;

    // 0x140abf8b1: mov rcx, r8
    rcx = v4268;

    // 0x140abf8b8: mov r10, r8
    r10 = v4268;

    // 0x140abf8f0: mov rbx, rcx
    rbx = v4348;

    // 0x140abf901: mov rdi, rdx
    rdi = v4246;

    // 0x140abf904: xor rdi, rax
    rdi = v4368;

    // 0x140abf90b: mov rcx, rdi
    rcx = v4379;

    // 0x140abf912: mov rdx, rdi
    rdx = v4379;

    // 0x140abf92d: mov rsi, rdx
    rsi = v4419;

    // 0x140abf930: sub rsi, r15
    rsi = t55;

    // 0x140abf933: sub rsi, r13
    rsi = t56;

    // 0x140abf936: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x140abf93a: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x140abf94b: mov r10, rdx
    r10 = v4457;

    // 0x140abf94e: xor r10, rdi
    r10 = t57;

    // 0x140abf951: imul r10, rdi
    r10 = t58;

    // 0x140abf955: mov rcx, r10
    rcx = v4470;

    // 0x140abf958: shr rcx, 0x3c
    rcx = t59;

    // 0x140abf95c: mov r8, r10
    r8 = v4470;

    // 0x140abf95f: shr r8, 0x20
    r8 = t60;

    // 0x140abf963: shr r8, cl
    r8 = t61;

    // 0x140abf970: add r9, rsi
    r9 = t62;

    // 0x140abf977: lea rcx, [r9 + r13]
    rcx = v4220;

    // 0x140abf97f: add rcx, r15
    rcx = t63;

    // 0x140abf98c: sub rsi, rcx
    rsi = t64;

    // 0x140abf98f: xor r8, r10
    r8 = t65;

    // 0x140abf992: imul r8, rdi
    r8 = t66;

    // 0x140abf9a0: mov r11, rdx
    r11 = v4457;

    // 0x140abf9a3: xor r11, r10
    r11 = t67;

    // 0x140abf9a6: imul r11, r10
    r11 = t68;

    // 0x140abf9aa: mov rcx, r11
    rcx = v4566;

    // 0x140abf9ad: shr rcx, 0x3c
    rcx = t69;

    // 0x140abf9b1: mov rdi, r11
    rdi = v4566;

    // 0x140abf9b4: shr rdi, 0x20
    rdi = t70;

    // 0x140abf9b8: shr rdi, cl
    rdi = t71;

    // 0x140abf9bb: xor rdi, r11
    rdi = t72;

    // 0x140abf9be: imul rdi, r10
    rdi = t73;

    // 0x140abf9c2: xor r8, rdi
    r8 = t74;

    // 0x140abf9cf: mov r11, rdx
    r11 = v4457;

    // 0x140abf9d2: xor r11, r10
    r11 = t75;

    // 0x140abf9d5: imul r11, r10
    r11 = t76;

    // 0x140abf9d9: mov rcx, r11
    rcx = v4624;

    // 0x140abf9dc: shr rcx, 0x3c
    rcx = t77;

    // 0x140abf9e0: mov rbx, r11
    rbx = v4624;

    // 0x140abf9e3: shr rbx, 0x20
    rbx = t78;

    // 0x140abf9e7: shr rbx, cl
    rbx = t79;

    // 0x140abf9f4: xor rcx, r8
    rcx = t80;

    // 0x140abf9f7: xor rbx, r11
    rbx = t81;

    // 0x140abf9fa: imul rbx, r10
    rbx = t82;

    // 0x140abf9fe: xor rbx, rdi
    rbx = t83;

    // 0x140abfa0b: xor r8, rbx
    r8 = t84;

    // 0x140abfa0e: mov rax, qword ptr [rbp - 0x58]
    rax = v3066;

    // 0x140abfa14: mov rax, qword ptr [rbp - 0x20]
    rax = v2957;

    // 0x140abfa26: or r8, rcx
    r8 = t85;

    // 0x140abfa29: sete bl
    rbx = t86;

    // 0x140abfa36: mov r10, rdx
    r10 = v4457;

    // 0x140abfa3d: xor r10, r8
    r10 = t87;

    // 0x140abfa40: imul r10, r8
    r10 = t88;

    // 0x140abfa44: mov rcx, r10
    rcx = v4750;

    // 0x140abfa47: shr rcx, 0x3c
    rcx = t89;

    // 0x140abfa4b: mov r11, r10
    r11 = v4750;

    // 0x140abfa4e: shr r11, 0x20
    r11 = t90;

    // 0x140abfa52: shr r11, cl
    r11 = t91;

    // 0x140abfa57: xor r11, r10
    r11 = t92;

    // 0x140abfa5a: imul r11, r8
    r11 = t93;

    // 0x140abfa5e: xor r11, rdi
    r11 = t94;

    // 0x140abfa73: sete al
    rax = t95;

    // 0x140abfa7b: mov r11, rax
    r11 = v4820;

    // 0x140abfa8c: xor rdx, r8
    rdx = t96;

    // 0x140abfa8f: imul rdx, r8
    rdx = t97;

    // 0x140abfa93: mov rcx, rdx
    rcx = v4849;

    // 0x140abfa96: shr rcx, 0x3c
    rcx = t98;

    // 0x140abfa9a: mov rax, rdx
    rax = v4849;

    // 0x140abfa9d: shr rax, 0x20
    rax = t99;

    // 0x140abfaa1: shr rax, cl
    rax = t100;

    // 0x140abfaa4: xor rax, rdx
    rax = t101;

    // 0x140abfaa7: imul rax, r8
    rax = t102;

    // 0x140abfaab: xor rax, rdi
    rax = t103;

    // 0x140abfab5: mov rcx, rax
    rcx = v4889;

    // 0x140abfab8: sub rcx, r15
    rcx = t104;

    // 0x140abfabb: sub rcx, r13
    rcx = t105;

    // 0x140abfabe: sub rcx, r9
    rcx = v4917;

    // 0x140abfac1: sub rcx, rsi
    rcx = v4925;

    // 0x140abface: add rax, rcx
    rax = t106;

    // 0x140abfad1: add r14, qword ptr [rbp - 0x78]
    r14 = t107;

    // 0x140abfad5: add r14, r12
    r14 = v4951;

    // 0x140abfad8: add r14, qword ptr [rbp - 0x28]
    r14 = t108;

    // 0x140abfadc: add r14, rsi
    r14 = v4967;

    // 0x140abfaed: add r14, rcx
    r14 = t109;

    // 0x140abfaf0: add r14, rax
    r14 = v4989;

    // 0x140abfaf7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2673;

    // 0x140abfafb: mov r14, qword ptr [rbx + 0x158]
    r14 = v2059;

    // 0x140abfb07: mov r9d, r14d
    r9 = t110;

    // 0x140abfb0a: and r9d, eax
    r9 = t111;

    // 0x140abfb0d: mov ecx, r14d
    rcx = t112;

    // 0x140abfb10: and ecx, 0x174bd737
    rcx = t113;

    // 0x140abfb16: add ecx, ecx
    rcx = t114;

    // 0x140abfb18: lea r11d, [r14 + 0x374bd737]
    r11 = t115;

    // 0x140abfb1f: and r11d, eax
    r11 = t116;

    // 0x140abfb22: neg ecx
    rcx = t117;

    // 0x140abfb24: lea edx, [r14 + rcx]
    rdx = t118;

    // 0x140abfb28: add edx, 0x374bd737
    rdx = t119;

    // 0x140abfb2e: and edx, eax
    rdx = t120;

    // 0x140abfb30: mov rcx, r14
    rcx = v5018;

    // 0x140abfb33: shr rcx, 0x1e
    rcx = t121;

    // 0x140abfb37: mov edi, ecx
    rdi = t122;

    // 0x140abfb39: and edi, eax
    rdi = t123;

    // 0x140abfb3b: mov rsi, r14
    rsi = v5018;

    // 0x140abfb3e: shr rsi, 0x1d
    rsi = t124;

    // 0x140abfb42: and esi, 0x1d86ac39
    rsi = t125;

    // 0x140abfb4e: seta r8b
    r8 = t126;

    // 0x140abfb55: adc ecx, 0xec3561c
    rcx = t127;

    // 0x140abfb5b: mov r9d, ecx
    r9 = t127;

    // 0x140abfb5e: sub r9d, esi
    r9 = t128;

    // 0x140abfb61: sub r9d, r8d
    r9 = t129;

    // 0x140abfb64: mov r11d, r9d
    r11 = t129;

    // 0x140abfb67: shl r9, 0x1e
    r9 = t130;

    // 0x140abfb6b: or r9, rdx
    r9 = t131;

    // 0x140abfb6e: and r11d, eax
    r11 = t132;

    // 0x140abfb71: and ecx, eax
    rcx = t133;

    // 0x140abfb73: mov rdx, r14
    rdx = v5018;

    // 0x140abfb76: shr rdx, 0x3c
    rdx = t134;

    // 0x140abfb7a: mov r10, r14
    r10 = v5018;

    // 0x140abfb7d: shr r10, 0x3b
    r10 = t135;

    // 0x140abfb81: and r10b, 0xa
    r10 = t136;

    // 0x140abfb85: add esi, r8d
    rsi = t137;

    // 0x140abfb88: neg esi
    rsi = t138;

    // 0x140abfb90: sete al
    rax = t139;

    // 0x140abfb93: and r8b, al
    r8 = t140;

    // 0x140abfb99: seta r11b
    r11 = t141;

    // 0x140abfb9d: mov rsi, rbx
    rsi = v5016;

    // 0x140abfba0: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x140abfba4: mov rbx, qword ptr [rbx + 0x30]
    rbx = v2050;

    // 0x140abfbaf: mov r13, qword ptr [rsi + 0xe8]
    r13 = v2051;

    // 0x140abfbc0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3108;

    // 0x140abfbc4: mov r15, qword ptr [rbp - 0x30]
    r15 = v3029;

    // 0x140abfbcc: or r11b, r8b
    r11 = t142;

    // 0x140abfbcf: or r11b, r10b
    r11 = t143;

    // 0x140abfbd4: adc dl, 0
    rdx = t144;

    // 0x140abfbe1: and rsi, r9
    rsi = t145;

    // 0x140abfbe4: sub dl, r11b
    rdx = t146;

    // 0x140abfbe7: add dl, 0xd
    rdx = t147;

    // 0x140abfbea: movzx ecx, dl
    rcx = t148;

    // 0x140abfbed: shl rcx, 0x3c
    rcx = t149;

    // 0x140abfbf1: or rsi, rcx
    rsi = t150;

    // 0x140abfbf4: mov rdi, rsi
    rdi = v5387;

    // 0x140abfbf7: mov r15, qword ptr [rbp - 0x58]
    r15 = v3066;

    // 0x140abfc03: mov cl, byte ptr [rbp - 0x10]
    rcx = t151;

    // 0x140abfc08: mov sil, byte ptr [rbp - 1]
    rsi = t152;

    // 0x140abfc0c: or sil, cl
    rsi = t152;

    // 0x140abfc1b: mov r9, qword ptr [rbp - 0x68]
    r9 = v4348;

    // 0x140abfc1f: or r9, qword ptr [rbp - 0x70]
    r9 = v4207;

    // 0x140abfc2e: or r9, rcx
    r9 = v5451;

    // 0x140abfc31: mov rcx, rdi
    rcx = v5394;

    // 0x140abfc34: sub rax, rdi
    rax = t153;

    // 0x140abfc37: mov rdx, rax
    rdx = v5491;

    // 0x140abfc3a: imul rdx, r9
    rdx = v5499;

    // 0x140abfc4b: sub rdi, rcx
    rdi = t154;

    // 0x140abfc52: sub rdi, rdx
    rdi = t155;

    // 0x140abfc5f: add r8, rdi
    r8 = t156;

    // 0x140abfc62: sub rax, rdx
    rax = t157;

    // 0x140abfc65: add rdx, rcx
    rdx = t158;

    // 0x140abfc68: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4702;

    // 0x140abfc70: add rdx, r8
    rdx = v5559;

    // 0x140abfc73: sub rax, r8
    rax = v5551;

    // 0x140abfc76: mov r10, qword ptr [rbp - 0x50]
    r10 = v4820;

    // 0x140abfc7e: add rax, rdx
    rax = v5573;

    // 0x140abfc92: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5289;

    // 0x140abfc99: sub rcx, rdx
    rcx = t159;

    // 0x140abfca6: add r11, rcx
    r11 = t160;

    // 0x140abfcb6: mov cl, byte ptr [rbp - 0x40]
    rcx = t161;

    // 0x140abfcb9: or cl, bl
    rcx = t162;

    // 0x140abfcc5: mov rcx, r10
    rcx = v5589;

    // 0x140abfcc8: or rdi, r10
    rdi = v5672;

    // 0x140abfccb: imul r11, rdi
    r11 = v5632;

    // 0x140abfccf: add r8, r11
    r8 = t163;

    // 0x140abfcdf: mov r11, qword ptr [rbp - 0x60]
    r11 = v4457;

    // 0x140abfce3: sub r11, rdx
    r11 = t164;

    // 0x140abfcf0: add r12, r11
    r12 = t165;

    // 0x140abfcf3: mov r10, qword ptr [rbp - 0x10]
    r10 = v5429;

    // 0x140abfcff: mov r11, rcx
    r11 = v5679;

    // 0x140abfd02: or r11, rsi
    r11 = v5567;

    // 0x140abfd0a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4324;

    // 0x140abfd18: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4997;

    // 0x140abfd1c: mov r10, qword ptr [rbp - 0x48]
    r10 = v2673;

    // 0x140abfd2b: setne al
    rax = t166;

    // 0x140abfd2e: or al, cl
    rax = t166;

    // 0x140abfd30: and al, bl
    rax = t167;

    // 0x140abfd35: or rax, r11
    rax = v5751;

    // 0x140abfd49: add rcx, rax
    rcx = v5838;

    // 0x140abfd6d: xor rcx, r14
    rcx = t168;

    // 0x140abfd70: sub r13, rcx
    r13 = t169;

    // 0x140abfd73: imul r13, rdi
    r13 = v5897;

    // 0x140abfd77: add r13, rcx
    r13 = t170;

    // 0x140abfd8e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3977;

    // 0x140abfdb2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3927;

    // 0x140abfdd0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3829;

    // 0x140abfddb: sub r15, rsi
    r15 = v5968;

    // 0x140abfdeb: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4207;

    // 0x140abfdef: imul rax, rdx
    rax = v6010;

    // 0x140abfdf3: or rdx, qword ptr [rbp - 0x18]
    rdx = v6018;

    // 0x140abfdf7: mov r13, qword ptr [rbp - 0x50]
    r13 = v4820;

    // 0x140abfdfb: mov r11, r13
    r11 = v6031;

    // 0x140abfdfe: or r11, rdx
    r11 = v6024;

    // 0x140abfe01: or r11, qword ptr [rbp - 0x30]
    r11 = v6035;

    // 0x140abfe05: mov r12, qword ptr [rbp - 0x68]
    r12 = v4348;

    // 0x140abfe09: or r11, r12
    r11 = v6042;

    // 0x140abfe0c: imul r11, r8
    r11 = v5949;

    // 0x140abfe27: or rdx, qword ptr [rbp - 0x10]
    rdx = v6024;

    // 0x140abfe2b: or rdx, r13
    rdx = v6091;

    // 0x140abfe2e: or rdx, rbx
    rdx = v6098;

    // 0x140abfe31: or rdx, r12
    rdx = v6105;

    // 0x140abfe34: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5489;

    // 0x140abfe38: sub r14, rdi
    r14 = t171;

    // 0x140abfe3b: imul r14, rdx
    r14 = v6121;

    // 0x140abfe3f: add r14, rdi
    r14 = t172;

    // 0x140abfe4d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3240;

    // 0x140abfe54: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4457;

    // 0x140abfe58: sub rdx, rdi
    rdx = t173;

    // 0x140abfe62: imul r9, rdx
    r9 = v6163;

    // 0x140abfe66: add r9, rdi
    r9 = t174;

    // 0x140abfe70: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4419;

    // 0x140abfe7d: mov rdi, rdx
    rdi = v6218;

    // 0x140abfe91: add r15, qword ptr [rbp - 0x90]
    r15 = t175;

    // 0x140abfe98: sub r15, rax
    r15 = t176;

    // 0x140abfe9b: sub r15, rdx
    r15 = v6250;

    // 0x140abfea8: add rdi, r15
    rdi = t177;

    // 0x140abfeab: add rsi, rcx
    rsi = v5959;

    // 0x140abfeb1: add rsi, rdx
    rsi = v6284;

    // 0x140abfec5: add rax, rdi
    rax = v6302;

    // 0x140abfed9: mov r8, qword ptr [rbp - 0x80]
    r8 = v2882;

    // 0x140abfee0: add rax, qword ptr [rbp - 0x78]
    rax = t178;

    // 0x140abfef5: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3779;

    // 0x140abfefc: imul rax, rdi
    rax = v6364;

    // 0x140abff0a: imul rdi, rcx
    rdi = v6372;

    // 0x140abff26: sub rdi, rcx
    rdi = v6374;

    // 0x140abff36: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6410;

    // 0x140abff50: sub rdi, rsi
    rdi = v6422;

    // 0x140abff53: mov r9, rdi
    r9 = v6444;

    // 0x140abff6a: add rax, rcx
    rax = v6468;

    // 0x140abff70: add rax, rsi
    rax = v6484;

    // 0x140abff73: add rax, rdi
    rax = v6492;

    // 0x140abff83: add rcx, qword ptr [rbp - 0x20]
    rcx = t179;

    // 0x140abff87: mov r12, r10
    r12 = v5778;

    // 0x140abff91: pop rbp
    rbp = v2057;

    // 0x141e7c7a6: mov rbp, rsp
    rbp = v6541;

    // 0x141e7c7b0: mov rax, qword ptr [r12]
    rax = v5776;

    // 0x141e7c7bb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141e7c7c3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v6314;

    // 0x141e7c7e2: mov rcx, r14
    rcx = v6591;

    // 0x141e7c818: mov r8, rcx
    r8 = v6650;

    // 0x141e7c84b: mov rdx, rcx
    rdx = v6712;

    // 0x141e7c84e: or rdx, r8
    rdx = v6725;

    // 0x141e7c851: imul rsi, rdx
    rsi = v6611;

    // 0x141e7c85b: mov rsi, qword ptr [r12 + 8]
    rsi = v5595;

    // 0x141e7c867: mov rcx, qword ptr [r12 + 0x30]
    rcx = v5692;

    // 0x141e7c87c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e7c885: mov r15, qword ptr [r12 + 0x88]
    r15 = v5852;

    // 0x141e7c88d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141e7c899: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v5909;

    // 0x141e7c8a8: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6072;

    // 0x141e7c8b7: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x141e7c8c6: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141e7c8d5: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x141e7c8e4: mov r11, qword ptr [r12 + 0x158]
    r11 = v6133;

    // 0x141e7c8f3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6189;

    // 0x141e7c91d: mov rsi, r14
    rsi = v6591;

    // 0x141e7c930: imul r10, rdx
    r10 = v6946;

    // 0x141e7c955: mov rsi, r14
    rsi = v6591;

    // 0x141e7c968: imul r10, rdx
    r10 = v7008;

    // 0x141e7c98d: mov rsi, r14
    rsi = v6591;

    // 0x141e7c9a0: imul r10, rdx
    r10 = v7070;

    // 0x141e7c9c5: mov rsi, r14
    rsi = v6591;

    // 0x141e7c9d8: imul r10, rdx
    r10 = v7132;

    // 0x141e7c9ec: mov rbx, r15
    rbx = v6806;

    // 0x141e7ca00: mov rsi, r14
    rsi = v6591;

    // 0x141e7ca13: imul r10, rdx
    r10 = v7196;

    // 0x141e7ca38: mov rsi, r14
    rsi = v6591;

    // 0x141e7ca4b: imul r10, rdx
    r10 = v7258;

    // 0x141e7ca70: mov rsi, r14
    rsi = v6591;

    // 0x141e7caad: imul r10, rdx
    r10 = v7320;

    // 0x141e7cad0: mov rsi, r15
    rsi = v7400;

    // 0x141e7cad3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6808;

    // 0x141e7caea: imul r10, rdx
    r10 = v7424;

    // 0x141e7cb02: mov rax, r15
    rax = v7400;

    // 0x141e7cb05: sub rax, rbx
    rax = v7465;

    // 0x141e7cb2a: imul rax, rcx
    rax = v7467;

    // 0x141e7cb69: mov r11, qword ptr [rbp - 0x18]
    r11 = v6682;

    // 0x141e7cb82: mov r8, rbx
    r8 = v7162;

    // 0x141e7cbab: mov rsi, r12
    rsi = v7688;

    // 0x141e7cbb2: or rax, rsi
    rax = v7617;

    // 0x141e7cbdd: mov r13, r12
    r13 = v7733;

    // 0x141e7cbf1: add r13, rax
    r13 = v7751;

    // 0x141e7cbf4: sub r13, r15
    r13 = v7783;

    // 0x141e7cbfa: sub r12, r15
    r12 = v7799;

    // 0x141e7cc00: add r10, r15
    r10 = v7815;

    // 0x141e7cc03: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6650;

    // 0x141e7cc0b: sub r12, r13
    r12 = v7807;

    // 0x141e7cc0e: add r10, r13
    r10 = v7823;

    // 0x141e7cc16: add r10, r12
    r10 = v7845;

    // 0x141e7cc4b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6860;

    // 0x141e7cc52: sub rcx, rax
    rcx = t180;

    // 0x141e7cc55: sub rcx, rdx
    rcx = v7915;

    // 0x141e7cc62: add r15, rcx
    r15 = t181;

    // 0x141e7cc65: add rdx, rax
    rdx = v7867;

    // 0x141e7cc79: add rax, r15
    rax = v7959;

    // 0x141e7cc97: mov rax, r14
    rax = v6591;

    // 0x141e7ccb1: add r10, rcx
    r10 = v8017;

    // 0x141e7ccc1: mov rax, r14
    rax = v6591;

    // 0x141e7ccdb: add r12, rcx
    r12 = v8066;

    // 0x141e7cceb: mov rax, r14
    rax = v6591;

    // 0x141e7cd05: add r13, rcx
    r13 = v8115;

    // 0x141e7cd19: mov rax, r14
    rax = v6591;

    // 0x141e7cd3b: add rcx, rdx
    rcx = v8186;

    // 0x141e7cd62: add rax, r15
    rax = v8244;

    // 0x141e7cd65: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7162;

    // 0x141e7cd89: or r15, rdx
    r15 = v8266;

    // 0x141e7ce11: or r15, rax
    r15 = v8420;

    // 0x141e7ce1b: mov r11, rsi
    r11 = v8434;

    // 0x141e7ce21: imul r11, qword ptr [rbp - 8]
    r11 = v8438;

    // 0x141e7ce39: mov rcx, r8
    rcx = v8476;

    // 0x141e7ce40: or r10, rcx
    r10 = v8452;

    // 0x141e7ce5e: mov r8, rsi
    r8 = v8434;

    // 0x141e7ce61: add r10, rax
    r10 = v8540;

    // 0x141e7ce64: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6834;

    // 0x141e7ce90: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6793;

    // 0x141e7cea7: mov rcx, rsi
    rcx = v8558;

    // 0x141e7cebe: mov rbx, r11
    rbx = v8690;

    // 0x141e7cec1: xor rbx, rdi
    rbx = v8692;

    // 0x141e7cec8: mov rcx, rbx
    rcx = v8703;

    // 0x141e7cecf: mov r14, rbx
    r14 = v8703;

    // 0x141e7ceec: mov rdi, r11
    rdi = v8690;

    // 0x141e7ceef: xor rdi, rax
    rdi = v8750;

    // 0x141e7cef6: mov rcx, rdi
    rcx = v8761;

    // 0x141e7cefd: mov rbx, rdi
    rbx = v8761;

    // 0x141e7cf28: mov rbx, r11
    rbx = v8690;

    // 0x141e7cf2b: xor rbx, rdi
    rbx = v8817;

    // 0x141e7cf32: mov rcx, rbx
    rcx = v8828;

    // 0x141e7cf39: mov r15, rbx
    r15 = v8828;

    // 0x141e7cf64: xor r11, rdi
    r11 = v8884;

    // 0x141e7cf6b: mov rcx, r11
    rcx = v8893;

    // 0x141e7cf72: mov r15, r11
    r15 = v8893;

    // 0x141e7cfb8: mov r13, qword ptr [rbp - 0x80]
    r13 = v6578;

    // 0x141e7cfbf: mov rax, qword ptr [rbp - 0x28]
    rax = v6591;

    // 0x141e7cfd3: mov r14, qword ptr [rbp - 0x18]
    r14 = v6682;

    // 0x141e7cfe8: mov r8, qword ptr [rbp - 0x38]
    r8 = v6808;

    // 0x141e7cfec: mov r10, r8
    r10 = v9047;

    // 0x141e7cfef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6576;

    // 0x141e7cffc: sub rcx, r15
    rcx = v9069;

    // 0x141e7d020: mov r11, rcx
    r11 = v9104;

    // 0x141e7d026: mov rbx, r11
    rbx = v9108;

    // 0x141e7d044: sub rdi, r15
    rdi = v9148;

    // 0x141e7d047: sub rdi, rax
    rdi = v9156;

    // 0x141e7d05f: imul r12, rsi
    r12 = v9128;

    // 0x141e7d069: add r9, r15
    r9 = v9207;

    // 0x141e7d06c: add r9, rax
    r9 = v9215;

    // 0x141e7d06f: mov r15, qword ptr [rbp - 0x10]
    r15 = v7492;

    // 0x141e7d077: add r9, rbx
    r9 = v9223;

    // 0x141e7d08b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6591;

    // 0x141e7d0a3: mov rdx, r14
    rdx = v9032;

    // 0x141e7d0b9: sub rdi, rax
    rdi = v9308;

    // 0x141e7d0e9: mov r12, qword ptr [rbp - 0x30]
    r12 = v6650;

    // 0x141e7d0f4: sub rdi, rax
    rdi = v9375;

    // 0x141e7d0f7: sub rdi, rsi
    rdi = v9383;

    // 0x141e7d107: mov r14, qword ptr [rbp - 8]
    r14 = v9182;

    // 0x141e7d10b: imul r9, r14
    r9 = v9353;

    // 0x141e7d112: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6576;

    // 0x141e7d119: add rbx, rax
    rbx = v9425;

    // 0x141e7d11c: add rbx, rsi
    rbx = v9433;

    // 0x141e7d123: add rbx, r10
    rbx = v9441;

    // 0x141e7d12d: mov rsi, rdi
    rsi = v9423;

    // 0x141e7d14d: mov r9, rsi
    r9 = v9484;

    // 0x141e7d181: add r8, rsi
    r8 = v9482;

    // 0x141e7d18b: sub rax, rsi
    rax = v9548;

    // 0x141e7d19b: imul rdi, r14
    rdi = v9540;

    // 0x141e7d1a2: mov r11, rcx
    r11 = v9601;

    // 0x141e7d1bf: mov rbx, r13
    rbx = v9003;

    // 0x141e7d1e7: add rcx, rsi
    rcx = v9659;

    // 0x141e7d1fb: mov r13, qword ptr [rbp - 0x50]
    r13 = v6780;

    // 0x141e7d1ff: mov rax, r13
    rax = v9692;

    // 0x141e7d209: mov rcx, rax
    rcx = v9703;

    // 0x141e7d210: mov rdi, rax
    rdi = v9703;

    // 0x141e7d227: mov r9, r13
    r9 = v9692;

    // 0x141e7d231: mov rcx, r9
    rcx = v9750;

    // 0x141e7d238: mov rax, r9
    rax = v9750;

    // 0x141e7d25a: mov r9, r13
    r9 = v9692;

    // 0x141e7d264: mov rcx, r9
    rcx = v9812;

    // 0x141e7d26b: mov r10, r9
    r10 = v9812;

    // 0x141e7d2a3: mov r9, r13
    r9 = v9692;

    // 0x141e7d2ad: mov rcx, r9
    rcx = v9889;

    // 0x141e7d2b4: mov r10, r9
    r10 = v9889;

    // 0x141e7d2f3: mov r9, r13
    r9 = v9692;

    // 0x141e7d2fd: mov rcx, r9
    rcx = v9987;

    // 0x141e7d304: mov r10, r9
    r10 = v9987;

    // 0x141e7d33d: mov r10, qword ptr [rbp - 0x90]
    r10 = v6899;

    // 0x141e7d344: mov rdi, r10
    rdi = v10066;

    // 0x141e7d347: xor rdi, rax
    rdi = t182;

    // 0x141e7d34a: imul rdi, rax
    rdi = t183;

    // 0x141e7d34e: mov rcx, rdi
    rcx = v10077;

    // 0x141e7d351: shr rcx, 0x3c
    rcx = t184;

    // 0x141e7d355: mov rsi, rdi
    rsi = v10077;

    // 0x141e7d358: shr rsi, 0x20
    rsi = t185;

    // 0x141e7d35c: shr rsi, cl
    rsi = t186;

    // 0x141e7d35f: xor rsi, rdi
    rsi = t187;

    // 0x141e7d36c: mov r9, r10
    r9 = v10066;

    // 0x141e7d36f: xor r9, r8
    r9 = t188;

    // 0x141e7d372: imul r9, r8
    r9 = t189;

    // 0x141e7d376: mov rcx, r9
    rcx = v10124;

    // 0x141e7d379: shr rcx, 0x3c
    rcx = t190;

    // 0x141e7d37d: mov rdi, r9
    rdi = v10124;

    // 0x141e7d380: shr rdi, 0x20
    rdi = t191;

    // 0x141e7d384: shr rdi, cl
    rdi = t192;

    // 0x141e7d387: imul rsi, rax
    rsi = t193;

    // 0x141e7d38b: xor rdi, r9
    rdi = t194;

    // 0x141e7d38e: imul rdi, r8
    rdi = t195;

    // 0x141e7d392: xor rdi, rsi
    rdi = t196;

    // 0x141e7d39f: mov r8, r10
    r8 = v10066;

    // 0x141e7d3a2: xor r8, rax
    r8 = t197;

    // 0x141e7d3a5: imul r8, rax
    r8 = t198;

    // 0x141e7d3a9: mov rcx, r8
    rcx = v10186;

    // 0x141e7d3ac: shr rcx, 0x3c
    rcx = t199;

    // 0x141e7d3b0: mov r9, r8
    r9 = v10186;

    // 0x141e7d3b3: shr r9, 0x20
    r9 = t200;

    // 0x141e7d3b7: shr r9, cl
    r9 = t201;

    // 0x141e7d3c4: xor rcx, rdi
    rcx = t202;

    // 0x141e7d3c7: xor r9, r8
    r9 = t203;

    // 0x141e7d3ca: imul r9, rax
    r9 = t204;

    // 0x141e7d3ce: xor r9, rsi
    r9 = t205;

    // 0x141e7d3db: xor rdi, r9
    rdi = t206;

    // 0x141e7d3de: mov r13, rbx
    r13 = v9629;

    // 0x141e7d3e4: mov r14, rdx
    r14 = v9289;

    // 0x141e7d3f8: sub rax, r15
    rax = v10275;

    // 0x141e7d405: or rdi, rcx
    rdi = t207;

    // 0x141e7d408: sete bl
    rbx = t208;

    // 0x141e7d415: mov r8, r10
    r8 = v10066;

    // 0x141e7d418: mov r11, r10
    r11 = v10066;

    // 0x141e7d41b: xor r8, rdi
    r8 = t209;

    // 0x141e7d41e: imul r8, rdi
    r8 = t210;

    // 0x141e7d422: mov rcx, r8
    rcx = v10319;

    // 0x141e7d425: shr rcx, 0x3c
    rcx = t211;

    // 0x141e7d429: mov r9, r8
    r9 = v10319;

    // 0x141e7d42c: shr r9, 0x20
    r9 = t212;

    // 0x141e7d430: shr r9, cl
    r9 = t213;

    // 0x141e7d433: xor r9, r8
    r9 = t214;

    // 0x141e7d436: imul r9, rdi
    r9 = t215;

    // 0x141e7d43d: xor r9, rsi
    r9 = t216;

    // 0x141e7d44f: sete dil
    rdi = t217;

    // 0x141e7d453: mov r10, rdi
    r10 = v10390;

    // 0x141e7d460: mov r9, r11
    r9 = v10310;

    // 0x141e7d463: xor r9, r8
    r9 = t218;

    // 0x141e7d466: imul r9, r8
    r9 = t219;

    // 0x141e7d46a: mov rcx, r9
    rcx = v10405;

    // 0x141e7d46d: shr rcx, 0x3c
    rcx = t220;

    // 0x141e7d471: mov rdi, r9
    rdi = v10405;

    // 0x141e7d474: shr rdi, 0x20
    rdi = t221;

    // 0x141e7d478: shr rdi, cl
    rdi = t222;

    // 0x141e7d482: mov rdx, r10
    rdx = v10436;

    // 0x141e7d489: xor rdi, r9
    rdi = t223;

    // 0x141e7d48c: imul rdi, r8
    rdi = t224;

    // 0x141e7d490: xor rdi, rsi
    rdi = t225;

    // 0x141e7d493: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6563;

    // 0x141e7d49a: add rcx, r15
    rcx = v10474;

    // 0x141e7d4a1: add r15, rax
    r15 = v10293;

    // 0x141e7d4a4: sub rdi, r15
    rdi = v10467;

    // 0x141e7d4b1: mov r11, qword ptr [rbp - 0x88]
    r11 = v6834;

    // 0x141e7d4b8: mov r10, r11
    r10 = v10513;

    // 0x141e7d4bb: xor r10, r8
    r10 = v10511;

    // 0x141e7d4c2: mov rcx, r10
    rcx = v10524;

    // 0x141e7d4c9: mov r9, r10
    r9 = v10524;

    // 0x141e7d4dd: add rsi, rdi
    rsi = t226;

    // 0x141e7d4f1: mov r10, r11
    r10 = v10513;

    // 0x141e7d4f4: xor r10, rdi
    r10 = v10574;

    // 0x141e7d4fb: mov rcx, r10
    rcx = v10585;

    // 0x141e7d502: mov r8, r10
    r8 = v10585;

    // 0x141e7d520: mov r10, r11
    r10 = v10513;

    // 0x141e7d523: mov r14, r11
    r14 = v10513;

    // 0x141e7d526: xor r10, rdi
    r10 = v10632;

    // 0x141e7d52d: mov rcx, r10
    rcx = v10645;

    // 0x141e7d534: mov r11, r10
    r11 = v10645;

    // 0x141e7d56c: add r15, rsi
    r15 = v10710;

    // 0x141e7d579: sub r9, r15
    r9 = v10731;

    // 0x141e7d598: mov r10, r14
    r10 = v10636;

    // 0x141e7d59b: mov r13, r14
    r13 = v10636;

    // 0x141e7d59e: xor r10, rdi
    r10 = v10767;

    // 0x141e7d5a5: mov rcx, r10
    rcx = v10780;

    // 0x141e7d5ac: mov r11, r10
    r11 = v10780;

    // 0x141e7d5dd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9237;

    // 0x141e7d5f9: mov rdi, r13
    rdi = v10771;

    // 0x141e7d5fc: xor rdi, rdx
    rdi = v10868;

    // 0x141e7d603: mov rcx, rdi
    rcx = v10879;

    // 0x141e7d60a: mov r10, rdi
    r10 = v10879;

    // 0x141e7d61e: sub r10, r15
    r10 = v10919;

    // 0x141e7d621: sub r10, r9
    r10 = v10926;

    // 0x141e7d63b: mov r10, r11
    r10 = v10855;

    // 0x141e7d63e: xor r10, r8
    r10 = v10952;

    // 0x141e7d645: mov rcx, r10
    rcx = v10963;

    // 0x141e7d64c: mov rdx, r10
    rdx = v10963;

    // 0x141e7d663: mov r12, r11
    r12 = v10855;

    // 0x141e7d666: xor r12, rbx
    r12 = v10999;

    // 0x141e7d66d: mov rcx, r12
    rcx = v11010;

    // 0x141e7d674: mov r10, r12
    r10 = v11010;

    // 0x141e7d696: mov rbx, r11
    rbx = v10855;

    // 0x141e7d699: xor rbx, r8
    rbx = v11061;

    // 0x141e7d6a0: mov rcx, rbx
    rcx = v11072;

    // 0x141e7d6a7: mov r12, rbx
    r12 = v11072;

    // 0x141e7d6e2: mov rbx, r11
    rbx = v10855;

    // 0x141e7d6e5: xor rbx, r10
    rbx = v11144;

    // 0x141e7d6ec: mov rcx, rbx
    rcx = v11155;

    // 0x141e7d6f3: mov r12, rbx
    r12 = v11155;

    // 0x141e7d727: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7492;

    // 0x141e7d72d: mov r12, rdx
    r12 = v11239;

    // 0x141e7d730: mov r8, qword ptr [rbp - 8]
    r8 = v9182;

    // 0x141e7d737: add r15, r9
    r15 = v10754;

    // 0x141e7d73a: add r15, rdi
    r15 = v11222;

    // 0x141e7d747: sub rcx, r15
    rcx = v11273;

    // 0x141e7d74e: add r15, rcx
    r15 = v11283;

    // 0x141e7d75b: sub rdx, r15
    rdx = v11295;

    // 0x141e7d75e: add rax, qword ptr [rbp - 0x20]
    rax = v10476;

    // 0x141e7d762: add rax, rsi
    rax = v11305;

    // 0x141e7d765: add rax, r9
    rax = v11313;

    // 0x141e7d768: add rax, rdi
    rax = v11321;

    // 0x141e7d76b: add rax, rcx
    rax = v11329;

    // 0x141e7d778: add rcx, rax
    rcx = t227;

    // 0x141e7d783: mov r15, rax
    r15 = v11355;

    // 0x141e7d786: add rcx, rdx
    rcx = v11347;

    // 0x141e7d792: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6767;

    // 0x141e7d799: mov r8d, r10d
    r8 = t228;

    // 0x141e7d79c: and r8d, esi
    r8 = t229;

    // 0x141e7d7a5: mov eax, r10d
    rax = t230;

    // 0x141e7d7a8: and eax, r9d
    rax = t231;

    // 0x141e7d7ab: add eax, eax
    rax = t232;

    // 0x141e7d7ad: add r9d, r10d
    r9 = t233;

    // 0x141e7d7b0: and r9d, esi
    r9 = t234;

    // 0x141e7d7b3: neg eax
    rax = t235;

    // 0x141e7d7b5: add eax, r10d
    rax = t236;

    // 0x141e7d7b8: add eax, 0x1d7f85
    rax = t237;

    // 0x141e7d7bd: and eax, esi
    rax = t238;

    // 0x141e7d7bf: mov rcx, r10
    rcx = v11384;

    // 0x141e7d7c2: shr rcx, 0x16
    rcx = t239;

    // 0x141e7d7c6: mov edx, ecx
    rdx = t240;

    // 0x141e7d7c8: and edx, esi
    rdx = t241;

    // 0x141e7d7ca: mov rdi, r10
    rdi = v11384;

    // 0x141e7d7cd: mov r13, r10
    r13 = v11384;

    // 0x141e7d7d0: shr rdi, 0x15
    rdi = t242;

    // 0x141e7d7d4: and edi, 0x2899a6
    rdi = t243;

    // 0x141e7d7df: seta bl
    rbx = t244;

    // 0x141e7d7e5: adc ecx, 0x144cd3
    rcx = t245;

    // 0x141e7d7eb: mov r8d, ecx
    r8 = t245;

    // 0x141e7d7ee: sub r8d, edi
    r8 = t246;

    // 0x141e7d7f1: sub r8d, ebx
    r8 = t247;

    // 0x141e7d7f4: mov r9d, r8d
    r9 = t247;

    // 0x141e7d7f7: shl r8, 0x16
    r8 = t248;

    // 0x141e7d7fb: or rax, r8
    rax = t249;

    // 0x141e7d7fe: and r9d, esi
    r9 = t250;

    // 0x141e7d801: and ecx, esi
    rcx = t251;

    // 0x141e7d803: mov rsi, r10
    rsi = v11384;

    // 0x141e7d806: shr rsi, 0x2c
    rsi = t252;

    // 0x141e7d80a: mov r8, r10
    r8 = v11384;

    // 0x141e7d80d: shr r8, 0x2b
    r8 = t253;

    // 0x141e7d811: and r8d, 0xa4f86
    r8 = t254;

    // 0x141e7d81e: seta r10b
    r10 = t255;

    // 0x141e7d822: or edi, ebx
    rdi = t256;

    // 0x141e7d824: neg edi
    rdi = t257;

    // 0x141e7d82f: sete r9b
    r9 = t258;

    // 0x141e7d833: and r9d, ebx
    r9 = t259;

    // 0x141e7d836: or r9d, r10d
    r9 = t260;

    // 0x141e7d839: or r9d, r8d
    r9 = t261;

    // 0x141e7d83e: adc esi, 0
    rsi = t262;

    // 0x141e7d841: sub esi, r9d
    rsi = t263;

    // 0x141e7d84e: and rdx, rax
    rdx = t264;

    // 0x141e7d851: add esi, 0xd27c3
    rsi = t265;

    // 0x141e7d857: shl rsi, 0x2c
    rsi = t266;

    // 0x141e7d85b: or rdx, rsi
    rdx = t267;

    // 0x141e7d85e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6578;

    // 0x141e7d86c: or rax, qword ptr [rbp - 0x70]
    rax = v6712;

    // 0x141e7d870: mov r10, qword ptr [rbp - 0x18]
    r10 = v10436;

    // 0x141e7d874: or rax, r10
    rax = v11769;

    // 0x141e7d87b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6754;

    // 0x141e7d882: sub r9, rdx
    r9 = t268;

    // 0x141e7d885: imul rax, r9
    rax = v11798;

    // 0x141e7d889: add rdx, rax
    rdx = t269;

    // 0x141e7d88c: or r14, qword ptr [rbp - 0x28]
    r14 = v10741;

    // 0x141e7d898: mov rsi, r11
    rsi = v10855;

    // 0x141e7d89e: sub rsi, rdx
    rsi = t270;

    // 0x141e7d8a3: mov r8, rdi
    r8 = v11754;

    // 0x141e7d8ac: mov rdi, r11
    rdi = v10855;

    // 0x141e7d8b6: sub rdi, rdx
    rdi = t270;

    // 0x141e7d8b9: add rdx, rsi
    rdx = v11810;

    // 0x141e7d8bc: sub rdi, rsi
    rdi = v11891;

    // 0x141e7d8bf: add rsi, rax
    rsi = v11806;

    // 0x141e7d8c2: sub r9, rsi
    r9 = t271;

    // 0x141e7d8c9: add rdx, rdi
    rdx = v11899;

    // 0x141e7d8cc: sub r9, rdi
    r9 = v11923;

    // 0x141e7d8d3: add r9, rdx
    r9 = v11935;

    // 0x141e7d8f4: xor rax, qword ptr [rbp - 0xd0]
    rax = t272;

    // 0x141e7d8fb: mov rcx, rax
    rcx = v11993;

    // 0x141e7d8fe: sub rcx, r13
    rcx = t273;

    // 0x141e7d905: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6793;

    // 0x141e7d909: mov r8, rdi
    r8 = v12014;

    // 0x141e7d90c: sub r8, r13
    r8 = t274;

    // 0x141e7d90f: sub r8, rcx
    r8 = v12018;

    // 0x141e7d916: add r8, rcx
    r8 = v12010;

    // 0x141e7d919: lea rcx, [r8 + r13]
    rcx = v11493;

    // 0x141e7d924: add r8, rcx
    r8 = v12046;

    // 0x141e7d927: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6899;

    // 0x141e7d92e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8371;

    // 0x141e7d932: sub rcx, rdx
    rcx = v12068;

    // 0x141e7d935: mov r9, qword ptr [rbp - 0x40]
    r9 = v10257;

    // 0x141e7d93d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6780;

    // 0x141e7d941: sub rsi, rdx
    rsi = v12086;

    // 0x141e7d944: add rdx, rcx
    rdx = v12082;

    // 0x141e7d947: sub rsi, rcx
    rsi = v12088;

    // 0x141e7d94e: mov rcx, r14
    rcx = v11818;

    // 0x141e7d951: or rcx, r10
    rcx = v11776;

    // 0x141e7d954: or rcx, r15
    rcx = v11361;

    // 0x141e7d965: or rcx, r12
    rcx = v11246;

    // 0x141e7d96c: mov rbx, rcx
    rbx = v12161;

    // 0x141e7d973: add rsi, rdx
    rsi = v12096;

    // 0x141e7d97a: mov ecx, dword ptr [rbp - 0xa0]
    rcx = t275;

    // 0x141e7d980: sub rcx, r11
    rcx = v12205;

    // 0x141e7d987: add rcx, r11
    rcx = v10855;

    // 0x141e7d98a: mov rsi, rdi
    rsi = v12014;

    // 0x141e7d98d: sub rsi, rcx
    rsi = v12227;

    // 0x141e7d990: mov rdx, rsi
    rdx = v12229;

    // 0x141e7d997: sub rax, rcx
    rax = v11993;

    // 0x141e7d99a: add rcx, rdx
    rcx = v12239;

    // 0x141e7d99d: sub rax, rdx
    rax = v12243;

    // 0x141e7d9a0: sub rsi, rdx
    rsi = v12229;

    // 0x141e7d9a7: add rcx, rax
    rcx = v12275;

    // 0x141e7d9aa: sub rsi, rax
    rsi = v12267;

    // 0x141e7d9ad: or r12, r15
    r12 = v11361;

    // 0x141e7d9b4: add r12, rcx
    r12 = v12279;

    // 0x141e7d9be: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7162;

    // 0x141e7d9c5: mov rax, qword ptr [rbp - 0x68]
    rax = v8356;

    // 0x141e7d9c9: sub rdx, rax
    rdx = v12325;

    // 0x141e7d9cc: mov rcx, rbx
    rcx = v12172;

    // 0x141e7d9cf: or rcx, r9
    rcx = v12080;

    // 0x141e7d9da: add rdx, rax
    rdx = v12327;

    // 0x141e7d9e4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6873;

    // 0x141e7d9eb: or eax, ecx
    rax = t276;

    // 0x141e7d9ed: lea r15d, [r11 + rcx]
    r15 = t277;

    // 0x141e7d9f1: mov edx, r15d
    rdx = t277;

    // 0x141e7da07: mov ebx, ecx
    rbx = t278;

    // 0x141e7da09: and ebx, eax
    rbx = t279;

    // 0x141e7da0b: and edx, eax
    rdx = t280;

    // 0x141e7da0d: mov r13d, edx
    r13 = t280;

    // 0x141e7da19: mov rsi, r11
    rsi = v10855;

    // 0x141e7da2a: mov rdx, rcx
    rdx = v12382;

    // 0x141e7da2d: shr rdx, 0x1c
    rdx = t281;

    // 0x141e7da38: mov r12d, edx
    r12 = t282;

    // 0x141e7da3b: and r12d, eax
    r12 = t283;

    // 0x141e7da40: or edi, edx
    rdi = t284;

    // 0x141e7da42: lea r10d, [rsi + rdx]
    r10 = t285;

    // 0x141e7da46: mov edx, r10d
    rdx = t285;

    // 0x141e7da59: seta r14b
    r14 = t286;

    // 0x141e7da5d: shr rcx, 0x38
    rcx = t287;

    // 0x141e7da65: lea r9d, [r11 + rcx]
    r9 = t288;

    // 0x141e7da69: or r11b, cl
    r11 = t289;

    // 0x141e7da6c: sub r9b, r11b
    r9 = t290;

    // 0x141e7da6f: sub edx, r14d
    rdx = t291;

    // 0x141e7da72: lea r11d, [rdx + rax]
    r11 = t291;

    // 0x141e7da76: mov ebx, r11d
    rbx = t291;

    // 0x141e7da7f: and ebx, r13d
    rbx = t292;

    // 0x141e7da82: shl r11, 0x1c
    r11 = t293;

    // 0x141e7da86: or r11, r15
    r11 = v12626;

    // 0x141e7da89: lea ecx, [rax + r10]
    rcx = t285;

    // 0x141e7da8d: and ecx, r13d
    rcx = t294;

    // 0x141e7da93: seta r12b
    r12 = t295;

    // 0x141e7daae: seta cl
    rcx = t296;

    // 0x141e7dab1: add edi, r14d
    rdi = t297;

    // 0x141e7dab4: neg edi
    rdi = t298;

    // 0x141e7dabc: sete bl
    rbx = t299;

    // 0x141e7dabf: and r14b, bl
    r14 = t300;

    // 0x141e7dac2: or cl, r14b
    rcx = t301;

    // 0x141e7dac5: sub al, cl
    rax = t302;

    // 0x141e7dac7: movzx eax, al
    rax = t303;

    // 0x141e7daca: shl rax, 0x38
    rax = t304;

    // 0x141e7dad8: and r11, rcx
    r11 = t305;

    // 0x141e7dadb: sub r11, qword ptr [rbp - 0xa0]
    r11 = t306;

    // 0x141e7dae2: add r11, rax
    r11 = t307;

    // 0x141e7daec: mov eax, dword ptr [rbp - 0xac]
    rax = t280;

    // 0x141e7db02: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9453;

    // 0x141e7db0d: seta cl
    rcx = t308;

    // 0x141e7db10: add edx, ecx
    rdx = t309;

    // 0x141e7db12: mov esi, edx
    rsi = t309;

    // 0x141e7db14: shl rdx, 0x1c
    rdx = t310;

    // 0x141e7db18: or rdx, r15
    rdx = v12834;

    // 0x141e7db20: and esi, edi
    rsi = t311;

    // 0x141e7db22: add r10d, ecx
    r10 = t312;

    // 0x141e7db25: and r10d, edi
    r10 = t313;

    // 0x141e7db2f: seta bl
    rbx = t314;

    // 0x141e7db32: mov rdi, qword ptr [rbp - 0x120]
    rdi = v9560;

    // 0x141e7db39: mov r15, qword ptr [rbp - 0x118]
    r15 = v9671;

    // 0x141e7db40: mov r12, qword ptr [rbp - 0x110]
    r12 = v9945;

    // 0x141e7db4b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v12485;

    // 0x141e7db52: add edi, ecx
    rdi = t315;

    // 0x141e7db5a: sete dil
    rdi = t316;

    // 0x141e7db5e: and cl, dil
    rcx = t317;

    // 0x141e7db61: or cl, bl
    rcx = t318;

    // 0x141e7db63: add cl, r9b
    rcx = t318;

    // 0x141e7db69: mov r12, qword ptr [rbp - 0x140]
    r12 = v6526;

    // 0x141e7db70: mov r10, qword ptr [rbp - 8]
    r10 = v11363;

    // 0x141e7db78: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11955;

    // 0x141e7db86: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12185;

    // 0x141e7db8f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12306;

    // 0x141e7db9b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12361;

    // 0x141e7dba7: seta bl
    rbx = t319;

    // 0x141e7dbaa: or bl, r14b
    rbx = t320;

    // 0x141e7dbb7: and rdx, rsi
    rdx = t321;

    // 0x141e7dbba: sub cl, bl
    rcx = t322;

    // 0x141e7dbbc: movzx ecx, cl
    rcx = t323;

    // 0x141e7dbbf: shl rcx, 0x38
    rcx = t324;

    // 0x141e7dbc3: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6821;

    // 0x141e7dbca: sub rdx, r9
    rdx = t325;

    // 0x141e7dbcd: add rdx, rcx
    rdx = t326;

    // 0x141e7dbd0: sub rdx, r11
    rdx = v13077;

    // 0x141e7dbd3: mov r13, qword ptr [rbp - 0x100]
    r13 = v11246;

    // 0x141e7dbde: add rdx, r11
    rdx = v12794;

    // 0x141e7dbe1: mov rcx, r9
    rcx = v13067;

    // 0x141e7dbe4: add rcx, rdx
    rcx = v13107;

    // 0x141e7dbea: mov r14, qword ptr [rbp - 0x108]
    r14 = v11361;

    // 0x141e7dbf5: add rdx, rcx
    rdx = v13109;

    // 0x141e7dc02: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7162;

    // 0x141e7dc1b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v7338;

    // 0x141e7dc22: add rdi, rsi
    rdi = v13153;

    // 0x141e7dc25: add rsi, qword ptr [rbp - 0x88]
    rsi = v6834;

    // 0x141e7dc2c: mov r15, qword ptr [rbp - 0x40]
    r15 = v10257;

    // 0x141e7dc34: add rcx, rdi
    rcx = v13173;

    // 0x141e7dc37: sub rsi, rdi
    rsi = v13163;

    // 0x141e7dc3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v12161;

    // 0x141e7dc42: add rsi, rcx
    rsi = v13177;

    // 0x141e7dc45: mov edi, r9d
    rdi = t327;

    // 0x141e7dc48: and edi, 0x7ff
    rdi = t328;

    // 0x141e7dc4e: shl edi, 3
    rdi = t329;

    // 0x141e7dc51: mov ecx, r9d
    rcx = t330;

    // 0x141e7dc54: and ecx, 0x7f800
    rcx = t331;

    // 0x141e7dc5a: lea ebx, [rdi + rcx*8]
    rbx = t332;

    // 0x141e7dc5d: lea r8d, [rdi + rcx*8]
    r8 = t333;

    // 0x141e7dc61: add r8d, 0x30
    r8 = t334;

    // 0x141e7dc65: and r8d, 0x3ffff8
    r8 = t335;

    // 0x141e7dc6c: mov rcx, r9
    rcx = v13067;

    // 0x141e7dc6f: shr ecx, 0x13
    rcx = t336;

    // 0x141e7dc72: and ecx, 0x3ff
    rcx = t337;

    // 0x141e7dc78: mov r9, rcx
    r9 = v13271;

    // 0x141e7dc7f: seta cl
    rcx = t338;

    // 0x141e7dc8d: adc ecx, r9d
    rcx = t339;

    // 0x141e7dc98: shl ecx, 0x16
    rcx = t340;

    // 0x141e7dc9b: or ecx, r8d
    rcx = t341;

    // 0x141e7dc9e: mov rdx, rcx
    rdx = v13345;

    // 0x141e7dca1: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8386;

    // 0x141e7dca8: sub rdx, rsi
    rdx = v13352;

    // 0x141e7dcab: mov r9, r15
    r9 = v13171;

    // 0x141e7dcb2: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6847;

    // 0x141e7dcb9: sub rdi, rsi
    rdi = v13370;

    // 0x141e7dcbc: add rsi, rdx
    rsi = v13366;

    // 0x141e7dcbf: sub rdi, rdx
    rdi = v13372;

    // 0x141e7dcc6: mov r15, r11
    r15 = v13193;

    // 0x141e7dcc9: add rdi, rsi
    rdi = v13380;

    // 0x141e7dcd4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6754;

    // 0x141e7dcdb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6860;

    // 0x141e7dce2: sub rdi, rsi
    rdi = t342;

    // 0x141e7dce5: mov r11, qword ptr [rbp - 0x10]
    r11 = v11818;

    // 0x141e7dce9: mov rdx, r11
    rdx = v13433;

    // 0x141e7dcec: mov r8, qword ptr [rbp - 0x70]
    r8 = v11778;

    // 0x141e7dcf0: or rdx, r8
    rdx = v13437;

    // 0x141e7dcf3: or rdx, r14
    rdx = v13439;

    // 0x141e7dcf6: or rdx, r13
    rdx = v13446;

    // 0x141e7dcf9: imul rdx, rdi
    rdx = v13425;

    // 0x141e7dcfd: add rdx, rsi
    rdx = t343;

    // 0x141e7dd08: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6873;

    // 0x141e7dd0f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8326;

    // 0x141e7dd16: sub rdx, rsi
    rdx = v13483;

    // 0x141e7dd1e: add rdx, rsi
    rdx = v13485;

    // 0x141e7dd29: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8341;

    // 0x141e7dd2d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6767;

    // 0x141e7dd34: sub rdi, rdx
    rdi = v13520;

    // 0x141e7dd3b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6886;

    // 0x141e7dd42: sub rsi, rdx
    rsi = v13534;

    // 0x141e7dd45: add rdx, rdi
    rdx = v13530;

    // 0x141e7dd48: sub rsi, rdi
    rsi = v13536;

    // 0x141e7dd4f: add rsi, rdx
    rsi = v13544;

    // 0x141e7dd5a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6563;

    // 0x141e7dd61: sub rsi, rax
    rsi = v13583;

    // 0x141e7dd6e: add rdx, rsi
    rdx = t344;

    // 0x141e7dd71: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6899;

    // 0x141e7dd78: sub rsi, rcx
    rsi = t345;

    // 0x141e7dd7b: mov rdi, r8
    rdi = v13437;

    // 0x141e7dd7e: imul rdi, rsi
    rdi = v13605;

    // 0x141e7dd82: add rcx, rdi
    rcx = t346;

    // 0x141e7dd85: mov r8, r11
    r8 = v13433;

    // 0x141e7dd88: or r8, r13
    r8 = v13093;

    // 0x141e7dd8f: add rdx, rax
    rdx = v12819;

    // 0x141e7dd92: sub rax, rcx
    rax = t347;

    // 0x141e7dd99: sub rsi, rdi
    rsi = t348;

    // 0x141e7dd9c: add rcx, rax
    rcx = v13619;

    // 0x141e7dd9f: sub rsi, rax
    rsi = v13660;

    // 0x141e7dda6: add rsi, rcx
    rsi = v13668;

    // 0x141e7dde6: mov r8, qword ptr [rbp - 0x38]
    r8 = v6808;

    // 0x141e7dded: add rax, qword ptr [rbp - 0x20]
    rax = t349;

    // 0x141e7de03: mov rsi, r9
    rsi = v13364;

    // 0x141e7de22: add rcx, rsi
    rcx = v13793;

    // 0x141e7de2a: sub rsi, rcx
    rsi = v13789;

    // 0x141e7de37: add rdx, rsi
    rdx = v13815;

    // 0x141e7de3f: mov rdi, r13
    rdi = v13093;

    // 0x141e7de42: or rdi, qword ptr [rbp - 0x30]
    rdi = v10861;

    // 0x141e7de46: sub rsi, rdx
    rsi = v13807;

    // 0x141e7de49: mov r9, rsi
    r9 = v13838;

    // 0x141e7de56: add rsi, r9
    rsi = v13848;

    // 0x141e7de5d: sub r9, rsi
    r9 = v13846;

    // 0x141e7de6a: add rdi, r9
    rdi = v13870;

    // 0x141e7de71: add rax, r8
    rax = v13750;

    // 0x141e7de74: add rax, rcx
    rax = v13884;

    // 0x141e7de77: add rax, rdx
    rax = v13892;

    // 0x141e7de7a: add rax, rsi
    rax = v13900;

    // 0x141e7de7d: add rax, rdi
    rax = v13908;

    // 0x141e7de8a: add rcx, r10
    rcx = t350;

    // 0x141e7de8d: add rcx, rax
    rcx = t351;

    // 0x141e7de97: pop rbp
    rbp = v6536;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13729;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13760;

    // 0x14038d65a: mov rsp, r12
    rsp = v12952;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t352;
    zmm0 = t353;
    zmm0 = t354;
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t357;

    // 0x14038d691: mov r12, rsp
    r12 = v14758;

    // 0x142522bc5: mov rax, qword ptr [r12]
    rax = v12954;

    // 0x142522bd3: add rcx, rax
    rcx = t358;

    // 0x142522be4: add rdx, rax
    rdx = t359;

    // 0x142522bef: add rcx, qword ptr [r12 + 0xc0]
    rcx = t360;

    // 0x142522c01: add rax, rcx
    rax = t361;

    // 0x14188dc1b: mov rbp, rsp
    rbp = v14850;

    // 0x14188dc2d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v14811;

    // 0x14188dc3f: xor rax, r13
    rax = t362;

    // 0x14188dc4f: seta bl
    rbx = t363;

    // 0x14188dc73: setb cl
    rcx = t364;

    // 0x14188dc79: or cl, bl
    rcx = t365;

    // 0x14188dc7b: movzx ecx, cl
    rcx = t366;

    // 0x14188dc7e: add rax, qword ptr [r12 + 0xa8]
    rax = t367;

    // 0x14188dc8d: sub rdx, rax
    rdx = t368;

    // 0x14188dc9a: add rdi, rdx
    rdi = t369;

    // 0x14188dc9d: imul rdi, rcx
    rdi = t370;

    // 0x14188dca1: add rdi, rax
    rdi = t371;

    // 0x14188dcad: mov r10, rsi
    r10 = v14872;

    // 0x14188dcba: mov r11, rsi
    r11 = v14872;

    // 0x14188dcbd: mov r14, rsi
    r14 = v14872;

    // 0x14188dcd5: mov rax, r8
    rax = v15037;

    // 0x14188dce3: mov rdi, r9
    rdi = v15050;

    // 0x14188dcea: add rdi, rcx
    rdi = v15004;

    // 0x14188dced: mov rsi, rdi
    rsi = v15063;

    // 0x14188dcf0: add rdi, rax
    rdi = v15043;

    // 0x14188dcfb: add rbx, rbx
    rbx = v15083;

    // 0x14188dd08: add rax, rdi
    rax = v15098;

    // 0x14188dd0b: mov rdx, rax
    rdx = v15100;

    // 0x14188dd0e: sub rax, rbx
    rax = v15100;

    // 0x14188dd2d: mov r10, r14
    r10 = v15010;

    // 0x14188dd51: mov r9, rdi
    r9 = v15073;

    // 0x14188dd64: mov r11, r8
    r11 = v15194;

    // 0x14188ddc6: mov rax, r9
    rax = v15306;

    // 0x14188ddc9: xor rax, rdx
    rax = v15372;

    // 0x14188ddd0: mov rcx, rax
    rcx = v15383;

    // 0x14188ddd7: mov rsi, rax
    rsi = v15383;

    // 0x14188ddee: mov r8, r9
    r8 = v15306;

    // 0x14188ddf1: xor r8, rdi
    r8 = v15419;

    // 0x14188ddf8: mov rcx, r8
    rcx = v15430;

    // 0x14188ddff: mov rax, r8
    rax = v15430;

    // 0x14188de21: mov r8, r9
    r8 = v15306;

    // 0x14188de24: mov r10, r9
    r10 = v15306;

    // 0x14188de27: xor r8, rdi
    r8 = v15481;

    // 0x14188de2e: mov rcx, r8
    rcx = v15494;

    // 0x14188de35: mov r9, r8
    r9 = v15494;

    // 0x14188de3c: shr r9, cl
    r9 = v15509;

    // 0x14188de6d: mov r8, r10
    r8 = v15485;

    // 0x14188de77: xor r8, rsi
    r8 = v15560;

    // 0x14188de7e: mov rcx, r8
    rcx = v15582;

    // 0x14188de85: mov r9, r8
    r9 = v15582;

    // 0x14188de8c: shr r9, cl
    r9 = v15597;

    // 0x14188deb9: mov r8, r10
    r8 = v15485;

    // 0x14188debc: xor r8, rdi
    r8 = v15654;

    // 0x14188dec3: mov rcx, r8
    rcx = v15665;

    // 0x14188deca: mov r9, r8
    r9 = v15665;

    // 0x14188df01: mov rcx, qword ptr [r12]
    rcx = v14790;

    // 0x14188df05: add rcx, r15
    rcx = v15744;

    // 0x14188df1f: seta dl
    rdx = t372;

    // 0x14188df2c: mov r8, rax
    r8 = v15729;

    // 0x14188df2f: xor r8, rdi
    r8 = v15795;

    // 0x14188df36: mov rcx, r8
    rcx = v15806;

    // 0x14188df3d: mov rsi, r8
    rsi = v15806;

    // 0x14188df58: mov r8, rax
    r8 = v15729;

    // 0x14188df5b: xor r8, rdi
    r8 = v15846;

    // 0x14188df62: mov rcx, r8
    rcx = v15857;

    // 0x14188df69: mov r9, r8
    r9 = v15857;

    // 0x14188df8a: mov r10, rcx
    r10 = v15906;

    // 0x14188df9e: mov r8, rax
    r8 = v15729;

    // 0x14188dfa1: xor r8, rdi
    r8 = v15926;

    // 0x14188dfa8: mov rcx, r8
    rcx = v15937;

    // 0x14188dfaf: mov r9, r8
    r9 = v15937;

    // 0x14188dfb6: shr r9, cl
    r9 = v15952;

    // 0x14188dfd0: mov r8, rcx
    r8 = v15986;

    // 0x14188dfda: mov ecx, r13d
    rcx = t373;

    // 0x14188dfdd: and ecx, edx
    rcx = t374;

    // 0x14188dfe6: mov r14, r15
    r14 = v15740;

    // 0x14188dffd: sub r13, r15
    r13 = v16049;

    // 0x14188e000: imul r13, rcx
    r13 = t375;

    // 0x14188e004: mov rcx, r10
    rcx = v15913;

    // 0x14188e017: mov r8, rax
    r8 = v15729;

    // 0x14188e01a: xor r8, rdi
    r8 = v16074;

    // 0x14188e021: mov rcx, r8
    rcx = v16085;

    // 0x14188e028: mov r9, r8
    r9 = v16085;

    // 0x14188e060: mov rbx, rdi
    rbx = v16165;

    // 0x14188e074: xor rax, rdx
    rax = v16185;

    // 0x14188e07b: mov rcx, rax
    rcx = v16194;

    // 0x14188e082: mov rdi, rax
    rdi = v16194;

    // 0x14188e0a8: mov r8, r9
    r8 = v16241;

    // 0x14188e0ab: xor r8, rsi
    r8 = v16243;

    // 0x14188e0b2: mov rcx, r8
    rcx = v16254;

    // 0x14188e0b9: mov rax, r8
    rax = v16254;

    // 0x14188e0e5: mov r8, r9
    r8 = v16241;

    // 0x14188e0e8: xor r8, rdi
    r8 = v16315;

    // 0x14188e0ef: mov rcx, r8
    rcx = v16326;

    // 0x14188e0f6: mov rsi, r8
    rsi = v16326;

    // 0x14188e10d: mov r11, r9
    r11 = v16241;

    // 0x14188e110: xor r11, r10
    r11 = v16362;

    // 0x14188e117: mov rcx, r11
    rcx = v16373;

    // 0x14188e11e: mov r8, r11
    r8 = v16373;

    // 0x14188e13d: mov r10, r9
    r10 = v16241;

    // 0x14188e140: xor r10, rdi
    r10 = v16417;

    // 0x14188e147: mov rcx, r10
    rcx = v16428;

    // 0x14188e14e: mov r11, r10
    r11 = v16428;

    // 0x14188e15f: mov r10, r14
    r10 = v16030;

    // 0x14188e162: sub r10, r13
    r10 = t376;

    // 0x14188e165: add r12, r10
    r12 = t377;

    // 0x14188e16c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14874;

    // 0x14188e170: mov dl, byte ptr [rbp - 0x10]
    rdx = t378;

    // 0x14188e173: and cl, dl
    rcx = t379;

    // 0x14188e175: sub r10, r12
    r10 = v16470;

    // 0x14188e182: add rdi, r10
    rdi = t380;

    // 0x14188e185: movzx ecx, cl
    rcx = t381;

    // 0x14188e18c: imul rdi, rcx
    rdi = t382;

    // 0x14188e190: mov r14, rdi
    r14 = v16534;

    // 0x14188e1b8: mov r11, rdi
    r11 = v16598;

    // 0x14188e1f6: xor r9, r8
    r9 = v16665;

    // 0x14188e1fd: mov rcx, r9
    rcx = v16674;

    // 0x14188e204: mov rdx, r9
    rdx = v16674;

    // 0x14188e20b: shr rdx, cl
    rdx = v16689;

    // 0x14188e222: sub rdx, r15
    rdx = v16734;

    // 0x14188e229: add r12, r13
    r12 = v16059;

    // 0x14188e22c: mov rax, rdx
    rax = v16741;

    // 0x14188e22f: sub rax, r12
    rax = t383;

    // 0x14188e236: sub rax, r14
    rax = t384;

    // 0x14188e243: add r8, rax
    r8 = t385;

    // 0x14188e24a: lea rcx, [r14 + r8]
    rcx = v16538;

    // 0x14188e252: mov rax, r10
    rax = v16501;

    // 0x14188e255: sub rax, rcx
    rax = t386;

    // 0x14188e262: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v14872;

    // 0x14188e269: mov rbx, rsi
    rbx = v16836;

    // 0x14188e26c: xor rbx, r11
    rbx = v16834;

    // 0x14188e273: mov rcx, rbx
    rcx = v16847;

    // 0x14188e27a: mov r9, rbx
    r9 = v16847;

    // 0x14188e28e: add r13, rax
    r13 = t387;

    // 0x14188e2a2: mov rbx, rsi
    rbx = v16836;

    // 0x14188e2a5: xor rbx, r11
    rbx = v16897;

    // 0x14188e2ac: mov rcx, rbx
    rcx = v16908;

    // 0x14188e2b3: mov rdx, rbx
    rdx = v16908;

    // 0x14188e2de: mov rbx, rsi
    rbx = v16836;

    // 0x14188e2e1: xor rbx, r9
    rbx = v16964;

    // 0x14188e2e8: mov rcx, rbx
    rcx = v16975;

    // 0x14188e2ef: mov r15, rbx
    r15 = v16975;

    // 0x14188e310: mov al, byte ptr [rbp - 0x18]
    rax = t388;

    // 0x14188e313: mov ebx, eax
    rbx = t389;

    // 0x14188e315: and bl, byte ptr [rbp - 0x28]
    rbx = t390;

    // 0x14188e318: movzx r9d, bl
    r9 = t391;

    // 0x14188e320: imul r13, r9
    r13 = t392;

    // 0x14188e327: sete bl
    rbx = t393;

    // 0x14188e334: mov r14, rsi
    r14 = v16836;

    // 0x14188e337: xor r14, r9
    r14 = v17071;

    // 0x14188e33e: mov rcx, r14
    rcx = v17082;

    // 0x14188e345: mov r11, r14
    r11 = v17082;

    // 0x14188e356: and bl, al
    rbx = t393;

    // 0x14188e36b: mov rax, qword ptr [rbp - 0x30]
    rax = v14767;

    // 0x14188e36f: mov r9, qword ptr [rax + 8]
    r9 = v12967;

    // 0x14188e373: mov rcx, qword ptr [rax + 0x100]
    rcx = v13464;

    // 0x14188e39a: mov rax, qword ptr [rbp - 0x20]
    rax = v14974;

    // 0x14188e39e: mov r11, qword ptr [rbp - 0x38]
    r11 = v15354;

    // 0x14188e3ba: mov rax, rsi
    rax = v16836;

    // 0x14188e3bd: xor rax, r11
    rax = v17213;

    // 0x14188e3c4: mov rcx, rax
    rcx = v17224;

    // 0x14188e3cb: mov rbx, rax
    rbx = v17224;

    // 0x14188e3df: add rbx, r10
    rbx = t394;

    // 0x14188e3e2: sub rbx, qword ptr [rbp - 0x50]
    rbx = t395;

    // 0x14188e3e6: sub rbx, r8
    rbx = v17279;

    // 0x14188e3e9: sub rbx, r13
    rbx = t396;

    // 0x14188e3f6: add rcx, rbx
    rcx = t397;

    // 0x14188e3f9: add r12, qword ptr [rbp - 0x40]
    r12 = t398;

    // 0x14188e3fd: add r12, qword ptr [rbp - 0x58]
    r12 = t399;

    // 0x14188e401: add r12, r13
    r12 = t400;

    // 0x14188e40e: add rax, r12
    rax = t401;

    // 0x14188e415: add rax, rcx
    rax = v17339;

    // 0x14188e418: add r15, rax
    r15 = t402;

    // 0x14188e429: mov r8, qword ptr [rbp - 0x28]
    r8 = v14874;

    // 0x14188e430: setb cl
    rcx = t403;

    // 0x14188e43d: xor r10, r8
    r10 = t404;

    // 0x14188e440: sub r9, r10
    r9 = t405;

    // 0x14188e44d: add rbx, r9
    rbx = t406;

    // 0x14188e450: mov r15, qword ptr [rbp - 0x70]
    r15 = v16636;

    // 0x14188e454: mov rdx, r15
    rdx = v17419;

    // 0x14188e457: mov r11, qword ptr [rbp - 0x78]
    r11 = v16585;

    // 0x14188e45e: mov r9, rdi
    r9 = v16618;

    // 0x14188e467: mov r12b, byte ptr [rbp - 1]
    r12 = t407;

    // 0x14188e46b: or dil, r12b
    rdi = t408;

    // 0x14188e46e: or dil, r15b
    rdi = t409;

    // 0x14188e471: mov edx, r8d
    rdx = t410;

    // 0x14188e474: xor dl, 1
    rdx = t411;

    // 0x14188e477: movzx r8d, dl
    r8 = t412;

    // 0x14188e47b: mov edx, r8d
    rdx = t412;

    // 0x14188e47e: or dl, r12b
    rdx = t413;

    // 0x14188e481: and dil, dl
    rdi = t414;

    // 0x14188e484: mov rdx, r14
    rdx = v17206;

    // 0x14188e487: mov r15, qword ptr [rbp - 0x48]
    r15 = v17045;

    // 0x14188e48b: or rdx, r15
    rdx = v17496;

    // 0x14188e48e: movzx r11d, dil
    r11 = t415;

    // 0x14188e492: or r11, rdx
    r11 = t416;

    // 0x14188e495: imul r11, rbx
    r11 = t417;

    // 0x14188e4a3: add rdi, r10
    rdi = t418;

    // 0x14188e4a6: add rdi, r11
    rdi = t419;

    // 0x14188e4a9: mov ebx, r15d
    rbx = t391;

    // 0x14188e4ac: or bl, r12b
    rbx = t420;

    // 0x14188e4af: movzx r10d, bl
    r10 = t421;

    // 0x14188e4b3: or r10, r14
    r10 = v17549;

    // 0x14188e4b6: or r9, r10
    r9 = t422;

    // 0x14188e4c3: imul r11, r9
    r11 = t423;

    // 0x14188e4d1: add r9, r11
    r9 = t424;

    // 0x14188e4dc: mov r11d, r8d
    r11 = t412;

    // 0x14188e4df: and r11d, 1
    r11 = t425;

    // 0x14188e4e3: mov r13, qword ptr [rbp - 0x10]
    r13 = v16705;

    // 0x14188e4e7: or r11, r13
    r11 = v17588;

    // 0x14188e4ea: or r11, r10
    r11 = t426;

    // 0x14188e4ed: mov rbx, qword ptr [rbp - 0x38]
    rbx = v15354;

    // 0x14188e4f4: imul rsi, r11
    rsi = t427;

    // 0x14188e4f8: add rsi, rbx
    rsi = t428;

    // 0x14188e4fb: mov r10, rsi
    r10 = v17625;

    // 0x14188e4fe: mov r11, qword ptr [rbp - 0x98]
    r11 = v16141;

    // 0x14188e50c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v17157;

    // 0x14188e510: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17170;

    // 0x14188e514: sub rbx, rsi
    rbx = v17644;

    // 0x14188e517: or r8b, cl
    r8 = t429;

    // 0x14188e521: mov r12, qword ptr [rbp - 0x30]
    r12 = v14767;

    // 0x14188e53e: setne al
    rax = t430;

    // 0x14188e541: or al, cl
    rax = t431;

    // 0x14188e543: and al, r8b
    rax = t432;

    // 0x14188e546: mov r8, qword ptr [rbp - 0x80]
    r8 = v16521;

    // 0x14188e54a: or rdx, r8
    rdx = t433;

    // 0x14188e54d: movzx eax, al
    rax = t434;

    // 0x14188e550: or rax, r13
    rax = v17743;

    // 0x14188e553: or rax, rdx
    rax = t435;

    // 0x14188e556: imul rax, rbx
    rax = t436;

    // 0x14188e55a: add rax, rsi
    rax = v17759;

    // 0x14188e577: mov rdx, qword ptr [rbp - 0x88]
    rdx = v16030;

    // 0x14188e57e: sub rdx, rax
    rdx = v17796;

    // 0x14188e58b: add rcx, rdx
    rcx = v17806;

    // 0x14188e58e: add rax, qword ptr [rbp - 0x40]
    rax = v15746;

    // 0x14188e59c: add rdx, rax
    rdx = t437;

    // 0x14188e59f: imul rcx, r15
    rcx = t438;

    // 0x14188e5a3: add rdx, rcx
    rdx = t439;

    // 0x14188e5ae: mov rax, qword ptr [rbp - 0x90]
    rax = v16165;

    // 0x14188e5b5: or rax, qword ptr [rbp - 0xb8]
    rax = v16010;

    // 0x14188e5c6: imul rcx, rax
    rcx = t440;

    // 0x14188e5db: imul rdi, rax
    rdi = t441;

    // 0x14188e5e9: add rax, rdi
    rax = t442;

    // 0x14188e5ec: imul rax, r8
    rax = t443;

    // 0x14188e5f0: sub rdi, rax
    rdi = t444;

    // 0x14188e5fd: add rdx, rdi
    rdx = t445;

    // 0x14188e604: sub rdi, rdx
    rdi = v17900;

    // 0x14188e611: add rsi, rdi
    rsi = t446;

    // 0x14188e614: imul rsi, r15
    rsi = t447;

    // 0x14188e618: sub rdi, rsi
    rdi = t448;

    // 0x14188e61b: mov r8, rdi
    r8 = v17944;

    // 0x14188e628: add rdi, r8
    rdi = t449;

    // 0x14188e62f: add rax, rcx
    rax = t450;

    // 0x14188e632: add rax, rdx
    rax = v17968;

    // 0x14188e635: add rax, rsi
    rax = t451;

    // 0x14188e638: add rax, rdi
    rax = v17984;

    // 0x14188e645: add rcx, rax
    rcx = t452;

    // 0x14188e648: add rcx, qword ptr [rbp - 0x20]
    rcx = t453;

    // 0x14188e653: pop rbp
    rbp = v13950;

    // 0x140399a20: mov rsp, r12
    rsp = v17670;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17530;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12060;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v17581;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13131;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17633;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17763;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13688;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399a30: ret
    rsp = 0x7fff001ff090;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t475;
    *(uint8_t*)0x7fff001feece = t476;
    *(uint8_t*)0x7fff001feecd = t477;
    *(uint8_t*)0x7fff001feecc = t478;
    *(uint8_t*)0x7fff001feecb = t479;
    *(uint8_t*)0x7fff001feeca = t480;
    *(uint8_t*)0x7fff001feec9 = t481;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t489;
    *(uint8_t*)0x7fff001fef2e = t490;
    *(uint8_t*)0x7fff001fef2d = t491;
    *(uint8_t*)0x7fff001fef2c = t492;
    *(uint8_t*)0x7fff001fef2b = t493;
    *(uint8_t*)0x7fff001fef2a = t494;
    *(uint8_t*)0x7fff001fef29 = t495;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t496;
    *(uint8_t*)0x7fff001fef3e = t497;
    *(uint8_t*)0x7fff001fef3d = t498;
    *(uint8_t*)0x7fff001fef3c = t499;
    *(uint8_t*)0x7fff001fef3b = t500;
    *(uint8_t*)0x7fff001fef3a = t501;
    *(uint8_t*)0x7fff001fef39 = t502;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t503;
    *(uint8_t*)0x7fff001fef46 = t504;
    *(uint8_t*)0x7fff001fef45 = t505;
    *(uint8_t*)0x7fff001fef44 = t506;
    *(uint8_t*)0x7fff001fef43 = t507;
    *(uint8_t*)0x7fff001fef42 = t508;
    *(uint8_t*)0x7fff001fef41 = t509;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t510;
    *(uint8_t*)0x7fff001fef66 = t511;
    *(uint8_t*)0x7fff001fef65 = t512;
    *(uint8_t*)0x7fff001fef64 = t513;
    *(uint8_t*)0x7fff001fef63 = t514;
    *(uint8_t*)0x7fff001fef62 = t515;
    *(uint8_t*)0x7fff001fef61 = t516;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t517;
    *(uint8_t*)0x7fff001fef96 = t518;
    *(uint8_t*)0x7fff001fef95 = t519;
    *(uint8_t*)0x7fff001fef94 = t520;
    *(uint8_t*)0x7fff001fef93 = t521;
    *(uint8_t*)0x7fff001fef92 = t522;
    *(uint8_t*)0x7fff001fef91 = t523;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t524;
    *(uint8_t*)0x7fff001fef9e = t525;
    *(uint8_t*)0x7fff001fef9d = t526;
    *(uint8_t*)0x7fff001fef9c = t527;
    *(uint8_t*)0x7fff001fef9b = t528;
    *(uint8_t*)0x7fff001fef9a = t529;
    *(uint8_t*)0x7fff001fef99 = t530;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t531;
    *(uint8_t*)0x7fff001fefb6 = t532;
    *(uint8_t*)0x7fff001fefb5 = t533;
    *(uint8_t*)0x7fff001fefb4 = t534;
    *(uint8_t*)0x7fff001fefb3 = t535;
    *(uint8_t*)0x7fff001fefb2 = t536;
    *(uint8_t*)0x7fff001fefb1 = t537;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403cf5fb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426a5f68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426a5f79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140abf395: push rbp
    *(uint8_t*)0x7fff001fee37 = t510;
    *(uint8_t*)0x7fff001fee36 = t511;
    *(uint8_t*)0x7fff001fee35 = t512;
    *(uint8_t*)0x7fff001fee34 = t513;
    *(uint8_t*)0x7fff001fee33 = t514;
    *(uint8_t*)0x7fff001fee32 = t515;
    *(uint8_t*)0x7fff001fee31 = t516;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140abf3e1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x23308dac21fafa75;

    // 0x140abf3f2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x23308dac21fafa76;

    // 0x140abf407: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x3db8b219db83a674;

    // 0x140abf416: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2882;

    // 0x140abf424: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x3db8b219db83a673;

    // 0x140abf440: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf4e9174aeafc1381;

    // 0x140abf454: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf4e9174aeafc1382;

    // 0x140abf48d: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2957;

    // 0x140abf49a: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3029;

    // 0x140abf4e2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3108;

    // 0x140abf59a: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t538;
    *(uint8_t*)0x7fff001fed5e = t539;
    *(uint8_t*)0x7fff001fed5d = t540;
    *(uint8_t*)0x7fff001fed5c = t541;
    *(uint8_t*)0x7fff001fed5b = t542;
    *(uint8_t*)0x7fff001fed5a = t543;
    *(uint8_t*)0x7fff001fed59 = t544;
    *(uint64_t*)0x7fff001fed58 = v3240;

    // 0x140abf615: cmp r11, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x140abf61c: and r15d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x140abf70e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3066;

    // 0x140abf718: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3779;

    // 0x140abf74b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3829;

    // 0x140abf77e: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v3898;

    // 0x140abf785: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140abf78d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3927;

    // 0x140abf797: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t547;
    *(uint8_t*)0x7fff001fedbe = t548;
    *(uint8_t*)0x7fff001fedbd = t549;
    *(uint8_t*)0x7fff001fedbc = t550;
    *(uint8_t*)0x7fff001fedbb = t551;
    *(uint8_t*)0x7fff001fedba = t552;
    *(uint8_t*)0x7fff001fedb9 = t553;
    *(uint64_t*)0x7fff001fedb8 = v3940;

    // 0x140abf87e: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4207;

    // 0x140abf889: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4224;

    // 0x140abf8a0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3977;

    // 0x140abf8dc: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4324;

    // 0x140abf8f3: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4348;

    // 0x140abf926: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4419;

    // 0x140abf97b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v4513;

    // 0x140abfa1e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4702;

    // 0x140abfa39: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t561;
    *(uint8_t*)0x7fff001fedd6 = t562;
    *(uint8_t*)0x7fff001fedd5 = t563;
    *(uint8_t*)0x7fff001fedd4 = t564;
    *(uint8_t*)0x7fff001fedd3 = t565;
    *(uint8_t*)0x7fff001fedd2 = t566;
    *(uint8_t*)0x7fff001fedd1 = t567;
    *(uint64_t*)0x7fff001fedd0 = v4457;

    // 0x140abfa6b: cmp r11, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x140abfa7e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4820;

    // 0x140abfaae: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t569;
    *(uint8_t*)0x7fff001feda6 = t570;
    *(uint8_t*)0x7fff001feda5 = t571;
    *(uint8_t*)0x7fff001feda4 = t572;
    *(uint8_t*)0x7fff001feda3 = t573;
    *(uint8_t*)0x7fff001feda2 = t574;
    *(uint8_t*)0x7fff001feda1 = t575;
    *(uint64_t*)0x7fff001feda0 = v4889;

    // 0x140abfaf3: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t576;
    *(uint8_t*)0x7fff001fee16 = t577;
    *(uint8_t*)0x7fff001fee15 = t578;
    *(uint8_t*)0x7fff001fee14 = t579;
    *(uint8_t*)0x7fff001fee13 = t580;
    *(uint8_t*)0x7fff001fee12 = t581;
    *(uint8_t*)0x7fff001fee11 = t582;
    *(uint64_t*)0x7fff001fee10 = v4997;

    // 0x140abfb07: mov r9d, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x140abfb0a: and r9d, eax
    *(bytes<0>*)<sym> = t584;

    // 0x140abfb0d: mov ecx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x140abfb10: and ecx, 0x174bd737
    *(bytes<0>*)<sym> = t585;

    // 0x140abfb16: add ecx, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x140abfb18: lea r11d, [r14 + 0x374bd737]
    *(bytes<0>*)<sym> = t587;

    // 0x140abfb1f: and r11d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x140abfb22: neg ecx
    *(bytes<0>*)<sym> = t589;

    // 0x140abfb24: lea edx, [r14 + rcx]
    *(bytes<0>*)<sym> = t590;

    // 0x140abfb28: add edx, 0x374bd737
    *(bytes<0>*)<sym> = t591;

    // 0x140abfb2e: and edx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x140abfb37: mov edi, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x140abfb39: and edi, eax
    *(bytes<0>*)<sym> = t594;

    // 0x140abfb42: and esi, 0x1d86ac39
    *(bytes<0>*)<sym> = t595;

    // 0x140abfb4b: cmp edx, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x140abfb52: cmp r11d, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x140abfb55: adc ecx, 0xec3561c
    *(bytes<0>*)<sym> = t598;

    // 0x140abfb5e: sub r9d, esi
    *(bytes<0>*)<sym> = t599;

    // 0x140abfb61: sub r9d, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x140abfb6e: and r11d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x140abfb71: and ecx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x140abfb85: add esi, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x140abfb88: neg esi
    *(bytes<0>*)<sym> = t604;

    // 0x140abfb8a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t605;

    // 0x140abfb96: cmp r11d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140abfba8: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t607;
    *(uint8_t*)0x7fff001fedae = t608;
    *(uint8_t*)0x7fff001fedad = t609;
    *(uint8_t*)0x7fff001fedac = t610;
    *(uint8_t*)0x7fff001fedab = t611;
    *(uint8_t*)0x7fff001fedaa = t612;
    *(uint8_t*)0x7fff001feda9 = t613;
    *(uint64_t*)0x7fff001feda8 = v5289;

    // 0x140abfbc8: mov qword ptr [r12 + r15], rbx
    *(uint64_t*)0x7fff001fed50 = v5306;

    // 0x140abfbd2: cmp ecx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x140abfbea: movzx ecx, dl
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x140abfc14: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5429;

    // 0x140abfc23: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5451;

    // 0x140abfc2a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5469;

    // 0x140abfc4e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t617;
    *(uint8_t*)0x7fff001fee0e = t618;
    *(uint8_t*)0x7fff001fee0d = t619;
    *(uint8_t*)0x7fff001fee0c = t620;
    *(uint8_t*)0x7fff001fee0b = t621;
    *(uint8_t*)0x7fff001fee0a = t622;
    *(uint8_t*)0x7fff001fee09 = t623;
    *(uint64_t*)0x7fff001fee08 = v5489;

    // 0x140abfcbe: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5659;

    // 0x140abfcfb: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5731;

    // 0x140abfd20: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = t624;
    *(uint8_t*)0x7fff001fee46 = t625;
    *(uint8_t*)0x7fff001fee45 = t626;
    *(uint8_t*)0x7fff001fee44 = t627;
    *(uint8_t*)0x7fff001fee43 = t628;
    *(uint8_t*)0x7fff001fee42 = t629;
    *(uint8_t*)0x7fff001fee41 = t630;
    *(uint64_t*)0x7fff001fee40 = v5776;

    // 0x140abfd23: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t631;
    *(uint8_t*)0x7fff001fee4e = t632;
    *(uint8_t*)0x7fff001fee4d = t633;
    *(uint8_t*)0x7fff001fee4c = t634;
    *(uint8_t*)0x7fff001fee4b = t635;
    *(uint8_t*)0x7fff001fee4a = t636;
    *(uint8_t*)0x7fff001fee49 = t637;
    *(uint64_t*)0x7fff001fee48 = v5595;

    // 0x140abfd27: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t638;
    *(uint8_t*)0x7fff001fee76 = t639;
    *(uint8_t*)0x7fff001fee75 = t640;
    *(uint8_t*)0x7fff001fee74 = t641;
    *(uint8_t*)0x7fff001fee73 = t642;
    *(uint8_t*)0x7fff001fee72 = t643;
    *(uint8_t*)0x7fff001fee71 = t644;
    *(uint64_t*)0x7fff001fee70 = v5692;

    // 0x140abfd4c: mov qword ptr [r10 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v5852;

    // 0x140abfd7a: mov qword ptr [r10 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t645;
    *(uint8_t*)0x7fff001fef2e = t646;
    *(uint8_t*)0x7fff001fef2d = t647;
    *(uint8_t*)0x7fff001fef2c = t648;
    *(uint8_t*)0x7fff001fef2b = t649;
    *(uint8_t*)0x7fff001fef2a = t650;
    *(uint8_t*)0x7fff001fef29 = t651;
    *(uint64_t*)0x7fff001fef28 = v5909;

    // 0x140abfe20: mov qword ptr [r10 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6072;

    // 0x140abfe42: mov qword ptr [r10 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t652;
    *(uint8_t*)0x7fff001fef9e = t653;
    *(uint8_t*)0x7fff001fef9d = t654;
    *(uint8_t*)0x7fff001fef9c = t655;
    *(uint8_t*)0x7fff001fef9b = t656;
    *(uint8_t*)0x7fff001fef9a = t657;
    *(uint8_t*)0x7fff001fef99 = t658;
    *(uint64_t*)0x7fff001fef98 = v6133;

    // 0x140abfe69: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v6189;

    // 0x140abfec8: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6314;

    // 0x140abfee4: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t666;
    *(uint8_t*)0x7fff001fefe6 = t667;
    *(uint8_t*)0x7fff001fefe5 = t668;
    *(uint8_t*)0x7fff001fefe4 = t669;
    *(uint8_t*)0x7fff001fefe3 = t670;
    *(uint8_t*)0x7fff001fefe2 = t671;
    *(uint8_t*)0x7fff001fefe1 = t672;
    *(uint64_t*)0x7fff001fefe0 = v6345;

    // 0x141e7c7a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t673;
    *(uint8_t*)0x7fff001fee36 = t674;
    *(uint8_t*)0x7fff001fee35 = t675;
    *(uint8_t*)0x7fff001fee34 = t676;
    *(uint8_t*)0x7fff001fee33 = t677;
    *(uint8_t*)0x7fff001fee32 = t678;
    *(uint8_t*)0x7fff001fee31 = t679;
    *(uint64_t*)0x7fff001fee30 = v6536;

    // 0x141e7c7b4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t680;
    *(uint8_t*)0x7fff001fed4e = t681;
    *(uint8_t*)0x7fff001fed4d = t682;
    *(uint8_t*)0x7fff001fed4c = t683;
    *(uint8_t*)0x7fff001fed4b = t684;
    *(uint8_t*)0x7fff001fed4a = t685;
    *(uint8_t*)0x7fff001fed49 = t686;
    *(uint64_t*)0x7fff001fed48 = v6563;

    // 0x141e7c7ff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc1945811fbf71779;

    // 0x141e7c812: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc1945811fbf7177a;

    // 0x141e7c81b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6650;

    // 0x141e7c82b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xff23359f094d7f64;

    // 0x141e7c831: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6682;

    // 0x141e7c841: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xff23359f094d7f63;

    // 0x141e7c847: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6712;

    // 0x141e7c860: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t687;
    *(uint8_t*)0x7fff001fed56 = t688;
    *(uint8_t*)0x7fff001fed55 = t689;
    *(uint8_t*)0x7fff001fed54 = t690;
    *(uint8_t*)0x7fff001fed53 = t691;
    *(uint8_t*)0x7fff001fed52 = t692;
    *(uint8_t*)0x7fff001fed51 = t693;
    *(uint64_t*)0x7fff001fed50 = v6754;

    // 0x141e7c86c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t694;
    *(uint8_t*)0x7fff001fed76 = t695;
    *(uint8_t*)0x7fff001fed75 = t696;
    *(uint8_t*)0x7fff001fed74 = t697;
    *(uint8_t*)0x7fff001fed73 = t698;
    *(uint8_t*)0x7fff001fed72 = t699;
    *(uint8_t*)0x7fff001fed71 = t700;
    *(uint64_t*)0x7fff001fed70 = v6767;

    // 0x141e7c878: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6780;

    // 0x141e7c881: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t701;
    *(uint8_t*)0x7fff001fedee = t702;
    *(uint8_t*)0x7fff001feded = t703;
    *(uint8_t*)0x7fff001fedec = t704;
    *(uint8_t*)0x7fff001fedeb = t705;
    *(uint8_t*)0x7fff001fedea = t706;
    *(uint8_t*)0x7fff001fede9 = t707;
    *(uint64_t*)0x7fff001fede8 = v6793;

    // 0x141e7c895: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6808;

    // 0x141e7c8a1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t708;
    *(uint8_t*)0x7fff001fed96 = t709;
    *(uint8_t*)0x7fff001fed95 = t710;
    *(uint8_t*)0x7fff001fed94 = t711;
    *(uint8_t*)0x7fff001fed93 = t712;
    *(uint8_t*)0x7fff001fed92 = t713;
    *(uint8_t*)0x7fff001fed91 = t714;
    *(uint64_t*)0x7fff001fed90 = v6821;

    // 0x141e7c8b0: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6834;

    // 0x141e7c8bf: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t715;
    *(uint8_t*)0x7fff001fece6 = t716;
    *(uint8_t*)0x7fff001fece5 = t717;
    *(uint8_t*)0x7fff001fece4 = t718;
    *(uint8_t*)0x7fff001fece3 = t719;
    *(uint8_t*)0x7fff001fece2 = t720;
    *(uint8_t*)0x7fff001fece1 = t721;
    *(uint64_t*)0x7fff001fece0 = v6847;

    // 0x141e7c8ce: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t722;
    *(uint8_t*)0x7fff001fed5e = t723;
    *(uint8_t*)0x7fff001fed5d = t724;
    *(uint8_t*)0x7fff001fed5c = t725;
    *(uint8_t*)0x7fff001fed5b = t726;
    *(uint8_t*)0x7fff001fed5a = t727;
    *(uint8_t*)0x7fff001fed59 = t728;
    *(uint64_t*)0x7fff001fed58 = v6860;

    // 0x141e7c8dd: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t729;
    *(uint8_t*)0x7fff001fed6e = t730;
    *(uint8_t*)0x7fff001fed6d = t731;
    *(uint8_t*)0x7fff001fed6c = t732;
    *(uint8_t*)0x7fff001fed6b = t733;
    *(uint8_t*)0x7fff001fed6a = t734;
    *(uint8_t*)0x7fff001fed69 = t735;
    *(uint64_t*)0x7fff001fed68 = v6873;

    // 0x141e7c8ec: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t736;
    *(uint8_t*)0x7fff001fed66 = t737;
    *(uint8_t*)0x7fff001fed65 = t738;
    *(uint8_t*)0x7fff001fed64 = t739;
    *(uint8_t*)0x7fff001fed63 = t740;
    *(uint8_t*)0x7fff001fed62 = t741;
    *(uint8_t*)0x7fff001fed61 = t742;
    *(uint64_t*)0x7fff001fed60 = v6886;

    // 0x141e7c8fb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t743;
    *(uint8_t*)0x7fff001feda6 = t744;
    *(uint8_t*)0x7fff001feda5 = t745;
    *(uint8_t*)0x7fff001feda4 = t746;
    *(uint8_t*)0x7fff001feda3 = t747;
    *(uint8_t*)0x7fff001feda2 = t748;
    *(uint8_t*)0x7fff001feda1 = t749;
    *(uint64_t*)0x7fff001feda0 = v6899;

    // 0x141e7c90c: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed8f = t722;
    *(uint8_t*)0x7fff001fed8e = t723;
    *(uint8_t*)0x7fff001fed8d = t724;
    *(uint8_t*)0x7fff001fed8c = t725;
    *(uint8_t*)0x7fff001fed8b = t726;
    *(uint8_t*)0x7fff001fed8a = t727;
    *(uint8_t*)0x7fff001fed89 = t728;
    *(uint64_t*)0x7fff001fed88 = v6860;

    // 0x141e7c944: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fed8f = t701;
    *(uint8_t*)0x7fff001fed8e = t702;
    *(uint8_t*)0x7fff001fed8d = t703;
    *(uint8_t*)0x7fff001fed8c = t704;
    *(uint8_t*)0x7fff001fed8b = t705;
    *(uint8_t*)0x7fff001fed8a = t706;
    *(uint8_t*)0x7fff001fed89 = t707;
    *(uint64_t*)0x7fff001fed88 = v6793;

    // 0x141e7c97c: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed8f = t715;
    *(uint8_t*)0x7fff001fed8e = t716;
    *(uint8_t*)0x7fff001fed8d = t717;
    *(uint8_t*)0x7fff001fed8c = t718;
    *(uint8_t*)0x7fff001fed8b = t719;
    *(uint8_t*)0x7fff001fed8a = t720;
    *(uint8_t*)0x7fff001fed89 = t721;
    *(uint64_t*)0x7fff001fed88 = v6847;

    // 0x141e7c9b4: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fed88 = v6780;

    // 0x141e7c9ef: mov qword ptr [rsi + rax], r15
    *(uint64_t*)0x7fff001fed88 = v6806;

    // 0x141e7ca27: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fed8f = t736;
    *(uint8_t*)0x7fff001fed8e = t737;
    *(uint8_t*)0x7fff001fed8d = t738;
    *(uint8_t*)0x7fff001fed8c = t739;
    *(uint8_t*)0x7fff001fed8b = t740;
    *(uint8_t*)0x7fff001fed8a = t741;
    *(uint8_t*)0x7fff001fed89 = t742;
    *(uint64_t*)0x7fff001fed88 = v6886;

    // 0x141e7ca5f: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fed8f = t729;
    *(uint8_t*)0x7fff001fed8e = t730;
    *(uint8_t*)0x7fff001fed8d = t731;
    *(uint8_t*)0x7fff001fed8c = t732;
    *(uint8_t*)0x7fff001fed8b = t733;
    *(uint8_t*)0x7fff001fed8a = t734;
    *(uint8_t*)0x7fff001fed89 = t735;
    *(uint64_t*)0x7fff001fed88 = v6873;

    // 0x141e7cab1: mov qword ptr [r10 + r11], rsi
    *(uint64_t*)0x7fff001fed88 = v7357;

    // 0x141e7cab5: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x27;
    *(uint8_t*)0x7fff001fecee = 0xb7;
    *(uint8_t*)0x7fff001feced = 0x83;
    *(uint8_t*)0x7fff001fecec = 0x22;
    *(uint8_t*)0x7fff001feceb = 0x4f;
    *(uint8_t*)0x7fff001fecea = 0x20;
    *(uint8_t*)0x7fff001fece9 = 0x72;
    *(uint64_t*)0x7fff001fece8 = v7338;

    // 0x141e7cafe: mov qword ptr [rdx + rax], r11
    *(uint64_t*)0x7fff001fed88 = v7338;

    // 0x141e7cb14: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xb964375cdf4b30c8;

    // 0x141e7cb1a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7492;

    // 0x141e7cb26: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7514;

    // 0x141e7cb7a: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141e7cb85: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7162;

    // 0x141e7cb95: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141e7cb9a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7cba0: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v6526;

    // 0x141e7cbb9: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7cc86: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001ff048 = v7963;

    // 0x141e7cd15: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0x1c;
    *(uint8_t*)0x7fff001fedb5 = 0x58;
    *(uint8_t*)0x7fff001fedb4 = 0xd;
    *(uint8_t*)0x7fff001fedb3 = 0x52;
    *(uint8_t*)0x7fff001fedb2 = 0x91;
    *(uint8_t*)0x7fff001fedb1 = 0x5c;
    *(uint64_t*)0x7fff001fedb0 = v6578;

    // 0x141e7cd1c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v6591;

    // 0x141e7cd37: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6576;

    // 0x141e7cd78: cmp r15d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x18;

    // 0x141e7cd95: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7cda7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8326;

    // 0x141e7cdbc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8341;

    // 0x141e7cdce: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8356;

    // 0x141e7cde0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8371;

    // 0x141e7cdf2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8386;

    // 0x141e7ce2f: cmp r10d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7ce43: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7ce89: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141e7ce94: mov dword ptr [r11 + r15], ecx
    *(uint8_t*)0x7fff001fed8b = t750;
    *(uint8_t*)0x7fff001fed8a = t751;
    *(uint8_t*)0x7fff001fed89 = t752;
    *(uint32_t*)0x7fff001fed88 = t753;

    // 0x141e7ce98: cmp edx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7d05b: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9182;

    // 0x141e7d07a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9237;

    // 0x141e7d126: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xc2;
    *(uint8_t*)0x7fff001fed0e = 0xf4;
    *(uint8_t*)0x7fff001fed0d = 0xb0;
    *(uint8_t*)0x7fff001fed0c = 0x33;
    *(uint8_t*)0x7fff001fed0b = 0x42;
    *(uint8_t*)0x7fff001fed0a = 0x7d;
    *(uint8_t*)0x7fff001fed09 = 0x6d;
    *(uint64_t*)0x7fff001fed08 = v9453;

    // 0x141e7d184: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v9560;

    // 0x141e7d1ea: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb9;
    *(uint8_t*)0x7fff001fed1e = 0x88;
    *(uint8_t*)0x7fff001fed1d = 0x71;
    *(uint8_t*)0x7fff001fed1c = 0xc8;
    *(uint8_t*)0x7fff001fed1b = 0x33;
    *(uint8_t*)0x7fff001fed1a = 0xe1;
    *(uint8_t*)0x7fff001fed19 = 0xeb;
    *(uint64_t*)0x7fff001fed18 = v9671;

    // 0x141e7d2d9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9945;

    // 0x141e7d325: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3f821b2d0c7efe7f;

    // 0x141e7d3ea: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v10257;

    // 0x141e7d44c: cmp r9, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x141e7d485: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10436;

    // 0x141e7d49d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t755;
    *(uint8_t*)0x7fff001fee16 = t756;
    *(uint8_t*)0x7fff001fee15 = t757;
    *(uint8_t*)0x7fff001fee14 = t758;
    *(uint8_t*)0x7fff001fee13 = t759;
    *(uint8_t*)0x7fff001fee12 = t760;
    *(uint8_t*)0x7fff001fee11 = t761;
    *(uint64_t*)0x7fff001fee10 = v10476;

    // 0x141e7d580: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v10741;

    // 0x141e7d5d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9a78317076f14cb4;

    // 0x141e7d714: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v10861;

    // 0x141e7d789: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t762;
    *(uint8_t*)0x7fff001fee2e = t763;
    *(uint8_t*)0x7fff001fee2d = t764;
    *(uint8_t*)0x7fff001fee2c = t765;
    *(uint8_t*)0x7fff001fee2b = t766;
    *(uint8_t*)0x7fff001fee2a = t767;
    *(uint8_t*)0x7fff001fee29 = t768;
    *(uint64_t*)0x7fff001fee28 = v11363;

    // 0x141e7d799: mov r8d, r10d
    *(bytes<0>*)<sym> = t769;

    // 0x141e7d79c: and r8d, esi
    *(bytes<0>*)<sym> = t770;

    // 0x141e7d7a5: mov eax, r10d
    *(bytes<0>*)<sym> = t769;

    // 0x141e7d7a8: and eax, r9d
    *(bytes<0>*)<sym> = t771;

    // 0x141e7d7ab: add eax, eax
    *(bytes<0>*)<sym> = t772;

    // 0x141e7d7ad: add r9d, r10d
    *(bytes<0>*)<sym> = t773;

    // 0x141e7d7b0: and r9d, esi
    *(bytes<0>*)<sym> = t774;

    // 0x141e7d7b3: neg eax
    *(bytes<0>*)<sym> = t775;

    // 0x141e7d7b5: add eax, r10d
    *(bytes<0>*)<sym> = t776;

    // 0x141e7d7b8: add eax, 0x1d7f85
    *(bytes<0>*)<sym> = t777;

    // 0x141e7d7bd: and eax, esi
    *(bytes<0>*)<sym> = t778;

    // 0x141e7d7c6: mov edx, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x141e7d7c8: and edx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x141e7d7d4: and edi, 0x2899a6
    *(bytes<0>*)<sym> = t781;

    // 0x141e7d7dc: cmp eax, r9d
    *(bytes<0>*)<sym> = t782;

    // 0x141e7d7e2: cmp r9d, r8d
    *(bytes<0>*)<sym> = t783;

    // 0x141e7d7e5: adc ecx, 0x144cd3
    *(bytes<0>*)<sym> = t784;

    // 0x141e7d7ee: sub r8d, edi
    *(bytes<0>*)<sym> = t785;

    // 0x141e7d7f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x141e7d7fe: and r9d, esi
    *(bytes<0>*)<sym> = t787;

    // 0x141e7d801: and ecx, esi
    *(bytes<0>*)<sym> = t788;

    // 0x141e7d811: and r8d, 0xa4f86
    *(bytes<0>*)<sym> = t789;

    // 0x141e7d81b: cmp r9d, ecx
    *(bytes<0>*)<sym> = t790;

    // 0x141e7d822: or edi, ebx
    *(bytes<0>*)<sym> = t791;

    // 0x141e7d824: neg edi
    *(bytes<0>*)<sym> = t792;

    // 0x141e7d829: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t793;

    // 0x141e7d833: and r9d, ebx
    *(bytes<0>*)<sym> = t794;

    // 0x141e7d836: or r9d, r10d
    *(bytes<0>*)<sym> = t795;

    // 0x141e7d839: or r9d, r8d
    *(bytes<0>*)<sym> = t796;

    // 0x141e7d83c: cmp ecx, edx
    *(bytes<0>*)<sym> = t797;

    // 0x141e7d83e: adc esi, 0
    *(bytes<0>*)<sym> = t798;

    // 0x141e7d841: sub esi, r9d
    *(bytes<0>*)<sym> = t799;

    // 0x141e7d851: add esi, 0xd27c3
    *(bytes<0>*)<sym> = t800;

    // 0x141e7d877: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11778;

    // 0x141e7d8d6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t801;
    *(uint8_t*)0x7fff001fedde = t802;
    *(uint8_t*)0x7fff001feddd = t803;
    *(uint8_t*)0x7fff001feddc = t804;
    *(uint8_t*)0x7fff001feddb = t805;
    *(uint8_t*)0x7fff001fedda = t806;
    *(uint8_t*)0x7fff001fedd9 = t807;
    *(uint64_t*)0x7fff001fedd8 = v11955;

    // 0x141e7d94a: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11818;

    // 0x141e7d957: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11361;

    // 0x141e7d95e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11246;

    // 0x141e7d96f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12161;

    // 0x141e7d976: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12185;

    // 0x141e7d97a: mov ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t808;

    // 0x141e7d9b7: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12306;

    // 0x141e7d9d2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12339;

    // 0x141e7d9dd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12361;

    // 0x141e7d9eb: or eax, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x141e7d9ed: lea r15d, [r11 + rcx]
    *(bytes<0>*)<sym> = t809;

    // 0x141e7da01: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141e7da07: mov ebx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x141e7da09: and ebx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x141e7da0b: and edx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x141e7da10: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t812;
    *(uint8_t*)0x7fff001fed86 = t813;
    *(uint8_t*)0x7fff001fed85 = t814;
    *(uint8_t*)0x7fff001fed84 = t815;
    *(uint32_t*)0x7fff001fed84 = v12434;

    // 0x141e7da24: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141e7da31: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t816;
    *(uint8_t*)0x7fff001fed46 = t817;
    *(uint8_t*)0x7fff001fed45 = t818;
    *(uint8_t*)0x7fff001fed44 = t819;
    *(uint8_t*)0x7fff001fed43 = t820;
    *(uint8_t*)0x7fff001fed42 = t821;
    *(uint8_t*)0x7fff001fed41 = t822;
    *(uint64_t*)0x7fff001fed40 = v12485;

    // 0x141e7da38: mov r12d, edx
    *(bytes<0>*)<sym> = t823;

    // 0x141e7da3b: and r12d, eax
    *(bytes<0>*)<sym> = t824;

    // 0x141e7da40: or edi, edx
    *(bytes<0>*)<sym> = t823;

    // 0x141e7da42: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t823;

    // 0x141e7da4d: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7da56: cmp r15d, r13d
    *(bytes<0>*)<sym> = t825;

    // 0x141e7da65: lea r9d, [r11 + rcx]
    *(bytes<0>*)<sym> = t826;

    // 0x141e7da6f: sub edx, r14d
    *(bytes<0>*)<sym> = t827;

    // 0x141e7da7f: and ebx, r13d
    *(bytes<0>*)<sym> = t828;

    // 0x141e7da8d: and ecx, r13d
    *(bytes<0>*)<sym> = t829;

    // 0x141e7da90: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7da99: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7daac: cmp ebx, ecx
    *(bytes<0>*)<sym> = t830;

    // 0x141e7dab1: add edi, r14d
    *(bytes<0>*)<sym> = t831;

    // 0x141e7dab4: neg edi
    *(bytes<0>*)<sym> = t832;

    // 0x141e7dab6: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t833;

    // 0x141e7dac7: movzx eax, al
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x141e7daf2: cmp dword ptr [rbp - 0xb0], eax
    *(bytes<0>*)<sym> = t825;

    // 0x141e7db10: add edx, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x141e7db20: and esi, edi
    *(bytes<0>*)<sym> = t837;

    // 0x141e7db22: add r10d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x141e7db25: and r10d, edi
    *(bytes<0>*)<sym> = t839;

    // 0x141e7db28: cmp dword ptr [rbp - 0xb4], r10d
    *(bytes<0>*)<sym> = t840;

    // 0x141e7db47: mov qword ptr [r12 + rdi], r15
    *(uint8_t*)0x7fff001fed8f = 0xb9;
    *(uint8_t*)0x7fff001fed8e = 0x88;
    *(uint8_t*)0x7fff001fed8d = 0x71;
    *(uint8_t*)0x7fff001fed8c = 0xc8;
    *(uint8_t*)0x7fff001fed8b = 0x33;
    *(uint8_t*)0x7fff001fed8a = 0xe1;
    *(uint8_t*)0x7fff001fed89 = 0xeb;
    *(uint64_t*)0x7fff001fed88 = v12887;

    // 0x141e7db52: add edi, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x141e7db54: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t842;

    // 0x141e7db66: cmp esi, r10d
    *(bytes<0>*)<sym> = t843;

    // 0x141e7db74: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t844;
    *(uint8_t*)0x7fff001fee46 = t845;
    *(uint8_t*)0x7fff001fee45 = t846;
    *(uint8_t*)0x7fff001fee44 = t847;
    *(uint8_t*)0x7fff001fee43 = t848;
    *(uint8_t*)0x7fff001fee42 = t849;
    *(uint8_t*)0x7fff001fee41 = t850;
    *(uint64_t*)0x7fff001fee40 = v12954;

    // 0x141e7db7c: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t851;
    *(uint8_t*)0x7fff001fee4e = t852;
    *(uint8_t*)0x7fff001fee4d = t853;
    *(uint8_t*)0x7fff001fee4c = t854;
    *(uint8_t*)0x7fff001fee4b = t855;
    *(uint8_t*)0x7fff001fee4a = t856;
    *(uint8_t*)0x7fff001fee49 = t857;
    *(uint64_t*)0x7fff001fee48 = v12967;

    // 0x141e7db81: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t858;
    *(uint8_t*)0x7fff001fee76 = t859;
    *(uint8_t*)0x7fff001fee75 = t860;
    *(uint8_t*)0x7fff001fee74 = t861;
    *(uint8_t*)0x7fff001fee73 = t862;
    *(uint8_t*)0x7fff001fee72 = t863;
    *(uint8_t*)0x7fff001fee71 = t864;
    *(uint64_t*)0x7fff001fee70 = v12060;

    // 0x141e7db8a: mov qword ptr [r12 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v12991;

    // 0x141e7db96: mov qword ptr [r12 + 0x50], rsi
    *(uint64_t*)0x7fff001fee90 = v13004;

    // 0x141e7db9f: mov qword ptr [r12 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v13017;

    // 0x141e7dbbc: movzx ecx, cl
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x141e7dc45: mov edi, r9d
    *(bytes<0>*)<sym> = t867;

    // 0x141e7dc48: and edi, 0x7ff
    *(bytes<0>*)<sym> = t868;

    // 0x141e7dc4e: shl edi, 3
    *(bytes<0>*)<sym> = t869;

    // 0x141e7dc51: mov ecx, r9d
    *(bytes<0>*)<sym> = t867;

    // 0x141e7dc54: and ecx, 0x7f800
    *(bytes<0>*)<sym> = t870;

    // 0x141e7dc5a: lea ebx, [rdi + rcx*8]
    *(bytes<0>*)<sym> = t871;

    // 0x141e7dc5d: lea r8d, [rdi + rcx*8]
    *(bytes<0>*)<sym> = t871;

    // 0x141e7dc61: add r8d, 0x30
    *(bytes<0>*)<sym> = t872;

    // 0x141e7dc65: and r8d, 0x3ffff8
    *(bytes<0>*)<sym> = t873;

    // 0x141e7dc6f: shr ecx, 0x13
    *(bytes<0>*)<sym> = t874;

    // 0x141e7dc72: and ecx, 0x3ff
    *(bytes<0>*)<sym> = t875;

    // 0x141e7dc7d: cmp edi, ebx
    *(bytes<0>*)<sym> = t876;

    // 0x141e7dc82: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t877;
    *(uint8_t*)0x7fff001fef2e = t878;
    *(uint8_t*)0x7fff001fef2d = t879;
    *(uint8_t*)0x7fff001fef2c = t880;
    *(uint8_t*)0x7fff001fef2b = t881;
    *(uint8_t*)0x7fff001fef2a = t882;
    *(uint8_t*)0x7fff001fef29 = t883;
    *(uint64_t*)0x7fff001fef28 = v13131;

    // 0x141e7dc8a: cmp r8d, ebx
    *(bytes<0>*)<sym> = t884;

    // 0x141e7dc8d: adc ecx, r9d
    *(bytes<0>*)<sym> = t885;

    // 0x141e7dc90: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v13199;

    // 0x141e7dc98: shl ecx, 0x16
    *(bytes<0>*)<sym> = t886;

    // 0x141e7dc9b: or ecx, r8d
    *(bytes<0>*)<sym> = t887;

    // 0x141e7dccc: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v13402;

    // 0x141e7dd00: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t888;
    *(uint8_t*)0x7fff001fef46 = t889;
    *(uint8_t*)0x7fff001fef45 = t890;
    *(uint8_t*)0x7fff001fef44 = t891;
    *(uint8_t*)0x7fff001fef43 = t892;
    *(uint8_t*)0x7fff001fef42 = t893;
    *(uint8_t*)0x7fff001fef41 = t894;
    *(uint64_t*)0x7fff001fef40 = v13464;

    // 0x141e7dd21: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v13499;

    // 0x141e7dd52: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v13564;

    // 0x141e7dda9: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t895;
    *(uint8_t*)0x7fff001fefb6 = t896;
    *(uint8_t*)0x7fff001fefb5 = t897;
    *(uint8_t*)0x7fff001fefb4 = t898;
    *(uint8_t*)0x7fff001fefb3 = t899;
    *(uint8_t*)0x7fff001fefb2 = t900;
    *(uint8_t*)0x7fff001fefb1 = t901;
    *(uint64_t*)0x7fff001fefb0 = v13688;

    // 0x141e7ddb1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13640;

    // 0x141e7ddd4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13729;

    // 0x141e7ddf1: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v13760;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13954;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t909;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2644;
    *(uint8_t*)0x7fff001ff046 = v2645;
    *(uint8_t*)0x7fff001ff045 = v2646;
    *(uint8_t*)0x7fff001ff044 = v2647;
    *(uint8_t*)0x7fff001ff043 = v2648;
    *(uint8_t*)0x7fff001ff042 = v2649;
    *(uint8_t*)0x7fff001ff041 = v2650;
    *(uint8_t*)0x7fff001ff040 = v2651;
    *(uint8_t*)0x7fff001ff03f = v13697;
    *(uint8_t*)0x7fff001ff03e = v13698;
    *(uint8_t*)0x7fff001ff03d = v13699;
    *(uint8_t*)0x7fff001ff03c = v13700;
    *(uint8_t*)0x7fff001ff03b = v13701;
    *(uint8_t*)0x7fff001ff03a = v13702;
    *(uint8_t*)0x7fff001ff039 = v13703;
    *(uint128_t*)0x7fff001ff038 = v14040;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t910;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2535;
    *(uint8_t*)0x7fff001feff6 = v2536;
    *(uint8_t*)0x7fff001feff5 = v2537;
    *(uint8_t*)0x7fff001feff4 = v2538;
    *(uint8_t*)0x7fff001feff3 = v2539;
    *(uint8_t*)0x7fff001feff2 = v2540;
    *(uint8_t*)0x7fff001feff1 = v2541;
    *(uint8_t*)0x7fff001feff0 = v2542;
    *(uint8_t*)0x7fff001fefef = v2524;
    *(uint8_t*)0x7fff001fefee = v2525;
    *(uint8_t*)0x7fff001fefed = v2526;
    *(uint8_t*)0x7fff001fefec = v2527;
    *(uint8_t*)0x7fff001fefeb = v2528;
    *(uint8_t*)0x7fff001fefea = v2529;
    *(uint8_t*)0x7fff001fefe9 = v2530;
    *(uint128_t*)0x7fff001fefe8 = v14191;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t911;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2494;
    *(uint8_t*)0x7fff001fefd6 = v2495;
    *(uint8_t*)0x7fff001fefd5 = v2496;
    *(uint8_t*)0x7fff001fefd4 = v2497;
    *(uint8_t*)0x7fff001fefd3 = v2498;
    *(uint8_t*)0x7fff001fefd2 = v2499;
    *(uint8_t*)0x7fff001fefd1 = v2500;
    *(uint8_t*)0x7fff001fefd0 = v2501;
    *(uint8_t*)0x7fff001fefcf = v13473;
    *(uint8_t*)0x7fff001fefce = v13474;
    *(uint8_t*)0x7fff001fefcd = v13475;
    *(uint8_t*)0x7fff001fefcc = v13476;
    *(uint8_t*)0x7fff001fefcb = v13477;
    *(uint8_t*)0x7fff001fefca = v13478;
    *(uint8_t*)0x7fff001fefc9 = v13479;
    *(uint128_t*)0x7fff001fefc8 = v14252;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t912;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v13298;
    *(uint8_t*)0x7fff001fefb6 = v13299;
    *(uint8_t*)0x7fff001fefb5 = v13300;
    *(uint8_t*)0x7fff001fefb4 = v13301;
    *(uint8_t*)0x7fff001fefb3 = v13302;
    *(uint8_t*)0x7fff001fefb2 = v13303;
    *(uint8_t*)0x7fff001fefb1 = v13304;
    *(uint8_t*)0x7fff001fefaf = v2431;
    *(uint8_t*)0x7fff001fefae = v2432;
    *(uint8_t*)0x7fff001fefad = v2433;
    *(uint8_t*)0x7fff001fefac = v2434;
    *(uint8_t*)0x7fff001fefab = v2435;
    *(uint8_t*)0x7fff001fefaa = v2436;
    *(uint8_t*)0x7fff001fefa9 = v2437;
    *(uint128_t*)0x7fff001fefa8 = v14313;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x3d;
    *(uint128_t*)0x7fff001fef88 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t913;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2143;
    *(uint8_t*)0x7fff001fef06 = v2144;
    *(uint8_t*)0x7fff001fef05 = v2145;
    *(uint8_t*)0x7fff001fef04 = v2146;
    *(uint8_t*)0x7fff001fef03 = v2147;
    *(uint8_t*)0x7fff001fef02 = v2148;
    *(uint8_t*)0x7fff001fef01 = v2149;
    *(uint8_t*)0x7fff001feeff = v12981;
    *(uint8_t*)0x7fff001feefe = v12982;
    *(uint8_t*)0x7fff001feefd = v12983;
    *(uint8_t*)0x7fff001feefc = v12984;
    *(uint8_t*)0x7fff001feefb = v12985;
    *(uint8_t*)0x7fff001feefa = v12986;
    *(uint8_t*)0x7fff001feef9 = v12987;
    *(uint128_t*)0x7fff001feef8 = v14644;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t914;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v12970;
    *(uint8_t*)0x7fff001feed6 = v12971;
    *(uint8_t*)0x7fff001feed5 = v12972;
    *(uint8_t*)0x7fff001feed4 = v12973;
    *(uint8_t*)0x7fff001feed3 = v12974;
    *(uint8_t*)0x7fff001feed2 = v12975;
    *(uint8_t*)0x7fff001feed1 = v12976;
    *(uint8_t*)0x7fff001feecf = v12957;
    *(uint8_t*)0x7fff001feece = v12958;
    *(uint8_t*)0x7fff001feecd = v12959;
    *(uint8_t*)0x7fff001feecc = v12960;
    *(uint8_t*)0x7fff001feecb = v12961;
    *(uint8_t*)0x7fff001feeca = v12962;
    *(uint8_t*)0x7fff001feec9 = v12963;
    *(uint128_t*)0x7fff001feec8 = v14735;

    // 0x142522bd6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feecf = t915;
    *(uint8_t*)0x7fff001feece = t916;
    *(uint8_t*)0x7fff001feecd = t917;
    *(uint8_t*)0x7fff001feecc = t918;
    *(uint8_t*)0x7fff001feecb = t919;
    *(uint8_t*)0x7fff001feeca = t920;
    *(uint8_t*)0x7fff001feec9 = t921;
    *(uint64_t*)0x7fff001feec8 = v14790;

    // 0x142522be7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = t922;
    *(uint8_t*)0x7fff001ff06e = t923;
    *(uint8_t*)0x7fff001ff06d = t924;
    *(uint8_t*)0x7fff001ff06c = t925;
    *(uint8_t*)0x7fff001ff06b = t926;
    *(uint8_t*)0x7fff001ff06a = t927;
    *(uint8_t*)0x7fff001ff069 = t928;
    *(uint64_t*)0x7fff001ff068 = v14811;

    // 0x14188dc1a: push rbp
    *(uint8_t*)0x7fff001feeb7 = t929;
    *(uint8_t*)0x7fff001feeb6 = t930;
    *(uint8_t*)0x7fff001feeb5 = t931;
    *(uint8_t*)0x7fff001feeb4 = t932;
    *(uint8_t*)0x7fff001feeb3 = t933;
    *(uint8_t*)0x7fff001feeb2 = t934;
    *(uint8_t*)0x7fff001feeb1 = t935;
    *(uint64_t*)0x7fff001feeb0 = v13950;

    // 0x14188dc4c: cmp r13, rcx
    *(bytes<0>*)<sym> = t936;

    // 0x14188dc5f: cmp r13, rcx
    *(bytes<0>*)<sym> = t937;

    // 0x14188dc70: cmp r13, rcx
    *(bytes<0>*)<sym> = t938;

    // 0x14188dc76: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001feeaf = t939;
    *(uint8_t*)0x7fff001feeaf = t939;

    // 0x14188dc7b: movzx ecx, cl
    *(bytes<0>*)<sym> = t940;
    *(bytes<0>*)<sym> = t941;

    // 0x14188dca4: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee97 = t942;
    *(uint8_t*)0x7fff001fee96 = t943;
    *(uint8_t*)0x7fff001fee95 = t944;
    *(uint8_t*)0x7fff001fee94 = t945;
    *(uint8_t*)0x7fff001fee93 = t946;
    *(uint8_t*)0x7fff001fee92 = t947;
    *(uint8_t*)0x7fff001fee91 = t948;
    *(uint64_t*)0x7fff001fee90 = v14974;

    // 0x14188dcc0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14872;

    // 0x14188dd6e: cmp rcx, rsi
    *(bytes<0>*)<sym> = v15004;

    // 0x14188dd75: cmp r8, rsi
    *(bytes<0>*)<sym> = v15194;

    // 0x14188dd93: cmp rdx, r9
    *(bytes<0>*)<sym> = v15212;

    // 0x14188dda4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188ddb8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fee7f = 0x3f;
    *(uint8_t*)0x7fff001fee7e = 0x2f;
    *(uint8_t*)0x7fff001fee7d = 0x58;
    *(uint8_t*)0x7fff001fee7c = 0x63;
    *(uint8_t*)0x7fff001fee7b = 0x3f;
    *(uint8_t*)0x7fff001fee7a = 0xec;
    *(uint8_t*)0x7fff001fee79 = 0x44;
    *(uint64_t*)0x7fff001fee78 = v15354;

    // 0x14188de70: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15485;

    // 0x14188deeb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x923cbe9a3b456fd8;

    // 0x14188df08: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee77 = t949;
    *(uint8_t*)0x7fff001fee76 = t950;
    *(uint8_t*)0x7fff001fee75 = t951;
    *(uint8_t*)0x7fff001fee74 = t952;
    *(uint8_t*)0x7fff001fee73 = t953;
    *(uint8_t*)0x7fff001fee72 = t954;
    *(uint8_t*)0x7fff001fee71 = t955;
    *(uint64_t*)0x7fff001fee70 = v15746;

    // 0x14188df18: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee8f = t956;
    *(uint8_t*)0x7fff001fee8e = t957;
    *(uint8_t*)0x7fff001fee8d = t958;
    *(uint8_t*)0x7fff001fee8c = t959;
    *(uint8_t*)0x7fff001fee8b = t960;
    *(uint8_t*)0x7fff001fee8a = t961;
    *(uint8_t*)0x7fff001fee89 = t962;
    *(uint64_t*)0x7fff001fee88 = v14874;

    // 0x14188df1c: cmp r13, rcx
    *(bytes<0>*)<sym> = t963;

    // 0x14188df8d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee0f = 0xfd;
    *(uint8_t*)0x7fff001fee0e = 0xa1;
    *(uint8_t*)0x7fff001fee0d = 0xd4;
    *(uint8_t*)0x7fff001fee0c = 0x52;
    *(uint8_t*)0x7fff001fee0b = 0x33;
    *(uint8_t*)0x7fff001fee0a = 0xeb;
    *(uint8_t*)0x7fff001fee09 = 0xa8;
    *(uint64_t*)0x7fff001fee08 = v15906;

    // 0x14188dfd3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee07 = 0x1d;
    *(uint8_t*)0x7fff001fee06 = 0xc1;
    *(uint8_t*)0x7fff001fee05 = 0x47;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0xce;
    *(uint8_t*)0x7fff001fee02 = 0xac;
    *(uint8_t*)0x7fff001fee01 = 0xd4;
    *(uint64_t*)0x7fff001fee00 = v15986;

    // 0x14188dfda: mov ecx, r13d
    *(bytes<0>*)<sym> = t964;

    // 0x14188dfdd: and ecx, edx
    *(bytes<0>*)<sym> = t965;

    // 0x14188dfdf: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedff = t966;
    *(uint8_t*)0x7fff001fedfe = t967;
    *(uint8_t*)0x7fff001fedfd = t968;
    *(uint8_t*)0x7fff001fedfc = t969;
    *(uint8_t*)0x7fff001fedfb = t970;
    *(uint8_t*)0x7fff001fedfa = t971;
    *(uint8_t*)0x7fff001fedf9 = t972;
    *(uint64_t*)0x7fff001fedf8 = v16010;

    // 0x14188dfec: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16030;

    // 0x14188e04b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee1f = 0xee;
    *(uint8_t*)0x7fff001fee1e = 0x28;
    *(uint8_t*)0x7fff001fee1d = 0xdd;
    *(uint8_t*)0x7fff001fee1c = 0x37;
    *(uint8_t*)0x7fff001fee1b = 0xe3;
    *(uint8_t*)0x7fff001fee1a = 0x4a;
    *(uint8_t*)0x7fff001fee19 = 0x90;
    *(uint64_t*)0x7fff001fee18 = v16141;

    // 0x14188e063: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16165;

    // 0x14188e0c3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xee;
    *(uint64_t*)0x7fff001fee80 = v14767;

    // 0x14188e185: movzx ecx, cl
    *(bytes<0>*)<sym> = t973;
    *(bytes<0>*)<sym> = t974;

    // 0x14188e188: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee37 = t975;
    *(uint8_t*)0x7fff001fee36 = t976;
    *(uint8_t*)0x7fff001fee35 = t977;
    *(uint8_t*)0x7fff001fee34 = t978;
    *(uint8_t*)0x7fff001fee33 = t979;
    *(uint8_t*)0x7fff001fee32 = t980;
    *(uint8_t*)0x7fff001fee31 = t981;
    *(uint64_t*)0x7fff001fee30 = v16521;

    // 0x14188e1aa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeb7ef50548a2e9d5;

    // 0x14188e1b0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v16585;

    // 0x14188e1e0: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v16636;

    // 0x14188e214: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v16705;

    // 0x14188e225: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fee4f = 0x5f;
    *(uint8_t*)0x7fff001fee4e = 0x79;
    *(uint8_t*)0x7fff001fee4d = 0x65;
    *(uint8_t*)0x7fff001fee4c = 0x9e;
    *(uint8_t*)0x7fff001fee4b = 0xf;
    *(uint8_t*)0x7fff001fee4a = 0xaa;
    *(uint8_t*)0x7fff001fee49 = 0x3f;
    *(uint64_t*)0x7fff001fee48 = v16741;

    // 0x14188e232: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fee67 = t982;
    *(uint8_t*)0x7fff001fee66 = t983;
    *(uint8_t*)0x7fff001fee65 = t984;
    *(uint8_t*)0x7fff001fee64 = t985;
    *(uint8_t*)0x7fff001fee63 = t986;
    *(uint8_t*)0x7fff001fee62 = t987;
    *(uint8_t*)0x7fff001fee61 = t988;
    *(uint64_t*)0x7fff001fee60 = v16538;

    // 0x14188e24e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee5f = t989;
    *(uint8_t*)0x7fff001fee5e = t990;
    *(uint8_t*)0x7fff001fee5d = t991;
    *(uint8_t*)0x7fff001fee5c = t992;
    *(uint8_t*)0x7fff001fee5b = t993;
    *(uint8_t*)0x7fff001fee5a = t994;
    *(uint8_t*)0x7fff001fee59 = t995;
    *(uint64_t*)0x7fff001fee58 = v16811;

    // 0x14188e313: mov ebx, eax
    *(bytes<0>*)<sym> = t996;

    // 0x14188e318: movzx r9d, bl
    *(bytes<0>*)<sym> = t997;
    *(bytes<0>*)<sym> = t998;

    // 0x14188e31c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee6f = t999;
    *(uint8_t*)0x7fff001fee6e = t1000;
    *(uint8_t*)0x7fff001fee6d = t1001;
    *(uint8_t*)0x7fff001fee6c = t1002;
    *(uint8_t*)0x7fff001fee6b = t1003;
    *(uint8_t*)0x7fff001fee6a = t1004;
    *(uint8_t*)0x7fff001fee69 = t1005;
    *(uint64_t*)0x7fff001fee68 = v17045;

    // 0x14188e368: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3424ef5723762f50;

    // 0x14188e37a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee9f = t1006;
    *(uint8_t*)0x7fff001fee9e = t1007;
    *(uint8_t*)0x7fff001fee9d = t1008;
    *(uint8_t*)0x7fff001fee9c = t1009;
    *(uint8_t*)0x7fff001fee9b = t1010;
    *(uint8_t*)0x7fff001fee9a = t1011;
    *(uint8_t*)0x7fff001fee99 = t1012;
    *(uint64_t*)0x7fff001fee98 = v17157;

    // 0x14188e385: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v17170;

    // 0x14188e3a2: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fedef = 0x3f;
    *(uint8_t*)0x7fff001fedee = 0x2f;
    *(uint8_t*)0x7fff001feded = 0x58;
    *(uint8_t*)0x7fff001fedec = 0x63;
    *(uint8_t*)0x7fff001fedeb = 0x3f;
    *(uint8_t*)0x7fff001fedea = 0xec;
    *(uint8_t*)0x7fff001fede9 = 0x44;
    *(uint64_t*)0x7fff001fede8 = v17189;

    // 0x14188e41b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee97 = t1013;
    *(uint8_t*)0x7fff001fee96 = t1014;
    *(uint8_t*)0x7fff001fee95 = t1015;
    *(uint8_t*)0x7fff001fee94 = t1016;
    *(uint8_t*)0x7fff001fee93 = t1017;
    *(uint8_t*)0x7fff001fee92 = t1018;
    *(uint8_t*)0x7fff001fee91 = t1019;
    *(uint64_t*)0x7fff001fee90 = v17359;

    // 0x14188e42d: cmp r8, rcx
    *(bytes<0>*)<sym> = t1020;

    // 0x14188e471: mov edx, r8d
    *(bytes<0>*)<sym> = t1021;

    // 0x14188e477: movzx r8d, dl
    *(bytes<0>*)<sym> = t1022;
    *(bytes<0>*)<sym> = t1023;

    // 0x14188e48e: movzx r11d, dil
    *(bytes<0>*)<sym> = t1024;
    *(bytes<0>*)<sym> = t1025;

    // 0x14188e4af: movzx r10d, bl
    *(bytes<0>*)<sym> = t1026;
    *(bytes<0>*)<sym> = t1027;

    // 0x14188e4df: and r11d, 1
    *(bytes<0>*)<sym> = t1028;

    // 0x14188e525: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feecf = t1029;
    *(uint8_t*)0x7fff001feece = t1030;
    *(uint8_t*)0x7fff001feecd = t1031;
    *(uint8_t*)0x7fff001feecc = t1032;
    *(uint8_t*)0x7fff001feecb = t1033;
    *(uint8_t*)0x7fff001feeca = t1034;
    *(uint8_t*)0x7fff001feec9 = t1035;
    *(uint64_t*)0x7fff001feec8 = v17351;

    // 0x14188e529: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001feed7 = t1036;
    *(uint8_t*)0x7fff001feed6 = t1037;
    *(uint8_t*)0x7fff001feed5 = t1038;
    *(uint8_t*)0x7fff001feed4 = t1039;
    *(uint8_t*)0x7fff001feed3 = t1040;
    *(uint8_t*)0x7fff001feed2 = t1041;
    *(uint8_t*)0x7fff001feed1 = t1042;
    *(uint64_t*)0x7fff001feed0 = v17530;

    // 0x14188e52e: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v17581;

    // 0x14188e536: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fefbf = t1043;
    *(uint8_t*)0x7fff001fefbe = t1044;
    *(uint8_t*)0x7fff001fefbd = t1045;
    *(uint8_t*)0x7fff001fefbc = t1046;
    *(uint8_t*)0x7fff001fefbb = t1047;
    *(uint8_t*)0x7fff001fefba = t1048;
    *(uint8_t*)0x7fff001fefb9 = t1049;
    *(uint64_t*)0x7fff001fefb8 = v17633;

    // 0x14188e54d: movzx eax, al
    *(bytes<0>*)<sym> = t1050;
    *(bytes<0>*)<sym> = t1051;

    // 0x14188e55d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fefcf = t1052;
    *(uint8_t*)0x7fff001fefce = t1053;
    *(uint8_t*)0x7fff001fefcd = t1054;
    *(uint8_t*)0x7fff001fefcc = t1055;
    *(uint8_t*)0x7fff001fefcb = t1056;
    *(uint8_t*)0x7fff001fefca = t1057;
    *(uint8_t*)0x7fff001fefc9 = t1058;
    *(uint64_t*)0x7fff001fefc8 = v17763;

    // 0x14188e5a6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff067 = t1059;
    *(uint8_t*)0x7fff001ff066 = t1060;
    *(uint8_t*)0x7fff001ff065 = t1061;
    *(uint8_t*)0x7fff001ff064 = t1062;
    *(uint8_t*)0x7fff001ff063 = t1063;
    *(uint8_t*)0x7fff001ff062 = t1064;
    *(uint8_t*)0x7fff001ff061 = t1065;
    *(uint64_t*)0x7fff001ff060 = v17838;

    // 0x140399a23: call 0x14038d18e
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x39;
    *(uint8_t*)0x7fff001feec1 = 0x9a;
    *(uint64_t*)0x7fff001feec0 = 0x140399a28;
```
