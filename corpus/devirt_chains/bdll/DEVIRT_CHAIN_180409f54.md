# Devirtualized pseudocode — chain bdll_180409f54

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409f54` |
| seed | `0x9271e155178f9525` |
| insns_emulated | `3516` |
| expected_insns | `786` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948974` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 802 |
| raw mem_writes | 6401 |
| stmts after lifting | 2081 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 470 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948976
```

## CSE common sub-expressions

```
    t1 = (v3092 & v3079)
    t2 = (0x2 + v2818)
    t3 = (v3101 & v3079)
    t4 = (v2818 >> 0x2a)
    t5 = zext<?>(v3125)
    t6 = (v3126 << 0x2a)
    t7 = (v3134 | v3103)
    t8 = (v3254 - v3141)
    t9 = (v3807 ^ v3803)
   t10 = (v3809 * v3803)
   t11 = (v3820 >> 0x3c)
   t12 = (v3829 >> 0x20)
   t13 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
   t14 = (v3845 ^ v3847)
   t15 = (v3849 * v3847)
   t16 = (v3860 >> 0x3c)
   t17 = (v3869 >> 0x20)
   t18 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t19 = (v3838 ^ v3816)
   t20 = (v3885 * v3803)
   t21 = (v3878 ^ v3856)
   t22 = (v3896 * v3847)
   t23 = (v3903 ^ v3892)
   t24 = (v3914 ^ v3907)
   t25 = (v3923 ^ v3925)
   t26 = (v3927 * v3925)
   t27 = (v3938 >> 0x3c)
   t28 = (v3947 >> 0x20)
   t29 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t30 = (v3956 ^ v3934)
   t31 = (v3963 * v3925)
   t32 = (v3970 ^ v3892)
   t33 = (v3981 ^ v3974)
   t34 = (v4018 - v3141)
   t35 = (v4020 - v4003)
   t36 = (v3983 | v3916)
   t37 = concat(extract<63:8>(v4091), ((v4096 == 1) ? 0x1 : 0x0))
   t38 = (v4111 ^ v4113)
   t39 = (v4115 * v4113)
   t40 = (v4126 >> 0x3c)
   t41 = (v4135 >> 0x20)
   t42 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t43 = (v4144 ^ v4122)
   t44 = (v4151 * v4113)
   t45 = concat(0x0, (0x1 & ((v4096 == 1) ? 0x1 : 0x0)))
   t46 = (v4158 ^ v3892)
   t47 = (v4176 ^ v4169)
   t48 = concat(0x0, ((v4183 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4201)
   t50 = zext<?>(v4204)
   t51 = (v4225 ^ v4227)
   t52 = (v4229 * v4227)
   t53 = (v4240 >> 0x3c)
   t54 = (v4249 >> 0x20)
   t55 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t56 = (v4258 ^ v4236)
   t57 = (v4265 * v4227)
   t58 = (v4272 ^ v3892)
   t59 = (v4276 - v4283)
   t60 = (v4299 + v4291)
   t61 = (v4301 * v4212)
   t62 = concat(extract<63:8>(v3805), 0x1)
   t63 = (v4309 + v4283)
   t64 = (v4557 - v4367)
   t65 = (v4670 + v4668)
   t66 = (v4766 - v4367)
   t67 = (v4773 - v4580)
   t68 = (v4789 + v4781)
   t69 = (v4842 ^ v4838)
   t70 = (v4844 * v4838)
   t71 = (v4855 >> 0x3c)
   t72 = (v4864 >> 0x20)
   t73 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
   t74 = (v4873 ^ v4851)
   t75 = (v4895 * v4838)
   t76 = (v4908 ^ v4906)
   t77 = (v4910 * v4906)
   t78 = (v4921 >> 0x3c)
   t79 = (v4930 >> 0x20)
   t80 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t81 = (v4939 ^ v4917)
   t82 = (v4946 * v4906)
   t83 = (v4953 ^ v4902)
   t84 = (v4966 ^ v4964)
   t85 = (v4968 * v4964)
   t86 = (v4979 >> 0x3c)
   t87 = (v4988 >> 0x20)
   t88 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t89 = (v5004 ^ v4957)
   t90 = (v4997 ^ v4975)
   t91 = (v5013 * v4964)
   t92 = (v5020 ^ v4902)
   t93 = (v5031 ^ v5024)
   t94 = (v5033 | v5006)
   t95 = (v5049 ^ v5047)
   t96 = (v5051 * v5047)
   t97 = (v5062 >> 0x3c)
   t98 = (v5071 >> 0x20)
   t99 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
  t100 = (v5080 ^ v5058)
  t101 = (v5087 * v5047)
  t102 = (v5094 ^ v4902)
  t103 = (v5105 ^ v5098)
  t104 = (v5125 + v4367)
  t105 = (v5135 - v5127)
  t106 = (v5107 | v5040)
  t107 = concat(0x0, ((v5174 == 1) ? 0x1 : 0x0))
  t108 = (v5189 ^ v5187)
  t109 = (v5191 * v5187)
  t110 = (v5202 >> 0x3c)
  t111 = (v5211 >> 0x20)
  t112 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
  t113 = (v5220 ^ v5198)
  t114 = (v5227 * v5187)
  t115 = (v5234 ^ v4902)
  t116 = (v5256 - v4367)
  t117 = (v5258 - v4580)
  t118 = (v5290 + v5282)
  t119 = (v5127 + v2805)
  t120 = (v5359 - v5361)
  t121 = (v5363 - v5352)
  t122 = (v5379 + v5371)
  t123 = (v5435 | v5422)
  t124 = (v5442 | v5467)
  t125 = (v5381 * v5469)
  t126 = (v5459 + v5476)
  t127 = (v5501 & 0xffffffffffffff00)
  t128 = (v5518 - v5510)
  t129 = (v5499 - v5510)
  t130 = (v5510 + v5530)
  t131 = (v5534 - v5530)
  t132 = (v5520 - v5530)
  t133 = (v5566 | v5429)
  t134 = (v5586 * v5568)
  t135 = (v5542 + v5588)
  t136 = (v5558 - v5588)
  t137 = (v5550 - v5588)
  t138 = (v5592 + v5625)
  t139 = (v5608 - v5625)
  t140 = (v5683 & v5685)
  t141 = (v5687 + v5687)
  t142 = (v5681 + v5685)
  t143 = (v5702 - v5694)
  t144 = (v5714 >> 0x29)
  t145 = (v5723 >> 0x29)
  t146 = zext<?>(v5732)
  t147 = (v5740 & v5742)
  t148 = (v5704 & v5742)
  t149 = (v5758 >> 0x2a)
  t150 = (v5767 >> 0x2a)
  t151 = zext<?>(v5784)
  t152 = (v5706 & v5742)
  t153 = zext<?>(v5808)
  t154 = (v5809 << 0x2a)
  t155 = (v5828 | v5793)
  t156 = (v5842 - v5844)
  t157 = (v5854 + v5844)
  t158 = (v5866 - v5858)
  t159 = (v5878 * v5868)
  t160 = (v5884 ^ v5685)
  t161 = (v5893 - v5858)
  t162 = (v5895 - v5880)
  t163 = (v5868 - v5880)
  t164 = (v5880 + v5858)
  t165 = (v5911 - v5927)
  t166 = (v5919 + v5927)
  t167 = (v5844 - v5961)
  t168 = (v5982 | v4091)
  t169 = (0x2df56 + (v5991 + v5993))
  t170 = concat(extract<63:8>(v5953), ((v5989 == 0) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v5953), (((v5989 == 0) ? 0x1 : 0x0) & 0xd8))
  t172 = zext<?>(v6086)
  t173 = (v6091 | v6076)
  t174 = (v6098 * v5963)
  t175 = (v6105 + v5961)
  t176 = zext<?>(v6128)
  t177 = (v6131 - v6129)
  t178 = (v6133 * v5469)
  t179 = (v6141 + v6129)
  t180 = (v6189 - v5835)
  t181 = (v6182 * v6191)
  t182 = (v5886 - v5835)
  t183 = (v6199 + v5835)
  t184 = (v6203 - v6199)
  t185 = (v6191 - v6199)
  t186 = (v6211 + v6231)
  t187 = (v6221 - v6231)
  t188 = (v6274 | v4205)
  t189 = (v6281 | v6306)
  t190 = (v6495 + v5238)
  t191 = (v6554 * v5876)
  t192 = (v6536 - v6562)
  t193 = (v6522 + v6566)
  t194 = (v6566 - v6582)
  t195 = (v6594 + v6586)
  t196 = (v6608 + v6616)
  t197 = (v6562 + v6544)
  t198 = (v6630 + v6582)
  t199 = (v6662 + v6654)
  t200 = (v6664 + v5995)
  t201 = (v6908 * v6906)
  t202 = (v6914 >> 0x20)
  t203 = (v6923 >> 0x3c)
  t204 = (v6916 >> (zext<64>(extract<7:0>(v6925)) & 0x3f))
  t205 = (v6932 ^ v6910)
  t206 = (v6943 * v6906)
  t207 = (v6952 ^ v6890)
  t208 = (v6950 * v6956)
  t209 = (v6941 ^ v6890)
  t210 = (v6986 ^ v6982)
  t211 = (v6939 * v6956)
  t212 = (v6898 ^ v6890)
  t213 = (v7004 ^ v7000)
  t214 = (v6896 * v6956)
  t215 = (v7018 ^ v6894)
  t216 = (v6904 * v6956)
  t217 = -(v7029)
  t218 = (v7045 * v6956)
  t219 = -(v7047)
  t220 = (v7063 * v6956)
  t221 = -(v7065)
  t222 = (v6902 * v6956)
  t223 = -(v7081)
  t224 = (v6900 * v6956)
  t225 = (v7101 - v7097)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2247)
  t283 = extract<55:48>(v2247)
  t284 = extract<47:40>(v2247)
  t285 = extract<39:32>(v2247)
  t286 = extract<31:24>(v2247)
  t287 = extract<23:16>(v2247)
  t288 = extract<15:8>(v2247)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2820)
  t311 = extract<55:48>(v2820)
  t312 = extract<47:40>(v2820)
  t313 = extract<39:32>(v2820)
  t314 = extract<31:24>(v2820)
  t315 = extract<23:16>(v2820)
  t316 = extract<15:8>(v2820)
  t317 = extract<63:56>(v2909)
  t318 = extract<55:48>(v2909)
  t319 = extract<47:40>(v2909)
  t320 = extract<39:32>(v2909)
  t321 = extract<31:24>(v2909)
  t322 = extract<23:16>(v2909)
  t323 = extract<15:8>(v2909)
  t324 = extract<63:56>(v2944)
  t325 = extract<55:48>(v2944)
  t326 = extract<47:40>(v2944)
  t327 = extract<39:32>(v2944)
  t328 = extract<31:24>(v2944)
  t329 = extract<23:16>(v2944)
  t330 = extract<15:8>(v2944)
  t331 = extract<63:56>(v2969)
  t332 = extract<55:48>(v2969)
  t333 = extract<47:40>(v2969)
  t334 = extract<39:32>(v2969)
  t335 = extract<31:24>(v2969)
  t336 = extract<23:16>(v2969)
  t337 = extract<15:8>(v2969)
  t338 = extract<63:56>(v2982)
  t339 = extract<55:48>(v2982)
  t340 = extract<47:40>(v2982)
  t341 = extract<39:32>(v2982)
  t342 = extract<31:24>(v2982)
  t343 = extract<23:16>(v2982)
  t344 = extract<15:8>(v2982)
  t345 = extract<63:56>(v2997)
  t346 = extract<55:48>(v2997)
  t347 = extract<47:40>(v2997)
  t348 = extract<39:32>(v2997)
  t349 = extract<31:24>(v2997)
  t350 = extract<23:16>(v2997)
  t351 = extract<15:8>(v2997)
  t352 = extract<63:56>(v3010)
  t353 = extract<55:48>(v3010)
  t354 = extract<47:40>(v3010)
  t355 = extract<39:32>(v3010)
  t356 = extract<31:24>(v3010)
  t357 = extract<23:16>(v3010)
  t358 = extract<15:8>(v3010)
  t359 = extract<63:56>(v3023)
  t360 = extract<55:48>(v3023)
  t361 = extract<47:40>(v3023)
  t362 = extract<39:32>(v3023)
  t363 = extract<31:24>(v3023)
  t364 = extract<23:16>(v3023)
  t365 = extract<15:8>(v3023)
  t366 = extract<63:56>(v3049)
  t367 = extract<55:48>(v3049)
  t368 = extract<47:40>(v3049)
  t369 = extract<39:32>(v3049)
  t370 = extract<31:24>(v3049)
  t371 = extract<23:16>(v3049)
  t372 = extract<15:8>(v3049)
  t373 = extract<63:56>(v2818)
  t374 = extract<55:48>(v2818)
  t375 = extract<47:40>(v2818)
  t376 = extract<39:32>(v2818)
  t377 = extract<31:24>(v2818)
  t378 = extract<23:16>(v2818)
  t379 = extract<15:8>(v2818)
  t380 = (v3103 - v3094)
  t381 = (extract<31:0>(v3110) + zext<?>(v3119))
  t382 = extract<63:56>(v3141)
  t383 = extract<55:48>(v3141)
  t384 = extract<47:40>(v3141)
  t385 = extract<39:32>(v3141)
  t386 = extract<31:24>(v3141)
  t387 = extract<23:16>(v3141)
  t388 = extract<15:8>(v3141)
  t389 = extract<63:56>(v3256)
  t390 = extract<55:48>(v3256)
  t391 = extract<47:40>(v3256)
  t392 = extract<39:32>(v3256)
  t393 = extract<31:24>(v3256)
  t394 = extract<23:16>(v3256)
  t395 = extract<15:8>(v3256)
  t396 = extract<63:56>(v4003)
  t397 = extract<55:48>(v4003)
  t398 = extract<47:40>(v4003)
  t399 = extract<39:32>(v4003)
  t400 = extract<31:24>(v4003)
  t401 = extract<23:16>(v4003)
  t402 = extract<15:8>(v4003)
  t403 = extract<63:56>(v4036)
  t404 = extract<55:48>(v4036)
  t405 = extract<47:40>(v4036)
  t406 = extract<39:32>(v4036)
  t407 = extract<31:24>(v4036)
  t408 = extract<23:16>(v4036)
  t409 = extract<15:8>(v4036)
  t410 = extract<63:56>(v4091)
  t411 = extract<55:48>(v4091)
  t412 = extract<47:40>(v4091)
  t413 = extract<39:32>(v4091)
  t414 = extract<31:24>(v4091)
  t415 = extract<23:16>(v4091)
  t416 = extract<15:8>(v4091)
  t417 = extract<63:56>(v4178)
  t418 = extract<55:48>(v4178)
  t419 = extract<47:40>(v4178)
  t420 = extract<39:32>(v4178)
  t421 = extract<31:24>(v4178)
  t422 = extract<23:16>(v4178)
  t423 = extract<15:8>(v4178)
  t424 = (0x1 & ((v4096 == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v4200)
  t426 = (extract<31:0>(v4198) & v4201)
  t427 = extract<63:56>(v4205)
  t428 = extract<55:48>(v4205)
  t429 = extract<47:40>(v4205)
  t430 = extract<39:32>(v4205)
  t431 = extract<31:24>(v4204)
  t432 = extract<23:16>(v4204)
  t433 = extract<15:8>(v4204)
  t434 = extract<63:56>(v4882)
  t435 = extract<55:48>(v4882)
  t436 = extract<47:40>(v4882)
  t437 = extract<39:32>(v4882)
  t438 = extract<31:24>(v4882)
  t439 = extract<23:16>(v4882)
  t440 = extract<15:8>(v4882)
  t441 = extract<63:56>(v5238)
  t442 = extract<55:48>(v5238)
  t443 = extract<47:40>(v5238)
  t444 = extract<39:32>(v5238)
  t445 = extract<31:24>(v5238)
  t446 = extract<23:16>(v5238)
  t447 = extract<15:8>(v5238)
  t448 = extract<63:56>(v5331)
  t449 = extract<55:48>(v5331)
  t450 = extract<47:40>(v5331)
  t451 = extract<39:32>(v5331)
  t452 = extract<31:24>(v5331)
  t453 = extract<23:16>(v5331)
  t454 = extract<15:8>(v5331)
  t455 = extract<63:56>(v5480)
  t456 = extract<55:48>(v5480)
  t457 = extract<47:40>(v5480)
  t458 = extract<39:32>(v5480)
  t459 = extract<31:24>(v5480)
  t460 = extract<23:16>(v5480)
  t461 = extract<15:8>(v5480)
  t462 = extract<63:56>(v5568)
  t463 = extract<55:48>(v5568)
  t464 = extract<47:40>(v5568)
  t465 = extract<39:32>(v5568)
  t466 = extract<31:24>(v5568)
  t467 = extract<23:16>(v5568)
  t468 = extract<15:8>(v5568)
  t469 = extract<63:56>(v5662)
  t470 = extract<55:48>(v5662)
  t471 = extract<47:40>(v5662)
  t472 = extract<39:32>(v5662)
  t473 = extract<31:24>(v5662)
  t474 = extract<23:16>(v5662)
  t475 = extract<15:8>(v5662)
  t476 = (extract<31:0>(v5725) & extract<31:0>(v5716))
  t477 = (v5751 - v5744)
  t478 = ((extract<31:0>(v5769) + extract<31:0>(v5760)) + zext<?>(v5778))
  t479 = (v5751 - v5793)
  t480 = (v5784 - (v5732 + zext<?>(v5802)))
  t481 = extract<63:56>(v5995)
  t482 = extract<55:48>(v5995)
  t483 = extract<47:40>(v5995)
  t484 = extract<39:32>(v5995)
  t485 = extract<31:24>(v5995)
  t486 = extract<23:16>(v5995)
  t487 = extract<15:8>(v5995)
  t488 = extract<63:56>(v6021)
  t489 = extract<55:48>(v6021)
  t490 = extract<47:40>(v6021)
  t491 = extract<39:32>(v6021)
  t492 = extract<31:24>(v6021)
  t493 = extract<23:16>(v6021)
  t494 = extract<15:8>(v6021)
  t495 = extract<63:56>(v6034)
  t496 = extract<55:48>(v6034)
  t497 = extract<47:40>(v6034)
  t498 = extract<39:32>(v6034)
  t499 = extract<31:24>(v6034)
  t500 = extract<23:16>(v6034)
  t501 = extract<15:8>(v6034)
  t502 = extract<63:56>(v5953)
  t503 = extract<55:48>(v5953)
  t504 = extract<47:40>(v5953)
  t505 = extract<39:32>(v5953)
  t506 = extract<31:24>(v5953)
  t507 = extract<23:16>(v5953)
  t508 = extract<15:8>(v5953)
  t509 = (((v5989 == 0) ? 0x1 : 0x0) & 0xd8)
  t510 = zext<?>(v6085)
  t511 = extract<63:56>(v6109)
  t512 = extract<55:48>(v6109)
  t513 = extract<47:40>(v6109)
  t514 = extract<39:32>(v6109)
  t515 = extract<31:24>(v6109)
  t516 = extract<23:16>(v6109)
  t517 = extract<15:8>(v6109)
  t518 = extract<31:0>(v3010)
  t519 = extract<63:56>(v6145)
  t520 = extract<55:48>(v6145)
  t521 = extract<47:40>(v6145)
  t522 = extract<39:32>(v6145)
  t523 = extract<31:24>(v6145)
  t524 = extract<23:16>(v6145)
  t525 = extract<15:8>(v6145)
  t526 = extract<63:56>(v6255)
  t527 = extract<55:48>(v6255)
  t528 = extract<47:40>(v6255)
  t529 = extract<39:32>(v6255)
  t530 = extract<31:24>(v6255)
  t531 = extract<23:16>(v6255)
  t532 = extract<15:8>(v6255)
  t533 = extract<63:56>(v6433)
  t534 = extract<55:48>(v6433)
  t535 = extract<47:40>(v6433)
  t536 = extract<39:32>(v6433)
  t537 = extract<31:24>(v6433)
  t538 = extract<23:16>(v6433)
  t539 = extract<15:8>(v6433)
  t540 = extract<63:56>(v6503)
  t541 = extract<55:48>(v6503)
  t542 = extract<47:40>(v6503)
  t543 = extract<39:32>(v6503)
  t544 = extract<31:24>(v6503)
  t545 = extract<23:16>(v6503)
  t546 = extract<15:8>(v6503)
  t547 = extract<63:56>(v6730)
  t548 = extract<55:48>(v6730)
  t549 = extract<47:40>(v6730)
  t550 = extract<39:32>(v6730)
  t551 = extract<31:24>(v6730)
  t552 = extract<23:16>(v6730)
  t553 = extract<15:8>(v6730)
  t554 = extract<63:56>(v6734)
  t555 = extract<55:48>(v6734)
  t556 = extract<47:40>(v6734)
  t557 = extract<39:32>(v6734)
  t558 = extract<31:24>(v6734)
  t559 = extract<23:16>(v6734)
  t560 = extract<15:8>(v6734)
  t561 = extract<63:56>(v6754)
  t562 = extract<55:48>(v6754)
  t563 = extract<47:40>(v6754)
  t564 = extract<39:32>(v6754)
  t565 = extract<31:24>(v6754)
  t566 = extract<23:16>(v6754)
  t567 = extract<15:8>(v6754)
  t568 = extract<63:56>(v6750)
  t569 = extract<55:48>(v6750)
  t570 = extract<47:40>(v6750)
  t571 = extract<39:32>(v6750)
  t572 = extract<31:24>(v6750)
  t573 = extract<23:16>(v6750)
  t574 = extract<15:8>(v6750)
  t575 = extract<63:56>(v6708)
  t576 = extract<55:48>(v6708)
  t577 = extract<47:40>(v6708)
  t578 = extract<39:32>(v6708)
  t579 = extract<31:24>(v6708)
  t580 = extract<23:16>(v6708)
  t581 = extract<15:8>(v6708)
  t582 = extract<63:56>(v6764)
  t583 = extract<55:48>(v6764)
  t584 = extract<47:40>(v6764)
  t585 = extract<39:32>(v6764)
  t586 = extract<31:24>(v6764)
  t587 = extract<23:16>(v6764)
  t588 = extract<15:8>(v6764)
  t589 = extract<63:56>(v6742)
  t590 = extract<55:48>(v6742)
  t591 = extract<47:40>(v6742)
  t592 = extract<39:32>(v6742)
  t593 = extract<31:24>(v6742)
  t594 = extract<23:16>(v6742)
  t595 = extract<15:8>(v6742)
  t596 = extract<63:56>(v6892)
  t597 = extract<55:48>(v6892)
  t598 = extract<47:40>(v6892)
  t599 = extract<39:32>(v6892)
  t600 = extract<31:24>(v6892)
  t601 = extract<23:16>(v6892)
  t602 = extract<15:8>(v6892)
  t603 = extract<7:0>(v7103)
  t604 = (0x2 * extract<7:0>(v7103))
  t605 = (0x3 * extract<7:0>(v7103))
  t606 = (0x4 * extract<7:0>(v7103))
  t607 = (0x5 * extract<7:0>(v7103))
  t608 = (0x6 * extract<7:0>(v7103))
  t609 = (0x7 * extract<7:0>(v7103))
  t610 = (0x8 * extract<7:0>(v7103))
  t611 = (0x9 * extract<7:0>(v7103))
  t612 = (0xa * extract<7:0>(v7103))
  t613 = (0xb * extract<7:0>(v7103))
  t614 = (0xc * extract<7:0>(v7103))
  t615 = (0xd * extract<7:0>(v7103))
  t616 = (0xe * extract<7:0>(v7103))
  t617 = (0xf * extract<7:0>(v7103))
  t618 = (0x10 * extract<7:0>(v7103))
  t619 = (0x11 * extract<7:0>(v7103))
  t620 = (0x12 * extract<7:0>(v7103))
  t621 = (0x13 * extract<7:0>(v7103))
  t622 = (0x14 * extract<7:0>(v7103))
  t623 = (0x15 * extract<7:0>(v7103))
  t624 = (0x16 * extract<7:0>(v7103))
  t625 = (0x17 * extract<7:0>(v7103))
  t626 = (0x18 * extract<7:0>(v7103))
  t627 = (0x19 * extract<7:0>(v7103))
  t628 = (0x1a * extract<7:0>(v7103))
  t629 = (0x1b * extract<7:0>(v7103))
  t630 = (0x1c * extract<7:0>(v7103))
  t631 = (0x1d * extract<7:0>(v7103))
  t632 = (0x1e * extract<7:0>(v7103))
  t633 = (0x1f * extract<7:0>(v7103))
  t634 = (0x20 * extract<7:0>(v7103))
  t635 = (0x21 * extract<7:0>(v7103))
  t636 = (0x22 * extract<7:0>(v7103))
  t637 = (0x23 * extract<7:0>(v7103))
  t638 = (0x24 * extract<7:0>(v7103))
  t639 = (0x25 * extract<7:0>(v7103))
  t640 = (0x26 * extract<7:0>(v7103))
  t641 = (0x27 * extract<7:0>(v7103))
  t642 = (0x28 * extract<7:0>(v7103))
  t643 = (0x29 * extract<7:0>(v7103))
  t644 = (0x2a * extract<7:0>(v7103))
  t645 = (0x2b * extract<7:0>(v7103))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809d8d07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c6ca02: mov rbp, rsp
    rbp = v2783;

    // 0x180c6ca0c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c6ca17: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180c6ca1c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c6ca25: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c6ca31: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x180c6ca77: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c6ca87: mov rsi, rdx
    rsi = v2922;

    // 0x180c6ca9a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c6caa9: imul rdi, r10
    rdi = v2936;

    // 0x180c6cab0: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180c6cabf: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180c6cacb: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180c6cad3: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c6cae2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c6caee: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c6cafd: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180c6cb09: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c6cb15: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180c6cb41: mov rcx, r11
    rcx = v2818;

    // 0x180c6cb44: and rcx, r9
    rcx = t1;

    // 0x180c6cb47: lea rsi, [r11 + 2]
    rsi = t2;

    // 0x180c6cb4b: and rsi, r9
    rsi = t3;

    // 0x180c6cb4e: shr r11, 0x2a
    r11 = t4;

    // 0x180c6cb55: adc r11d, 0
    r11 = t5;

    // 0x180c6cb59: shl r11, 0x2a
    r11 = t6;

    // 0x180c6cb5d: or r11, rsi
    r11 = t7;

    // 0x180c6cb6a: mov r8, r14
    r8 = v3077;

    // 0x180c6cb6d: xor r8, rdi
    r8 = v3148;

    // 0x180c6cb74: mov rcx, r8
    rcx = v3159;

    // 0x180c6cb7b: mov rsi, r8
    rsi = v3159;

    // 0x180c6cb8f: mov rbx, r14
    rbx = v3077;

    // 0x180c6cb92: mov r13, r14
    r13 = v3077;

    // 0x180c6cb95: xor rbx, r9
    rbx = v3188;

    // 0x180c6cb9c: mov rcx, rbx
    rcx = v3201;

    // 0x180c6cba3: mov r14, rbx
    r14 = v3201;

    // 0x180c6cbc2: mov rax, rdi
    rax = v3252;

    // 0x180c6cbc5: sub rax, r11
    rax = t8;

    // 0x180c6cbf6: mov rbx, r13
    rbx = v3192;

    // 0x180c6cbf9: mov rax, r13
    rax = v3192;

    // 0x180c6cbfc: xor rbx, r9
    rbx = v3322;

    // 0x180c6cc03: mov rcx, rbx
    rcx = v3335;

    // 0x180c6cc0a: mov r14, rbx
    r14 = v3335;

    // 0x180c6cc3b: or rcx, r8
    rcx = v3302;

    // 0x180c6cc4b: mov r9, r13
    r9 = v3192;

    // 0x180c6cc55: xor r9, r8
    r9 = v3427;

    // 0x180c6cc5c: mov rcx, r9
    rcx = v3449;

    // 0x180c6cc63: mov r14, r9
    r14 = v3449;

    // 0x180c6cca6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2846;

    // 0x180c6ccc1: imul r8, r9
    r8 = v3571;

    // 0x180c6ccdf: imul rcx, r10
    rcx = v3604;

    // 0x180c6cd06: imul rdi, r9
    rdi = v3670;

    // 0x180c6cd13: imul rcx, r10
    rcx = v3690;

    // 0x180c6cd2b: xor rax, rdx
    rax = v3737;

    // 0x180c6cd32: mov rcx, rax
    rcx = v3746;

    // 0x180c6cd39: mov r8, rax
    r8 = v3746;

    // 0x180c6cd64: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3010;

    // 0x180c6cd68: mov r8, rbx
    r8 = v3805;

    // 0x180c6cd6b: xor r8, rdi
    r8 = t9;

    // 0x180c6cd6e: imul r8, rdi
    r8 = t10;

    // 0x180c6cd72: mov rcx, r8
    rcx = v3816;

    // 0x180c6cd75: shr rcx, 0x3c
    rcx = t11;

    // 0x180c6cd79: mov rsi, r8
    rsi = v3816;

    // 0x180c6cd7c: shr rsi, 0x20
    rsi = t12;

    // 0x180c6cd80: shr rsi, cl
    rsi = t13;

    // 0x180c6cd83: mov rax, rbx
    rax = v3805;

    // 0x180c6cd90: xor rax, r15
    rax = t14;

    // 0x180c6cd93: imul rax, r15
    rax = t15;

    // 0x180c6cd97: mov rcx, rax
    rcx = v3856;

    // 0x180c6cd9a: shr rcx, 0x3c
    rcx = t16;

    // 0x180c6cd9e: mov r14, rax
    r14 = v3856;

    // 0x180c6cda1: shr r14, 0x20
    r14 = t17;

    // 0x180c6cda5: shr r14, cl
    r14 = t18;

    // 0x180c6cda8: xor rsi, r8
    rsi = t19;

    // 0x180c6cdab: imul rsi, rdi
    rsi = t20;

    // 0x180c6cdaf: xor r14, rax
    r14 = t21;

    // 0x180c6cdb2: imul r14, r15
    r14 = t22;

    // 0x180c6cdb6: xor r14, rsi
    r14 = t23;

    // 0x180c6cdc3: xor r8, r14
    r8 = t24;

    // 0x180c6cdc6: mov rax, rbx
    rax = v3805;

    // 0x180c6cdd3: xor rax, rdi
    rax = t25;

    // 0x180c6cdd6: imul rax, rdi
    rax = t26;

    // 0x180c6cdda: mov rcx, rax
    rcx = v3934;

    // 0x180c6cddd: shr rcx, 0x3c
    rcx = t27;

    // 0x180c6cde1: mov r14, rax
    r14 = v3934;

    // 0x180c6cde4: shr r14, 0x20
    r14 = t28;

    // 0x180c6cde8: shr r14, cl
    r14 = t29;

    // 0x180c6cdeb: xor r14, rax
    r14 = t30;

    // 0x180c6cdee: imul r14, rdi
    r14 = t31;

    // 0x180c6cdf2: xor r14, rsi
    r14 = t32;

    // 0x180c6cdff: xor rax, r14
    rax = t33;

    // 0x180c6ce06: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3256;

    // 0x180c6ce0a: imul rcx, r9
    rcx = v4001;

    // 0x180c6ce12: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2922;

    // 0x180c6ce16: sub rdi, r11
    rdi = t34;

    // 0x180c6ce19: sub rdi, rcx
    rdi = t35;

    // 0x180c6ce1c: imul rdi, r10
    rdi = v4028;

    // 0x180c6ce24: imul rdx, r9
    rdx = v3795;

    // 0x180c6ce28: mov r11, qword ptr [rbp - 0x20]
    r11 = v2846;

    // 0x180c6ce43: imul rdi, rcx
    rdi = v4079;

    // 0x180c6ce47: or rax, r8
    rax = t36;

    // 0x180c6ce51: sete al
    rax = t37;

    // 0x180c6ce54: mov r8, rbx
    r8 = v3805;

    // 0x180c6ce61: xor r8, r14
    r8 = t38;

    // 0x180c6ce64: imul r8, r14
    r8 = t39;

    // 0x180c6ce68: mov rcx, r8
    rcx = v4122;

    // 0x180c6ce6b: shr rcx, 0x3c
    rcx = t40;

    // 0x180c6ce6f: mov r15, r8
    r15 = v4122;

    // 0x180c6ce72: shr r15, 0x20
    r15 = t41;

    // 0x180c6ce76: shr r15, cl
    r15 = t42;

    // 0x180c6ce79: xor r15, r8
    r15 = t43;

    // 0x180c6ce7c: imul r15, r14
    r15 = t44;

    // 0x180c6ce80: and r10b, al
    r10 = t45;

    // 0x180c6ce83: xor r15, rsi
    r15 = t46;

    // 0x180c6ce90: xor rax, r15
    rax = t47;

    // 0x180c6ce9f: sete cl
    rcx = t48;

    // 0x180c6cea2: movzx eax, r10b
    rax = t49;

    // 0x180c6cea6: and ecx, eax
    rcx = t50;

    // 0x180c6cea8: mov r9, rcx
    r9 = v4205;

    // 0x180c6ceaf: mov rax, rbx
    rax = v3805;

    // 0x180c6cebc: xor rax, r8
    rax = t51;

    // 0x180c6cebf: imul rax, r8
    rax = t52;

    // 0x180c6cec3: mov rcx, rax
    rcx = v4236;

    // 0x180c6cec6: shr rcx, 0x3c
    rcx = t53;

    // 0x180c6ceca: mov r10, rax
    r10 = v4236;

    // 0x180c6cecd: shr r10, 0x20
    r10 = t54;

    // 0x180c6ced1: shr r10, cl
    r10 = t55;

    // 0x180c6ced4: xor r10, rax
    r10 = t56;

    // 0x180c6ced7: imul r10, r8
    r10 = t57;

    // 0x180c6cedb: xor r10, rsi
    r10 = t58;

    // 0x180c6cee1: sub r10, rdi
    r10 = t59;

    // 0x180c6ceee: add rsi, r10
    rsi = t60;

    // 0x180c6cef1: imul rsi, r9
    rsi = t61;

    // 0x180c6cf02: seta bl
    rbx = t62;

    // 0x180c6cf0f: mov rax, qword ptr [rbp - 0x70]
    rax = v3036;

    // 0x180c6cf13: mov r10, rax
    r10 = v4327;

    // 0x180c6cf16: xor r10, rdx
    r10 = v4325;

    // 0x180c6cf1d: mov rcx, r10
    rcx = v4338;

    // 0x180c6cf24: mov r8, r10
    r8 = v4338;

    // 0x180c6cf2e: add rsi, rdi
    rsi = t63;

    // 0x180c6cf42: mov r10, rax
    r10 = v4327;

    // 0x180c6cf45: xor r10, rdi
    r10 = v4386;

    // 0x180c6cf4c: mov rcx, r10
    rcx = v4397;

    // 0x180c6cf53: mov rdx, r10
    rdx = v4397;

    // 0x180c6cf7e: mov r8, rax
    r8 = v4327;

    // 0x180c6cf81: mov r9, rax
    r9 = v4327;

    // 0x180c6cf84: xor r8, rdi
    r8 = v4453;

    // 0x180c6cf8b: mov rcx, r8
    rcx = v4466;

    // 0x180c6cf92: mov r10, r8
    r10 = v4466;

    // 0x180c6cfbe: mov r8, r11
    r8 = v4055;

    // 0x180c6cfd5: sub rdi, rsi
    rdi = t64;

    // 0x180c6cfe0: imul rdi, rax
    rdi = v4559;

    // 0x180c6cff5: mov rax, r9
    rax = v4457;

    // 0x180c6cff8: xor rax, r10
    rax = v4593;

    // 0x180c6cfff: mov rcx, rax
    rcx = v4604;

    // 0x180c6d006: mov r15, rax
    r15 = v4604;

    // 0x180c6d02a: mov rax, qword ptr [rbp - 0x28]
    rax = v3141;

    // 0x180c6d02e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4003;

    // 0x180c6d032: lea rax, [rcx + rax]
    rax = t65;

    // 0x180c6d036: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4036;

    // 0x180c6d050: mov rbx, rcx
    rbx = v4695;

    // 0x180c6d061: mov r10, r9
    r10 = v4457;

    // 0x180c6d064: xor r10, rax
    r10 = v4715;

    // 0x180c6d06b: mov rcx, r10
    rcx = v4726;

    // 0x180c6d072: mov r11, r10
    r11 = v4726;

    // 0x180c6d086: sub r11, rsi
    r11 = t66;

    // 0x180c6d089: sub r11, rdi
    r11 = t67;

    // 0x180c6d096: add rdx, r11
    rdx = t68;

    // 0x180c6d0c0: mov r10, rcx
    r10 = v4834;

    // 0x180c6d0cd: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x180c6d0d1: mov rbx, r15
    rbx = v4840;

    // 0x180c6d0d4: xor rbx, r11
    rbx = t69;

    // 0x180c6d0d7: imul rbx, r11
    rbx = t70;

    // 0x180c6d0db: mov rcx, rbx
    rcx = v4851;

    // 0x180c6d0de: shr rcx, 0x3c
    rcx = t71;

    // 0x180c6d0e2: mov rax, rbx
    rax = v4851;

    // 0x180c6d0e5: shr rax, 0x20
    rax = t72;

    // 0x180c6d0e9: shr rax, cl
    rax = t73;

    // 0x180c6d0f6: mov r9, qword ptr [rbp - 0x38]
    r9 = v2982;

    // 0x180c6d0fe: xor rax, rbx
    rax = t74;

    // 0x180c6d101: imul rax, r11
    rax = t75;

    // 0x180c6d10f: mov rbx, r15
    rbx = v4840;

    // 0x180c6d112: xor rbx, r11
    rbx = t76;

    // 0x180c6d115: imul rbx, r11
    rbx = t77;

    // 0x180c6d119: mov rcx, rbx
    rcx = v4917;

    // 0x180c6d11c: shr rcx, 0x3c
    rcx = t78;

    // 0x180c6d120: mov r9, rbx
    r9 = v4917;

    // 0x180c6d123: shr r9, 0x20
    r9 = t79;

    // 0x180c6d127: shr r9, cl
    r9 = t80;

    // 0x180c6d12a: xor r9, rbx
    r9 = t81;

    // 0x180c6d12d: imul r9, r11
    r9 = t82;

    // 0x180c6d131: xor r9, rax
    r9 = t83;

    // 0x180c6d13e: mov rbx, r15
    rbx = v4840;

    // 0x180c6d141: xor rbx, r11
    rbx = t84;

    // 0x180c6d144: imul rbx, r11
    rbx = t85;

    // 0x180c6d148: mov rcx, rbx
    rcx = v4975;

    // 0x180c6d14b: shr rcx, 0x3c
    rcx = t86;

    // 0x180c6d14f: mov r14, rbx
    r14 = v4975;

    // 0x180c6d152: shr r14, 0x20
    r14 = t87;

    // 0x180c6d156: shr r14, cl
    r14 = t88;

    // 0x180c6d163: xor rcx, r9
    rcx = t89;

    // 0x180c6d166: xor r14, rbx
    r14 = t90;

    // 0x180c6d169: imul r14, r11
    r14 = t91;

    // 0x180c6d16d: xor r14, rax
    r14 = t92;

    // 0x180c6d17a: xor r13, r14
    r13 = t93;

    // 0x180c6d17d: or r13, rcx
    r13 = t94;

    // 0x180c6d18a: mov r11, r15
    r11 = v4840;

    // 0x180c6d18d: xor r11, r9
    r11 = t95;

    // 0x180c6d190: imul r11, r9
    r11 = t96;

    // 0x180c6d194: mov rcx, r11
    rcx = v5058;

    // 0x180c6d197: shr rcx, 0x3c
    rcx = t97;

    // 0x180c6d19b: mov rbx, r11
    rbx = v5058;

    // 0x180c6d19e: shr rbx, 0x20
    rbx = t98;

    // 0x180c6d1a2: shr rbx, cl
    rbx = t99;

    // 0x180c6d1a5: xor rbx, r11
    rbx = t100;

    // 0x180c6d1a8: imul rbx, r9
    rbx = t101;

    // 0x180c6d1ac: xor rbx, rax
    rbx = t102;

    // 0x180c6d1b9: xor rcx, rbx
    rcx = t103;

    // 0x180c6d1bf: mov r9, r10
    r9 = v4836;

    // 0x180c6d1c5: lea r12, [rdi + rdx]
    r12 = v4580;

    // 0x180c6d1c9: add r12, rsi
    r12 = t104;

    // 0x180c6d1d6: sub rbx, r12
    rbx = t105;

    // 0x180c6d1eb: or rcx, r13
    rcx = t106;

    // 0x180c6d1ee: sete r11b
    r11 = t107;

    // 0x180c6d1f5: mov r13, r9
    r13 = v5178;

    // 0x180c6d202: mov r14, r15
    r14 = v4840;

    // 0x180c6d205: xor r14, r11
    r14 = t108;

    // 0x180c6d208: imul r14, r11
    r14 = t109;

    // 0x180c6d20c: mov rcx, r14
    rcx = v5198;

    // 0x180c6d20f: shr rcx, 0x3c
    rcx = t110;

    // 0x180c6d213: mov r9, r14
    r9 = v5198;

    // 0x180c6d216: shr r9, 0x20
    r9 = t111;

    // 0x180c6d21a: shr r9, cl
    r9 = t112;

    // 0x180c6d21d: xor r9, r14
    r9 = t113;

    // 0x180c6d220: imul r9, r11
    r9 = t114;

    // 0x180c6d224: xor r9, rax
    r9 = t115;

    // 0x180c6d22b: mov rax, r9
    rax = v5238;

    // 0x180c6d22e: sub rax, rsi
    rax = t116;

    // 0x180c6d231: sub rax, rdi
    rax = t117;

    // 0x180c6d234: sub rax, rdx
    rax = v5266;

    // 0x180c6d237: sub rax, rbx
    rax = v5274;

    // 0x180c6d244: add rcx, rax
    rcx = t118;

    // 0x180c6d247: add r12, qword ptr [rbp - 0x90]
    r12 = t119;

    // 0x180c6d24e: add r12, rbx
    r12 = v5300;

    // 0x180c6d25c: add r12, rcx
    r12 = v5308;

    // 0x180c6d273: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2820;

    // 0x180c6d277: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2995;

    // 0x180c6d27e: sub rcx, rdx
    rcx = t120;

    // 0x180c6d281: sub rcx, rax
    rcx = t121;

    // 0x180c6d28e: add rdi, rcx
    rdi = t122;

    // 0x180c6d291: mov r8, qword ptr [rbp - 0x60]
    r8 = v4567;

    // 0x180c6d295: mov r9, r8
    r9 = v5389;

    // 0x180c6d298: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4059;

    // 0x180c6d29f: or r13, r10
    r13 = v5145;

    // 0x180c6d2a2: mov rsi, r13
    rsi = v5402;

    // 0x180c6d2ac: or rsi, r9
    rsi = v5395;

    // 0x180c6d2af: mov r11, qword ptr [rbp - 0x68]
    r11 = v4205;

    // 0x180c6d2b3: mov r12, r11
    r12 = v5429;

    // 0x180c6d2b6: mov r14, qword ptr [rbp - 0x10]
    r14 = v4695;

    // 0x180c6d2ba: or r12, r14
    r12 = v5431;

    // 0x180c6d2bd: or r12, rsi
    r12 = t123;

    // 0x180c6d2d0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3535;

    // 0x180c6d2d4: or r12, rsi
    r12 = t124;

    // 0x180c6d2d7: imul rdi, r12
    rdi = t125;

    // 0x180c6d2db: add rcx, rdi
    rcx = t126;

    // 0x180c6d2e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2909;

    // 0x180c6d2e6: mov rax, rcx
    rax = v5499;

    // 0x180c6d2e9: and rax, 0xffffffffffffff00
    rax = t127;

    // 0x180c6d2ef: add rax, qword ptr [rbp - 0xd0]
    rax = v5503;

    // 0x180c6d2f6: mov rdx, r15
    rdx = v4840;

    // 0x180c6d2f9: sub rdx, rax
    rdx = t128;

    // 0x180c6d2fc: mov rdi, rsi
    rdi = v5467;

    // 0x180c6d2ff: imul rdi, rdx
    rdi = v5520;

    // 0x180c6d303: sub rcx, rax
    rcx = t129;

    // 0x180c6d306: add rax, rdi
    rax = t130;

    // 0x180c6d309: sub rcx, rdi
    rcx = t131;

    // 0x180c6d30c: sub rdx, rdi
    rdx = t132;

    // 0x180c6d30f: mov rsi, rbx
    rsi = v5393;

    // 0x180c6d312: or rsi, r11
    rsi = t133;

    // 0x180c6d319: mov rdi, rcx
    rdi = v5550;

    // 0x180c6d31c: imul rdi, rsi
    rdi = t134;

    // 0x180c6d320: add rax, rdi
    rax = t135;

    // 0x180c6d323: sub rdx, rdi
    rdx = t136;

    // 0x180c6d326: sub rcx, rdi
    rcx = t137;

    // 0x180c6d329: mov rsi, r14
    rsi = v5433;

    // 0x180c6d32c: or rsi, r8
    rsi = v5389;

    // 0x180c6d32f: imul rdx, rsi
    rdx = v5600;

    // 0x180c6d333: mov r14, rsi
    r14 = v5618;

    // 0x180c6d33a: add rax, rdx
    rax = t138;

    // 0x180c6d33d: sub rcx, rdx
    rcx = t139;

    // 0x180c6d344: add rcx, rax
    rcx = v5642;

    // 0x180c6d34b: mov r8, qword ptr [rbp - 0x80]
    r8 = v3049;

    // 0x180c6d34f: mov r11, r8
    r11 = v5681;

    // 0x180c6d352: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3023;

    // 0x180c6d359: and r11, rbx
    r11 = t140;

    // 0x180c6d35c: add r11, r11
    r11 = t141;

    // 0x180c6d35f: lea rdi, [r8 + rbx]
    rdi = t142;

    // 0x180c6d363: mov rdx, rdi
    rdx = v5702;

    // 0x180c6d366: sub rdi, r11
    rdi = t143;

    // 0x180c6d369: mov r11, rbx
    r11 = v5685;

    // 0x180c6d36c: shr r11, 0x29
    r11 = t144;

    // 0x180c6d370: mov r15, r8
    r15 = v5681;

    // 0x180c6d373: shr r15, 0x29
    r15 = t145;

    // 0x180c6d377: and r15d, r11d
    r15 = t146;

    // 0x180c6d37a: mov rcx, r8
    rcx = v5681;

    // 0x180c6d387: and rcx, rsi
    rcx = t147;

    // 0x180c6d38a: and rdx, rsi
    rdx = t148;

    // 0x180c6d38d: mov rax, r8
    rax = v5681;

    // 0x180c6d390: shr rax, 0x2a
    rax = t149;

    // 0x180c6d394: mov r11, rbx
    r11 = v5685;

    // 0x180c6d397: shr r11, 0x2a
    r11 = t150;

    // 0x180c6d39e: adc r11d, eax
    r11 = t151;

    // 0x180c6d3a1: and rdi, rsi
    rdi = t152;

    // 0x180c6d3a7: sbb r11d, r15d
    r11 = t153;

    // 0x180c6d3b4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3718;

    // 0x180c6d3bb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4676;

    // 0x180c6d3c3: shl r11, 0x2a
    r11 = t154;

    // 0x180c6d3c7: or r11, rdi
    r11 = t155;

    // 0x180c6d3ca: mov rcx, r11
    rcx = v5835;

    // 0x180c6d3cd: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2969;

    // 0x180c6d3d4: sub rcx, r10
    rcx = t156;

    // 0x180c6d3d7: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5846;

    // 0x180c6d3dc: add rcx, r10
    rcx = t157;

    // 0x180c6d3df: mov r15, qword ptr [rbp - 0x108]
    r15 = v2944;

    // 0x180c6d3e6: sub r15, rcx
    r15 = t158;

    // 0x180c6d3e9: mov r13, qword ptr [rbp - 0x48]
    r13 = v5568;

    // 0x180c6d3ed: mov rax, r13
    rax = v5876;

    // 0x180c6d3f0: imul rax, r15
    rax = t159;

    // 0x180c6d3f4: mov rdi, r8
    rdi = v5681;

    // 0x180c6d3f7: xor rdi, rbx
    rdi = t160;

    // 0x180c6d3fa: mov rdx, rdi
    rdx = v5886;

    // 0x180c6d3fd: sub rdx, rcx
    rdx = t161;

    // 0x180c6d400: sub rdx, rax
    rdx = t162;

    // 0x180c6d403: sub r15, rax
    r15 = t163;

    // 0x180c6d406: add rax, rcx
    rax = t164;

    // 0x180c6d409: imul rdx, r14
    rdx = v5903;

    // 0x180c6d40d: sub r15, rdx
    r15 = t165;

    // 0x180c6d410: add rax, rdx
    rax = t166;

    // 0x180c6d413: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5402;

    // 0x180c6d41e: add rax, r15
    rax = v5939;

    // 0x180c6d421: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3062;

    // 0x180c6d428: sub r10, rsi
    r10 = t167;

    // 0x180c6d435: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4178;

    // 0x180c6d43c: or r14, qword ptr [rbp - 0xd8]
    r14 = t168;

    // 0x180c6d44d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5331;

    // 0x180c6d454: lea r8, [r8 + r14 + 0x2df56]
    r8 = t169;

    // 0x180c6d460: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x180c6d46a: mov r8, qword ptr [rbp - 0x40]
    r8 = v5480;

    // 0x180c6d472: mov r8, qword ptr [rbp - 0x58]
    r8 = v5662;

    // 0x180c6d481: setne al
    rax = t170;

    // 0x180c6d484: or al, r15b
    rax = t170;

    // 0x180c6d487: and al, cl
    rax = t171;

    // 0x180c6d489: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4567;

    // 0x180c6d48d: or rcx, rdx
    rcx = v6074;

    // 0x180c6d490: mov r15, rdx
    r15 = v5947;

    // 0x180c6d493: movzx eax, al
    rax = t172;

    // 0x180c6d496: mov r8, qword ptr [rbp - 0x10]
    r8 = v4695;

    // 0x180c6d49a: or rax, r8
    rax = v6087;

    // 0x180c6d49d: or rax, rcx
    rax = t173;

    // 0x180c6d4a0: imul rax, r10
    rax = t174;

    // 0x180c6d4a4: add rax, rsi
    rax = t175;

    // 0x180c6d4ae: mov eax, dword ptr [rbp - 0x78]
    rax = t176;

    // 0x180c6d4b1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2997;

    // 0x180c6d4b8: sub rcx, rax
    rcx = t177;

    // 0x180c6d4bb: imul rcx, r12
    rcx = t178;

    // 0x180c6d4bf: add rcx, rax
    rcx = t179;

    // 0x180c6d4c9: mov rax, qword ptr [rbp - 0xf0]
    rax = v3398;

    // 0x180c6d4d0: or rax, qword ptr [rbp - 0xe8]
    rax = v3520;

    // 0x180c6d4d7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3309;

    // 0x180c6d4de: or rdx, r13
    rdx = v5876;

    // 0x180c6d4e1: or rdx, rax
    rdx = v6175;

    // 0x180c6d4e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3023;

    // 0x180c6d4eb: sub rcx, r11
    rcx = t180;

    // 0x180c6d4ee: imul rdx, rcx
    rdx = t181;

    // 0x180c6d4f2: sub rdi, r11
    rdi = t182;

    // 0x180c6d4f5: lea rax, [rdx + r11]
    rax = t183;

    // 0x180c6d4f9: sub rdi, rdx
    rdi = t184;

    // 0x180c6d4fc: sub rcx, rdx
    rcx = t185;

    // 0x180c6d4ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v5618;

    // 0x180c6d503: imul rdi, r11
    rdi = v6213;

    // 0x180c6d507: add rax, rdi
    rax = t186;

    // 0x180c6d50a: sub rcx, rdi
    rcx = t187;

    // 0x180c6d511: add rcx, rax
    rcx = v6235;

    // 0x180c6d51b: or r9, r8
    r9 = v5395;

    // 0x180c6d51e: or r9, qword ptr [rbp - 0x68]
    r9 = t188;

    // 0x180c6d52c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3036;

    // 0x180c6d534: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4676;

    // 0x180c6d538: sub rcx, rdx
    rcx = v6290;

    // 0x180c6d53b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3535;

    // 0x180c6d53f: or r9, rdi
    r9 = t189;

    // 0x180c6d546: sub rax, rdx
    rax = v6292;

    // 0x180c6d54d: sub rax, r9
    rax = v6319;

    // 0x180c6d550: sub rcx, r9
    rcx = v6298;

    // 0x180c6d553: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5145;

    // 0x180c6d55e: add rsi, rax
    rsi = v6347;

    // 0x180c6d561: sub rcx, rax
    rcx = v6337;

    // 0x180c6d564: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5185;

    // 0x180c6d56f: add rcx, rsi
    rcx = v6351;

    // 0x180c6d585: or rax, r8
    rax = v6403;

    // 0x180c6d592: imul rcx, rax
    rcx = v6417;

    // 0x180c6d5a3: imul rax, qword ptr [rbp - 0x80]
    rax = v3049;

    // 0x180c6d5b9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x180c6d5d4: add rcx, rax
    rcx = v6466;

    // 0x180c6d5eb: add rax, qword ptr [rbp - 0x38]
    rax = t190;

    // 0x180c6d611: mov rsi, rdi
    rsi = v6306;

    // 0x180c6d614: imul rdx, rdi
    rdx = v6526;

    // 0x180c6d618: imul rsi, rcx
    rsi = v6522;

    // 0x180c6d630: imul rax, r13
    rax = t191;

    // 0x180c6d634: sub rdx, rax
    rdx = t192;

    // 0x180c6d637: add rcx, rdx
    rcx = t193;

    // 0x180c6d63a: imul rcx, r11
    rcx = v6574;

    // 0x180c6d63e: sub rdx, rcx
    rdx = t194;

    // 0x180c6d64b: add rdi, rdx
    rdi = t195;

    // 0x180c6d652: sub rdx, rdi
    rdx = v6586;

    // 0x180c6d65f: add rdx, r9
    rdx = t196;

    // 0x180c6d666: add rax, rsi
    rax = t197;

    // 0x180c6d669: add rax, rcx
    rax = t198;

    // 0x180c6d66c: add rax, rdi
    rax = v6638;

    // 0x180c6d66f: add rax, rdx
    rax = v6646;

    // 0x180c6d67c: add rcx, rax
    rcx = t199;

    // 0x180c6d67f: add rcx, qword ptr [rbp - 0x20]
    rcx = t200;

    // 0x180c6d683: mov r12, r14
    r12 = v6008;

    // 0x180c6d68d: pop rbp
    rbp = v2057;

    // 0x180397223: mov rsp, r12
    rsp = v6680;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6021;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6034;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5953;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6109;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6145;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6255;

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
    rax = v6373;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6433;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v6724;

    // 0x180185c2c: mov r8, rcx
    r8 = v6722;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v6890;

    // 0x180185c78: imul rax, rdx
    rax = t201;

    // 0x180185c7c: mov rbp, rax
    rbp = v6910;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t202;

    // 0x180185c83: mov rcx, rax
    rcx = v6910;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t203;

    // 0x180185c8a: shr rbp, cl
    rbp = t204;

    // 0x180185ca1: xor rbp, rax
    rbp = t205;

    // 0x180185cae: imul rbp, rdx
    rbp = t206;

    // 0x180185cb2: xor rbp, r15
    rbp = t207;

    // 0x180185e2a: imul rax, rbp
    rax = t208;

    // 0x180185e2e: xor r14, r15
    r14 = t209;

    // 0x180185e31: xor r14, rax
    r14 = t210;

    // 0x180185e34: imul rsi, rbp
    rsi = t211;

    // 0x180185e38: xor rbx, r15
    rbx = t212;

    // 0x180185e3b: xor rbx, rsi
    rbx = t213;

    // 0x180185e3e: imul rdi, rbp
    rdi = t214;

    // 0x180185e42: xor rdi, r10
    rdi = t215;

    // 0x180185e45: imul r12, rbp
    r12 = t216;

    // 0x180185e50: neg r12
    r12 = t217;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t218;

    // 0x180185e6c: neg rax
    rax = t219;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t220;

    // 0x180185e88: neg rax
    rax = t221;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t222;

    // 0x180185e9a: neg r13
    r13 = t223;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t224;

    // 0x180185eac: sub rax, r9
    rax = t225;

    // 0x180185eaf: mov r8, r14
    r8 = v6993;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001feebf = t247;
    *(uint8_t*)0x7fff001feebe = t248;
    *(uint8_t*)0x7fff001feebd = t249;
    *(uint8_t*)0x7fff001feebc = t250;
    *(uint8_t*)0x7fff001feebb = t251;
    *(uint8_t*)0x7fff001feeba = t252;
    *(uint8_t*)0x7fff001feeb9 = t253;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t254;
    *(uint8_t*)0x7fff001feec6 = t255;
    *(uint8_t*)0x7fff001feec5 = t256;
    *(uint8_t*)0x7fff001feec4 = t257;
    *(uint8_t*)0x7fff001feec3 = t258;
    *(uint8_t*)0x7fff001feec2 = t259;
    *(uint8_t*)0x7fff001feec1 = t260;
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
    *(uint8_t*)0x7fff001feee7 = t261;
    *(uint8_t*)0x7fff001feee6 = t262;
    *(uint8_t*)0x7fff001feee5 = t263;
    *(uint8_t*)0x7fff001feee4 = t264;
    *(uint8_t*)0x7fff001feee3 = t265;
    *(uint8_t*)0x7fff001feee2 = t266;
    *(uint8_t*)0x7fff001feee1 = t267;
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
    *(uint8_t*)0x7fff001feeff = t268;
    *(uint8_t*)0x7fff001feefe = t269;
    *(uint8_t*)0x7fff001feefd = t270;
    *(uint8_t*)0x7fff001feefc = t271;
    *(uint8_t*)0x7fff001feefb = t272;
    *(uint8_t*)0x7fff001feefa = t273;
    *(uint8_t*)0x7fff001feef9 = t274;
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
    *(uint8_t*)0x7fff001fef0f = t275;
    *(uint8_t*)0x7fff001fef0e = t276;
    *(uint8_t*)0x7fff001fef0d = t277;
    *(uint8_t*)0x7fff001fef0c = t278;
    *(uint8_t*)0x7fff001fef0b = t279;
    *(uint8_t*)0x7fff001fef0a = t280;
    *(uint8_t*)0x7fff001fef09 = t281;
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
    *(uint8_t*)0x7fff001fef37 = t282;
    *(uint8_t*)0x7fff001fef36 = t283;
    *(uint8_t*)0x7fff001fef35 = t284;
    *(uint8_t*)0x7fff001fef34 = t285;
    *(uint8_t*)0x7fff001fef33 = t286;
    *(uint8_t*)0x7fff001fef32 = t287;
    *(uint8_t*)0x7fff001fef31 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef7f = t296;
    *(uint8_t*)0x7fff001fef7e = t297;
    *(uint8_t*)0x7fff001fef7d = t298;
    *(uint8_t*)0x7fff001fef7c = t299;
    *(uint8_t*)0x7fff001fef7b = t300;
    *(uint8_t*)0x7fff001fef7a = t301;
    *(uint8_t*)0x7fff001fef79 = t302;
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
    *(uint8_t*)0x7fff001fefbf = t303;
    *(uint8_t*)0x7fff001fefbe = t304;
    *(uint8_t*)0x7fff001fefbd = t305;
    *(uint8_t*)0x7fff001fefbc = t306;
    *(uint8_t*)0x7fff001fefbb = t307;
    *(uint8_t*)0x7fff001fefba = t308;
    *(uint8_t*)0x7fff001fefb9 = t309;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180409f6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809d8d18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809d8d26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1809d8d3b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180c6ca01: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c6ca10: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xd1;
    *(uint8_t*)0x7fff001feda6 = 0x62;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0x6e;
    *(uint8_t*)0x7fff001feda3 = 0x11;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0x38;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x180c6ca21: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t310;
    *(uint8_t*)0x7fff001fedf6 = t311;
    *(uint8_t*)0x7fff001fedf5 = t312;
    *(uint8_t*)0x7fff001fedf4 = t313;
    *(uint8_t*)0x7fff001fedf3 = t314;
    *(uint8_t*)0x7fff001fedf2 = t315;
    *(uint8_t*)0x7fff001fedf1 = t316;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x180c6ca2a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x180c6ca39: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x180c6ca54: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3590942843a302d3;

    // 0x180c6ca57: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c6ca68: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3590942843a302d4;

    // 0x180c6ca7c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t317;
    *(uint8_t*)0x7fff001fedde = t318;
    *(uint8_t*)0x7fff001feddd = t319;
    *(uint8_t*)0x7fff001feddc = t320;
    *(uint8_t*)0x7fff001feddb = t321;
    *(uint8_t*)0x7fff001fedda = t322;
    *(uint8_t*)0x7fff001fedd9 = t323;
    *(uint64_t*)0x7fff001fedd8 = v2909;

    // 0x180c6caa2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t324;
    *(uint8_t*)0x7fff001fed2e = t325;
    *(uint8_t*)0x7fff001fed2d = t326;
    *(uint8_t*)0x7fff001fed2c = t327;
    *(uint8_t*)0x7fff001fed2b = t328;
    *(uint8_t*)0x7fff001fed2a = t329;
    *(uint8_t*)0x7fff001fed29 = t330;
    *(uint64_t*)0x7fff001fed28 = v2944;

    // 0x180c6cab8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t331;
    *(uint8_t*)0x7fff001fed3e = t332;
    *(uint8_t*)0x7fff001fed3d = t333;
    *(uint8_t*)0x7fff001fed3c = t334;
    *(uint8_t*)0x7fff001fed3b = t335;
    *(uint8_t*)0x7fff001fed3a = t336;
    *(uint8_t*)0x7fff001fed39 = t337;
    *(uint64_t*)0x7fff001fed38 = v2969;

    // 0x180c6cac7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t338;
    *(uint8_t*)0x7fff001fedfe = t339;
    *(uint8_t*)0x7fff001fedfd = t340;
    *(uint8_t*)0x7fff001fedfc = t341;
    *(uint8_t*)0x7fff001fedfb = t342;
    *(uint8_t*)0x7fff001fedfa = t343;
    *(uint8_t*)0x7fff001fedf9 = t344;
    *(uint64_t*)0x7fff001fedf8 = v2982;

    // 0x180c6cadb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v2997;

    // 0x180c6caea: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t352;
    *(uint8_t*)0x7fff001fedbe = t353;
    *(uint8_t*)0x7fff001fedbd = t354;
    *(uint8_t*)0x7fff001fedbc = t355;
    *(uint8_t*)0x7fff001fedbb = t356;
    *(uint8_t*)0x7fff001fedba = t357;
    *(uint8_t*)0x7fff001fedb9 = t358;
    *(uint64_t*)0x7fff001fedb8 = v3010;

    // 0x180c6caf6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t359;
    *(uint8_t*)0x7fff001fedae = t360;
    *(uint8_t*)0x7fff001fedad = t361;
    *(uint8_t*)0x7fff001fedac = t362;
    *(uint8_t*)0x7fff001fedab = t363;
    *(uint8_t*)0x7fff001fedaa = t364;
    *(uint8_t*)0x7fff001feda9 = t365;
    *(uint64_t*)0x7fff001feda8 = v3023;

    // 0x180c6cb05: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3036;

    // 0x180c6cb11: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t366;
    *(uint8_t*)0x7fff001fedb6 = t367;
    *(uint8_t*)0x7fff001fedb5 = t368;
    *(uint8_t*)0x7fff001fedb4 = t369;
    *(uint8_t*)0x7fff001fedb3 = t370;
    *(uint8_t*)0x7fff001fedb2 = t371;
    *(uint8_t*)0x7fff001fedb1 = t372;
    *(uint64_t*)0x7fff001fedb0 = v3049;

    // 0x180c6cb1d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x90;
    *(uint8_t*)0x7fff001fed26 = 0x37;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0xd8;
    *(uint8_t*)0x7fff001fed23 = 0x7;
    *(uint8_t*)0x7fff001fed22 = 0xe6;
    *(uint8_t*)0x7fff001fed21 = 0x25;
    *(uint64_t*)0x7fff001fed20 = v3062;

    // 0x180c6cb3d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t373;
    *(uint8_t*)0x7fff001fee06 = t374;
    *(uint8_t*)0x7fff001fee05 = t375;
    *(uint8_t*)0x7fff001fee04 = t376;
    *(uint8_t*)0x7fff001fee03 = t377;
    *(uint8_t*)0x7fff001fee02 = t378;
    *(uint8_t*)0x7fff001fee01 = t379;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x180c6cb52: cmp rsi, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x180c6cb55: adc r11d, 0
    *(bytes<0>*)<sym> = t381;

    // 0x180c6cbc8: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v3141;

    // 0x180c6cbcc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t389;
    *(uint8_t*)0x7fff001fee1e = t390;
    *(uint8_t*)0x7fff001fee1d = t391;
    *(uint8_t*)0x7fff001fee1c = t392;
    *(uint8_t*)0x7fff001fee1b = t393;
    *(uint8_t*)0x7fff001fee1a = t394;
    *(uint8_t*)0x7fff001fee19 = t395;
    *(uint64_t*)0x7fff001fee18 = v3256;

    // 0x180c6cbe5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3309;

    // 0x180c6cc32: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3398;

    // 0x180c6cc4e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3192;

    // 0x180c6cc87: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6cc8e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3520;

    // 0x180c6ccc5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2922;

    // 0x180c6ccd5: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x180c6cd1a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x77;
    *(uint8_t*)0x7fff001fed56 = 0x8b;
    *(uint8_t*)0x7fff001fed55 = 0xef;
    *(uint8_t*)0x7fff001fed54 = 0x7a;
    *(uint8_t*)0x7fff001fed53 = 0xbd;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x1f;
    *(uint64_t*)0x7fff001fed50 = v3718;

    // 0x180c6ce02: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3535;

    // 0x180c6ce0e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v4003;

    // 0x180c6ce20: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v4036;

    // 0x180c6ce32: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4059;

    // 0x180c6ce4a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v4091;

    // 0x180c6ce93: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t417;
    *(uint8_t*)0x7fff001fed6e = t418;
    *(uint8_t*)0x7fff001fed6d = t419;
    *(uint8_t*)0x7fff001fed6c = t420;
    *(uint8_t*)0x7fff001fed6b = t421;
    *(uint8_t*)0x7fff001fed6a = t422;
    *(uint8_t*)0x7fff001fed69 = t423;
    *(uint64_t*)0x7fff001fed68 = v4178;

    // 0x180c6cea2: movzx eax, r10b
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x180c6cea6: and ecx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x180c6ceab: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t427;
    *(uint8_t*)0x7fff001fedce = t428;
    *(uint8_t*)0x7fff001fedcd = t429;
    *(uint8_t*)0x7fff001fedcc = t430;
    *(uint8_t*)0x7fff001fedcb = t431;
    *(uint8_t*)0x7fff001fedca = t432;
    *(uint8_t*)0x7fff001fedc9 = t433;
    *(uint64_t*)0x7fff001fedc8 = v4205;

    // 0x180c6ceff: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1dcf4d1fdd08c874;

    // 0x180c6cfb8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xd8;

    // 0x180c6cfc4: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180c6cfdc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4567;

    // 0x180c6d027: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb2baff75a3dd8d83;

    // 0x180c6d03e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4676;

    // 0x180c6d053: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4695;

    // 0x180c6d0a7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xee96ead1595912df;

    // 0x180c6d0ba: cmp r8, rax
    *(bytes<0>*)<sym> = 0xee96ead1595912e0;

    // 0x180c6d0fa: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fed07 = t434;
    *(uint8_t*)0x7fff001fed06 = t435;
    *(uint8_t*)0x7fff001fed05 = t436;
    *(uint8_t*)0x7fff001fed04 = t437;
    *(uint8_t*)0x7fff001fed03 = t438;
    *(uint8_t*)0x7fff001fed02 = t439;
    *(uint8_t*)0x7fff001fed01 = t440;
    *(uint64_t*)0x7fff001fed00 = v4882;

    // 0x180c6d1e1: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5145;

    // 0x180c6d227: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t441;
    *(uint8_t*)0x7fff001fedfe = t442;
    *(uint8_t*)0x7fff001fedfd = t443;
    *(uint8_t*)0x7fff001fedfc = t444;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v5238;

    // 0x180c6d251: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5185;

    // 0x180c6d25f: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t448;
    *(uint8_t*)0x7fff001fed96 = t449;
    *(uint8_t*)0x7fff001fed95 = t450;
    *(uint8_t*)0x7fff001fed94 = t451;
    *(uint8_t*)0x7fff001fed93 = t452;
    *(uint8_t*)0x7fff001fed92 = t453;
    *(uint8_t*)0x7fff001fed91 = t454;
    *(uint64_t*)0x7fff001fed90 = v5331;

    // 0x180c6d2a5: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5402;

    // 0x180c6d2de: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t455;
    *(uint8_t*)0x7fff001fedf6 = t456;
    *(uint8_t*)0x7fff001fedf5 = t457;
    *(uint8_t*)0x7fff001fedf4 = t458;
    *(uint8_t*)0x7fff001fedf3 = t459;
    *(uint8_t*)0x7fff001fedf2 = t460;
    *(uint8_t*)0x7fff001fedf1 = t461;
    *(uint64_t*)0x7fff001fedf0 = v5480;

    // 0x180c6d315: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t462;
    *(uint8_t*)0x7fff001fedee = t463;
    *(uint8_t*)0x7fff001feded = t464;
    *(uint8_t*)0x7fff001fedec = t465;
    *(uint8_t*)0x7fff001fedeb = t466;
    *(uint8_t*)0x7fff001fedea = t467;
    *(uint8_t*)0x7fff001fede9 = t468;
    *(uint64_t*)0x7fff001fede8 = v5568;

    // 0x180c6d336: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5618;

    // 0x180c6d347: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t469;
    *(uint8_t*)0x7fff001fedde = t470;
    *(uint8_t*)0x7fff001feddd = t471;
    *(uint8_t*)0x7fff001feddc = t472;
    *(uint8_t*)0x7fff001feddb = t473;
    *(uint8_t*)0x7fff001fedda = t474;
    *(uint8_t*)0x7fff001fedd9 = t475;
    *(uint64_t*)0x7fff001fedd8 = v5662;

    // 0x180c6d377: and r15d, r11d
    *(bytes<0>*)<sym> = t476;

    // 0x180c6d39b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x180c6d39e: adc r11d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x180c6d3a4: cmp rdx, rdi
    *(bytes<0>*)<sym> = t479;

    // 0x180c6d3a7: sbb r11d, r15d
    *(bytes<0>*)<sym> = t480;

    // 0x180c6d3bf: mov word ptr [rax + rcx], dx
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint16_t*)0x7fff001fed00 = 0x0;

    // 0x180c6d45c: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t481;
    *(uint8_t*)0x7fff001fee16 = t482;
    *(uint8_t*)0x7fff001fee15 = t483;
    *(uint8_t*)0x7fff001fee14 = t484;
    *(uint8_t*)0x7fff001fee13 = t485;
    *(uint8_t*)0x7fff001fee12 = t486;
    *(uint8_t*)0x7fff001fee11 = t487;
    *(uint64_t*)0x7fff001fee10 = v5995;

    // 0x180c6d467: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v5995;

    // 0x180c6d46e: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t488;
    *(uint8_t*)0x7fff001fee7e = t489;
    *(uint8_t*)0x7fff001fee7d = t490;
    *(uint8_t*)0x7fff001fee7c = t491;
    *(uint8_t*)0x7fff001fee7b = t492;
    *(uint8_t*)0x7fff001fee7a = t493;
    *(uint8_t*)0x7fff001fee79 = t494;
    *(uint64_t*)0x7fff001fee78 = v6021;

    // 0x180c6d476: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t495;
    *(uint8_t*)0x7fff001feebe = t496;
    *(uint8_t*)0x7fff001feebd = t497;
    *(uint8_t*)0x7fff001feebc = t498;
    *(uint8_t*)0x7fff001feebb = t499;
    *(uint8_t*)0x7fff001feeba = t500;
    *(uint8_t*)0x7fff001feeb9 = t501;
    *(uint64_t*)0x7fff001feeb8 = v6034;

    // 0x180c6d47a: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t502;
    *(uint8_t*)0x7fff001feec6 = t503;
    *(uint8_t*)0x7fff001feec5 = t504;
    *(uint8_t*)0x7fff001feec4 = t505;
    *(uint8_t*)0x7fff001feec3 = t506;
    *(uint8_t*)0x7fff001feec2 = t507;
    *(uint8_t*)0x7fff001feec1 = t508;
    *(uint64_t*)0x7fff001feec0 = v5953;

    // 0x180c6d493: movzx eax, al
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x180c6d4a7: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t511;
    *(uint8_t*)0x7fff001feee6 = t512;
    *(uint8_t*)0x7fff001feee5 = t513;
    *(uint8_t*)0x7fff001feee4 = t514;
    *(uint8_t*)0x7fff001feee3 = t515;
    *(uint8_t*)0x7fff001feee2 = t516;
    *(uint8_t*)0x7fff001feee1 = t517;
    *(uint64_t*)0x7fff001feee0 = v6109;

    // 0x180c6d4ae: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t518;

    // 0x180c6d4c2: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t519;
    *(uint8_t*)0x7fff001fef0e = t520;
    *(uint8_t*)0x7fff001fef0d = t521;
    *(uint8_t*)0x7fff001fef0c = t522;
    *(uint8_t*)0x7fff001fef0b = t523;
    *(uint8_t*)0x7fff001fef0a = t524;
    *(uint8_t*)0x7fff001fef09 = t525;
    *(uint64_t*)0x7fff001fef08 = v6145;

    // 0x180c6d514: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
    *(uint64_t*)0x7fff001fef60 = v6255;

    // 0x180c6d572: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6373;

    // 0x180c6d5a8: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t533;
    *(uint8_t*)0x7fff001fefbe = t534;
    *(uint8_t*)0x7fff001fefbd = t535;
    *(uint8_t*)0x7fff001fefbc = t536;
    *(uint8_t*)0x7fff001fefbb = t537;
    *(uint8_t*)0x7fff001fefba = t538;
    *(uint8_t*)0x7fff001fefb9 = t539;
    *(uint64_t*)0x7fff001fefb8 = v6433;

    // 0x180c6d5d7: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6474;

    // 0x180c6d5ef: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t540;
    *(uint8_t*)0x7fff001fefe6 = t541;
    *(uint8_t*)0x7fff001fefe5 = t542;
    *(uint8_t*)0x7fff001fefe4 = t543;
    *(uint8_t*)0x7fff001fefe3 = t544;
    *(uint8_t*)0x7fff001fefe2 = t545;
    *(uint8_t*)0x7fff001fefe1 = t546;
    *(uint64_t*)0x7fff001fefe0 = v6503;

    // 0x180397226: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x18039722b;

    // 0x180397233: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x180397238;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t547;
    *(uint8_t*)0x7fff001feff6 = t548;
    *(uint8_t*)0x7fff001feff5 = t549;
    *(uint8_t*)0x7fff001feff4 = t550;
    *(uint8_t*)0x7fff001feff3 = t551;
    *(uint8_t*)0x7fff001feff2 = t552;
    *(uint8_t*)0x7fff001feff1 = t553;
    *(uint64_t*)0x7fff001feff0 = v6730;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t554;
    *(uint8_t*)0x7fff001fefee = t555;
    *(uint8_t*)0x7fff001fefed = t556;
    *(uint8_t*)0x7fff001fefec = t557;
    *(uint8_t*)0x7fff001fefeb = t558;
    *(uint8_t*)0x7fff001fefea = t559;
    *(uint8_t*)0x7fff001fefe9 = t560;
    *(uint64_t*)0x7fff001fefe8 = v6734;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t561;
    *(uint8_t*)0x7fff001fefe6 = t562;
    *(uint8_t*)0x7fff001fefe5 = t563;
    *(uint8_t*)0x7fff001fefe4 = t564;
    *(uint8_t*)0x7fff001fefe3 = t565;
    *(uint8_t*)0x7fff001fefe2 = t566;
    *(uint8_t*)0x7fff001fefe1 = t567;
    *(uint64_t*)0x7fff001fefe0 = v6754;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6744;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t568;
    *(uint8_t*)0x7fff001fefd6 = t569;
    *(uint8_t*)0x7fff001fefd5 = t570;
    *(uint8_t*)0x7fff001fefd4 = t571;
    *(uint8_t*)0x7fff001fefd3 = t572;
    *(uint8_t*)0x7fff001fefd2 = t573;
    *(uint8_t*)0x7fff001fefd1 = t574;
    *(uint64_t*)0x7fff001fefd0 = v6750;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t575;
    *(uint8_t*)0x7fff001fefce = t576;
    *(uint8_t*)0x7fff001fefcd = t577;
    *(uint8_t*)0x7fff001fefcc = t578;
    *(uint8_t*)0x7fff001fefcb = t579;
    *(uint8_t*)0x7fff001fefca = t580;
    *(uint8_t*)0x7fff001fefc9 = t581;
    *(uint64_t*)0x7fff001fefc8 = v6708;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t582;
    *(uint8_t*)0x7fff001fefc6 = t583;
    *(uint8_t*)0x7fff001fefc5 = t584;
    *(uint8_t*)0x7fff001fefc4 = t585;
    *(uint8_t*)0x7fff001fefc3 = t586;
    *(uint8_t*)0x7fff001fefc2 = t587;
    *(uint8_t*)0x7fff001fefc1 = t588;
    *(uint64_t*)0x7fff001fefc0 = v6764;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t589;
    *(uint8_t*)0x7fff001fefbe = t590;
    *(uint8_t*)0x7fff001fefbd = t591;
    *(uint8_t*)0x7fff001fefbc = t592;
    *(uint8_t*)0x7fff001fefbb = t593;
    *(uint8_t*)0x7fff001fefba = t594;
    *(uint8_t*)0x7fff001fefb9 = t595;
    *(uint64_t*)0x7fff001fefb8 = v6742;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v6892;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t596;
    *(uint8_t*)0x7fff001fef9e = t597;
    *(uint8_t*)0x7fff001fef9d = t598;
    *(uint8_t*)0x7fff001fef9c = t599;
    *(uint8_t*)0x7fff001fef9b = t600;
    *(uint8_t*)0x7fff001fef9a = t601;
    *(uint8_t*)0x7fff001fef99 = t602;
    *(uint64_t*)0x7fff001fef98 = v6892;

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
    *(uint8_t*)0xa7a9e26ed394751e = t603;
    *(uint8_t*)0xa7a9e26ed394751e = t603;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t604;
    *(uint8_t*)0xa7a9e26ed394751e = t604;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t605;
    *(uint8_t*)0xa7a9e26ed394751e = t605;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t606;
    *(uint8_t*)0xa7a9e26ed394751e = t606;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t607;
    *(uint8_t*)0xa7a9e26ed394751e = t607;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t608;
    *(uint8_t*)0xa7a9e26ed394751e = t608;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t609;
    *(uint8_t*)0xa7a9e26ed394751e = t609;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t610;
    *(uint8_t*)0xa7a9e26ed394751e = t610;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t611;
    *(uint8_t*)0xa7a9e26ed394751e = t611;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t612;
    *(uint8_t*)0xa7a9e26ed394751e = t612;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t613;
    *(uint8_t*)0xa7a9e26ed394751e = t613;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t614;
    *(uint8_t*)0xa7a9e26ed394751e = t614;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t615;
    *(uint8_t*)0xa7a9e26ed394751e = t615;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t616;
    *(uint8_t*)0xa7a9e26ed394751e = t616;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t617;
    *(uint8_t*)0xa7a9e26ed394751e = t617;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t618;
    *(uint8_t*)0xa7a9e26ed394751e = t618;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t619;
    *(uint8_t*)0xa7a9e26ed394751e = t619;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t620;
    *(uint8_t*)0xa7a9e26ed394751e = t620;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t621;
    *(uint8_t*)0xa7a9e26ed394751e = t621;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t622;
    *(uint8_t*)0xa7a9e26ed394751e = t622;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t623;
    *(uint8_t*)0xa7a9e26ed394751e = t623;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t624;
    *(uint8_t*)0xa7a9e26ed394751e = t624;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t625;
    *(uint8_t*)0xa7a9e26ed394751e = t625;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t626;
    *(uint8_t*)0xa7a9e26ed394751e = t626;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t627;
    *(uint8_t*)0xa7a9e26ed394751e = t627;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t628;
    *(uint8_t*)0xa7a9e26ed394751e = t628;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t629;
    *(uint8_t*)0xa7a9e26ed394751e = t629;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t630;
    *(uint8_t*)0xa7a9e26ed394751e = t630;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t631;
    *(uint8_t*)0xa7a9e26ed394751e = t631;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t632;
    *(uint8_t*)0xa7a9e26ed394751e = t632;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t633;
    *(uint8_t*)0xa7a9e26ed394751e = t633;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t634;
    *(uint8_t*)0xa7a9e26ed394751e = t634;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t635;
    *(uint8_t*)0xa7a9e26ed394751e = t635;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t636;
    *(uint8_t*)0xa7a9e26ed394751e = t636;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t637;
    *(uint8_t*)0xa7a9e26ed394751e = t637;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t638;
    *(uint8_t*)0xa7a9e26ed394751e = t638;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t639;
    *(uint8_t*)0xa7a9e26ed394751e = t639;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t640;
    *(uint8_t*)0xa7a9e26ed394751e = t640;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t641;
    *(uint8_t*)0xa7a9e26ed394751e = t641;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t642;
    *(uint8_t*)0xa7a9e26ed394751e = t642;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t643;
    *(uint8_t*)0xa7a9e26ed394751e = t643;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t644;
    *(uint8_t*)0xa7a9e26ed394751e = t644;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t645;
    *(uint8_t*)0xa7a9e26ed394751e = t645;
```
