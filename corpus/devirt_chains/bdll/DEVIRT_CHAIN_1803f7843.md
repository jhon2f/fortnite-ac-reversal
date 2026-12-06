# Devirtualized pseudocode — chain bdll_1803f7843

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f7843` |
| seed | `0xa25396ca0754cd0f` |
| insns_emulated | `695` |
| expected_insns | `3987` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803a835e)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a835e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 611 |
| raw mem_writes | 885 |
| stmts after lifting | 1496 |
| constant-only writes before fold | 739 |
| constant-only writes after fold  | 739 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 280 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x568af2b557966a59
   rcx = 0x1803a834d
   rdx = 0xa9750d4c28694c10
   r12 = 0x7fff001fee40
   r13 = 0x7fff001fee40
   rsp = 0x7fff001fee38
   rip = 0x1803a835e
```

## CSE common sub-expressions

```
    t1 = (v2832 * v2817)
    t2 = (v2851 & v2849)
    t3 = (v2834 + v2815)
    t4 = (v2860 & v2849)
    t5 = (v2869 + 0x8)
    t6 = (v2871 & v2849)
    t7 = (v2815 >> 0x22)
    t8 = (v2893 >> 0x22)
    t9 = zext<?>(v2902)
   t10 = concat(0x0, (((~(v2920) & ~(v2924)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2936)
   t12 = (v2937 << 0x22)
   t13 = (v2945 | v2879)
   t14 = (v3020 ^ v3016)
   t15 = (v3022 * v3016)
   t16 = (v3033 >> 0x3c)
   t17 = (v3042 >> 0x20)
   t18 = (v3044 >> (zext<64>(extract<7:0>(v3035)) & 0x3f))
   t19 = (v3051 ^ v3029)
   t20 = (v3058 * v3016)
   t21 = (v3071 ^ v3069)
   t22 = (v3073 * v3069)
   t23 = (v3084 >> 0x3c)
   t24 = (v3093 >> 0x20)
   t25 = (v3095 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t26 = (v3102 ^ v3080)
   t27 = (v3109 * v3069)
   t28 = (v3065 ^ v3116)
   t29 = (v3129 ^ v3127)
   t30 = (v3142 * v3127)
   t31 = (v3153 >> 0x3c)
   t32 = (v3162 >> 0x20)
   t33 = (v3164 >> (zext<64>(extract<7:0>(v3155)) & 0x3f))
   t34 = (v3178 ^ v3120)
   t35 = (v3171 ^ v3149)
   t36 = (v3194 - v2959)
   t37 = (v3187 * v3127)
   t38 = (v3219 ^ v3116)
   t39 = (v3230 ^ v3223)
   t40 = (v3232 | v3180)
   t41 = concat(extract<63:8>(v3239), ((v3244 == 1) ? 0x1 : 0x0))
   t42 = concat(extract<63:8>(v3239), (((v3244 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v3257 ^ v3255)
   t44 = (v3259 * v3255)
   t45 = (v3270 >> 0x3c)
   t46 = (v3279 >> 0x20)
   t47 = (v3281 >> (zext<64>(extract<7:0>(v3272)) & 0x3f))
   t48 = (v3288 ^ v3266)
   t49 = (v3295 * v3255)
   t50 = (v3302 ^ v3116)
   t51 = concat(0x0, ((v3328 == 1) ? 0x1 : 0x0))
   t52 = (v3338 ^ v3336)
   t53 = (v3340 * v3336)
   t54 = (v3351 >> 0x3c)
   t55 = (v3360 >> 0x20)
   t56 = (v3362 >> (zext<64>(extract<7:0>(v3353)) & 0x3f))
   t57 = zext<?>(v3377)
   t58 = zext<?>(v3380)
   t59 = (v3369 ^ v3347)
   t60 = (v3388 * v3336)
   t61 = (v3401 ^ v3399)
   t62 = (v3403 * v3399)
   t63 = (v3414 >> 0x3c)
   t64 = (v3423 >> 0x20)
   t65 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t66 = (v3441 ^ v3439)
   t67 = (v3443 * v3439)
   t68 = (v3454 >> 0x3c)
   t69 = (v3463 >> 0x20)
   t70 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t71 = (v3432 ^ v3410)
   t72 = (v3479 * v3399)
   t73 = (v3472 ^ v3450)
   t74 = (v3490 * v3439)
   t75 = (v3497 ^ v3486)
   t76 = (v3508 ^ v3501)
   t77 = (v3519 ^ v3517)
   t78 = (v3521 * v3517)
   t79 = (v3532 >> 0x3c)
   t80 = (v3541 >> 0x20)
   t81 = (v3543 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t82 = (v3550 ^ v3528)
   t83 = (v3557 * v3517)
   t84 = (v3564 ^ v3486)
   t85 = (v3575 ^ v3568)
   t86 = concat(extract<63:8>(v3528), 0x0)
   t87 = concat(extract<63:8>(v3528), 0xaa)
   t88 = (v3648 * v3630)
   t89 = (v3665 + v3650)
   t90 = (v3395 ^ v3486)
   t91 = (v3704 + v3686)
   t92 = (v3577 | v3510)
   t93 = concat(0x0, ((v3726 == 1) ? 0x1 : 0x0))
   t94 = (v3732 ^ v3730)
   t95 = (v3734 * v3730)
   t96 = (v3745 >> 0x3c)
   t97 = (v3754 >> 0x20)
   t98 = (v3756 >> (zext<64>(extract<7:0>(v3747)) & 0x3f))
   t99 = (v3763 ^ v3741)
  t100 = (v3770 * v3730)
  t101 = (v3777 ^ v3486)
  t102 = concat(0x0, ((v3796 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v3802)
  t104 = (v3825 ^ v3823)
  t105 = (v3827 * v3823)
  t106 = (v3838 >> 0x3c)
  t107 = (v3847 >> 0x20)
  t108 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
  t109 = (v3856 ^ v3834)
  t110 = (v3863 * v3823)
  t111 = (v3870 ^ v3116)
  t112 = (v3706 * v3810)
  t113 = (v3916 - v3892)
  t114 = (v3926 + v3892)
  t115 = (v3938 - v3930)
  t116 = (v3940 + v3948)
  t117 = (v3950 * v3617)
  t118 = concat(extract<63:8>(v3892), 0x0)
  t119 = (v3958 + v3930)
  t120 = (v4000 ^ v3998)
  t121 = (v4002 * v3998)
  t122 = (v4013 >> 0x3c)
  t123 = (v4022 >> 0x20)
  t124 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
  t125 = (v4031 ^ v4009)
  t126 = (v4047 ^ v4045)
  t127 = (v4049 * v4045)
  t128 = (v4060 >> 0x3c)
  t129 = (v4069 >> 0x20)
  t130 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
  t131 = (v4038 * v3998)
  t132 = (v4078 ^ v4056)
  t133 = (v4089 * v4045)
  t134 = (v4096 ^ v4085)
  t135 = (v4109 ^ v4107)
  t136 = (v4111 * v4107)
  t137 = (v4122 >> 0x3c)
  t138 = (v4131 >> 0x20)
  t139 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
  t140 = (v4147 ^ v4100)
  t141 = (v4140 ^ v4118)
  t142 = (v4156 * v4107)
  t143 = (v4163 ^ v4085)
  t144 = (v4174 ^ v4167)
  t145 = (v4194 - v3990)
  t146 = (v4176 | v4149)
  t147 = concat(extract<63:8>(v4100), ((v4237 == 1) ? 0x1 : 0x0))
  t148 = (v4243 ^ v4241)
  t149 = (v4245 * v4241)
  t150 = (v4256 >> 0x3c)
  t151 = (v4267 >> 0x20)
  t152 = (v4269 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
  t153 = (v4276 ^ v4252)
  t154 = (v4363 * v4241)
  t155 = concat(extract<63:8>(v4100), 0x0)
  t156 = (v4370 ^ v4085)
  t157 = concat(0x0, ((v4403 == 1) ? 0x1 : 0x0))
  t158 = (v3330 ^ v4407)
  t159 = (v4409 * v4407)
  t160 = (v4420 >> 0x3c)
  t161 = (v4429 >> 0x20)
  t162 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
  t163 = (v4438 ^ v4416)
  t164 = (v4445 * v4407)
  t165 = (v4452 ^ v4085)
  t166 = (v4463 - v3990)
  t167 = (v4481 + v4473)
  t168 = (v4553 ^ v4549)
  t169 = (v4555 * v4549)
  t170 = (v4566 >> 0x3c)
  t171 = (v4575 >> 0x20)
  t172 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
  t173 = (v4584 ^ v4562)
  t174 = (v4591 * v4549)
  t175 = (v4604 ^ v4602)
  t176 = (v4606 * v4602)
  t177 = (v4617 >> 0x3c)
  t178 = (v4626 >> 0x20)
  t179 = (v4628 >> (zext<64>(extract<7:0>(v4619)) & 0x3f))
  t180 = (v4635 ^ v4613)
  t181 = (v4642 * v4602)
  t182 = (v4649 ^ v4598)
  t183 = (v4662 ^ v4660)
  t184 = (v4664 * v4660)
  t185 = (v4675 >> 0x3c)
  t186 = (v4684 >> 0x20)
  t187 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
  t188 = (v4700 ^ v4653)
  t189 = (v4693 ^ v4671)
  t190 = (v4709 * v4660)
  t191 = (v4716 ^ v4598)
  t192 = (v4727 ^ v4720)
  t193 = (v4785 - v4777)
  t194 = (v4729 | v4702)
  t195 = concat(extract<63:8>(v4720), ((v4804 == 1) ? 0x1 : 0x0))
  t196 = (v4810 ^ v4808)
  t197 = (v4812 * v4808)
  t198 = (v4823 >> 0x3c)
  t199 = (v4832 >> 0x20)
  t200 = (v4834 >> (zext<64>(extract<7:0>(v4825)) & 0x3f))
  t201 = (v4841 ^ v4819)
  t202 = (v4848 * v4808)
  t203 = concat(extract<63:8>(v4720), 0x0)
  t204 = (v4855 ^ v4598)
  t205 = concat(0x0, ((v4888 == 1) ? 0x1 : 0x0))
  t206 = (v4551 ^ v4892)
  t207 = (v4894 * v4892)
  t208 = (v4905 >> 0x3c)
  t209 = (v4914 >> 0x20)
  t210 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
  t211 = (v4923 ^ v4901)
  t212 = (v4930 * v4892)
  t213 = (v4937 ^ v4598)
  t214 = (v4948 - v3990)
  t215 = (v4982 + v4974)
  t216 = (v4777 + v4294)
  t217 = (v5017 + v5009)
  t218 = (v5050 * v5052)
  t219 = (v5058 * v5054)
  t220 = (v5060 + v2834)
  t221 = (v5072 * v5052)
  t222 = (v5078 * v5054)
  t223 = (v5080 + v5074)
  t224 = (v5114 | v3381)
  t225 = (v5137 * v5084)
  t226 = (v5144 + v5064)
  t227 = concat(extract<63:8>(v4720), 0x1)
  t228 = concat(extract<63:8>(v4720), 0xab)
  t229 = (v5392 + v3686)
  t230 = (v5400 * v5410)
  t231 = (v5416 - v5412)
  t232 = (v5418 + v4335)
  t233 = (v5412 + v5444)
  t234 = (v5434 - v5444)
  t235 = -(v5464)
  t236 = (v5474 * v5476)
  t237 = (v5456 - v5478)
  t238 = (v5466 - v5478)
  t239 = (v5512 + v5504)
  t240 = (v5478 + v5448)
  t241 = (v5538 + v5530)
  t242 = (v5571 * v3630)
  t243 = (v5583 + v5390)
  t244 = (v5605 + v5595)
  t245 = (v5585 + v4941)
  t246 = (v5659 + v5651)
  t247 = (v5708 - v5704)
  t248 = (v5710 + v5718)
  t249 = (v5720 * v5476)
  t250 = (v4456 - v5704)
  t251 = (v5734 - v5730)
  t252 = (v5752 + v5742)
  t253 = (v5762 + v5750)
  t254 = (v5778 + v5770)
  t255 = (v5811 * v5410)
  t256 = (v5817 * v5410)
  t257 = (v5823 + v5819)
  t258 = (v5819 - v5833)
  t259 = (v5728 * v5837)
  t260 = (v5837 - v5845)
  t261 = (v5859 + v5849)
  t262 = (v5881 + v5873)
  t263 = (v5903 + v5895)
  t264 = (v5813 + v5694)
  t265 = (v5917 + v5833)
  t266 = (v5925 + v5857)
  t267 = (v5965 + v5957)
  t268 = (v5967 + v5031)
  t269 = zext<?>(v5999)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2247)
  t327 = extract<55:48>(v2247)
  t328 = extract<47:40>(v2247)
  t329 = extract<39:32>(v2247)
  t330 = extract<31:24>(v2247)
  t331 = extract<23:16>(v2247)
  t332 = extract<15:8>(v2247)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2817)
  t355 = extract<55:48>(v2817)
  t356 = extract<47:40>(v2817)
  t357 = extract<39:32>(v2817)
  t358 = extract<31:24>(v2817)
  t359 = extract<23:16>(v2817)
  t360 = extract<15:8>(v2817)
  t361 = extract<63:56>(v2834)
  t362 = extract<55:48>(v2834)
  t363 = extract<47:40>(v2834)
  t364 = extract<39:32>(v2834)
  t365 = extract<31:24>(v2834)
  t366 = extract<23:16>(v2834)
  t367 = extract<15:8>(v2834)
  t368 = (extract<31:0>(v2895) + extract<31:0>(v2886))
  t369 = (v2853 - v2862)
  t370 = (v2879 - v2862)
  t371 = ((extract<31:0>(v2926) + v2902) + zext<?>(v2930))
  t372 = extract<63:56>(v2952)
  t373 = extract<55:48>(v2952)
  t374 = extract<47:40>(v2952)
  t375 = extract<39:32>(v2952)
  t376 = extract<31:24>(v2952)
  t377 = extract<23:16>(v2952)
  t378 = extract<15:8>(v2952)
  t379 = extract<63:56>(v2813)
  t380 = extract<55:48>(v2813)
  t381 = extract<47:40>(v2813)
  t382 = extract<39:32>(v2813)
  t383 = extract<31:24>(v2813)
  t384 = extract<23:16>(v2813)
  t385 = extract<15:8>(v2813)
  t386 = extract<63:56>(v3204)
  t387 = extract<55:48>(v3204)
  t388 = extract<47:40>(v3204)
  t389 = extract<39:32>(v3204)
  t390 = extract<31:24>(v3204)
  t391 = extract<23:16>(v3204)
  t392 = extract<15:8>(v3204)
  t393 = (v3306 - v3313)
  t394 = (((v3244 == 1) ? 0x1 : 0x0) & 0x1)
  t395 = zext<?>(v3376)
  t396 = (extract<31:0>(v3334) & v3377)
  t397 = extract<63:56>(v3381)
  t398 = extract<55:48>(v3381)
  t399 = extract<47:40>(v3381)
  t400 = extract<39:32>(v3381)
  t401 = extract<31:24>(v3380)
  t402 = extract<23:16>(v3380)
  t403 = extract<15:8>(v3380)
  t404 = extract<63:56>(v3630)
  t405 = extract<55:48>(v3630)
  t406 = extract<47:40>(v3630)
  t407 = extract<39:32>(v3630)
  t408 = extract<63:56>(v3650)
  t409 = extract<55:48>(v3650)
  t410 = extract<47:40>(v3650)
  t411 = extract<39:32>(v3650)
  t412 = extract<31:24>(v3650)
  t413 = extract<23:16>(v3650)
  t414 = extract<15:8>(v3650)
  t415 = extract<63:56>(v3667)
  t416 = extract<55:48>(v3667)
  t417 = extract<47:40>(v3667)
  t418 = extract<39:32>(v3667)
  t419 = extract<31:24>(v3667)
  t420 = extract<23:16>(v3667)
  t421 = extract<15:8>(v3667)
  t422 = extract<63:56>(v3686)
  t423 = extract<55:48>(v3686)
  t424 = extract<47:40>(v3686)
  t425 = extract<39:32>(v3686)
  t426 = extract<31:24>(v3686)
  t427 = extract<23:16>(v3686)
  t428 = extract<15:8>(v3686)
  t429 = (v3781 - v3788)
  t430 = (extract<31:0>(v3800) & extract<31:0>(v3728))
  t431 = extract<63:56>(v3803)
  t432 = extract<55:48>(v3803)
  t433 = extract<47:40>(v3803)
  t434 = extract<39:32>(v3803)
  t435 = extract<31:24>(v3802)
  t436 = extract<23:16>(v3802)
  t437 = extract<15:8>(v3802)
  t438 = extract<63:56>(v3874)
  t439 = extract<55:48>(v3874)
  t440 = extract<47:40>(v3874)
  t441 = extract<39:32>(v3874)
  t442 = extract<31:24>(v3874)
  t443 = extract<23:16>(v3874)
  t444 = extract<15:8>(v3874)
  t445 = extract<63:56>(v3330)
  t446 = extract<55:48>(v3330)
  t447 = extract<47:40>(v3330)
  t448 = extract<39:32>(v3330)
  t449 = extract<31:24>(v3330)
  t450 = extract<23:16>(v3330)
  t451 = extract<15:8>(v3330)
  t452 = (v4381 - v4388)
  t453 = (v4866 - v4873)
  t454 = extract<63:56>(v5031)
  t455 = extract<55:48>(v5031)
  t456 = extract<47:40>(v5031)
  t457 = extract<39:32>(v5031)
  t458 = extract<31:24>(v5031)
  t459 = extract<23:16>(v5031)
  t460 = extract<15:8>(v5031)
  t461 = extract<63:56>(v5148)
  t462 = extract<55:48>(v5148)
  t463 = extract<47:40>(v5148)
  t464 = extract<39:32>(v5148)
  t465 = extract<31:24>(v5148)
  t466 = extract<23:16>(v5148)
  t467 = extract<15:8>(v5148)
  t468 = extract<63:56>(v5552)
  t469 = extract<55:48>(v5552)
  t470 = extract<47:40>(v5552)
  t471 = extract<39:32>(v5552)
  t472 = extract<31:24>(v5552)
  t473 = extract<23:16>(v5552)
  t474 = extract<15:8>(v5552)
  t475 = extract<63:56>(v5673)
  t476 = extract<55:48>(v5673)
  t477 = extract<47:40>(v5673)
  t478 = extract<39:32>(v5673)
  t479 = extract<31:24>(v5673)
  t480 = extract<23:16>(v5673)
  t481 = extract<15:8>(v5673)
  t482 = extract<63:56>(v5792)
  t483 = extract<55:48>(v5792)
  t484 = extract<47:40>(v5792)
  t485 = extract<39:32>(v5792)
  t486 = extract<31:24>(v5792)
  t487 = extract<23:16>(v5792)
  t488 = extract<15:8>(v5792)
  t489 = concat(v5682, v5683, v5684, v5685, v5686, v5687, v5688, v5689, v5561, v5562, v5563, v5564, v5565, v5566, v5567, v5568)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18157e3cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181616702: mov rbp, rsp
    rbp = v2791;

    // 0x18161670c: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x181616711: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181616716: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181616725: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2752;

    // 0x181616737: imul r9, rcx
    r9 = t1;

    // 0x18161674c: mov rdx, r9
    rdx = v2834;

    // 0x18161674f: and rdx, rcx
    rdx = t2;

    // 0x181616752: lea rsi, [r9 + rax]
    rsi = t3;

    // 0x181616756: and rsi, rcx
    rsi = t4;

    // 0x181616759: lea rdi, [r9 + rax]
    rdi = t3;

    // 0x18161675d: add rdi, 8
    rdi = t5;

    // 0x181616761: and rdi, rcx
    rdi = t6;

    // 0x181616764: shr rax, 0x22
    rax = t7;

    // 0x181616768: mov rcx, r9
    rcx = v2834;

    // 0x18161676b: shr rcx, 0x22
    rcx = t8;

    // 0x18161676f: add ecx, eax
    rcx = t9;

    // 0x181616776: seta al
    rax = t10;

    // 0x18161677c: adc eax, ecx
    rax = t11;

    // 0x18161677e: shl rax, 0x22
    rax = t12;

    // 0x181616782: or rax, rdi
    rax = t13;

    // 0x181616785: mov rdi, rax
    rdi = v2952;

    // 0x1816167bf: mov r8, r10
    r8 = v2813;

    // 0x1816167c2: mov rsi, r10
    rsi = v2813;

    // 0x1816167c5: xor rsi, rdx
    rsi = t14;

    // 0x1816167c8: imul rsi, rdx
    rsi = t15;

    // 0x1816167cc: mov rcx, rsi
    rcx = v3029;

    // 0x1816167cf: shr rcx, 0x3c
    rcx = t16;

    // 0x1816167d3: mov rax, rsi
    rax = v3029;

    // 0x1816167d6: shr rax, 0x20
    rax = t17;

    // 0x1816167da: shr rax, cl
    rax = t18;

    // 0x1816167dd: xor rax, rsi
    rax = t19;

    // 0x1816167e0: imul rax, rdx
    rax = t20;

    // 0x1816167ee: mov rsi, r10
    rsi = v2813;

    // 0x1816167f1: xor rsi, rdx
    rsi = t21;

    // 0x1816167f4: imul rsi, rdx
    rsi = t22;

    // 0x1816167f8: mov rcx, rsi
    rcx = v3080;

    // 0x1816167fb: shr rcx, 0x3c
    rcx = t23;

    // 0x1816167ff: mov r13, rsi
    r13 = v3080;

    // 0x181616802: shr r13, 0x20
    r13 = t24;

    // 0x181616806: shr r13, cl
    r13 = t25;

    // 0x181616809: xor r13, rsi
    r13 = t26;

    // 0x18161680c: imul r13, rdx
    r13 = t27;

    // 0x181616810: xor rax, r13
    rax = t28;

    // 0x18161681d: mov rsi, r10
    rsi = v2813;

    // 0x181616824: xor rsi, rdx
    rsi = t29;

    // 0x181616827: imul rsi, rdx
    rsi = t30;

    // 0x18161682b: mov rcx, rsi
    rcx = v3149;

    // 0x18161682e: shr rcx, 0x3c
    rcx = t31;

    // 0x181616832: mov r10, rsi
    r10 = v3149;

    // 0x181616835: shr r10, 0x20
    r10 = t32;

    // 0x181616839: shr r10, cl
    r10 = t33;

    // 0x181616846: xor rcx, rax
    rcx = t34;

    // 0x181616849: xor r10, rsi
    r10 = t35;

    // 0x181616853: sub rax, rdi
    rax = t36;

    // 0x181616856: imul rax, r9
    rax = v3196;

    // 0x18161685e: imul r10, rdx
    r10 = t37;

    // 0x181616862: xor r10, r13
    r10 = t38;

    // 0x18161686f: xor rax, r10
    rax = t39;

    // 0x181616872: or rax, rcx
    rax = t40;

    // 0x181616875: sete al
    rax = t41;

    // 0x181616878: and al, r9b
    rax = t42;

    // 0x181616885: mov rsi, r8
    rsi = v3018;

    // 0x181616888: xor rsi, rdx
    rsi = t43;

    // 0x18161688b: imul rsi, rdx
    rsi = t44;

    // 0x18161688f: mov rcx, rsi
    rcx = v3266;

    // 0x181616892: shr rcx, 0x3c
    rcx = t45;

    // 0x181616896: mov r10, rsi
    r10 = v3266;

    // 0x181616899: shr r10, 0x20
    r10 = t46;

    // 0x18161689d: shr r10, cl
    r10 = t47;

    // 0x1816168a0: xor r10, rsi
    r10 = t48;

    // 0x1816168a3: imul r10, rdx
    r10 = t49;

    // 0x1816168a7: xor r10, r13
    r10 = t50;

    // 0x1816168b9: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1816168be: sete dl
    rdx = t51;

    // 0x1816168c1: mov r8, rdx
    r8 = v3332;

    // 0x1816168ce: mov r10, rsi
    r10 = v3330;

    // 0x1816168d1: xor r10, rdx
    r10 = t52;

    // 0x1816168d4: imul r10, rdx
    r10 = t53;

    // 0x1816168d8: mov rcx, r10
    rcx = v3347;

    // 0x1816168db: shr rcx, 0x3c
    rcx = t54;

    // 0x1816168df: mov rbx, r10
    rbx = v3347;

    // 0x1816168e2: shr rbx, 0x20
    rbx = t55;

    // 0x1816168e6: shr rbx, cl
    rbx = t56;

    // 0x1816168e9: movzx eax, al
    rax = t57;

    // 0x1816168ec: and r8d, eax
    r8 = t58;

    // 0x1816168ef: xor rbx, r10
    rbx = t59;

    // 0x1816168f2: imul rbx, rdx
    rbx = t60;

    // 0x181616900: mov r10, rsi
    r10 = v3330;

    // 0x181616903: xor r10, rdx
    r10 = t61;

    // 0x181616906: imul r10, rdx
    r10 = t62;

    // 0x18161690a: mov rcx, r10
    rcx = v3410;

    // 0x18161690d: shr rcx, 0x3c
    rcx = t63;

    // 0x181616911: mov rax, r10
    rax = v3410;

    // 0x181616914: shr rax, 0x20
    rax = t64;

    // 0x181616918: shr rax, cl
    rax = t65;

    // 0x181616925: mov r14, rsi
    r14 = v3330;

    // 0x181616928: xor r14, r11
    r14 = t66;

    // 0x18161692b: imul r14, r11
    r14 = t67;

    // 0x18161692f: mov rcx, r14
    rcx = v3450;

    // 0x181616932: shr rcx, 0x3c
    rcx = t68;

    // 0x181616936: mov r15, r14
    r15 = v3450;

    // 0x181616939: shr r15, 0x20
    r15 = t69;

    // 0x18161693d: shr r15, cl
    r15 = t70;

    // 0x181616940: xor rax, r10
    rax = t71;

    // 0x181616943: imul rax, rdx
    rax = t72;

    // 0x181616947: xor r15, r14
    r15 = t73;

    // 0x18161694a: imul r15, r11
    r15 = t74;

    // 0x18161694e: xor r15, rax
    r15 = t75;

    // 0x18161695b: xor r10, r15
    r10 = t76;

    // 0x181616968: mov r11, rsi
    r11 = v3330;

    // 0x18161696b: xor r11, rdx
    r11 = t77;

    // 0x18161696e: imul r11, rdx
    r11 = t78;

    // 0x181616972: mov rcx, r11
    rcx = v3528;

    // 0x181616975: shr rcx, 0x3c
    rcx = t79;

    // 0x181616979: mov r14, r11
    r14 = v3528;

    // 0x18161697c: shr r14, 0x20
    r14 = t80;

    // 0x181616980: shr r14, cl
    r14 = t81;

    // 0x181616983: xor r14, r11
    r14 = t82;

    // 0x181616986: imul r14, rdx
    r14 = t83;

    // 0x18161698a: xor r14, rax
    r14 = t84;

    // 0x181616997: xor rcx, r14
    rcx = t85;

    // 0x18161699a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2830;

    // 0x1816169a6: mov r11b, byte ptr [rbp - 0x30]
    r11 = t86;

    // 0x1816169aa: or r11b, dl
    r11 = t87;

    // 0x1816169b5: mov r15, r8
    r15 = v3381;

    // 0x1816169bc: or r11, r8
    r11 = v3381;

    // 0x1816169d0: imul rdx, r11
    rdx = t88;

    // 0x1816169e3: add r8, rdx
    r8 = t89;

    // 0x1816169ed: xor rbx, rax
    rbx = t90;

    // 0x181616a01: add rdx, rbx
    rdx = t91;

    // 0x181616a06: or rcx, r10
    rcx = t92;

    // 0x181616a09: sete bl
    rbx = t93;

    // 0x181616a16: mov r11, rsi
    r11 = v3330;

    // 0x181616a19: xor r11, r10
    r11 = t94;

    // 0x181616a1c: imul r11, r10
    r11 = t95;

    // 0x181616a20: mov rcx, r11
    rcx = v3741;

    // 0x181616a23: shr rcx, 0x3c
    rcx = t96;

    // 0x181616a27: mov r14, r11
    r14 = v3741;

    // 0x181616a2a: shr r14, 0x20
    r14 = t97;

    // 0x181616a2e: shr r14, cl
    r14 = t98;

    // 0x181616a31: xor r14, r11
    r14 = t99;

    // 0x181616a34: imul r14, r10
    r14 = t100;

    // 0x181616a38: xor r14, rax
    r14 = t101;

    // 0x181616a4d: sete al
    rax = t102;

    // 0x181616a50: and eax, ebx
    rax = t103;

    // 0x181616a52: mov r8, rax
    r8 = v3803;

    // 0x181616a63: mov r11, qword ptr [rbp - 0x10]
    r11 = v2813;

    // 0x181616a67: xor r11, rax
    r11 = t104;

    // 0x181616a6a: imul r11, rax
    r11 = t105;

    // 0x181616a6e: mov rcx, r11
    rcx = v3834;

    // 0x181616a71: shr rcx, 0x3c
    rcx = t106;

    // 0x181616a75: mov r10, r11
    r10 = v3834;

    // 0x181616a78: shr r10, 0x20
    r10 = t107;

    // 0x181616a7c: shr r10, cl
    r10 = t108;

    // 0x181616a7f: xor r10, r11
    r10 = t109;

    // 0x181616a82: imul r10, rax
    r10 = t110;

    // 0x181616a86: xor r10, r13
    r10 = t111;

    // 0x181616a90: imul rdx, r8
    rdx = t112;

    // 0x181616aa9: sub rax, rdx
    rax = t113;

    // 0x181616aac: imul rax, rcx
    rax = v3918;

    // 0x181616ab0: add rax, rdx
    rax = t114;

    // 0x181616ab3: mov r9, r10
    r9 = v3874;

    // 0x181616ab6: sub r9, rax
    r9 = t115;

    // 0x181616ac3: add r9, rcx
    r9 = t116;

    // 0x181616ac6: imul r9, r15
    r9 = t117;

    // 0x181616ae8: mov r8, rdi
    r8 = v3584;

    // 0x181616aeb: seta dl
    rdx = t118;

    // 0x181616aee: add r9, rax
    r9 = t119;

    // 0x181616afb: mov r11, rsi
    r11 = v3330;

    // 0x181616afe: xor r11, rdi
    r11 = t120;

    // 0x181616b01: imul r11, rdi
    r11 = t121;

    // 0x181616b05: mov rcx, r11
    rcx = v4009;

    // 0x181616b08: shr rcx, 0x3c
    rcx = t122;

    // 0x181616b0c: mov rax, r11
    rax = v4009;

    // 0x181616b0f: shr rax, 0x20
    rax = t123;

    // 0x181616b13: shr rax, cl
    rax = t124;

    // 0x181616b16: xor rax, r11
    rax = t125;

    // 0x181616b23: mov r14, rsi
    r14 = v3330;

    // 0x181616b26: xor r14, rbx
    r14 = t126;

    // 0x181616b29: imul r14, rbx
    r14 = t127;

    // 0x181616b2d: mov rcx, r14
    rcx = v4056;

    // 0x181616b30: shr rcx, 0x3c
    rcx = t128;

    // 0x181616b34: mov r11, r14
    r11 = v4056;

    // 0x181616b37: shr r11, 0x20
    r11 = t129;

    // 0x181616b3b: shr r11, cl
    r11 = t130;

    // 0x181616b3e: imul rax, rdi
    rax = t131;

    // 0x181616b42: xor r11, r14
    r11 = t132;

    // 0x181616b45: imul r11, rbx
    r11 = t133;

    // 0x181616b49: xor r11, rax
    r11 = t134;

    // 0x181616b56: mov rbx, rsi
    rbx = v3330;

    // 0x181616b59: xor rbx, rdi
    rbx = t135;

    // 0x181616b5c: imul rbx, rdi
    rbx = t136;

    // 0x181616b60: mov rcx, rbx
    rcx = v4118;

    // 0x181616b63: shr rcx, 0x3c
    rcx = t137;

    // 0x181616b67: mov r14, rbx
    r14 = v4118;

    // 0x181616b6a: shr r14, 0x20
    r14 = t138;

    // 0x181616b6e: shr r14, cl
    r14 = t139;

    // 0x181616b7b: xor rcx, r11
    rcx = t140;

    // 0x181616b7e: xor r14, rbx
    r14 = t141;

    // 0x181616b81: imul r14, rdi
    r14 = t142;

    // 0x181616b85: xor r14, rax
    r14 = t143;

    // 0x181616b92: xor rdi, r14
    rdi = t144;

    // 0x181616b98: mov r14, r8
    r14 = v3986;

    // 0x181616ba7: sub r10, r9
    r10 = t145;

    // 0x181616bba: or rdi, rcx
    rdi = t146;

    // 0x181616bbd: sete r11b
    r11 = t147;

    // 0x181616bcb: mov r15, rsi
    r15 = v3330;

    // 0x181616bce: xor r15, rbx
    r15 = t148;

    // 0x181616bd1: imul r15, rbx
    r15 = t149;

    // 0x181616bd5: mov rcx, r15
    rcx = v4252;

    // 0x181616bd8: shr rcx, 0x3c
    rcx = t150;

    // 0x181616bdc: mov rdi, r12
    rdi = v2673;

    // 0x181616bdf: mov r12, r15
    r12 = v4252;

    // 0x181616be2: shr r12, 0x20
    r12 = t151;

    // 0x181616be6: shr r12, cl
    r12 = t152;

    // 0x181616bed: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x181616bf4: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2234;

    // 0x181616c1c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3204;

    // 0x181616c20: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2952;

    // 0x181616c28: xor r12, r15
    r12 = t153;

    // 0x181616c2b: imul r12, rbx
    r12 = t154;

    // 0x181616c2f: and r11b, dl
    r11 = t155;

    // 0x181616c32: xor r12, rax
    r12 = t156;

    // 0x181616c44: sete dil
    rdi = t157;

    // 0x181616c52: xor rsi, rdx
    rsi = t158;

    // 0x181616c55: imul rsi, rdx
    rsi = t159;

    // 0x181616c59: mov rcx, rsi
    rcx = v4416;

    // 0x181616c5c: shr rcx, 0x3c
    rcx = t160;

    // 0x181616c60: mov r12, rsi
    r12 = v4416;

    // 0x181616c63: shr r12, 0x20
    r12 = t161;

    // 0x181616c67: shr r12, cl
    r12 = t162;

    // 0x181616c6a: xor r12, rsi
    r12 = t163;

    // 0x181616c6d: imul r12, rdx
    r12 = t164;

    // 0x181616c71: xor r12, rax
    r12 = t165;

    // 0x181616c74: mov rax, r12
    rax = v4456;

    // 0x181616c77: sub rax, r9
    rax = t166;

    // 0x181616c7a: sub rax, r10
    rax = v4465;

    // 0x181616c87: add r10, rax
    r10 = t167;

    // 0x181616ca8: mov r15, r14
    r15 = v4185;

    // 0x181616cbd: mov r14, qword ptr [rbp - 0x10]
    r14 = v2813;

    // 0x181616cc1: mov rsi, r14
    rsi = v4551;

    // 0x181616cc4: xor rsi, rdx
    rsi = t168;

    // 0x181616cc7: imul rsi, rdx
    rsi = t169;

    // 0x181616ccb: mov rcx, rsi
    rcx = v4562;

    // 0x181616cce: shr rcx, 0x3c
    rcx = t170;

    // 0x181616cd2: mov rdi, rsi
    rdi = v4562;

    // 0x181616cd5: shr rdi, 0x20
    rdi = t171;

    // 0x181616cd9: shr rdi, cl
    rdi = t172;

    // 0x181616cdc: xor rdi, rsi
    rdi = t173;

    // 0x181616cdf: imul rdi, rdx
    rdi = t174;

    // 0x181616ced: mov r11, r14
    r11 = v4551;

    // 0x181616cf0: xor r11, rsi
    r11 = t175;

    // 0x181616cf3: imul r11, rsi
    r11 = t176;

    // 0x181616cf7: mov rcx, r11
    rcx = v4613;

    // 0x181616cfa: shr rcx, 0x3c
    rcx = t177;

    // 0x181616cfe: mov rdx, r11
    rdx = v4613;

    // 0x181616d01: shr rdx, 0x20
    rdx = t178;

    // 0x181616d05: shr rdx, cl
    rdx = t179;

    // 0x181616d08: xor rdx, r11
    rdx = t180;

    // 0x181616d0b: imul rdx, rsi
    rdx = t181;

    // 0x181616d0f: xor rdx, rdi
    rdx = t182;

    // 0x181616d1c: mov r11, r14
    r11 = v4551;

    // 0x181616d1f: xor r11, rsi
    r11 = t183;

    // 0x181616d22: imul r11, rsi
    r11 = t184;

    // 0x181616d26: mov rcx, r11
    rcx = v4671;

    // 0x181616d29: shr rcx, 0x3c
    rcx = t185;

    // 0x181616d2d: mov rbx, r11
    rbx = v4671;

    // 0x181616d30: shr rbx, 0x20
    rbx = t186;

    // 0x181616d34: shr rbx, cl
    rbx = t187;

    // 0x181616d41: xor rcx, rdx
    rcx = t188;

    // 0x181616d44: xor rbx, r11
    rbx = t189;

    // 0x181616d47: imul rbx, rsi
    rbx = t190;

    // 0x181616d4b: xor rbx, rdi
    rbx = t191;

    // 0x181616d58: xor r11, rbx
    r11 = t192;

    // 0x181616d6c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4217;

    // 0x181616d70: add rdx, r10
    rdx = v4511;

    // 0x181616d73: add rdx, r9
    rdx = v3990;

    // 0x181616d80: sub r8, rdx
    r8 = t193;

    // 0x181616d87: or r11, rcx
    r11 = t194;

    // 0x181616d8a: sete bl
    rbx = t195;

    // 0x181616d97: mov rax, r14
    rax = v4551;

    // 0x181616d9a: xor rax, r11
    rax = t196;

    // 0x181616d9d: imul rax, r11
    rax = t197;

    // 0x181616da1: mov rcx, rax
    rcx = v4819;

    // 0x181616da4: shr rcx, 0x3c
    rcx = t198;

    // 0x181616da8: mov r15, rax
    r15 = v4819;

    // 0x181616dab: shr r15, 0x20
    r15 = t199;

    // 0x181616daf: shr r15, cl
    r15 = t200;

    // 0x181616db2: xor r15, rax
    r15 = t201;

    // 0x181616db5: imul r15, r11
    r15 = t202;

    // 0x181616db9: and bl, sil
    rbx = t203;

    // 0x181616dbc: xor r15, rdi
    r15 = t204;

    // 0x181616dcf: sete r11b
    r11 = t205;

    // 0x181616ddd: xor r14, rax
    r14 = t206;

    // 0x181616de0: imul r14, rax
    r14 = t207;

    // 0x181616de4: mov rcx, r14
    rcx = v4901;

    // 0x181616de7: shr rcx, 0x3c
    rcx = t208;

    // 0x181616deb: mov r10, r14
    r10 = v4901;

    // 0x181616dee: shr r10, 0x20
    r10 = t209;

    // 0x181616df2: shr r10, cl
    r10 = t210;

    // 0x181616df5: xor r10, r14
    r10 = t211;

    // 0x181616df8: imul r10, rax
    r10 = t212;

    // 0x181616dfc: xor r10, rdi
    r10 = t213;

    // 0x181616dff: mov rax, r10
    rax = v4941;

    // 0x181616e02: sub rax, r9
    rax = t214;

    // 0x181616e05: sub rax, qword ptr [rbp - 0x18]
    rax = v4950;

    // 0x181616e09: sub rax, qword ptr [rbp - 0x78]
    rax = v4958;

    // 0x181616e0d: sub rax, r8
    rax = v4966;

    // 0x181616e1a: add rcx, rax
    rcx = t215;

    // 0x181616e23: add rdx, qword ptr [rbp - 0x50]
    rdx = t216;

    // 0x181616e27: add rdx, r8
    rdx = v5001;

    // 0x181616e34: add r15, rdx
    r15 = t217;

    // 0x181616e3b: add r15, rcx
    r15 = v5019;

    // 0x181616e42: mov rax, qword ptr [rbp - 0x58]
    rax = v3803;

    // 0x181616e46: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2817;

    // 0x181616e4d: imul rax, rsi
    rax = t218;

    // 0x181616e5b: imul rcx, rax
    rcx = t219;

    // 0x181616e5f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t220;

    // 0x181616e70: imul rdx, rsi
    rdx = t221;

    // 0x181616e7e: imul rsi, rax
    rsi = t222;

    // 0x181616e82: add rsi, rdx
    rsi = t223;

    // 0x181616e85: mov rax, r11
    rax = v4994;

    // 0x181616e88: or rax, qword ptr [rbp - 0x28]
    rax = v4754;

    // 0x181616e90: mov r9, qword ptr [rbp - 0x30]
    r9 = v4204;

    // 0x181616e94: or r9, qword ptr [rbp - 0x70]
    r9 = v3903;

    // 0x181616e98: or r9, qword ptr [rbp - 0x68]
    r9 = t224;

    // 0x181616e9c: or r9, rax
    r9 = v5121;

    // 0x181616e9f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4493;

    // 0x181616ea3: or r9, rdx
    r9 = v5128;

    // 0x181616ea6: imul r9, rsi
    r9 = t225;

    // 0x181616eaa: add r9, rcx
    r9 = t226;

    // 0x181616eb7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4322;

    // 0x181616ec1: or rax, rcx
    rax = v5167;

    // 0x181616ec4: mov rcx, rsi
    rcx = v5158;

    // 0x181616eca: mov rsi, r13
    rsi = v4320;

    // 0x181616ed0: mov bl, byte ptr [rbp - 1]
    rbx = t227;

    // 0x181616ed3: or bl, byte ptr [rbp - 2]
    rbx = t228;

    // 0x181616edc: or rbx, rdx
    rbx = v5207;

    // 0x181616edf: imul rsi, rbx
    rsi = v5188;

    // 0x181616ee3: imul rbx, rcx
    rbx = v5178;

    // 0x181616ee7: mov r14, rbx
    r14 = v5225;

    // 0x181616eed: mov r8, rsi
    r8 = v5221;

    // 0x181616f18: add r13, rdx
    r13 = v5271;

    // 0x181616f21: or rdx, r11
    rdx = v4994;

    // 0x181616f27: sbb r13, rsi
    r13 = v5283;

    // 0x181616f2a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4265;

    // 0x181616f40: add rax, r14
    rax = v5231;

    // 0x181616f54: mov r13, rsi
    r13 = v5316;

    // 0x181616f61: mov r15, qword ptr [rbp - 0x50]
    r15 = v4294;

    // 0x181616f68: add rax, qword ptr [rbp - 0x90]
    rax = t229;

    // 0x181616f72: mov r9, qword ptr [rbp - 0x58]
    r9 = v3803;

    // 0x181616f76: imul rax, r9
    rax = t230;

    // 0x181616f84: sub rcx, rax
    rcx = t231;

    // 0x181616f87: add rdx, rcx
    rdx = v5418;

    // 0x181616f8a: add rcx, qword ptr [rbp - 0x60]
    rcx = t232;

    // 0x181616f8e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3903;

    // 0x181616f92: imul rdx, r8
    rdx = v5426;

    // 0x181616f96: add rax, rdx
    rax = t233;

    // 0x181616f99: sub rcx, rdx
    rcx = t234;

    // 0x181616f9c: mov rdx, rax
    rdx = v5448;

    // 0x181616f9f: neg rdx
    rdx = t235;

    // 0x181616fa2: mov rsi, rdx
    rsi = v5466;

    // 0x181616fa5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3381;

    // 0x181616fa9: imul rsi, rbx
    rsi = t236;

    // 0x181616fad: sub rcx, rsi
    rcx = t237;

    // 0x181616fb0: mov r14, qword ptr [rbp - 0x20]
    r14 = v4493;

    // 0x181616fb8: sub rdx, rsi
    rdx = t238;

    // 0x181616fbb: sub rdx, rcx
    rdx = v5496;

    // 0x181616fc8: add rdi, rdx
    rdi = t239;

    // 0x181616fcb: add rsi, rax
    rsi = t240;

    // 0x181616fce: add rsi, rcx
    rsi = v5522;

    // 0x181616fdb: add rax, rsi
    rax = t241;

    // 0x181616fe3: add rax, rdi
    rax = v5540;

    // 0x181616ff7: imul rax, qword ptr [rbp - 0xa8]
    rax = t242;

    // 0x181616fff: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3667;

    // 0x18161700a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3650;

    // 0x181617011: add rsi, r15
    rsi = t243;

    // 0x181617014: mov rcx, rsi
    rcx = v5585;

    // 0x181617017: sub rcx, rdx
    rcx = v5593;

    // 0x18161701a: mov rdi, rdx
    rdi = v5579;

    // 0x181617027: add rdx, rcx
    rdx = t244;

    // 0x18161702f: add rsi, r10
    rsi = t245;

    // 0x181617032: add rax, rdi
    rax = v5573;

    // 0x181617035: sub rsi, rdi
    rsi = v5619;

    // 0x181617038: add rax, rdx
    rax = v5627;

    // 0x18161703b: sub rsi, rdx
    rsi = v5635;

    // 0x181617048: add rcx, rsi
    rcx = t246;

    // 0x18161704f: add rcx, rax
    rcx = v5643;

    // 0x181617063: mov r11, qword ptr [rbp - 0x88]
    r11 = v4307;

    // 0x18161706d: imul rax, r8
    rax = v5696;

    // 0x181617071: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3874;

    // 0x181617078: sub rcx, rax
    rcx = t247;

    // 0x181617085: add rcx, rdx
    rcx = t248;

    // 0x181617088: mov rsi, rbx
    rsi = v5476;

    // 0x18161708b: imul rcx, rbx
    rcx = t249;

    // 0x18161708f: sub r12, rax
    r12 = t250;

    // 0x181617092: sub r12, rcx
    r12 = t251;

    // 0x181617095: mov rdx, rcx
    rdx = v5730;

    // 0x1816170a2: add rcx, r12
    rcx = t252;

    // 0x1816170a8: add rax, rdx
    rax = t253;

    // 0x1816170b5: add rdx, rax
    rdx = t254;

    // 0x1816170bc: add rdx, rcx
    rdx = v5780;

    // 0x1816170d0: imul rax, r9
    rax = t255;

    // 0x1816170de: imul rdx, r9
    rdx = t256;

    // 0x1816170ec: add rcx, rdx
    rcx = t257;

    // 0x1816170ef: imul rcx, r8
    rcx = v5825;

    // 0x1816170f3: sub rdx, rcx
    rdx = t258;

    // 0x1816170f6: imul rsi, rdx
    rsi = t259;

    // 0x1816170fa: sub rdx, rsi
    rdx = t260;

    // 0x1816170fd: mov r9, rsi
    r9 = v5845;

    // 0x18161710a: add rsi, rdx
    rsi = t261;

    // 0x18161710d: imul rsi, qword ptr [rbp - 0x30]
    rsi = 0x0;

    // 0x181617112: sub rdx, rsi
    rdx = v5849;

    // 0x18161711f: add rdi, rdx
    rdi = t262;

    // 0x181617122: imul rdi, r14
    rdi = 0x0;

    // 0x181617126: sub rdx, rdi
    rdx = v5873;

    // 0x181617133: add r8, rdx
    r8 = t263;

    // 0x181617136: imul r8, qword ptr [rbp - 0x10]
    r8 = 0x0;

    // 0x18161713b: add rax, r11
    rax = t264;

    // 0x18161713e: add rax, rcx
    rax = t265;

    // 0x181617141: add rax, r9
    rax = t266;

    // 0x181617144: add rax, rsi
    rax = v5933;

    // 0x181617147: add rax, rdi
    rax = v5941;

    // 0x18161714a: add rax, r8
    rax = v5949;

    // 0x181617157: add rcx, rax
    rcx = t267;

    // 0x18161715a: add rcx, qword ptr [rbp - 0x18]
    rcx = t268;

    // 0x18161715e: mov r12, r13
    r12 = v5386;

    // 0x181617168: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803a834d: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v5792;

    // 0x1803a8355: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t269;

    // 0x1803f784b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1803f7850;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001feebf = t291;
    *(uint8_t*)0x7fff001feebe = t292;
    *(uint8_t*)0x7fff001feebd = t293;
    *(uint8_t*)0x7fff001feebc = t294;
    *(uint8_t*)0x7fff001feebb = t295;
    *(uint8_t*)0x7fff001feeba = t296;
    *(uint8_t*)0x7fff001feeb9 = t297;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t298;
    *(uint8_t*)0x7fff001feec6 = t299;
    *(uint8_t*)0x7fff001feec5 = t300;
    *(uint8_t*)0x7fff001feec4 = t301;
    *(uint8_t*)0x7fff001feec3 = t302;
    *(uint8_t*)0x7fff001feec2 = t303;
    *(uint8_t*)0x7fff001feec1 = t304;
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
    *(uint8_t*)0x7fff001feee7 = t305;
    *(uint8_t*)0x7fff001feee6 = t306;
    *(uint8_t*)0x7fff001feee5 = t307;
    *(uint8_t*)0x7fff001feee4 = t308;
    *(uint8_t*)0x7fff001feee3 = t309;
    *(uint8_t*)0x7fff001feee2 = t310;
    *(uint8_t*)0x7fff001feee1 = t311;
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
    *(uint8_t*)0x7fff001feeff = t312;
    *(uint8_t*)0x7fff001feefe = t313;
    *(uint8_t*)0x7fff001feefd = t314;
    *(uint8_t*)0x7fff001feefc = t315;
    *(uint8_t*)0x7fff001feefb = t316;
    *(uint8_t*)0x7fff001feefa = t317;
    *(uint8_t*)0x7fff001feef9 = t318;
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
    *(uint8_t*)0x7fff001fef0f = t319;
    *(uint8_t*)0x7fff001fef0e = t320;
    *(uint8_t*)0x7fff001fef0d = t321;
    *(uint8_t*)0x7fff001fef0c = t322;
    *(uint8_t*)0x7fff001fef0b = t323;
    *(uint8_t*)0x7fff001fef0a = t324;
    *(uint8_t*)0x7fff001fef09 = t325;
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
    *(uint8_t*)0x7fff001fef37 = t326;
    *(uint8_t*)0x7fff001fef36 = t327;
    *(uint8_t*)0x7fff001fef35 = t328;
    *(uint8_t*)0x7fff001fef34 = t329;
    *(uint8_t*)0x7fff001fef33 = t330;
    *(uint8_t*)0x7fff001fef32 = t331;
    *(uint8_t*)0x7fff001fef31 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef7f = t340;
    *(uint8_t*)0x7fff001fef7e = t341;
    *(uint8_t*)0x7fff001fef7d = t342;
    *(uint8_t*)0x7fff001fef7c = t343;
    *(uint8_t*)0x7fff001fef7b = t344;
    *(uint8_t*)0x7fff001fef7a = t345;
    *(uint8_t*)0x7fff001fef79 = t346;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t347;
    *(uint8_t*)0x7fff001fefbe = t348;
    *(uint8_t*)0x7fff001fefbd = t349;
    *(uint8_t*)0x7fff001fefbc = t350;
    *(uint8_t*)0x7fff001fefbb = t351;
    *(uint8_t*)0x7fff001fefba = t352;
    *(uint8_t*)0x7fff001fefb9 = t353;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803f785a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18157e3de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18157e3e9: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xad35a2d27374f2c66d2e95869da56fb3;

    // 0x18157e3ff: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x181616701: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18161671e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t354;
    *(uint8_t*)0x7fff001fed76 = t355;
    *(uint8_t*)0x7fff001fed75 = t356;
    *(uint8_t*)0x7fff001fed74 = t357;
    *(uint8_t*)0x7fff001fed73 = t358;
    *(uint8_t*)0x7fff001fed72 = t359;
    *(uint8_t*)0x7fff001fed71 = t360;
    *(uint64_t*)0x7fff001fed70 = v2817;

    // 0x18161673b: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t361;
    *(uint8_t*)0x7fff001fed7e = t362;
    *(uint8_t*)0x7fff001fed7d = t363;
    *(uint8_t*)0x7fff001fed7c = t364;
    *(uint8_t*)0x7fff001fed7b = t365;
    *(uint8_t*)0x7fff001fed7a = t366;
    *(uint8_t*)0x7fff001fed79 = t367;
    *(uint64_t*)0x7fff001fed78 = v2834;

    // 0x18161676f: add ecx, eax
    *(bytes<0>*)<sym> = t368;

    // 0x181616773: cmp rdx, rsi
    *(bytes<0>*)<sym> = t369;

    // 0x181616779: cmp rdi, rsi
    *(bytes<0>*)<sym> = t370;

    // 0x18161677c: adc eax, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x181616788: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t372;
    *(uint8_t*)0x7fff001fee16 = t373;
    *(uint8_t*)0x7fff001fee15 = t374;
    *(uint8_t*)0x7fff001fee14 = t375;
    *(uint8_t*)0x7fff001fee13 = t376;
    *(uint8_t*)0x7fff001fee12 = t377;
    *(uint8_t*)0x7fff001fee11 = t378;
    *(uint64_t*)0x7fff001fee10 = v2952;

    // 0x181616796: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x8c;
    *(uint8_t*)0x7fff001fedf6 = 0x9b;
    *(uint8_t*)0x7fff001fedf5 = 0x93;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x32;
    *(uint8_t*)0x7fff001fedf2 = 0xc2;
    *(uint8_t*)0x7fff001fedf1 = 0xed;
    *(uint64_t*)0x7fff001fedf0 = v2830;

    // 0x18161679a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x31305e672a2ffcd9;

    // 0x1816167ae: cmp r8, rax
    *(bytes<0>*)<sym> = 0x31305e672a2ffcda;

    // 0x181616820: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v2813;

    // 0x18161685a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t386;
    *(uint8_t*)0x7fff001fee0e = t387;
    *(uint8_t*)0x7fff001fee0d = t388;
    *(uint8_t*)0x7fff001fee0c = t389;
    *(uint8_t*)0x7fff001fee0b = t390;
    *(uint8_t*)0x7fff001fee0a = t391;
    *(uint8_t*)0x7fff001fee09 = t392;
    *(uint64_t*)0x7fff001fee08 = v3204;

    // 0x1816168b6: cmp r10, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x1816168e9: movzx eax, al
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x1816168ec: and r8d, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1816169a3: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xaa;

    // 0x1816169b8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v3381;

    // 0x1816169bf: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t401;
    *(uint8_t*)0x7fff001fed8a = t402;
    *(uint8_t*)0x7fff001fed89 = t403;
    *(uint64_t*)0x7fff001fed88 = v3630;

    // 0x1816169d4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t408;
    *(uint8_t*)0x7fff001fed86 = t409;
    *(uint8_t*)0x7fff001fed85 = t410;
    *(uint8_t*)0x7fff001fed84 = t411;
    *(uint8_t*)0x7fff001fed83 = t412;
    *(uint8_t*)0x7fff001fed82 = t413;
    *(uint8_t*)0x7fff001fed81 = t414;
    *(uint64_t*)0x7fff001fed80 = v3650;

    // 0x1816169e6: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t415;
    *(uint8_t*)0x7fff001fed96 = t416;
    *(uint8_t*)0x7fff001fed95 = t417;
    *(uint8_t*)0x7fff001fed94 = t418;
    *(uint8_t*)0x7fff001fed93 = t419;
    *(uint8_t*)0x7fff001fed92 = t420;
    *(uint8_t*)0x7fff001fed91 = t421;
    *(uint64_t*)0x7fff001fed90 = v3667;

    // 0x1816169f0: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t422;
    *(uint8_t*)0x7fff001feda6 = t423;
    *(uint8_t*)0x7fff001feda5 = t424;
    *(uint8_t*)0x7fff001feda4 = t425;
    *(uint8_t*)0x7fff001feda3 = t426;
    *(uint8_t*)0x7fff001feda2 = t427;
    *(uint8_t*)0x7fff001feda1 = t428;
    *(uint64_t*)0x7fff001feda0 = v3686;

    // 0x181616a45: cmp r14, rax
    *(bytes<0>*)<sym> = t429;

    // 0x181616a50: and eax, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x181616a55: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v3803;

    // 0x181616a89: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t438;
    *(uint8_t*)0x7fff001fed9e = t439;
    *(uint8_t*)0x7fff001fed9d = t440;
    *(uint8_t*)0x7fff001fed9c = t441;
    *(uint8_t*)0x7fff001fed9b = t442;
    *(uint8_t*)0x7fff001fed9a = t443;
    *(uint8_t*)0x7fff001fed99 = t444;
    *(uint64_t*)0x7fff001fed98 = v3874;

    // 0x181616a9b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3903;

    // 0x181616ad4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf30f4c3f4bb14d19;

    // 0x181616ad7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181616ae5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf30f4c3f4bb14d1a;

    // 0x181616bae: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4204;

    // 0x181616bb6: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4217;

    // 0x181616be9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v4265;

    // 0x181616bf0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x1f;
    *(uint8_t*)0x7fff001fede6 = 0x97;
    *(uint8_t*)0x7fff001fede5 = 0xc1;
    *(uint8_t*)0x7fff001fede4 = 0x35;
    *(uint8_t*)0x7fff001fede3 = 0x43;
    *(uint8_t*)0x7fff001fede2 = 0xaf;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v4294;

    // 0x181616bf8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v4307;

    // 0x181616c0d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4322;

    // 0x181616c18: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x6d;
    *(uint8_t*)0x7fff001fedd6 = 0x2e;
    *(uint8_t*)0x7fff001fedd5 = 0x95;
    *(uint8_t*)0x7fff001fedd4 = 0x86;
    *(uint8_t*)0x7fff001fedd3 = 0x9d;
    *(uint8_t*)0x7fff001fedd2 = 0xa5;
    *(uint8_t*)0x7fff001fedd1 = 0x6f;
    *(uint64_t*)0x7fff001fedd0 = v4335;

    // 0x181616c24: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed6f = t445;
    *(uint8_t*)0x7fff001fed6e = t446;
    *(uint8_t*)0x7fff001fed6d = t447;
    *(uint8_t*)0x7fff001fed6c = t448;
    *(uint8_t*)0x7fff001fed6b = t449;
    *(uint8_t*)0x7fff001fed6a = t450;
    *(uint8_t*)0x7fff001fed69 = t451;
    *(uint64_t*)0x7fff001fed68 = v3330;

    // 0x181616c41: cmp r12, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x181616c90: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4493;

    // 0x181616c98: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4511;

    // 0x181616cab: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd32a846a6f0972c6;

    // 0x181616d60: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x181616d68: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4754;

    // 0x181616dcc: cmp r15, rax
    *(bytes<0>*)<sym> = t453;

    // 0x181616e3e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v5031;

    // 0x181616e8c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5094;

    // 0x181616f2e: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v5031;

    // 0x181616f31: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t461;
    *(uint8_t*)0x7fff001feec6 = t462;
    *(uint8_t*)0x7fff001feec5 = t463;
    *(uint8_t*)0x7fff001feec4 = t464;
    *(uint8_t*)0x7fff001feec3 = t465;
    *(uint8_t*)0x7fff001feec2 = t466;
    *(uint8_t*)0x7fff001feec1 = t467;
    *(uint64_t*)0x7fff001feec0 = v5148;

    // 0x181616f46: mov qword ptr [rsi + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5348;

    // 0x181616f4d: mov qword ptr [rsi + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v5356;

    // 0x181616fe6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t468;
    *(uint8_t*)0x7fff001fefde = t469;
    *(uint8_t*)0x7fff001fefdd = t470;
    *(uint8_t*)0x7fff001fefdc = t471;
    *(uint8_t*)0x7fff001fefdb = t472;
    *(uint8_t*)0x7fff001fefda = t473;
    *(uint8_t*)0x7fff001fefd9 = t474;
    *(uint64_t*)0x7fff001fefd8 = v5552;

    // 0x181617052: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t475;
    *(uint8_t*)0x7fff001fefe6 = t476;
    *(uint8_t*)0x7fff001fefe5 = t477;
    *(uint8_t*)0x7fff001fefe4 = t478;
    *(uint8_t*)0x7fff001fefe3 = t479;
    *(uint8_t*)0x7fff001fefe2 = t480;
    *(uint8_t*)0x7fff001fefe1 = t481;
    *(uint64_t*)0x7fff001fefe0 = v5673;

    // 0x1816170bf: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t482;
    *(uint8_t*)0x7fff001fefee = t483;
    *(uint8_t*)0x7fff001fefed = t484;
    *(uint8_t*)0x7fff001fefec = t485;
    *(uint8_t*)0x7fff001fefeb = t486;
    *(uint8_t*)0x7fff001fefea = t487;
    *(uint8_t*)0x7fff001fefe9 = t488;
    *(uint64_t*)0x7fff001fefe8 = v5792;

    // 0x1803a8355: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t489;
```
