# Devirtualized pseudocode — chain bdll_1803c6531

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c6531` |
| seed | `0x937023e9a8d9563` |
| insns_emulated | `1629` |
| expected_insns | `1568` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c8a8a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1396 |
| raw mem_writes | 2174 |
| stmts after lifting | 3570 |
| constant-only writes before fold | 1829 |
| constant-only writes after fold  | 1829 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 1250 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3334 ^ v3332)
    t2 = (v3338 * v3332)
    t3 = (v3349 >> 0x3c)
    t4 = (v3358 >> 0x20)
    t5 = (v3360 >> (zext<64>(extract<7:0>(v3351)) & 0x3f))
    t6 = (v3376 ^ v3374)
    t7 = (v3378 * v3374)
    t8 = (v3389 >> 0x3c)
    t9 = (v3398 >> 0x20)
   t10 = (v3400 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
   t11 = (v3367 ^ v3345)
   t12 = (v3414 * v3332)
   t13 = (v3407 ^ v3385)
   t14 = (v3425 * v3374)
   t15 = (v3421 ^ v3432)
   t16 = (v3443 + v3436)
   t17 = (v3455 ^ v3453)
   t18 = (v3457 * v3453)
   t19 = (v3468 >> 0x3c)
   t20 = (v3477 >> 0x20)
   t21 = (v3479 >> (zext<64>(extract<7:0>(v3470)) & 0x3f))
   t22 = (v3486 ^ v3464)
   t23 = (v3493 * v3453)
   t24 = (v3500 ^ v3432)
   t25 = (v3511 ^ v3504)
   t26 = (v3522 ^ v3520)
   t27 = (v3535 * v3520)
   t28 = (v3546 >> 0x3c)
   t29 = (v3555 >> 0x20)
   t30 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t31 = (v3564 ^ v3542)
   t32 = (v3571 * v3520)
   t33 = (v3578 ^ v3432)
   t34 = (v3589 ^ v3582)
   t35 = (v3591 | v3513)
   t36 = concat(0x0, ((v3610 == 1) ? 0x1 : 0x0))
   t37 = (v3616 ^ v3614)
   t38 = (v3618 * v3614)
   t39 = (v3629 >> 0x3c)
   t40 = (v3638 >> 0x20)
   t41 = (v3640 >> (zext<64>(extract<7:0>(v3631)) & 0x3f))
   t42 = (v3647 ^ v3625)
   t43 = (v3654 * v3614)
   t44 = (v3661 ^ v3432)
   t45 = concat(0x0, ((v3687 == 1) ? 0x1 : 0x0))
   t46 = (v3695 ^ v3693)
   t47 = (v3697 * v3693)
   t48 = (v3708 >> 0x3c)
   t49 = (v3717 >> 0x20)
   t50 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
   t51 = zext<?>(v3733)
   t52 = (v3734 * v3445)
   t53 = (v3726 ^ v3704)
   t54 = (v3745 * v3693)
   t55 = (v3758 ^ v3756)
   t56 = (v3760 * v3756)
   t57 = (v3771 >> 0x3c)
   t58 = (v3780 >> 0x20)
   t59 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
   t60 = (v3789 ^ v3767)
   t61 = (v3796 * v3756)
   t62 = (v3803 ^ v3752)
   t63 = (v3816 ^ v3814)
   t64 = (v3818 * v3814)
   t65 = (v3829 >> 0x3c)
   t66 = (v3838 >> 0x20)
   t67 = (v3840 >> (zext<64>(extract<7:0>(v3831)) & 0x3f))
   t68 = (v3854 ^ v3807)
   t69 = (v3847 ^ v3825)
   t70 = (v3874 * v3814)
   t71 = (v3881 ^ v3752)
   t72 = (v3892 ^ v3885)
   t73 = (v3932 - v3741)
   t74 = (v3934 + 0x37e43)
   t75 = (v3856 | v3894)
   t76 = concat(extract<63:8>(v2247), ((v3970 == 1) ? 0x1 : 0x0))
   t77 = (v3976 ^ v3974)
   t78 = (v3989 * v3974)
   t79 = (v4000 >> 0x3c)
   t80 = (v4009 >> 0x20)
   t81 = (v4011 >> (zext<64>(extract<7:0>(v4002)) & 0x3f))
   t82 = (v4018 ^ v3996)
   t83 = (v4025 * v3974)
   t84 = (v4032 ^ v3752)
   t85 = (v4050 ^ v4043)
   t86 = concat(0x0, ((v4064 == 1) ? 0x1 : 0x0))
   t87 = (v4083 ^ v4081)
   t88 = (v4085 * v4081)
   t89 = (v4096 >> 0x3c)
   t90 = (v4105 >> 0x20)
   t91 = (v4107 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
   t92 = (v4114 ^ v4092)
   t93 = (v4141 * v4081)
   t94 = (v4148 ^ v3752)
   t95 = (v4152 - v4159)
   t96 = (v4175 + v4167)
   t97 = (v4212 ^ v4210)
   t98 = (v4214 * v4210)
   t99 = (v4225 >> 0x3c)
  t100 = (v4234 >> 0x20)
  t101 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
  t102 = (v4243 ^ v4221)
  t103 = (v4258 * v4210)
  t104 = (v4271 ^ v4269)
  t105 = (v4273 * v4269)
  t106 = (v4284 >> 0x3c)
  t107 = (v4293 >> 0x20)
  t108 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
  t109 = (v4302 ^ v4280)
  t110 = (v4309 * v4269)
  t111 = (v4265 ^ v4316)
  t112 = (v4327 ^ v4320)
  t113 = (v4338 ^ v4336)
  t114 = (v4340 * v4336)
  t115 = (v4351 >> 0x3c)
  t116 = (v4360 >> 0x20)
  t117 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
  t118 = (v4369 ^ v4347)
  t119 = (v4376 * v4336)
  t120 = (v4383 ^ v4316)
  t121 = (v4396 ^ v4394)
  t122 = (v4409 * v4394)
  t123 = (v4420 >> 0x3c)
  t124 = (v4429 >> 0x20)
  t125 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
  t126 = (v4445 ^ v4387)
  t127 = (v4447 | v4329)
  t128 = (v4438 ^ v4416)
  t129 = (v4461 * v4394)
  t130 = (v4468 ^ v4316)
  t131 = (v4479 ^ v4472)
  t132 = (v4497 - v4250)
  t133 = (v4481 | v4454)
  t134 = concat(0x0, ((v4536 == 1) ? 0x1 : 0x0))
  t135 = (v4208 ^ v4540)
  t136 = (v4542 * v4540)
  t137 = (v4553 >> 0x3c)
  t138 = (v4562 >> 0x20)
  t139 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
  t140 = (v4571 ^ v4549)
  t141 = (v4596 * v4540)
  t142 = (v4603 ^ v4316)
  t143 = (v4625 - v4250)
  t144 = (v4656 + v4648)
  t145 = (v4719 ^ v4715)
  t146 = (v4721 * v4715)
  t147 = (v4732 >> 0x3c)
  t148 = (v4741 >> 0x20)
  t149 = (v4743 >> (zext<64>(extract<7:0>(v4734)) & 0x3f))
  t150 = (v4750 ^ v4728)
  t151 = (v4757 * v4715)
  t152 = (v4770 ^ v4768)
  t153 = (v4772 * v4768)
  t154 = (v4783 >> 0x3c)
  t155 = (v4792 >> 0x20)
  t156 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
  t157 = (v4801 ^ v4779)
  t158 = (v4808 * v4768)
  t159 = (v4764 ^ v4815)
  t160 = (v4828 ^ v4826)
  t161 = (v4830 * v4826)
  t162 = (v4841 >> 0x3c)
  t163 = (v4850 >> 0x20)
  t164 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
  t165 = (v4866 ^ v4819)
  t166 = (v4859 ^ v4837)
  t167 = (v4875 * v4826)
  t168 = (v4882 ^ v4815)
  t169 = (v4893 ^ v4886)
  t170 = (v4895 | v4868)
  t171 = (v4911 ^ v4909)
  t172 = (v4913 * v4909)
  t173 = (v4924 >> 0x3c)
  t174 = (v4933 >> 0x20)
  t175 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
  t176 = (v4942 ^ v4920)
  t177 = (v4949 * v4909)
  t178 = (v4956 ^ v4815)
  t179 = (v4967 ^ v4960)
  t180 = (v4995 - v4987)
  t181 = (v4969 | v4902)
  t182 = concat(0x0, ((v5034 == 1) ? 0x1 : 0x0))
  t183 = (v4717 ^ v5217)
  t184 = (v5219 * v5217)
  t185 = (v5230 >> 0x3c)
  t186 = (v5241 >> 0x20)
  t187 = (v5243 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
  t188 = (v5250 ^ v5226)
  t189 = (v5272 * v5217)
  t190 = (v5279 ^ v4815)
  t191 = (v5283 - v4250)
  t192 = (v5322 + v5314)
  t193 = (v4987 + v5036)
  t194 = (v5348 + v5340)
  t195 = (v5523 - v5530)
  t196 = (v5540 + v5532)
  t197 = -(v5564)
  t198 = (v5616 - v5618)
  t199 = (v5640 | v3856)
  t200 = (v5653 - v5168)
  t201 = (v5642 | v3894)
  t202 = concat(extract<63:8>(v5632), ((v5702 == 0) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v5632), (((v5702 == 0) ? 0x1 : 0x0) | 0x1))
  t204 = concat(extract<63:8>(v5632), ((((v5702 == 0) ? 0x1 : 0x0) | 0x1) & 0x91))
  t205 = zext<?>(v5841)
  t206 = (v5844 * v5655)
  t207 = (v5851 + v5168)
  t208 = zext<?>(v6067)
  t209 = -(v6068)
  t210 = (v6249 + v4607)
  t211 = (v6287 + v6279)
  t212 = (v6241 + v3741)
  t213 = (v6465 + v5767)
  t214 = zext<?>(v6581)
  t215 = zext<?>(v6912)
  t216 = zext<?>(v6973)
  t217 = zext<?>(v7034)
  t218 = zext<?>(v7065)
  t219 = zext<?>(v7186)
  t220 = zext<?>(v7277)
  t221 = (v7330 + v7328)
  t222 = (v7351 + v7328)
  t223 = (v7332 + 0x17fffb669)
  t224 = (v7380 + v7372)
  t225 = (v7418 ^ v7416)
  t226 = concat(0x0, (((~(v7452) & ~(v7456)) == 1) ? 0x1 : 0x0))
  t227 = (v7470 - v7420)
  t228 = (v7480 + v7472)
  t229 = (v7482 * v7458)
  t230 = (v7420 + v7414)
  t231 = (v7494 + v7490)
  t232 = (v7521 ^ v7416)
  t233 = (v7530 - v7523)
  t234 = (v7540 + v7532)
  t235 = (v7542 * v7458)
  t236 = (v7523 + v7414)
  t237 = (v7554 + v7550)
  t238 = (v7581 ^ v7416)
  t239 = (v7590 - v7583)
  t240 = (v7600 + v7592)
  t241 = (v7602 * v7458)
  t242 = (v7583 + v7414)
  t243 = (v7614 + v7610)
  t244 = (v7641 ^ v7416)
  t245 = (v7650 - v7643)
  t246 = (v7660 + v7652)
  t247 = (v7662 * v7458)
  t248 = (v7643 + v7414)
  t249 = (v7674 + v7670)
  t250 = (v7701 ^ v7416)
  t251 = (v7710 - v7703)
  t252 = (v7720 + v7712)
  t253 = (v7722 * v7458)
  t254 = (v7703 + v7414)
  t255 = (v7734 + v7730)
  t256 = (v7761 ^ v7416)
  t257 = (v7770 - v7763)
  t258 = (v7780 + v7772)
  t259 = (v7782 * v7458)
  t260 = (v7763 + v7414)
  t261 = (v7794 + v7790)
  t262 = (v7821 ^ v7416)
  t263 = (v7830 - v7823)
  t264 = (v7840 + v7832)
  t265 = (v7842 * v7458)
  t266 = (v7823 + v7414)
  t267 = (v7854 + v7850)
  t268 = (v7881 ^ v7416)
  t269 = (v7462 - v7883)
  t270 = (v7898 + v7890)
  t271 = (v7883 + v7414)
  t272 = (v7900 * v7458)
  t273 = (v7908 + v7916)
  t274 = zext<?>(v8520)
  t275 = zext<?>(v8523)
  t276 = (v8563 * v8524)
  t277 = concat(extract<63:8>(v6497), 0x0)
  t278 = (v8762 - v8769)
  t279 = (v8785 + v8777)
  t280 = concat(0x0, (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0))
  t281 = (v8822 ^ v8820)
  t282 = (v8824 * v8820)
  t283 = (v8835 >> 0x3c)
  t284 = (v8844 >> 0x20)
  t285 = (v8846 >> (zext<64>(extract<7:0>(v8837)) & 0x3f))
  t286 = (v8853 ^ v8831)
  t287 = (v8868 * v8820)
  t288 = (v8881 ^ v8879)
  t289 = (v8883 * v8879)
  t290 = (v8894 >> 0x3c)
  t291 = (v8903 >> 0x20)
  t292 = (v8905 >> (zext<64>(extract<7:0>(v8896)) & 0x3f))
  t293 = (v8912 ^ v8890)
  t294 = (v8919 * v8879)
  t295 = (v8875 ^ v8926)
  t296 = (v8937 ^ v8930)
  t297 = (v8948 ^ v8946)
  t298 = (v8950 * v8946)
  t299 = (v8961 >> 0x3c)
  t300 = (v8970 >> 0x20)
  t301 = (v8972 >> (zext<64>(extract<7:0>(v8963)) & 0x3f))
  t302 = (v8979 ^ v8957)
  t303 = (v8986 * v8946)
  t304 = (v8993 ^ v8926)
  t305 = (v9006 ^ v9004)
  t306 = (v9019 * v9004)
  t307 = (v9030 >> 0x3c)
  t308 = (v9039 >> 0x20)
  t309 = (v9041 >> (zext<64>(extract<7:0>(v9032)) & 0x3f))
  t310 = (v9055 ^ v8997)
  t311 = (v9057 | v8939)
  t312 = (v9048 ^ v9026)
  t313 = (v9071 * v9004)
  t314 = (v9078 ^ v8926)
  t315 = (v9089 ^ v9082)
  t316 = zext<?>(v9098)
  t317 = concat(extract<63:8>(v9099), (extract<7:0>(v7416) & (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0)))
  t318 = (v9108 - v8860)
  t319 = zext<?>(v9119)
  t320 = (v9110 * v9120)
  t321 = (v9091 | v9064)
  t322 = concat(0x0, ((v9149 == 1) ? 0x1 : 0x0))
  t323 = (v8818 ^ v9153)
  t324 = (v9155 * v9153)
  t325 = (v9166 >> 0x3c)
  t326 = (v9175 >> 0x20)
  t327 = (v9177 >> (zext<64>(extract<7:0>(v9168)) & 0x3f))
  t328 = zext<?>(v9191)
  t329 = (v9184 ^ v9162)
  t330 = (v9210 * v9153)
  t331 = (v9217 ^ v8926)
  t332 = (v9239 - v8860)
  t333 = (v9241 - v9133)
  t334 = (v9270 + v9262)
  t335 = (v9272 * v9192)
  t336 = concat(0x0, (((~(v9295) & ~(v9299)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v9590)
  t338 = concat(extract<63:8>(v9591), (extract<7:0>(v9301) & (((~(v9295) & ~(v9299)) == 1) ? 0x1 : 0x0)))
  t339 = (v9133 + v9280)
  t340 = (v9600 + v9249)
  t341 = (v9610 - v9602)
  t342 = zext<?>(v9621)
  t343 = (v9612 * v9622)
  t344 = concat(v6593, v6594, v6595, v6596, v6597, v6598, v6599, v6600)
  t345 = (v9900 - v8860)
  t346 = (v9907 - v9133)
  t347 = (v9915 - v9280)
  t348 = (v9923 - v9635)
  t349 = (v9939 + v9931)
  t350 = (v9602 + v9653)
  t351 = (v9949 + v9635)
  t352 = (v9965 + v9957)
  t353 = (v10041 | v10043)
  t354 = (v10063 | v10045)
  t355 = (v10099 * v10109)
  t356 = (v10136 ^ v10138)
  t357 = (v10140 - v10147)
  t358 = (v10157 + v10149)
  t359 = (v10159 * v10109)
  t360 = (v10167 + v10147)
  t361 = (v10179 - v10181)
  t362 = (v10183 * v10109)
  t363 = (v10191 + v10181)
  t364 = (v10214 ^ v10138)
  t365 = (v10223 + v10216)
  t366 = (v10233 - v10235)
  t367 = (v10237 * v10109)
  t368 = (v10245 + v10235)
  t369 = zext<?>(v10266)
  t370 = concat(extract<63:8>(v10267), ~(extract<7:0>(v10138)))
  t371 = (v10281 | v10039)
  t372 = (v10297 | v10043)
  t373 = concat(extract<63:8>(v10109), ((v7431 == 1) ? 0x1 : 0x0))
  t374 = concat(extract<63:8>(v10267), (~(extract<7:0>(v10138)) | ((v7431 == 1) ? 0x1 : 0x0)))
  t375 = concat(extract<63:8>(v10249), 0x1)
  t376 = concat(extract<63:8>(v10249), (0x1 | ((v7431 == 1) ? 0x1 : 0x0)))
  t377 = concat(extract<63:8>(v10249), ((0x1 | ((v7431 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v10138)) | ((v7431 == 1) ? 0x1 : 0x0))))
  t378 = zext<?>(v10459)
  t379 = (v10460 | v10299)
  t380 = (v10462 * v10273)
  t381 = (v10290 | v10502)
  t382 = (v10504 | v10511)
  t383 = (v10689 * v10513)
  t384 = (v10750 * v10109)
  t385 = (v10781 ^ v10783)
  t386 = (v10800 + v10792)
  t387 = (v10802 * v10810)
  t388 = (v10835 ^ v10783)
  t389 = (v10846 + v10844)
  t390 = (v10856 + v10848)
  t391 = (v10848 - v10837)
  t392 = (v10874 + v10866)
  t393 = (v10876 * v9120)
  t394 = (v10866 + v9221)
  t395 = (v10888 - v10884)
  t396 = (v10904 + v10896)
  t397 = (v10906 * v10511)
  t398 = (v10884 + v10837)
  t399 = (v10926 + v10918)
  t400 = (v10928 + v10914)
  t401 = (v10974 * v10502)
  t402 = (v10976 * v10982)
  t403 = (v10988 + v10984)
  t404 = (v10990 * v10810)
  t405 = (v10984 - v10998)
  t406 = (v11010 + v11002)
  t407 = (v11012 * v9622)
  t408 = (v11002 - v11020)
  t409 = (v11034 + v11032)
  t410 = (v10978 + v10844)
  t411 = (v11048 + v10998)
  t412 = (v11056 + v11020)
  t413 = (v11080 + v11072)
  t414 = (v11082 + v10385)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2050)
  t423 = extract<55:48>(v2050)
  t424 = extract<47:40>(v2050)
  t425 = extract<39:32>(v2050)
  t426 = extract<31:24>(v2050)
  t427 = extract<23:16>(v2050)
  t428 = extract<15:8>(v2050)
  t429 = extract<63:56>(v2056)
  t430 = extract<55:48>(v2056)
  t431 = extract<47:40>(v2056)
  t432 = extract<39:32>(v2056)
  t433 = extract<31:24>(v2056)
  t434 = extract<23:16>(v2056)
  t435 = extract<15:8>(v2056)
  t436 = extract<63:56>(v2048)
  t437 = extract<55:48>(v2048)
  t438 = extract<47:40>(v2048)
  t439 = extract<39:32>(v2048)
  t440 = extract<31:24>(v2048)
  t441 = extract<23:16>(v2048)
  t442 = extract<15:8>(v2048)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v2055)
  t451 = extract<55:48>(v2055)
  t452 = extract<47:40>(v2055)
  t453 = extract<39:32>(v2055)
  t454 = extract<31:24>(v2055)
  t455 = extract<23:16>(v2055)
  t456 = extract<15:8>(v2055)
  t457 = extract<63:56>(v2054)
  t458 = extract<55:48>(v2054)
  t459 = extract<47:40>(v2054)
  t460 = extract<39:32>(v2054)
  t461 = extract<31:24>(v2054)
  t462 = extract<23:16>(v2054)
  t463 = extract<15:8>(v2054)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2247)
  t472 = extract<55:48>(v2247)
  t473 = extract<47:40>(v2247)
  t474 = extract<39:32>(v2247)
  t475 = extract<31:24>(v2247)
  t476 = extract<23:16>(v2247)
  t477 = extract<15:8>(v2247)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2057)
  t493 = extract<55:48>(v2057)
  t494 = extract<47:40>(v2057)
  t495 = extract<39:32>(v2057)
  t496 = extract<31:24>(v2057)
  t497 = extract<23:16>(v2057)
  t498 = extract<15:8>(v2057)
  t499 = extract<63:56>(v3336)
  t500 = extract<55:48>(v3336)
  t501 = extract<47:40>(v3336)
  t502 = extract<39:32>(v3336)
  t503 = extract<31:24>(v3336)
  t504 = extract<23:16>(v3336)
  t505 = extract<15:8>(v3336)
  t506 = (v3665 - v3672)
  t507 = (extract<31:0>(v3689) & extract<31:0>(v3612))
  t508 = extract<63:56>(v3856)
  t509 = extract<55:48>(v3856)
  t510 = extract<47:40>(v3856)
  t511 = extract<39:32>(v3856)
  t512 = extract<31:24>(v3856)
  t513 = extract<23:16>(v3856)
  t514 = extract<15:8>(v3856)
  t515 = extract<63:56>(v3894)
  t516 = extract<55:48>(v3894)
  t517 = extract<47:40>(v3894)
  t518 = extract<39:32>(v3894)
  t519 = extract<31:24>(v3894)
  t520 = extract<23:16>(v3894)
  t521 = extract<15:8>(v3894)
  t522 = extract<63:56>(v3741)
  t523 = extract<55:48>(v3741)
  t524 = extract<47:40>(v3741)
  t525 = extract<39:32>(v3741)
  t526 = extract<31:24>(v3741)
  t527 = extract<23:16>(v3741)
  t528 = extract<15:8>(v3741)
  t529 = extract<63:56>(v3691)
  t530 = extract<55:48>(v3691)
  t531 = extract<47:40>(v3691)
  t532 = extract<39:32>(v3691)
  t533 = extract<31:24>(v3691)
  t534 = extract<23:16>(v3691)
  t535 = extract<15:8>(v3691)
  t536 = extract<63:56>(v4059)
  t537 = extract<55:48>(v4059)
  t538 = extract<47:40>(v4059)
  t539 = extract<39:32>(v4059)
  t540 = extract<31:24>(v4059)
  t541 = extract<23:16>(v4059)
  t542 = extract<15:8>(v4059)
  t543 = extract<63:56>(v4208)
  t544 = extract<55:48>(v4208)
  t545 = extract<47:40>(v4208)
  t546 = extract<39:32>(v4208)
  t547 = extract<31:24>(v4208)
  t548 = extract<23:16>(v4208)
  t549 = extract<15:8>(v4208)
  t550 = extract<63:56>(v4607)
  t551 = extract<55:48>(v4607)
  t552 = extract<47:40>(v4607)
  t553 = extract<39:32>(v4607)
  t554 = extract<31:24>(v4607)
  t555 = extract<23:16>(v4607)
  t556 = extract<15:8>(v4607)
  t557 = extract<63:56>(v4250)
  t558 = extract<55:48>(v4250)
  t559 = extract<47:40>(v4250)
  t560 = extract<39:32>(v4250)
  t561 = extract<31:24>(v4250)
  t562 = extract<23:16>(v4250)
  t563 = extract<15:8>(v4250)
  t564 = extract<63:56>(v5064)
  t565 = extract<55:48>(v5064)
  t566 = extract<47:40>(v5064)
  t567 = extract<39:32>(v5064)
  t568 = extract<31:24>(v5064)
  t569 = extract<23:16>(v5064)
  t570 = extract<15:8>(v5064)
  t571 = extract<63:56>(v5077)
  t572 = extract<55:48>(v5077)
  t573 = extract<47:40>(v5077)
  t574 = extract<39:32>(v5077)
  t575 = extract<31:24>(v5077)
  t576 = extract<23:16>(v5077)
  t577 = extract<15:8>(v5077)
  t578 = extract<63:56>(v5090)
  t579 = extract<55:48>(v5090)
  t580 = extract<47:40>(v5090)
  t581 = extract<39:32>(v5090)
  t582 = extract<31:24>(v5090)
  t583 = extract<23:16>(v5090)
  t584 = extract<15:8>(v5090)
  t585 = extract<63:56>(v5103)
  t586 = extract<55:48>(v5103)
  t587 = extract<47:40>(v5103)
  t588 = extract<39:32>(v5103)
  t589 = extract<31:24>(v5103)
  t590 = extract<23:16>(v5103)
  t591 = extract<15:8>(v5103)
  t592 = extract<63:56>(v5129)
  t593 = extract<55:48>(v5129)
  t594 = extract<47:40>(v5129)
  t595 = extract<39:32>(v5129)
  t596 = extract<31:24>(v5129)
  t597 = extract<23:16>(v5129)
  t598 = extract<15:8>(v5129)
  t599 = extract<63:56>(v5142)
  t600 = extract<55:48>(v5142)
  t601 = extract<47:40>(v5142)
  t602 = extract<39:32>(v5142)
  t603 = extract<31:24>(v5142)
  t604 = extract<23:16>(v5142)
  t605 = extract<15:8>(v5142)
  t606 = extract<63:56>(v5375)
  t607 = extract<55:48>(v5375)
  t608 = extract<47:40>(v5375)
  t609 = extract<39:32>(v5375)
  t610 = extract<31:24>(v5375)
  t611 = extract<23:16>(v5375)
  t612 = extract<15:8>(v5375)
  t613 = extract<63:56>(v5767)
  t614 = extract<55:48>(v5767)
  t615 = extract<47:40>(v5767)
  t616 = extract<39:32>(v5767)
  t617 = extract<31:24>(v5767)
  t618 = extract<23:16>(v5767)
  t619 = extract<15:8>(v5767)
  t620 = extract<63:56>(v5554)
  t621 = extract<55:48>(v5554)
  t622 = extract<47:40>(v5554)
  t623 = extract<39:32>(v5554)
  t624 = extract<31:24>(v5554)
  t625 = extract<23:16>(v5554)
  t626 = extract<15:8>(v5554)
  t627 = extract<63:56>(v5589)
  t628 = extract<55:48>(v5589)
  t629 = extract<47:40>(v5589)
  t630 = extract<39:32>(v5589)
  t631 = extract<31:24>(v5589)
  t632 = extract<23:16>(v5589)
  t633 = extract<15:8>(v5589)
  t634 = extract<63:56>(v5632)
  t635 = extract<55:48>(v5632)
  t636 = extract<47:40>(v5632)
  t637 = extract<39:32>(v5632)
  t638 = extract<31:24>(v5632)
  t639 = extract<23:16>(v5632)
  t640 = extract<15:8>(v5632)
  t641 = ((((v5702 == 0) ? 0x1 : 0x0) | 0x1) & 0x91)
  t642 = zext<?>(v5840)
  t643 = extract<63:56>(v5855)
  t644 = extract<55:48>(v5855)
  t645 = extract<47:40>(v5855)
  t646 = extract<39:32>(v5855)
  t647 = extract<31:24>(v5855)
  t648 = extract<23:16>(v5855)
  t649 = extract<15:8>(v5855)
  t650 = extract<31:0>(v6065)
  t651 = extract<63:56>(v6084)
  t652 = extract<55:48>(v6084)
  t653 = extract<47:40>(v6084)
  t654 = extract<39:32>(v6084)
  t655 = extract<31:24>(v6065)
  t656 = extract<23:16>(v6065)
  t657 = extract<15:8>(v6065)
  t658 = extract<63:56>(v6338)
  t659 = extract<55:48>(v6338)
  t660 = extract<47:40>(v6338)
  t661 = extract<39:32>(v6338)
  t662 = extract<31:24>(v6338)
  t663 = extract<23:16>(v6338)
  t664 = extract<15:8>(v6338)
  t665 = concat(v6154, v6155, v6156, v6157, v6158, v6159, v6160, v6161, v6093, v6094, v6095, v6096, v6097, v6098, v6099, v6100)
  t666 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t667 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v5864, v5865, v5866, v5867, v5868, v5869, v5870, v5871)
  t668 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5814, v5815, v5816, v5817, v5818, v5819, v5820, v5821)
  t669 = concat(v5803, v5804, v5805, v5806, v5807, v5808, v5809, v5810, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t670 = concat(v5792, v5793, v5794, v5795, v5796, v5797, v5798, v5799, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t671 = concat(v5781, v5782, v5783, v5784, v5785, v5786, v5787, v5788, v5770, v5771, v5772, v5773, v5774, v5775, v5776, v5777)
  t672 = extract<63:56>(v7332)
  t673 = extract<55:48>(v7332)
  t674 = extract<47:40>(v7332)
  t675 = extract<39:32>(v7332)
  t676 = extract<31:24>(v7332)
  t677 = extract<23:16>(v7332)
  t678 = extract<15:8>(v7332)
  t679 = extract<63:56>(v7353)
  t680 = extract<55:48>(v7353)
  t681 = extract<47:40>(v7353)
  t682 = extract<39:32>(v7353)
  t683 = extract<31:24>(v7353)
  t684 = extract<23:16>(v7353)
  t685 = extract<15:8>(v7353)
  t686 = extract<63:56>(v6491)
  t687 = extract<55:48>(v6491)
  t688 = extract<47:40>(v6491)
  t689 = extract<39:32>(v6491)
  t690 = extract<31:24>(v6491)
  t691 = extract<23:16>(v6491)
  t692 = extract<15:8>(v6491)
  t693 = (v7416 - v7427)
  t694 = ((v7431 == 1) ? 0x1 : 0x0)
  t695 = (v7416 - v7441)
  t696 = extract<63:56>(v7502)
  t697 = extract<55:48>(v7502)
  t698 = extract<47:40>(v7502)
  t699 = extract<39:32>(v7502)
  t700 = extract<31:24>(v7502)
  t701 = extract<23:16>(v7502)
  t702 = extract<15:8>(v7502)
  t703 = extract<63:56>(v7562)
  t704 = extract<55:48>(v7562)
  t705 = extract<47:40>(v7562)
  t706 = extract<39:32>(v7562)
  t707 = extract<31:24>(v7562)
  t708 = extract<23:16>(v7562)
  t709 = extract<15:8>(v7562)
  t710 = extract<63:56>(v7622)
  t711 = extract<55:48>(v7622)
  t712 = extract<47:40>(v7622)
  t713 = extract<39:32>(v7622)
  t714 = extract<31:24>(v7622)
  t715 = extract<23:16>(v7622)
  t716 = extract<15:8>(v7622)
  t717 = extract<63:56>(v7682)
  t718 = extract<55:48>(v7682)
  t719 = extract<47:40>(v7682)
  t720 = extract<39:32>(v7682)
  t721 = extract<31:24>(v7682)
  t722 = extract<23:16>(v7682)
  t723 = extract<15:8>(v7682)
  t724 = extract<63:56>(v7742)
  t725 = extract<55:48>(v7742)
  t726 = extract<47:40>(v7742)
  t727 = extract<39:32>(v7742)
  t728 = extract<31:24>(v7742)
  t729 = extract<23:16>(v7742)
  t730 = extract<15:8>(v7742)
  t731 = extract<63:56>(v7802)
  t732 = extract<55:48>(v7802)
  t733 = extract<47:40>(v7802)
  t734 = extract<39:32>(v7802)
  t735 = extract<31:24>(v7802)
  t736 = extract<23:16>(v7802)
  t737 = extract<15:8>(v7802)
  t738 = extract<63:56>(v7862)
  t739 = extract<55:48>(v7862)
  t740 = extract<47:40>(v7862)
  t741 = extract<39:32>(v7862)
  t742 = extract<31:24>(v7862)
  t743 = extract<23:16>(v7862)
  t744 = extract<15:8>(v7862)
  t745 = extract<63:56>(v7920)
  t746 = extract<55:48>(v7920)
  t747 = extract<47:40>(v7920)
  t748 = extract<39:32>(v7920)
  t749 = extract<31:24>(v7920)
  t750 = extract<23:16>(v7920)
  t751 = extract<15:8>(v7920)
  t752 = extract<31:0>(v7416)
  t753 = (v8520 & extract<31:0>(v7458))
  t754 = extract<63:56>(v8524)
  t755 = extract<55:48>(v8524)
  t756 = extract<47:40>(v8524)
  t757 = extract<39:32>(v8524)
  t758 = extract<31:24>(v8523)
  t759 = extract<23:16>(v8523)
  t760 = extract<15:8>(v8523)
  t761 = (v7416 - v8799)
  t762 = extract<63:56>(v8818)
  t763 = extract<55:48>(v8818)
  t764 = extract<47:40>(v8818)
  t765 = extract<39:32>(v8818)
  t766 = extract<31:24>(v8818)
  t767 = extract<23:16>(v8818)
  t768 = extract<15:8>(v8818)
  t769 = (extract<7:0>(v7416) & (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0))
  t770 = zext<?>(v9118)
  t771 = extract<63:56>(v9120)
  t772 = extract<55:48>(v9120)
  t773 = extract<47:40>(v9120)
  t774 = extract<39:32>(v9120)
  t775 = extract<31:24>(v9119)
  t776 = extract<23:16>(v9119)
  t777 = extract<15:8>(v9119)
  t778 = (extract<31:0>(v8816) & extract<31:0>(v9151))
  t779 = extract<63:56>(v9192)
  t780 = extract<55:48>(v9192)
  t781 = extract<47:40>(v9192)
  t782 = extract<39:32>(v9192)
  t783 = extract<31:24>(v9191)
  t784 = extract<23:16>(v9191)
  t785 = extract<15:8>(v9191)
  t786 = extract<63:56>(v9221)
  t787 = extract<55:48>(v9221)
  t788 = extract<47:40>(v9221)
  t789 = extract<39:32>(v9221)
  t790 = extract<31:24>(v9221)
  t791 = extract<23:16>(v9221)
  t792 = extract<15:8>(v9221)
  t793 = extract<63:56>(v8860)
  t794 = extract<55:48>(v8860)
  t795 = extract<47:40>(v8860)
  t796 = extract<39:32>(v8860)
  t797 = extract<31:24>(v8860)
  t798 = extract<23:16>(v8860)
  t799 = extract<15:8>(v8860)
  t800 = (v7416 - v9284)
  t801 = extract<63:56>(v7416)
  t802 = extract<55:48>(v7416)
  t803 = extract<47:40>(v7416)
  t804 = extract<39:32>(v7416)
  t805 = extract<31:24>(v7416)
  t806 = extract<23:16>(v7416)
  t807 = extract<15:8>(v7416)
  t808 = extract<31:0>(v9301)
  t809 = (extract<7:0>(v9301) & (((~(v9295) & ~(v9299)) == 1) ? 0x1 : 0x0))
  t810 = zext<?>(v9620)
  t811 = extract<63:56>(v9622)
  t812 = extract<55:48>(v9622)
  t813 = extract<47:40>(v9622)
  t814 = extract<39:32>(v9622)
  t815 = extract<31:24>(v9621)
  t816 = extract<23:16>(v9621)
  t817 = extract<15:8>(v9621)
  t818 = extract<63:56>(v9653)
  t819 = extract<55:48>(v9653)
  t820 = extract<47:40>(v9653)
  t821 = extract<39:32>(v9653)
  t822 = extract<31:24>(v9653)
  t823 = extract<23:16>(v9653)
  t824 = extract<15:8>(v9653)
  t825 = extract<63:56>(v9681)
  t826 = extract<55:48>(v9681)
  t827 = extract<47:40>(v9681)
  t828 = extract<39:32>(v9681)
  t829 = extract<31:24>(v9681)
  t830 = extract<23:16>(v9681)
  t831 = extract<15:8>(v9681)
  t832 = extract<63:56>(v9694)
  t833 = extract<55:48>(v9694)
  t834 = extract<47:40>(v9694)
  t835 = extract<39:32>(v9694)
  t836 = extract<31:24>(v9694)
  t837 = extract<23:16>(v9694)
  t838 = extract<15:8>(v9694)
  t839 = extract<63:56>(v9707)
  t840 = extract<55:48>(v9707)
  t841 = extract<47:40>(v9707)
  t842 = extract<39:32>(v9707)
  t843 = extract<31:24>(v9707)
  t844 = extract<23:16>(v9707)
  t845 = extract<15:8>(v9707)
  t846 = extract<63:56>(v9992)
  t847 = extract<55:48>(v9992)
  t848 = extract<47:40>(v9992)
  t849 = extract<39:32>(v9992)
  t850 = extract<31:24>(v9992)
  t851 = extract<23:16>(v9992)
  t852 = extract<15:8>(v9992)
  t853 = extract<63:56>(v10013)
  t854 = extract<55:48>(v10013)
  t855 = extract<47:40>(v10013)
  t856 = extract<39:32>(v10013)
  t857 = extract<63:56>(v10045)
  t858 = extract<55:48>(v10045)
  t859 = extract<47:40>(v10045)
  t860 = extract<39:32>(v10045)
  t861 = extract<31:24>(v10045)
  t862 = extract<23:16>(v10045)
  t863 = extract<15:8>(v10045)
  t864 = extract<63:56>(v10065)
  t865 = extract<55:48>(v10065)
  t866 = extract<47:40>(v10065)
  t867 = extract<39:32>(v10065)
  t868 = extract<31:24>(v10065)
  t869 = extract<23:16>(v10065)
  t870 = extract<15:8>(v10065)
  t871 = extract<63:56>(v10109)
  t872 = extract<55:48>(v10109)
  t873 = extract<47:40>(v10109)
  t874 = extract<39:32>(v10109)
  t875 = extract<31:0>(v10138)
  t876 = extract<63:56>(v10385)
  t877 = extract<55:48>(v10385)
  t878 = extract<47:40>(v10385)
  t879 = extract<39:32>(v10385)
  t880 = extract<31:24>(v10385)
  t881 = extract<23:16>(v10385)
  t882 = extract<15:8>(v10385)
  t883 = extract<63:56>(v10128)
  t884 = extract<55:48>(v10128)
  t885 = extract<47:40>(v10128)
  t886 = extract<39:32>(v10128)
  t887 = extract<31:24>(v10128)
  t888 = extract<23:16>(v10128)
  t889 = extract<15:8>(v10128)
  t890 = extract<63:56>(v10171)
  t891 = extract<55:48>(v10171)
  t892 = extract<47:40>(v10171)
  t893 = extract<39:32>(v10171)
  t894 = extract<31:24>(v10171)
  t895 = extract<23:16>(v10171)
  t896 = extract<15:8>(v10171)
  t897 = extract<63:56>(v10206)
  t898 = extract<55:48>(v10206)
  t899 = extract<47:40>(v10206)
  t900 = extract<39:32>(v10206)
  t901 = extract<31:24>(v10206)
  t902 = extract<23:16>(v10206)
  t903 = extract<15:8>(v10206)
  t904 = extract<63:56>(v10249)
  t905 = extract<55:48>(v10249)
  t906 = extract<47:40>(v10249)
  t907 = extract<39:32>(v10249)
  t908 = extract<31:24>(v10249)
  t909 = extract<23:16>(v10249)
  t910 = extract<15:8>(v10249)
  t911 = ((0x1 | ((v7431 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v10138)) | ((v7431 == 1) ? 0x1 : 0x0)))
  t912 = zext<?>(v10458)
  t913 = extract<63:56>(v10473)
  t914 = extract<55:48>(v10473)
  t915 = extract<47:40>(v10473)
  t916 = extract<39:32>(v10473)
  t917 = extract<31:24>(v10473)
  t918 = extract<23:16>(v10473)
  t919 = extract<15:8>(v10473)
  t920 = extract<63:56>(v10701)
  t921 = extract<55:48>(v10701)
  t922 = extract<47:40>(v10701)
  t923 = extract<39:32>(v10701)
  t924 = extract<31:24>(v10701)
  t925 = extract<23:16>(v10701)
  t926 = extract<15:8>(v10701)
  t927 = extract<63:56>(v10762)
  t928 = extract<55:48>(v10762)
  t929 = extract<47:40>(v10762)
  t930 = extract<39:32>(v10762)
  t931 = extract<31:24>(v10762)
  t932 = extract<23:16>(v10762)
  t933 = extract<15:8>(v10762)
  t934 = extract<63:56>(v10816)
  t935 = extract<55:48>(v10816)
  t936 = extract<47:40>(v10816)
  t937 = extract<39:32>(v10816)
  t938 = extract<31:24>(v10816)
  t939 = extract<23:16>(v10816)
  t940 = extract<15:8>(v10816)
  t941 = extract<63:56>(v10936)
  t942 = extract<55:48>(v10936)
  t943 = extract<47:40>(v10936)
  t944 = extract<39:32>(v10936)
  t945 = extract<31:24>(v10936)
  t946 = extract<23:16>(v10936)
  t947 = extract<15:8>(v10936)
  t948 = extract<63:56>(v10955)
  t949 = extract<55:48>(v10955)
  t950 = extract<47:40>(v10955)
  t951 = extract<39:32>(v10955)
  t952 = extract<31:24>(v10955)
  t953 = extract<23:16>(v10955)
  t954 = extract<15:8>(v10955)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816c0abe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18121e980: mov rbp, rsp
    rbp = v2783;

    // 0x18121e98a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18121e992: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18121e9d4: mov rsi, rcx
    rsi = v2853;

    // 0x18121e9ee: add r8, rdi
    r8 = v2885;

    // 0x18121ea02: mov rsi, rcx
    rsi = v2853;

    // 0x18121ea1c: add r8, rdi
    r8 = v2945;

    // 0x18121ea30: mov rsi, rcx
    rsi = v2853;

    // 0x18121ea4a: add r8, rdi
    r8 = v3005;

    // 0x18121ea5e: mov rsi, rcx
    rsi = v2853;

    // 0x18121ea78: add r8, rdi
    r8 = v3065;

    // 0x18121ea8c: mov rsi, rcx
    rsi = v2853;

    // 0x18121eaa6: add r8, rdi
    r8 = v3125;

    // 0x18121eaba: mov rsi, rcx
    rsi = v2853;

    // 0x18121ead4: add r8, rdi
    r8 = v3185;

    // 0x18121eaeb: mov rsi, rcx
    rsi = v2853;

    // 0x18121eb05: add r8, rdi
    r8 = v3245;

    // 0x18121eb33: add rdi, rsi
    rdi = v3299;

    // 0x18121eb3d: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18121eb4f: mov r8, rax
    r8 = v3330;

    // 0x18121eb52: mov r11, rax
    r11 = v3330;

    // 0x18121eb55: xor r8, rsi
    r8 = t1;

    // 0x18121eb58: imul r8, rsi
    r8 = t2;

    // 0x18121eb5c: mov rcx, r8
    rcx = v3345;

    // 0x18121eb5f: shr rcx, 0x3c
    rcx = t3;

    // 0x18121eb63: mov rdi, r8
    rdi = v3345;

    // 0x18121eb66: shr rdi, 0x20
    rdi = t4;

    // 0x18121eb6a: shr rdi, cl
    rdi = t5;

    // 0x18121eb77: mov r10, rax
    r10 = v3330;

    // 0x18121eb7a: xor r10, r9
    r10 = t6;

    // 0x18121eb7d: imul r10, r9
    r10 = t7;

    // 0x18121eb81: mov rcx, r10
    rcx = v3385;

    // 0x18121eb84: shr rcx, 0x3c
    rcx = t8;

    // 0x18121eb88: mov rax, r10
    rax = v3385;

    // 0x18121eb8b: shr rax, 0x20
    rax = t9;

    // 0x18121eb8f: shr rax, cl
    rax = t10;

    // 0x18121eb92: xor rdi, r8
    rdi = t11;

    // 0x18121eb95: imul rdi, rsi
    rdi = t12;

    // 0x18121eb99: xor rax, r10
    rax = t13;

    // 0x18121eb9c: imul rax, r9
    rax = t14;

    // 0x18121eba0: xor rdi, rax
    rdi = t15;

    // 0x18121ebad: add rsi, rdi
    rsi = t16;

    // 0x18121ebba: mov r8, r11
    r8 = v3336;

    // 0x18121ebbd: xor r8, rdi
    r8 = t17;

    // 0x18121ebc0: imul r8, rdi
    r8 = t18;

    // 0x18121ebc4: mov rcx, r8
    rcx = v3464;

    // 0x18121ebc7: shr rcx, 0x3c
    rcx = t19;

    // 0x18121ebcb: mov r9, r8
    r9 = v3464;

    // 0x18121ebce: shr r9, 0x20
    r9 = t20;

    // 0x18121ebd2: shr r9, cl
    r9 = t21;

    // 0x18121ebd5: xor r9, r8
    r9 = t22;

    // 0x18121ebd8: imul r9, rdi
    r9 = t23;

    // 0x18121ebdc: xor r9, rax
    r9 = t24;

    // 0x18121ebe9: xor r8, r9
    r8 = t25;

    // 0x18121ebf6: mov r9, r11
    r9 = v3336;

    // 0x18121ec00: xor r9, rdi
    r9 = t26;

    // 0x18121ec03: imul r9, rdi
    r9 = t27;

    // 0x18121ec07: mov rcx, r9
    rcx = v3542;

    // 0x18121ec0a: shr rcx, 0x3c
    rcx = t28;

    // 0x18121ec0e: mov r10, r9
    r10 = v3542;

    // 0x18121ec11: shr r10, 0x20
    r10 = t29;

    // 0x18121ec15: shr r10, cl
    r10 = t30;

    // 0x18121ec18: xor r10, r9
    r10 = t31;

    // 0x18121ec1b: imul r10, rdi
    r10 = t32;

    // 0x18121ec1f: xor r10, rax
    r10 = t33;

    // 0x18121ec2c: xor rcx, r10
    rcx = t34;

    // 0x18121ec31: or rcx, r8
    rcx = t35;

    // 0x18121ec34: sete dil
    rdi = t36;

    // 0x18121ec42: mov r9, r11
    r9 = v3336;

    // 0x18121ec45: xor r9, r8
    r9 = t37;

    // 0x18121ec48: imul r9, r8
    r9 = t38;

    // 0x18121ec4c: mov rcx, r9
    rcx = v3625;

    // 0x18121ec4f: shr rcx, 0x3c
    rcx = t39;

    // 0x18121ec53: mov r10, r9
    r10 = v3625;

    // 0x18121ec56: shr r10, 0x20
    r10 = t40;

    // 0x18121ec5a: shr r10, cl
    r10 = t41;

    // 0x18121ec5d: xor r10, r9
    r10 = t42;

    // 0x18121ec60: imul r10, r8
    r10 = t43;

    // 0x18121ec64: xor r10, rax
    r10 = t44;

    // 0x18121ec77: sete r11b
    r11 = t45;

    // 0x18121ec7b: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x18121ec8d: mov r9, r10
    r9 = v3691;

    // 0x18121ec90: xor r9, r8
    r9 = t46;

    // 0x18121ec93: imul r9, r8
    r9 = t47;

    // 0x18121ec97: mov rcx, r9
    rcx = v3704;

    // 0x18121ec9a: shr rcx, 0x3c
    rcx = t48;

    // 0x18121ec9e: mov rax, r9
    rax = v3704;

    // 0x18121eca1: shr rax, 0x20
    rax = t49;

    // 0x18121eca5: shr rax, cl
    rax = t50;

    // 0x18121eca8: and r11d, edi
    r11 = t51;

    // 0x18121ecab: imul r11, rsi
    r11 = t52;

    // 0x18121ecaf: xor rax, r9
    rax = t53;

    // 0x18121ecb2: imul rax, r8
    rax = t54;

    // 0x18121ecc0: mov r8, r10
    r8 = v3691;

    // 0x18121ecc3: xor r8, rdi
    r8 = t55;

    // 0x18121ecc6: imul r8, rdi
    r8 = t56;

    // 0x18121ecca: mov rcx, r8
    rcx = v3767;

    // 0x18121eccd: shr rcx, 0x3c
    rcx = t57;

    // 0x18121ecd1: mov rsi, r8
    rsi = v3767;

    // 0x18121ecd4: shr rsi, 0x20
    rsi = t58;

    // 0x18121ecd8: shr rsi, cl
    rsi = t59;

    // 0x18121ecdb: xor rsi, r8
    rsi = t60;

    // 0x18121ecde: imul rsi, rdi
    rsi = t61;

    // 0x18121ece2: xor rsi, rax
    rsi = t62;

    // 0x18121ecef: mov r8, r10
    r8 = v3691;

    // 0x18121ecf2: xor r8, rdi
    r8 = t63;

    // 0x18121ecf5: imul r8, rdi
    r8 = t64;

    // 0x18121ecf9: mov rcx, r8
    rcx = v3825;

    // 0x18121ecfc: shr rcx, 0x3c
    rcx = t65;

    // 0x18121ed00: mov r9, r8
    r9 = v3825;

    // 0x18121ed03: shr r9, 0x20
    r9 = t66;

    // 0x18121ed07: shr r9, cl
    r9 = t67;

    // 0x18121ed14: xor rcx, rsi
    rcx = t68;

    // 0x18121ed1e: xor r9, r8
    r9 = t69;

    // 0x18121ed21: imul r9, rdi
    r9 = t70;

    // 0x18121ed25: xor r9, rax
    r9 = t71;

    // 0x18121ed32: xor rdi, r9
    rdi = t72;

    // 0x18121ed4d: sub rsi, r11
    rsi = t73;

    // 0x18121ed57: add rsi, 0x37e43
    rsi = t74;

    // 0x18121ed62: or rcx, rdi
    rcx = t75;

    // 0x18121ed65: sete bl
    rbx = t76;

    // 0x18121ed72: mov r8, r10
    r8 = v3691;

    // 0x18121ed7c: xor r8, rdi
    r8 = t77;

    // 0x18121ed7f: imul r8, rdi
    r8 = t78;

    // 0x18121ed83: mov rcx, r8
    rcx = v3996;

    // 0x18121ed86: shr rcx, 0x3c
    rcx = t79;

    // 0x18121ed8a: mov r9, r8
    r9 = v3996;

    // 0x18121ed8d: shr r9, 0x20
    r9 = t80;

    // 0x18121ed91: shr r9, cl
    r9 = t81;

    // 0x18121ed94: xor r9, r8
    r9 = t82;

    // 0x18121ed97: imul r9, rdi
    r9 = t83;

    // 0x18121ed9d: xor r9, rax
    r9 = t84;

    // 0x18121edac: xor rcx, r9
    rcx = t85;

    // 0x18121edb6: sete dil
    rdi = t86;

    // 0x18121edba: mov rbx, rdi
    rbx = v4077;

    // 0x18121edc7: mov r8, r10
    r8 = v3691;

    // 0x18121edca: xor r8, rdi
    r8 = t87;

    // 0x18121edcd: imul r8, rdi
    r8 = t88;

    // 0x18121edd1: mov rcx, r8
    rcx = v4092;

    // 0x18121edd4: shr rcx, 0x3c
    rcx = t89;

    // 0x18121edd8: mov r9, r8
    r9 = v4092;

    // 0x18121eddb: shr r9, 0x20
    r9 = t90;

    // 0x18121eddf: shr r9, cl
    r9 = t91;

    // 0x18121edeb: xor r9, r8
    r9 = t92;

    // 0x18121edee: imul r9, rdi
    r9 = t93;

    // 0x18121edf2: xor r9, rax
    r9 = t94;

    // 0x18121edf5: add rsi, r11
    rsi = v3741;

    // 0x18121edf8: sub r9, rsi
    r9 = t95;

    // 0x18121ee05: add r14, r9
    r14 = t96;

    // 0x18121ee20: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x18121ee2f: mov rdx, r10
    rdx = v4208;

    // 0x18121ee32: xor rdx, rax
    rdx = t97;

    // 0x18121ee35: imul rdx, rax
    rdx = t98;

    // 0x18121ee39: mov rcx, rdx
    rcx = v4221;

    // 0x18121ee3c: shr rcx, 0x3c
    rcx = t99;

    // 0x18121ee40: mov rdi, rdx
    rdi = v4221;

    // 0x18121ee43: shr rdi, 0x20
    rdi = t100;

    // 0x18121ee47: shr rdi, cl
    rdi = t101;

    // 0x18121ee4a: add r14, rsi
    r14 = v4159;

    // 0x18121ee4d: xor rdi, rdx
    rdi = t102;

    // 0x18121ee50: imul rdi, rax
    rdi = t103;

    // 0x18121ee5e: mov rsi, r10
    rsi = v4208;

    // 0x18121ee61: xor rsi, rdx
    rsi = t104;

    // 0x18121ee64: imul rsi, rdx
    rsi = t105;

    // 0x18121ee68: mov rcx, rsi
    rcx = v4280;

    // 0x18121ee6b: shr rcx, 0x3c
    rcx = t106;

    // 0x18121ee6f: mov rax, rsi
    rax = v4280;

    // 0x18121ee72: shr rax, 0x20
    rax = t107;

    // 0x18121ee76: shr rax, cl
    rax = t108;

    // 0x18121ee79: xor rax, rsi
    rax = t109;

    // 0x18121ee7c: imul rax, rdx
    rax = t110;

    // 0x18121ee80: xor rdi, rax
    rdi = t111;

    // 0x18121ee8d: xor rdx, rdi
    rdx = t112;

    // 0x18121ee9a: mov r8, r10
    r8 = v4208;

    // 0x18121ee9d: xor r8, rdi
    r8 = t113;

    // 0x18121eea0: imul r8, rdi
    r8 = t114;

    // 0x18121eea4: mov rcx, r8
    rcx = v4347;

    // 0x18121eea7: shr rcx, 0x3c
    rcx = t115;

    // 0x18121eeab: mov rsi, r8
    rsi = v4347;

    // 0x18121eeae: shr rsi, 0x20
    rsi = t116;

    // 0x18121eeb2: shr rsi, cl
    rsi = t117;

    // 0x18121eeb5: xor rsi, r8
    rsi = t118;

    // 0x18121eeb8: imul rsi, rdi
    rsi = t119;

    // 0x18121eebc: xor rsi, rax
    rsi = t120;

    // 0x18121eec9: mov r8, r10
    r8 = v4208;

    // 0x18121eed3: xor r8, rdi
    r8 = t121;

    // 0x18121eed6: imul r8, rdi
    r8 = t122;

    // 0x18121eeda: mov rcx, r8
    rcx = v4416;

    // 0x18121eedd: shr rcx, 0x3c
    rcx = t123;

    // 0x18121eee1: mov r9, r8
    r9 = v4416;

    // 0x18121eee4: shr r9, 0x20
    r9 = t124;

    // 0x18121eee8: shr r9, cl
    r9 = t125;

    // 0x18121eef5: xor rcx, rsi
    rcx = t126;

    // 0x18121eef8: or rcx, rdx
    rcx = t127;

    // 0x18121eefb: xor r9, r8
    r9 = t128;

    // 0x18121eefe: imul r9, rdi
    r9 = t129;

    // 0x18121ef02: xor r9, rax
    r9 = t130;

    // 0x18121ef0f: xor rdx, r9
    rdx = t131;

    // 0x18121ef22: sub r11, r14
    r11 = t132;

    // 0x18121ef35: or rdx, rcx
    rdx = t133;

    // 0x18121ef38: sete sil
    rsi = t134;

    // 0x18121ef46: xor r10, rdx
    r10 = t135;

    // 0x18121ef49: imul r10, rdx
    r10 = t136;

    // 0x18121ef4d: mov rcx, r10
    rcx = v4549;

    // 0x18121ef50: shr rcx, 0x3c
    rcx = t137;

    // 0x18121ef54: mov r8, r10
    r8 = v4549;

    // 0x18121ef57: shr r8, 0x20
    r8 = t138;

    // 0x18121ef5b: shr r8, cl
    r8 = t139;

    // 0x18121ef65: xor r8, r10
    r8 = t140;

    // 0x18121ef68: imul r8, rdx
    r8 = t141;

    // 0x18121ef6c: xor r8, rax
    r8 = t142;

    // 0x18121ef76: mov rax, r8
    rax = v4607;

    // 0x18121ef79: sub rax, r14
    rax = t143;

    // 0x18121ef7c: mov r10, r14
    r10 = v4250;

    // 0x18121ef83: sub rax, r11
    rax = v4627;

    // 0x18121ef90: add rdi, rax
    rdi = t144;

    // 0x18121efa6: mov r9, r13
    r9 = v2807;

    // 0x18121efb0: mov r15, rcx
    r15 = v4700;

    // 0x18121efc1: mov r14, qword ptr [rbp - 0x90]
    r14 = v3336;

    // 0x18121efc8: mov rsi, r14
    rsi = v4717;

    // 0x18121efcb: xor rsi, rdx
    rsi = t145;

    // 0x18121efce: imul rsi, rdx
    rsi = t146;

    // 0x18121efd2: mov rcx, rsi
    rcx = v4728;

    // 0x18121efd5: shr rcx, 0x3c
    rcx = t147;

    // 0x18121efd9: mov rax, rsi
    rax = v4728;

    // 0x18121efdc: shr rax, 0x20
    rax = t148;

    // 0x18121efe0: shr rax, cl
    rax = t149;

    // 0x18121efe3: xor rax, rsi
    rax = t150;

    // 0x18121efe6: imul rax, rdx
    rax = t151;

    // 0x18121eff4: mov rsi, r14
    rsi = v4717;

    // 0x18121eff7: xor rsi, rdx
    rsi = t152;

    // 0x18121effa: imul rsi, rdx
    rsi = t153;

    // 0x18121effe: mov rcx, rsi
    rcx = v4779;

    // 0x18121f001: shr rcx, 0x3c
    rcx = t154;

    // 0x18121f005: mov r13, rsi
    r13 = v4779;

    // 0x18121f008: shr r13, 0x20
    r13 = t155;

    // 0x18121f00c: shr r13, cl
    r13 = t156;

    // 0x18121f00f: xor r13, rsi
    r13 = t157;

    // 0x18121f012: imul r13, rdx
    r13 = t158;

    // 0x18121f016: xor rax, r13
    rax = t159;

    // 0x18121f023: mov rsi, r14
    rsi = v4717;

    // 0x18121f026: xor rsi, rdx
    rsi = t160;

    // 0x18121f029: imul rsi, rdx
    rsi = t161;

    // 0x18121f02d: mov rcx, rsi
    rcx = v4837;

    // 0x18121f030: shr rcx, 0x3c
    rcx = t162;

    // 0x18121f034: mov r8, rsi
    r8 = v4837;

    // 0x18121f037: shr r8, 0x20
    r8 = t163;

    // 0x18121f03b: shr r8, cl
    r8 = t164;

    // 0x18121f048: xor rcx, rax
    rcx = t165;

    // 0x18121f04b: xor r8, rsi
    r8 = t166;

    // 0x18121f04e: imul r8, rdx
    r8 = t167;

    // 0x18121f052: xor r8, r13
    r8 = t168;

    // 0x18121f05f: xor rsi, r8
    rsi = t169;

    // 0x18121f062: or rsi, rcx
    rsi = t170;

    // 0x18121f06f: mov rdx, r14
    rdx = v4717;

    // 0x18121f072: xor rdx, rax
    rdx = t171;

    // 0x18121f075: imul rdx, rax
    rdx = t172;

    // 0x18121f079: mov rcx, rdx
    rcx = v4920;

    // 0x18121f07c: shr rcx, 0x3c
    rcx = t173;

    // 0x18121f080: mov r8, rdx
    r8 = v4920;

    // 0x18121f083: shr r8, 0x20
    r8 = t174;

    // 0x18121f087: shr r8, cl
    r8 = t175;

    // 0x18121f08a: xor r8, rdx
    r8 = t176;

    // 0x18121f08d: imul r8, rax
    r8 = t177;

    // 0x18121f091: xor r8, r13
    r8 = t178;

    // 0x18121f09e: xor rcx, r8
    rcx = t179;

    // 0x18121f0ab: add rax, r10
    rax = v4635;

    // 0x18121f0b8: sub rdx, rax
    rdx = t180;

    // 0x18121f0ca: or rcx, rsi
    rcx = t181;

    // 0x18121f0cd: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x18121f0d8: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18121f0dd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18121f0e9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18121f0f5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18121f104: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18121f113: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18121f131: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18121f140: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18121f14f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18121f15b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18121f171: mov r8, qword ptr [rbp - 0x30]
    r8 = v2893;

    // 0x18121f187: mov r8, qword ptr [rbp - 0x38]
    r8 = v2953;

    // 0x18121f193: sete r9b
    r9 = t182;

    // 0x18121f1a1: xor r14, r8
    r14 = t183;

    // 0x18121f1a4: imul r14, r8
    r14 = t184;

    // 0x18121f1a8: mov rcx, r14
    rcx = v5226;

    // 0x18121f1ab: shr rcx, 0x3c
    rcx = t185;

    // 0x18121f1af: mov r15, r12
    r15 = v2673;

    // 0x18121f1b2: mov r12, r14
    r12 = v5226;

    // 0x18121f1b5: shr r12, 0x20
    r12 = t186;

    // 0x18121f1b9: shr r12, cl
    r12 = t187;

    // 0x18121f1c6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3013;

    // 0x18121f1ce: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4700;

    // 0x18121f1d5: xor r12, r14
    r12 = t188;

    // 0x18121f1d8: imul r12, r8
    r12 = t189;

    // 0x18121f1dc: xor r12, r13
    r12 = t190;

    // 0x18121f1df: sub r12, qword ptr [rbp - 0x18]
    r12 = t191;

    // 0x18121f1e3: sub r12, r11
    r12 = v5290;

    // 0x18121f1e6: sub r12, rdi
    r12 = v5298;

    // 0x18121f1e9: sub r12, rdx
    r12 = v5306;

    // 0x18121f1f6: add rdi, r12
    rdi = t192;

    // 0x18121f1f9: add rax, r10
    rax = t193;

    // 0x18121f1fc: add rax, rdx
    rax = v5332;

    // 0x18121f209: add rdx, rax
    rdx = t194;

    // 0x18121f20c: mov r14, rbx
    r14 = v5265;

    // 0x18121f217: add rdx, rdi
    rdx = v5350;

    // 0x18121f221: mov rax, qword ptr [rbp - 0x58]
    rax = v4123;

    // 0x18121f225: or rax, qword ptr [rbp - 0x20]
    rax = v3914;

    // 0x18121f22d: sub rsi, rcx
    rsi = v5049;

    // 0x18121f230: mov r9, qword ptr [rbp - 0x88]
    r9 = v4507;

    // 0x18121f237: mov rdx, r9
    rdx = v5422;

    // 0x18121f23a: mov r13, qword ptr [rbp - 0x80]
    r13 = v4578;

    // 0x18121f23e: or rdx, r13
    rdx = v5426;

    // 0x18121f245: mov rdi, rax
    rdi = v5396;

    // 0x18121f248: or rdi, rdx
    rdi = v5428;

    // 0x18121f253: mov r8, qword ptr [rbp - 0x68]
    r8 = v5155;

    // 0x18121f257: mov rdx, r8
    rdx = v5470;

    // 0x18121f25a: sub rdx, rcx
    rdx = v5472;

    // 0x18121f25d: sub rdx, rsi
    rdx = v5474;

    // 0x18121f260: mov r12, qword ptr [rbp - 0x78]
    r12 = v5005;

    // 0x18121f264: or r14, r12
    r14 = v5490;

    // 0x18121f26b: add rdx, rsi
    rdx = v5466;

    // 0x18121f26e: add rdx, rcx
    rdx = v5261;

    // 0x18121f27b: mov r10, qword ptr [rbp - 0x60]
    r10 = v2807;

    // 0x18121f282: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4208;

    // 0x18121f289: sub rax, rdi
    rax = t195;

    // 0x18121f296: add rsi, rax
    rsi = t196;

    // 0x18121f29d: add rsi, rdi
    rsi = v5530;

    // 0x18121f2a0: mov rdi, r8
    rdi = v5470;

    // 0x18121f2a3: mov rax, qword ptr [rbp - 0xa0]
    rax = v5064;

    // 0x18121f2aa: sub rdi, rax
    rdi = t197;

    // 0x18121f2b5: add rdi, rax
    rdi = v5564;

    // 0x18121f2d2: mov rax, r8
    rax = v5608;

    // 0x18121f2d5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5077;

    // 0x18121f2dc: sub rax, rcx
    rax = t198;

    // 0x18121f2e3: add rax, rcx
    rax = v5618;

    // 0x18121f2e6: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4059;

    // 0x18121f2ed: or r11, qword ptr [rbp - 0x100]
    r11 = t199;

    // 0x18121f2f9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5090;

    // 0x18121f300: sub rbx, qword ptr [rbp - 0x70]
    rbx = t200;

    // 0x18121f304: mov r10, r12
    r10 = v5490;

    // 0x18121f307: or r10, r9
    r10 = v5422;

    // 0x18121f30a: or r10, qword ptr [rbp - 0x10]
    r10 = v5265;

    // 0x18121f30e: mov r9, r10
    r9 = v5672;

    // 0x18121f311: or r9, r13
    r9 = v5426;

    // 0x18121f31b: or r11, qword ptr [rbp - 0x28]
    r11 = t201;

    // 0x18121f329: mov r12, qword ptr [rbp - 0x50]
    r12 = v3073;

    // 0x18121f33f: mov r12, qword ptr [rbp - 0x48]
    r12 = v3133;

    // 0x18121f355: mov r13, qword ptr [rbp - 0x128]
    r13 = v3193;

    // 0x18121f36e: mov r13, qword ptr [rbp - 0x120]
    r13 = v3253;

    // 0x18121f383: mov r12, qword ptr [rbp - 0x118]
    r12 = v3311;

    // 0x18121f38f: mov r12, qword ptr [rbp - 0x98]
    r12 = v5375;

    // 0x18121f3ac: setne al
    rax = t202;

    // 0x18121f3af: or al, r14b
    rax = t203;

    // 0x18121f3b2: and al, cl
    rax = t204;

    // 0x18121f3b4: movzx eax, al
    rax = t205;

    // 0x18121f3b7: or rax, r9
    rax = v5842;

    // 0x18121f3ba: imul rax, rbx
    rax = t206;

    // 0x18121f3be: add rax, qword ptr [rbp - 0x70]
    rax = t207;

    // 0x18121f3c9: mov rax, qword ptr [rbp - 0x90]
    rax = v3336;

    // 0x18121f3d0: sub rax, r11
    rax = v5874;

    // 0x18121f3d3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5396;

    // 0x18121f3d7: or r10, rbx
    r10 = v5884;

    // 0x18121f3da: mov r14, qword ptr [rbp - 0x80]
    r14 = v4578;

    // 0x18121f3de: or r10, r14
    r10 = v5893;

    // 0x18121f3e5: add rax, r11
    rax = v5759;

    // 0x18121f3ef: mov rax, qword ptr [rbp - 0xb8]
    rax = v5103;

    // 0x18121f3f6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5185;

    // 0x18121f3fa: sub rax, rcx
    rax = v5925;

    // 0x18121f401: add rax, rcx
    rax = v5927;

    // 0x18121f40b: mov rax, qword ptr [rbp - 0xc0]
    rax = v5116;

    // 0x18121f412: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5725;

    // 0x18121f416: sub rax, rcx
    rax = v5960;

    // 0x18121f41d: add rax, rcx
    rax = v5962;

    // 0x18121f427: mov rax, qword ptr [rbp - 0xc8]
    rax = v5129;

    // 0x18121f42e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5708;

    // 0x18121f432: sub rax, rcx
    rax = v5995;

    // 0x18121f439: add rax, rcx
    rax = v5997;

    // 0x18121f443: mov rax, qword ptr [rbp - 0xd8]
    rax = v5142;

    // 0x18121f44a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5742;

    // 0x18121f44e: sub rax, rcx
    rax = v6030;

    // 0x18121f455: add rax, rcx
    rax = v6032;

    // 0x18121f45f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3691;

    // 0x18121f466: mov eax, ecx
    rax = t208;

    // 0x18121f468: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5155;

    // 0x18121f46c: sub rdx, rax
    rdx = t209;

    // 0x18121f473: add rdx, rax
    rdx = v6068;

    // 0x18121f47d: mov rax, qword ptr [rbp - 0x38]
    rax = v5202;

    // 0x18121f481: sub rcx, rax
    rcx = v6065;

    // 0x18121f489: sub r8, rax
    r8 = v5608;

    // 0x18121f48c: add rax, rcx
    rax = v6113;

    // 0x18121f48f: sub r8, rcx
    r8 = v6117;

    // 0x18121f497: add r8, rax
    r8 = v6125;

    // 0x18121f4ab: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x18121f4b2: sub rax, r13
    rax = v6168;

    // 0x18121f4c2: mov r9, qword ptr [rbp - 0x40]
    r9 = v5428;

    // 0x18121f4ca: add rcx, r13
    rcx = v5765;

    // 0x18121f4e1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5051;

    // 0x18121f4e8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5036;

    // 0x18121f517: add rdx, qword ptr [rbp - 0xf0]
    rdx = t210;

    // 0x18121f51e: sub rdx, rsi
    rdx = v6271;

    // 0x18121f52b: add rdi, rdx
    rdi = t211;

    // 0x18121f532: add rsi, rax
    rsi = v6220;

    // 0x18121f542: add rax, rdi
    rax = v6311;

    // 0x18121f54c: add rcx, qword ptr [rbp - 0x110]
    rcx = t212;

    // 0x18121f564: mov rsi, rbx
    rsi = v5884;

    // 0x18121f583: add rcx, rsi
    rcx = v6371;

    // 0x18121f58a: sub rsi, rcx
    rsi = v6367;

    // 0x18121f597: add rdx, rsi
    rdx = v6393;

    // 0x18121f59f: sub rsi, rdx
    rsi = v6385;

    // 0x18121f5a2: mov rdi, rsi
    rdi = v6407;

    // 0x18121f5af: add rsi, rdi
    rsi = v6417;

    // 0x18121f5b7: add rax, r8
    rax = v6227;

    // 0x18121f5ba: add rax, rcx
    rax = v6431;

    // 0x18121f5bd: add rax, rdx
    rax = v6439;

    // 0x18121f5c0: add rax, rsi
    rax = v6447;

    // 0x18121f5d0: add rcx, r12
    rcx = t213;

    // 0x18121f5d3: mov r12, r15
    r12 = v5239;

    // 0x18121f5dd: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6319;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6338;

    // 0x180390c4e: mov rsp, r12
    rsp = v6481;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;

    // 0x180390c85: mov r12, rsp
    r12 = v7300;

    // 0x180b07120: mov rax, qword ptr [r12]
    rax = v5767;

    // 0x180b0712e: add rcx, rax
    rcx = t221;

    // 0x180b0713f: add rdx, rax
    rdx = t222;

    // 0x180b0714a: add rcx, qword ptr [r12 + 0x50]
    rcx = t223;

    // 0x180b07159: add rax, rcx
    rax = t224;

    // 0x18121e980: mov rbp, rsp
    rbp = v7392;

    // 0x18121e992: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v7353;

    // 0x18121e9a4: xor r8, r13
    r8 = t225;

    // 0x18121e9c7: seta dl
    rdx = t226;

    // 0x18121e9d4: mov rsi, rcx
    rsi = v7462;

    // 0x18121e9d7: sub rsi, r8
    rsi = t227;

    // 0x18121e9e4: add rdi, rsi
    rdi = t228;

    // 0x18121e9e7: imul rdi, rdx
    rdi = t229;

    // 0x18121e9eb: add r8, rax
    r8 = t230;

    // 0x18121e9ee: add r8, rdi
    r8 = t231;

    // 0x18121e9ff: xor r8, r13
    r8 = t232;

    // 0x18121ea02: mov rsi, rcx
    rsi = v7462;

    // 0x18121ea05: sub rsi, r8
    rsi = t233;

    // 0x18121ea12: add rdi, rsi
    rdi = t234;

    // 0x18121ea15: imul rdi, rdx
    rdi = t235;

    // 0x18121ea19: add r8, rax
    r8 = t236;

    // 0x18121ea1c: add r8, rdi
    r8 = t237;

    // 0x18121ea2d: xor r8, r13
    r8 = t238;

    // 0x18121ea30: mov rsi, rcx
    rsi = v7462;

    // 0x18121ea33: sub rsi, r8
    rsi = t239;

    // 0x18121ea40: add rdi, rsi
    rdi = t240;

    // 0x18121ea43: imul rdi, rdx
    rdi = t241;

    // 0x18121ea47: add r8, rax
    r8 = t242;

    // 0x18121ea4a: add r8, rdi
    r8 = t243;

    // 0x18121ea5b: xor r8, r13
    r8 = t244;

    // 0x18121ea5e: mov rsi, rcx
    rsi = v7462;

    // 0x18121ea61: sub rsi, r8
    rsi = t245;

    // 0x18121ea6e: add rdi, rsi
    rdi = t246;

    // 0x18121ea71: imul rdi, rdx
    rdi = t247;

    // 0x18121ea75: add r8, rax
    r8 = t248;

    // 0x18121ea78: add r8, rdi
    r8 = t249;

    // 0x18121ea89: xor r8, r13
    r8 = t250;

    // 0x18121ea8c: mov rsi, rcx
    rsi = v7462;

    // 0x18121ea8f: sub rsi, r8
    rsi = t251;

    // 0x18121ea9c: add rdi, rsi
    rdi = t252;

    // 0x18121ea9f: imul rdi, rdx
    rdi = t253;

    // 0x18121eaa3: add r8, rax
    r8 = t254;

    // 0x18121eaa6: add r8, rdi
    r8 = t255;

    // 0x18121eab7: xor r8, r13
    r8 = t256;

    // 0x18121eaba: mov rsi, rcx
    rsi = v7462;

    // 0x18121eabd: sub rsi, r8
    rsi = t257;

    // 0x18121eaca: add rdi, rsi
    rdi = t258;

    // 0x18121eacd: imul rdi, rdx
    rdi = t259;

    // 0x18121ead1: add r8, rax
    r8 = t260;

    // 0x18121ead4: add r8, rdi
    r8 = t261;

    // 0x18121eae8: xor r8, r13
    r8 = t262;

    // 0x18121eaeb: mov rsi, rcx
    rsi = v7462;

    // 0x18121eaee: sub rsi, r8
    rsi = t263;

    // 0x18121eafb: add rdi, rsi
    rdi = t264;

    // 0x18121eafe: imul rdi, rdx
    rdi = t265;

    // 0x18121eb02: add r8, rax
    r8 = t266;

    // 0x18121eb05: add r8, rdi
    r8 = t267;

    // 0x18121eb19: xor rdi, r13
    rdi = t268;

    // 0x18121eb1c: sub rcx, rdi
    rcx = t269;

    // 0x18121eb29: add rsi, rcx
    rsi = t270;

    // 0x18121eb2c: add rdi, rax
    rdi = t271;

    // 0x18121eb2f: imul rsi, rdx
    rsi = t272;

    // 0x18121eb33: add rdi, rsi
    rdi = t273;

    // 0x18121eb4f: mov r8, rax
    r8 = v7939;

    // 0x18121eb52: mov r11, rax
    r11 = v7939;

    // 0x18121eb55: xor r8, rsi
    r8 = v7941;

    // 0x18121eb5c: mov rcx, r8
    rcx = v7954;

    // 0x18121eb63: mov rdi, r8
    rdi = v7954;

    // 0x18121eb77: mov r10, rax
    r10 = v7939;

    // 0x18121eb7a: xor r10, r9
    r10 = v7983;

    // 0x18121eb81: mov rcx, r10
    rcx = v7994;

    // 0x18121eb88: mov rax, r10
    rax = v7994;

    // 0x18121ebba: mov r8, r11
    r8 = v7945;

    // 0x18121ebbd: xor r8, rdi
    r8 = v8062;

    // 0x18121ebc4: mov rcx, r8
    rcx = v8073;

    // 0x18121ebcb: mov r9, r8
    r9 = v8073;

    // 0x18121ebf6: mov r9, r11
    r9 = v7945;

    // 0x18121ec00: xor r9, rdi
    r9 = v8129;

    // 0x18121ec07: mov rcx, r9
    rcx = v8151;

    // 0x18121ec0e: mov r10, r9
    r10 = v8151;

    // 0x18121ec42: mov r9, r11
    r9 = v7945;

    // 0x18121ec45: xor r9, r8
    r9 = v8223;

    // 0x18121ec4c: mov rcx, r9
    rcx = v8234;

    // 0x18121ec53: mov r10, r9
    r10 = v8234;

    // 0x18121ec8d: mov r9, r10
    r9 = v8300;

    // 0x18121ec90: xor r9, r8
    r9 = v8302;

    // 0x18121ec97: mov rcx, r9
    rcx = v8313;

    // 0x18121ec9e: mov rax, r9
    rax = v8313;

    // 0x18121ecc0: mov r8, r10
    r8 = v8300;

    // 0x18121ecc3: xor r8, rdi
    r8 = v8364;

    // 0x18121ecca: mov rcx, r8
    rcx = v8375;

    // 0x18121ecd1: mov rsi, r8
    rsi = v8375;

    // 0x18121ecef: mov r8, r10
    r8 = v8300;

    // 0x18121ecf2: xor r8, rdi
    r8 = v8422;

    // 0x18121ecf9: mov rcx, r8
    rcx = v8433;

    // 0x18121ed00: mov r9, r8
    r9 = v8433;

    // 0x18121ed39: mov r8d, r13d
    r8 = t274;

    // 0x18121ed3c: and r8d, edx
    r8 = t275;

    // 0x18121ed4d: sub rsi, r11
    rsi = v8542;

    // 0x18121ed5e: imul rsi, r8
    rsi = t276;

    // 0x18121ed65: sete bl
    rbx = t277;

    // 0x18121ed72: mov r8, r10
    r8 = v8300;

    // 0x18121ed7c: xor r8, rdi
    r8 = v8584;

    // 0x18121ed83: mov rcx, r8
    rcx = v8606;

    // 0x18121ed8a: mov r9, r8
    r9 = v8606;

    // 0x18121edba: mov rbx, rdi
    rbx = v8687;

    // 0x18121edc7: mov r8, r10
    r8 = v8300;

    // 0x18121edca: xor r8, rdi
    r8 = v8691;

    // 0x18121edd1: mov rcx, r8
    rcx = v8702;

    // 0x18121edd8: mov r9, r8
    r9 = v8702;

    // 0x18121edf5: add rsi, r11
    rsi = v8571;

    // 0x18121edf8: sub r9, rsi
    r9 = t278;

    // 0x18121ee05: add r14, r9
    r14 = t279;

    // 0x18121ee1c: seta r15b
    r15 = t280;

    // 0x18121ee20: mov r10, qword ptr [r12 + 0x38]
    r10 = v5554;

    // 0x18121ee2f: mov rdx, r10
    rdx = v8818;

    // 0x18121ee32: xor rdx, rax
    rdx = t281;

    // 0x18121ee35: imul rdx, rax
    rdx = t282;

    // 0x18121ee39: mov rcx, rdx
    rcx = v8831;

    // 0x18121ee3c: shr rcx, 0x3c
    rcx = t283;

    // 0x18121ee40: mov rdi, rdx
    rdi = v8831;

    // 0x18121ee43: shr rdi, 0x20
    rdi = t284;

    // 0x18121ee47: shr rdi, cl
    rdi = t285;

    // 0x18121ee4a: add r14, rsi
    r14 = v8769;

    // 0x18121ee4d: xor rdi, rdx
    rdi = t286;

    // 0x18121ee50: imul rdi, rax
    rdi = t287;

    // 0x18121ee5e: mov rsi, r10
    rsi = v8818;

    // 0x18121ee61: xor rsi, rdx
    rsi = t288;

    // 0x18121ee64: imul rsi, rdx
    rsi = t289;

    // 0x18121ee68: mov rcx, rsi
    rcx = v8890;

    // 0x18121ee6b: shr rcx, 0x3c
    rcx = t290;

    // 0x18121ee6f: mov rax, rsi
    rax = v8890;

    // 0x18121ee72: shr rax, 0x20
    rax = t291;

    // 0x18121ee76: shr rax, cl
    rax = t292;

    // 0x18121ee79: xor rax, rsi
    rax = t293;

    // 0x18121ee7c: imul rax, rdx
    rax = t294;

    // 0x18121ee80: xor rdi, rax
    rdi = t295;

    // 0x18121ee8d: xor rdx, rdi
    rdx = t296;

    // 0x18121ee9a: mov r8, r10
    r8 = v8818;

    // 0x18121ee9d: xor r8, rdi
    r8 = t297;

    // 0x18121eea0: imul r8, rdi
    r8 = t298;

    // 0x18121eea4: mov rcx, r8
    rcx = v8957;

    // 0x18121eea7: shr rcx, 0x3c
    rcx = t299;

    // 0x18121eeab: mov rsi, r8
    rsi = v8957;

    // 0x18121eeae: shr rsi, 0x20
    rsi = t300;

    // 0x18121eeb2: shr rsi, cl
    rsi = t301;

    // 0x18121eeb5: xor rsi, r8
    rsi = t302;

    // 0x18121eeb8: imul rsi, rdi
    rsi = t303;

    // 0x18121eebc: xor rsi, rax
    rsi = t304;

    // 0x18121eec9: mov r8, r10
    r8 = v8818;

    // 0x18121eed3: xor r8, rdi
    r8 = t305;

    // 0x18121eed6: imul r8, rdi
    r8 = t306;

    // 0x18121eeda: mov rcx, r8
    rcx = v9026;

    // 0x18121eedd: shr rcx, 0x3c
    rcx = t307;

    // 0x18121eee1: mov r9, r8
    r9 = v9026;

    // 0x18121eee4: shr r9, 0x20
    r9 = t308;

    // 0x18121eee8: shr r9, cl
    r9 = t309;

    // 0x18121eef5: xor rcx, rsi
    rcx = t310;

    // 0x18121eef8: or rcx, rdx
    rcx = t311;

    // 0x18121eefb: xor r9, r8
    r9 = t312;

    // 0x18121eefe: imul r9, rdi
    r9 = t313;

    // 0x18121ef02: xor r9, rax
    r9 = t314;

    // 0x18121ef0f: xor rdx, r9
    rdx = t315;

    // 0x18121ef12: mov ebx, r13d
    rbx = t316;

    // 0x18121ef15: and bl, r15b
    rbx = t317;

    // 0x18121ef22: sub r11, r14
    r11 = t318;

    // 0x18121ef25: movzx esi, bl
    rsi = t319;

    // 0x18121ef2f: imul r11, rsi
    r11 = t320;

    // 0x18121ef35: or rdx, rcx
    rdx = t321;

    // 0x18121ef38: sete sil
    rsi = t322;

    // 0x18121ef46: xor r10, rdx
    r10 = t323;

    // 0x18121ef49: imul r10, rdx
    r10 = t324;

    // 0x18121ef4d: mov rcx, r10
    rcx = v9162;

    // 0x18121ef50: shr rcx, 0x3c
    rcx = t325;

    // 0x18121ef54: mov r8, r10
    r8 = v9162;

    // 0x18121ef57: shr r8, 0x20
    r8 = t326;

    // 0x18121ef5b: shr r8, cl
    r8 = t327;

    // 0x18121ef5e: and r15d, esi
    r15 = t328;

    // 0x18121ef65: xor r8, r10
    r8 = t329;

    // 0x18121ef68: imul r8, rdx
    r8 = t330;

    // 0x18121ef6c: xor r8, rax
    r8 = t331;

    // 0x18121ef76: mov rax, r8
    rax = v9221;

    // 0x18121ef79: sub rax, r14
    rax = t332;

    // 0x18121ef7c: mov r10, r14
    r10 = v8860;

    // 0x18121ef83: sub rax, r11
    rax = t333;

    // 0x18121ef90: add rdi, rax
    rdi = t334;

    // 0x18121ef93: imul rdi, r15
    rdi = t335;

    // 0x18121efa6: mov r9, r13
    r9 = v7416;

    // 0x18121efad: seta cl
    rcx = t336;

    // 0x18121efb0: mov r15, rcx
    r15 = v9314;

    // 0x18121efc1: mov r14, qword ptr [rbp - 0x90]
    r14 = v7945;

    // 0x18121efc8: mov rsi, r14
    rsi = v9331;

    // 0x18121efcb: xor rsi, rdx
    rsi = v9329;

    // 0x18121efd2: mov rcx, rsi
    rcx = v9342;

    // 0x18121efd9: mov rax, rsi
    rax = v9342;

    // 0x18121eff4: mov rsi, r14
    rsi = v9331;

    // 0x18121eff7: xor rsi, rdx
    rsi = v9382;

    // 0x18121effe: mov rcx, rsi
    rcx = v9393;

    // 0x18121f005: mov r13, rsi
    r13 = v9393;

    // 0x18121f023: mov rsi, r14
    rsi = v9331;

    // 0x18121f026: xor rsi, rdx
    rsi = v9440;

    // 0x18121f02d: mov rcx, rsi
    rcx = v9451;

    // 0x18121f034: mov r8, rsi
    r8 = v9451;

    // 0x18121f06f: mov rdx, r14
    rdx = v9331;

    // 0x18121f072: xor rdx, rax
    rdx = v9523;

    // 0x18121f079: mov rcx, rdx
    rcx = v9534;

    // 0x18121f080: mov r8, rdx
    r8 = v9534;

    // 0x18121f0a1: mov ebx, r9d
    rbx = t337;

    // 0x18121f0a4: and bl, r15b
    rbx = t338;

    // 0x18121f0a7: lea rax, [r11 + rdi]
    rax = t339;

    // 0x18121f0ab: add rax, r10
    rax = t340;

    // 0x18121f0b8: sub rdx, rax
    rdx = t341;

    // 0x18121f0bb: movzx r8d, bl
    r8 = t342;

    // 0x18121f0c3: imul rdx, r8
    rdx = t343;

    // 0x18121f0cd: mov r10, qword ptr [r12]
    r10 = v7332;

    // 0x18121f0e9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5589;

    // 0x18121f0f5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5632;

    // 0x18121f104: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v5855;

    // 0x18121f14f: mov rcx, qword ptr [r12 + 0x170]
    rcx = t344;

    // 0x18121f171: mov r8, qword ptr [rbp - 0x30]
    r8 = v7502;

    // 0x18121f175: mov rcx, qword ptr [rcx + r8]
    rcx = v4578;

    // 0x18121f187: mov r8, qword ptr [rbp - 0x38]
    r8 = v7562;

    // 0x18121f18b: mov rcx, qword ptr [rcx + r8]
    rcx = v4578;

    // 0x18121f1a1: xor r14, r8
    r14 = v9834;

    // 0x18121f1a8: mov rcx, r14
    rcx = v9843;

    // 0x18121f1af: mov r15, r12
    r15 = v7309;

    // 0x18121f1b2: mov r12, r14
    r12 = v9843;

    // 0x18121f1c6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7622;

    // 0x18121f1ca: mov rcx, qword ptr [rcx + rbx]
    rcx = v4578;

    // 0x18121f1ce: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9314;

    // 0x18121f1df: sub r12, qword ptr [rbp - 0x18]
    r12 = t345;

    // 0x18121f1e3: sub r12, r11
    r12 = t346;

    // 0x18121f1e6: sub r12, rdi
    r12 = t347;

    // 0x18121f1e9: sub r12, rdx
    r12 = t348;

    // 0x18121f1f6: add rdi, r12
    rdi = t349;

    // 0x18121f1f9: add rax, r10
    rax = t350;

    // 0x18121f1fc: add rax, rdx
    rax = t351;

    // 0x18121f209: add rdx, rax
    rdx = t352;

    // 0x18121f20c: mov r14, rbx
    r14 = v9882;

    // 0x18121f217: add rdx, rdi
    rdx = v9967;

    // 0x18121f221: mov rax, qword ptr [rbp - 0x58]
    rax = v8733;

    // 0x18121f225: or rax, qword ptr [rbp - 0x20]
    rax = v8524;

    // 0x18121f22d: sub rsi, rcx
    rsi = v9666;

    // 0x18121f230: mov r9, qword ptr [rbp - 0x88]
    r9 = v9120;

    // 0x18121f237: mov rdx, r9
    rdx = v10039;

    // 0x18121f23a: mov r13, qword ptr [rbp - 0x80]
    r13 = v9192;

    // 0x18121f23e: or rdx, r13
    rdx = t353;

    // 0x18121f245: mov rdi, rax
    rdi = v10013;

    // 0x18121f248: or rdi, rdx
    rdi = t354;

    // 0x18121f253: mov r8, qword ptr [rbp - 0x68]
    r8 = v9772;

    // 0x18121f257: mov rdx, r8
    rdx = v10087;

    // 0x18121f25a: sub rdx, rcx
    rdx = v10089;

    // 0x18121f25d: sub rdx, rsi
    rdx = v10091;

    // 0x18121f260: mov r12, qword ptr [rbp - 0x78]
    r12 = v9622;

    // 0x18121f264: or r14, r12
    r14 = v10107;

    // 0x18121f267: imul rdx, r14
    rdx = t355;

    // 0x18121f26b: add rdx, rsi
    rdx = v10116;

    // 0x18121f26e: add rdx, rcx
    rdx = v10120;

    // 0x18121f27b: mov r10, qword ptr [rbp - 0x60]
    r10 = v7416;

    // 0x18121f27f: xor rax, r10
    rax = t356;

    // 0x18121f282: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8818;

    // 0x18121f289: sub rax, rdi
    rax = t357;

    // 0x18121f296: add rsi, rax
    rsi = t358;

    // 0x18121f299: imul rsi, r14
    rsi = t359;

    // 0x18121f29d: add rsi, rdi
    rsi = t360;

    // 0x18121f2a0: mov rdi, r8
    rdi = v10087;

    // 0x18121f2a3: mov rax, qword ptr [rbp - 0xa0]
    rax = v9681;

    // 0x18121f2aa: sub rdi, rax
    rdi = t361;

    // 0x18121f2ad: imul rdi, r14
    rdi = t362;

    // 0x18121f2b5: add rdi, rax
    rdi = t363;

    // 0x18121f2c2: xor rax, r10
    rax = t364;

    // 0x18121f2cf: add r8, rax
    r8 = t365;

    // 0x18121f2d2: mov rax, r8
    rax = v10225;

    // 0x18121f2d5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9694;

    // 0x18121f2dc: sub rax, rcx
    rax = t366;

    // 0x18121f2df: imul rax, r14
    rax = t367;

    // 0x18121f2e3: add rax, rcx
    rax = t368;

    // 0x18121f2e6: mov r11, qword ptr [rbp - 0xf8]
    r11 = v8669;

    // 0x18121f2f4: mov ecx, r10d
    rcx = t369;

    // 0x18121f2f7: not cl
    rcx = t370;

    // 0x18121f2f9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9707;

    // 0x18121f300: sub rbx, qword ptr [rbp - 0x70]
    rbx = v10271;

    // 0x18121f304: mov r10, r12
    r10 = v10107;

    // 0x18121f307: or r10, r9
    r10 = t371;

    // 0x18121f30a: or r10, qword ptr [rbp - 0x10]
    r10 = v10283;

    // 0x18121f30e: mov r9, r10
    r9 = v10290;

    // 0x18121f311: or r9, r13
    r9 = t372;

    // 0x18121f314: mov r14b, byte ptr [rbp - 1]
    r14 = t373;

    // 0x18121f318: or cl, r14b
    rcx = t374;

    // 0x18121f329: mov r12, qword ptr [rbp - 0x50]
    r12 = v7682;

    // 0x18121f32d: mov r11, qword ptr [r11 + r12]
    r11 = v4578;

    // 0x18121f33f: mov r12, qword ptr [rbp - 0x48]
    r12 = v7742;

    // 0x18121f343: mov r11, qword ptr [r11 + r12]
    r11 = v4578;

    // 0x18121f355: mov r13, qword ptr [rbp - 0x128]
    r13 = v7802;

    // 0x18121f35c: mov r11, qword ptr [r11 + r13]
    r11 = v4578;

    // 0x18121f36e: mov r13, qword ptr [rbp - 0x120]
    r13 = v7862;

    // 0x18121f375: mov r11, qword ptr [r11 + r13]
    r11 = v4578;

    // 0x18121f383: mov r12, qword ptr [rbp - 0x118]
    r12 = v7920;

    // 0x18121f38a: mov r13, qword ptr [r13 + r12]
    r13 = v4578;

    // 0x18121f38f: mov r12, qword ptr [rbp - 0x98]
    r12 = v9992;

    // 0x18121f3ac: setne al
    rax = t375;

    // 0x18121f3af: or al, r14b
    rax = t376;

    // 0x18121f3b2: and al, cl
    rax = t377;

    // 0x18121f3b4: movzx eax, al
    rax = t378;

    // 0x18121f3b7: or rax, r9
    rax = t379;

    // 0x18121f3ba: imul rax, rbx
    rax = t380;

    // 0x18121f3be: add rax, qword ptr [rbp - 0x70]
    rax = v10469;

    // 0x18121f3c9: mov rax, qword ptr [rbp - 0x90]
    rax = v7945;

    // 0x18121f3d0: sub rax, r11
    rax = v10492;

    // 0x18121f3d3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10013;

    // 0x18121f3d7: or r10, rbx
    r10 = t381;

    // 0x18121f3da: mov r14, qword ptr [rbp - 0x80]
    r14 = v9192;

    // 0x18121f3de: or r10, r14
    r10 = t382;

    // 0x18121f3e5: add rax, r11
    rax = v10377;

    // 0x18121f3ef: mov rax, qword ptr [rbp - 0xb8]
    rax = v9720;

    // 0x18121f3f6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9802;

    // 0x18121f3fa: sub rax, rcx
    rax = v10543;

    // 0x18121f401: add rax, rcx
    rax = v10545;

    // 0x18121f40b: mov rax, qword ptr [rbp - 0xc0]
    rax = v9733;

    // 0x18121f412: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10343;

    // 0x18121f416: sub rax, rcx
    rax = v10578;

    // 0x18121f41d: add rax, rcx
    rax = v10580;

    // 0x18121f427: mov rax, qword ptr [rbp - 0xc8]
    rax = v9746;

    // 0x18121f42e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10326;

    // 0x18121f432: sub rax, rcx
    rax = v10613;

    // 0x18121f439: add rax, rcx
    rax = v10615;

    // 0x18121f443: mov rax, qword ptr [rbp - 0xd8]
    rax = v9759;

    // 0x18121f44a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10360;

    // 0x18121f44e: sub rax, rcx
    rax = v10648;

    // 0x18121f455: add rax, rcx
    rax = v10650;

    // 0x18121f45f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8300;

    // 0x18121f468: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9772;

    // 0x18121f46c: sub rdx, rax
    rdx = v10687;

    // 0x18121f46f: imul rdx, r10
    rdx = t383;

    // 0x18121f473: add rdx, rax
    rdx = v10697;

    // 0x18121f47d: mov rax, qword ptr [rbp - 0x38]
    rax = v9819;

    // 0x18121f481: sub rcx, rax
    rcx = v10683;

    // 0x18121f489: sub r8, rax
    r8 = v10225;

    // 0x18121f48c: add rax, rcx
    rax = v10730;

    // 0x18121f48f: sub r8, rcx
    r8 = v10734;

    // 0x18121f492: imul r8, qword ptr [rbp - 0x18]
    r8 = t384;

    // 0x18121f497: add r8, rax
    r8 = v10758;

    // 0x18121f4ab: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7416;

    // 0x18121f4af: xor rax, rdx
    rax = t385;

    // 0x18121f4b2: sub rax, r13
    rax = v10785;

    // 0x18121f4bf: add rcx, rax
    rcx = t386;

    // 0x18121f4c2: mov r9, qword ptr [rbp - 0x40]
    r9 = v10045;

    // 0x18121f4c6: imul rcx, r9
    rcx = t387;

    // 0x18121f4ca: add rcx, r13
    rcx = v10812;

    // 0x18121f4de: xor rax, rdx
    rax = t388;

    // 0x18121f4e1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9668;

    // 0x18121f4e8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9653;

    // 0x18121f4ef: add rdx, r8
    rdx = t389;

    // 0x18121f4fc: add rcx, rdx
    rcx = t390;

    // 0x18121f4ff: sub rdx, rax
    rdx = t391;

    // 0x18121f50c: add rsi, rdx
    rsi = t392;

    // 0x18121f50f: imul rsi, qword ptr [rbp - 0x88]
    rsi = t393;

    // 0x18121f517: add rdx, qword ptr [rbp - 0xf0]
    rdx = t394;

    // 0x18121f51e: sub rdx, rsi
    rdx = t395;

    // 0x18121f52b: add rdi, rdx
    rdi = t396;

    // 0x18121f52e: imul rdi, r14
    rdi = t397;

    // 0x18121f532: add rsi, rax
    rsi = t398;

    // 0x18121f53f: add rax, rsi
    rax = t399;

    // 0x18121f542: add rax, rdi
    rax = t400;

    // 0x18121f54c: add rcx, qword ptr [rbp - 0x110]
    rcx = v10858;

    // 0x18121f564: mov rsi, rbx
    rsi = v10502;

    // 0x18121f567: imul rax, rbx
    rax = t401;

    // 0x18121f575: imul rsi, rcx
    rsi = t402;

    // 0x18121f583: add rcx, rsi
    rcx = t403;

    // 0x18121f586: imul rcx, r9
    rcx = t404;

    // 0x18121f58a: sub rsi, rcx
    rsi = t405;

    // 0x18121f597: add rdx, rsi
    rdx = t406;

    // 0x18121f59a: imul rdx, qword ptr [rbp - 0x78]
    rdx = t407;

    // 0x18121f59f: sub rsi, rdx
    rsi = t408;

    // 0x18121f5a2: mov rdi, rsi
    rdi = v11024;

    // 0x18121f5af: add rsi, rdi
    rsi = t409;

    // 0x18121f5b7: add rax, r8
    rax = t410;

    // 0x18121f5ba: add rax, rcx
    rax = t411;

    // 0x18121f5bd: add rax, rdx
    rax = t412;

    // 0x18121f5c0: add rax, rsi
    rax = v11064;

    // 0x18121f5cd: add rcx, rax
    rcx = t413;

    // 0x18121f5d0: add rcx, r12
    rcx = t414;

    // 0x18121f5d3: mov r12, r15
    r12 = v9856;

    // 0x18121f5dd: pop rbp
    rbp = v6491;

    // 0x1803c8a7a: mov rsp, r12
    rsp = v11098;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10128;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10171;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10206;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10249;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10473;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10524;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10559;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10594;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10629;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10664;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10701;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10762;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c8a8a: ret
    rsp = 0x7fff001ff0c0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t415;
    *(uint8_t*)0x7fff001fee4e = t416;
    *(uint8_t*)0x7fff001fee4d = t417;
    *(uint8_t*)0x7fff001fee4c = t418;
    *(uint8_t*)0x7fff001fee4b = t419;
    *(uint8_t*)0x7fff001fee4a = t420;
    *(uint8_t*)0x7fff001fee49 = t421;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t436;
    *(uint8_t*)0x7fff001feebe = t437;
    *(uint8_t*)0x7fff001feebd = t438;
    *(uint8_t*)0x7fff001feebc = t439;
    *(uint8_t*)0x7fff001feebb = t440;
    *(uint8_t*)0x7fff001feeba = t441;
    *(uint8_t*)0x7fff001feeb9 = t442;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t443;
    *(uint8_t*)0x7fff001feec6 = t444;
    *(uint8_t*)0x7fff001feec5 = t445;
    *(uint8_t*)0x7fff001feec4 = t446;
    *(uint8_t*)0x7fff001feec3 = t447;
    *(uint8_t*)0x7fff001feec2 = t448;
    *(uint8_t*)0x7fff001feec1 = t449;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t450;
    *(uint8_t*)0x7fff001feee6 = t451;
    *(uint8_t*)0x7fff001feee5 = t452;
    *(uint8_t*)0x7fff001feee4 = t453;
    *(uint8_t*)0x7fff001feee3 = t454;
    *(uint8_t*)0x7fff001feee2 = t455;
    *(uint8_t*)0x7fff001feee1 = t456;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t457;
    *(uint8_t*)0x7fff001feefe = t458;
    *(uint8_t*)0x7fff001feefd = t459;
    *(uint8_t*)0x7fff001feefc = t460;
    *(uint8_t*)0x7fff001feefb = t461;
    *(uint8_t*)0x7fff001feefa = t462;
    *(uint8_t*)0x7fff001feef9 = t463;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t464;
    *(uint8_t*)0x7fff001fef0e = t465;
    *(uint8_t*)0x7fff001fef0d = t466;
    *(uint8_t*)0x7fff001fef0c = t467;
    *(uint8_t*)0x7fff001fef0b = t468;
    *(uint8_t*)0x7fff001fef0a = t469;
    *(uint8_t*)0x7fff001fef09 = t470;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t485;
    *(uint8_t*)0x7fff001fef7e = t486;
    *(uint8_t*)0x7fff001fef7d = t487;
    *(uint8_t*)0x7fff001fef7c = t488;
    *(uint8_t*)0x7fff001fef7b = t489;
    *(uint8_t*)0x7fff001fef7a = t490;
    *(uint8_t*)0x7fff001fef79 = t491;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t492;
    *(uint8_t*)0x7fff001fefbe = t493;
    *(uint8_t*)0x7fff001fefbd = t494;
    *(uint8_t*)0x7fff001fefbc = t495;
    *(uint8_t*)0x7fff001fefbb = t496;
    *(uint8_t*)0x7fff001fefba = t497;
    *(uint8_t*)0x7fff001fefb9 = t498;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c6548: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816c0acf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816c0add: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816c0af2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18121e97f: push rbp
    *(uint8_t*)0x7fff001fee37 = t492;
    *(uint8_t*)0x7fff001fee36 = t493;
    *(uint8_t*)0x7fff001fee35 = t494;
    *(uint8_t*)0x7fff001fee34 = t495;
    *(uint8_t*)0x7fff001fee33 = t496;
    *(uint8_t*)0x7fff001fee32 = t497;
    *(uint8_t*)0x7fff001fee31 = t498;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18121e9b1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd4093abf144e7199;

    // 0x18121e9c4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd4093abf144e719a;

    // 0x18121e9f1: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2893;

    // 0x18121ea1f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2953;

    // 0x18121ea4d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3013;

    // 0x18121ea7b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3073;

    // 0x18121eaa9: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3133;

    // 0x18121ead7: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x13;
    *(uint8_t*)0x7fff001fed0e = 0x22;
    *(uint8_t*)0x7fff001fed0d = 0x26;
    *(uint8_t*)0x7fff001fed0c = 0x44;
    *(uint8_t*)0x7fff001fed0b = 0x84;
    *(uint8_t*)0x7fff001fed0a = 0x56;
    *(uint8_t*)0x7fff001fed09 = 0xc9;
    *(uint64_t*)0x7fff001fed08 = v3193;

    // 0x18121eb08: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x84;
    *(uint8_t*)0x7fff001fed16 = 0x66;
    *(uint8_t*)0x7fff001fed15 = 0x3c;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0x8d;
    *(uint8_t*)0x7fff001fed12 = 0x57;
    *(uint8_t*)0x7fff001fed11 = 0xab;
    *(uint64_t*)0x7fff001fed10 = v3253;

    // 0x18121eb36: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x5f;
    *(uint8_t*)0x7fff001fed1e = 0x69;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x44;
    *(uint8_t*)0x7fff001fed1b = 0xd0;
    *(uint8_t*)0x7fff001fed1a = 0xd0;
    *(uint8_t*)0x7fff001fed19 = 0x44;
    *(uint64_t*)0x7fff001fed18 = v3311;

    // 0x18121ebf9: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t499;
    *(uint8_t*)0x7fff001feda6 = t500;
    *(uint8_t*)0x7fff001feda5 = t501;
    *(uint8_t*)0x7fff001feda4 = t502;
    *(uint8_t*)0x7fff001feda3 = t503;
    *(uint8_t*)0x7fff001feda2 = t504;
    *(uint8_t*)0x7fff001feda1 = t505;
    *(uint64_t*)0x7fff001feda0 = v3336;

    // 0x18121ec74: cmp r10, rax
    *(bytes<0>*)<sym> = t506;

    // 0x18121eca8: and r11d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x18121ed17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t508;
    *(uint8_t*)0x7fff001fed36 = t509;
    *(uint8_t*)0x7fff001fed35 = t510;
    *(uint8_t*)0x7fff001fed34 = t511;
    *(uint8_t*)0x7fff001fed33 = t512;
    *(uint8_t*)0x7fff001fed32 = t513;
    *(uint8_t*)0x7fff001fed31 = t514;
    *(uint64_t*)0x7fff001fed30 = v3856;

    // 0x18121ed35: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t515;
    *(uint8_t*)0x7fff001fee0e = t516;
    *(uint8_t*)0x7fff001fee0d = t517;
    *(uint8_t*)0x7fff001fee0c = t518;
    *(uint8_t*)0x7fff001fee0b = t519;
    *(uint8_t*)0x7fff001fee0a = t520;
    *(uint8_t*)0x7fff001fee09 = t521;
    *(uint64_t*)0x7fff001fee08 = v3894;

    // 0x18121ed3f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3914;

    // 0x18121ed50: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t522;
    *(uint8_t*)0x7fff001fed26 = t523;
    *(uint8_t*)0x7fff001fed25 = t524;
    *(uint8_t*)0x7fff001fed24 = t525;
    *(uint8_t*)0x7fff001fed23 = t526;
    *(uint8_t*)0x7fff001fed22 = t527;
    *(uint8_t*)0x7fff001fed21 = t528;
    *(uint64_t*)0x7fff001fed20 = v3741;

    // 0x18121ed75: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t529;
    *(uint8_t*)0x7fff001fed2e = t530;
    *(uint8_t*)0x7fff001fed2d = t531;
    *(uint8_t*)0x7fff001fed2c = t532;
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint64_t*)0x7fff001fed28 = v3691;

    // 0x18121edaf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t536;
    *(uint8_t*)0x7fff001fed3e = t537;
    *(uint8_t*)0x7fff001fed3d = t538;
    *(uint8_t*)0x7fff001fed3c = t539;
    *(uint8_t*)0x7fff001fed3b = t540;
    *(uint8_t*)0x7fff001fed3a = t541;
    *(uint8_t*)0x7fff001fed39 = t542;
    *(uint64_t*)0x7fff001fed38 = v4059;

    // 0x18121ede7: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4123;

    // 0x18121ee19: cmp r13, rax
    *(bytes<0>*)<sym> = 0x827604a7e90eb1c2;

    // 0x18121eecc: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t543;
    *(uint8_t*)0x7fff001fed56 = t544;
    *(uint8_t*)0x7fff001fed55 = t545;
    *(uint8_t*)0x7fff001fed54 = t546;
    *(uint8_t*)0x7fff001fed53 = t547;
    *(uint8_t*)0x7fff001fed52 = t548;
    *(uint8_t*)0x7fff001fed51 = t549;
    *(uint64_t*)0x7fff001fed50 = v4208;

    // 0x18121ef28: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4507;

    // 0x18121ef61: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4578;

    // 0x18121ef6f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t550;
    *(uint8_t*)0x7fff001fed46 = t551;
    *(uint8_t*)0x7fff001fed45 = t552;
    *(uint8_t*)0x7fff001fed44 = t553;
    *(uint8_t*)0x7fff001fed43 = t554;
    *(uint8_t*)0x7fff001fed42 = t555;
    *(uint8_t*)0x7fff001fed41 = t556;
    *(uint64_t*)0x7fff001fed40 = v4607;

    // 0x18121ef7f: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t557;
    *(uint8_t*)0x7fff001fee1e = t558;
    *(uint8_t*)0x7fff001fee1d = t559;
    *(uint8_t*)0x7fff001fee1c = t560;
    *(uint8_t*)0x7fff001fee1b = t561;
    *(uint8_t*)0x7fff001fee1a = t562;
    *(uint8_t*)0x7fff001fee19 = t563;
    *(uint64_t*)0x7fff001fee18 = v4250;

    // 0x18121efa3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7c354a53566afd62;

    // 0x18121efa9: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x18121efb3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4700;

    // 0x18121f0bf: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5005;

    // 0x18121f0d1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0xd;
    *(uint8_t*)0x7fff001fed66 = 0x50;
    *(uint8_t*)0x7fff001fed65 = 0x29;
    *(uint8_t*)0x7fff001fed64 = 0x77;
    *(uint8_t*)0x7fff001fed63 = 0xa5;
    *(uint8_t*)0x7fff001fed62 = 0xf5;
    *(uint8_t*)0x7fff001fed61 = 0xc3;
    *(uint64_t*)0x7fff001fed60 = v5036;

    // 0x18121f0e2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v5051;

    // 0x18121f0ee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t564;
    *(uint8_t*)0x7fff001fed96 = t565;
    *(uint8_t*)0x7fff001fed95 = t566;
    *(uint8_t*)0x7fff001fed94 = t567;
    *(uint8_t*)0x7fff001fed93 = t568;
    *(uint8_t*)0x7fff001fed92 = t569;
    *(uint8_t*)0x7fff001fed91 = t570;
    *(uint64_t*)0x7fff001fed90 = v5064;

    // 0x18121f0fd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t571;
    *(uint8_t*)0x7fff001fed8e = t572;
    *(uint8_t*)0x7fff001fed8d = t573;
    *(uint8_t*)0x7fff001fed8c = t574;
    *(uint8_t*)0x7fff001fed8b = t575;
    *(uint8_t*)0x7fff001fed8a = t576;
    *(uint8_t*)0x7fff001fed89 = t577;
    *(uint64_t*)0x7fff001fed88 = v5077;

    // 0x18121f10c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t578;
    *(uint8_t*)0x7fff001fed86 = t579;
    *(uint8_t*)0x7fff001fed85 = t580;
    *(uint8_t*)0x7fff001fed84 = t581;
    *(uint8_t*)0x7fff001fed83 = t582;
    *(uint8_t*)0x7fff001fed82 = t583;
    *(uint8_t*)0x7fff001fed81 = t584;
    *(uint64_t*)0x7fff001fed80 = v5090;

    // 0x18121f11b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t585;
    *(uint8_t*)0x7fff001fed7e = t586;
    *(uint8_t*)0x7fff001fed7d = t587;
    *(uint8_t*)0x7fff001fed7c = t588;
    *(uint8_t*)0x7fff001fed7b = t589;
    *(uint8_t*)0x7fff001fed7a = t590;
    *(uint8_t*)0x7fff001fed79 = t591;
    *(uint64_t*)0x7fff001fed78 = v5103;

    // 0x18121f12a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v5116;

    // 0x18121f139: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t592;
    *(uint8_t*)0x7fff001fed6e = t593;
    *(uint8_t*)0x7fff001fed6d = t594;
    *(uint8_t*)0x7fff001fed6c = t595;
    *(uint8_t*)0x7fff001fed6b = t596;
    *(uint8_t*)0x7fff001fed6a = t597;
    *(uint8_t*)0x7fff001fed69 = t598;
    *(uint64_t*)0x7fff001fed68 = v5129;

    // 0x18121f148: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t599;
    *(uint8_t*)0x7fff001fed5e = t600;
    *(uint8_t*)0x7fff001fed5d = t601;
    *(uint8_t*)0x7fff001fed5c = t602;
    *(uint8_t*)0x7fff001fed5b = t603;
    *(uint8_t*)0x7fff001fed5a = t604;
    *(uint8_t*)0x7fff001fed59 = t605;
    *(uint64_t*)0x7fff001fed58 = v5142;

    // 0x18121f157: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5155;

    // 0x18121f163: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5168;

    // 0x18121f179: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5185;

    // 0x18121f18f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5202;

    // 0x18121f20f: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5265;

    // 0x18121f21a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t606;
    *(uint8_t*)0x7fff001fed9e = t607;
    *(uint8_t*)0x7fff001fed9d = t608;
    *(uint8_t*)0x7fff001fed9c = t609;
    *(uint8_t*)0x7fff001fed9b = t610;
    *(uint8_t*)0x7fff001fed9a = t611;
    *(uint8_t*)0x7fff001fed99 = t612;
    *(uint64_t*)0x7fff001fed98 = v5375;

    // 0x18121f229: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5396;

    // 0x18121f241: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5428;

    // 0x18121f24b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5448;

    // 0x18121f2b1: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5492;

    // 0x18121f331: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5708;

    // 0x18121f347: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5725;

    // 0x18121f360: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v5742;

    // 0x18121f396: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v5767;

    // 0x18121f399: mov qword ptr [r15 + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v5511;

    // 0x18121f39d: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t620;
    *(uint8_t*)0x7fff001fee7e = t621;
    *(uint8_t*)0x7fff001fee7d = t622;
    *(uint8_t*)0x7fff001fee7c = t623;
    *(uint8_t*)0x7fff001fee7b = t624;
    *(uint8_t*)0x7fff001fee7a = t625;
    *(uint8_t*)0x7fff001fee79 = t626;
    *(uint64_t*)0x7fff001fee78 = v5554;

    // 0x18121f3a1: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t627;
    *(uint8_t*)0x7fff001feebe = t628;
    *(uint8_t*)0x7fff001feebd = t629;
    *(uint8_t*)0x7fff001feebc = t630;
    *(uint8_t*)0x7fff001feebb = t631;
    *(uint8_t*)0x7fff001feeba = t632;
    *(uint8_t*)0x7fff001feeb9 = t633;
    *(uint64_t*)0x7fff001feeb8 = v5589;

    // 0x18121f3a5: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t634;
    *(uint8_t*)0x7fff001feec6 = t635;
    *(uint8_t*)0x7fff001feec5 = t636;
    *(uint8_t*)0x7fff001feec4 = t637;
    *(uint8_t*)0x7fff001feec3 = t638;
    *(uint8_t*)0x7fff001feec2 = t639;
    *(uint8_t*)0x7fff001feec1 = t640;
    *(uint64_t*)0x7fff001feec0 = v5632;

    // 0x18121f3b4: movzx eax, al
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x18121f3c2: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t643;
    *(uint8_t*)0x7fff001feee6 = t644;
    *(uint8_t*)0x7fff001feee5 = t645;
    *(uint8_t*)0x7fff001feee4 = t646;
    *(uint8_t*)0x7fff001feee3 = t647;
    *(uint8_t*)0x7fff001feee2 = t648;
    *(uint8_t*)0x7fff001feee1 = t649;
    *(uint64_t*)0x7fff001feee0 = v5855;

    // 0x18121f3e8: mov qword ptr [r15 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v5906;

    // 0x18121f404: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5941;

    // 0x18121f420: mov qword ptr [r15 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v5976;

    // 0x18121f43c: mov qword ptr [r15 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v6011;

    // 0x18121f458: mov qword ptr [r15 + 0x138], rax
    *(uint64_t*)0x7fff001fef78 = v6046;

    // 0x18121f466: mov eax, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x18121f476: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v6084;

    // 0x18121f49a: mov qword ptr [r15 + 0x178], r8
    *(uint64_t*)0x7fff001fefb8 = v6145;

    // 0x18121f4cd: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6199;

    // 0x18121f545: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6319;

    // 0x18121f553: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t658;
    *(uint8_t*)0x7fff001fefee = t659;
    *(uint8_t*)0x7fff001fefed = t660;
    *(uint8_t*)0x7fff001fefec = t661;
    *(uint8_t*)0x7fff001fefeb = t662;
    *(uint8_t*)0x7fff001fefea = t663;
    *(uint8_t*)0x7fff001fefe9 = t664;
    *(uint64_t*)0x7fff001fefe8 = v6338;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v6495;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t665;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v6154;
    *(uint8_t*)0x7fff001ff076 = v6155;
    *(uint8_t*)0x7fff001ff075 = v6156;
    *(uint8_t*)0x7fff001ff074 = v6157;
    *(uint8_t*)0x7fff001ff073 = v6158;
    *(uint8_t*)0x7fff001ff072 = v6159;
    *(uint8_t*)0x7fff001ff071 = v6160;
    *(uint8_t*)0x7fff001ff06f = v6093;
    *(uint8_t*)0x7fff001ff06e = v6094;
    *(uint8_t*)0x7fff001ff06d = v6095;
    *(uint8_t*)0x7fff001ff06c = v6096;
    *(uint8_t*)0x7fff001ff06b = v6097;
    *(uint8_t*)0x7fff001ff06a = v6098;
    *(uint8_t*)0x7fff001ff069 = v6099;
    *(uint128_t*)0x7fff001ff068 = v6581;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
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
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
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
    *(uint128_t*)0x7fff001fefe8 = 0x0;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t666;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2415;
    *(uint8_t*)0x7fff001fefc6 = v2416;
    *(uint8_t*)0x7fff001fefc5 = v2417;
    *(uint8_t*)0x7fff001fefc4 = v2418;
    *(uint8_t*)0x7fff001fefc3 = v2419;
    *(uint8_t*)0x7fff001fefc2 = v2420;
    *(uint8_t*)0x7fff001fefc1 = v2421;
    *(uint8_t*)0x7fff001fefbf = v2401;
    *(uint8_t*)0x7fff001fefbe = v2402;
    *(uint8_t*)0x7fff001fefbd = v2403;
    *(uint8_t*)0x7fff001fefbc = v2404;
    *(uint8_t*)0x7fff001fefbb = v2405;
    *(uint8_t*)0x7fff001fefba = v2406;
    *(uint8_t*)0x7fff001fefb9 = v2407;
    *(uint128_t*)0x7fff001fefb8 = v6912;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2365;
    *(uint8_t*)0x7fff001fefa6 = v2366;
    *(uint8_t*)0x7fff001fefa5 = v2367;
    *(uint8_t*)0x7fff001fefa4 = v2368;
    *(uint8_t*)0x7fff001fefa3 = v2369;
    *(uint8_t*)0x7fff001fefa2 = v2370;
    *(uint8_t*)0x7fff001fefa1 = v2371;
    *(uint8_t*)0x7fff001fef9f = v5864;
    *(uint8_t*)0x7fff001fef9e = v5865;
    *(uint8_t*)0x7fff001fef9d = v5866;
    *(uint8_t*)0x7fff001fef9c = v5867;
    *(uint8_t*)0x7fff001fef9b = v5868;
    *(uint8_t*)0x7fff001fef9a = v5869;
    *(uint8_t*)0x7fff001fef99 = v5870;
    *(uint128_t*)0x7fff001fef98 = v6973;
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
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2316;
    *(uint8_t*)0x7fff001fef86 = v2317;
    *(uint8_t*)0x7fff001fef85 = v2318;
    *(uint8_t*)0x7fff001fef84 = v2319;
    *(uint8_t*)0x7fff001fef83 = v2320;
    *(uint8_t*)0x7fff001fef82 = v2321;
    *(uint8_t*)0x7fff001fef81 = v2322;
    *(uint8_t*)0x7fff001fef7f = v5814;
    *(uint8_t*)0x7fff001fef7e = v5815;
    *(uint8_t*)0x7fff001fef7d = v5816;
    *(uint8_t*)0x7fff001fef7c = v5817;
    *(uint8_t*)0x7fff001fef7b = v5818;
    *(uint8_t*)0x7fff001fef7a = v5819;
    *(uint8_t*)0x7fff001fef79 = v5820;
    *(uint128_t*)0x7fff001fef78 = v7034;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v5803;
    *(uint8_t*)0x7fff001fef76 = v5804;
    *(uint8_t*)0x7fff001fef75 = v5805;
    *(uint8_t*)0x7fff001fef74 = v5806;
    *(uint8_t*)0x7fff001fef73 = v5807;
    *(uint8_t*)0x7fff001fef72 = v5808;
    *(uint8_t*)0x7fff001fef71 = v5809;
    *(uint8_t*)0x7fff001fef6f = v2275;
    *(uint8_t*)0x7fff001fef6e = v2276;
    *(uint8_t*)0x7fff001fef6d = v2277;
    *(uint8_t*)0x7fff001fef6c = v2278;
    *(uint8_t*)0x7fff001fef6b = v2279;
    *(uint8_t*)0x7fff001fef6a = v2280;
    *(uint8_t*)0x7fff001fef69 = v2281;
    *(uint128_t*)0x7fff001fef68 = v7065;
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
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x7f;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xb6;
    *(uint128_t*)0x7fff001fef48 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t670;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v5792;
    *(uint8_t*)0x7fff001fef36 = v5793;
    *(uint8_t*)0x7fff001fef35 = v5794;
    *(uint8_t*)0x7fff001fef34 = v5795;
    *(uint8_t*)0x7fff001fef33 = v5796;
    *(uint8_t*)0x7fff001fef32 = v5797;
    *(uint8_t*)0x7fff001fef31 = v5798;
    *(uint8_t*)0x7fff001fef2f = v2146;
    *(uint8_t*)0x7fff001fef2e = v2147;
    *(uint8_t*)0x7fff001fef2d = v2148;
    *(uint8_t*)0x7fff001fef2c = v2149;
    *(uint8_t*)0x7fff001fef2b = v2150;
    *(uint8_t*)0x7fff001fef2a = v2151;
    *(uint8_t*)0x7fff001fef29 = v2152;
    *(uint128_t*)0x7fff001fef28 = v7186;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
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
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t671;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v5781;
    *(uint8_t*)0x7fff001fef06 = v5782;
    *(uint8_t*)0x7fff001fef05 = v5783;
    *(uint8_t*)0x7fff001fef04 = v5784;
    *(uint8_t*)0x7fff001fef03 = v5785;
    *(uint8_t*)0x7fff001fef02 = v5786;
    *(uint8_t*)0x7fff001fef01 = v5787;
    *(uint8_t*)0x7fff001feeff = v5770;
    *(uint8_t*)0x7fff001feefe = v5771;
    *(uint8_t*)0x7fff001feefd = v5772;
    *(uint8_t*)0x7fff001feefc = v5773;
    *(uint8_t*)0x7fff001feefb = v5774;
    *(uint8_t*)0x7fff001feefa = v5775;
    *(uint8_t*)0x7fff001feef9 = v5776;
    *(uint128_t*)0x7fff001feef8 = v7277;

    // 0x180b07131: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeff = t672;
    *(uint8_t*)0x7fff001feefe = t673;
    *(uint8_t*)0x7fff001feefd = t674;
    *(uint8_t*)0x7fff001feefc = t675;
    *(uint8_t*)0x7fff001feefb = t676;
    *(uint8_t*)0x7fff001feefa = t677;
    *(uint8_t*)0x7fff001feef9 = t678;
    *(uint64_t*)0x7fff001feef8 = v7332;

    // 0x180b07142: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = t679;
    *(uint8_t*)0x7fff001ff09e = t680;
    *(uint8_t*)0x7fff001ff09d = t681;
    *(uint8_t*)0x7fff001ff09c = t682;
    *(uint8_t*)0x7fff001ff09b = t683;
    *(uint8_t*)0x7fff001ff09a = t684;
    *(uint8_t*)0x7fff001ff099 = t685;
    *(uint64_t*)0x7fff001ff098 = v7353;

    // 0x18121e97f: push rbp
    *(uint8_t*)0x7fff001feee7 = t686;
    *(uint8_t*)0x7fff001feee6 = t687;
    *(uint8_t*)0x7fff001feee5 = t688;
    *(uint8_t*)0x7fff001feee4 = t689;
    *(uint8_t*)0x7fff001feee3 = t690;
    *(uint8_t*)0x7fff001feee2 = t691;
    *(uint8_t*)0x7fff001feee1 = t692;
    *(uint64_t*)0x7fff001feee0 = v6491;

    // 0x18121e9b1: cmp r13, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x18121e9b4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feedf = t694;
    *(uint8_t*)0x7fff001feedf = t694;

    // 0x18121e9c4: cmp r13, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x18121e9f1: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feeb7 = t696;
    *(uint8_t*)0x7fff001feeb6 = t697;
    *(uint8_t*)0x7fff001feeb5 = t698;
    *(uint8_t*)0x7fff001feeb4 = t699;
    *(uint8_t*)0x7fff001feeb3 = t700;
    *(uint8_t*)0x7fff001feeb2 = t701;
    *(uint8_t*)0x7fff001feeb1 = t702;
    *(uint64_t*)0x7fff001feeb0 = v7502;

    // 0x18121ea1f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001feeaf = t703;
    *(uint8_t*)0x7fff001feeae = t704;
    *(uint8_t*)0x7fff001feead = t705;
    *(uint8_t*)0x7fff001feeac = t706;
    *(uint8_t*)0x7fff001feeab = t707;
    *(uint8_t*)0x7fff001feeaa = t708;
    *(uint8_t*)0x7fff001feea9 = t709;
    *(uint64_t*)0x7fff001feea8 = v7562;

    // 0x18121ea4d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001feea7 = t710;
    *(uint8_t*)0x7fff001feea6 = t711;
    *(uint8_t*)0x7fff001feea5 = t712;
    *(uint8_t*)0x7fff001feea4 = t713;
    *(uint8_t*)0x7fff001feea3 = t714;
    *(uint8_t*)0x7fff001feea2 = t715;
    *(uint8_t*)0x7fff001feea1 = t716;
    *(uint64_t*)0x7fff001feea0 = v7622;

    // 0x18121ea7b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t717;
    *(uint8_t*)0x7fff001fee96 = t718;
    *(uint8_t*)0x7fff001fee95 = t719;
    *(uint8_t*)0x7fff001fee94 = t720;
    *(uint8_t*)0x7fff001fee93 = t721;
    *(uint8_t*)0x7fff001fee92 = t722;
    *(uint8_t*)0x7fff001fee91 = t723;
    *(uint64_t*)0x7fff001fee90 = v7682;

    // 0x18121eaa9: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fee9f = t724;
    *(uint8_t*)0x7fff001fee9e = t725;
    *(uint8_t*)0x7fff001fee9d = t726;
    *(uint8_t*)0x7fff001fee9c = t727;
    *(uint8_t*)0x7fff001fee9b = t728;
    *(uint8_t*)0x7fff001fee9a = t729;
    *(uint8_t*)0x7fff001fee99 = t730;
    *(uint64_t*)0x7fff001fee98 = v7742;

    // 0x18121ead7: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fedbf = t731;
    *(uint8_t*)0x7fff001fedbe = t732;
    *(uint8_t*)0x7fff001fedbd = t733;
    *(uint8_t*)0x7fff001fedbc = t734;
    *(uint8_t*)0x7fff001fedbb = t735;
    *(uint8_t*)0x7fff001fedba = t736;
    *(uint8_t*)0x7fff001fedb9 = t737;
    *(uint64_t*)0x7fff001fedb8 = v7802;

    // 0x18121eb08: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fedc7 = t738;
    *(uint8_t*)0x7fff001fedc6 = t739;
    *(uint8_t*)0x7fff001fedc5 = t740;
    *(uint8_t*)0x7fff001fedc4 = t741;
    *(uint8_t*)0x7fff001fedc3 = t742;
    *(uint8_t*)0x7fff001fedc2 = t743;
    *(uint8_t*)0x7fff001fedc1 = t744;
    *(uint64_t*)0x7fff001fedc0 = v7862;

    // 0x18121eb36: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fedcf = t745;
    *(uint8_t*)0x7fff001fedce = t746;
    *(uint8_t*)0x7fff001fedcd = t747;
    *(uint8_t*)0x7fff001fedcc = t748;
    *(uint8_t*)0x7fff001fedcb = t749;
    *(uint8_t*)0x7fff001fedca = t750;
    *(uint8_t*)0x7fff001fedc9 = t751;
    *(uint64_t*)0x7fff001fedc8 = v7920;

    // 0x18121ebf9: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7945;

    // 0x18121ec74: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcdde36a9dbf11500;

    // 0x18121ed17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fede7 = 0xb;
    *(uint8_t*)0x7fff001fede6 = 0x9a;
    *(uint8_t*)0x7fff001fede5 = 0x89;
    *(uint8_t*)0x7fff001fede4 = 0x4d;
    *(uint8_t*)0x7fff001fede3 = 0x7e;
    *(uint8_t*)0x7fff001fede2 = 0x12;
    *(uint8_t*)0x7fff001fede1 = 0x89;
    *(uint64_t*)0x7fff001fede0 = v8464;

    // 0x18121ed35: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001feeb8 = v8502;

    // 0x18121ed39: mov r8d, r13d
    *(bytes<0>*)<sym> = t752;

    // 0x18121ed3c: and r8d, edx
    *(bytes<0>*)<sym> = t753;

    // 0x18121ed3f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001feec7 = t754;
    *(uint8_t*)0x7fff001feec6 = t755;
    *(uint8_t*)0x7fff001feec5 = t756;
    *(uint8_t*)0x7fff001feec4 = t757;
    *(uint8_t*)0x7fff001feec3 = t758;
    *(uint8_t*)0x7fff001feec2 = t759;
    *(uint8_t*)0x7fff001feec1 = t760;
    *(uint64_t*)0x7fff001feec0 = v8524;

    // 0x18121ed50: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8349;

    // 0x18121ed75: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8300;

    // 0x18121edaf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fedef = 0x3f;
    *(uint8_t*)0x7fff001fedee = 0x8b;
    *(uint8_t*)0x7fff001feded = 0xc0;
    *(uint8_t*)0x7fff001fedec = 0xfe;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0x79;
    *(uint8_t*)0x7fff001fede9 = 0x6d;
    *(uint64_t*)0x7fff001fede8 = v8669;

    // 0x18121ede7: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fee88 = v8733;

    // 0x18121ee19: cmp r13, rax
    *(bytes<0>*)<sym> = t761;

    // 0x18121eecc: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fee07 = t762;
    *(uint8_t*)0x7fff001fee06 = t763;
    *(uint8_t*)0x7fff001fee05 = t764;
    *(uint8_t*)0x7fff001fee04 = t765;
    *(uint8_t*)0x7fff001fee03 = t766;
    *(uint8_t*)0x7fff001fee02 = t767;
    *(uint8_t*)0x7fff001fee01 = t768;
    *(uint64_t*)0x7fff001fee00 = v8818;

    // 0x18121ef12: mov ebx, r13d
    *(bytes<0>*)<sym> = t752;

    // 0x18121ef25: movzx esi, bl
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x18121ef28: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee5f = t771;
    *(uint8_t*)0x7fff001fee5e = t772;
    *(uint8_t*)0x7fff001fee5d = t773;
    *(uint8_t*)0x7fff001fee5c = t774;
    *(uint8_t*)0x7fff001fee5b = t775;
    *(uint8_t*)0x7fff001fee5a = t776;
    *(uint8_t*)0x7fff001fee59 = t777;
    *(uint64_t*)0x7fff001fee58 = v9120;

    // 0x18121ef5e: and r15d, esi
    *(bytes<0>*)<sym> = t778;

    // 0x18121ef61: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fee67 = t779;
    *(uint8_t*)0x7fff001fee66 = t780;
    *(uint8_t*)0x7fff001fee65 = t781;
    *(uint8_t*)0x7fff001fee64 = t782;
    *(uint8_t*)0x7fff001fee63 = t783;
    *(uint8_t*)0x7fff001fee62 = t784;
    *(uint8_t*)0x7fff001fee61 = t785;
    *(uint64_t*)0x7fff001fee60 = v9192;

    // 0x18121ef6f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fedf7 = t786;
    *(uint8_t*)0x7fff001fedf6 = t787;
    *(uint8_t*)0x7fff001fedf5 = t788;
    *(uint8_t*)0x7fff001fedf4 = t789;
    *(uint8_t*)0x7fff001fedf3 = t790;
    *(uint8_t*)0x7fff001fedf2 = t791;
    *(uint8_t*)0x7fff001fedf1 = t792;
    *(uint64_t*)0x7fff001fedf0 = v9221;

    // 0x18121ef7f: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001feecf = t793;
    *(uint8_t*)0x7fff001feece = t794;
    *(uint8_t*)0x7fff001feecd = t795;
    *(uint8_t*)0x7fff001feecc = t796;
    *(uint8_t*)0x7fff001feecb = t797;
    *(uint8_t*)0x7fff001feeca = t798;
    *(uint8_t*)0x7fff001feec9 = t799;
    *(uint64_t*)0x7fff001feec8 = v8860;

    // 0x18121efa3: cmp r13, rax
    *(bytes<0>*)<sym> = t800;

    // 0x18121efa9: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee87 = t801;
    *(uint8_t*)0x7fff001fee86 = t802;
    *(uint8_t*)0x7fff001fee85 = t803;
    *(uint8_t*)0x7fff001fee84 = t804;
    *(uint8_t*)0x7fff001fee83 = t805;
    *(uint8_t*)0x7fff001fee82 = t806;
    *(uint8_t*)0x7fff001fee81 = t807;
    *(uint64_t*)0x7fff001fee80 = v7416;

    // 0x18121efb3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001feed0 = v9314;

    // 0x18121f0a1: mov ebx, r9d
    *(bytes<0>*)<sym> = t808;

    // 0x18121f0bb: movzx r8d, bl
    *(bytes<0>*)<sym> = t809;
    *(bytes<0>*)<sym> = t810;

    // 0x18121f0bf: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fee6f = t811;
    *(uint8_t*)0x7fff001fee6e = t812;
    *(uint8_t*)0x7fff001fee6d = t813;
    *(uint8_t*)0x7fff001fee6c = t814;
    *(uint8_t*)0x7fff001fee6b = t815;
    *(uint8_t*)0x7fff001fee6a = t816;
    *(uint8_t*)0x7fff001fee69 = t817;
    *(uint64_t*)0x7fff001fee68 = v9622;

    // 0x18121f0d1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fee17 = t818;
    *(uint8_t*)0x7fff001fee16 = t819;
    *(uint8_t*)0x7fff001fee15 = t820;
    *(uint8_t*)0x7fff001fee14 = t821;
    *(uint8_t*)0x7fff001fee13 = t822;
    *(uint8_t*)0x7fff001fee12 = t823;
    *(uint8_t*)0x7fff001fee11 = t824;
    *(uint64_t*)0x7fff001fee10 = v9653;

    // 0x18121f0e2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v9668;

    // 0x18121f0ee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee47 = t825;
    *(uint8_t*)0x7fff001fee46 = t826;
    *(uint8_t*)0x7fff001fee45 = t827;
    *(uint8_t*)0x7fff001fee44 = t828;
    *(uint8_t*)0x7fff001fee43 = t829;
    *(uint8_t*)0x7fff001fee42 = t830;
    *(uint8_t*)0x7fff001fee41 = t831;
    *(uint64_t*)0x7fff001fee40 = v9681;

    // 0x18121f0fd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee3f = t832;
    *(uint8_t*)0x7fff001fee3e = t833;
    *(uint8_t*)0x7fff001fee3d = t834;
    *(uint8_t*)0x7fff001fee3c = t835;
    *(uint8_t*)0x7fff001fee3b = t836;
    *(uint8_t*)0x7fff001fee3a = t837;
    *(uint8_t*)0x7fff001fee39 = t838;
    *(uint64_t*)0x7fff001fee38 = v9694;

    // 0x18121f10c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee37 = t839;
    *(uint8_t*)0x7fff001fee36 = t840;
    *(uint8_t*)0x7fff001fee35 = t841;
    *(uint8_t*)0x7fff001fee34 = t842;
    *(uint8_t*)0x7fff001fee33 = t843;
    *(uint8_t*)0x7fff001fee32 = t844;
    *(uint8_t*)0x7fff001fee31 = t845;
    *(uint64_t*)0x7fff001fee30 = v9707;

    // 0x18121f11b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9720;

    // 0x18121f12a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9733;

    // 0x18121f139: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9746;

    // 0x18121f148: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9759;

    // 0x18121f157: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee7f = v6593;
    *(uint8_t*)0x7fff001fee7e = v6594;
    *(uint8_t*)0x7fff001fee7d = v6595;
    *(uint8_t*)0x7fff001fee7c = v6596;
    *(uint8_t*)0x7fff001fee7b = v6597;
    *(uint8_t*)0x7fff001fee7a = v6598;
    *(uint8_t*)0x7fff001fee79 = v6599;
    *(uint64_t*)0x7fff001fee78 = v9772;

    // 0x18121f163: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9785;

    // 0x18121f179: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9802;

    // 0x18121f18f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9819;

    // 0x18121f20f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9882;

    // 0x18121f21a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fee4f = t846;
    *(uint8_t*)0x7fff001fee4e = t847;
    *(uint8_t*)0x7fff001fee4d = t848;
    *(uint8_t*)0x7fff001fee4c = t849;
    *(uint8_t*)0x7fff001fee4b = t850;
    *(uint8_t*)0x7fff001fee4a = t851;
    *(uint8_t*)0x7fff001fee49 = t852;
    *(uint64_t*)0x7fff001fee48 = v9992;

    // 0x18121f229: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee8f = t853;
    *(uint8_t*)0x7fff001fee8e = t854;
    *(uint8_t*)0x7fff001fee8d = t855;
    *(uint8_t*)0x7fff001fee8c = t856;
    *(uint8_t*)0x7fff001fee8b = t758;
    *(uint8_t*)0x7fff001fee8a = t759;
    *(uint8_t*)0x7fff001fee89 = t760;
    *(uint64_t*)0x7fff001fee88 = v10013;

    // 0x18121f241: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001feea7 = t857;
    *(uint8_t*)0x7fff001feea6 = t858;
    *(uint8_t*)0x7fff001feea5 = t859;
    *(uint8_t*)0x7fff001feea4 = t860;
    *(uint8_t*)0x7fff001feea3 = t861;
    *(uint8_t*)0x7fff001feea2 = t862;
    *(uint8_t*)0x7fff001feea1 = t863;
    *(uint64_t*)0x7fff001feea0 = v10045;

    // 0x18121f24b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001feec7 = t864;
    *(uint8_t*)0x7fff001feec6 = t865;
    *(uint8_t*)0x7fff001feec5 = t866;
    *(uint8_t*)0x7fff001feec4 = t867;
    *(uint8_t*)0x7fff001feec3 = t868;
    *(uint8_t*)0x7fff001feec2 = t869;
    *(uint8_t*)0x7fff001feec1 = t870;
    *(uint64_t*)0x7fff001feec0 = v10065;

    // 0x18121f2b1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001feecf = t871;
    *(uint8_t*)0x7fff001feece = t872;
    *(uint8_t*)0x7fff001feecd = t873;
    *(uint8_t*)0x7fff001feecc = t874;
    *(uint8_t*)0x7fff001feecb = t815;
    *(uint8_t*)0x7fff001feeca = t816;
    *(uint8_t*)0x7fff001feec9 = t817;
    *(uint64_t*)0x7fff001feec8 = v10109;

    // 0x18121f2f4: mov ecx, r10d
    *(bytes<0>*)<sym> = t875;

    // 0x18121f331: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10326;

    // 0x18121f347: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v10343;

    // 0x18121f360: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v10360;

    // 0x18121f396: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001feeff = t876;
    *(uint8_t*)0x7fff001feefe = t877;
    *(uint8_t*)0x7fff001feefd = t878;
    *(uint8_t*)0x7fff001feefc = t879;
    *(uint8_t*)0x7fff001feefb = t880;
    *(uint8_t*)0x7fff001feefa = t881;
    *(uint8_t*)0x7fff001feef9 = t882;
    *(uint64_t*)0x7fff001feef8 = v10385;

    // 0x18121f399: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fef07 = t883;
    *(uint8_t*)0x7fff001fef06 = t884;
    *(uint8_t*)0x7fff001fef05 = t885;
    *(uint8_t*)0x7fff001fef04 = t886;
    *(uint8_t*)0x7fff001fef03 = t887;
    *(uint8_t*)0x7fff001fef02 = t888;
    *(uint8_t*)0x7fff001fef01 = t889;
    *(uint64_t*)0x7fff001fef00 = v10128;

    // 0x18121f39d: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fef37 = t890;
    *(uint8_t*)0x7fff001fef36 = t891;
    *(uint8_t*)0x7fff001fef35 = t892;
    *(uint8_t*)0x7fff001fef34 = t893;
    *(uint8_t*)0x7fff001fef33 = t894;
    *(uint8_t*)0x7fff001fef32 = t895;
    *(uint8_t*)0x7fff001fef31 = t896;
    *(uint64_t*)0x7fff001fef30 = v10171;

    // 0x18121f3a1: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001fef77 = t897;
    *(uint8_t*)0x7fff001fef76 = t898;
    *(uint8_t*)0x7fff001fef75 = t899;
    *(uint8_t*)0x7fff001fef74 = t900;
    *(uint8_t*)0x7fff001fef73 = t901;
    *(uint8_t*)0x7fff001fef72 = t902;
    *(uint8_t*)0x7fff001fef71 = t903;
    *(uint64_t*)0x7fff001fef70 = v10206;

    // 0x18121f3a5: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001fef7f = t904;
    *(uint8_t*)0x7fff001fef7e = t905;
    *(uint8_t*)0x7fff001fef7d = t906;
    *(uint8_t*)0x7fff001fef7c = t907;
    *(uint8_t*)0x7fff001fef7b = t908;
    *(uint8_t*)0x7fff001fef7a = t909;
    *(uint8_t*)0x7fff001fef79 = t910;
    *(uint64_t*)0x7fff001fef78 = v10249;

    // 0x18121f3b4: movzx eax, al
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x18121f3c2: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001fef9f = t913;
    *(uint8_t*)0x7fff001fef9e = t914;
    *(uint8_t*)0x7fff001fef9d = t915;
    *(uint8_t*)0x7fff001fef9c = t916;
    *(uint8_t*)0x7fff001fef9b = t917;
    *(uint8_t*)0x7fff001fef9a = t918;
    *(uint8_t*)0x7fff001fef99 = t919;
    *(uint64_t*)0x7fff001fef98 = v10473;

    // 0x18121f3e8: mov qword ptr [r15 + 0xb8], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10524;

    // 0x18121f404: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10559;

    // 0x18121f420: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10594;

    // 0x18121f43c: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v10629;

    // 0x18121f458: mov qword ptr [r15 + 0x138], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v10664;

    // 0x18121f476: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001ff06f = t920;
    *(uint8_t*)0x7fff001ff06e = t921;
    *(uint8_t*)0x7fff001ff06d = t922;
    *(uint8_t*)0x7fff001ff06c = t923;
    *(uint8_t*)0x7fff001ff06b = t924;
    *(uint8_t*)0x7fff001ff06a = t925;
    *(uint8_t*)0x7fff001ff069 = t926;
    *(uint64_t*)0x7fff001ff068 = v10701;

    // 0x18121f49a: mov qword ptr [r15 + 0x178], r8
    *(uint8_t*)0x7fff001ff077 = t927;
    *(uint8_t*)0x7fff001ff076 = t928;
    *(uint8_t*)0x7fff001ff075 = t929;
    *(uint8_t*)0x7fff001ff074 = t930;
    *(uint8_t*)0x7fff001ff073 = t931;
    *(uint8_t*)0x7fff001ff072 = t932;
    *(uint8_t*)0x7fff001ff071 = t933;
    *(uint64_t*)0x7fff001ff070 = v10762;

    // 0x18121f4cd: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001ff097 = t934;
    *(uint8_t*)0x7fff001ff096 = t935;
    *(uint8_t*)0x7fff001ff095 = t936;
    *(uint8_t*)0x7fff001ff094 = t937;
    *(uint8_t*)0x7fff001ff093 = t938;
    *(uint8_t*)0x7fff001ff092 = t939;
    *(uint8_t*)0x7fff001ff091 = t940;
    *(uint64_t*)0x7fff001ff090 = v10816;

    // 0x18121f545: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff09f = t941;
    *(uint8_t*)0x7fff001ff09e = t942;
    *(uint8_t*)0x7fff001ff09d = t943;
    *(uint8_t*)0x7fff001ff09c = t944;
    *(uint8_t*)0x7fff001ff09b = t945;
    *(uint8_t*)0x7fff001ff09a = t946;
    *(uint8_t*)0x7fff001ff099 = t947;
    *(uint64_t*)0x7fff001ff098 = v10936;

    // 0x18121f553: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff0a7 = t948;
    *(uint8_t*)0x7fff001ff0a6 = t949;
    *(uint8_t*)0x7fff001ff0a5 = t950;
    *(uint8_t*)0x7fff001ff0a4 = t951;
    *(uint8_t*)0x7fff001ff0a3 = t952;
    *(uint8_t*)0x7fff001ff0a2 = t953;
    *(uint8_t*)0x7fff001ff0a1 = t954;
    *(uint64_t*)0x7fff001ff0a0 = v10955;

    // 0x1803c8a7d: call 0x180390039
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x80;
    *(uint8_t*)0x7fff001feef2 = 0x3c;
    *(uint8_t*)0x7fff001feef1 = 0x8a;
    *(uint64_t*)0x7fff001feef0 = 0x1803c8a82;
```
