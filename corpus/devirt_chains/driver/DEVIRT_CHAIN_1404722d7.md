# Devirtualized pseudocode — chain driver_1404722d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404722d7` |
| seed | `0x7a016fdb086b7966` |
| insns_emulated | `4000` |
| expected_insns | `1340` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf9c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1253 |
| raw mem_writes | 6709 |
| stmts after lifting | 2849 |
| constant-only writes before fold | 1583 |
| constant-only writes after fold  | 1583 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 916 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf9c6
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2818)
    t2 = (v2939 - v2932)
    t3 = (v2949 + v2941)
    t4 = (v2932 + v2818)
    t5 = (v2972 + v2968)
    t6 = zext<?>(v3046)
    t7 = (v3248 - v3241)
    t8 = (v3258 + v3250)
    t9 = (v3241 + v2818)
   t10 = (v3272 + v3268)
   t11 = (v3301 - v3294)
   t12 = (v3311 + v3303)
   t13 = (v3294 + v2818)
   t14 = (v3325 + v3321)
   t15 = (v2826 - v3651)
   t16 = (v3666 + v3658)
   t17 = (v3651 + v2818)
   t18 = (v3680 + v3676)
   t19 = (v3877 ^ v3873)
   t20 = (v3879 * v3873)
   t21 = (v3890 >> 0x3c)
   t22 = (v3899 >> 0x20)
   t23 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
   t24 = (v3908 ^ v3886)
   t25 = (v3929 * v3873)
   t26 = (v3942 ^ v3940)
   t27 = (v3944 * v3940)
   t28 = (v3955 >> 0x3c)
   t29 = (v3964 >> 0x20)
   t30 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t31 = (v3973 ^ v3951)
   t32 = (v3980 * v3940)
   t33 = (v3987 ^ v3936)
   t34 = (v4000 ^ v3998)
   t35 = (v4013 * v3998)
   t36 = (v4024 >> 0x3c)
   t37 = (v4033 >> 0x20)
   t38 = (v4035 >> (zext<64>(extract<7:0>(v4026)) & 0x3f))
   t39 = (v4049 ^ v3991)
   t40 = (v4042 ^ v4020)
   t41 = (v4058 * v3998)
   t42 = (v4065 ^ v3936)
   t43 = (v4087 ^ v4069)
   t44 = (v4089 | v4051)
   t45 = (v4105 ^ v4103)
   t46 = (v4107 * v4103)
   t47 = (v4118 >> 0x3c)
   t48 = (v4127 >> 0x20)
   t49 = (v4129 >> (zext<64>(extract<7:0>(v4120)) & 0x3f))
   t50 = (v4136 ^ v4114)
   t51 = (v4143 * v4103)
   t52 = (v4150 ^ v3936)
   t53 = (v4161 ^ v4154)
   t54 = (v4174 ^ v4170)
   t55 = (v4176 * v4170)
   t56 = (v4187 >> 0x3c)
   t57 = (v4196 >> 0x20)
   t58 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t59 = (v4214 ^ v4212)
   t60 = (v4216 * v4212)
   t61 = (v4227 >> 0x3c)
   t62 = (v4236 >> 0x20)
   t63 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
   t64 = (v4205 ^ v4183)
   t65 = (v4252 * v4170)
   t66 = (v4245 ^ v4223)
   t67 = (v4263 * v4212)
   t68 = (v4270 ^ v4259)
   t69 = (v4281 ^ v4274)
   t70 = (v4283 | v4163)
   t71 = (v4299 ^ v4297)
   t72 = (v4301 * v4297)
   t73 = (v4312 >> 0x3c)
   t74 = (v4321 >> 0x20)
   t75 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t76 = (v4290 | v4096)
   t77 = (v4330 ^ v4308)
   t78 = (v4344 * v4297)
   t79 = (v4351 ^ v4259)
   t80 = (v4375 ^ v4355)
   t81 = (v4377 | v4337)
   t82 = concat(0x0, ((v4497 == 1) ? 0x1 : 0x0))
   t83 = (v4509 ^ v4507)
   t84 = (v4511 * v4507)
   t85 = (v4522 >> 0x3c)
   t86 = (v4531 >> 0x20)
   t87 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t88 = (v4540 ^ v4518)
   t89 = (v4570 * v4507)
   t90 = (v4577 ^ v4362)
   t91 = concat(0x0, ((v4596 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4621)
   t93 = (v4477 * v4622)
   t94 = (v4439 + v4640)
   t95 = (v4680 - v4676)
   t96 = (v4682 + v4475)
   t97 = (v4700 - v4676)
   t98 = (v4707 - v4717)
   t99 = (v4729 + v4721)
  t100 = (v4741 + v4640)
  t101 = (v4690 - v4717)
  t102 = (v4749 + v4717)
  t103 = (v4818 & v4820)
  t104 = (v4822 + v4822)
  t105 = (v4837 + v4820)
  t106 = (v4839 - v4829)
  t107 = (v4847 & v4857)
  t108 = (v4866 >> 0x28)
  t109 = (v4820 >> 0x27)
  t110 = zext<?>(v4882)
  t111 = zext<?>(v4900)
  t112 = (v4849 & v4857)
  t113 = zext<?>(v4924)
  t114 = zext<?>(v4933)
  t115 = (v4934 << 0x28)
  t116 = (v4942 | v4909)
  t117 = (v4976 - v4949)
  t118 = (v4992 + v4984)
  t119 = (v5075 * v5085)
  t120 = (v5077 - v5087)
  t121 = (v5087 + v5054)
  t122 = (v5115 - v5099)
  t123 = (v5122 - v5109)
  t124 = (v5138 + v5130)
  t125 = (v5099 + v4739)
  t126 = (v5148 + v5109)
  t127 = (v5197 * v5085)
  t128 = (v5178 + v5205)
  t129 = (v5211 - v5220)
  t130 = (v5230 + v5222)
  t131 = (v5246 - v5220)
  t132 = (v5253 - v5240)
  t133 = (v5269 + v5261)
  t134 = (v5281 - v5220)
  t135 = (v5288 - v5240)
  t136 = (v5318 + v5310)
  t137 = (v5328 + v5205)
  t138 = (v5336 + v5240)
  t139 = (v6232 ^ v6230)
  t140 = (v6234 * v6230)
  t141 = (v6245 >> 0x3c)
  t142 = (v6254 >> 0x20)
  t143 = (v6256 >> (zext<64>(extract<7:0>(v6247)) & 0x3f))
  t144 = (v6263 ^ v6241)
  t145 = (v6285 * v6230)
  t146 = (v6298 ^ v6296)
  t147 = (v6300 * v6296)
  t148 = (v6311 >> 0x3c)
  t149 = (v6320 >> 0x20)
  t150 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
  t151 = (v6292 ^ v4259)
  t152 = (v6329 ^ v6307)
  t153 = (v6343 * v6296)
  t154 = (v6350 ^ v3936)
  t155 = (v6380 + v6336)
  t156 = (v6668 + v6392)
  t157 = (v6670 * v4622)
  t158 = (v6693 - v6678)
  t159 = (v6716 + v6678)
  t160 = (v6802 - v6809)
  t161 = (v6825 + v6817)
  t162 = -(v7166)
  t163 = (v7176 - v6839)
  t164 = (v7325 + v7315)
  t165 = (v7365 ^ v7361)
  t166 = (v7367 * v7361)
  t167 = (v7378 >> 0x3c)
  t168 = (v7387 >> 0x20)
  t169 = (v7389 >> (zext<64>(extract<7:0>(v7380)) & 0x3f))
  t170 = (v7403 + v7353)
  t171 = (v7396 ^ v7374)
  t172 = (v7413 * v7361)
  t173 = (v7426 ^ v7424)
  t174 = (v7428 * v7424)
  t175 = (v7439 >> 0x3c)
  t176 = (v7448 >> 0x20)
  t177 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
  t178 = (v7457 ^ v7435)
  t179 = (v7464 * v7424)
  t180 = (v7420 ^ v7471)
  t181 = (v7484 ^ v7482)
  t182 = (v7488 * v7482)
  t183 = (v7499 >> 0x3c)
  t184 = (v7508 >> 0x20)
  t185 = (v7510 >> (zext<64>(extract<7:0>(v7501)) & 0x3f))
  t186 = (v7524 ^ v7475)
  t187 = (v7517 ^ v7495)
  t188 = (v7533 * v7482)
  t189 = (v7540 ^ v7471)
  t190 = (v7551 ^ v7544)
  t191 = (v7553 | v7526)
  t192 = concat(extract<63:8>(v7495), ((v7593 == 1) ? 0x1 : 0x0))
  t193 = (v7599 ^ v7597)
  t194 = (v7601 * v7597)
  t195 = (v7612 >> 0x3c)
  t196 = (v7621 >> 0x20)
  t197 = (v7623 >> (zext<64>(extract<7:0>(v7614)) & 0x3f))
  t198 = (v7630 ^ v7608)
  t199 = (v7637 * v7597)
  t200 = concat(extract<63:8>(v7495), 0x0)
  t201 = (v7644 ^ v7471)
  t202 = concat(0x0, ((v7677 == 1) ? 0x1 : 0x0))
  t203 = (v7683 ^ v7681)
  t204 = (v7698 * v7681)
  t205 = (v7709 >> 0x3c)
  t206 = (v7718 >> 0x20)
  t207 = (v7720 >> (zext<64>(extract<7:0>(v7711)) & 0x3f))
  t208 = (v7727 ^ v7705)
  t209 = (v7743 * v7681)
  t210 = (v7750 ^ v7471)
  t211 = (v7315 + v7754)
  t212 = (v7796 + v7788)
  t213 = (v6839 + v2792)
  t214 = (v7830 + v7822)
  t215 = (v7865 - v7867)
  t216 = (v7877 * v7881)
  t217 = (v7883 + v7867)
  t218 = (v7898 - v7896)
  t219 = (v7883 + v7908)
  t220 = (v7879 - v7923)
  t221 = (v7939 - v7896)
  t222 = (v7896 + v7908)
  t223 = (v7941 - v7908)
  t224 = concat(extract<63:8>(v7989), 0xea)
  t225 = concat(extract<63:8>(v7989), 0xeb)
  t226 = concat(extract<63:8>(v8029), 0x1)
  t227 = (v8235 - v8237)
  t228 = (v8239 - v8228)
  t229 = (v8255 + v8247)
  t230 = (v8274 | v8267)
  t231 = (v8257 * v8276)
  t232 = (v8228 + v8296)
  t233 = (v8302 - v8329)
  t234 = (v8339 + v8331)
  t235 = (v8351 - v8329)
  t236 = (v8377 + v8369)
  t237 = (v8387 + v8296)
  t238 = (v8411 + v8403)
  t239 = (v8612 - v8610)
  t240 = (v8647 | v8649)
  t241 = (v8658 - v8651)
  t242 = (v8670 | v8672)
  t243 = (v8674 * v8660)
  t244 = (v8651 + v8681)
  t245 = (v8687 - v8691)
  t246 = (v8701 + v8693)
  t247 = (v8711 * v8651)
  t248 = (v8719 - v8651)
  t249 = (v8729 * v8715)
  t250 = (v8721 + v8731)
  t251 = (v8755 - v8651)
  t252 = (v8765 - v8681)
  t253 = (v8787 - v8651)
  t254 = (v8731 - v8747)
  t255 = (v8813 + v8789)
  t256 = (v8789 - v8805)
  t257 = -(v8880)
  t258 = (v8890 * v8882)
  t259 = (v8880 + v8892)
  t260 = (v8906 - v8898)
  t261 = (v8922 - v8898)
  t262 = (v8898 + v8916)
  t263 = (v8945 - v8937)
  t264 = (v8929 - v8916)
  t265 = (v8975 + v8967)
  t266 = (v8916 + v8892)
  t267 = (v8993 - v8985)
  t268 = (v9064 * v8715)
  t269 = (v9066 + v8651)
  t270 = (v9070 + v8747)
  t271 = (v9272 - v9270)
  t272 = (v9274 * v8276)
  t273 = (v9286 - v9270)
  t274 = (v9270 + v9282)
  t275 = (v9288 - v9282)
  t276 = (v9419 - v9421)
  t277 = (v9443 - v9435)
  t278 = (v9453 + v9445)
  t279 = (v9475 - v9467)
  t280 = (v9485 + v9477)
  t281 = (v9467 + v2792)
  t282 = (v9503 + v9495)
  t283 = (v9538 * v9540)
  t284 = (v9546 * v9540)
  t285 = (v9552 + v9548)
  t286 = (v9548 - v9562)
  t287 = (v9574 + v9566)
  t288 = (v9596 + v9588)
  t289 = (v9618 + v9610)
  t290 = (v9640 + v9632)
  t291 = (v9662 + v9654)
  t292 = (v9542 + v3101)
  t293 = (v9676 + v9562)
  t294 = (v9732 + v9724)
  t295 = (v9734 + v7844)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v2805)
  t381 = extract<55:48>(v2805)
  t382 = extract<47:40>(v2805)
  t383 = extract<39:32>(v2805)
  t384 = extract<31:24>(v2805)
  t385 = extract<23:16>(v2805)
  t386 = extract<15:8>(v2805)
  t387 = extract<63:56>(v3020)
  t388 = extract<55:48>(v3020)
  t389 = extract<47:40>(v3020)
  t390 = extract<39:32>(v3020)
  t391 = extract<31:24>(v3020)
  t392 = extract<23:16>(v3020)
  t393 = extract<15:8>(v3020)
  t394 = extract<31:0>(v2054)
  t395 = extract<63:56>(v3047)
  t396 = extract<55:48>(v3047)
  t397 = extract<47:40>(v3047)
  t398 = extract<39:32>(v3047)
  t399 = extract<63:56>(v3086)
  t400 = extract<55:48>(v3086)
  t401 = extract<47:40>(v3086)
  t402 = extract<39:32>(v3086)
  t403 = extract<31:24>(v3086)
  t404 = extract<23:16>(v3086)
  t405 = extract<15:8>(v3086)
  t406 = extract<63:56>(v3114)
  t407 = extract<55:48>(v3114)
  t408 = extract<47:40>(v3114)
  t409 = extract<39:32>(v3114)
  t410 = extract<31:24>(v3114)
  t411 = extract<23:16>(v3114)
  t412 = extract<15:8>(v3114)
  t413 = extract<63:56>(v3142)
  t414 = extract<55:48>(v3142)
  t415 = extract<47:40>(v3142)
  t416 = extract<39:32>(v3142)
  t417 = extract<31:24>(v3142)
  t418 = extract<23:16>(v3142)
  t419 = extract<15:8>(v3142)
  t420 = extract<63:56>(v3155)
  t421 = extract<55:48>(v3155)
  t422 = extract<47:40>(v3155)
  t423 = extract<39:32>(v3155)
  t424 = extract<31:24>(v3155)
  t425 = extract<23:16>(v3155)
  t426 = extract<15:8>(v3155)
  t427 = extract<63:56>(v3194)
  t428 = extract<55:48>(v3194)
  t429 = extract<47:40>(v3194)
  t430 = extract<39:32>(v3194)
  t431 = extract<31:24>(v3194)
  t432 = extract<23:16>(v3194)
  t433 = extract<15:8>(v3194)
  t434 = extract<63:56>(v2818)
  t435 = extract<55:48>(v2818)
  t436 = extract<47:40>(v2818)
  t437 = extract<39:32>(v2818)
  t438 = extract<31:24>(v2818)
  t439 = extract<23:16>(v2818)
  t440 = extract<15:8>(v2818)
  t441 = extract<15:0>(v3155)
  t442 = extract<15:0>(v3086)
  t443 = extract<63:56>(v3875)
  t444 = extract<55:48>(v3875)
  t445 = extract<47:40>(v3875)
  t446 = extract<39:32>(v3875)
  t447 = extract<31:24>(v3875)
  t448 = extract<23:16>(v3875)
  t449 = extract<15:8>(v3875)
  t450 = extract<63:56>(v3936)
  t451 = extract<55:48>(v3936)
  t452 = extract<47:40>(v3936)
  t453 = extract<39:32>(v3936)
  t454 = extract<31:24>(v3936)
  t455 = extract<23:16>(v3936)
  t456 = extract<15:8>(v3936)
  t457 = extract<63:56>(v4259)
  t458 = extract<55:48>(v4259)
  t459 = extract<47:40>(v4259)
  t460 = extract<39:32>(v4259)
  t461 = extract<31:24>(v4259)
  t462 = extract<23:16>(v4259)
  t463 = extract<15:8>(v4259)
  t464 = (v4581 - v4588)
  t465 = (extract<31:0>(v4619) & extract<31:0>(v4505))
  t466 = extract<63:56>(v4622)
  t467 = extract<55:48>(v4622)
  t468 = extract<47:40>(v4622)
  t469 = extract<39:32>(v4622)
  t470 = extract<31:24>(v4621)
  t471 = extract<23:16>(v4621)
  t472 = extract<15:8>(v4621)
  t473 = extract<63:56>(v4799)
  t474 = extract<55:48>(v4799)
  t475 = extract<47:40>(v4799)
  t476 = extract<39:32>(v4799)
  t477 = extract<31:24>(v4799)
  t478 = extract<23:16>(v4799)
  t479 = extract<15:8>(v4799)
  t480 = (extract<31:0>(v4875) & 0xa524fd)
  t481 = (v4859 - v4890)
  t482 = (extract<31:0>(v4868) + zext<?>(v4894))
  t483 = (v4859 - v4909)
  t484 = (v4900 - (v4882 + zext<?>(v4918)))
  t485 = (v4924 + 0xffd2927e)
  t486 = extract<63:56>(v4949)
  t487 = extract<55:48>(v4949)
  t488 = extract<47:40>(v4949)
  t489 = extract<39:32>(v4949)
  t490 = extract<31:24>(v4949)
  t491 = extract<23:16>(v4949)
  t492 = extract<15:8>(v4949)
  t493 = extract<63:56>(v5364)
  t494 = extract<55:48>(v5364)
  t495 = extract<47:40>(v5364)
  t496 = extract<39:32>(v5364)
  t497 = extract<31:24>(v5364)
  t498 = extract<23:16>(v5364)
  t499 = extract<15:8>(v5364)
  t500 = extract<63:56>(v5414)
  t501 = extract<55:48>(v5414)
  t502 = extract<47:40>(v5414)
  t503 = extract<39:32>(v5414)
  t504 = extract<31:24>(v5414)
  t505 = extract<23:16>(v5414)
  t506 = extract<15:8>(v5414)
  t507 = extract<63:56>(v5842)
  t508 = extract<55:48>(v5842)
  t509 = extract<47:40>(v5842)
  t510 = extract<39:32>(v5842)
  t511 = extract<31:24>(v5842)
  t512 = extract<23:16>(v5842)
  t513 = extract<15:8>(v5842)
  t514 = extract<63:56>(v5954)
  t515 = extract<55:48>(v5954)
  t516 = extract<47:40>(v5954)
  t517 = extract<39:32>(v5954)
  t518 = extract<31:24>(v5954)
  t519 = extract<23:16>(v5954)
  t520 = extract<15:8>(v5954)
  t521 = extract<63:56>(v6384)
  t522 = extract<55:48>(v6384)
  t523 = extract<47:40>(v6384)
  t524 = extract<39:32>(v6384)
  t525 = extract<31:24>(v6384)
  t526 = extract<23:16>(v6384)
  t527 = extract<15:8>(v6384)
  t528 = (v7655 - v7662)
  t529 = extract<63:56>(v7486)
  t530 = extract<55:48>(v7486)
  t531 = extract<47:40>(v7486)
  t532 = extract<39:32>(v7486)
  t533 = extract<31:24>(v7486)
  t534 = extract<23:16>(v7486)
  t535 = extract<15:8>(v7486)
  t536 = extract<63:56>(v7754)
  t537 = extract<55:48>(v7754)
  t538 = extract<47:40>(v7754)
  t539 = extract<39:32>(v7754)
  t540 = extract<31:24>(v7754)
  t541 = extract<23:16>(v7754)
  t542 = extract<15:8>(v7754)
  t543 = extract<63:56>(v7844)
  t544 = extract<55:48>(v7844)
  t545 = extract<47:40>(v7844)
  t546 = extract<39:32>(v7844)
  t547 = extract<31:24>(v7844)
  t548 = extract<23:16>(v7844)
  t549 = extract<15:8>(v7844)
  t550 = extract<63:56>(v7852)
  t551 = extract<55:48>(v7852)
  t552 = extract<47:40>(v7852)
  t553 = extract<39:32>(v7852)
  t554 = extract<31:24>(v7852)
  t555 = extract<23:16>(v7852)
  t556 = extract<15:8>(v7852)
  t557 = extract<63:56>(v8029)
  t558 = extract<55:48>(v8029)
  t559 = extract<47:40>(v8029)
  t560 = extract<39:32>(v8029)
  t561 = extract<31:24>(v8029)
  t562 = extract<23:16>(v8029)
  t563 = extract<15:8>(v8029)
  t564 = extract<63:56>(v8276)
  t565 = extract<55:48>(v8276)
  t566 = extract<47:40>(v8276)
  t567 = extract<39:32>(v8276)
  t568 = extract<31:24>(v8276)
  t569 = extract<23:16>(v8276)
  t570 = extract<15:8>(v8276)
  t571 = extract<63:56>(v8436)
  t572 = extract<55:48>(v8436)
  t573 = extract<47:40>(v8436)
  t574 = extract<39:32>(v8436)
  t575 = extract<31:24>(v8436)
  t576 = extract<23:16>(v8436)
  t577 = extract<15:8>(v8436)
  t578 = extract<63:56>(v8628)
  t579 = extract<55:48>(v8628)
  t580 = extract<47:40>(v8628)
  t581 = extract<39:32>(v8628)
  t582 = extract<31:24>(v8628)
  t583 = extract<23:16>(v8628)
  t584 = extract<15:8>(v8628)
  t585 = extract<63:56>(v8857)
  t586 = extract<55:48>(v8857)
  t587 = extract<47:40>(v8857)
  t588 = extract<39:32>(v8857)
  t589 = extract<31:24>(v8857)
  t590 = extract<23:16>(v8857)
  t591 = extract<15:8>(v8857)
  t592 = extract<63:56>(v9045)
  t593 = extract<55:48>(v9045)
  t594 = extract<47:40>(v9045)
  t595 = extract<39:32>(v9045)
  t596 = extract<31:24>(v9045)
  t597 = extract<23:16>(v9045)
  t598 = extract<15:8>(v9045)
  t599 = extract<63:56>(v9090)
  t600 = extract<55:48>(v9090)
  t601 = extract<47:40>(v9090)
  t602 = extract<39:32>(v9090)
  t603 = extract<31:24>(v9090)
  t604 = extract<23:16>(v9090)
  t605 = extract<15:8>(v9090)
  t606 = extract<63:56>(v9155)
  t607 = extract<55:48>(v9155)
  t608 = extract<47:40>(v9155)
  t609 = extract<39:32>(v9155)
  t610 = extract<31:24>(v9155)
  t611 = extract<23:16>(v9155)
  t612 = extract<15:8>(v9155)
  t613 = extract<63:56>(v9316)
  t614 = extract<55:48>(v9316)
  t615 = extract<47:40>(v9316)
  t616 = extract<39:32>(v9316)
  t617 = extract<31:24>(v9316)
  t618 = extract<23:16>(v9316)
  t619 = extract<15:8>(v9316)
  t620 = extract<63:56>(v9519)
  t621 = extract<55:48>(v9519)
  t622 = extract<47:40>(v9519)
  t623 = extract<39:32>(v9519)
  t624 = extract<31:24>(v9519)
  t625 = extract<23:16>(v9519)
  t626 = extract<15:8>(v9519)
  t627 = extract<7:0>(v9808)
  t628 = (0x2 * extract<7:0>(v9808))
  t629 = (0x3 * extract<7:0>(v9808))
  t630 = (0x4 * extract<7:0>(v9808))
  t631 = (0x5 * extract<7:0>(v9808))
  t632 = (0x6 * extract<7:0>(v9808))
  t633 = (0x7 * extract<7:0>(v9808))
  t634 = (0x8 * extract<7:0>(v9808))
  t635 = (0x9 * extract<7:0>(v9808))
  t636 = (0xa * extract<7:0>(v9808))
  t637 = (0xb * extract<7:0>(v9808))
  t638 = (0xc * extract<7:0>(v9808))
  t639 = (0xd * extract<7:0>(v9808))
  t640 = (0xe * extract<7:0>(v9808))
  t641 = (0xf * extract<7:0>(v9808))
  t642 = (0x10 * extract<7:0>(v9808))
  t643 = (0x11 * extract<7:0>(v9808))
  t644 = (0x12 * extract<7:0>(v9808))
  t645 = (0x13 * extract<7:0>(v9808))
  t646 = (0x14 * extract<7:0>(v9808))
  t647 = (0x15 * extract<7:0>(v9808))
  t648 = (0x16 * extract<7:0>(v9808))
  t649 = (0x17 * extract<7:0>(v9808))
  t650 = (0x18 * extract<7:0>(v9808))
  t651 = (0x19 * extract<7:0>(v9808))
  t652 = (0x1a * extract<7:0>(v9808))
  t653 = (0x1b * extract<7:0>(v9808))
  t654 = (0x1c * extract<7:0>(v9808))
  t655 = (0x1d * extract<7:0>(v9808))
  t656 = (0x1e * extract<7:0>(v9808))
  t657 = (0x1f * extract<7:0>(v9808))
  t658 = (0x20 * extract<7:0>(v9808))
  t659 = (0x21 * extract<7:0>(v9808))
  t660 = (0x22 * extract<7:0>(v9808))
  t661 = (0x23 * extract<7:0>(v9808))
  t662 = (0x24 * extract<7:0>(v9808))
  t663 = (0x25 * extract<7:0>(v9808))
  t664 = (0x26 * extract<7:0>(v9808))
  t665 = (0x27 * extract<7:0>(v9808))
  t666 = (0x28 * extract<7:0>(v9808))
  t667 = (0x29 * extract<7:0>(v9808))
  t668 = (0x2a * extract<7:0>(v9808))
  t669 = (0x2b * extract<7:0>(v9808))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142973787: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14225094e: mov rbp, rsp
    rbp = v2770;

    // 0x142250958: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142250963: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14225096c: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14225097b: mov rcx, rax
    rcx = v2820;

    // 0x14225097e: mov r15, rax
    r15 = v2820;

    // 0x142250981: sub rcx, r9
    rcx = t1;

    // 0x142250984: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14225099e: mov r8, rdx
    r8 = v2853;

    // 0x1422509cd: mov rdi, rdx
    rdi = v2915;

    // 0x1422509e4: mov rax, rcx
    rax = v2826;

    // 0x1422509e7: sub rax, rsi
    rax = t2;

    // 0x1422509f4: add rdx, rax
    rdx = t3;

    // 0x1422509f7: mov rax, rdi
    rax = v2917;

    // 0x1422509fa: or rax, r8
    rax = v2959;

    // 0x1422509fd: imul rdx, rax
    rdx = v2951;

    // 0x142250a01: add rsi, r9
    rsi = t4;

    // 0x142250a04: add rsi, rdx
    rsi = t5;

    // 0x142250a07: mov rdx, rax
    rdx = v2961;

    // 0x142250a0a: imul rdx, rcx
    rdx = v2826;

    // 0x142250a26: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142250a3e: mov edi, dword ptr [r12 + 0x50]
    rdi = t6;

    // 0x142250a62: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142250a71: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142250a79: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142250a88: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142250a97: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142250aa3: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x142250aab: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142250aba: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142250ae7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142250b35: mov rdi, rcx
    rdi = v2826;

    // 0x142250b38: sub rdi, rsi
    rdi = t7;

    // 0x142250b45: add r8, rdi
    r8 = t8;

    // 0x142250b48: imul r8, rax
    r8 = v3260;

    // 0x142250b4c: add rsi, r9
    rsi = t9;

    // 0x142250b4f: add rsi, r8
    rsi = t10;

    // 0x142250b6e: mov rdi, rcx
    rdi = v2826;

    // 0x142250b71: sub rdi, rsi
    rdi = t11;

    // 0x142250b7e: add r8, rdi
    r8 = t12;

    // 0x142250b81: imul r8, rax
    r8 = v3313;

    // 0x142250b85: add rsi, r9
    rsi = t13;

    // 0x142250b88: add rsi, r8
    rsi = t14;

    // 0x142250baa: mov rdi, r15
    rdi = v3354;

    // 0x142250bbd: imul r8, rax
    r8 = v3374;

    // 0x142250be3: mov rdi, r15
    rdi = v3354;

    // 0x142250bf6: imul r8, rax
    r8 = v3444;

    // 0x142250c1c: mov rdi, r15
    rdi = v3354;

    // 0x142250c2f: imul r8, rax
    r8 = v3514;

    // 0x142250c55: mov rdi, r15
    rdi = v3354;

    // 0x142250c68: imul r8, rax
    r8 = v3584;

    // 0x142250c99: sub rcx, rdx
    rcx = t15;

    // 0x142250ca6: add rsi, rcx
    rsi = t16;

    // 0x142250ca9: imul rsi, rax
    rsi = v3668;

    // 0x142250cad: add rdx, r9
    rdx = t17;

    // 0x142250cb0: add rdx, rsi
    rdx = t18;

    // 0x142250ccf: mov rdx, r15
    rdx = v3354;

    // 0x142250cd6: mov rcx, r15
    rcx = v3354;

    // 0x142250ce9: imul rsi, rax
    rsi = v3737;

    // 0x142250d3d: mov rdi, rdx
    rdi = v3712;

    // 0x142250d4d: mov r9, rbx
    r9 = v3140;

    // 0x142250d50: mov r10, rbx
    r10 = v3140;

    // 0x142250d53: xor r10, r8
    r10 = t19;

    // 0x142250d56: imul r10, r8
    r10 = t20;

    // 0x142250d5a: mov rcx, r10
    rcx = v3886;

    // 0x142250d5d: shr rcx, 0x3c
    rcx = t21;

    // 0x142250d61: mov rbx, r10
    rbx = v3886;

    // 0x142250d64: shr rbx, 0x20
    rbx = t22;

    // 0x142250d68: shr rbx, cl
    rbx = t23;

    // 0x142250d78: imul rsi, rax
    rsi = v3917;

    // 0x142250d7c: xor rbx, r10
    rbx = t24;

    // 0x142250d7f: imul rbx, r8
    rbx = t25;

    // 0x142250d8d: mov r8, r9
    r8 = v3875;

    // 0x142250d90: xor r8, rdi
    r8 = t26;

    // 0x142250d93: imul r8, rdi
    r8 = t27;

    // 0x142250d97: mov rcx, r8
    rcx = v3951;

    // 0x142250d9a: shr rcx, 0x3c
    rcx = t28;

    // 0x142250d9e: mov rax, r8
    rax = v3951;

    // 0x142250da1: shr rax, 0x20
    rax = t29;

    // 0x142250da5: shr rax, cl
    rax = t30;

    // 0x142250da8: xor rax, r8
    rax = t31;

    // 0x142250dab: imul rax, rdi
    rax = t32;

    // 0x142250daf: xor rax, rbx
    rax = t33;

    // 0x142250dbc: mov r8, r9
    r8 = v3875;

    // 0x142250dc6: xor r8, rdi
    r8 = t34;

    // 0x142250dc9: imul r8, rdi
    r8 = t35;

    // 0x142250dcd: mov rcx, r8
    rcx = v4020;

    // 0x142250dd0: shr rcx, 0x3c
    rcx = t36;

    // 0x142250dd4: mov r10, r8
    r10 = v4020;

    // 0x142250dd7: shr r10, 0x20
    r10 = t37;

    // 0x142250ddb: shr r10, cl
    r10 = t38;

    // 0x142250de8: xor rcx, rax
    rcx = t39;

    // 0x142250deb: xor r10, r8
    r10 = t40;

    // 0x142250dee: imul r10, rdi
    r10 = t41;

    // 0x142250df2: xor r10, rbx
    r10 = t42;

    // 0x142250e03: xor rdx, r10
    rdx = t43;

    // 0x142250e06: or rdx, rcx
    rdx = t44;

    // 0x142250e13: mov r8, r9
    r8 = v3875;

    // 0x142250e16: xor r8, rdi
    r8 = t45;

    // 0x142250e19: imul r8, rdi
    r8 = t46;

    // 0x142250e1d: mov rcx, r8
    rcx = v4114;

    // 0x142250e20: shr rcx, 0x3c
    rcx = t47;

    // 0x142250e24: mov r10, r8
    r10 = v4114;

    // 0x142250e27: shr r10, 0x20
    r10 = t48;

    // 0x142250e2b: shr r10, cl
    r10 = t49;

    // 0x142250e2e: xor r10, r8
    r10 = t50;

    // 0x142250e31: imul r10, rdi
    r10 = t51;

    // 0x142250e35: xor r10, rbx
    r10 = t52;

    // 0x142250e42: xor rdi, r10
    rdi = t53;

    // 0x142250e4f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3142;

    // 0x142250e56: mov r10, r9
    r10 = v4172;

    // 0x142250e59: xor r10, r8
    r10 = t54;

    // 0x142250e5c: imul r10, r8
    r10 = t55;

    // 0x142250e60: mov rcx, r10
    rcx = v4183;

    // 0x142250e63: shr rcx, 0x3c
    rcx = t56;

    // 0x142250e67: mov rax, r10
    rax = v4183;

    // 0x142250e6a: shr rax, 0x20
    rax = t57;

    // 0x142250e6e: shr rax, cl
    rax = t58;

    // 0x142250e7b: mov rbx, r9
    rbx = v4172;

    // 0x142250e7e: xor rbx, r11
    rbx = t59;

    // 0x142250e81: imul rbx, r11
    rbx = t60;

    // 0x142250e85: mov rcx, rbx
    rcx = v4223;

    // 0x142250e88: shr rcx, 0x3c
    rcx = t61;

    // 0x142250e8c: mov r14, rbx
    r14 = v4223;

    // 0x142250e8f: shr r14, 0x20
    r14 = t62;

    // 0x142250e93: shr r14, cl
    r14 = t63;

    // 0x142250e96: xor rax, r10
    rax = t64;

    // 0x142250e99: imul rax, r8
    rax = t65;

    // 0x142250e9d: xor r14, rbx
    r14 = t66;

    // 0x142250ea0: imul r14, r11
    r14 = t67;

    // 0x142250ea4: xor r14, rax
    r14 = t68;

    // 0x142250eb1: xor r8, r14
    r8 = t69;

    // 0x142250eb4: or r8, rdi
    r8 = t70;

    // 0x142250ec1: mov r10, r9
    r10 = v4172;

    // 0x142250ec4: xor r10, rdi
    r10 = t71;

    // 0x142250ec7: imul r10, rdi
    r10 = t72;

    // 0x142250ecb: mov rcx, r10
    rcx = v4308;

    // 0x142250ece: shr rcx, 0x3c
    rcx = t73;

    // 0x142250ed2: mov r11, r10
    r11 = v4308;

    // 0x142250ed5: shr r11, 0x20
    r11 = t74;

    // 0x142250ed9: shr r11, cl
    r11 = t75;

    // 0x142250edc: or r8, rdx
    r8 = t76;

    // 0x142250edf: xor r11, r10
    r11 = t77;

    // 0x142250ee2: imul r11, rdi
    r11 = t78;

    // 0x142250ee6: xor r11, rax
    r11 = t79;

    // 0x142250ee9: mov rdx, rax
    rdx = v4259;

    // 0x142250efa: xor rcx, r11
    rcx = t80;

    // 0x142250f29: mov r15, qword ptr [rbp - 0x68]
    r15 = v2834;

    // 0x142250f50: or rcx, r8
    rcx = t81;

    // 0x142250f66: sete bl
    rbx = t82;

    // 0x142250f73: mov r10, r9
    r10 = v4172;

    // 0x142250f76: xor r10, r8
    r10 = t83;

    // 0x142250f79: imul r10, r8
    r10 = t84;

    // 0x142250f7d: mov rcx, r10
    rcx = v4518;

    // 0x142250f80: shr rcx, 0x3c
    rcx = t85;

    // 0x142250f84: mov r14, r10
    r14 = v4518;

    // 0x142250f87: shr r14, 0x20
    r14 = t86;

    // 0x142250f8b: shr r14, cl
    r14 = t87;

    // 0x142250f98: mov r9, qword ptr [rbp - 0x20]
    r9 = v3757;

    // 0x142250fa1: xor r14, r10
    r14 = t88;

    // 0x142250fa4: imul r14, r8
    r14 = t89;

    // 0x142250fa8: xor r14, rdx
    r14 = t90;

    // 0x142250fc1: sete cl
    rcx = t91;

    // 0x142250fc4: and ecx, ebx
    rcx = t92;

    // 0x142250fca: imul rax, rcx
    rax = t93;

    // 0x142250fe0: mov rdi, rdx
    rdi = v4661;

    // 0x142250fe7: lea rdx, [r11 + rax]
    rdx = t94;

    // 0x142250feb: mov r10, qword ptr [rbp - 0x30]
    r10 = v3354;

    // 0x142250fef: mov rcx, r10
    rcx = v4678;

    // 0x142250ff2: sub rcx, rdx
    rcx = t95;

    // 0x142250ff5: add rcx, r13
    rcx = t96;

    // 0x142251005: sub rsi, rdx
    rsi = t97;

    // 0x142251008: mov rdx, rcx
    rdx = v4690;

    // 0x14225100b: imul rdx, rdi
    rdx = v4715;

    // 0x14225100f: sub rsi, rdx
    rsi = t98;

    // 0x14225101c: add rdi, rsi
    rdi = t99;

    // 0x14225101f: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3099;

    // 0x142251029: add r11, rax
    r11 = t100;

    // 0x14225102c: sub rcx, rdx
    rcx = t101;

    // 0x14225102f: add r11, rdx
    r11 = t102;

    // 0x142251037: sub rcx, rdi
    rcx = v4757;

    // 0x14225103a: add r11, rdi
    r11 = v4765;

    // 0x14225103d: mov r13, qword ptr [rbp - 8]
    r13 = v2853;

    // 0x142251045: add r11, rcx
    r11 = v4785;

    // 0x142251056: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3086;

    // 0x14225105d: and rcx, rsi
    rcx = t103;

    // 0x142251060: add rcx, rcx
    rcx = t104;

    // 0x14225106d: add rax, rsi
    rax = t105;

    // 0x142251070: mov rdx, rax
    rdx = v4839;

    // 0x142251073: sub rax, rcx
    rax = t106;

    // 0x142251080: and rdx, rcx
    rdx = t107;

    // 0x142251083: mov r9, rsi
    r9 = v4820;

    // 0x142251086: shr r9, 0x28
    r9 = t108;

    // 0x14225108a: shr rsi, 0x27
    rsi = t109;

    // 0x14225108e: and esi, 0xa524fd
    rsi = t110;

    // 0x1422510a1: adc r9d, 0
    r9 = t111;

    // 0x1422510a5: and rax, rcx
    rax = t112;

    // 0x1422510ab: sbb r9d, esi
    r9 = t113;

    // 0x1422510ae: add r9d, 0xffd2927e
    r9 = t114;

    // 0x1422510b5: shl r9, 0x28
    r9 = t115;

    // 0x1422510b9: or r9, rax
    r9 = t116;

    // 0x1422510d7: sub rax, r9
    rax = t117;

    // 0x1422510e4: add r14, rax
    r14 = t118;

    // 0x1422510f4: mov rcx, rbx
    rcx = v4739;

    // 0x142251122: mov rdi, r15
    rdi = v4437;

    // 0x142251132: mov r11, qword ptr [rbp - 0x28]
    r11 = v4448;

    // 0x14225113d: mov r8, qword ptr [rbp - 0x20]
    r8 = v4622;

    // 0x142251141: imul r15, r8
    r15 = t119;

    // 0x142251145: sub rax, r15
    rax = t120;

    // 0x142251148: add r15, rcx
    r15 = t121;

    // 0x14225114b: mov r10, qword ptr [rbp - 0x38]
    r10 = v4661;

    // 0x14225114f: imul rax, r10
    rax = v5091;

    // 0x142251160: sub rcx, r15
    rcx = t122;

    // 0x142251163: sub rcx, rax
    rcx = t123;

    // 0x142251170: add rdx, rcx
    rdx = t124;

    // 0x142251173: add r15, rbx
    r15 = t125;

    // 0x142251176: add r15, rax
    r15 = t126;

    // 0x14225117d: add r15, rdx
    r15 = v5156;

    // 0x14225118d: mov rdx, r11
    rdx = v5073;

    // 0x1422511a0: imul rax, r8
    rax = t127;

    // 0x1422511b1: mov r11, rdi
    r11 = v5061;

    // 0x1422511b4: lea rsi, [r9 + rax]
    rsi = t128;

    // 0x1422511b8: sub rdx, rsi
    rdx = t129;

    // 0x1422511c5: add rcx, rdx
    rcx = t130;

    // 0x1422511c8: imul rcx, r10
    rcx = v5232;

    // 0x1422511d9: sub rdx, rsi
    rdx = t131;

    // 0x1422511dc: sub rdx, rcx
    rdx = t132;

    // 0x1422511e9: add rdi, rdx
    rdi = t133;

    // 0x1422511f9: sub rdx, rsi
    rdx = t134;

    // 0x1422511fc: mov r8, qword ptr [rbp - 0x18]
    r8 = v2885;

    // 0x142251204: sub rdx, rcx
    rdx = t135;

    // 0x142251207: sub rdx, rdi
    rdx = v5302;

    // 0x142251214: add rsi, rdx
    rsi = t136;

    // 0x14225121a: add r9, rax
    r9 = t137;

    // 0x14225121d: add r9, rcx
    r9 = t138;

    // 0x142251220: add r9, rdi
    r9 = v5344;

    // 0x142251227: add r9, rsi
    r9 = v5352;

    // 0x142251236: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3127;

    // 0x14225123a: mov r10, rsi
    r10 = v5385;

    // 0x14225124b: add r14, qword ptr [rbp - 0xc0]
    r14 = v4949;

    // 0x142251256: mov rax, qword ptr [rbp - 0x10]
    rax = v5033;

    // 0x142251281: mov r12, r11
    r12 = v5470;

    // 0x142251296: add r12, rax
    r12 = v5494;

    // 0x1422512a0: mov rax, rdx
    rax = v5517;

    // 0x1422512a7: add rax, r12
    rax = v5509;

    // 0x1422512bb: mov r13, rax
    r13 = v5530;

    // 0x142251339: mov r10, qword ptr [rbp - 0x70]
    r10 = v3127;

    // 0x142251364: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5540;

    // 0x14225137c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4799;

    // 0x142251380: mov r10, qword ptr [rbp - 0x30]
    r10 = v5414;

    // 0x1422513c2: mov r10, qword ptr [rbp - 0x10]
    r10 = v5435;

    // 0x1422513c6: mov r11, qword ptr [r10 + rdi]
    r11 = v5842;

    // 0x1422513d8: mov rdi, qword ptr [rdi + r15]
    rdi = v5842;

    // 0x14225141b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3101;

    // 0x142251422: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5452;

    // 0x14225143a: mov r13, qword ptr [rbp - 0x38]
    r13 = v4661;

    // 0x14225143e: imul rax, r13
    rax = v6089;

    // 0x142251442: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4395;

    // 0x14225144f: mov rsi, rdx
    rsi = v6121;

    // 0x142251469: mov r8, qword ptr [rbp - 0x68]
    r8 = v2834;

    // 0x142251476: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2885;

    // 0x14225147e: sub rsi, rdx
    rsi = v6160;

    // 0x142251491: add rax, rdx
    rax = v6192;

    // 0x1422514a6: add rdx, rdi
    rdx = v6210;

    // 0x1422514b3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3142;

    // 0x1422514ba: xor rdi, rsi
    rdi = t139;

    // 0x1422514bd: imul rdi, rsi
    rdi = t140;

    // 0x1422514c1: mov rcx, rdi
    rcx = v6241;

    // 0x1422514c4: shr rcx, 0x3c
    rcx = t141;

    // 0x1422514c8: mov rax, rdi
    rax = v6241;

    // 0x1422514cb: shr rax, 0x20
    rax = t142;

    // 0x1422514cf: shr rax, cl
    rax = t143;

    // 0x1422514dc: mov r9, qword ptr [rbp - 0x88]
    r9 = v5364;

    // 0x1422514e7: xor rax, rdi
    rax = t144;

    // 0x1422514ea: imul rax, rsi
    rax = t145;

    // 0x1422514f8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3875;

    // 0x1422514ff: xor rsi, rdx
    rsi = t146;

    // 0x142251502: imul rsi, rdx
    rsi = t147;

    // 0x142251506: mov rcx, rsi
    rcx = v6307;

    // 0x142251509: shr rcx, 0x3c
    rcx = t148;

    // 0x14225150d: mov rdi, rsi
    rdi = v6307;

    // 0x142251510: shr rdi, 0x20
    rdi = t149;

    // 0x142251514: shr rdi, cl
    rdi = t150;

    // 0x142251517: xor rax, qword ptr [rbp - 0x50]
    rax = t151;

    // 0x14225151b: xor rdi, rsi
    rdi = t152;

    // 0x14225151e: imul rdi, rdx
    rdi = t153;

    // 0x142251522: xor rdi, qword ptr [rbp - 0x58]
    rdi = t154;

    // 0x142251529: mov r15, r8
    r15 = v6143;

    // 0x142251538: add rdi, rax
    rdi = t155;

    // 0x14225153b: mov r10, rdi
    r10 = v6384;

    // 0x14225154c: mov r9, qword ptr [rbp - 0x70]
    r9 = v3127;

    // 0x142251550: mov rsi, r9
    rsi = v6407;

    // 0x142251553: xor rsi, rdx
    rsi = v6405;

    // 0x14225155a: mov rcx, rsi
    rcx = v6418;

    // 0x142251561: mov rax, rsi
    rax = v6418;

    // 0x142251575: mov r8, r9
    r8 = v6407;

    // 0x142251578: mov r14, r9
    r14 = v6407;

    // 0x14225157b: xor r8, rdi
    r8 = v6447;

    // 0x142251582: mov rcx, r8
    rcx = v6460;

    // 0x142251589: mov r9, r8
    r9 = v6460;

    // 0x1422515bb: mov rdi, r14
    rdi = v6451;

    // 0x1422515be: xor rdi, rsi
    rdi = v6527;

    // 0x1422515c5: mov rcx, rdi
    rcx = v6538;

    // 0x1422515cc: mov r8, rdi
    r8 = v6538;

    // 0x1422515f7: mov r8, r14
    r8 = v6451;

    // 0x1422515fa: xor r8, rdi
    r8 = v6594;

    // 0x142251601: mov rcx, r8
    rcx = v6605;

    // 0x142251608: mov r9, r8
    r9 = v6605;

    // 0x142251636: add rdi, r10
    rdi = t156;

    // 0x142251639: imul rdi, qword ptr [rbp - 0x20]
    rdi = t157;

    // 0x14225163e: mov r9, r13
    r9 = v6097;

    // 0x142251651: sub rdx, rdi
    rdx = t158;

    // 0x14225165c: imul rdx, r8
    rdx = v6695;

    // 0x14225166e: mov r10, rcx
    r10 = v6731;

    // 0x14225167f: mov r8, r14
    r8 = v6451;

    // 0x142251682: xor r8, rsi
    r8 = v6751;

    // 0x142251689: mov rcx, r8
    rcx = v6762;

    // 0x142251690: mov r9, r8
    r9 = v6762;

    // 0x1422516a4: add rdx, rdi
    rdx = t159;

    // 0x1422516a7: sub r9, rdx
    r9 = t160;

    // 0x1422516b4: add r8, r9
    r8 = t161;

    // 0x1422516bb: add r8, rdx
    r8 = v6809;

    // 0x1422516c8: mov rsi, r14
    rsi = v6451;

    // 0x1422516cb: xor rsi, rdx
    rsi = v6847;

    // 0x1422516d2: mov rcx, rsi
    rcx = v6858;

    // 0x1422516d9: mov rax, rsi
    rax = v6858;

    // 0x1422516ed: mov r9, r14
    r9 = v6451;

    // 0x1422516f0: xor r9, rdi
    r9 = v6887;

    // 0x1422516f7: mov rcx, r9
    rcx = v6898;

    // 0x1422516fe: mov r10, r9
    r10 = v6898;

    // 0x142251726: mov r13, rcx
    r13 = v6958;

    // 0x14225173a: mov rsi, r14
    rsi = v6451;

    // 0x14225173d: xor rsi, rdx
    rsi = v6978;

    // 0x142251744: mov rcx, rsi
    rcx = v6989;

    // 0x14225174b: mov rdi, rsi
    rdi = v6989;

    // 0x14225177d: mov rsi, r14
    rsi = v6451;

    // 0x142251780: mov r10, r14
    r10 = v6451;

    // 0x142251783: xor rsi, rdx
    rsi = v7056;

    // 0x14225178a: mov rcx, rsi
    rcx = v7069;

    // 0x142251791: mov r9, rsi
    r9 = v7069;

    // 0x1422517b2: mov r9, rcx
    r9 = v7118;

    // 0x1422517bc: mov rdx, r15
    rdx = v6363;

    // 0x1422517c7: mov rdi, rbx
    rdi = v6168;

    // 0x1422517ce: mov rbx, r15
    rbx = v6363;

    // 0x1422517d1: mov rsi, r8
    rsi = v6839;

    // 0x1422517d4: neg rsi
    rsi = t162;

    // 0x1422517e1: sub r15, r8
    r15 = t163;

    // 0x1422517fa: mov r9, rdx
    r9 = v7224;

    // 0x142251807: xor r10, rdx
    r10 = v7228;

    // 0x14225180e: mov rcx, r10
    rcx = v7237;

    // 0x142251815: mov r14, r10
    r14 = v7237;

    // 0x142251837: mov r10, rsi
    r10 = v7168;

    // 0x14225183a: sub r10, r15
    r10 = v7313;

    // 0x14225184a: add rax, r10
    rax = t164;

    // 0x142251851: add r15, rax
    r15 = v7341;

    // 0x142251854: sub rsi, r15
    rsi = v7168;

    // 0x142251861: mov r9, r11
    r9 = v5948;

    // 0x142251864: mov r12, r11
    r12 = v5948;

    // 0x142251867: xor r12, r14
    r12 = t165;

    // 0x14225186a: imul r12, r14
    r12 = t166;

    // 0x14225186e: mov rcx, r12
    rcx = v7374;

    // 0x142251871: shr rcx, 0x3c
    rcx = t167;

    // 0x142251875: mov r11, r12
    r11 = v7374;

    // 0x142251878: shr r11, 0x20
    r11 = t168;

    // 0x14225187c: shr r11, cl
    r11 = t169;

    // 0x142251889: add rdx, rsi
    rdx = t170;

    // 0x14225188c: xor r11, r12
    r11 = t171;

    // 0x14225188f: imul r11, r14
    r11 = t172;

    // 0x14225189d: mov r12, r9
    r12 = v7363;

    // 0x1422518a0: xor r12, rsi
    r12 = t173;

    // 0x1422518a3: imul r12, rsi
    r12 = t174;

    // 0x1422518a7: mov rcx, r12
    rcx = v7435;

    // 0x1422518aa: shr rcx, 0x3c
    rcx = t175;

    // 0x1422518ae: mov r14, r12
    r14 = v7435;

    // 0x1422518b1: shr r14, 0x20
    r14 = t176;

    // 0x1422518b5: shr r14, cl
    r14 = t177;

    // 0x1422518b8: xor r14, r12
    r14 = t178;

    // 0x1422518bb: imul r14, rsi
    r14 = t179;

    // 0x1422518bf: xor r11, r14
    r11 = t180;

    // 0x1422518cc: mov r12, r9
    r12 = v7363;

    // 0x1422518cf: mov rdi, r9
    rdi = v7363;

    // 0x1422518d2: xor r12, rsi
    r12 = t181;

    // 0x1422518d5: imul r12, rsi
    r12 = t182;

    // 0x1422518d9: mov rcx, r12
    rcx = v7495;

    // 0x1422518dc: shr rcx, 0x3c
    rcx = t183;

    // 0x1422518e0: mov r13, r12
    r13 = v7495;

    // 0x1422518e3: shr r13, 0x20
    r13 = t184;

    // 0x1422518e7: shr r13, cl
    r13 = t185;

    // 0x1422518f4: xor rcx, r11
    rcx = t186;

    // 0x1422518f7: xor r13, r12
    r13 = t187;

    // 0x1422518fa: imul r13, rsi
    r13 = t188;

    // 0x1422518fe: xor r13, r14
    r13 = t189;

    // 0x14225190b: xor rsi, r13
    rsi = t190;

    // 0x142251911: mov r9, qword ptr [rbp - 8]
    r9 = v2853;

    // 0x142251924: or rsi, rcx
    rsi = t191;

    // 0x142251927: sete r12b
    r12 = t192;

    // 0x142251935: mov r11, rdi
    r11 = v7486;

    // 0x142251938: xor r11, rsi
    r11 = t193;

    // 0x14225193b: imul r11, rsi
    r11 = t194;

    // 0x14225193f: mov rcx, r11
    rcx = v7608;

    // 0x142251942: shr rcx, 0x3c
    rcx = t195;

    // 0x142251946: mov r13, r11
    r13 = v7608;

    // 0x142251949: shr r13, 0x20
    r13 = t196;

    // 0x14225194d: shr r13, cl
    r13 = t197;

    // 0x142251950: xor r13, r11
    r13 = t198;

    // 0x142251953: imul r13, rsi
    r13 = t199;

    // 0x142251957: and r12b, r9b
    r12 = t200;

    // 0x14225195a: xor r13, r14
    r13 = t201;

    // 0x14225196d: sete r9b
    r9 = t202;

    // 0x14225197b: mov rsi, rdi
    rsi = v7486;

    // 0x14225197e: mov r11, rdi
    r11 = v7486;

    // 0x142251988: xor rsi, r13
    rsi = t203;

    // 0x14225198b: imul rsi, r13
    rsi = t204;

    // 0x14225198f: mov rcx, rsi
    rcx = v7705;

    // 0x142251992: shr rcx, 0x3c
    rcx = t205;

    // 0x142251996: mov rdi, rsi
    rdi = v7705;

    // 0x142251999: shr rdi, 0x20
    rdi = t206;

    // 0x14225199d: shr rdi, cl
    rdi = t207;

    // 0x1422519a7: xor rdi, rsi
    rdi = t208;

    // 0x1422519aa: imul rdi, r13
    rdi = t209;

    // 0x1422519ae: xor rdi, r14
    rdi = t210;

    // 0x1422519b8: add r10, rdi
    r10 = t211;

    // 0x1422519bb: sub r10, rax
    r10 = v7772;

    // 0x1422519be: sub r10, rdx
    r10 = v7780;

    // 0x1422519cb: add rax, r10
    rax = t212;

    // 0x1422519ce: add r8, qword ptr [rbp - 0xf8]
    r8 = t213;

    // 0x1422519d5: add r8, r15
    r8 = v7806;

    // 0x1422519d8: add r8, rdx
    r8 = v7814;

    // 0x1422519e5: add rcx, r8
    rcx = t214;

    // 0x1422519ec: add rcx, rax
    rcx = v7832;

    // 0x1422519ef: mov r8, rcx
    r8 = v7844;

    // 0x1422519f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1422519fa: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5954;

    // 0x1422519fe: sub rcx, rdx
    rcx = t215;

    // 0x142251a01: mov rax, rcx
    rax = v7869;

    // 0x142251a04: mov rsi, rcx
    rsi = v7869;

    // 0x142251a07: mov r10, qword ptr [rbp - 0x20]
    r10 = v4622;

    // 0x142251a0b: imul rax, r10
    rax = t216;

    // 0x142251a0f: mov r15, qword ptr [rbp - 0x38]
    r15 = v6731;

    // 0x142251a13: or r15, qword ptr [rbp - 0x10]
    r15 = v6703;

    // 0x142251a17: lea rcx, [rax + rdx]
    rcx = t217;

    // 0x142251a1b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3033;

    // 0x142251a22: sub rdx, rcx
    rdx = t218;

    // 0x142251a25: imul rdx, r15
    rdx = v7900;

    // 0x142251a30: add rax, rdx
    rax = t219;

    // 0x142251a33: sub rsi, rax
    rsi = t220;

    // 0x142251a36: mov rax, r11
    rax = v7685;

    // 0x142251a39: sub rax, rcx
    rax = t221;

    // 0x142251a3c: add rcx, rdx
    rcx = t222;

    // 0x142251a3f: sub rax, rdx
    rax = t223;

    // 0x142251a42: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7266;

    // 0x142251a46: or rdx, qword ptr [rbp - 0x50]
    rdx = v7186;

    // 0x142251a55: add rcx, rsi
    rcx = v7949;

    // 0x142251a58: sub rax, rsi
    rax = v7957;

    // 0x142251a5b: mov rdx, r9
    rdx = v7736;

    // 0x142251a5e: or rdx, rbx
    rdx = v7571;

    // 0x142251a69: add rax, rcx
    rax = v7989;

    // 0x142251a76: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3007;

    // 0x142251a7d: sub rdi, r14
    rdi = v8041;

    // 0x142251a85: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2994;

    // 0x142251a8c: sbb rsi, r12
    rsi = v8053;

    // 0x142251a8f: mov r11, qword ptr [rbp - 0x118]
    r11 = v7118;

    // 0x142251a9d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2834;

    // 0x142251aa1: mov rdx, qword ptr [rbp - 8]
    rdx = v2853;

    // 0x142251aa8: mov cl, byte ptr [rbp - 0x58]
    rcx = t224;

    // 0x142251aab: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2915;

    // 0x142251ab2: or cl, bl
    rcx = t225;

    // 0x142251abb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x142251ac9: setne al
    rax = t226;

    // 0x142251acc: or al, bl
    rax = t226;

    // 0x142251ace: and al, cl
    rax = t226;

    // 0x142251ad3: or rax, rdx
    rax = v8141;

    // 0x142251ad6: or rax, r9
    rax = v8143;

    // 0x142251add: mov rcx, rsi
    rcx = v8055;

    // 0x142251ae7: or rdx, rcx
    rdx = v8170;

    // 0x142251aea: add rax, r14
    rax = v8039;

    // 0x142251b02: mov rsi, r13
    rsi = v8072;

    // 0x142251b08: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3020;

    // 0x142251b0f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3099;

    // 0x142251b16: sub rcx, r13
    rcx = t227;

    // 0x142251b19: sub rcx, rax
    rcx = t228;

    // 0x142251b26: add rdx, rcx
    rdx = t229;

    // 0x142251b29: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7967;

    // 0x142251b30: or rdi, r15
    rdi = v7889;

    // 0x142251b33: mov rcx, r10
    rcx = v7881;

    // 0x142251b36: or rcx, rdi
    rcx = t230;

    // 0x142251b39: mov r15, rdi
    r15 = v8267;

    // 0x142251b43: imul rdx, rcx
    rdx = t231;

    // 0x142251b54: mov rsi, r13
    rsi = v8237;

    // 0x142251b57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3033;

    // 0x142251b64: lea r14, [rax + rdx]
    r14 = t232;

    // 0x142251b68: sub rdi, r14
    rdi = t233;

    // 0x142251b75: add r12, rdi
    r12 = t234;

    // 0x142251b86: sub rdi, r14
    rdi = t235;

    // 0x142251b89: mov r8, qword ptr [rbp - 0x48]
    r8 = v7571;

    // 0x142251b91: sub rdi, r12
    rdi = v8355;

    // 0x142251b9e: add r14, rdi
    r14 = t236;

    // 0x142251ba4: add rax, rdx
    rax = t237;

    // 0x142251ba7: add rax, r12
    rax = v8395;

    // 0x142251bb4: add rdx, rax
    rdx = t238;

    // 0x142251bbf: add rdx, r14
    rdx = v8413;

    // 0x142251be5: mov r14, r13
    r14 = v8237;

    // 0x142251beb: lea rsi, [rax + rcx]
    rsi = v8311;

    // 0x142251bef: sub rdx, rax
    rdx = v8477;

    // 0x142251c03: add rax, rsi
    rax = v8485;

    // 0x142251c14: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3073;

    // 0x142251c1b: sub rdx, rsi
    rdx = v8532;

    // 0x142251c23: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3060;

    // 0x142251c2a: sbb rcx, rdi
    rcx = v8544;

    // 0x142251c2d: mov rax, qword ptr [rbp - 8]
    rax = v8150;

    // 0x142251c38: or rdx, rcx
    rdx = v8556;

    // 0x142251c3b: add rax, rsi
    rax = v8530;

    // 0x142251c49: mov rax, qword ptr [rbp - 0xc8]
    rax = v3086;

    // 0x142251c50: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7486;

    // 0x142251c57: sub rcx, rax
    rcx = t239;

    // 0x142251c5a: mov r9, qword ptr [rbp - 0x40]
    r9 = v8007;

    // 0x142251c62: add rcx, rax
    rcx = v8610;

    // 0x142251c6c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3875;

    // 0x142251c73: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3142;

    // 0x142251c7a: or r11, r12
    r11 = t240;

    // 0x142251c7d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3114;

    // 0x142251c84: sub rdx, r11
    rdx = t241;

    // 0x142251c87: mov r13, r10
    r13 = v7881;

    // 0x142251c8a: mov rax, r10
    rax = v7881;

    // 0x142251c8d: mov r10, qword ptr [rbp - 0x108]
    r10 = v7889;

    // 0x142251c94: or rax, r10
    rax = t242;

    // 0x142251c97: imul rax, rdx
    rax = t243;

    // 0x142251ca9: lea rdi, [r11 + rax]
    rdi = t244;

    // 0x142251cad: sub rsi, rdi
    rsi = t245;

    // 0x142251cba: add rdx, rsi
    rdx = t246;

    // 0x142251cbd: mov r14, r13
    r14 = v8668;

    // 0x142251cc0: mov r8, r13
    r8 = v8668;

    // 0x142251cc3: imul r14, r11
    r14 = t247;

    // 0x142251cc7: mov rsi, r12
    rsi = v8649;

    // 0x142251cca: sub rsi, r11
    rsi = t248;

    // 0x142251cd7: imul r12, r14
    r12 = t249;

    // 0x142251cdb: add rsi, r12
    rsi = t250;

    // 0x142251cde: imul rsi, r15
    rsi = v8735;

    // 0x142251ce2: mov r15, rsi
    r15 = v8743;

    // 0x142251ce5: mov r13, qword ptr [rbp - 0x50]
    r13 = v7186;

    // 0x142251ced: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4416;

    // 0x142251cf4: sub rcx, r11
    rcx = t251;

    // 0x142251cf7: sub rcx, rdx
    rcx = v8757;

    // 0x142251cfa: sub rcx, rax
    rcx = t252;

    // 0x142251cfd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7266;

    // 0x142251d05: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5954;

    // 0x142251d09: sub rsi, r11
    rsi = t253;

    // 0x142251d0c: add rax, rdx
    rax = v8681;

    // 0x142251d0f: add rax, rcx
    rax = v8797;

    // 0x142251d12: sub r12, r15
    r12 = t254;

    // 0x142251d15: add r12, rsi
    r12 = t255;

    // 0x142251d18: sub rsi, rax
    rsi = t256;

    // 0x142251d1b: add rdx, rdi
    rdx = v8691;

    // 0x142251d1e: add rdx, rcx
    rdx = v8837;

    // 0x142251d25: add rdx, rsi
    rdx = v8845;

    // 0x142251d28: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x142251d36: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3127;

    // 0x142251d3a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4949;

    // 0x142251d41: sub rcx, rsi
    rcx = t257;

    // 0x142251d44: mov rax, r8
    rax = v8713;

    // 0x142251d47: imul rax, rcx
    rax = t258;

    // 0x142251d4b: mov r8, rcx
    r8 = v8882;

    // 0x142251d4e: add rsi, rax
    rsi = t259;

    // 0x142251d51: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6055;

    // 0x142251d55: sub rcx, rsi
    rcx = t260;

    // 0x142251d58: imul rcx, r10
    rcx = v8908;

    // 0x142251d6a: sub rdx, rsi
    rdx = t261;

    // 0x142251d6d: add rsi, rcx
    rsi = t262;

    // 0x142251d7a: sub rdi, rsi
    rdi = t263;

    // 0x142251d81: sub rdx, rcx
    rdx = t264;

    // 0x142251d84: sub rdx, rdi
    rdx = v8959;

    // 0x142251d91: add r10, rdx
    r10 = t265;

    // 0x142251d94: add rcx, rax
    rcx = t266;

    // 0x142251d97: mov rax, r8
    rax = v8896;

    // 0x142251d9a: sub rax, rcx
    rax = t267;

    // 0x142251d9d: add rsi, rdi
    rsi = v8937;

    // 0x142251da0: sub rax, rdi
    rax = v8995;

    // 0x142251da7: add rsi, r10
    rsi = v9003;

    // 0x142251daa: sub rax, r10
    rax = v9011;

    // 0x142251dad: mov r8, qword ptr [rbp - 0x40]
    r8 = v8007;

    // 0x142251db5: add rax, rsi
    rax = v9023;

    // 0x142251dc9: imul rax, r14
    rax = t268;

    // 0x142251dcd: add rax, r11
    rax = t269;

    // 0x142251dd0: add rax, r15
    rax = t270;

    // 0x142251dd7: add r12, rax
    r12 = v9078;

    // 0x142251de8: or rax, qword ptr [rbp - 0xe0]
    rax = v2915;

    // 0x142251def: or rax, rbx
    rax = v9118;

    // 0x142251df2: or rax, r8
    rax = v9125;

    // 0x142251dff: imul rdx, rax
    rdx = v9139;

    // 0x142251e10: imul rax, qword ptr [rbp - 0x168]
    rax = v3155;

    // 0x142251e1f: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3181;

    // 0x142251e37: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3168;

    // 0x142251e51: mov rcx, qword ptr [rbp - 8]
    rcx = v8150;

    // 0x142251e55: imul rsi, rcx
    rsi = v9202;

    // 0x142251e59: mov rax, rcx
    rax = v9210;

    // 0x142251e5c: mul rdx
    rax = v9194;

    // 0x142251e5f: or rdx, rsi
    rdx = v9212;

    // 0x142251e7e: mov r12, r9
    r12 = v8865;

    // 0x142251e81: mov rax, qword ptr [rbp - 0x190]
    rax = v3047;

    // 0x142251e88: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3194;

    // 0x142251e8f: sub rsi, rax
    rsi = t271;

    // 0x142251e92: imul rsi, qword ptr [rbp - 0x98]
    rsi = t272;

    // 0x142251e9a: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2818;

    // 0x142251ea1: sub rdx, rax
    rdx = t273;

    // 0x142251ea4: add rax, rsi
    rax = t274;

    // 0x142251ea7: sub rdx, rsi
    rdx = t275;

    // 0x142251eae: add rdx, rax
    rdx = v9296;

    // 0x142251ec2: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3220;

    // 0x142251ec9: sub rdx, rsi
    rdx = v9339;

    // 0x142251ed1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3207;

    // 0x142251ed8: sbb rax, rdi
    rax = v9351;

    // 0x142251edf: mov r8, rax
    r8 = v9361;

    // 0x142251ee2: mov rax, rcx
    rax = v9210;

    // 0x142251ee8: or rdx, r8
    rdx = v9365;

    // 0x142251eeb: add rax, rsi
    rax = v9337;

    // 0x142251f09: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6384;

    // 0x142251f0d: sub rax, rcx
    rax = t276;

    // 0x142251f14: add rax, rcx
    rax = v9421;

    // 0x142251f17: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7295;

    // 0x142251f1e: sub rdx, rax
    rdx = t277;

    // 0x142251f2b: add rcx, rdx
    rcx = t278;

    // 0x142251f32: add rcx, rax
    rcx = v9435;

    // 0x142251f35: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7754;

    // 0x142251f3c: sub rdx, rcx
    rdx = t279;

    // 0x142251f49: add rax, rdx
    rax = t280;

    // 0x142251f4c: add rcx, qword ptr [rbp - 0xf8]
    rcx = t281;

    // 0x142251f5d: add rdx, rcx
    rdx = t282;

    // 0x142251f60: mov r11, qword ptr [rbp - 0x78]
    r11 = v7736;

    // 0x142251f68: add rdx, rax
    rdx = v9505;

    // 0x142251f7c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4622;

    // 0x142251f80: imul rax, rcx
    rax = t283;

    // 0x142251f8e: imul rdx, rcx
    rdx = t284;

    // 0x142251f9c: add rcx, rdx
    rcx = t285;

    // 0x142251f9f: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9554;

    // 0x142251fa4: sub rdx, rcx
    rdx = t286;

    // 0x142251fb1: add rsi, rdx
    rsi = t287;

    // 0x142251fb9: sub rdx, rsi
    rdx = v9566;

    // 0x142251fc6: add rdi, rdx
    rdi = t288;

    // 0x142251fcd: sub rdx, rdi
    rdx = v9588;

    // 0x142251fda: add r8, rdx
    r8 = t289;

    // 0x142251fe1: sub rdx, r8
    rdx = v9610;

    // 0x142251fee: add r9, rdx
    r9 = t290;

    // 0x142251ff6: sub rdx, r9
    rdx = v9632;

    // 0x142252003: add r10, rdx
    r10 = t291;

    // 0x14225200a: add rax, qword ptr [rbp - 0xa0]
    rax = t292;

    // 0x142252011: add rax, rcx
    rax = t293;

    // 0x142252014: add rax, rsi
    rax = v9684;

    // 0x142252017: add rax, rdi
    rax = v9692;

    // 0x14225201a: add rax, r8
    rax = v9700;

    // 0x14225201d: add rax, r9
    rax = v9708;

    // 0x142252020: add rax, r10
    rax = v9716;

    // 0x14225202d: add rcx, rax
    rcx = t294;

    // 0x142252030: add rcx, qword ptr [rbp - 0x80]
    rcx = t295;

    // 0x14225203b: pop rbp
    rbp = v2057;

    // 0x140453447: mov rsp, r12
    rsp = v9268;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8029;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8436;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8509;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8628;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8857;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9045;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9090;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9155;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9316;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140453457: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1404722ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142973798: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429737a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14225094d: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14225095c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x2b;
    *(uint8_t*)0x7fff001fed3e = 0x29;
    *(uint8_t*)0x7fff001fed3d = 0x3a;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint8_t*)0x7fff001fed3b = 0x4d;
    *(uint8_t*)0x7fff001fed3a = 0x8a;
    *(uint8_t*)0x7fff001fed39 = 0xa8;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x142250968: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t380;
    *(uint8_t*)0x7fff001fedf6 = t381;
    *(uint8_t*)0x7fff001fedf5 = t382;
    *(uint8_t*)0x7fff001fedf4 = t383;
    *(uint8_t*)0x7fff001fedf3 = t384;
    *(uint8_t*)0x7fff001fedf2 = t385;
    *(uint8_t*)0x7fff001fedf1 = t386;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x142250998: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66a51c1941faf59c;

    // 0x1422509a1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2853;

    // 0x1422509b1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8d17c477d4d4158a;

    // 0x1422509b7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x1422509c7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8d17c477d4d41589;

    // 0x1422509d0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2915;

    // 0x142250a13: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2994;

    // 0x142250a1f: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3007;

    // 0x142250a2b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t387;
    *(uint8_t*)0x7fff001fed9e = t388;
    *(uint8_t*)0x7fff001fed9d = t389;
    *(uint8_t*)0x7fff001fed9c = t390;
    *(uint8_t*)0x7fff001fed9b = t391;
    *(uint8_t*)0x7fff001fed9a = t392;
    *(uint8_t*)0x7fff001fed99 = t393;
    *(uint64_t*)0x7fff001fed98 = v3020;

    // 0x142250a37: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3033;

    // 0x142250a3e: mov edi, dword ptr [r12 + 0x50]
    *(bytes<0>*)<sym> = t394;

    // 0x142250a43: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t395;
    *(uint8_t*)0x7fff001feca6 = t396;
    *(uint8_t*)0x7fff001feca5 = t397;
    *(uint8_t*)0x7fff001feca4 = t398;
    *(uint8_t*)0x7fff001feca3 = t314;
    *(uint8_t*)0x7fff001feca2 = t315;
    *(uint8_t*)0x7fff001feca1 = t316;
    *(uint64_t*)0x7fff001feca0 = v3047;

    // 0x142250a4f: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3060;

    // 0x142250a5b: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3073;

    // 0x142250a6a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t399;
    *(uint8_t*)0x7fff001fed6e = t400;
    *(uint8_t*)0x7fff001fed6d = t401;
    *(uint8_t*)0x7fff001fed6c = t402;
    *(uint8_t*)0x7fff001fed6b = t403;
    *(uint8_t*)0x7fff001fed6a = t404;
    *(uint8_t*)0x7fff001fed69 = t405;
    *(uint64_t*)0x7fff001fed68 = v3086;

    // 0x142250a81: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3101;

    // 0x142250a90: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t406;
    *(uint8_t*)0x7fff001fecde = t407;
    *(uint8_t*)0x7fff001fecdd = t408;
    *(uint8_t*)0x7fff001fecdc = t409;
    *(uint8_t*)0x7fff001fecdb = t410;
    *(uint8_t*)0x7fff001fecda = t411;
    *(uint8_t*)0x7fff001fecd9 = t412;
    *(uint64_t*)0x7fff001fecd8 = v3114;

    // 0x142250a9f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3127;

    // 0x142250ab3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v3142;

    // 0x142250ac2: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t420;
    *(uint8_t*)0x7fff001fecce = t421;
    *(uint8_t*)0x7fff001feccd = t422;
    *(uint8_t*)0x7fff001feccc = t423;
    *(uint8_t*)0x7fff001feccb = t424;
    *(uint8_t*)0x7fff001fecca = t425;
    *(uint8_t*)0x7fff001fecc9 = t426;
    *(uint64_t*)0x7fff001fecc8 = v3155;

    // 0x142250ad1: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3168;

    // 0x142250ae0: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3181;

    // 0x142250aef: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t427;
    *(uint8_t*)0x7fff001fecae = t428;
    *(uint8_t*)0x7fff001fecad = t429;
    *(uint8_t*)0x7fff001fecac = t430;
    *(uint8_t*)0x7fff001fecab = t431;
    *(uint8_t*)0x7fff001fecaa = t432;
    *(uint8_t*)0x7fff001feca9 = t433;
    *(uint64_t*)0x7fff001feca8 = v3194;

    // 0x142250afe: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3207;

    // 0x142250b0d: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3220;

    // 0x142250c80: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t434;
    *(uint8_t*)0x7fff001fecc6 = t435;
    *(uint8_t*)0x7fff001fecc5 = t436;
    *(uint8_t*)0x7fff001fecc4 = t437;
    *(uint8_t*)0x7fff001fecc3 = t438;
    *(uint8_t*)0x7fff001fecc2 = t439;
    *(uint8_t*)0x7fff001fecc1 = t440;
    *(uint64_t*)0x7fff001fecc0 = v2818;

    // 0x142250c87: mov word ptr [rdx + r9], r10w
    *(uint8_t*)0x7fff001fec81 = t426;
    *(uint16_t*)0x7fff001fec80 = t441;

    // 0x142250cbd: mov word ptr [rcx + rdx], r11w
    *(uint8_t*)0x7fff001fec81 = t405;
    *(uint16_t*)0x7fff001fec80 = t442;

    // 0x142250cd2: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3354;

    // 0x142250cf3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3757;

    // 0x142250d04: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x3e;
    *(uint8_t*)0x7fff001fedce = 0xed;
    *(uint8_t*)0x7fff001fedcd = 0xae;
    *(uint8_t*)0x7fff001fedcc = 0xf9;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0x8b;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2834;

    // 0x142250d08: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x97;
    *(uint8_t*)0x7fff001fecd6 = 0x94;
    *(uint8_t*)0x7fff001fecd5 = 0x91;
    *(uint8_t*)0x7fff001fecd4 = 0xaa;
    *(uint8_t*)0x7fff001fecd3 = 0x42;
    *(uint8_t*)0x7fff001fecd2 = 0x61;
    *(uint8_t*)0x7fff001fecd1 = 0xe7;
    *(uint64_t*)0x7fff001fecd0 = v3778;

    // 0x142250d1e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x32;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x3e;
    *(uint8_t*)0x7fff001fed4b = 0xf5;
    *(uint8_t*)0x7fff001fed4a = 0x3a;
    *(uint8_t*)0x7fff001fed49 = 0x54;
    *(uint64_t*)0x7fff001fed48 = v3816;

    // 0x142250d29: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3835;

    // 0x142250dbf: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t443;
    *(uint8_t*)0x7fff001fed66 = t444;
    *(uint8_t*)0x7fff001fed65 = t445;
    *(uint8_t*)0x7fff001fed64 = t446;
    *(uint8_t*)0x7fff001fed63 = t447;
    *(uint8_t*)0x7fff001fed62 = t448;
    *(uint8_t*)0x7fff001fed61 = t449;
    *(uint64_t*)0x7fff001fed60 = v3875;

    // 0x142250df5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v3936;

    // 0x142250eec: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t457;
    *(uint8_t*)0x7fff001fede6 = t458;
    *(uint8_t*)0x7fff001fede5 = t459;
    *(uint8_t*)0x7fff001fede4 = t460;
    *(uint8_t*)0x7fff001fede3 = t461;
    *(uint8_t*)0x7fff001fede2 = t462;
    *(uint8_t*)0x7fff001fede1 = t463;
    *(uint64_t*)0x7fff001fede0 = v4259;

    // 0x142250efd: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3099;

    // 0x142250f07: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4395;

    // 0x142250f18: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x90;
    *(uint8_t*)0x7fff001fed06 = 0xb7;
    *(uint8_t*)0x7fff001fed05 = 0x84;
    *(uint8_t*)0x7fff001fed04 = 0xbd;
    *(uint8_t*)0x7fff001fed03 = 0xf2;
    *(uint8_t*)0x7fff001fed02 = 0xe6;
    *(uint8_t*)0x7fff001fed01 = 0x1f;
    *(uint64_t*)0x7fff001fed00 = v4416;

    // 0x142250f3a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4448;

    // 0x142250fb5: cmp r14, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x142250fb8: movups xmmword ptr [rsi + rdi], xmm3
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x32b6f33ef53a54d0;

    // 0x142250fc4: and ecx, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x142250fc6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v4622;

    // 0x142250fda: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x45975743a450f7c;

    // 0x142250fe3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4661;

    // 0x142251048: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t473;
    *(uint8_t*)0x7fff001fedd6 = t474;
    *(uint8_t*)0x7fff001fedd5 = t475;
    *(uint8_t*)0x7fff001fedd4 = t476;
    *(uint8_t*)0x7fff001fedd3 = t477;
    *(uint8_t*)0x7fff001fedd2 = t478;
    *(uint8_t*)0x7fff001fedd1 = t479;
    *(uint64_t*)0x7fff001fedd0 = v4799;

    // 0x14225108e: and esi, 0xa524fd
    *(bytes<0>*)<sym> = t480;

    // 0x14225109e: cmp rdx, rdi
    *(bytes<0>*)<sym> = t481;

    // 0x1422510a1: adc r9d, 0
    *(bytes<0>*)<sym> = t482;

    // 0x1422510a8: cmp rdx, rax
    *(bytes<0>*)<sym> = t483;

    // 0x1422510ab: sbb r9d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1422510ae: add r9d, 0xffd2927e
    *(bytes<0>*)<sym> = t485;

    // 0x1422510bc: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t486;
    *(uint8_t*)0x7fff001fed76 = t487;
    *(uint8_t*)0x7fff001fed75 = t488;
    *(uint8_t*)0x7fff001fed74 = t489;
    *(uint8_t*)0x7fff001fed73 = t490;
    *(uint8_t*)0x7fff001fed72 = t491;
    *(uint8_t*)0x7fff001fed71 = t492;
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x142251111: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5033;

    // 0x14225122a: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t493;
    *(uint8_t*)0x7fff001fedae = t494;
    *(uint8_t*)0x7fff001fedad = t495;
    *(uint8_t*)0x7fff001fedac = t496;
    *(uint8_t*)0x7fff001fedab = t497;
    *(uint8_t*)0x7fff001fedaa = t498;
    *(uint8_t*)0x7fff001feda9 = t499;
    *(uint64_t*)0x7fff001feda8 = v5364;

    // 0x142251252: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t500;
    *(uint8_t*)0x7fff001fee06 = t501;
    *(uint8_t*)0x7fff001fee05 = t502;
    *(uint8_t*)0x7fff001fee04 = t503;
    *(uint8_t*)0x7fff001fee03 = t504;
    *(uint8_t*)0x7fff001fee02 = t505;
    *(uint8_t*)0x7fff001fee01 = t506;
    *(uint64_t*)0x7fff001fee00 = v5414;

    // 0x14225125e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5435;

    // 0x14225126f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5452;

    // 0x14225127a: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14225128f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5494;

    // 0x1422512b7: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v5540;

    // 0x1422512c1: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v5560;

    // 0x142251302: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14225130c: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142251368: cmp qword ptr [rbp - 0x90], rcx
    *(bytes<0>*)<sym> = v5494;

    // 0x142251384: mov qword ptr [rdx + rsi], r10
    *(uint8_t*)0x7fff001fec87 = t507;
    *(uint8_t*)0x7fff001fec86 = t508;
    *(uint8_t*)0x7fff001fec85 = t509;
    *(uint8_t*)0x7fff001fec84 = t510;
    *(uint8_t*)0x7fff001fec83 = t511;
    *(uint8_t*)0x7fff001fec82 = t512;
    *(uint8_t*)0x7fff001fec81 = t513;
    *(uint64_t*)0x7fff001fec80 = v5842;

    // 0x142251388: cmp qword ptr [rbp - 0x78], rcx
    *(bytes<0>*)<sym> = v5560;

    // 0x142251391: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422513a6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422513b8: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422513dc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t514;
    *(uint8_t*)0x7fff001fedd6 = t515;
    *(uint8_t*)0x7fff001fedd5 = t516;
    *(uint8_t*)0x7fff001fedd4 = t517;
    *(uint8_t*)0x7fff001fedd3 = t518;
    *(uint8_t*)0x7fff001fedd2 = t519;
    *(uint8_t*)0x7fff001fedd1 = t520;
    *(uint64_t*)0x7fff001fedd0 = v5954;

    // 0x1422513e7: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142251417: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x8c;
    *(uint8_t*)0x7fff001fee06 = 0x6;
    *(uint8_t*)0x7fff001fee05 = 0x26;
    *(uint8_t*)0x7fff001fee04 = 0xd6;
    *(uint8_t*)0x7fff001fee03 = 0x46;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0xe5;
    *(uint64_t*)0x7fff001fee00 = v6055;

    // 0x1422514e3: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v6222;

    // 0x14225153e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t521;
    *(uint8_t*)0x7fff001fee0e = t522;
    *(uint8_t*)0x7fff001fee0d = t523;
    *(uint8_t*)0x7fff001fee0c = t524;
    *(uint8_t*)0x7fff001fee0b = t525;
    *(uint8_t*)0x7fff001fee0a = t526;
    *(uint8_t*)0x7fff001fee09 = t527;
    *(uint64_t*)0x7fff001fee08 = v6384;

    // 0x142251658: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6703;

    // 0x142251671: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6731;

    // 0x142251729: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xed;
    *(uint8_t*)0x7fff001fed0e = 0x88;
    *(uint8_t*)0x7fff001fed0d = 0xad;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x88;
    *(uint8_t*)0x7fff001fed0a = 0x2e;
    *(uint8_t*)0x7fff001fed09 = 0xe1;
    *(uint64_t*)0x7fff001fed08 = v6958;

    // 0x14225176c: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x66;
    *(uint8_t*)0x7fff001fed16 = 0x3a;
    *(uint8_t*)0x7fff001fed15 = 0x1e;
    *(uint8_t*)0x7fff001fed14 = 0x86;
    *(uint8_t*)0x7fff001fed13 = 0x24;
    *(uint8_t*)0x7fff001fed12 = 0x9a;
    *(uint8_t*)0x7fff001fed11 = 0xca;
    *(uint64_t*)0x7fff001fed10 = v7038;

    // 0x1422517b5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x1b;
    *(uint8_t*)0x7fff001fed1e = 0x13;
    *(uint8_t*)0x7fff001fed1d = 0xa;
    *(uint8_t*)0x7fff001fed1c = 0xa0;
    *(uint8_t*)0x7fff001fed1b = 0xae;
    *(uint8_t*)0x7fff001fed1a = 0x75;
    *(uint8_t*)0x7fff001fed19 = 0xd4;
    *(uint64_t*)0x7fff001fed18 = v7118;

    // 0x1422517e7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7186;

    // 0x142251822: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7266;

    // 0x142251830: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x63;
    *(uint8_t*)0x7fff001feda6 = 0x2d;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0x2e;
    *(uint8_t*)0x7fff001feda3 = 0x83;
    *(uint8_t*)0x7fff001feda2 = 0x5a;
    *(uint8_t*)0x7fff001feda1 = 0x85;
    *(uint64_t*)0x7fff001feda0 = v7295;

    // 0x142251920: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7571;

    // 0x14225196a: cmp r13, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x142251981: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t529;
    *(uint8_t*)0x7fff001fed26 = t530;
    *(uint8_t*)0x7fff001fed25 = t531;
    *(uint8_t*)0x7fff001fed24 = t532;
    *(uint8_t*)0x7fff001fed23 = t533;
    *(uint8_t*)0x7fff001fed22 = t534;
    *(uint8_t*)0x7fff001fed21 = t535;
    *(uint64_t*)0x7fff001fed20 = v7486;

    // 0x1422519b1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t536;
    *(uint8_t*)0x7fff001fedae = t537;
    *(uint8_t*)0x7fff001fedad = t538;
    *(uint8_t*)0x7fff001fedac = t539;
    *(uint8_t*)0x7fff001fedab = t540;
    *(uint8_t*)0x7fff001fedaa = t541;
    *(uint8_t*)0x7fff001feda9 = t542;
    *(uint64_t*)0x7fff001feda8 = v7754;

    // 0x1422519f2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t543;
    *(uint8_t*)0x7fff001fedb6 = t544;
    *(uint8_t*)0x7fff001fedb5 = t545;
    *(uint8_t*)0x7fff001fedb4 = t546;
    *(uint8_t*)0x7fff001fedb3 = t547;
    *(uint8_t*)0x7fff001fedb2 = t548;
    *(uint8_t*)0x7fff001fedb1 = t549;
    *(uint64_t*)0x7fff001fedb0 = v7844;

    // 0x142251a29: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7889;

    // 0x142251a4a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7967;

    // 0x142251a61: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8007;

    // 0x142251ac2: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t550;
    *(uint8_t*)0x7fff001fee46 = t551;
    *(uint8_t*)0x7fff001fee45 = t552;
    *(uint8_t*)0x7fff001fee44 = t553;
    *(uint8_t*)0x7fff001fee43 = t554;
    *(uint8_t*)0x7fff001fee42 = t555;
    *(uint8_t*)0x7fff001fee41 = t556;
    *(uint64_t*)0x7fff001fee40 = v7852;

    // 0x142251ac5: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t557;
    *(uint8_t*)0x7fff001fee4e = t558;
    *(uint8_t*)0x7fff001fee4d = t559;
    *(uint8_t*)0x7fff001fee4c = t560;
    *(uint8_t*)0x7fff001fee4b = t561;
    *(uint8_t*)0x7fff001fee4a = t562;
    *(uint8_t*)0x7fff001fee49 = t563;
    *(uint64_t*)0x7fff001fee48 = v8029;

    // 0x142251ad9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8150;

    // 0x142251af0: mov qword ptr [r11 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8186;

    // 0x142251af4: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8194;

    // 0x142251b3c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t564;
    *(uint8_t*)0x7fff001fed9e = t565;
    *(uint8_t*)0x7fff001fed9d = t566;
    *(uint8_t*)0x7fff001fed9c = t567;
    *(uint8_t*)0x7fff001fed9b = t568;
    *(uint8_t*)0x7fff001fed9a = t569;
    *(uint8_t*)0x7fff001fed99 = t570;
    *(uint64_t*)0x7fff001fed98 = v8276;

    // 0x142251bb7: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7736;

    // 0x142251bc2: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t571;
    *(uint8_t*)0x7fff001fee76 = t572;
    *(uint8_t*)0x7fff001fee75 = t573;
    *(uint8_t*)0x7fff001fee74 = t574;
    *(uint8_t*)0x7fff001fee73 = t575;
    *(uint8_t*)0x7fff001fee72 = t576;
    *(uint8_t*)0x7fff001fee71 = t577;
    *(uint64_t*)0x7fff001fee70 = v8436;

    // 0x142251c06: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8509;

    // 0x142251c41: mov qword ptr [r11 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8572;

    // 0x142251c45: mov qword ptr [r11 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8580;

    // 0x142251c65: mov qword ptr [r11 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t578;
    *(uint8_t*)0x7fff001feece = t579;
    *(uint8_t*)0x7fff001feecd = t580;
    *(uint8_t*)0x7fff001feecc = t581;
    *(uint8_t*)0x7fff001feecb = t582;
    *(uint8_t*)0x7fff001feeca = t583;
    *(uint8_t*)0x7fff001feec9 = t584;
    *(uint64_t*)0x7fff001feec8 = v8628;

    // 0x142251d2f: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t585;
    *(uint8_t*)0x7fff001fef2e = t586;
    *(uint8_t*)0x7fff001fef2d = t587;
    *(uint8_t*)0x7fff001fef2c = t588;
    *(uint8_t*)0x7fff001fef2b = t589;
    *(uint8_t*)0x7fff001fef2a = t590;
    *(uint8_t*)0x7fff001fef29 = t591;
    *(uint64_t*)0x7fff001fef28 = v8857;

    // 0x142251db8: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t592;
    *(uint8_t*)0x7fff001fef36 = t593;
    *(uint8_t*)0x7fff001fef35 = t594;
    *(uint8_t*)0x7fff001fef34 = t595;
    *(uint8_t*)0x7fff001fef33 = t596;
    *(uint8_t*)0x7fff001fef32 = t597;
    *(uint8_t*)0x7fff001fef31 = t598;
    *(uint64_t*)0x7fff001fef30 = v9045;

    // 0x142251dda: mov qword ptr [r9 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t599;
    *(uint8_t*)0x7fff001fef66 = t600;
    *(uint8_t*)0x7fff001fef65 = t601;
    *(uint8_t*)0x7fff001fef64 = t602;
    *(uint8_t*)0x7fff001fef63 = t603;
    *(uint8_t*)0x7fff001fef62 = t604;
    *(uint8_t*)0x7fff001fef61 = t605;
    *(uint64_t*)0x7fff001fef60 = v9090;

    // 0x142251e18: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t606;
    *(uint8_t*)0x7fff001fef9e = t607;
    *(uint8_t*)0x7fff001fef9d = t608;
    *(uint8_t*)0x7fff001fef9c = t609;
    *(uint8_t*)0x7fff001fef9b = t610;
    *(uint8_t*)0x7fff001fef9a = t611;
    *(uint8_t*)0x7fff001fef99 = t612;
    *(uint64_t*)0x7fff001fef98 = v9155;

    // 0x142251e70: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9230;

    // 0x142251e77: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9238;

    // 0x142251eb1: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v9316;

    // 0x142251ef1: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9381;

    // 0x142251ef8: mov qword ptr [r9 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9389;

    // 0x142251f6b: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t620;
    *(uint8_t*)0x7fff001fefde = t621;
    *(uint8_t*)0x7fff001fefdd = t622;
    *(uint8_t*)0x7fff001fefdc = t623;
    *(uint8_t*)0x7fff001fefdb = t624;
    *(uint8_t*)0x7fff001fefda = t625;
    *(uint8_t*)0x7fff001fefd9 = t626;
    *(uint64_t*)0x7fff001fefd8 = v9519;

    // 0x14045344a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x14045344f;

    // 0x140453457: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x14045345b;

    // 0x8c0626d6462be578: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t627;
    *(uint8_t*)0x8c0626d6462be578 = t627;

    // 0x8c0626d6462be57a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t628;
    *(uint8_t*)0x8c0626d6462be578 = t628;

    // 0x8c0626d6462be57c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t629;
    *(uint8_t*)0x8c0626d6462be578 = t629;

    // 0x8c0626d6462be57e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t630;
    *(uint8_t*)0x8c0626d6462be578 = t630;

    // 0x8c0626d6462be580: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t631;
    *(uint8_t*)0x8c0626d6462be578 = t631;

    // 0x8c0626d6462be582: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t632;
    *(uint8_t*)0x8c0626d6462be578 = t632;

    // 0x8c0626d6462be584: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t633;
    *(uint8_t*)0x8c0626d6462be578 = t633;

    // 0x8c0626d6462be586: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t634;
    *(uint8_t*)0x8c0626d6462be578 = t634;

    // 0x8c0626d6462be588: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t635;
    *(uint8_t*)0x8c0626d6462be578 = t635;

    // 0x8c0626d6462be58a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t636;
    *(uint8_t*)0x8c0626d6462be578 = t636;

    // 0x8c0626d6462be58c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t637;
    *(uint8_t*)0x8c0626d6462be578 = t637;

    // 0x8c0626d6462be58e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t638;
    *(uint8_t*)0x8c0626d6462be578 = t638;

    // 0x8c0626d6462be590: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t639;
    *(uint8_t*)0x8c0626d6462be578 = t639;

    // 0x8c0626d6462be592: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t640;
    *(uint8_t*)0x8c0626d6462be578 = t640;

    // 0x8c0626d6462be594: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t641;
    *(uint8_t*)0x8c0626d6462be578 = t641;

    // 0x8c0626d6462be596: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t642;
    *(uint8_t*)0x8c0626d6462be578 = t642;

    // 0x8c0626d6462be598: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t643;
    *(uint8_t*)0x8c0626d6462be578 = t643;

    // 0x8c0626d6462be59a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t644;
    *(uint8_t*)0x8c0626d6462be578 = t644;

    // 0x8c0626d6462be59c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t645;
    *(uint8_t*)0x8c0626d6462be578 = t645;

    // 0x8c0626d6462be59e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t646;
    *(uint8_t*)0x8c0626d6462be578 = t646;

    // 0x8c0626d6462be5a0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t647;
    *(uint8_t*)0x8c0626d6462be578 = t647;

    // 0x8c0626d6462be5a2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t648;
    *(uint8_t*)0x8c0626d6462be578 = t648;

    // 0x8c0626d6462be5a4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t649;
    *(uint8_t*)0x8c0626d6462be578 = t649;

    // 0x8c0626d6462be5a6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t650;
    *(uint8_t*)0x8c0626d6462be578 = t650;

    // 0x8c0626d6462be5a8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t651;
    *(uint8_t*)0x8c0626d6462be578 = t651;

    // 0x8c0626d6462be5aa: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t652;
    *(uint8_t*)0x8c0626d6462be578 = t652;

    // 0x8c0626d6462be5ac: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t653;
    *(uint8_t*)0x8c0626d6462be578 = t653;

    // 0x8c0626d6462be5ae: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t654;
    *(uint8_t*)0x8c0626d6462be578 = t654;

    // 0x8c0626d6462be5b0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t655;
    *(uint8_t*)0x8c0626d6462be578 = t655;

    // 0x8c0626d6462be5b2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t656;
    *(uint8_t*)0x8c0626d6462be578 = t656;

    // 0x8c0626d6462be5b4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t657;
    *(uint8_t*)0x8c0626d6462be578 = t657;

    // 0x8c0626d6462be5b6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t658;
    *(uint8_t*)0x8c0626d6462be578 = t658;

    // 0x8c0626d6462be5b8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t659;
    *(uint8_t*)0x8c0626d6462be578 = t659;

    // 0x8c0626d6462be5ba: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t660;
    *(uint8_t*)0x8c0626d6462be578 = t660;

    // 0x8c0626d6462be5bc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t661;
    *(uint8_t*)0x8c0626d6462be578 = t661;

    // 0x8c0626d6462be5be: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t662;
    *(uint8_t*)0x8c0626d6462be578 = t662;

    // 0x8c0626d6462be5c0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t663;
    *(uint8_t*)0x8c0626d6462be578 = t663;

    // 0x8c0626d6462be5c2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t664;
    *(uint8_t*)0x8c0626d6462be578 = t664;

    // 0x8c0626d6462be5c4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t665;
    *(uint8_t*)0x8c0626d6462be578 = t665;

    // 0x8c0626d6462be5c6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t666;
    *(uint8_t*)0x8c0626d6462be578 = t666;

    // 0x8c0626d6462be5c8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t667;
    *(uint8_t*)0x8c0626d6462be578 = t667;

    // 0x8c0626d6462be5ca: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t668;
    *(uint8_t*)0x8c0626d6462be578 = t668;

    // 0x8c0626d6462be5cc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t669;
    *(uint8_t*)0x8c0626d6462be578 = t669;
```
