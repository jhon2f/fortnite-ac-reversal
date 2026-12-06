# Devirtualized pseudocode — chain bdll_1803bc625

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc625` |
| seed | `0x43fad9feb98419cc` |
| insns_emulated | `3467` |
| expected_insns | `753` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdcddbd61c86a3daa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 751 |
| raw mem_writes | 6380 |
| stmts after lifting | 1999 |
| constant-only writes before fold | 957 |
| constant-only writes after fold  | 957 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x76c7329104f0e4dc
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xdcddbd61c86a3dac
```

## CSE common sub-expressions

```
    t1 = (v3566 ^ v3562)
    t2 = (v3568 * v3562)
    t3 = (v3579 >> 0x3c)
    t4 = (v3588 >> 0x20)
    t5 = (v3590 >> (zext<64>(extract<7:0>(v3581)) & 0x3f))
    t6 = (v3597 ^ v3575)
    t7 = (v3619 * v3562)
    t8 = (v3630 ^ v3632)
    t9 = (v3634 * v3632)
   t10 = (v3645 >> 0x3c)
   t11 = (v3654 >> 0x20)
   t12 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
   t13 = (v3663 ^ v3641)
   t14 = (v3670 * v3632)
   t15 = (v3626 ^ v3677)
   t16 = (v3564 ^ v3690)
   t17 = (v3692 * v3690)
   t18 = (v3703 >> 0x3c)
   t19 = (v3712 >> 0x20)
   t20 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t21 = (v3728 + v3681)
   t22 = (v3721 ^ v3699)
   t23 = (v3738 * v3690)
   t24 = (v3745 ^ v3677)
   t25 = (v3756 ^ v3758)
   t26 = (v3760 * v3758)
   t27 = (v3771 >> 0x3c)
   t28 = (v3780 >> 0x20)
   t29 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
   t30 = (v3796 ^ v3749)
   t31 = (v3789 ^ v3767)
   t32 = (v3805 * v3758)
   t33 = (v3812 ^ v3677)
   t34 = (v3823 ^ v3816)
   t35 = (v3825 | v3798)
   t36 = concat(0x0, ((v3867 == 1) ? 0x1 : 0x0))
   t37 = (v3871 ^ v3873)
   t38 = (v3875 * v3873)
   t39 = (v3886 >> 0x3c)
   t40 = (v3895 >> 0x20)
   t41 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t42 = (v3904 ^ v3882)
   t43 = (v3911 * v3873)
   t44 = (v3918 ^ v3677)
   t45 = concat(0x0, ((v3937 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3943)
   t47 = (v3944 * v3730)
   t48 = (v3961 ^ v3957)
   t49 = (v3963 * v3957)
   t50 = (v3974 >> 0x3c)
   t51 = (v3983 >> 0x20)
   t52 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t53 = (v3992 ^ v3970)
   t54 = (v4008 ^ v4006)
   t55 = (v4010 * v4006)
   t56 = (v4021 >> 0x3c)
   t57 = (v4030 >> 0x20)
   t58 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t59 = (v3999 * v3957)
   t60 = (v4039 ^ v4017)
   t61 = (v4050 * v4006)
   t62 = (v4072 - v3955)
   t63 = (v4074 + 0x11f04)
   t64 = (v4046 ^ v4057)
   t65 = (v4116 ^ v4109)
   t66 = concat(0x0, ((v4130 == 0) ? 0x1 : 0x0))
   t67 = (v4147 ^ v4145)
   t68 = (v4149 * v4145)
   t69 = (v4160 >> 0x3c)
   t70 = (v4169 >> 0x20)
   t71 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t72 = (v4178 ^ v4156)
   t73 = (v4185 * v4145)
   t74 = (v4192 ^ v4057)
   t75 = (v4203 ^ v4196)
   t76 = concat(0x0, ((v4217 == 0) ? 0x1 : 0x0))
   t77 = (v4212 | v4125)
   t78 = concat(extract<63:8>(v4196), ((v4237 == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v4196), (((v4237 == 1) ? 0x1 : 0x0) & 0x1))
   t80 = (v4250 ^ v4248)
   t81 = (v4252 * v4248)
   t82 = (v4263 >> 0x3c)
   t83 = (v4272 >> 0x20)
   t84 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t85 = (v4281 ^ v4259)
   t86 = (v4288 * v4248)
   t87 = (v4295 ^ v4057)
   t88 = concat(0x0, ((v4328 == 0) ? 0x1 : 0x0))
   t89 = concat(0x0, ((v4328 == 1) ? 0x1 : 0x0))
   t90 = (v4349 ^ v4347)
   t91 = (v4351 * v4347)
   t92 = (v4362 >> 0x3c)
   t93 = (v4371 >> 0x20)
   t94 = (v4373 >> (zext<64>(extract<7:0>(v4364)) & 0x3f))
   t95 = zext<?>(v4388)
   t96 = zext<?>(v4391)
   t97 = (v4380 ^ v4358)
   t98 = (v4412 * v4347)
   t99 = (v4419 ^ v4057)
  t100 = (v4082 + v4105)
  t101 = (v4454 - v4441)
  t102 = (v4504 + v4456)
  t103 = (v4506 * v4399)
  t104 = (v4441 + v4659)
  t105 = (v4682 - v4674)
  t106 = (v4891 - v4674)
  t107 = (v4893 - v4705)
  t108 = (v4909 + v4901)
  t109 = (v4919 + v4082)
  t110 = (v4105 + v4921)
  t111 = (v4940 + v4659)
  t112 = (v4948 + v4705)
  t113 = (v4964 + v4956)
  t114 = zext<?>(v4997)
  t115 = zext<?>(v5000)
  t116 = zext<?>(v5008)
  t117 = zext<?>(v5019)
  t118 = zext<?>(v5024)
  t119 = zext<?>(v5032)
  t120 = zext<?>(v5041)
  t121 = zext<?>(v5044)
  t122 = zext<?>(v5053)
  t123 = (v5061 >> 0x15)
  t124 = (v5070 >> 0x14)
  t125 = zext<?>(v5081)
  t126 = concat(0x0, ((v5098 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5123)
  t129 = zext<?>(v5132)
  t130 = zext<?>(v5144)
  t131 = zext<?>(v5149)
  t132 = zext<?>(v5158)
  t133 = (v5159 << 0x15)
  t134 = (v5054 | v5169)
  t135 = zext<?>(v5183)
  t136 = zext<?>(v5191)
  t137 = (v5072 >> 0x2a)
  t138 = (v5199 >> 0x29)
  t139 = zext<?>(v5215)
  t140 = concat(0x0, ((v5235 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5239)
  t142 = zext<?>(v5242)
  t143 = concat(0x0, ((v5259 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5267)
  t145 = zext<?>(v5275)
  t146 = zext<?>(v5284)
  t147 = concat(0x0, ((v5305 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5309)
  t149 = zext<?>(v5312)
  t150 = concat(0x0, (((~(v5329) & ~(v5333)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5337)
  t152 = (v5346 & v5176)
  t153 = zext<?>(v5355)
  t154 = zext<?>(v5365)
  t155 = zext<?>(v5370)
  t156 = zext<?>(v5378)
  t157 = zext<?>(v5387)
  t158 = zext<?>(v5396)
  t159 = (v5388 << 0x2a)
  t160 = (v5348 | v5404)
  t161 = concat(0x0, (((v5235 == 1) ? 0x1 : 0x0) & v5139))
  t162 = concat(0x0, (((v5259 == 1) ? 0x1 : 0x0) | (((v5235 == 1) ? 0x1 : 0x0) & v5139)))
  t163 = (v5434 >> 0x3f)
  t164 = zext<?>(v5445)
  t165 = concat(extract<63:8>(v5338), ((v5458 == 1) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v5338), (((v5458 == 1) ? 0x1 : 0x0) & (((v5259 == 1) ? 0x1 : 0x0) | (((v5235 == 1) ? 0x1 : 0x0) & v5139))))
  t167 = concat(0x0, ((v5471 == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((v5471 == 1) ? 0x1 : 0x0) | (((v5458 == 1) ? 0x1 : 0x0) & (((v5259 == 1) ? 0x1 : 0x0) | (((v5235 == 1) ? 0x1 : 0x0) & v5139)))))
  t169 = concat(0x0, ((((v5471 == 1) ? 0x1 : 0x0) | (((v5458 == 1) ? 0x1 : 0x0) & (((v5259 == 1) ? 0x1 : 0x0) | (((v5235 == 1) ? 0x1 : 0x0) & v5139)))) ^ extract<7:0>(v5445)))
  t170 = concat(extract<63:8>(v5338), (((~(v5495) & ~(v5499)) == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v5305 == 1) ? 0x1 : 0x0) & (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, ((((~(v5329) & ~(v5333)) == 1) ? 0x1 : 0x0) | (((v5305 == 1) ? 0x1 : 0x0) & (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0))))
  t173 = zext<?>(v5534)
  t174 = concat(0x96ff674beab194, ((v5541 == 1) ? 0x1 : 0x0))
  t175 = concat(0x96ff674beab194, (((v5541 == 1) ? 0x1 : 0x0) & ((((~(v5329) & ~(v5333)) == 1) ? 0x1 : 0x0) | (((v5305 == 1) ? 0x1 : 0x0) & (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0)))))
  t176 = concat(0x96ff674beab194, ((((v5541 == 1) ? 0x1 : 0x0) & ((((~(v5329) & ~(v5333)) == 1) ? 0x1 : 0x0) | (((v5305 == 1) ? 0x1 : 0x0) & (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0)))) | (((~(v5495) & ~(v5499)) == 1) ? 0x1 : 0x0)))
  t177 = concat(0x96ff674beab194, (((((v5541 == 1) ? 0x1 : 0x0) & ((((~(v5329) & ~(v5333)) == 1) ? 0x1 : 0x0) | (((v5305 == 1) ? 0x1 : 0x0) & (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0)))) | (((~(v5495) & ~(v5499)) == 1) ? 0x1 : 0x0)) ^ ((((v5471 == 1) ? 0x1 : 0x0) | (((v5458 == 1) ? 0x1 : 0x0) & (((v5259 == 1) ? 0x1 : 0x0) | (((v5235 == 1) ? 0x1 : 0x0) & v5139)))) ^ extract<7:0>(v5445))))
  t178 = zext<?>(v5567)
  t179 = (v5568 << 0x3f)
  t180 = ((extract<0:0>((v5411 >> 0x3f)) == 0) ? v5411 : (v5411 & (v5411 - 0x8000000000000000)))
  t181 = (v5578 | v5570)
  t182 = (v5432 - v5643)
  t183 = (v5655 | v5657)
  t184 = (v5659 * v5645)
  t185 = (v5619 ^ v5643)
  t186 = (v5670 - v5643)
  t187 = (v5679 - v5666)
  t188 = (v5695 + v5666)
  t189 = (v5707 + v2792)
  t190 = (v5709 - v5719)
  t191 = (v5734 + v5726)
  t192 = (v5736 * v5653)
  t193 = (v5744 + v5719)
  t194 = (v5769 - v4082)
  t195 = (v5771 - v2960)
  t196 = (v5787 + v5779)
  t197 = zext<?>(v5797)
  t198 = (v5800 * v5798)
  t199 = (v5798 - v3012)
  t200 = (v5859 * v5748)
  t201 = (v5853 - v5867)
  t202 = (v5890 + v5882)
  t203 = (v5882 - v5902)
  t204 = (v5914 + v5906)
  t205 = (v5643 + v5699)
  t206 = -(v5699)
  t207 = (v5957 - v5750)
  t208 = (v6073 - v6075)
  t209 = (v6077 * v6066)
  t210 = (v5677 - v6075)
  t211 = (v6075 + v6085)
  t212 = (v6089 - v6085)
  t213 = (v6113 + v6097)
  t214 = (v6151 - v6153)
  t215 = (v6155 - v6012)
  t216 = (v6171 + v6163)
  t217 = (v6173 * v6066)
  t218 = (v6185 - v6181)
  t219 = (v6201 + v6193)
  t220 = (v6211 + v6181)
  t221 = (v6229 + v6221)
  t222 = (v6231 + v6239)
  t223 = (v6262 | v4219)
  t224 = (v6264 | v4330)
  t225 = (v6271 | v6001)
  t226 = (v6287 * v6285)
  t227 = (v6293 + v6289)
  t228 = (v6295 * v2999)
  t229 = (v5802 - v6318)
  t230 = (v6320 - v5814)
  t231 = (v6328 * v6336)
  t232 = (v6338 + v5814)
  t233 = (v6318 + v6342)
  t234 = -(v6342)
  t235 = (v6366 + v6350)
  t236 = (v6430 * v6336)
  t237 = (v6418 + v6438)
  t238 = (v6452 - v6438)
  t239 = (v6476 + v6460)
  t240 = (v6499 + v5750)
  t241 = (v6528 + v6219)
  t242 = (v6538 + v6530)
  t243 = (v6567 + v5867)
  t244 = (v6575 + v5902)
  t245 = (v6599 + v6591)
  t246 = (v6601 + v4978)
  t247 = (v6793 * v6791)
  t248 = (v6799 >> 0x20)
  t249 = (v6808 >> 0x3c)
  t250 = (v6801 >> (zext<64>(extract<7:0>(v6810)) & 0x3f))
  t251 = (v6817 ^ v6795)
  t252 = (v6826 * v6791)
  t253 = (v6833 ^ v6789)
  t254 = (v6844 * v6837)
  t255 = -(v6846)
  t256 = (v6862 * v6837)
  t257 = -(v6864)
  t258 = (v6880 * v6837)
  t259 = -(v6882)
  t260 = (v6898 * v6837)
  t261 = (v6904 ^ v6789)
  t262 = (v6906 ^ v6900)
  t263 = (v6920 * v6837)
  t264 = (v6926 - v6922)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2247)
  t322 = extract<55:48>(v2247)
  t323 = extract<47:40>(v2247)
  t324 = extract<39:32>(v2247)
  t325 = extract<31:24>(v2247)
  t326 = extract<23:16>(v2247)
  t327 = extract<15:8>(v2247)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2973)
  t350 = extract<55:48>(v2973)
  t351 = extract<47:40>(v2973)
  t352 = extract<39:32>(v2973)
  t353 = extract<31:24>(v2973)
  t354 = extract<23:16>(v2973)
  t355 = extract<15:8>(v2973)
  t356 = extract<63:56>(v2986)
  t357 = extract<55:48>(v2986)
  t358 = extract<47:40>(v2986)
  t359 = extract<39:32>(v2986)
  t360 = extract<31:24>(v2986)
  t361 = extract<23:16>(v2986)
  t362 = extract<15:8>(v2986)
  t363 = extract<63:56>(v2999)
  t364 = extract<55:48>(v2999)
  t365 = extract<47:40>(v2999)
  t366 = extract<39:32>(v2999)
  t367 = extract<31:24>(v2999)
  t368 = extract<23:16>(v2999)
  t369 = extract<15:8>(v2999)
  t370 = extract<63:56>(v3012)
  t371 = extract<55:48>(v3012)
  t372 = extract<47:40>(v3012)
  t373 = extract<39:32>(v3012)
  t374 = extract<31:24>(v3012)
  t375 = extract<23:16>(v3012)
  t376 = extract<15:8>(v3012)
  t377 = extract<63:56>(v3025)
  t378 = extract<55:48>(v3025)
  t379 = extract<47:40>(v3025)
  t380 = extract<39:32>(v3025)
  t381 = extract<31:24>(v3025)
  t382 = extract<23:16>(v3025)
  t383 = extract<15:8>(v3025)
  t384 = extract<63:56>(v2805)
  t385 = extract<55:48>(v2805)
  t386 = extract<47:40>(v2805)
  t387 = extract<39:32>(v2805)
  t388 = extract<31:24>(v2805)
  t389 = extract<23:16>(v2805)
  t390 = extract<15:8>(v2805)
  t391 = (v3922 - v3929)
  t392 = (extract<31:0>(v3941) & extract<31:0>(v3869))
  t393 = (v4299 - v4306)
  t394 = (((v4237 == 1) ? 0x1 : 0x0) & 0x1)
  t395 = zext<?>(v4387)
  t396 = (extract<31:0>(v4345) & v4388)
  t397 = extract<63:56>(v4392)
  t398 = extract<55:48>(v4392)
  t399 = extract<47:40>(v4392)
  t400 = extract<39:32>(v4392)
  t401 = extract<31:24>(v4391)
  t402 = extract<23:16>(v4391)
  t403 = extract<15:8>(v4391)
  t404 = extract<63:56>(v4423)
  t405 = extract<55:48>(v4423)
  t406 = extract<47:40>(v4423)
  t407 = extract<39:32>(v4423)
  t408 = extract<31:24>(v4423)
  t409 = extract<23:16>(v4423)
  t410 = extract<15:8>(v4423)
  t411 = extract<63:56>(v4082)
  t412 = extract<55:48>(v4082)
  t413 = extract<47:40>(v4082)
  t414 = extract<39:32>(v4082)
  t415 = extract<31:24>(v4082)
  t416 = extract<23:16>(v4082)
  t417 = extract<15:8>(v4082)
  t418 = extract<63:56>(v4921)
  t419 = extract<55:48>(v4921)
  t420 = extract<47:40>(v4921)
  t421 = extract<39:32>(v4921)
  t422 = extract<31:24>(v4921)
  t423 = extract<23:16>(v4921)
  t424 = extract<15:8>(v4921)
  t425 = extract<63:56>(v4978)
  t426 = extract<55:48>(v4978)
  t427 = extract<47:40>(v4978)
  t428 = extract<39:32>(v4978)
  t429 = extract<31:24>(v4978)
  t430 = extract<23:16>(v4978)
  t431 = extract<15:8>(v4978)
  t432 = extract<31:0>(v3959)
  t433 = (v4997 & 0x8a90)
  t434 = (v5000 + v5000)
  t435 = extract<31:0>((v5017 + v3959))
  t436 = (v5019 & 0x1fffff)
  t437 = -(v5008)
  t438 = extract<31:0>((v5033 + v3959))
  t439 = (v5041 + 0x108a90)
  t440 = (v5044 & 0x1fffff)
  t441 = (extract<31:0>(v5074) & 0xfa8a5)
  t442 = (v5024 - 0x108a90)
  t443 = (v5053 - v5024)
  t444 = (extract<31:0>(v5063) + extract<31:0>(v5104))
  t445 = extract<31:0>(v5104)
  t446 = ((v5098 == 1) ? 0x1 : 0x0)
  t447 = extract<31:0>((v5124 + v5142))
  t448 = (v5144 - v5081)
  t449 = (v5149 - extract<31:0>(v5121))
  t450 = (v5144 & 0x1fffff)
  t451 = (v5158 & 0x1fffff)
  t452 = (extract<31:0>(v5208) & 0x1e565)
  t453 = (v5123 & 0x1fffff)
  t454 = extract<31:0>(v5237)
  t455 = (v5239 & v5132)
  t456 = (v5183 - 0x17d452)
  t457 = (v5242 | extract<31:0>(v5265))
  t458 = (v5081 + extract<31:0>(v5121))
  t459 = -(v5275)
  t460 = (v5284 & 0x1fffff)
  t461 = extract<31:0>(v5307)
  t462 = (v5309 & extract<31:0>(v5121))
  t463 = (v5191 - v5183)
  t464 = (v5267 + extract<31:0>(v5201))
  t465 = (v5312 | extract<31:0>(v5335))
  t466 = extract<31:0>((v5338 + v5363))
  t467 = (v5365 & 0x1fffff)
  t468 = (v5365 - v5215)
  t469 = (v5378 - v5355)
  t470 = (0x1fffff & v5387)
  t471 = (extract<31:0>(v5436) ^ 0x4ca2d85b)
  t472 = (v5337 & 0x1fffff)
  t473 = (v5370 - 0xf2b2)
  t474 = (v5396 - v5370)
  t475 = (v5355 + v5215)
  t476 = (((((v5541 == 1) ? 0x1 : 0x0) & ((((~(v5329) & ~(v5333)) == 1) ? 0x1 : 0x0) | (((v5305 == 1) ? 0x1 : 0x0) & (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0)))) | (((~(v5495) & ~(v5499)) == 1) ? 0x1 : 0x0)) ^ ((((v5471 == 1) ? 0x1 : 0x0) | (((v5458 == 1) ? 0x1 : 0x0) & (((v5259 == 1) ? 0x1 : 0x0) | (((v5235 == 1) ? 0x1 : 0x0) & v5139)))) ^ extract<7:0>(v5445)))
  t477 = zext<?>(v5566)
  t478 = extract<63:56>(v5580)
  t479 = extract<55:48>(v5580)
  t480 = extract<47:40>(v5580)
  t481 = extract<39:32>(v5580)
  t482 = extract<31:24>(v5580)
  t483 = extract<23:16>(v5580)
  t484 = extract<15:8>(v5580)
  t485 = extract<63:56>(v5432)
  t486 = extract<55:48>(v5432)
  t487 = extract<47:40>(v5432)
  t488 = extract<39:32>(v5432)
  t489 = extract<31:24>(v5432)
  t490 = extract<23:16>(v5432)
  t491 = extract<15:8>(v5432)
  t492 = extract<63:56>(v5750)
  t493 = extract<55:48>(v5750)
  t494 = extract<47:40>(v5750)
  t495 = extract<39:32>(v5750)
  t496 = extract<31:24>(v5750)
  t497 = extract<23:16>(v5750)
  t498 = extract<15:8>(v5750)
  t499 = extract<31:0>(v2986)
  t500 = extract<63:56>(v5867)
  t501 = extract<55:48>(v5867)
  t502 = extract<47:40>(v5867)
  t503 = extract<39:32>(v5867)
  t504 = extract<31:24>(v5867)
  t505 = extract<23:16>(v5867)
  t506 = extract<15:8>(v5867)
  t507 = extract<63:56>(v5924)
  t508 = extract<55:48>(v5924)
  t509 = extract<47:40>(v5924)
  t510 = extract<39:32>(v5924)
  t511 = extract<31:24>(v5924)
  t512 = extract<23:16>(v5924)
  t513 = extract<15:8>(v5924)
  t514 = extract<63:56>(v6125)
  t515 = extract<55:48>(v6125)
  t516 = extract<47:40>(v6125)
  t517 = extract<39:32>(v6125)
  t518 = extract<31:24>(v6125)
  t519 = extract<23:16>(v6125)
  t520 = extract<15:8>(v6125)
  t521 = extract<63:56>(v6117)
  t522 = extract<55:48>(v6117)
  t523 = extract<47:40>(v6117)
  t524 = extract<39:32>(v6117)
  t525 = extract<31:24>(v6117)
  t526 = extract<23:16>(v6117)
  t527 = extract<15:8>(v6117)
  t528 = extract<63:56>(v6243)
  t529 = extract<55:48>(v6243)
  t530 = extract<47:40>(v6243)
  t531 = extract<39:32>(v6243)
  t532 = extract<31:24>(v6243)
  t533 = extract<23:16>(v6243)
  t534 = extract<15:8>(v6243)
  t535 = extract<63:56>(v6303)
  t536 = extract<55:48>(v6303)
  t537 = extract<47:40>(v6303)
  t538 = extract<39:32>(v6303)
  t539 = extract<31:24>(v6303)
  t540 = extract<23:16>(v6303)
  t541 = extract<15:8>(v6303)
  t542 = extract<63:56>(v6370)
  t543 = extract<55:48>(v6370)
  t544 = extract<47:40>(v6370)
  t545 = extract<39:32>(v6370)
  t546 = extract<31:24>(v6370)
  t547 = extract<23:16>(v6370)
  t548 = extract<15:8>(v6370)
  t549 = extract<63:56>(v6389)
  t550 = extract<55:48>(v6389)
  t551 = extract<47:40>(v6389)
  t552 = extract<39:32>(v6389)
  t553 = extract<31:24>(v6389)
  t554 = extract<23:16>(v6389)
  t555 = extract<15:8>(v6389)
  t556 = extract<63:56>(v6480)
  t557 = extract<55:48>(v6480)
  t558 = extract<47:40>(v6480)
  t559 = extract<39:32>(v6480)
  t560 = extract<31:24>(v6480)
  t561 = extract<23:16>(v6480)
  t562 = extract<15:8>(v6480)
  t563 = extract<63:56>(v6509)
  t564 = extract<55:48>(v6509)
  t565 = extract<47:40>(v6509)
  t566 = extract<39:32>(v6509)
  t567 = extract<31:24>(v6509)
  t568 = extract<23:16>(v6509)
  t569 = extract<15:8>(v6509)
  t570 = extract<63:56>(v6548)
  t571 = extract<55:48>(v6548)
  t572 = extract<47:40>(v6548)
  t573 = extract<39:32>(v6548)
  t574 = extract<31:24>(v6548)
  t575 = extract<23:16>(v6548)
  t576 = extract<15:8>(v6548)
  t577 = extract<63:56>(v6665)
  t578 = extract<55:48>(v6665)
  t579 = extract<47:40>(v6665)
  t580 = extract<39:32>(v6665)
  t581 = extract<31:24>(v6665)
  t582 = extract<23:16>(v6665)
  t583 = extract<15:8>(v6665)
  t584 = extract<63:56>(v6669)
  t585 = extract<55:48>(v6669)
  t586 = extract<47:40>(v6669)
  t587 = extract<39:32>(v6669)
  t588 = extract<31:24>(v6669)
  t589 = extract<23:16>(v6669)
  t590 = extract<15:8>(v6669)
  t591 = extract<63:56>(v6685)
  t592 = extract<55:48>(v6685)
  t593 = extract<47:40>(v6685)
  t594 = extract<39:32>(v6685)
  t595 = extract<31:24>(v6685)
  t596 = extract<23:16>(v6685)
  t597 = extract<15:8>(v6685)
  t598 = extract<63:56>(v6643)
  t599 = extract<55:48>(v6643)
  t600 = extract<47:40>(v6643)
  t601 = extract<39:32>(v6643)
  t602 = extract<31:24>(v6643)
  t603 = extract<23:16>(v6643)
  t604 = extract<15:8>(v6643)
  t605 = extract<63:56>(v6677)
  t606 = extract<55:48>(v6677)
  t607 = extract<47:40>(v6677)
  t608 = extract<39:32>(v6677)
  t609 = extract<31:24>(v6677)
  t610 = extract<23:16>(v6677)
  t611 = extract<15:8>(v6677)
  t612 = extract<7:0>(v6922)
  t613 = (0x2 * extract<7:0>(v6922))
  t614 = (0x3 * extract<7:0>(v6922))
  t615 = (0x4 * extract<7:0>(v6922))
  t616 = (0x5 * extract<7:0>(v6922))
  t617 = (0x6 * extract<7:0>(v6922))
  t618 = (0x7 * extract<7:0>(v6922))
  t619 = (0x8 * extract<7:0>(v6922))
  t620 = (0x9 * extract<7:0>(v6922))
  t621 = (0xa * extract<7:0>(v6922))
  t622 = (0xb * extract<7:0>(v6922))
  t623 = (0xc * extract<7:0>(v6922))
  t624 = (0xd * extract<7:0>(v6922))
  t625 = (0xe * extract<7:0>(v6922))
  t626 = (0xf * extract<7:0>(v6922))
  t627 = (0x10 * extract<7:0>(v6922))
  t628 = (0x11 * extract<7:0>(v6922))
  t629 = (0x12 * extract<7:0>(v6922))
  t630 = (0x13 * extract<7:0>(v6922))
  t631 = (0x14 * extract<7:0>(v6922))
  t632 = (0x15 * extract<7:0>(v6922))
  t633 = (0x16 * extract<7:0>(v6922))
  t634 = (0x17 * extract<7:0>(v6922))
  t635 = (0x18 * extract<7:0>(v6922))
  t636 = (0x19 * extract<7:0>(v6922))
  t637 = (0x1a * extract<7:0>(v6922))
  t638 = (0x1b * extract<7:0>(v6922))
  t639 = (0x1c * extract<7:0>(v6922))
  t640 = (0x1d * extract<7:0>(v6922))
  t641 = (0x1e * extract<7:0>(v6922))
  t642 = (0x1f * extract<7:0>(v6922))
  t643 = (0x20 * extract<7:0>(v6922))
  t644 = (0x21 * extract<7:0>(v6922))
  t645 = (0x22 * extract<7:0>(v6922))
  t646 = (0x23 * extract<7:0>(v6922))
  t647 = (0x24 * extract<7:0>(v6922))
  t648 = (0x25 * extract<7:0>(v6922))
  t649 = (0x26 * extract<7:0>(v6922))
  t650 = (0x27 * extract<7:0>(v6922))
  t651 = (0x28 * extract<7:0>(v6922))
  t652 = (0x29 * extract<7:0>(v6922))
  t653 = (0x2a * extract<7:0>(v6922))
  t654 = (0x2b * extract<7:0>(v6922))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a5f0d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180908962: mov rbp, rsp
    rbp = v2770;

    // 0x18090896c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180908974: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180908979: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1809089a2: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1809089d4: mov r9, r8
    r9 = v2886;

    // 0x1809089e8: mov rsi, rax
    rsi = v2903;

    // 0x1809089fb: mov rsi, r9
    rsi = v2888;

    // 0x1809089fe: or rsi, r11
    rsi = v2835;

    // 0x180908a01: imul r8, rsi
    r8 = v2923;

    // 0x180908a0b: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x180908a17: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180908a20: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180908a2c: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x180908a3b: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x180908a4a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180908a5d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180908a87: mov r8, rax
    r8 = v2903;

    // 0x180908a9a: imul r9, rsi
    r9 = v3096;

    // 0x180908abf: mov r8, rax
    r8 = v2903;

    // 0x180908ad2: imul r9, rsi
    r9 = v3158;

    // 0x180908af7: mov rdi, rax
    rdi = v2903;

    // 0x180908b0a: imul r8, rsi
    r8 = v3220;

    // 0x180908b3f: imul rax, rsi
    rax = v3280;

    // 0x180908b89: mov rcx, r15
    rcx = v2960;

    // 0x180908bb3: mov r15, r14
    r15 = v2807;

    // 0x180908bca: mov rax, rdi
    rax = v3393;

    // 0x180908bcd: imul rax, r11
    rax = v3441;

    // 0x180908bd5: mov r9, qword ptr [rbp - 0x10]
    r9 = v2856;

    // 0x180908bd9: imul rcx, r9
    rcx = v3433;

    // 0x180908bf9: imul rdi, r11
    rdi = v3474;

    // 0x180908c05: mov rax, r12
    rax = v3447;

    // 0x180908c2c: mov r10, qword ptr [rbp - 0x60]
    r10 = v2986;

    // 0x180908c30: mov r8, r10
    r8 = v3564;

    // 0x180908c33: xor r8, rsi
    r8 = t1;

    // 0x180908c36: imul r8, rsi
    r8 = t2;

    // 0x180908c3a: mov rcx, r8
    rcx = v3575;

    // 0x180908c3d: shr rcx, 0x3c
    rcx = t3;

    // 0x180908c41: mov rdi, r8
    rdi = v3575;

    // 0x180908c44: shr rdi, 0x20
    rdi = t4;

    // 0x180908c48: shr rdi, cl
    rdi = t5;

    // 0x180908c52: xor rdi, r8
    rdi = t6;

    // 0x180908c55: imul rdi, rsi
    rdi = t7;

    // 0x180908c59: mov rsi, r10
    rsi = v3564;

    // 0x180908c66: xor rsi, r8
    rsi = t8;

    // 0x180908c69: imul rsi, r8
    rsi = t9;

    // 0x180908c6d: mov rcx, rsi
    rcx = v3641;

    // 0x180908c70: shr rcx, 0x3c
    rcx = t10;

    // 0x180908c74: mov rax, rsi
    rax = v3641;

    // 0x180908c77: shr rax, 0x20
    rax = t11;

    // 0x180908c7b: shr rax, cl
    rax = t12;

    // 0x180908c7e: xor rax, rsi
    rax = t13;

    // 0x180908c81: imul rax, r8
    rax = t14;

    // 0x180908c85: xor rdi, rax
    rdi = t15;

    // 0x180908c88: mov r14, r10
    r14 = v3564;

    // 0x180908c95: xor r10, rbx
    r10 = t16;

    // 0x180908c98: imul r10, rbx
    r10 = t17;

    // 0x180908c9c: mov rcx, r10
    rcx = v3699;

    // 0x180908c9f: shr rcx, 0x3c
    rcx = t18;

    // 0x180908ca3: mov r8, r10
    r8 = v3699;

    // 0x180908ca6: shr r8, 0x20
    r8 = t19;

    // 0x180908caa: shr r8, cl
    r8 = t20;

    // 0x180908cb7: add rsi, rdi
    rsi = t21;

    // 0x180908cba: xor r8, r10
    r8 = t22;

    // 0x180908cbd: imul r8, rbx
    r8 = t23;

    // 0x180908cc1: xor r8, rax
    r8 = t24;

    // 0x180908cc4: mov rdi, r14
    rdi = v3688;

    // 0x180908cd1: xor rdi, r10
    rdi = t25;

    // 0x180908cd4: imul rdi, r10
    rdi = t26;

    // 0x180908cd8: mov rcx, rdi
    rcx = v3767;

    // 0x180908cdb: shr rcx, 0x3c
    rcx = t27;

    // 0x180908cdf: mov rbx, rdi
    rbx = v3767;

    // 0x180908ce2: shr rbx, 0x20
    rbx = t28;

    // 0x180908ce6: shr rbx, cl
    rbx = t29;

    // 0x180908cf3: xor rcx, r8
    rcx = t30;

    // 0x180908cf6: xor rbx, rdi
    rbx = t31;

    // 0x180908cf9: imul rbx, r10
    rbx = t32;

    // 0x180908cfd: xor rbx, rax
    rbx = t33;

    // 0x180908d0a: xor r8, rbx
    r8 = t34;

    // 0x180908d0d: imul rdx, r11
    rdx = v3611;

    // 0x180908d1a: or r8, rcx
    r8 = t35;

    // 0x180908d1d: sete dil
    rdi = t36;

    // 0x180908d21: mov r8, r14
    r8 = v3688;

    // 0x180908d2e: xor r8, r10
    r8 = t37;

    // 0x180908d31: imul r8, r10
    r8 = t38;

    // 0x180908d35: mov rcx, r8
    rcx = v3882;

    // 0x180908d38: shr rcx, 0x3c
    rcx = t39;

    // 0x180908d3c: mov rbx, r8
    rbx = v3882;

    // 0x180908d3f: shr rbx, 0x20
    rbx = t40;

    // 0x180908d43: shr rbx, cl
    rbx = t41;

    // 0x180908d46: xor rbx, r8
    rbx = t42;

    // 0x180908d49: imul rbx, r10
    rbx = t43;

    // 0x180908d4d: xor rbx, rax
    rbx = t44;

    // 0x180908d62: sete al
    rax = t45;

    // 0x180908d65: and eax, edi
    rax = t46;

    // 0x180908d67: imul rax, rsi
    rax = t47;

    // 0x180908d6b: mov rdx, rax
    rdx = v3951;

    // 0x180908d78: mov r13, qword ptr [rbp - 8]
    r13 = v2973;

    // 0x180908d7c: mov rsi, r13
    rsi = v3959;

    // 0x180908d7f: xor rsi, rax
    rsi = t48;

    // 0x180908d82: imul rsi, rax
    rsi = t49;

    // 0x180908d86: mov rcx, rsi
    rcx = v3970;

    // 0x180908d89: shr rcx, 0x3c
    rcx = t50;

    // 0x180908d8d: mov rdi, rsi
    rdi = v3970;

    // 0x180908d90: shr rdi, 0x20
    rdi = t51;

    // 0x180908d94: shr rdi, cl
    rdi = t52;

    // 0x180908d97: xor rdi, rsi
    rdi = t53;

    // 0x180908da4: mov r10, r13
    r10 = v3959;

    // 0x180908da7: xor r10, r8
    r10 = t54;

    // 0x180908daa: imul r10, r8
    r10 = t55;

    // 0x180908dae: mov rcx, r10
    rcx = v4017;

    // 0x180908db1: shr rcx, 0x3c
    rcx = t56;

    // 0x180908db5: mov rsi, r10
    rsi = v4017;

    // 0x180908db8: shr rsi, 0x20
    rsi = t57;

    // 0x180908dbc: shr rsi, cl
    rsi = t58;

    // 0x180908dbf: imul rdi, rax
    rdi = t59;

    // 0x180908dc3: xor rsi, r10
    rsi = t60;

    // 0x180908dc6: imul rsi, r8
    rsi = t61;

    // 0x180908dca: mov r14, r9
    r14 = v3449;

    // 0x180908ddd: sub r9, rdx
    r9 = t62;

    // 0x180908de0: mov r11, rdx
    r11 = v3955;

    // 0x180908de3: add r9, 0x11f04
    r9 = t63;

    // 0x180908df1: imul r9, rcx
    r9 = v4084;

    // 0x180908df5: xor rdi, rsi
    rdi = t64;

    // 0x180908e04: xor r8, rdi
    r8 = t65;

    // 0x180908e07: setne cl
    rcx = t66;

    // 0x180908e18: mov r10, r13
    r10 = v3959;

    // 0x180908e1b: xor r10, rdi
    r10 = t67;

    // 0x180908e1e: imul r10, rdi
    r10 = t68;

    // 0x180908e22: mov rcx, r10
    rcx = v4156;

    // 0x180908e25: shr rcx, 0x3c
    rcx = t69;

    // 0x180908e29: mov rbx, r10
    rbx = v4156;

    // 0x180908e2c: shr rbx, 0x20
    rbx = t70;

    // 0x180908e30: shr rbx, cl
    rbx = t71;

    // 0x180908e33: xor rbx, r10
    rbx = t72;

    // 0x180908e36: imul rbx, rdi
    rbx = t73;

    // 0x180908e3a: xor rbx, rsi
    rbx = t74;

    // 0x180908e49: xor rcx, rbx
    rcx = t75;

    // 0x180908e4c: setne dl
    rdx = t76;

    // 0x180908e56: or rcx, r8
    rcx = t77;

    // 0x180908e59: sete bl
    rbx = t78;

    // 0x180908e5c: and bl, r14b
    rbx = t79;

    // 0x180908e69: mov rdi, r13
    rdi = v3959;

    // 0x180908e6c: xor rdi, rdx
    rdi = t80;

    // 0x180908e6f: imul rdi, rdx
    rdi = t81;

    // 0x180908e73: mov rcx, rdi
    rcx = v4259;

    // 0x180908e76: shr rcx, 0x3c
    rcx = t82;

    // 0x180908e7a: mov r8, rdi
    r8 = v4259;

    // 0x180908e7d: shr r8, 0x20
    r8 = t83;

    // 0x180908e81: shr r8, cl
    r8 = t84;

    // 0x180908e84: xor r8, rdi
    r8 = t85;

    // 0x180908e87: imul r8, rdx
    r8 = t86;

    // 0x180908e8b: xor r8, rsi
    r8 = t87;

    // 0x180908e9f: setne dil
    rdi = t88;

    // 0x180908eaa: sete dl
    rdx = t89;

    // 0x180908ead: mov r8, rdx
    r8 = v4343;

    // 0x180908eba: mov rdi, r13
    rdi = v3959;

    // 0x180908ebd: xor rdi, rdx
    rdi = t90;

    // 0x180908ec0: imul rdi, rdx
    rdi = t91;

    // 0x180908ec4: mov rcx, rdi
    rcx = v4358;

    // 0x180908ec7: shr rcx, 0x3c
    rcx = t92;

    // 0x180908ecb: mov r10, rdi
    r10 = v4358;

    // 0x180908ece: shr r10, 0x20
    r10 = t93;

    // 0x180908ed2: shr r10, cl
    r10 = t94;

    // 0x180908ed5: movzx ecx, bl
    rcx = t95;

    // 0x180908ed8: and r8d, ecx
    r8 = t96;

    // 0x180908edb: mov rax, r8
    rax = v4392;

    // 0x180908ee2: xor r10, rdi
    r10 = t97;

    // 0x180908ee5: imul r10, rdx
    r10 = t98;

    // 0x180908ee9: xor r10, rsi
    r10 = t99;

    // 0x180908ef0: lea rdi, [r11 + r9]
    rdi = t100;

    // 0x180908efb: mov r8, r10
    r8 = v4423;

    // 0x180908efe: sub r8, rdi
    r8 = t101;

    // 0x180908f0b: mov rbx, r12
    rbx = v3447;

    // 0x180908f0e: xor rbx, r10
    rbx = v4464;

    // 0x180908f15: mov rcx, rbx
    rcx = v4475;

    // 0x180908f1c: mov rsi, rbx
    rsi = v4475;

    // 0x180908f30: add rdx, r8
    rdx = t102;

    // 0x180908f44: mov r10, r12
    r10 = v3447;

    // 0x180908f47: xor r10, r8
    r10 = v4525;

    // 0x180908f4e: mov rcx, r10
    rcx = v4536;

    // 0x180908f55: mov rbx, r10
    rbx = v4536;

    // 0x180908f5c: shr rbx, cl
    rbx = v4551;

    // 0x180908f73: mov r10, r12
    r10 = v3447;

    // 0x180908f76: xor r10, r8
    r10 = v4583;

    // 0x180908f7d: mov rcx, r10
    rcx = v4594;

    // 0x180908f84: mov r14, r10
    r14 = v4594;

    // 0x180908fb2: imul rdx, rax
    rdx = t103;

    // 0x180908fb6: mov rax, qword ptr [rbp - 0x18]
    rax = v2835;

    // 0x180908fc1: add rdi, rdx
    rdi = t104;

    // 0x180908fce: sub rsi, rdi
    rsi = t105;

    // 0x180908fd9: imul rsi, r10
    rsi = v4684;

    // 0x180908fee: mov r14, r12
    r14 = v3447;

    // 0x180908ff1: xor r14, r10
    r14 = v4718;

    // 0x180908ff8: mov rcx, r14
    rcx = v4729;

    // 0x180908fff: mov r15, r14
    r15 = v4729;

    // 0x18090902a: mov r14, r10
    r14 = v4800;

    // 0x180909037: xor r12, r10
    r12 = v4804;

    // 0x18090903e: mov rcx, r12
    rcx = v4813;

    // 0x180909045: mov r15, r12
    r15 = v4813;

    // 0x18090906e: mov rcx, r15
    rcx = v4873;

    // 0x180909071: sub rcx, rdi
    rcx = t106;

    // 0x180909074: sub rcx, rsi
    rcx = t107;

    // 0x180909081: add rdi, rcx
    rdi = t108;

    // 0x180909084: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2792;

    // 0x180909088: add rcx, r11
    rcx = t109;

    // 0x180909092: add r9, rcx
    r9 = t110;

    // 0x180909095: add r9, rdx
    r9 = t111;

    // 0x180909098: add r9, rsi
    r9 = t112;

    // 0x1809090a5: add rcx, r9
    rcx = t113;

    // 0x1809090ac: add rcx, rdi
    rcx = v4966;

    // 0x1809090b3: mov eax, r13d
    rax = t114;

    // 0x1809090b6: and eax, 0x8a90
    rax = t115;

    // 0x1809090bb: add eax, eax
    rax = t116;

    // 0x1809090c2: lea edx, [rcx + r13]
    rdx = t117;

    // 0x1809090cc: and edx, r15d
    rdx = t118;

    // 0x1809090cf: neg eax
    rax = t119;

    // 0x1809090d1: lea r8d, [rax + r13]
    r8 = t120;

    // 0x1809090d5: add r8d, 0x108a90
    r8 = t121;

    // 0x1809090dc: and r8d, r15d
    r8 = t122;

    // 0x1809090df: mov rax, r13
    rax = v3959;

    // 0x1809090e2: shr rax, 0x15
    rax = t123;

    // 0x1809090e6: mov r10, r13
    r10 = v3959;

    // 0x1809090e9: mov rsi, r13
    rsi = v3959;

    // 0x1809090ec: shr r10, 0x14
    r10 = t124;

    // 0x1809090f0: and r10d, 0xfa8a5
    r10 = t125;

    // 0x1809090fb: setb dil
    rdi = t126;

    // 0x180909105: seta r13b
    r13 = t127;

    // 0x180909109: add eax, edi
    rax = t128;

    // 0x18090910b: mov ebx, edi
    rbx = t129;

    // 0x180909116: lea ecx, [rax + r11]
    rcx = t130;

    // 0x18090911a: mov edx, ecx
    rdx = t130;

    // 0x18090911c: sub ecx, r10d
    rcx = t131;

    // 0x18090911f: sub ecx, r13d
    rcx = t132;

    // 0x180909122: mov edi, ecx
    rdi = t132;

    // 0x180909124: shl rcx, 0x15
    rcx = t133;

    // 0x180909128: or r8, rcx
    r8 = t134;

    // 0x18090912b: and edx, r15d
    rdx = t135;

    // 0x18090912e: and edi, r15d
    rdi = t136;

    // 0x180909131: mov r9, rsi
    r9 = v5072;

    // 0x180909134: shr rsi, 0x2a
    rsi = t137;

    // 0x180909138: shr r9, 0x29
    r9 = t138;

    // 0x18090913c: and r9d, 0x1e565
    r9 = t139;

    // 0x18090914b: sete r12b
    r12 = t140;

    // 0x18090914f: mov eax, r12d
    rax = t141;

    // 0x180909152: and eax, ebx
    rax = t142;

    // 0x180909159: setb cl
    rcx = t143;

    // 0x18090915c: or eax, ecx
    rax = t144;

    // 0x18090915e: add r10d, r13d
    r10 = t145;

    // 0x180909161: neg r10d
    r10 = t146;

    // 0x18090916d: sete bl
    rbx = t147;

    // 0x180909170: mov r14d, ebx
    r14 = t148;

    // 0x180909173: and r14d, r13d
    r14 = t149;

    // 0x18090917b: seta r11b
    r11 = t150;

    // 0x18090917f: add eax, esi
    rax = t151;

    // 0x18090918b: and r10, r8
    r10 = t152;

    // 0x18090918e: or r14d, r11d
    r14 = t153;

    // 0x180909196: lea edi, [rax + rsi]
    rdi = t154;

    // 0x180909199: mov edx, edi
    rdx = t154;

    // 0x18090919b: and edx, r15d
    rdx = t155;

    // 0x18090919e: sub edi, r9d
    rdi = t156;

    // 0x1809091a1: sub edi, r14d
    rdi = t157;

    // 0x1809091a4: and r15d, edi
    r15 = t158;

    // 0x1809091a7: shl rdi, 0x2a
    rdi = t159;

    // 0x1809091ab: or r10, rdi
    r10 = t160;

    // 0x1809091ae: and r12b, byte ptr [rbp - 0x6c]
    r12 = t161;

    // 0x1809091b2: or cl, r12b
    rcx = t162;

    // 0x1809091b5: mov r12, qword ptr [rbp - 8]
    r12 = v2973;

    // 0x1809091b9: mov rdi, r12
    rdi = v5432;

    // 0x1809091bc: shr rdi, 0x3f
    rdi = t163;

    // 0x1809091c0: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x1809091c4: xor edi, r8d
    rdi = t164;

    // 0x1809091cc: sete al
    rax = t165;

    // 0x1809091cf: and al, cl
    rax = t166;

    // 0x1809091d3: setb cl
    rcx = t167;

    // 0x1809091d6: or cl, al
    rcx = t168;

    // 0x1809091d8: xor cl, dil
    rcx = t169;

    // 0x1809091de: seta al
    rax = t170;

    // 0x1809091e1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3455;

    // 0x1809091e5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3493;

    // 0x1809091e9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3836;

    // 0x1809091f1: and bl, r13b
    rbx = t171;

    // 0x1809091f4: or r11b, bl
    r11 = t172;

    // 0x1809091f7: add r14d, r9d
    r14 = t173;

    // 0x1809091fa: sete dl
    rdx = t174;

    // 0x1809091fd: and dl, r11b
    rdx = t175;

    // 0x180909200: or dl, al
    rdx = t176;

    // 0x180909202: xor dl, cl
    rdx = t177;

    // 0x180909204: movzx eax, dl
    rax = t178;

    // 0x180909207: shl rax, 0x3f
    rax = t179;

    // 0x18090920b: btr r10, 0x3f
    r10 = t180;

    // 0x180909210: or r10, rax
    r10 = t181;

    // 0x180909224: mov rsi, r8
    rsi = v5443;

    // 0x180909234: mov r13, rcx
    r13 = v5611;

    // 0x18090923f: mov r14, qword ptr [rbp - 0x68]
    r14 = v3025;

    // 0x180909243: sub r12, r14
    r12 = t182;

    // 0x180909246: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4392;

    // 0x18090924a: mov rax, rdx
    rax = v5653;

    // 0x18090924d: mov r8, qword ptr [rbp - 0x38]
    r8 = v4092;

    // 0x180909251: or rax, r8
    rax = t183;

    // 0x180909254: imul rax, r12
    rax = t184;

    // 0x180909258: xor r13, r14
    r13 = t185;

    // 0x18090925b: mov r10, r13
    r10 = v5670;

    // 0x18090925e: sub r13, r14
    r13 = t186;

    // 0x180909261: sub r13, rax
    r13 = t187;

    // 0x180909264: imul r13, qword ptr [rbp - 0x10]
    r13 = v5687;

    // 0x180909269: add r13, rax
    r13 = t188;

    // 0x18090926c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4423;

    // 0x180909270: add rcx, qword ptr [rbp - 0x20]
    rcx = t189;

    // 0x180909281: sub rcx, rax
    rcx = t190;

    // 0x18090928e: add rbx, rcx
    rbx = t191;

    // 0x180909291: imul rbx, rdx
    rbx = t192;

    // 0x180909295: mov r12, rdx
    r12 = v5653;

    // 0x180909298: add rbx, rax
    rbx = t193;

    // 0x18090929f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4873;

    // 0x1809092a6: sub rax, qword ptr [rbp - 0xa0]
    rax = t194;

    // 0x1809092ad: sub rax, qword ptr [rbp - 0x88]
    rax = t195;

    // 0x1809092be: add rsi, rax
    rsi = t196;

    // 0x1809092c1: mov r11d, dword ptr [rbp - 0x60]
    r11 = t197;

    // 0x1809092cf: imul rdx, r11
    rdx = t198;

    // 0x1809092d3: sub r11, qword ptr [rbp - 0x90]
    r11 = t199;

    // 0x1809092da: imul r11, r8
    r11 = v5806;

    // 0x1809092de: mov rax, qword ptr [rbp - 0x58]
    rax = v3313;

    // 0x1809092e2: sub rax, qword ptr [rbp - 0x98]
    rax = v5818;

    // 0x1809092e9: imul rax, r8
    rax = v5820;

    // 0x1809092fb: mov rax, r8
    rax = v5657;

    // 0x1809092fe: imul r9, r8
    r9 = v5843;

    // 0x18090930c: imul rax, rcx
    rax = v5851;

    // 0x18090931d: imul rcx, r12
    rcx = t200;

    // 0x180909325: sub rax, rcx
    rax = t201;

    // 0x180909332: add r15, rax
    r15 = t202;

    // 0x180909335: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4692;

    // 0x180909339: imul r15, rcx
    r15 = v5892;

    // 0x18090933d: sub rax, r15
    rax = t203;

    // 0x18090934a: add rdi, rax
    rdi = t204;

    // 0x18090934d: add r14, r13
    r14 = t205;

    // 0x180909354: neg r13
    r13 = t206;

    // 0x180909357: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4844;

    // 0x18090936c: sub r14, rbx
    r14 = t207;

    // 0x180909383: or r8, rcx
    r8 = v5900;

    // 0x180909390: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2807;

    // 0x1809093a4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2886;

    // 0x1809093bd: or rsi, r12
    rsi = v5748;

    // 0x1809093c0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5432;

    // 0x1809093c4: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5580;

    // 0x1809093c8: sub rdi, rbx
    rdi = t208;

    // 0x1809093cb: imul rdi, rsi
    rdi = t209;

    // 0x1809093cf: sub r10, rbx
    r10 = t210;

    // 0x1809093d2: add rbx, rdi
    rbx = t211;

    // 0x1809093d5: sub r10, rdi
    r10 = t212;

    // 0x1809093d8: imul r10, r8
    r10 = v6105;

    // 0x1809093dc: add r10, rbx
    r10 = t213;

    // 0x1809093df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4978;

    // 0x1809093e3: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1809093f3: mov r10, qword ptr [rbp - 0x60]
    r10 = v2986;

    // 0x1809093f7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2960;

    // 0x1809093fe: sub r10, rdi
    r10 = t214;

    // 0x180909401: sub r10, rax
    r10 = t215;

    // 0x18090940e: add rbx, r10
    rbx = t216;

    // 0x180909411: imul rbx, rsi
    rbx = t217;

    // 0x180909418: sub rcx, rbx
    rcx = t218;

    // 0x180909425: add rsi, rcx
    rsi = t219;

    // 0x18090942b: mov r10, rdi
    r10 = v6153;

    // 0x18090942e: add rax, rbx
    rax = t220;

    // 0x18090943b: add rcx, rax
    rcx = t221;

    // 0x18090943e: imul rsi, r8
    rsi = v6203;

    // 0x180909442: add rcx, rsi
    rcx = t222;

    // 0x18090944d: mov rax, qword ptr [rbp - 0x80]
    rax = v4132;

    // 0x180909451: or rax, qword ptr [rbp - 0xd0]
    rax = t223;

    // 0x180909458: or rax, qword ptr [rbp - 0xc8]
    rax = t224;

    // 0x18090945f: or rax, r8
    rax = t225;

    // 0x180909462: mov rcx, rax
    rcx = v6278;

    // 0x18090946f: imul rax, rcx
    rax = t226;

    // 0x18090947d: add rcx, rax
    rcx = t227;

    // 0x180909480: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t228;

    // 0x180909490: mov rax, qword ptr [rbp - 0x90]
    rax = v3012;

    // 0x180909497: sub rdx, rax
    rdx = t229;

    // 0x18090949a: sub rdx, r11
    rdx = t230;

    // 0x18090949d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4392;

    // 0x1809094a1: imul rdx, rdi
    rdx = t231;

    // 0x1809094a5: add rdx, r11
    rdx = t232;

    // 0x1809094a8: add rax, rdx
    rax = t233;

    // 0x1809094ab: neg rdx
    rdx = t234;

    // 0x1809094ae: imul rdx, r8
    rdx = v6358;

    // 0x1809094b2: add rdx, rax
    rdx = t235;

    // 0x1809094bd: add r13, qword ptr [rbp - 0x68]
    r13 = v5924;

    // 0x1809094db: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3049;

    // 0x1809094e2: mov r11, qword ptr [rbp - 0x58]
    r11 = v5828;

    // 0x1809094e6: lea rcx, [r11 + rsi]
    rcx = v6416;

    // 0x1809094fa: imul rdx, rdi
    rdx = t236;

    // 0x1809094fe: mov rax, qword ptr [rbp - 0x28]
    rax = v5611;

    // 0x180909502: sub rax, rsi
    rax = v6442;

    // 0x180909508: add rcx, rdx
    rcx = t237;

    // 0x18090950b: sub rax, rdx
    rax = t238;

    // 0x18090950e: imul rax, r8
    rax = v6468;

    // 0x180909512: add rax, rcx
    rax = t239;

    // 0x180909527: add rax, qword ptr [rbp - 0x30]
    rax = t240;

    // 0x18090952b: add rax, r14
    rax = v6501;

    // 0x180909536: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4921;

    // 0x18090953d: add rdx, r10
    rdx = t241;

    // 0x18090954a: add rax, rdx
    rax = t242;

    // 0x18090954d: add rax, qword ptr [rbp - 0x38]
    rax = v6540;

    // 0x18090955c: add r9, qword ptr [rbp - 0x20]
    r9 = t243;

    // 0x180909560: add r9, r15
    r9 = t244;

    // 0x180909563: add r9, qword ptr [rbp - 8]
    r9 = v6583;

    // 0x180909571: add rax, r9
    rax = t245;

    // 0x180909574: add rax, qword ptr [rbp - 0x18]
    rax = t246;

    // 0x18090957f: pop rbp
    rbp = v2057;

    // 0x1803ac843: mov rsp, r12
    rsp = v6127;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6117;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6243;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6303;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6370;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6389;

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
    rax = v6480;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v6657;

    // 0x180198970: mov r8, rcx
    r8 = v6657;

    // 0x180198973: imul r8, rax
    r8 = t247;

    // 0x180198977: mov r14, r8
    r14 = v6795;

    // 0x18019897a: shr r14, 0x20
    r14 = t248;

    // 0x18019897e: mov rcx, r8
    rcx = v6795;

    // 0x180198981: shr rcx, 0x3c
    rcx = t249;

    // 0x180198985: shr r14, cl
    r14 = t250;

    // 0x180198988: mov rsi, rdx
    rsi = v6659;

    // 0x18019898b: xor r14, r8
    r14 = t251;

    // 0x18019898e: imul r14, rax
    r14 = t252;

    // 0x180198992: xor r14, rdi
    r14 = t253;

    // 0x18019899f: imul rax, r14
    rax = t254;

    // 0x1801989aa: neg rax
    rax = t255;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t256;

    // 0x1801989c6: neg rax
    rax = t257;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t258;

    // 0x1801989e2: neg rax
    rax = t259;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t260;

    // 0x180198a01: xor r8, rdi
    r8 = t261;

    // 0x180198a04: xor r8, rax
    r8 = t262;

    // 0x180198a11: imul rax, r14
    rax = t263;

    // 0x180198a1c: sub r9, rax
    r9 = t264;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee7f = t272;
    *(uint8_t*)0x7fff001fee7e = t273;
    *(uint8_t*)0x7fff001fee7d = t274;
    *(uint8_t*)0x7fff001fee7c = t275;
    *(uint8_t*)0x7fff001fee7b = t276;
    *(uint8_t*)0x7fff001fee7a = t277;
    *(uint8_t*)0x7fff001fee79 = t278;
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
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001feebf = t286;
    *(uint8_t*)0x7fff001feebe = t287;
    *(uint8_t*)0x7fff001feebd = t288;
    *(uint8_t*)0x7fff001feebc = t289;
    *(uint8_t*)0x7fff001feebb = t290;
    *(uint8_t*)0x7fff001feeba = t291;
    *(uint8_t*)0x7fff001feeb9 = t292;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t293;
    *(uint8_t*)0x7fff001feec6 = t294;
    *(uint8_t*)0x7fff001feec5 = t295;
    *(uint8_t*)0x7fff001feec4 = t296;
    *(uint8_t*)0x7fff001feec3 = t297;
    *(uint8_t*)0x7fff001feec2 = t298;
    *(uint8_t*)0x7fff001feec1 = t299;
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
    *(uint8_t*)0x7fff001feee7 = t300;
    *(uint8_t*)0x7fff001feee6 = t301;
    *(uint8_t*)0x7fff001feee5 = t302;
    *(uint8_t*)0x7fff001feee4 = t303;
    *(uint8_t*)0x7fff001feee3 = t304;
    *(uint8_t*)0x7fff001feee2 = t305;
    *(uint8_t*)0x7fff001feee1 = t306;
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
    *(uint8_t*)0x7fff001feeff = t307;
    *(uint8_t*)0x7fff001feefe = t308;
    *(uint8_t*)0x7fff001feefd = t309;
    *(uint8_t*)0x7fff001feefc = t310;
    *(uint8_t*)0x7fff001feefb = t311;
    *(uint8_t*)0x7fff001feefa = t312;
    *(uint8_t*)0x7fff001feef9 = t313;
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
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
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
    *(uint8_t*)0x7fff001fef37 = t321;
    *(uint8_t*)0x7fff001fef36 = t322;
    *(uint8_t*)0x7fff001fef35 = t323;
    *(uint8_t*)0x7fff001fef34 = t324;
    *(uint8_t*)0x7fff001fef33 = t325;
    *(uint8_t*)0x7fff001fef32 = t326;
    *(uint8_t*)0x7fff001fef31 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef7f = t335;
    *(uint8_t*)0x7fff001fef7e = t336;
    *(uint8_t*)0x7fff001fef7d = t337;
    *(uint8_t*)0x7fff001fef7c = t338;
    *(uint8_t*)0x7fff001fef7b = t339;
    *(uint8_t*)0x7fff001fef7a = t340;
    *(uint8_t*)0x7fff001fef79 = t341;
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
    *(uint8_t*)0x7fff001fefbf = t342;
    *(uint8_t*)0x7fff001fefbe = t343;
    *(uint8_t*)0x7fff001fefbd = t344;
    *(uint8_t*)0x7fff001fefbc = t345;
    *(uint8_t*)0x7fff001fefbb = t346;
    *(uint8_t*)0x7fff001fefba = t347;
    *(uint8_t*)0x7fff001fefb9 = t348;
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

    // 0x1803bc63c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a5f1e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a5f2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180908961: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180908970: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x18090899b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x37780da2eded74e4;

    // 0x1809089b6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x696b4dab7b1054f4;

    // 0x1809089bc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x1809089cd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x696b4dab7b1054f3;

    // 0x1809089d7: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2886;

    // 0x180908a10: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v2960;

    // 0x180908a1c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t349;
    *(uint8_t*)0x7fff001fee2e = t350;
    *(uint8_t*)0x7fff001fee2d = t351;
    *(uint8_t*)0x7fff001fee2c = t352;
    *(uint8_t*)0x7fff001fee2b = t353;
    *(uint8_t*)0x7fff001fee2a = t354;
    *(uint8_t*)0x7fff001fee29 = t355;
    *(uint64_t*)0x7fff001fee28 = v2973;

    // 0x180908a28: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v2986;

    // 0x180908a34: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t363;
    *(uint8_t*)0x7fff001fed4e = t364;
    *(uint8_t*)0x7fff001fed4d = t365;
    *(uint8_t*)0x7fff001fed4c = t366;
    *(uint8_t*)0x7fff001fed4b = t367;
    *(uint8_t*)0x7fff001fed4a = t368;
    *(uint8_t*)0x7fff001fed49 = t369;
    *(uint64_t*)0x7fff001fed48 = v2999;

    // 0x180908a43: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v3012;

    // 0x180908a52: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180908a59: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t377;
    *(uint8_t*)0x7fff001fedce = t378;
    *(uint8_t*)0x7fff001fedcd = t379;
    *(uint8_t*)0x7fff001fedcc = t380;
    *(uint8_t*)0x7fff001fedcb = t381;
    *(uint8_t*)0x7fff001fedca = t382;
    *(uint8_t*)0x7fff001fedc9 = t383;
    *(uint64_t*)0x7fff001fedc8 = v3025;

    // 0x180908a65: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3049;

    // 0x180908a76: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed47 = t363;
    *(uint8_t*)0x7fff001fed46 = t364;
    *(uint8_t*)0x7fff001fed45 = t365;
    *(uint8_t*)0x7fff001fed44 = t366;
    *(uint8_t*)0x7fff001fed43 = t367;
    *(uint8_t*)0x7fff001fed42 = t368;
    *(uint8_t*)0x7fff001fed41 = t369;
    *(uint64_t*)0x7fff001fed40 = v2999;

    // 0x180908aae: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fed47 = t377;
    *(uint8_t*)0x7fff001fed46 = t378;
    *(uint8_t*)0x7fff001fed45 = t379;
    *(uint8_t*)0x7fff001fed44 = t380;
    *(uint8_t*)0x7fff001fed43 = t381;
    *(uint8_t*)0x7fff001fed42 = t382;
    *(uint8_t*)0x7fff001fed41 = t383;
    *(uint64_t*)0x7fff001fed40 = v3025;

    // 0x180908ae6: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fed47 = t384;
    *(uint8_t*)0x7fff001fed46 = t385;
    *(uint8_t*)0x7fff001fed45 = t386;
    *(uint8_t*)0x7fff001fed44 = t387;
    *(uint8_t*)0x7fff001fed43 = t388;
    *(uint8_t*)0x7fff001fed42 = t389;
    *(uint8_t*)0x7fff001fed41 = t390;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x180908b1e: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001fed47 = t370;
    *(uint8_t*)0x7fff001fed46 = t371;
    *(uint8_t*)0x7fff001fed45 = t372;
    *(uint8_t*)0x7fff001fed44 = t373;
    *(uint8_t*)0x7fff001fed43 = t374;
    *(uint8_t*)0x7fff001fed42 = t375;
    *(uint8_t*)0x7fff001fed41 = t376;
    *(uint64_t*)0x7fff001fed40 = v3012;

    // 0x180908b50: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2837;

    // 0x180908b74: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7fff001fed47 = 0x19;
    *(uint8_t*)0x7fff001fed46 = 0x19;
    *(uint8_t*)0x7fff001fed45 = 0x9e;
    *(uint8_t*)0x7fff001fed44 = 0xba;
    *(uint8_t*)0x7fff001fed43 = 0x75;
    *(uint8_t*)0x7fff001fed42 = 0x25;
    *(uint8_t*)0x7fff001fed41 = 0x99;
    *(uint64_t*)0x7fff001fed40 = v3332;

    // 0x180908b78: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3313;

    // 0x180908bb6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xf2;
    *(uint8_t*)0x7fff001fede6 = 0xeb;
    *(uint8_t*)0x7fff001fede5 = 0x2d;
    *(uint8_t*)0x7fff001fede4 = 0x79;
    *(uint8_t*)0x7fff001fede3 = 0x4c;
    *(uint8_t*)0x7fff001fede2 = 0xa2;
    *(uint8_t*)0x7fff001fede1 = 0xd8;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x180908be0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3455;

    // 0x180908bfd: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x180908c01: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3493;

    // 0x180908c16: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180908d14: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3836;

    // 0x180908d5a: cmp rbx, rax
    *(bytes<0>*)<sym> = t391;

    // 0x180908d65: and eax, edi
    *(bytes<0>*)<sym> = t392;

    // 0x180908ded: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4092;

    // 0x180908e0a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4132;

    // 0x180908e4f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4219;

    // 0x180908e9c: cmp r8, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x180908ea3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4330;

    // 0x180908ed5: movzx ecx, bl
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x180908ed8: and r8d, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x180908ede: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t397;
    *(uint8_t*)0x7fff001fedbe = t398;
    *(uint8_t*)0x7fff001fedbd = t399;
    *(uint8_t*)0x7fff001fedbc = t400;
    *(uint8_t*)0x7fff001fedbb = t401;
    *(uint8_t*)0x7fff001fedba = t402;
    *(uint8_t*)0x7fff001fedb9 = t403;
    *(uint64_t*)0x7fff001fedb8 = v4392;

    // 0x180908eec: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v4423;

    // 0x180908ef4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v4082;

    // 0x180908fd5: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4692;

    // 0x180909023: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7b17b888e1c74d76;

    // 0x180909056: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4844;

    // 0x180909067: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x14;
    *(uint8_t*)0x7fff001fed86 = 0x26;
    *(uint8_t*)0x7fff001fed85 = 0xd7;
    *(uint8_t*)0x7fff001fed84 = 0xf5;
    *(uint8_t*)0x7fff001fed83 = 0xa9;
    *(uint8_t*)0x7fff001fed82 = 0x29;
    *(uint8_t*)0x7fff001fed81 = 0xe2;
    *(uint64_t*)0x7fff001fed80 = v4873;

    // 0x18090908b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t418;
    *(uint8_t*)0x7fff001fed76 = t419;
    *(uint8_t*)0x7fff001fed75 = t420;
    *(uint8_t*)0x7fff001fed74 = t421;
    *(uint8_t*)0x7fff001fed73 = t422;
    *(uint8_t*)0x7fff001fed72 = t423;
    *(uint8_t*)0x7fff001fed71 = t424;
    *(uint64_t*)0x7fff001fed70 = v4921;

    // 0x1809090af: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v4978;

    // 0x1809090b3: mov eax, r13d
    *(bytes<0>*)<sym> = t432;

    // 0x1809090b6: and eax, 0x8a90
    *(bytes<0>*)<sym> = t433;

    // 0x1809090bb: add eax, eax
    *(bytes<0>*)<sym> = t434;

    // 0x1809090c2: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t435;

    // 0x1809090cc: and edx, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x1809090cf: neg eax
    *(bytes<0>*)<sym> = t437;

    // 0x1809090d1: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t438;

    // 0x1809090d5: add r8d, 0x108a90
    *(bytes<0>*)<sym> = t439;

    // 0x1809090dc: and r8d, r15d
    *(bytes<0>*)<sym> = t440;

    // 0x1809090f0: and r10d, 0xfa8a5
    *(bytes<0>*)<sym> = t441;

    // 0x1809090f9: cmp edx, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x180909102: cmp r8d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x180909109: add eax, edi
    *(bytes<0>*)<sym> = t444;

    // 0x18090910b: mov ebx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x18090910d: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t446;
    *(uint32_t*)0x7fff001fedc4 = t445;

    // 0x180909116: lea ecx, [rax + r11]
    *(bytes<0>*)<sym> = t447;

    // 0x18090911c: sub ecx, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x18090911f: sub ecx, r13d
    *(bytes<0>*)<sym> = t449;

    // 0x18090912b: and edx, r15d
    *(bytes<0>*)<sym> = t450;

    // 0x18090912e: and edi, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x18090913c: and r9d, 0x1e565
    *(bytes<0>*)<sym> = t452;

    // 0x180909146: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t453;

    // 0x18090914f: mov eax, r12d
    *(bytes<0>*)<sym> = t454;

    // 0x180909152: and eax, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x180909156: cmp edx, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x18090915c: or eax, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x18090915e: add r10d, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x180909161: neg r10d
    *(bytes<0>*)<sym> = t459;

    // 0x180909166: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t460;

    // 0x180909170: mov r14d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x180909173: and r14d, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x180909179: cmp edi, edx
    *(bytes<0>*)<sym> = t463;

    // 0x18090917f: add eax, esi
    *(bytes<0>*)<sym> = t464;

    // 0x18090918e: or r14d, r11d
    *(bytes<0>*)<sym> = t465;

    // 0x180909196: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t466;

    // 0x18090919b: and edx, r15d
    *(bytes<0>*)<sym> = t467;

    // 0x18090919e: sub edi, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x1809091a1: sub edi, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x1809091a4: and r15d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x1809091c4: xor edi, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x1809091c7: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t472;

    // 0x1809091d1: cmp edx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x1809091db: cmp r15d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x1809091ed: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x18033110f = 0xff;
    *(uint8_t*)0x18033110e = 0xff;
    *(uint8_t*)0x18033110d = 0xff;
    *(uint8_t*)0x18033110c = 0xff;
    *(uint8_t*)0x18033110b = 0xff;
    *(uint8_t*)0x18033110a = 0xff;
    *(uint8_t*)0x180331109 = 0xff;
    *(uint64_t*)0x180331108 = v5507;

    // 0x1809091f7: add r14d, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x180909204: movzx eax, dl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x180909213: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t478;
    *(uint8_t*)0x7fff001fedf6 = t479;
    *(uint8_t*)0x7fff001fedf5 = t480;
    *(uint8_t*)0x7fff001fedf4 = t481;
    *(uint8_t*)0x7fff001fedf3 = t482;
    *(uint8_t*)0x7fff001fedf2 = t483;
    *(uint8_t*)0x7fff001fedf1 = t484;
    *(uint64_t*)0x7fff001fedf0 = v5580;

    // 0x180909237: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x6d;
    *(uint8_t*)0x7fff001fee0e = 0xc5;
    *(uint8_t*)0x7fff001fee0d = 0x67;
    *(uint8_t*)0x7fff001fee0c = 0x70;
    *(uint8_t*)0x7fff001fee0b = 0x83;
    *(uint8_t*)0x7fff001fee0a = 0x4a;
    *(uint8_t*)0x7fff001fee09 = 0x1;
    *(uint64_t*)0x7fff001fee08 = v5611;

    // 0x18090923b: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t485;
    *(uint8_t*)0x7fff001fedee = t486;
    *(uint8_t*)0x7fff001feded = t487;
    *(uint8_t*)0x7fff001fedec = t488;
    *(uint8_t*)0x7fff001fedeb = t489;
    *(uint8_t*)0x7fff001fedea = t490;
    *(uint8_t*)0x7fff001fede9 = t491;
    *(uint64_t*)0x7fff001fede8 = v5432;

    // 0x18090929b: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t492;
    *(uint8_t*)0x7fff001fee06 = t493;
    *(uint8_t*)0x7fff001fee05 = t494;
    *(uint8_t*)0x7fff001fee04 = t495;
    *(uint8_t*)0x7fff001fee03 = t496;
    *(uint8_t*)0x7fff001fee02 = t497;
    *(uint8_t*)0x7fff001fee01 = t498;
    *(uint64_t*)0x7fff001fee00 = v5750;

    // 0x1809092c1: mov r11d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t499;

    // 0x1809092ed: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x39;
    *(uint8_t*)0x7fff001fedde = 0x14;
    *(uint8_t*)0x7fff001feddd = 0xea;
    *(uint8_t*)0x7fff001feddc = 0xd8;
    *(uint8_t*)0x7fff001feddb = 0x9a;
    *(uint8_t*)0x7fff001fedda = 0x9d;
    *(uint8_t*)0x7fff001fedd9 = 0x7a;
    *(uint64_t*)0x7fff001fedd8 = v5828;

    // 0x180909321: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t500;
    *(uint8_t*)0x7fff001fee16 = t501;
    *(uint8_t*)0x7fff001fee15 = t502;
    *(uint8_t*)0x7fff001fee14 = t503;
    *(uint8_t*)0x7fff001fee13 = t504;
    *(uint8_t*)0x7fff001fee12 = t505;
    *(uint8_t*)0x7fff001fee11 = t506;
    *(uint64_t*)0x7fff001fee10 = v5867;

    // 0x180909350: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v5924;

    // 0x180909377: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5971;

    // 0x18090937f: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5986;

    // 0x1809093ab: or qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4132;

    // 0x1809093ea: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v6125;

    // 0x1809093ee: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t521;
    *(uint8_t*)0x7fff001feebe = t522;
    *(uint8_t*)0x7fff001feebd = t523;
    *(uint8_t*)0x7fff001feebc = t524;
    *(uint8_t*)0x7fff001feebb = t525;
    *(uint8_t*)0x7fff001feeba = t526;
    *(uint8_t*)0x7fff001feeb9 = t527;
    *(uint64_t*)0x7fff001feeb8 = v6117;

    // 0x180909445: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t528;
    *(uint8_t*)0x7fff001feec6 = t529;
    *(uint8_t*)0x7fff001feec5 = t530;
    *(uint8_t*)0x7fff001feec4 = t531;
    *(uint8_t*)0x7fff001feec3 = t532;
    *(uint8_t*)0x7fff001feec2 = t533;
    *(uint8_t*)0x7fff001feec1 = t534;
    *(uint64_t*)0x7fff001feec0 = v6243;

    // 0x180909488: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t535;
    *(uint8_t*)0x7fff001feefe = t536;
    *(uint8_t*)0x7fff001feefd = t537;
    *(uint8_t*)0x7fff001feefc = t538;
    *(uint8_t*)0x7fff001feefb = t539;
    *(uint8_t*)0x7fff001feefa = t540;
    *(uint8_t*)0x7fff001feef9 = t541;
    *(uint64_t*)0x7fff001feef8 = v6303;

    // 0x1809094b5: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v6370;

    // 0x1809094c1: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t549;
    *(uint8_t*)0x7fff001fef66 = t550;
    *(uint8_t*)0x7fff001fef65 = t551;
    *(uint8_t*)0x7fff001fef64 = t552;
    *(uint8_t*)0x7fff001fef63 = t553;
    *(uint8_t*)0x7fff001fef62 = t554;
    *(uint8_t*)0x7fff001fef61 = t555;
    *(uint64_t*)0x7fff001fef60 = v6389;

    // 0x180909515: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
    *(uint64_t*)0x7fff001fefb0 = v6480;

    // 0x18090952e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t563;
    *(uint8_t*)0x7fff001fefde = t564;
    *(uint8_t*)0x7fff001fefdd = t565;
    *(uint8_t*)0x7fff001fefdc = t566;
    *(uint8_t*)0x7fff001fefdb = t567;
    *(uint8_t*)0x7fff001fefda = t568;
    *(uint8_t*)0x7fff001fefd9 = t569;
    *(uint64_t*)0x7fff001fefd8 = v6509;

    // 0x180909551: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t570;
    *(uint8_t*)0x7fff001fefe6 = t571;
    *(uint8_t*)0x7fff001fefe5 = t572;
    *(uint8_t*)0x7fff001fefe4 = t573;
    *(uint8_t*)0x7fff001fefe3 = t574;
    *(uint8_t*)0x7fff001fefe2 = t575;
    *(uint8_t*)0x7fff001fefe1 = t576;
    *(uint64_t*)0x7fff001fefe0 = v6548;

    // 0x1803ac846: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ac84b;

    // 0x1803ac853: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ac858;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v6665;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v6669;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v6685;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v6643;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t605;
    *(uint8_t*)0x7fff001fefd6 = t606;
    *(uint8_t*)0x7fff001fefd5 = t607;
    *(uint8_t*)0x7fff001fefd4 = t608;
    *(uint8_t*)0x7fff001fefd3 = t609;
    *(uint8_t*)0x7fff001fefd2 = t610;
    *(uint8_t*)0x7fff001fefd1 = t611;
    *(uint64_t*)0x7fff001fefd0 = v6677;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xdcddbd61c86a294a: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t612;
    *(uint8_t*)0x76c7329104f0e4dc = t612;

    // 0xdcddbd61c86a294c: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t613;
    *(uint8_t*)0x76c7329104f0e4dc = t613;

    // 0xdcddbd61c86a294e: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t614;
    *(uint8_t*)0x76c7329104f0e4dc = t614;

    // 0xdcddbd61c86a2950: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t615;
    *(uint8_t*)0x76c7329104f0e4dc = t615;

    // 0xdcddbd61c86a2952: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t616;
    *(uint8_t*)0x76c7329104f0e4dc = t616;

    // 0xdcddbd61c86a2954: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t617;
    *(uint8_t*)0x76c7329104f0e4dc = t617;

    // 0xdcddbd61c86a2956: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t618;
    *(uint8_t*)0x76c7329104f0e4dc = t618;

    // 0xdcddbd61c86a2958: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t619;
    *(uint8_t*)0x76c7329104f0e4dc = t619;

    // 0xdcddbd61c86a295a: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t620;
    *(uint8_t*)0x76c7329104f0e4dc = t620;

    // 0xdcddbd61c86a295c: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t621;
    *(uint8_t*)0x76c7329104f0e4dc = t621;

    // 0xdcddbd61c86a295e: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t622;
    *(uint8_t*)0x76c7329104f0e4dc = t622;

    // 0xdcddbd61c86a2960: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t623;
    *(uint8_t*)0x76c7329104f0e4dc = t623;

    // 0xdcddbd61c86a2962: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t624;
    *(uint8_t*)0x76c7329104f0e4dc = t624;

    // 0xdcddbd61c86a2964: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t625;
    *(uint8_t*)0x76c7329104f0e4dc = t625;

    // 0xdcddbd61c86a2966: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t626;
    *(uint8_t*)0x76c7329104f0e4dc = t626;

    // 0xdcddbd61c86a2968: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t627;
    *(uint8_t*)0x76c7329104f0e4dc = t627;

    // 0xdcddbd61c86a296a: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t628;
    *(uint8_t*)0x76c7329104f0e4dc = t628;

    // 0xdcddbd61c86a296c: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t629;
    *(uint8_t*)0x76c7329104f0e4dc = t629;

    // 0xdcddbd61c86a296e: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t630;
    *(uint8_t*)0x76c7329104f0e4dc = t630;

    // 0xdcddbd61c86a2970: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t631;
    *(uint8_t*)0x76c7329104f0e4dc = t631;

    // 0xdcddbd61c86a2972: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t632;
    *(uint8_t*)0x76c7329104f0e4dc = t632;

    // 0xdcddbd61c86a2974: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t633;
    *(uint8_t*)0x76c7329104f0e4dc = t633;

    // 0xdcddbd61c86a2976: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t634;
    *(uint8_t*)0x76c7329104f0e4dc = t634;

    // 0xdcddbd61c86a2978: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t635;
    *(uint8_t*)0x76c7329104f0e4dc = t635;

    // 0xdcddbd61c86a297a: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t636;
    *(uint8_t*)0x76c7329104f0e4dc = t636;

    // 0xdcddbd61c86a297c: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t637;
    *(uint8_t*)0x76c7329104f0e4dc = t637;

    // 0xdcddbd61c86a297e: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t638;
    *(uint8_t*)0x76c7329104f0e4dc = t638;

    // 0xdcddbd61c86a2980: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t639;
    *(uint8_t*)0x76c7329104f0e4dc = t639;

    // 0xdcddbd61c86a2982: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t640;
    *(uint8_t*)0x76c7329104f0e4dc = t640;

    // 0xdcddbd61c86a2984: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t641;
    *(uint8_t*)0x76c7329104f0e4dc = t641;

    // 0xdcddbd61c86a2986: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t642;
    *(uint8_t*)0x76c7329104f0e4dc = t642;

    // 0xdcddbd61c86a2988: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t643;
    *(uint8_t*)0x76c7329104f0e4dc = t643;

    // 0xdcddbd61c86a298a: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t644;
    *(uint8_t*)0x76c7329104f0e4dc = t644;

    // 0xdcddbd61c86a298c: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t645;
    *(uint8_t*)0x76c7329104f0e4dc = t645;

    // 0xdcddbd61c86a298e: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t646;
    *(uint8_t*)0x76c7329104f0e4dc = t646;

    // 0xdcddbd61c86a2990: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t647;
    *(uint8_t*)0x76c7329104f0e4dc = t647;

    // 0xdcddbd61c86a2992: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t648;
    *(uint8_t*)0x76c7329104f0e4dc = t648;

    // 0xdcddbd61c86a2994: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t649;
    *(uint8_t*)0x76c7329104f0e4dc = t649;

    // 0xdcddbd61c86a2996: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t650;
    *(uint8_t*)0x76c7329104f0e4dc = t650;

    // 0xdcddbd61c86a2998: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t651;
    *(uint8_t*)0x76c7329104f0e4dc = t651;

    // 0xdcddbd61c86a299a: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t652;
    *(uint8_t*)0x76c7329104f0e4dc = t652;

    // 0xdcddbd61c86a299c: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t653;
    *(uint8_t*)0x76c7329104f0e4dc = t653;

    // 0xdcddbd61c86a299e: add byte ptr [rax], al
    *(uint8_t*)0x76c7329104f0e4dc = t654;
    *(uint8_t*)0x76c7329104f0e4dc = t654;
```
