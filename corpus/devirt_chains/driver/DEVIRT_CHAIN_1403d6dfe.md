# Devirtualized pseudocode — chain driver_1403d6dfe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6dfe` |
| seed | `0x14a054bf75d2c49a` |
| insns_emulated | `4000` |
| expected_insns | `1270` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0b0ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1380 |
| raw mem_writes | 7564 |
| stmts after lifting | 4408 |
| constant-only writes before fold | 2352 |
| constant-only writes after fold  | 2352 |
| byte-stores coalesced | 315 |
| stmts killed by DCE | 1726 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0b0ec
```

## CSE common sub-expressions

```
    t1 = (v2889 - v2874)
    t2 = (v2891 - v2821)
    t3 = (v2918 + v2910)
    t4 = (v2821 + v2874)
    t5 = (v2932 + v2928)
    t6 = (v3025 ^ v3023)
    t7 = (v3029 * v3023)
    t8 = (v3040 >> 0x3c)
    t9 = (v3066 >> 0xe)
   t10 = zext<?>(v3077)
   t11 = (v3070 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t12 = (v3089 ^ v3087)
   t13 = (v3091 * v3087)
   t14 = (v3102 >> 0x3c)
   t15 = (v3111 >> 0xe)
   t16 = zext<?>(v3122)
   t17 = (v3115 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t18 = (v3080 ^ v3036)
   t19 = (v3132 * v3023)
   t20 = (v3125 ^ v3098)
   t21 = (v3143 * v3087)
   t22 = (v3150 ^ v3139)
   t23 = (v3161 ^ v3154)
   t24 = concat(0x0, ((v3175 == 0) ? 0x1 : 0x0))
   t25 = (v3214 ^ v3201)
   t26 = (v3216 * v3201)
   t27 = (v3227 >> 0x3c)
   t28 = (v3236 >> 0xe)
   t29 = zext<?>(v3251)
   t30 = (v3244 >> (zext<64>(extract<7:0>(v3229)) & 0x3f))
   t31 = (v3254 ^ v3223)
   t32 = (v3261 * v3201)
   t33 = (v3268 ^ v3139)
   t34 = (v3290 ^ v3272)
   t35 = concat(0x0, ((v3304 == 0) ? 0x1 : 0x0))
   t36 = (v3332 ^ v3330)
   t37 = (v3334 * v3330)
   t38 = (v3345 >> 0x3c)
   t39 = (v3354 >> 0xe)
   t40 = zext<?>(v3365)
   t41 = (v3358 >> (zext<64>(extract<7:0>(v3347)) & 0x3f))
   t42 = (v3368 ^ v3341)
   t43 = (v3375 * v3330)
   t44 = (v3390 ^ v3388)
   t45 = (v3394 * v3388)
   t46 = (v3405 >> 0x3c)
   t47 = (v3431 >> 0x2a)
   t48 = zext<?>(v3442)
   t49 = (v3435 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t50 = (v3445 ^ v3401)
   t51 = (v3461 ^ v3459)
   t52 = (v3463 * v3459)
   t53 = (v3474 >> 0x3c)
   t54 = (v3483 >> 0x2a)
   t55 = zext<?>(v3494)
   t56 = (v3487 >> (zext<64>(extract<7:0>(v3476)) & 0x3f))
   t57 = (v3452 * v3388)
   t58 = (v3497 ^ v3470)
   t59 = (v3508 * v3459)
   t60 = (v3382 ^ v3139)
   t61 = (v3504 ^ v3515)
   t62 = (v3533 ^ v3526)
   t63 = concat(0x0, ((v3547 == 1) ? 0x1 : 0x0))
   t64 = (v3582 ^ v3569)
   t65 = (v3584 * v3569)
   t66 = (v3595 >> 0x3c)
   t67 = (v3604 >> 0x2a)
   t68 = zext<?>(v3619)
   t69 = (v3612 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t70 = (v3622 ^ v3591)
   t71 = (v3629 * v3569)
   t72 = (v3636 ^ v3515)
   t73 = (v3658 ^ v3640)
   t74 = concat(0x0, ((v3672 == 1) ? 0x1 : 0x0))
   t75 = (v3696 ^ v3694)
   t76 = (v3698 * v3694)
   t77 = (v3709 >> 0x3c)
   t78 = (v3718 >> 0x2a)
   t79 = zext<?>(v3729)
   t80 = (v3722 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
   t81 = (v3732 ^ v3705)
   t82 = (v3739 * v3694)
   t83 = (v3746 ^ v3515)
   t84 = (v3757 ^ v3750)
   t85 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t86 = (v4175 ^ v4173)
   t87 = (v4179 * v4173)
   t88 = (v4190 >> 0x3c)
   t89 = (v4227 >> 0x2)
   t90 = zext<?>(v4238)
   t91 = (v4231 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t92 = (v4250 ^ v4248)
   t93 = (v4252 * v4248)
   t94 = (v4263 >> 0x3c)
   t95 = (v4272 >> 0x2)
   t96 = zext<?>(v4283)
   t97 = (v4276 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t98 = (v4241 ^ v4186)
   t99 = (v4293 * v4173)
  t100 = (v4286 ^ v4259)
  t101 = (v4304 * v4248)
  t102 = (v4300 ^ v4311)
  t103 = concat(0x0, ((v4339 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4343)
  t105 = (v4366 ^ v4353)
  t106 = (v4368 * v4353)
  t107 = (v4379 >> 0x3c)
  t108 = (v4388 >> 0x2)
  t109 = zext<?>(v4403)
  t110 = (v4396 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
  t111 = (v4406 ^ v4375)
  t112 = (v4413 * v4353)
  t113 = (v4420 ^ v4322)
  t114 = concat(0x0, ((v4470 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4474)
  t116 = (v4486 ^ v4484)
  t117 = (v4488 * v4484)
  t118 = (v4499 >> 0x3c)
  t119 = (v4508 >> 0x2)
  t120 = zext<?>(v4519)
  t121 = (v4512 >> (zext<64>(extract<7:0>(v4501)) & 0x3f))
  t122 = (v4522 ^ v4495)
  t123 = (v4529 * v4484)
  t124 = (v4536 ^ v4442)
  t125 = concat(0x0, ((v4555 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v4570)
  t127 = zext<?>(v4677)
  t128 = concat(extract<63:8>(v4680), (((v3672 == 1) ? 0x1 : 0x0) & 0x1))
  t129 = zext<?>(v4691)
  t130 = concat(extract<63:8>(v4680), ((((v3672 == 1) ? 0x1 : 0x0) & 0x1) & ((v3547 == 1) ? 0x1 : 0x0)))
  t131 = zext<?>(v4702)
  t132 = zext<?>(v4705)
  t133 = zext<?>(v4708)
  t134 = zext<?>(v4730)
  t135 = (v4740 * v4738)
  t136 = extract<127:64>((zext<?>(v4740) * 0xe8b12f948e40cb2a))
  t137 = (v4751 * v4731)
  t138 = (v4749 + v4753)
  t139 = (v4765 * v4731)
  t140 = (v4773 * v4771)
  t141 = extract<127:64>((zext<?>(v4773) * 0x5fc27b640a2ce2fc))
  t142 = (v4782 + v4767)
  t143 = (v4792 * v4731)
  t144 = (v4800 * v4798)
  t145 = extract<127:64>((zext<?>(v4800) * 0x5b90d73605510392))
  t146 = (v4803 + v4794)
  t147 = (v4802 + v4815)
  t148 = ((v4838 + v4807) + zext<?>(v4819))
  t149 = (v4859 + v4780)
  t150 = ((v4882 + v4784) + zext<?>(v4863))
  t151 = (v4903 + v4747)
  t152 = ((v4926 + v4757) + zext<?>(v4907))
  t153 = concat(0x0, ((v4969 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, ((v4969 == 0) ? 0x1 : 0x0))
  t155 = zext<?>(v4988)
  t156 = zext<?>(v4998)
  t157 = zext<?>(v5006)
  t158 = (v4984 | v3188)
  t159 = (v5070 | v5063)
  t160 = (v5179 | v5007)
  t161 = (v5181 | v5161)
  t162 = (v5204 * v5202)
  t163 = (v5210 + v5206)
  t164 = (v5212 * v2059)
  t165 = (v5444 - v5435)
  t166 = (v5454 + v5446)
  t167 = (v5435 + v5470)
  t168 = (v5472 + v5466)
  t169 = (v5518 - v5511)
  t170 = (v5530 + v5522)
  t171 = (v5511 + v5470)
  t172 = (v5546 + v5540)
  t173 = (v5592 - v5585)
  t174 = (v5602 + v5594)
  t175 = (v5585 + v5470)
  t176 = (v5616 + v5612)
  t177 = (v5662 - v5655)
  t178 = (v5672 + v5664)
  t179 = (v5655 + v5470)
  t180 = (v5686 + v5682)
  t181 = (v5732 - v5725)
  t182 = (v5742 + v5734)
  t183 = (v5725 + v5470)
  t184 = (v5756 + v5752)
  t185 = (v5802 - v5795)
  t186 = (v5812 + v5804)
  t187 = (v5795 + v5470)
  t188 = (v5826 + v5822)
  t189 = (v5872 - v5865)
  t190 = (v5882 + v5874)
  t191 = (v5865 + v5470)
  t192 = (v5896 + v5892)
  t193 = (v5980 - v5982)
  t194 = (v6214 - v6207)
  t195 = (v6224 + v6216)
  t196 = (v6207 + v6240)
  t197 = (v6242 + v6234)
  t198 = (v6502 - v6495)
  t199 = (v6512 + v6504)
  t200 = (v6495 + v6240)
  t201 = (v6526 + v6522)
  t202 = concat(extract<63:8>(v6504), 0x0)
  t203 = (v6636 - v6629)
  t204 = (v6646 + v6638)
  t205 = (v6629 + v6240)
  t206 = (v6660 + v6656)
  t207 = (v5520 - v6678)
  t208 = (v6693 + v6685)
  t209 = (v6703 + v6678)
  t210 = (v6717 - v6707)
  t211 = (v6732 + v6724)
  t212 = (v6750 - v6707)
  t213 = (v6757 - v6744)
  t214 = (v6773 + v6765)
  t215 = (v6707 + v6240)
  t216 = (v6783 + v6744)
  t217 = (v6995 ^ v6993)
  t218 = (v6997 * v6993)
  t219 = (v7008 >> 0x3c)
  t220 = (v7017 >> 0xe)
  t221 = zext<?>(v7028)
  t222 = (v7021 >> (zext<64>(extract<7:0>(v7010)) & 0x3f))
  t223 = (v7031 ^ v7004)
  t224 = (v7038 * v6993)
  t225 = (v7045 ^ v3139)
  t226 = (v7082 + v7049)
  t227 = (v7099 | v3170)
  t228 = concat(0x0, ((v7106 == 1) ? 0x1 : 0x0))
  t229 = (v7131 ^ v7129)
  t230 = (v7133 * v7129)
  t231 = (v7144 >> 0x3c)
  t232 = (v7153 >> 0x2a)
  t233 = zext<?>(v7164)
  t234 = (v7157 >> (zext<64>(extract<7:0>(v7146)) & 0x3f))
  t235 = zext<?>(v7176)
  t236 = (v7167 ^ v7140)
  t237 = (v7184 * v7129)
  t238 = (v7191 ^ v3515)
  t239 = (v7084 * v7177)
  t240 = (v7219 - v7215)
  t241 = (v7229 + v7215)
  t242 = (v7202 - v7233)
  t243 = (v7249 + v7241)
  t244 = (v7251 * v5007)
  t245 = (v7259 + v7233)
  t246 = (v7389 - v7263)
  t247 = (v7382 - v7263)
  t248 = (v7405 - v7401)
  t249 = (v7421 + v7413)
  t250 = (v7433 ^ v7431)
  t251 = (v7435 * v7431)
  t252 = (v7446 >> 0x3c)
  t253 = concat(extract<63:8>(v7442), 0x42)
  t254 = (v7455 >> 0x2)
  t255 = zext<?>(v7468)
  t256 = (v7461 >> (zext<64>(extract<7:0>(v7448)) & 0x3f))
  t257 = (v7471 ^ v7457)
  t258 = (v7478 * v7431)
  t259 = (v7485 ^ v4322)
  t260 = (v7513 + v7263)
  t261 = (v7523 - v7263)
  t262 = (v7525 - v7401)
  t263 = (v7549 - v7515)
  t264 = (v7573 + v7565)
  t265 = (v7515 + v5239)
  t266 = (v7599 + v7591)
  t267 = (v7634 * v7636)
  t268 = (v7642 * v7177)
  t269 = (v7675 - v7654)
  t270 = (v7677 + v7666)
  t271 = (v7693 | v7695)
  t272 = (v7715 - v7654)
  t273 = (v7725 * v7697)
  t274 = -(v7654)
  t275 = (v7742 - v7727)
  t276 = (v7685 - v7727)
  t277 = (v7727 + v7758)
  t278 = (v7762 - v7758)
  t279 = (v7786 + v7778)
  t280 = (v7654 + v7770)
  t281 = (v7717 - v7770)
  t282 = (v7673 - v7864)
  t283 = (v7866 + v7857)
  t284 = (v7882 + v7874)
  t285 = (v7896 - v7864)
  t286 = (v7898 - v7892)
  t287 = (v7864 + v7920)
  t288 = -(v7920)
  t289 = (v7177 | v7695)
  t290 = (v8076 | v5161)
  t291 = (v8163 | v8063)
  t292 = (v8165 * v8155)
  t293 = (v8178 - v8172)
  t294 = (v8194 + v8172)
  t295 = (v8155 - v8198)
  t296 = -(v8198)
  t297 = (v8343 | v3667)
  t298 = (v8345 | v3542)
  t299 = concat(extract<63:8>(v8518), ((v8381 == 0) ? 0x1 : 0x0))
  t300 = concat(extract<63:8>(v8518), (((v8381 == 0) ? 0x1 : 0x0) & 0x26))
  t301 = zext<?>(v8548)
  t302 = (v8549 | v8354)
  t303 = (v8558 * v8295)
  t304 = extract<127:64>((zext<?>(v8558) * 0xffffffffc00fe920))
  t305 = (v8318 * v8551)
  t306 = (v8561 | v8565)
  t307 = (v8560 + v8288)
  t308 = (v8569 + zext<?>(v8578))
  t309 = zext<?>(v8616)
  t310 = zext<?>(v8619)
  t311 = zext<?>(v8634)
  t312 = zext<?>(v8637)
  t313 = zext<?>(v8645)
  t314 = zext<?>(v8655)
  t315 = zext<?>(v8663)
  t316 = zext<?>(v8673)
  t317 = zext<?>(v8676)
  t318 = (v8695 + v7489)
  t319 = zext<?>(v8733)
  t320 = zext<?>(v8738)
  t321 = zext<?>(v8749)
  t322 = zext<?>(v8758)
  t323 = zext<?>(v8763)
  t324 = zext<?>(v8766)
  t325 = zext<?>(v8775)
  t326 = zext<?>(v8784)
  t327 = zext<?>(v8829)
  t328 = zext<?>(v8836)
  t329 = zext<?>(v8847)
  t330 = zext<?>(v8856)
  t331 = (v8703 >> 0x20)
  t332 = zext<?>(v8868)
  t333 = zext<?>(v8877)
  t334 = zext<?>(v8886)
  t335 = zext<?>(v8914)
  t336 = zext<?>(v8919)
  t337 = zext<?>(v8935)
  t338 = zext<?>(v8940)
  t339 = zext<?>(v8966)
  t340 = zext<?>(v8971)
  t341 = (v8987 + v8693)
  t342 = (v8997 - v8989)
  t343 = (v9009 + v9007)
  t344 = (v8999 * v9019)
  t345 = (v9011 + v9021)
  t346 = (v9044 + v7195)
  t347 = (v9046 * v5007)
  t348 = (v9070 + v9054)
  t349 = (v9104 * v8834)
  t350 = (v9110 * v8834)
  t351 = (v9116 + v9112)
  t352 = (v9118 * v9019)
  t353 = (v9112 - v9126)
  t354 = (v9138 + v9130)
  t355 = (v9130 - v9148)
  t356 = (v9160 + v9152)
  t357 = (v9182 + v9174)
  t358 = (v9204 + v9196)
  t359 = (v9106 + v9058)
  t360 = (v9218 + v9126)
  t361 = (v9226 + v9148)
  t362 = (v9266 + v9258)
  t363 = (v9268 + v8383)
  t364 = zext<?>(v9368)
  t365 = zext<?>(v10091)
  t366 = zext<?>(v10168)
  t367 = zext<?>(v10245)
  t368 = zext<?>(v10398)
  t369 = zext<?>(v10627)
  t370 = zext<?>(v10666)
  t371 = zext<?>(v10743)
  t372 = zext<?>(v10858)
  t373 = zext<?>(v10897)
  t374 = zext<?>(v10936)
  t375 = (0x20 + v11105)
  t376 = ((v11218 == 1) ? v11220 : v11211)
  t377 = concat(extract<63:8>(v11137), ((v11218 == 1) ? 0x1 : 0x0))
  t378 = concat(0x140400b, ((v11218 == 1) ? 0x1 : 0x0))
  t379 = (v11092 ^ v11258)
  t380 = ((v11272 == 0) ? v11224 : v11258)
  t381 = ((v11272 == 0) ? v11278 : v11276)
  t382 = ((v11272 == 0) ? v11295 : v11293)
  t383 = ((v11272 == 0) ? v11295 : v11299)
  t384 = ((v11272 == 1) ? v11105 : v11150)
  t385 = ((v11272 == 1) ? v11260 : v11152)
  t386 = ((v11272 == 0) ? v11154 : v11311)
  t387 = ((v11331 == 0) ? v11303 : v11260)
  t388 = ((v11331 == 0) ? v11107 : v11315)
  t389 = ((v11331 == 0) ? v11120 : v11154)
  t390 = ((v11331 == 0) ? v11137 : v11319)
  t391 = ((v11353 == 0) ? v11092 : v11341)
  t392 = ((v11362 == 0) ? v11366 : v11364)
  t393 = (v11675 * v11673)
  t394 = (v11681 >> 0x20)
  t395 = (v11690 >> 0x3c)
  t396 = (v11683 >> (zext<64>(extract<7:0>(v11692)) & 0x3f))
  t397 = (v11699 ^ v11677)
  t398 = (v11708 * v11673)
  t399 = (v11715 ^ v11669)
  t400 = (v11671 << 0x30)
  t401 = (v11726 | v11565)
  t402 = (v11740 * v11719)
  t403 = -(v11742)
  t404 = (v11758 * v11719)
  t405 = (v11764 ^ v11669)
  t406 = (v11766 ^ v11760)
  t407 = (v11780 * v11719)
  t408 = (v11786 - v11782)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2056)
  t438 = extract<55:48>(v2056)
  t439 = extract<47:40>(v2056)
  t440 = extract<39:32>(v2056)
  t441 = extract<31:24>(v2056)
  t442 = extract<23:16>(v2056)
  t443 = extract<15:8>(v2056)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2055)
  t459 = extract<55:48>(v2055)
  t460 = extract<47:40>(v2055)
  t461 = extract<39:32>(v2055)
  t462 = extract<31:24>(v2055)
  t463 = extract<23:16>(v2055)
  t464 = extract<15:8>(v2055)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = extract<63:56>(v2403)
  t473 = extract<55:48>(v2403)
  t474 = extract<47:40>(v2403)
  t475 = extract<39:32>(v2403)
  t476 = extract<31:24>(v2403)
  t477 = extract<23:16>(v2403)
  t478 = extract<15:8>(v2403)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2049)
  t487 = extract<55:48>(v2049)
  t488 = extract<47:40>(v2049)
  t489 = extract<39:32>(v2049)
  t490 = extract<31:24>(v2049)
  t491 = extract<23:16>(v2049)
  t492 = extract<15:8>(v2049)
  t493 = extract<63:56>(v2874)
  t494 = extract<55:48>(v2874)
  t495 = extract<47:40>(v2874)
  t496 = extract<39:32>(v2874)
  t497 = extract<31:24>(v2874)
  t498 = extract<23:16>(v2874)
  t499 = extract<15:8>(v2874)
  t500 = extract<63:56>(v2891)
  t501 = extract<55:48>(v2891)
  t502 = extract<47:40>(v2891)
  t503 = extract<39:32>(v2891)
  t504 = extract<31:24>(v2891)
  t505 = extract<23:16>(v2891)
  t506 = extract<15:8>(v2891)
  t507 = extract<63:56>(v2940)
  t508 = extract<55:48>(v2940)
  t509 = extract<47:40>(v2940)
  t510 = extract<39:32>(v2940)
  t511 = extract<31:24>(v2940)
  t512 = extract<23:16>(v2940)
  t513 = extract<15:8>(v2940)
  t514 = extract<31:0>(v3042)
  t515 = extract<31:0>(v3104)
  t516 = extract<63:56>(v3170)
  t517 = extract<55:48>(v3170)
  t518 = extract<47:40>(v3170)
  t519 = extract<39:32>(v3170)
  t520 = extract<31:24>(v3170)
  t521 = extract<23:16>(v3170)
  t522 = extract<15:8>(v3170)
  t523 = extract<63:56>(v3027)
  t524 = extract<55:48>(v3027)
  t525 = extract<47:40>(v3027)
  t526 = extract<39:32>(v3027)
  t527 = extract<31:24>(v3027)
  t528 = extract<23:16>(v3027)
  t529 = extract<15:8>(v3027)
  t530 = extract<31:0>(v3229)
  t531 = extract<63:56>(v3139)
  t532 = extract<55:48>(v3139)
  t533 = extract<47:40>(v3139)
  t534 = extract<39:32>(v3139)
  t535 = extract<31:24>(v3139)
  t536 = extract<23:16>(v3139)
  t537 = extract<15:8>(v3139)
  t538 = extract<63:56>(v3299)
  t539 = extract<55:48>(v3299)
  t540 = extract<47:40>(v3299)
  t541 = extract<39:32>(v3299)
  t542 = extract<31:24>(v3299)
  t543 = extract<23:16>(v3299)
  t544 = extract<15:8>(v3299)
  t545 = extract<31:0>(v3347)
  t546 = extract<31:0>(v3407)
  t547 = extract<31:0>(v3476)
  t548 = extract<63:56>(v3542)
  t549 = extract<55:48>(v3542)
  t550 = extract<47:40>(v3542)
  t551 = extract<39:32>(v3542)
  t552 = extract<31:24>(v3542)
  t553 = extract<23:16>(v3542)
  t554 = extract<15:8>(v3542)
  t555 = ((v3547 == 1) ? 0x1 : 0x0)
  t556 = extract<31:0>(v3560)
  t557 = extract<63:56>(v3392)
  t558 = extract<55:48>(v3392)
  t559 = extract<47:40>(v3392)
  t560 = extract<39:32>(v3392)
  t561 = extract<31:24>(v3392)
  t562 = extract<23:16>(v3392)
  t563 = extract<15:8>(v3392)
  t564 = extract<31:0>(v3597)
  t565 = extract<63:56>(v3515)
  t566 = extract<55:48>(v3515)
  t567 = extract<47:40>(v3515)
  t568 = extract<39:32>(v3515)
  t569 = extract<31:24>(v3515)
  t570 = extract<23:16>(v3515)
  t571 = extract<15:8>(v3515)
  t572 = extract<63:56>(v3667)
  t573 = extract<55:48>(v3667)
  t574 = extract<47:40>(v3667)
  t575 = extract<39:32>(v3667)
  t576 = extract<31:24>(v3667)
  t577 = extract<23:16>(v3667)
  t578 = extract<15:8>(v3667)
  t579 = ((v3672 == 1) ? 0x1 : 0x0)
  t580 = extract<31:0>(v3685)
  t581 = extract<31:0>(v3711)
  t582 = extract<63:56>(v3766)
  t583 = extract<55:48>(v3766)
  t584 = extract<47:40>(v3766)
  t585 = extract<39:32>(v3766)
  t586 = extract<31:24>(v3766)
  t587 = extract<23:16>(v3766)
  t588 = extract<15:8>(v3766)
  t589 = ((v3771 == 1) ? 0x1 : 0x0)
  t590 = extract<31:0>(v3784)
  t591 = extract<31:0>(v4192)
  t592 = extract<31:0>(v4265)
  t593 = (v4315 - v4324)
  t594 = extract<31:0>(v4341)
  t595 = ((v4339 == 1) ? 0x1 : 0x0)
  t596 = extract<63:56>(v4177)
  t597 = extract<55:48>(v4177)
  t598 = extract<47:40>(v4177)
  t599 = extract<39:32>(v4177)
  t600 = extract<31:24>(v4177)
  t601 = extract<23:16>(v4177)
  t602 = extract<15:8>(v4177)
  t603 = extract<31:0>(v4381)
  t604 = extract<63:56>(v4322)
  t605 = extract<55:48>(v4322)
  t606 = extract<47:40>(v4322)
  t607 = extract<39:32>(v4322)
  t608 = extract<31:24>(v4322)
  t609 = extract<23:16>(v4322)
  t610 = extract<15:8>(v4322)
  t611 = (v4435 - v4455)
  t612 = extract<31:0>(v4472)
  t613 = ((v4470 == 1) ? 0x1 : 0x0)
  t614 = extract<31:0>(v4501)
  t615 = (v4540 - v4547)
  t616 = ((v4555 == 1) ? 0x1 : 0x0)
  t617 = extract<31:0>(v4559)
  t618 = (v4474 & extract<31:0>(v4559))
  t619 = ((((v3672 == 1) ? 0x1 : 0x0) & 0x1) & ((v3547 == 1) ? 0x1 : 0x0))
  t620 = zext<?>(v4701)
  t621 = (v4702 & v4705)
  t622 = (v4708 | 0x1)
  t623 = extract<63:56>(v4817)
  t624 = extract<55:48>(v4817)
  t625 = extract<47:40>(v4817)
  t626 = extract<39:32>(v4817)
  t627 = extract<31:24>(v4817)
  t628 = extract<23:16>(v4817)
  t629 = extract<15:8>(v4817)
  t630 = extract<63:56>(v4840)
  t631 = extract<55:48>(v4840)
  t632 = extract<47:40>(v4840)
  t633 = extract<39:32>(v4840)
  t634 = extract<31:24>(v4840)
  t635 = extract<23:16>(v4840)
  t636 = extract<15:8>(v4840)
  t637 = extract<63:56>(v4861)
  t638 = extract<55:48>(v4861)
  t639 = extract<47:40>(v4861)
  t640 = extract<39:32>(v4861)
  t641 = extract<31:24>(v4861)
  t642 = extract<23:16>(v4861)
  t643 = extract<15:8>(v4861)
  t644 = extract<63:56>(v4884)
  t645 = extract<55:48>(v4884)
  t646 = extract<47:40>(v4884)
  t647 = extract<39:32>(v4884)
  t648 = extract<31:24>(v4884)
  t649 = extract<23:16>(v4884)
  t650 = extract<15:8>(v4884)
  t651 = extract<63:56>(v4905)
  t652 = extract<55:48>(v4905)
  t653 = extract<47:40>(v4905)
  t654 = extract<39:32>(v4905)
  t655 = extract<31:24>(v4905)
  t656 = extract<23:16>(v4905)
  t657 = extract<15:8>(v4905)
  t658 = extract<63:56>(v4928)
  t659 = extract<55:48>(v4928)
  t660 = extract<47:40>(v4928)
  t661 = extract<39:32>(v4928)
  t662 = extract<31:24>(v4928)
  t663 = extract<23:16>(v4928)
  t664 = extract<15:8>(v4928)
  t665 = (v3519 - v4947)
  t666 = (v4691 & 0x1)
  t667 = (v4677 & v4705)
  t668 = (v4998 & v4988)
  t669 = extract<63:56>(v5007)
  t670 = extract<55:48>(v5007)
  t671 = extract<47:40>(v5007)
  t672 = extract<39:32>(v5007)
  t673 = extract<31:24>(v5006)
  t674 = extract<23:16>(v5006)
  t675 = extract<15:8>(v5006)
  t676 = extract<63:56>(v5222)
  t677 = extract<55:48>(v5222)
  t678 = extract<47:40>(v5222)
  t679 = extract<39:32>(v5222)
  t680 = extract<31:24>(v5222)
  t681 = extract<23:16>(v5222)
  t682 = extract<15:8>(v5222)
  t683 = extract<63:56>(v5252)
  t684 = extract<55:48>(v5252)
  t685 = extract<47:40>(v5252)
  t686 = extract<39:32>(v5252)
  t687 = extract<31:24>(v5252)
  t688 = extract<23:16>(v5252)
  t689 = extract<15:8>(v5252)
  t690 = extract<63:56>(v5352)
  t691 = extract<55:48>(v5352)
  t692 = extract<47:40>(v5352)
  t693 = extract<39:32>(v5352)
  t694 = extract<31:24>(v5352)
  t695 = extract<23:16>(v5352)
  t696 = extract<15:8>(v5352)
  t697 = extract<31:0>(v7010)
  t698 = extract<63:56>(v7049)
  t699 = extract<55:48>(v7049)
  t700 = extract<47:40>(v7049)
  t701 = extract<39:32>(v7049)
  t702 = extract<31:24>(v7049)
  t703 = extract<23:16>(v7049)
  t704 = extract<15:8>(v7049)
  t705 = extract<31:0>(v7146)
  t706 = (extract<31:0>(v7174) & extract<31:0>(v7127))
  t707 = extract<63:56>(v7195)
  t708 = extract<55:48>(v7195)
  t709 = extract<47:40>(v7195)
  t710 = extract<39:32>(v7195)
  t711 = extract<31:24>(v7195)
  t712 = extract<23:16>(v7195)
  t713 = extract<15:8>(v7195)
  t714 = extract<31:0>(v7448)
  t715 = extract<63:56>(v7489)
  t716 = extract<55:48>(v7489)
  t717 = extract<47:40>(v7489)
  t718 = extract<39:32>(v7489)
  t719 = extract<31:24>(v7489)
  t720 = extract<23:16>(v7489)
  t721 = extract<15:8>(v7489)
  t722 = extract<63:56>(v7615)
  t723 = extract<55:48>(v7615)
  t724 = extract<47:40>(v7615)
  t725 = extract<39:32>(v7615)
  t726 = extract<31:24>(v7615)
  t727 = extract<23:16>(v7615)
  t728 = extract<15:8>(v7615)
  t729 = extract<63:56>(v7697)
  t730 = extract<55:48>(v7697)
  t731 = extract<47:40>(v7697)
  t732 = extract<39:32>(v7697)
  t733 = extract<31:24>(v7697)
  t734 = extract<23:16>(v7697)
  t735 = extract<15:8>(v7697)
  t736 = extract<63:56>(v7836)
  t737 = extract<55:48>(v7836)
  t738 = extract<47:40>(v7836)
  t739 = extract<39:32>(v7836)
  t740 = extract<31:24>(v7836)
  t741 = extract<23:16>(v7836)
  t742 = extract<15:8>(v7836)
  t743 = extract<63:56>(v7950)
  t744 = extract<55:48>(v7950)
  t745 = extract<47:40>(v7950)
  t746 = extract<39:32>(v7950)
  t747 = extract<31:24>(v7950)
  t748 = extract<23:16>(v7950)
  t749 = extract<15:8>(v7950)
  t750 = extract<63:56>(v7177)
  t751 = extract<55:48>(v7177)
  t752 = extract<47:40>(v7177)
  t753 = extract<39:32>(v7177)
  t754 = extract<31:24>(v7176)
  t755 = extract<23:16>(v7176)
  t756 = extract<15:8>(v7176)
  t757 = extract<63:56>(v8256)
  t758 = extract<55:48>(v8256)
  t759 = extract<47:40>(v8256)
  t760 = extract<39:32>(v8256)
  t761 = extract<31:24>(v8256)
  t762 = extract<23:16>(v8256)
  t763 = extract<15:8>(v8256)
  t764 = extract<63:56>(v8383)
  t765 = extract<55:48>(v8383)
  t766 = extract<47:40>(v8383)
  t767 = extract<39:32>(v8383)
  t768 = extract<31:24>(v8383)
  t769 = extract<23:16>(v8383)
  t770 = extract<15:8>(v8383)
  t771 = extract<63:56>(v8396)
  t772 = extract<55:48>(v8396)
  t773 = extract<47:40>(v8396)
  t774 = extract<39:32>(v8396)
  t775 = extract<31:24>(v8396)
  t776 = extract<23:16>(v8396)
  t777 = extract<15:8>(v8396)
  t778 = extract<63:56>(v8409)
  t779 = extract<55:48>(v8409)
  t780 = extract<47:40>(v8409)
  t781 = extract<39:32>(v8409)
  t782 = extract<31:24>(v8409)
  t783 = extract<23:16>(v8409)
  t784 = extract<15:8>(v8409)
  t785 = extract<63:56>(v8505)
  t786 = extract<55:48>(v8505)
  t787 = extract<47:40>(v8505)
  t788 = extract<39:32>(v8505)
  t789 = extract<31:24>(v8505)
  t790 = extract<23:16>(v8505)
  t791 = extract<15:8>(v8505)
  t792 = extract<63:56>(v8518)
  t793 = extract<55:48>(v8518)
  t794 = extract<47:40>(v8518)
  t795 = extract<39:32>(v8518)
  t796 = extract<31:24>(v8518)
  t797 = extract<23:16>(v8518)
  t798 = extract<15:8>(v8518)
  t799 = (((v8381 == 0) ? 0x1 : 0x0) & 0x26)
  t800 = zext<?>(v8547)
  t801 = extract<63:56>(v8584)
  t802 = extract<55:48>(v8584)
  t803 = extract<47:40>(v8584)
  t804 = extract<39:32>(v8584)
  t805 = extract<31:24>(v8584)
  t806 = extract<23:16>(v8584)
  t807 = extract<15:8>(v8584)
  t808 = extract<63:56>(v8576)
  t809 = extract<55:48>(v8576)
  t810 = extract<47:40>(v8576)
  t811 = extract<39:32>(v8576)
  t812 = extract<31:24>(v8576)
  t813 = extract<23:16>(v8576)
  t814 = extract<15:8>(v8576)
  t815 = (v8616 & 0x1)
  t816 = (v8634 & extract<31:0>(v3685))
  t817 = (v8637 & v8619)
  t818 = (v8645 | 0x1)
  t819 = (v8673 & extract<31:0>(v4559))
  t820 = (0x197df180 * v7176)
  t821 = (v8733 + 0xbdc7a4e3)
  t822 = -(v8738)
  t823 = (v8749 * v8655)
  t824 = extract<31:0>(v8703)
  t825 = (v8763 - v8738)
  t826 = (v8738 + v8758)
  t827 = (v8766 - v8758)
  t828 = extract<31:24>(v8775)
  t829 = extract<23:16>(v8775)
  t830 = extract<15:8>(v8775)
  t831 = (0xbb3f4755 * v7176)
  t832 = (v8829 + 0x1a393d49)
  t833 = -(v8836)
  t834 = (v8847 * v8655)
  t835 = (extract<31:0>(v8861) - v8836)
  t836 = (v8836 + v8856)
  t837 = (v8868 - v8856)
  t838 = extract<31:24>(v8877)
  t839 = extract<23:16>(v8877)
  t840 = extract<15:8>(v8877)
  t841 = extract<7:0>(v8877)
  t842 = (v8655 * 0x51900ff5)
  t843 = (v8914 + 0xae6ff00b)
  t844 = extract<31:24>(v8919)
  t845 = extract<23:16>(v8919)
  t846 = extract<15:8>(v8919)
  t847 = (v8655 * 0x51261e9e)
  t848 = (v8935 + 0xaed9e162)
  t849 = extract<31:24>(v8940)
  t850 = extract<23:16>(v8940)
  t851 = extract<15:8>(v8940)
  t852 = extract<7:0>(v8940)
  t853 = (0xdd74bfa3 * v8655)
  t854 = (v8966 + 0x627b573d)
  t855 = extract<31:24>(v8971)
  t856 = extract<23:16>(v8971)
  t857 = extract<15:8>(v8971)
  t858 = extract<63:56>(v9025)
  t859 = extract<55:48>(v9025)
  t860 = extract<47:40>(v9025)
  t861 = extract<31:24>(v9025)
  t862 = extract<23:16>(v9025)
  t863 = extract<15:8>(v9025)
  t864 = extract<63:56>(v9085)
  t865 = extract<55:48>(v9085)
  t866 = extract<47:40>(v9085)
  t867 = extract<39:32>(v9085)
  t868 = extract<31:24>(v9085)
  t869 = extract<23:16>(v9085)
  t870 = extract<15:8>(v9085)
  t871 = concat(v8593, v8594, v8595, v8596, v8597, v8598, v8599, v8600, v8604, v8605, v8606, v8607, v8608, v8609, v8610, v8611)
  t872 = extract<63:56>(v9310)
  t873 = extract<55:48>(v9310)
  t874 = extract<47:40>(v9310)
  t875 = extract<39:32>(v9310)
  t876 = extract<31:24>(v9310)
  t877 = extract<23:16>(v9310)
  t878 = extract<15:8>(v9310)
  t879 = extract<63:56>(v9316)
  t880 = extract<55:48>(v9316)
  t881 = extract<47:40>(v9316)
  t882 = extract<39:32>(v9316)
  t883 = extract<31:24>(v9316)
  t884 = extract<23:16>(v9316)
  t885 = extract<15:8>(v9316)
  t886 = extract<63:56>(v9322)
  t887 = extract<55:48>(v9322)
  t888 = extract<47:40>(v9322)
  t889 = extract<39:32>(v9322)
  t890 = extract<31:24>(v9322)
  t891 = extract<23:16>(v9322)
  t892 = extract<15:8>(v9322)
  t893 = extract<63:56>(v9330)
  t894 = extract<55:48>(v9330)
  t895 = extract<47:40>(v9330)
  t896 = extract<39:32>(v9330)
  t897 = extract<31:24>(v9330)
  t898 = extract<23:16>(v9330)
  t899 = extract<15:8>(v9330)
  t900 = extract<63:56>(v9360)
  t901 = extract<55:48>(v9360)
  t902 = extract<47:40>(v9360)
  t903 = extract<39:32>(v9360)
  t904 = extract<31:24>(v9360)
  t905 = extract<23:16>(v9360)
  t906 = extract<15:8>(v9360)
  t907 = extract<63:56>(v9340)
  t908 = extract<55:48>(v9340)
  t909 = extract<47:40>(v9340)
  t910 = extract<39:32>(v9340)
  t911 = extract<31:24>(v9340)
  t912 = extract<23:16>(v9340)
  t913 = extract<15:8>(v9340)
  t914 = extract<63:56>(v9344)
  t915 = extract<55:48>(v9344)
  t916 = extract<47:40>(v9344)
  t917 = extract<39:32>(v9344)
  t918 = extract<31:24>(v9344)
  t919 = extract<23:16>(v9344)
  t920 = extract<15:8>(v9344)
  t921 = extract<63:56>(v9346)
  t922 = extract<55:48>(v9346)
  t923 = extract<47:40>(v9346)
  t924 = extract<39:32>(v9346)
  t925 = extract<31:24>(v9346)
  t926 = extract<23:16>(v9346)
  t927 = extract<15:8>(v9346)
  t928 = extract<63:56>(v9352)
  t929 = extract<55:48>(v9352)
  t930 = extract<47:40>(v9352)
  t931 = extract<39:32>(v9352)
  t932 = extract<31:24>(v9352)
  t933 = extract<23:16>(v9352)
  t934 = extract<15:8>(v9352)
  t935 = extract<63:56>(v9733)
  t936 = extract<55:48>(v9733)
  t937 = extract<47:40>(v9733)
  t938 = extract<39:32>(v9733)
  t939 = extract<31:24>(v9733)
  t940 = extract<23:16>(v9733)
  t941 = extract<15:8>(v9733)
  t942 = extract<63:56>(v9362)
  t943 = extract<55:48>(v9362)
  t944 = extract<47:40>(v9362)
  t945 = extract<39:32>(v9362)
  t946 = extract<31:24>(v9362)
  t947 = extract<23:16>(v9362)
  t948 = extract<15:8>(v9362)
  t949 = extract<63:56>(v9366)
  t950 = extract<55:48>(v9366)
  t951 = extract<47:40>(v9366)
  t952 = extract<39:32>(v9366)
  t953 = extract<31:24>(v9366)
  t954 = extract<23:16>(v9366)
  t955 = extract<15:8>(v9366)
  t956 = concat(v9424, v9425, v9426, v9427, v9428, v9429, v9430, v9431, v9405, v9406, v9407, v9408, v9409, v9410, v9411, v9412)
  t957 = concat(v9454, v9455, v9456, v9457, v9458, v9459, v9460, v9461, v9435, v9436, v9437, v9438, v9439, v9440, v9441, v9442)
  t958 = concat(v9495, v9496, v9497, v9498, v9499, v9500, v9501, v9502, v9484, v9485, v9486, v9487, v9488, v9489, v9490, v9491)
  t959 = concat(v9601, v9602, v9603, v9604, v9605, v9606, v9607, v9608, v9563, v9564, v9565, v9566, v9567, v9568, v9569, v9570)
  t960 = concat(v9791, v9792, v9793, v9794, v9795, v9796, v9797, v9798, v9780, v9781, v9782, v9783, v9784, v9785, v9786, v9787)
  t961 = concat(v9813, v9814, v9815, v9816, v9817, v9818, v9819, v9820, v9802, v9803, v9804, v9805, v9806, v9807, v9808, v9809)
  t962 = concat(v9854, v9855, v9856, v9857, v9858, v9859, v9860, v9861, v9835, v9836, v9837, v9838, v9839, v9840, v9841, v9842)
  t963 = concat(v9914, v9915, v9916, v9917, v9918, v9919, v9920, v9921, v9895, v9896, v9897, v9898, v9899, v9900, v9901, v9902)
  t964 = concat(v9944, v9945, v9946, v9947, v9948, v9949, v9950, v9951, v9925, v9926, v9927, v9928, v9929, v9930, v9931, v9932)
  t965 = concat(v9955, v9956, v9957, v9958, v9959, v9960, v9961, v9962, v9936, v9937, v9938, v9939, v9940, v9941, v9942, v9943)
  t966 = extract<63:56>(v11092)
  t967 = extract<55:48>(v11092)
  t968 = extract<47:40>(v11092)
  t969 = extract<39:32>(v11092)
  t970 = extract<31:24>(v11092)
  t971 = extract<23:16>(v11092)
  t972 = extract<15:8>(v11092)
  t973 = extract<63:56>(v11107)
  t974 = extract<55:48>(v11107)
  t975 = extract<47:40>(v11107)
  t976 = extract<39:32>(v11107)
  t977 = extract<31:24>(v11107)
  t978 = extract<23:16>(v11107)
  t979 = extract<15:8>(v11107)
  t980 = extract<63:56>(v11120)
  t981 = extract<55:48>(v11120)
  t982 = extract<47:40>(v11120)
  t983 = extract<39:32>(v11120)
  t984 = extract<31:24>(v11120)
  t985 = extract<23:16>(v11120)
  t986 = extract<15:8>(v11120)
  t987 = extract<63:56>(v11137)
  t988 = extract<55:48>(v11137)
  t989 = extract<47:40>(v11137)
  t990 = extract<39:32>(v11137)
  t991 = extract<31:24>(v11137)
  t992 = extract<23:16>(v11137)
  t993 = extract<15:8>(v11137)
  t994 = extract<63:56>(v11152)
  t995 = extract<55:48>(v11152)
  t996 = extract<47:40>(v11152)
  t997 = extract<39:32>(v11152)
  t998 = extract<31:24>(v11152)
  t999 = extract<23:16>(v11152)
  t1000 = extract<15:8>(v11152)
  t1001 = extract<63:56>(v11150)
  t1002 = extract<55:48>(v11150)
  t1003 = extract<47:40>(v11150)
  t1004 = extract<39:32>(v11150)
  t1005 = extract<31:24>(v11150)
  t1006 = extract<23:16>(v11150)
  t1007 = extract<15:8>(v11150)
  t1008 = ((v11218 == 1) ? 0x1 : 0x0)
  t1009 = extract<63:56>(v11280)
  t1010 = extract<55:48>(v11280)
  t1011 = extract<47:40>(v11280)
  t1012 = extract<39:32>(v11280)
  t1013 = extract<31:24>(v11280)
  t1014 = extract<23:16>(v11280)
  t1015 = extract<15:8>(v11280)
  t1016 = extract<63:56>(v11355)
  t1017 = extract<55:48>(v11355)
  t1018 = extract<47:40>(v11355)
  t1019 = extract<39:32>(v11355)
  t1020 = extract<31:24>(v11355)
  t1021 = extract<23:16>(v11355)
  t1022 = extract<15:8>(v11355)
  t1023 = extract<63:56>(v11333)
  t1024 = extract<55:48>(v11333)
  t1025 = extract<47:40>(v11333)
  t1026 = extract<39:32>(v11333)
  t1027 = extract<31:24>(v11333)
  t1028 = extract<23:16>(v11333)
  t1029 = extract<15:8>(v11333)
  t1030 = extract<63:56>(v11335)
  t1031 = extract<55:48>(v11335)
  t1032 = extract<47:40>(v11335)
  t1033 = extract<39:32>(v11335)
  t1034 = extract<31:24>(v11335)
  t1035 = extract<23:16>(v11335)
  t1036 = extract<15:8>(v11335)
  t1037 = extract<63:56>(v11337)
  t1038 = extract<55:48>(v11337)
  t1039 = extract<47:40>(v11337)
  t1040 = extract<39:32>(v11337)
  t1041 = extract<31:24>(v11337)
  t1042 = extract<23:16>(v11337)
  t1043 = extract<15:8>(v11337)
  t1044 = extract<63:56>(v11339)
  t1045 = extract<55:48>(v11339)
  t1046 = extract<47:40>(v11339)
  t1047 = extract<39:32>(v11339)
  t1048 = extract<31:24>(v11339)
  t1049 = extract<23:16>(v11339)
  t1050 = extract<15:8>(v11339)
  t1051 = extract<63:56>(v11274)
  t1052 = extract<55:48>(v11274)
  t1053 = extract<47:40>(v11274)
  t1054 = extract<39:32>(v11274)
  t1055 = extract<31:24>(v11274)
  t1056 = extract<23:16>(v11274)
  t1057 = extract<15:8>(v11274)
  t1058 = extract<63:56>(v11305)
  t1059 = extract<55:48>(v11305)
  t1060 = extract<47:40>(v11305)
  t1061 = extract<39:32>(v11305)
  t1062 = extract<31:24>(v11305)
  t1063 = extract<23:16>(v11305)
  t1064 = extract<15:8>(v11305)
  t1065 = extract<63:56>(v11309)
  t1066 = extract<55:48>(v11309)
  t1067 = extract<47:40>(v11309)
  t1068 = extract<39:32>(v11309)
  t1069 = extract<31:24>(v11309)
  t1070 = extract<23:16>(v11309)
  t1071 = extract<15:8>(v11309)
  t1072 = extract<63:56>(v11313)
  t1073 = extract<55:48>(v11313)
  t1074 = extract<47:40>(v11313)
  t1075 = extract<39:32>(v11313)
  t1076 = extract<31:24>(v11313)
  t1077 = extract<23:16>(v11313)
  t1078 = extract<15:8>(v11313)
  t1079 = extract<63:56>(v11547)
  t1080 = extract<55:48>(v11547)
  t1081 = extract<47:40>(v11547)
  t1082 = extract<39:32>(v11547)
  t1083 = extract<31:24>(v11547)
  t1084 = extract<23:16>(v11547)
  t1085 = extract<15:8>(v11547)
  t1086 = extract<63:56>(v11555)
  t1087 = extract<55:48>(v11555)
  t1088 = extract<47:40>(v11555)
  t1089 = extract<39:32>(v11555)
  t1090 = extract<31:24>(v11555)
  t1091 = extract<23:16>(v11555)
  t1092 = extract<15:8>(v11555)
  t1093 = extract<63:56>(v11587)
  t1094 = extract<55:48>(v11587)
  t1095 = extract<47:40>(v11587)
  t1096 = extract<39:32>(v11587)
  t1097 = extract<31:24>(v11587)
  t1098 = extract<23:16>(v11587)
  t1099 = extract<15:8>(v11587)
  t1100 = extract<63:56>(v11585)
  t1101 = extract<55:48>(v11585)
  t1102 = extract<47:40>(v11585)
  t1103 = extract<39:32>(v11585)
  t1104 = extract<31:24>(v11585)
  t1105 = extract<23:16>(v11585)
  t1106 = extract<15:8>(v11585)
  t1107 = extract<7:0>(v11733)
  t1108 = (0x2 * extract<7:0>(v11733))
  t1109 = (0x3 * extract<7:0>(v11733))
  t1110 = (0x4 * extract<7:0>(v11733))
  t1111 = (0x5 * extract<7:0>(v11733))
  t1112 = (0x6 * extract<7:0>(v11733))
  t1113 = (0x7 * extract<7:0>(v11733))
  t1114 = (0x8 * extract<7:0>(v11733))
  t1115 = (0x9 * extract<7:0>(v11733))
  t1116 = (0xa * extract<7:0>(v11733))
  t1117 = (0xb * extract<7:0>(v11733))
  t1118 = (0xc * extract<7:0>(v11733))
  t1119 = (0xd * extract<7:0>(v11733))
  t1120 = (0xe * extract<7:0>(v11733))
  t1121 = (0xf * extract<7:0>(v11733))
  t1122 = (0x10 * extract<7:0>(v11733))
  t1123 = (0x11 * extract<7:0>(v11733))
  t1124 = (0x12 * extract<7:0>(v11733))
  t1125 = (0x13 * extract<7:0>(v11733))
  t1126 = (0x14 * extract<7:0>(v11733))
  t1127 = (0x15 * extract<7:0>(v11733))
  t1128 = (0x16 * extract<7:0>(v11733))
  t1129 = (0x17 * extract<7:0>(v11733))
  t1130 = (0x18 * extract<7:0>(v11733))
  t1131 = (0x19 * extract<7:0>(v11733))
  t1132 = (0x1a * extract<7:0>(v11733))
  t1133 = (0x1b * extract<7:0>(v11733))
  t1134 = (0x1c * extract<7:0>(v11733))
  t1135 = (0x1d * extract<7:0>(v11733))
  t1136 = (0x1e * extract<7:0>(v11733))
  t1137 = (0x1f * extract<7:0>(v11733))
  t1138 = (0x20 * extract<7:0>(v11733))
  t1139 = (0x21 * extract<7:0>(v11733))
  t1140 = (0x22 * extract<7:0>(v11733))
  t1141 = (0x23 * extract<7:0>(v11733))
  t1142 = (0x24 * extract<7:0>(v11733))
  t1143 = (0x25 * extract<7:0>(v11733))
  t1144 = (0x26 * extract<7:0>(v11733))
  t1145 = (0x27 * extract<7:0>(v11733))
  t1146 = (0x28 * extract<7:0>(v11733))
  t1147 = (0x29 * extract<7:0>(v11733))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142667c35: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425c3f34: mov rbp, rsp
    rbp = v2791;

    // 0x1425c3f3e: mov rax, r12
    rax = v2673;

    // 0x1425c3f41: mov r12, qword ptr [r12 + 0x1a8]
    r12 = v2752;

    // 0x1425c3f49: mov rdi, rax
    rdi = v2813;

    // 0x1425c3f7c: mov r9, rcx
    r9 = v2859;

    // 0x1425c3f86: mov rdx, qword ptr [rdi + 0x120]
    rdx = v2057;

    // 0x1425c3f8d: mov r8, rdi
    r8 = v2817;

    // 0x1425c3f9b: sub rax, rdx
    rax = t1;

    // 0x1425c3fa2: sub rax, rsi
    rax = t2;

    // 0x1425c3faf: add rcx, rax
    rcx = t3;

    // 0x1425c3fb2: imul rcx, r9
    rcx = v2920;

    // 0x1425c3fb6: add rsi, rdx
    rsi = t4;

    // 0x1425c3fb9: add rsi, rcx
    rsi = t5;

    // 0x1425c3fd6: mov rdi, qword ptr [rdi + 0x88]
    rdi = v2058;

    // 0x1425c3fdd: mov r14, r8
    r14 = v2876;

    // 0x1425c4000: mov rsi, rdi
    rsi = v2989;

    // 0x1425c4003: mov r11, rdi
    r11 = v2989;

    // 0x1425c4006: xor rsi, rdx
    rsi = t6;

    // 0x1425c4009: imul rsi, rdx
    rsi = t7;

    // 0x1425c400d: mov rax, rsi
    rax = v3036;

    // 0x1425c4010: shr rax, 0x3c
    rax = t8;

    // 0x1425c401d: mov r8, rsi
    r8 = v3036;

    // 0x1425c4022: shr r8, cl
    r8 = t9;

    // 0x1425c4025: mov ecx, eax
    rcx = t10;

    // 0x1425c4027: shr r8, cl
    r8 = t11;

    // 0x1425c4034: mov r9, r11
    r9 = v3027;

    // 0x1425c4037: xor r9, rdi
    r9 = t12;

    // 0x1425c403a: imul r9, rdi
    r9 = t13;

    // 0x1425c403e: mov rax, r9
    rax = v3098;

    // 0x1425c4041: shr rax, 0x3c
    rax = t14;

    // 0x1425c4045: mov r10, r9
    r10 = v3098;

    // 0x1425c404a: shr r10, cl
    r10 = t15;

    // 0x1425c404d: mov ecx, eax
    rcx = t16;

    // 0x1425c404f: shr r10, cl
    r10 = t17;

    // 0x1425c4052: xor r8, rsi
    r8 = t18;

    // 0x1425c4055: imul r8, rdx
    r8 = t19;

    // 0x1425c4059: xor r10, r9
    r10 = t20;

    // 0x1425c405c: imul r10, rdi
    r10 = t21;

    // 0x1425c4060: xor r10, r8
    r10 = t22;

    // 0x1425c406f: xor rax, r10
    rax = t23;

    // 0x1425c4079: setne cl
    rcx = t24;

    // 0x1425c408e: mov rsi, r11
    rsi = v3027;

    // 0x1425c4091: xor rsi, rdx
    rsi = t25;

    // 0x1425c4094: imul rsi, rdx
    rsi = t26;

    // 0x1425c4098: mov rax, rsi
    rax = v3223;

    // 0x1425c409b: shr rax, 0x3c
    rax = t27;

    // 0x1425c409f: mov rdi, rsi
    rdi = v3223;

    // 0x1425c40aa: shr rdi, cl
    rdi = t28;

    // 0x1425c40ad: mov ecx, eax
    rcx = t29;

    // 0x1425c40af: shr rdi, cl
    rdi = t30;

    // 0x1425c40b2: xor rdi, rsi
    rdi = t31;

    // 0x1425c40b5: imul rdi, rdx
    rdi = t32;

    // 0x1425c40b9: xor rdi, r8
    rdi = t33;

    // 0x1425c40cc: xor rax, rdi
    rax = t34;

    // 0x1425c40d6: setne cl
    rcx = t35;

    // 0x1425c40e7: mov rsi, r11
    rsi = v3027;

    // 0x1425c40ea: xor rsi, rdx
    rsi = t36;

    // 0x1425c40ed: imul rsi, rdx
    rsi = t37;

    // 0x1425c40f1: mov rax, rsi
    rax = v3341;

    // 0x1425c40f4: shr rax, 0x3c
    rax = t38;

    // 0x1425c40f8: mov r13, rsi
    r13 = v3341;

    // 0x1425c40fd: shr r13, cl
    r13 = t39;

    // 0x1425c4100: mov ecx, eax
    rcx = t40;

    // 0x1425c4102: shr r13, cl
    r13 = t41;

    // 0x1425c4105: xor r13, rsi
    r13 = t42;

    // 0x1425c4108: imul r13, rdx
    r13 = t43;

    // 0x1425c410c: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x1425c411a: mov r9, rax
    r9 = v3386;

    // 0x1425c411d: mov rdi, rax
    rdi = v3386;

    // 0x1425c4120: xor r9, rdx
    r9 = t44;

    // 0x1425c4123: imul r9, rdx
    r9 = t45;

    // 0x1425c4127: mov rax, r9
    rax = v3401;

    // 0x1425c412a: shr rax, 0x3c
    rax = t46;

    // 0x1425c4137: mov rsi, r9
    rsi = v3401;

    // 0x1425c413c: shr rsi, cl
    rsi = t47;

    // 0x1425c413f: mov ecx, eax
    rcx = t48;

    // 0x1425c4141: shr rsi, cl
    rsi = t49;

    // 0x1425c4144: xor rsi, r9
    rsi = t50;

    // 0x1425c4151: mov r11, rdi
    r11 = v3392;

    // 0x1425c4154: xor r11, r9
    r11 = t51;

    // 0x1425c4157: imul r11, r9
    r11 = t52;

    // 0x1425c415b: mov rax, r11
    rax = v3470;

    // 0x1425c415e: shr rax, 0x3c
    rax = t53;

    // 0x1425c4162: mov r10, r11
    r10 = v3470;

    // 0x1425c4167: shr r10, cl
    r10 = t54;

    // 0x1425c416a: mov ecx, eax
    rcx = t55;

    // 0x1425c416c: shr r10, cl
    r10 = t56;

    // 0x1425c416f: imul rsi, rdx
    rsi = t57;

    // 0x1425c4173: xor r10, r11
    r10 = t58;

    // 0x1425c4176: imul r10, r9
    r10 = t59;

    // 0x1425c417a: xor r13, r8
    r13 = t60;

    // 0x1425c417d: xor rsi, r10
    rsi = t61;

    // 0x1425c418c: xor rcx, rsi
    rcx = t62;

    // 0x1425c4196: sete al
    rax = t63;

    // 0x1425c41aa: mov rsi, rdi
    rsi = v3392;

    // 0x1425c41ad: xor rsi, rdx
    rsi = t64;

    // 0x1425c41b0: imul rsi, rdx
    rsi = t65;

    // 0x1425c41b4: mov rax, rsi
    rax = v3591;

    // 0x1425c41b7: shr rax, 0x3c
    rax = t66;

    // 0x1425c41bb: mov r9, rsi
    r9 = v3591;

    // 0x1425c41c3: shr r9, cl
    r9 = t67;

    // 0x1425c41c6: mov ecx, eax
    rcx = t68;

    // 0x1425c41c8: shr r9, cl
    r9 = t69;

    // 0x1425c41cb: xor r9, rsi
    r9 = t70;

    // 0x1425c41ce: imul r9, rdx
    r9 = t71;

    // 0x1425c41d2: xor r9, r10
    r9 = t72;

    // 0x1425c41e8: xor rcx, r9
    rcx = t73;

    // 0x1425c41f2: sete al
    rax = t74;

    // 0x1425c4202: mov rsi, rdi
    rsi = v3392;

    // 0x1425c4205: xor rsi, rdx
    rsi = t75;

    // 0x1425c4208: imul rsi, rdx
    rsi = t76;

    // 0x1425c420c: mov rax, rsi
    rax = v3705;

    // 0x1425c420f: shr rax, 0x3c
    rax = t77;

    // 0x1425c4213: mov r9, rsi
    r9 = v3705;

    // 0x1425c4218: shr r9, cl
    r9 = t78;

    // 0x1425c421b: mov ecx, eax
    rcx = t79;

    // 0x1425c421d: shr r9, cl
    r9 = t80;

    // 0x1425c4220: xor r9, rsi
    r9 = t81;

    // 0x1425c4223: imul r9, rdx
    r9 = t82;

    // 0x1425c4227: xor r9, r10
    r9 = t83;

    // 0x1425c4236: xor rcx, r9
    rcx = t84;

    // 0x1425c4240: sete al
    rax = t85;

    // 0x1425c4246: mov rdi, r14
    rdi = v2991;

    // 0x1425c4250: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x1425c4261: mov rsi, rax
    rsi = v3806;

    // 0x1425c4264: mov r10, rax
    r10 = v3806;

    // 0x1425c4267: xor rsi, rdx
    rsi = v3808;

    // 0x1425c426e: mov rax, rsi
    rax = v3821;

    // 0x1425c4280: mov r8, rsi
    r8 = v3821;

    // 0x1425c4298: mov r11, r10
    r11 = v3812;

    // 0x1425c429b: xor r11, r9
    r11 = v3871;

    // 0x1425c42a2: mov rax, r11
    rax = v3882;

    // 0x1425c42a9: mov rbx, r11
    rbx = v3882;

    // 0x1425c42c8: mov r11, r8
    r11 = v3922;

    // 0x1425c42ea: mov r8, r10
    r8 = v3812;

    // 0x1425c42f4: mov rsi, r10
    rsi = v3812;

    // 0x1425c42f7: xor rsi, rdx
    rsi = v3972;

    // 0x1425c42fe: mov rax, rsi
    rax = v3996;

    // 0x1425c4305: mov r9, rsi
    r9 = v3996;

    // 0x1425c4321: mov rsi, r11
    rsi = v3944;

    // 0x1425c434c: mov r9, r8
    r9 = v3974;

    // 0x1425c434f: xor r9, rdx
    r9 = v4083;

    // 0x1425c4356: mov rax, r9
    rax = v4094;

    // 0x1425c435d: mov r11, r9
    r11 = v4094;

    // 0x1425c438a: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x1425c439b: mov r9, rax
    r9 = v4171;

    // 0x1425c439e: mov r8, rax
    r8 = v4171;

    // 0x1425c43a1: xor r9, rdx
    r9 = t86;

    // 0x1425c43a4: imul r9, rdx
    r9 = t87;

    // 0x1425c43a8: mov rax, r9
    rax = v4186;

    // 0x1425c43ab: shr rax, 0x3c
    rax = t88;

    // 0x1425c43bf: mov r11, r9
    r11 = v4186;

    // 0x1425c43c4: shr r11, cl
    r11 = t89;

    // 0x1425c43c7: mov ecx, eax
    rcx = t90;

    // 0x1425c43c9: shr r11, cl
    r11 = t91;

    // 0x1425c43d6: mov r15, r8
    r15 = v4177;

    // 0x1425c43d9: xor r15, r14
    r15 = t92;

    // 0x1425c43dc: imul r15, r14
    r15 = t93;

    // 0x1425c43e0: mov rax, r15
    rax = v4259;

    // 0x1425c43e3: shr rax, 0x3c
    rax = t94;

    // 0x1425c43e7: mov rsi, r15
    rsi = v4259;

    // 0x1425c43ec: shr rsi, cl
    rsi = t95;

    // 0x1425c43ef: mov ecx, eax
    rcx = t96;

    // 0x1425c43f1: shr rsi, cl
    rsi = t97;

    // 0x1425c43f4: xor r11, r9
    r11 = t98;

    // 0x1425c43f7: imul r11, rdx
    r11 = t99;

    // 0x1425c43fb: xor rsi, r15
    rsi = t100;

    // 0x1425c43fe: imul rsi, r14
    rsi = t101;

    // 0x1425c4402: xor r11, rsi
    r11 = t102;

    // 0x1425c4405: mov r14, rsi
    r14 = v4311;

    // 0x1425c4417: sete cl
    rcx = t103;

    // 0x1425c441a: mov esi, ecx
    rsi = t104;

    // 0x1425c4433: mov r9, r8
    r9 = v4177;

    // 0x1425c4436: xor r9, rdx
    r9 = t105;

    // 0x1425c4439: imul r9, rdx
    r9 = t106;

    // 0x1425c443d: mov rax, r9
    rax = v4375;

    // 0x1425c4440: shr rax, 0x3c
    rax = t107;

    // 0x1425c4444: mov r11, r9
    r11 = v4375;

    // 0x1425c444c: shr r11, cl
    r11 = t108;

    // 0x1425c444f: mov ecx, eax
    rcx = t109;

    // 0x1425c4451: shr r11, cl
    r11 = t110;

    // 0x1425c4454: xor r11, r9
    r11 = t111;

    // 0x1425c4457: imul r11, rdx
    r11 = t112;

    // 0x1425c445b: mov edx, esi
    rdx = t104;

    // 0x1425c445d: mov r15, qword ptr [rbp - 0x60]
    r15 = v3010;

    // 0x1425c4464: xor r11, r14
    r11 = t113;

    // 0x1425c4467: mov r9, r14
    r9 = v4322;

    // 0x1425c4480: sete cl
    rcx = t114;

    // 0x1425c4483: mov esi, ecx
    rsi = t115;

    // 0x1425c4495: mov r11, r8
    r11 = v4177;

    // 0x1425c4498: xor r11, rdi
    r11 = t116;

    // 0x1425c449b: imul r11, rdi
    r11 = t117;

    // 0x1425c449f: mov rax, r11
    rax = v4495;

    // 0x1425c44a2: shr rax, 0x3c
    rax = t118;

    // 0x1425c44a6: mov r14, r11
    r14 = v4495;

    // 0x1425c44ab: shr r14, cl
    r14 = t119;

    // 0x1425c44ae: mov ecx, eax
    rcx = t120;

    // 0x1425c44b0: shr r14, cl
    r14 = t121;

    // 0x1425c44b3: xor r14, r11
    r14 = t122;

    // 0x1425c44b6: imul r14, rdi
    r14 = t123;

    // 0x1425c44ba: xor r14, r9
    r14 = t124;

    // 0x1425c44cf: sete cl
    rcx = t125;

    // 0x1425c44d8: mov eax, esi
    rax = t115;

    // 0x1425c44da: and eax, ecx
    rax = t126;

    // 0x1425c44de: mov r11, rax
    r11 = v4578;

    // 0x1425c44eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2976;

    // 0x1425c44ff: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2859;

    // 0x1425c4518: mov r8d, dword ptr [rbp - 0x48]
    r8 = t127;

    // 0x1425c451c: mov eax, r8d
    rax = t127;

    // 0x1425c451f: and al, dil
    rax = t128;

    // 0x1425c4522: mov r12, rdi
    r12 = v4634;

    // 0x1425c4525: mov edi, dword ptr [rbp - 0x4c]
    rdi = t129;

    // 0x1425c4528: and al, dil
    rax = t130;

    // 0x1425c452b: movzx r9d, al
    r9 = t131;

    // 0x1425c452f: mov ebx, dword ptr [rbp - 0x44]
    rbx = t132;

    // 0x1425c4532: and r9d, ebx
    r9 = t133;

    // 0x1425c4537: or r9d, r11d
    r9 = t133;

    // 0x1425c453a: or r9d, edx
    r9 = t134;

    // 0x1425c4547: mov rax, r9
    rax = v4731;

    // 0x1425c454a: mul rcx
    rax = t135;
    rdx = t136;

    // 0x1425c454d: mov r11, rax
    r11 = v4742;

    // 0x1425c4550: mov rcx, rdx
    rcx = v4743;

    // 0x1425c455d: imul rax, r9
    rax = t137;

    // 0x1425c4561: add rcx, rax
    rcx = t138;

    // 0x1425c456e: imul r15, r9
    r15 = t139;

    // 0x1425c457c: mov rax, r9
    rax = v4731;

    // 0x1425c457f: mul rdx
    rax = t140;
    rdx = t141;

    // 0x1425c4582: mov rsi, rax
    rsi = v4775;

    // 0x1425c4585: mov r14, rdx
    r14 = v4776;

    // 0x1425c4588: add r14, r15
    r14 = t142;

    // 0x1425c4595: imul r15, r9
    r15 = t143;

    // 0x1425c45a3: mov rax, r9
    rax = v4731;

    // 0x1425c45a6: mul rdx
    rax = t144;
    rdx = t145;

    // 0x1425c45a9: add rdx, r15
    rdx = t146;

    // 0x1425c45b6: add rax, r9
    rax = t147;

    // 0x1425c45b9: mov r9, rax
    r9 = v4817;

    // 0x1425c45cd: adc rax, rdx
    rax = t148;

    // 0x1425c45e1: add rax, rsi
    rax = t149;

    // 0x1425c45e4: mov r15, rax
    r15 = v4861;

    // 0x1425c45f8: adc rax, r14
    rax = t150;

    // 0x1425c460c: add rax, r11
    rax = t151;

    // 0x1425c460f: mov r11, rax
    r11 = v4905;

    // 0x1425c4623: adc rax, rcx
    rax = t152;

    // 0x1425c463e: sete dl
    rdx = t153;

    // 0x1425c4648: setne al
    rax = t154;

    // 0x1425c464b: mov r14, r12
    r14 = v4689;

    // 0x1425c464e: and edi, r14d
    rdi = t155;

    // 0x1425c4651: mov edx, r8d
    rdx = t127;

    // 0x1425c4654: and edx, ebx
    rdx = t156;

    // 0x1425c4656: and edx, edi
    rdx = t157;

    // 0x1425c4663: mov r12, qword ptr [rbp - 0x20]
    r12 = v2976;

    // 0x1425c4671: mov r8, rcx
    r8 = v5043;

    // 0x1425c467b: or rax, qword ptr [rbp - 0x38]
    rax = t158;

    // 0x1425c467f: mov r10, qword ptr [rbp - 0x58]
    r10 = v3317;

    // 0x1425c4683: or r10, rax
    r10 = t159;

    // 0x1425c4686: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2815;

    // 0x1425c469d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3010;

    // 0x1425c46ae: mov rdi, rsi
    rdi = v5083;

    // 0x1425c46be: or rdi, rax
    rdi = v5134;

    // 0x1425c46c1: or rdi, qword ptr [rbp - 0xd8]
    rdi = v5154;

    // 0x1425c46cf: mov rax, r10
    rax = v5072;

    // 0x1425c46d2: or rax, rdx
    rax = t160;

    // 0x1425c46d5: or rax, rdi
    rax = t161;

    // 0x1425c46d8: or rax, r8
    rax = v5188;

    // 0x1425c46db: mov rcx, rax
    rcx = v5195;

    // 0x1425c46e8: imul rax, rcx
    rax = t162;

    // 0x1425c46f6: add rcx, rax
    rcx = t163;

    // 0x1425c46f9: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2991;

    // 0x1425c4700: imul rcx, qword ptr [r12 + 0x158]
    rcx = t164;

    // 0x1425c4719: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425c4724: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425c4748: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1425c4763: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425c478c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1425c47e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2940;

    // 0x1425c47f6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2891;

    // 0x1425c47fa: mov rdx, rcx
    rdx = v5442;

    // 0x1425c47fd: sub rdx, rax
    rdx = t165;

    // 0x1425c480a: add rsi, rdx
    rsi = t166;

    // 0x1425c480d: mov r12, r14
    r12 = v4986;

    // 0x1425c4810: imul rsi, r14
    rsi = v5456;

    // 0x1425c4814: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2874;

    // 0x1425c4818: add rax, rdi
    rax = t167;

    // 0x1425c481b: add rax, rsi
    rax = t168;

    // 0x1425c4839: mov rdx, rcx
    rdx = v5442;

    // 0x1425c483c: mov r14, rcx
    r14 = v5442;

    // 0x1425c483f: sub rdx, rax
    rdx = t169;

    // 0x1425c484c: add rsi, rdx
    rsi = t170;

    // 0x1425c484f: imul rsi, r12
    rsi = v5532;

    // 0x1425c4853: mov rcx, r12
    rcx = v5464;

    // 0x1425c4856: add rax, rdi
    rax = t171;

    // 0x1425c4859: add rax, rsi
    rax = t172;

    // 0x1425c4877: mov rdx, r14
    rdx = v5520;

    // 0x1425c487a: sub rdx, rax
    rdx = t173;

    // 0x1425c4887: add rsi, rdx
    rsi = t174;

    // 0x1425c488a: imul rsi, r12
    rsi = v5604;

    // 0x1425c488e: add rax, rdi
    rax = t175;

    // 0x1425c4891: add rax, rsi
    rax = t176;

    // 0x1425c48af: mov rdx, r14
    rdx = v5520;

    // 0x1425c48b2: sub rdx, rax
    rdx = t177;

    // 0x1425c48bf: add rsi, rdx
    rsi = t178;

    // 0x1425c48c2: imul rsi, r12
    rsi = v5674;

    // 0x1425c48c6: add rax, rdi
    rax = t179;

    // 0x1425c48c9: add rax, rsi
    rax = t180;

    // 0x1425c48e7: mov rdx, r14
    rdx = v5520;

    // 0x1425c48ea: sub rdx, rax
    rdx = t181;

    // 0x1425c48f7: add rsi, rdx
    rsi = t182;

    // 0x1425c48fa: imul rsi, r12
    rsi = v5744;

    // 0x1425c48fe: add rax, rdi
    rax = t183;

    // 0x1425c4901: add rax, rsi
    rax = t184;

    // 0x1425c491f: mov rdx, r14
    rdx = v5520;

    // 0x1425c4922: sub rdx, rax
    rdx = t185;

    // 0x1425c492f: add rsi, rdx
    rsi = t186;

    // 0x1425c4932: imul rsi, r12
    rsi = v5814;

    // 0x1425c4936: add rax, rdi
    rax = t187;

    // 0x1425c4939: add rax, rsi
    rax = t188;

    // 0x1425c4957: mov rdx, r14
    rdx = v5520;

    // 0x1425c495a: sub rdx, rax
    rdx = t189;

    // 0x1425c4967: add rsi, rdx
    rsi = t190;

    // 0x1425c496a: imul rsi, r12
    rsi = v5884;

    // 0x1425c496e: add rax, rdi
    rax = t191;

    // 0x1425c4971: add rax, rsi
    rax = t192;

    // 0x1425c49aa: mov rdx, r12
    rdx = v5978;

    // 0x1425c49ad: mov rax, qword ptr [rbp - 0x40]
    rax = v3027;

    // 0x1425c49b1: sub rdx, rax
    rdx = t193;

    // 0x1425c49b4: imul rdx, rcx
    rdx = v5984;

    // 0x1425c49c8: mov r9, rsi
    r9 = v5996;

    // 0x1425c49db: mov rdi, r9
    rdi = v6035;

    // 0x1425c49e2: or rdi, r8
    rdi = v6002;

    // 0x1425c4a3e: mov r8, r12
    r8 = v5978;

    // 0x1425c4a41: mov rsi, r12
    rsi = v5978;

    // 0x1425c4a47: imul r8, rcx
    r8 = v6191;

    // 0x1425c4a5c: mov r9, r14
    r9 = v5520;

    // 0x1425c4a5f: sub r9, rdi
    r9 = t194;

    // 0x1425c4a6c: add r10, r9
    r10 = t195;

    // 0x1425c4a6f: imul r10, rcx
    r10 = v6226;

    // 0x1425c4a73: mov r11, rcx
    r11 = v5544;

    // 0x1425c4a76: mov r15, qword ptr [rbp - 0x30]
    r15 = v2874;

    // 0x1425c4a7a: add rdi, r15
    rdi = t196;

    // 0x1425c4a7d: add rdi, r10
    rdi = t197;

    // 0x1425c4ab8: mov r12, qword ptr [rbp - 0x40]
    r12 = v3027;

    // 0x1425c4acb: mov rdx, rcx
    rdx = v6341;

    // 0x1425c4ae8: or rdx, r8
    rdx = v6354;

    // 0x1425c4aeb: mov rax, rcx
    rax = v6341;

    // 0x1425c4b0c: or rdx, rax
    rdx = v6456;

    // 0x1425c4b12: imul rsi, r11
    rsi = v6479;

    // 0x1425c4b26: mov rsi, r14
    rsi = v5520;

    // 0x1425c4b29: sub rsi, rax
    rsi = t198;

    // 0x1425c4b36: add rdi, rsi
    rdi = t199;

    // 0x1425c4b39: imul rdi, r11
    rdi = v6514;

    // 0x1425c4b3d: add rax, r15
    rax = t200;

    // 0x1425c4b40: add rax, rdi
    rax = t201;

    // 0x1425c4b54: sete sil
    rsi = t202;

    // 0x1425c4b5f: sbb sil, 0
    rsi = t202;

    // 0x1425c4b63: shl sil, 5
    rsi = t202;

    // 0x1425c4b67: or sil, dil
    rsi = t202;

    // 0x1425c4b85: mov rdx, r14
    rdx = v5520;

    // 0x1425c4b88: sub rdx, rax
    rdx = t203;

    // 0x1425c4b95: add rdi, rdx
    rdi = t204;

    // 0x1425c4b98: imul rdi, r11
    rdi = v6648;

    // 0x1425c4b9c: add rax, r15
    rax = t205;

    // 0x1425c4b9f: add rax, rdi
    rax = t206;

    // 0x1425c4baf: sub r14, rdx
    r14 = t207;

    // 0x1425c4bbc: add rdi, r14
    rdi = t208;

    // 0x1425c4bbf: imul rdi, r11
    rdi = v6695;

    // 0x1425c4bc3: add rdi, rdx
    rdi = t209;

    // 0x1425c4bd3: sub rdx, rdi
    rdx = t210;

    // 0x1425c4be0: add r8, rdx
    r8 = t211;

    // 0x1425c4be3: mov r11, qword ptr [rbp - 0x20]
    r11 = v2976;

    // 0x1425c4be7: imul r8, r11
    r8 = v6734;

    // 0x1425c4bf8: sub rdx, rdi
    rdx = t212;

    // 0x1425c4bfb: sub rdx, r8
    rdx = t213;

    // 0x1425c4c08: add r9, rdx
    r9 = t214;

    // 0x1425c4c0b: add rdi, r15
    rdi = t215;

    // 0x1425c4c0e: add rdi, r8
    rdi = t216;

    // 0x1425c4c11: mov r10, qword ptr [rbp - 0x60]
    r10 = v3010;

    // 0x1425c4c19: add rdi, r9
    rdi = v6791;

    // 0x1425c4c30: mov r8, qword ptr [rbp - 0x70]
    r8 = v5291;

    // 0x1425c4c3a: mov r9, r8
    r9 = v6826;

    // 0x1425c4c4a: imul r8, r11
    r8 = v6846;

    // 0x1425c4c75: mov rbx, rcx
    rbx = v6904;

    // 0x1425c4cb7: mov r11, r10
    r11 = v6799;

    // 0x1425c4cba: add rdx, r8
    rdx = v6960;

    // 0x1425c4ccb: mov r9, r12
    r9 = v6339;

    // 0x1425c4cce: xor r9, r8
    r9 = t217;

    // 0x1425c4cd1: imul r9, r8
    r9 = t218;

    // 0x1425c4cd5: mov rdx, r9
    rdx = v7004;

    // 0x1425c4cd8: shr rdx, 0x3c
    rdx = t219;

    // 0x1425c4cdc: mov r10, r9
    r10 = v7004;

    // 0x1425c4ce5: shr r10, cl
    r10 = t220;

    // 0x1425c4ce8: mov ecx, edx
    rcx = t221;

    // 0x1425c4cea: shr r10, cl
    r10 = t222;

    // 0x1425c4ced: xor r10, r9
    r10 = t223;

    // 0x1425c4cf0: imul r10, r8
    r10 = t224;

    // 0x1425c4cf4: xor r10, qword ptr [rbp - 0x80]
    r10 = t225;

    // 0x1425c4d11: add r8, r10
    r8 = t226;

    // 0x1425c4d17: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3299;

    // 0x1425c4d1e: or rcx, qword ptr [rbp - 0x98]
    rcx = t227;

    // 0x1425c4d45: sete r9b
    r9 = t228;

    // 0x1425c4d53: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3392;

    // 0x1425c4d57: xor rdx, rdi
    rdx = t229;

    // 0x1425c4d5a: imul rdx, rdi
    rdx = t230;

    // 0x1425c4d5e: mov rax, rdx
    rax = v7140;

    // 0x1425c4d61: shr rax, 0x3c
    rax = t231;

    // 0x1425c4d65: mov r10, rdx
    r10 = v7140;

    // 0x1425c4d6b: shr r10, cl
    r10 = t232;

    // 0x1425c4d6e: mov ecx, eax
    rcx = t233;

    // 0x1425c4d70: shr r10, cl
    r10 = t234;

    // 0x1425c4d73: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4971;

    // 0x1425c4d7a: and r15d, r9d
    r15 = t235;

    // 0x1425c4d7d: xor r10, rdx
    r10 = t236;

    // 0x1425c4d80: imul r10, rdi
    r10 = t237;

    // 0x1425c4d84: xor r10, qword ptr [rbp - 0x190]
    r10 = t238;

    // 0x1425c4d8b: mov rcx, r10
    rcx = v7195;

    // 0x1425c4d95: imul r8, r15
    r8 = t239;

    // 0x1425c4da3: sub rax, r8
    rax = t240;

    // 0x1425c4da6: imul rax, qword ptr [rbp - 0x10]
    rax = v7221;

    // 0x1425c4dab: add rax, r8
    rax = t241;

    // 0x1425c4dae: sub rcx, rax
    rcx = t242;

    // 0x1425c4dbb: add r8, rcx
    r8 = t243;

    // 0x1425c4dbe: imul r8, qword ptr [rbp - 0xd0]
    r8 = t244;

    // 0x1425c4dc6: add r8, rax
    r8 = t245;

    // 0x1425c4dc9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6341;

    // 0x1425c4dd8: or rdx, rax
    rdx = v7280;

    // 0x1425c4ddf: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2991;

    // 0x1425c4df4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3812;

    // 0x1425c4dfb: add rcx, rax
    rcx = v7308;

    // 0x1425c4e0f: xor rax, rsi
    rax = v7329;

    // 0x1425c4e16: mov rdx, rax
    rdx = v7338;

    // 0x1425c4e1d: mov rdi, rax
    rdi = v7338;

    // 0x1425c4e46: sub rax, r8
    rax = t246;

    // 0x1425c4e49: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5119;

    // 0x1425c4e50: imul rax, rbx
    rax = v7391;

    // 0x1425c4e54: sub rdi, r8
    rdi = t247;

    // 0x1425c4e57: sub rdi, rax
    rdi = t248;

    // 0x1425c4e64: add rsi, rdi
    rsi = t249;

    // 0x1425c4e71: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4177;

    // 0x1425c4e78: xor rcx, rdi
    rcx = t250;

    // 0x1425c4e7b: imul rcx, rdi
    rcx = t251;

    // 0x1425c4e7f: mov rdx, rcx
    rdx = v7442;

    // 0x1425c4e82: shr rdx, 0x3c
    rdx = t252;

    // 0x1425c4e86: mov r10, rcx
    r10 = v7442;

    // 0x1425c4e89: mov r9, rcx
    r9 = v7442;

    // 0x1425c4e8c: mov cl, byte ptr [rbp - 2]
    rcx = t253;

    // 0x1425c4e8f: shr r10, cl
    r10 = t254;

    // 0x1425c4e92: mov ecx, edx
    rcx = t255;

    // 0x1425c4e94: shr r10, cl
    r10 = t256;

    // 0x1425c4e97: xor r10, r9
    r10 = t257;

    // 0x1425c4e9a: imul r10, rdi
    r10 = t258;

    // 0x1425c4e9e: xor r10, qword ptr [rbp - 0x1a8]
    r10 = t259;

    // 0x1425c4eac: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5043;

    // 0x1425c4eb7: lea rcx, [rax + rsi]
    rcx = v7401;

    // 0x1425c4ebb: add rcx, r8
    rcx = t260;

    // 0x1425c4ebe: mov rdx, r10
    rdx = v7489;

    // 0x1425c4ec1: sub rdx, r8
    rdx = t261;

    // 0x1425c4ec4: sub rdx, rax
    rdx = t262;

    // 0x1425c4ec7: sub rdx, rsi
    rdx = v7533;

    // 0x1425c4ed4: sub rax, rcx
    rax = t263;

    // 0x1425c4ed7: mov r10, qword ptr [rbp - 0x108]
    r10 = v5141;

    // 0x1425c4ee2: sub rdx, rax
    rdx = v7541;

    // 0x1425c4eef: add rsi, rdx
    rsi = t264;

    // 0x1425c4ef2: add rcx, qword ptr [rbp - 0x118]
    rcx = t265;

    // 0x1425c4ef9: add rcx, rax
    rcx = v7583;

    // 0x1425c4f06: add rax, rcx
    rax = t266;

    // 0x1425c4f09: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4578;

    // 0x1425c4f14: add rax, rsi
    rax = v7601;

    // 0x1425c4f28: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3392;

    // 0x1425c4f2c: imul rax, rsi
    rax = t267;

    // 0x1425c4f30: sub rax, r13
    rax = v7638;

    // 0x1425c4f33: imul rax, r15
    rax = t268;

    // 0x1425c4f37: add rax, r13
    rax = v7650;

    // 0x1425c4f44: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2815;

    // 0x1425c4f4e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2874;

    // 0x1425c4f52: mov rdx, r14
    rdx = v7673;

    // 0x1425c4f55: sub rdx, rax
    rdx = t269;

    // 0x1425c4f58: add rdx, rcx
    rdx = t270;

    // 0x1425c4f5b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5083;

    // 0x1425c4f5f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5007;

    // 0x1425c4f66: or r9, r13
    r9 = t271;

    // 0x1425c4f6d: mov rcx, rsi
    rcx = v7636;

    // 0x1425c4f70: sub rcx, rax
    rcx = t272;

    // 0x1425c4f73: mov rsi, rcx
    rsi = v7717;

    // 0x1425c4f76: imul rsi, r9
    rsi = t273;

    // 0x1425c4f7a: mov r9, rdi
    r9 = v7507;

    // 0x1425c4f7d: or r9, rbx
    r9 = v7399;

    // 0x1425c4f80: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7114;

    // 0x1425c4f84: sub rdi, rax
    rdi = t274;

    // 0x1425c4f87: sub rdi, rsi
    rdi = t275;

    // 0x1425c4f8a: imul rdi, r9
    rdi = v7750;

    // 0x1425c4f8e: sub rdx, rsi
    rdx = t276;

    // 0x1425c4f91: add rsi, rdi
    rsi = t277;

    // 0x1425c4f94: sub rdx, rdi
    rdx = t278;

    // 0x1425c4fa1: add rdi, rdx
    rdi = t279;

    // 0x1425c4fa4: add rax, rsi
    rax = t280;

    // 0x1425c4fa7: sub rcx, rsi
    rcx = t281;

    // 0x1425c4fae: add rax, rdi
    rax = v7796;

    // 0x1425c4fb1: sub rcx, rdi
    rcx = v7804;

    // 0x1425c4fb8: add rcx, rax
    rcx = v7816;

    // 0x1425c4fcc: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5252;

    // 0x1425c4fd3: sub r14, rcx
    r14 = t282;

    // 0x1425c4fd6: add r14, rax
    r14 = t283;

    // 0x1425c4fe3: add rax, r14
    rax = t284;

    // 0x1425c4fe6: imul rax, r9
    rax = v7884;

    // 0x1425c4fea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3027;

    // 0x1425c4fee: sub rdx, rcx
    rdx = t285;

    // 0x1425c4ff1: sub rdx, rax
    rdx = t286;

    // 0x1425c4ff8: mov rbx, r10
    rbx = v7559;

    // 0x1425c4ffb: add rdx, rax
    rdx = v7892;

    // 0x1425c4ffe: add rcx, rdx
    rcx = t287;

    // 0x1425c5001: neg rdx
    rdx = t288;

    // 0x1425c5008: mov r14, r11
    r14 = v7609;

    // 0x1425c500b: add rdx, rcx
    rdx = v7928;

    // 0x1425c5012: mov rax, qword ptr [rbp - 0x120]
    rax = v4905;

    // 0x1425c5019: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5278;

    // 0x1425c5027: mov rsi, rdx
    rsi = v7974;

    // 0x1425c502a: mov rax, qword ptr [rbp - 0x188]
    rax = v4928;

    // 0x1425c5035: add rsi, rax
    rsi = v7993;

    // 0x1425c5038: add rsi, qword ptr [rbp - 0x128]
    rsi = v5933;

    // 0x1425c503f: mov rax, qword ptr [rbp - 0x130]
    rax = v4861;

    // 0x1425c5046: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5304;

    // 0x1425c5057: mov r8, rdx
    r8 = v8018;

    // 0x1425c505a: mov rax, qword ptr [rbp - 0x198]
    rax = v4884;

    // 0x1425c5065: add r8, rax
    r8 = v8037;

    // 0x1425c5068: add r8, qword ptr [rbp - 0x138]
    r8 = v5948;

    // 0x1425c507e: mov r10, r15
    r10 = v7177;

    // 0x1425c5088: or r15, r13
    r15 = t289;

    // 0x1425c508b: or r15, qword ptr [rbp - 0x170]
    r15 = t290;

    // 0x1425c5092: or r15, qword ptr [rbp - 0xc8]
    r15 = v8083;

    // 0x1425c50a1: add r15, rax
    r15 = v8059;

    // 0x1425c50a4: mov rax, qword ptr [rbp - 0x140]
    rax = v4817;

    // 0x1425c50ab: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5330;

    // 0x1425c50b9: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4840;

    // 0x1425c50c4: add rdx, rax
    rdx = v8131;

    // 0x1425c50c7: add rdx, qword ptr [rbp - 0x148]
    rdx = v5963;

    // 0x1425c50ce: mov rax, qword ptr [rbp - 0x38]
    rax = v5352;

    // 0x1425c50d2: mov r11, qword ptr [rbp - 0x20]
    r11 = v7114;

    // 0x1425c50d6: sub rax, r11
    rax = v8151;

    // 0x1425c50d9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7697;

    // 0x1425c50dd: or rdi, r10
    rdi = t291;

    // 0x1425c50e0: imul rdi, rax
    rdi = t292;

    // 0x1425c50e4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5265;

    // 0x1425c50eb: sub rcx, r11
    rcx = v8176;

    // 0x1425c50ee: sub rcx, rdi
    rcx = t293;

    // 0x1425c50f1: imul rcx, r9
    rcx = v8186;

    // 0x1425c50f5: add rcx, rdi
    rcx = t294;

    // 0x1425c50f8: add r11, rcx
    r11 = v8198;

    // 0x1425c50fb: sub rax, rcx
    rax = t295;

    // 0x1425c50fe: neg rcx
    rcx = t296;

    // 0x1425c5105: add r11, rcx
    r11 = v8206;

    // 0x1425c5108: sub rax, rcx
    rax = v8214;

    // 0x1425c510b: mov r13, r14
    r13 = v7948;

    // 0x1425c5112: add rax, r11
    rax = v8234;

    // 0x1425c5123: mov rax, qword ptr [rbp - 0x28]
    rax = v5378;

    // 0x1425c5131: or r9, rcx
    r9 = v8286;

    // 0x1425c513b: mov r14, qword ptr [rbp - 0x180]
    r14 = v5365;

    // 0x1425c5142: mov rbx, r14
    rbx = v8314;

    // 0x1425c5148: mov rax, qword ptr [rbp - 0x78]
    rax = v6875;

    // 0x1425c514c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6974;

    // 0x1425c5150: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7067;

    // 0x1425c5158: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3766;

    // 0x1425c515f: or rax, qword ptr [rbp - 0x1d0]
    rax = t297;

    // 0x1425c5166: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v4659;

    // 0x1425c5170: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2815;

    // 0x1425c5183: or rax, qword ptr [rbp - 0x1d8]
    rax = t298;

    // 0x1425c518a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7615;

    // 0x1425c5195: mov rax, qword ptr [rbp - 0x68]
    rax = v7836;

    // 0x1425c519e: mov rax, qword ptr [rbp - 0x40]
    rax = v7950;

    // 0x1425c51ac: mov rax, qword ptr [rbp - 0x30]
    rax = v7973;

    // 0x1425c51b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v8017;

    // 0x1425c51dc: mov rax, qword ptr [rbp - 0x18]
    rax = v8113;

    // 0x1425c51e8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5222;

    // 0x1425c51f7: mov rax, qword ptr [rbp - 0x38]
    rax = v8256;

    // 0x1425c5203: setne al
    rax = t299;

    // 0x1425c5206: or al, dil
    rax = t299;

    // 0x1425c5209: and al, cl
    rax = t300;

    // 0x1425c520b: movzx ecx, al
    rcx = t301;

    // 0x1425c520e: or rcx, r10
    rcx = t302;

    // 0x1425c5211: mov rax, rcx
    rax = v8551;

    // 0x1425c5214: mul qword ptr [rbp - 0x28]
    rax = t303;
    rdx = t304;

    // 0x1425c5218: imul rbx, rcx
    rbx = t305;

    // 0x1425c521c: or rdx, rbx
    rdx = t306;

    // 0x1425c521f: add rax, r9
    rax = t307;

    // 0x1425c5222: adc rdx, r14
    rdx = t308;

    // 0x1425c5235: mov rax, qword ptr [rbp - 0xf0]
    rax = v2859;

    // 0x1425c523c: mov ecx, dword ptr [rbp - 0x44]
    rcx = t309;

    // 0x1425c523f: and ecx, eax
    rcx = t310;

    // 0x1425c5244: mov edi, dword ptr [rbp - 0x4c]
    rdi = t311;

    // 0x1425c5247: and edi, dword ptr [rbp - 0x48]
    rdi = t312;

    // 0x1425c524a: and edi, ecx
    rdi = t313;

    // 0x1425c524f: or edi, eax
    rdi = t314;

    // 0x1425c5251: mov eax, dword ptr [rbp - 0xe0]
    rax = t315;

    // 0x1425c525a: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t316;

    // 0x1425c5260: and ebx, dword ptr [rbp - 0xe4]
    rbx = t317;

    // 0x1425c5272: mov r8, qword ptr [rbp - 0x118]
    r8 = v5239;

    // 0x1425c527c: add rax, qword ptr [rbp - 0xb0]
    rax = t318;

    // 0x1425c5297: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7177;

    // 0x1425c529e: imul edx, r10d
    rdx = t319;

    // 0x1425c52a2: add edx, ecx
    rdx = t320;

    // 0x1425c52ab: sub r9d, edx
    r9 = t321;

    // 0x1425c52ae: imul r9d, edi
    r9 = t322;

    // 0x1425c52b2: mov esi, eax
    rsi = t323;

    // 0x1425c52b4: sub esi, edx
    rsi = t324;

    // 0x1425c52b6: add edx, r9d
    rdx = t325;

    // 0x1425c52b9: sub esi, r9d
    rsi = t326;

    // 0x1425c52bf: add esi, edx
    rsi = t325;

    // 0x1425c52d4: imul edx, r10d
    rdx = t327;

    // 0x1425c52d8: mov rsi, r10
    rsi = v8731;

    // 0x1425c52db: add edx, ecx
    rdx = t328;

    // 0x1425c52dd: mov ecx, edx
    rcx = t328;

    // 0x1425c52df: neg ecx
    rcx = t329;

    // 0x1425c52e1: imul ecx, edi
    rcx = t330;

    // 0x1425c52e4: shr rax, 0x20
    rax = t331;

    // 0x1425c52e8: sub eax, edx
    rax = t332;

    // 0x1425c52ea: add edx, ecx
    rdx = t333;

    // 0x1425c52ec: sub eax, ecx
    rax = t334;

    // 0x1425c52f1: add eax, edx
    rax = t333;

    // 0x1425c52fb: imul eax, edi, 0x51900ff5
    rax = t335;

    // 0x1425c5301: add eax, 0xae6ff00b
    rax = t336;

    // 0x1425c530e: imul eax, edi, 0x51261e9e
    rax = t337;

    // 0x1425c5314: add eax, 0xaed9e162
    rax = t338;

    // 0x1425c5321: mov rax, qword ptr [rbp - 0x110]
    rax = v5391;

    // 0x1425c532d: imul eax, edi
    rax = t339;

    // 0x1425c5330: add eax, 0x627b573d
    rax = t340;

    // 0x1425c533d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7049;

    // 0x1425c5344: add rcx, r8
    rcx = t341;

    // 0x1425c5351: sub rax, rcx
    rax = t342;

    // 0x1425c5354: mov rdx, rcx
    rdx = v8989;

    // 0x1425c5361: add rcx, rdx
    rcx = t343;

    // 0x1425c5364: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7697;

    // 0x1425c5368: imul rax, rdi
    rax = t344;

    // 0x1425c536c: add rcx, rax
    rcx = t345;

    // 0x1425c5381: add rax, qword ptr [rbp - 0x98]
    rax = t346;

    // 0x1425c5388: imul rax, qword ptr [rbp - 0xd0]
    rax = t347;

    // 0x1425c5390: mov r10, qword ptr [rbp - 0x58]
    r10 = v5317;

    // 0x1425c53b0: add rcx, rax
    rcx = t348;

    // 0x1425c53c5: imul rax, rsi
    rax = t349;

    // 0x1425c53d3: imul rdx, rsi
    rdx = t350;

    // 0x1425c53e1: add rcx, rdx
    rcx = t351;

    // 0x1425c53e4: imul rcx, rdi
    rcx = t352;

    // 0x1425c53e8: sub rdx, rcx
    rdx = t353;

    // 0x1425c53f5: add rsi, rdx
    rsi = t354;

    // 0x1425c53f8: imul rsi, qword ptr [rbp - 0x100]
    rsi = v9140;

    // 0x1425c5400: sub rdx, rsi
    rdx = t355;

    // 0x1425c540d: add rdi, rdx
    rdi = t356;

    // 0x1425c5418: sub rdx, rdi
    rdx = v9152;

    // 0x1425c5425: add r8, rdx
    r8 = t357;

    // 0x1425c5430: sub rdx, r8
    rdx = v9174;

    // 0x1425c543d: add r9, rdx
    r9 = t358;

    // 0x1425c5448: add rax, r10
    rax = t359;

    // 0x1425c544b: add rax, rcx
    rax = t360;

    // 0x1425c544e: add rax, rsi
    rax = t361;

    // 0x1425c5451: add rax, rdi
    rax = v9234;

    // 0x1425c5454: add rax, r8
    rax = v9242;

    // 0x1425c5457: add rax, r9
    rax = v9250;

    // 0x1425c5464: add rcx, rax
    rcx = t362;

    // 0x1425c5467: add rcx, r13
    rcx = t363;

    // 0x1425c5471: pop rbp
    rbp = v2057;

    // 0x140491f97: mov rsp, r12
    rsp = v7300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8396;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8409;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8101;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8505;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8518;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t364;

    // 0x14038d2f8: pop rax
    rax = v9342;

    // 0x14038d313: pop rax
    rax = v9611;

    // 0x14038d3d5: pop rbx
    rbx = v9360;

    // 0x14038d3d6: pop rax
    rax = v9658;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v9720;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10036;

    // 0x14038efcd: mov rsp, r12
    rsp = v10003;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t365;
    zmm0 = t366;
    zmm0 = t367;
    zmm0 = t368;
    zmm0 = t369;
    zmm0 = t370;
    zmm0 = t371;
    zmm0 = t372;
    zmm0 = t373;
    zmm0 = t374;
    zmm0 = t364;

    // 0x14038f004: mov r12, rsp
    r12 = v10076;

    // 0x141407120: mov rbp, rsp
    rbp = v11070;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v9310;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v9316;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v9322;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v9330;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v9340;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v9733;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v9362;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v9366;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t375;

    // 0x1414071a0: cmove rax, rcx
    rax = t376;

    // 0x1414071b2: sete dl
    rdx = t377;

    // 0x1414071bc: or bl, dl
    rbx = t378;

    // 0x1414071c8: xor r8, r15
    r8 = t379;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t380;

    // 0x1414071df: cmovne rcx, rax
    rcx = t381;

    // 0x1414071f2: cmovne rax, rdx
    rax = t382;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t383;

    // 0x141407201: mov rdi, r10
    rdi = v11105;

    // 0x141407204: cmove r14, r10
    r14 = t384;

    // 0x14140720b: cmove r13, r8
    r13 = t385;

    // 0x141407212: cmovne r10, r11
    r10 = t386;

    // 0x141407220: mov rcx, rax
    rcx = v11307;

    // 0x141407228: cmovne r8, rdi
    r8 = t387;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t388;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t389;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t390;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t391;

    // 0x141407250: cmovne rbx, rdi
    rbx = t392;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v11280;

    // 0x1414072b0: pop rbp
    rbp = v9352;

    // 0x14040cf83: mov rsp, r12
    rsp = v11051;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11355;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11333;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11335;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11337;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11339;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11274;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9344;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9346;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9352;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11305;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11309;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11313;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = t364;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11541;

    // 0x14014ff7b: mov rax, rcx
    rax = v11535;

    // 0x14014ff88: mov r10, rsi
    r10 = v11669;

    // 0x14014ff8b: imul r10, r8
    r10 = t393;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11677;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t394;

    // 0x14014ff96: mov rcx, r10
    rcx = v11677;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t395;

    // 0x14014ff9d: shr rbx, cl
    rbx = t396;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11591;

    // 0x14014ffa3: xor rbx, r10
    rbx = t397;

    // 0x14014ffa6: imul rbx, r8
    rbx = t398;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t399;

    // 0x14014ffad: shl rax, 0x30
    rax = t400;

    // 0x14014ffb1: or rax, r9
    rax = t401;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t402;

    // 0x14014ffc9: neg rcx
    rcx = t403;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t404;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t405;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t406;

    // 0x14014fff8: imul rdx, rbx
    rdx = t407;

    // 0x140150003: sub r9, rdx
    r9 = t408;

    // 0x140150006: mov rdx, rax
    rdx = v11733;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d6e15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142667c46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142667c51: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xd583bc9d5757cbdafc8c93153ff016e0;

    // 0x142667c67: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1425c3f33: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425c3f63: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa38e64dee14f6637;

    // 0x1425c3f76: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa38e64dee14f6638;

    // 0x1425c3f7f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2859;

    // 0x1425c3f90: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x1425c3f9e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v2891;

    // 0x1425c3fbc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t507;
    *(uint8_t*)0x7fff001fee1e = t508;
    *(uint8_t*)0x7fff001fee1d = t509;
    *(uint8_t*)0x7fff001fee1c = t510;
    *(uint8_t*)0x7fff001fee1b = t511;
    *(uint8_t*)0x7fff001fee1a = t512;
    *(uint8_t*)0x7fff001fee19 = t513;
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x1425c3fcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1e7af8456598f6ec;

    // 0x1425c3fd2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2976;

    // 0x1425c3fec: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe250e89ad0c62218;

    // 0x1425c3ff2: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3010;

    // 0x1425c4025: mov ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1425c404d: mov ecx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1425c4072: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t516;
    *(uint8_t*)0x7fff001fed9e = t517;
    *(uint8_t*)0x7fff001fed9d = t518;
    *(uint8_t*)0x7fff001fed9c = t519;
    *(uint8_t*)0x7fff001fed9b = t520;
    *(uint8_t*)0x7fff001fed9a = t521;
    *(uint8_t*)0x7fff001fed99 = t522;
    *(uint64_t*)0x7fff001fed98 = v3170;

    // 0x1425c407c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x1425c408a: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t523;
    *(uint8_t*)0x7fff001fedf6 = t524;
    *(uint8_t*)0x7fff001fedf5 = t525;
    *(uint8_t*)0x7fff001fedf4 = t526;
    *(uint8_t*)0x7fff001fedf3 = t527;
    *(uint8_t*)0x7fff001fedf2 = t528;
    *(uint8_t*)0x7fff001fedf1 = t529;
    *(uint64_t*)0x7fff001fedf0 = v3027;

    // 0x1425c40ad: mov ecx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x1425c40bc: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x1425c40cf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t538;
    *(uint8_t*)0x7fff001feda6 = t539;
    *(uint8_t*)0x7fff001feda5 = t540;
    *(uint8_t*)0x7fff001feda4 = t541;
    *(uint8_t*)0x7fff001feda3 = t542;
    *(uint8_t*)0x7fff001feda2 = t543;
    *(uint8_t*)0x7fff001feda1 = t544;
    *(uint64_t*)0x7fff001feda0 = v3299;

    // 0x1425c40d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3317;

    // 0x1425c4100: mov ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1425c413f: mov ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x1425c416a: mov ecx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x1425c418f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t548;
    *(uint8_t*)0x7fff001fec5e = t549;
    *(uint8_t*)0x7fff001fec5d = t550;
    *(uint8_t*)0x7fff001fec5c = t551;
    *(uint8_t*)0x7fff001fec5b = t552;
    *(uint8_t*)0x7fff001fec5a = t553;
    *(uint8_t*)0x7fff001fec59 = t554;
    *(uint64_t*)0x7fff001fec58 = v3542;

    // 0x1425c4199: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede4 = t555;
    *(uint32_t*)0x7fff001fede4 = t556;

    // 0x1425c41a6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t557;
    *(uint8_t*)0x7fff001fedce = t558;
    *(uint8_t*)0x7fff001fedcd = t559;
    *(uint8_t*)0x7fff001fedcc = t560;
    *(uint8_t*)0x7fff001fedcb = t561;
    *(uint8_t*)0x7fff001fedca = t562;
    *(uint8_t*)0x7fff001fedc9 = t563;
    *(uint64_t*)0x7fff001fedc8 = v3392;

    // 0x1425c41c6: mov ecx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1425c41d5: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t565;
    *(uint8_t*)0x7fff001feca6 = t566;
    *(uint8_t*)0x7fff001feca5 = t567;
    *(uint8_t*)0x7fff001feca4 = t568;
    *(uint8_t*)0x7fff001feca3 = t569;
    *(uint8_t*)0x7fff001feca2 = t570;
    *(uint8_t*)0x7fff001feca1 = t571;
    *(uint64_t*)0x7fff001feca0 = v3515;

    // 0x1425c41eb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t572;
    *(uint8_t*)0x7fff001fec66 = t573;
    *(uint8_t*)0x7fff001fec65 = t574;
    *(uint8_t*)0x7fff001fec64 = t575;
    *(uint8_t*)0x7fff001fec63 = t576;
    *(uint8_t*)0x7fff001fec62 = t577;
    *(uint8_t*)0x7fff001fec61 = t578;
    *(uint64_t*)0x7fff001fec60 = v3667;

    // 0x1425c41f5: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fede8 = t579;
    *(uint32_t*)0x7fff001fede8 = t580;

    // 0x1425c421b: mov ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1425c4239: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t582;
    *(uint8_t*)0x7fff001fec6e = t583;
    *(uint8_t*)0x7fff001fec6d = t584;
    *(uint8_t*)0x7fff001fec6c = t585;
    *(uint8_t*)0x7fff001fec6b = t586;
    *(uint8_t*)0x7fff001fec6a = t587;
    *(uint8_t*)0x7fff001fec69 = t588;
    *(uint64_t*)0x7fff001fec68 = v3766;

    // 0x1425c4243: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedec = t589;
    *(uint32_t*)0x7fff001fedec = t590;

    // 0x1425c4249: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2991;

    // 0x1425c42d7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc3c91b8d2d027321;

    // 0x1425c42dd: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1425c42ed: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3812;

    // 0x1425c4324: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3944;

    // 0x1425c433b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6991373ac4439adf;

    // 0x1425c4381: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4cdc9dd048859f9a;

    // 0x1425c4387: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1425c43b2: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xcc;
    *(uint8_t*)0x7fff001fed7e = 0x31;
    *(uint8_t*)0x7fff001fed7d = 0xdd;
    *(uint8_t*)0x7fff001fed7c = 0x3b;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0x19;
    *(uint64_t*)0x7fff001fed78 = v2815;

    // 0x1425c43c7: mov ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x1425c43ef: mov ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1425c4414: cmp r11, rax
    *(bytes<0>*)<sym> = t593;

    // 0x1425c441a: mov esi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1425c441c: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t595;
    *(uint32_t*)0x7fff001fed48 = t594;

    // 0x1425c442c: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t596;
    *(uint8_t*)0x7fff001fec7e = t597;
    *(uint8_t*)0x7fff001fec7d = t598;
    *(uint8_t*)0x7fff001fec7c = t599;
    *(uint8_t*)0x7fff001fec7b = t600;
    *(uint8_t*)0x7fff001fec7a = t601;
    *(uint8_t*)0x7fff001fec79 = t602;
    *(uint64_t*)0x7fff001fec78 = v4177;

    // 0x1425c444f: mov ecx, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1425c446a: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t604;
    *(uint8_t*)0x7fff001fec8e = t605;
    *(uint8_t*)0x7fff001fec8d = t606;
    *(uint8_t*)0x7fff001fec8c = t607;
    *(uint8_t*)0x7fff001fec8b = t608;
    *(uint8_t*)0x7fff001fec8a = t609;
    *(uint8_t*)0x7fff001fec89 = t610;
    *(uint64_t*)0x7fff001fec88 = v4322;

    // 0x1425c447d: cmp r11, rax
    *(bytes<0>*)<sym> = t611;

    // 0x1425c4483: mov esi, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1425c4485: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t613;
    *(uint32_t*)0x7fff001fed50 = t612;

    // 0x1425c44ae: mov ecx, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1425c44c7: cmp r14, rax
    *(bytes<0>*)<sym> = t615;

    // 0x1425c44d2: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t616;
    *(uint32_t*)0x7fff001fed4c = t617;

    // 0x1425c44da: and eax, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1425c44e1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4578;

    // 0x1425c4511: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4659;

    // 0x1425c4518: mov r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t580;

    // 0x1425c4525: mov edi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t556;

    // 0x1425c452b: movzx r9d, al
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1425c452f: mov ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t590;

    // 0x1425c4532: and r9d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x1425c453a: or r9d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1425c45bc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t623;
    *(uint8_t*)0x7fff001fecf6 = t624;
    *(uint8_t*)0x7fff001fecf5 = t625;
    *(uint8_t*)0x7fff001fecf4 = t626;
    *(uint8_t*)0x7fff001fecf3 = t627;
    *(uint8_t*)0x7fff001fecf2 = t628;
    *(uint8_t*)0x7fff001fecf1 = t629;
    *(uint64_t*)0x7fff001fecf0 = v4817;

    // 0x1425c45d0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t630;
    *(uint8_t*)0x7fff001fec86 = t631;
    *(uint8_t*)0x7fff001fec85 = t632;
    *(uint8_t*)0x7fff001fec84 = t633;
    *(uint8_t*)0x7fff001fec83 = t634;
    *(uint8_t*)0x7fff001fec82 = t635;
    *(uint8_t*)0x7fff001fec81 = t636;
    *(uint64_t*)0x7fff001fec80 = v4840;

    // 0x1425c45e7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t637;
    *(uint8_t*)0x7fff001fed06 = t638;
    *(uint8_t*)0x7fff001fed05 = t639;
    *(uint8_t*)0x7fff001fed04 = t640;
    *(uint8_t*)0x7fff001fed03 = t641;
    *(uint8_t*)0x7fff001fed02 = t642;
    *(uint8_t*)0x7fff001fed01 = t643;
    *(uint64_t*)0x7fff001fed00 = v4861;

    // 0x1425c45fb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t644;
    *(uint8_t*)0x7fff001fec9e = t645;
    *(uint8_t*)0x7fff001fec9d = t646;
    *(uint8_t*)0x7fff001fec9c = t647;
    *(uint8_t*)0x7fff001fec9b = t648;
    *(uint8_t*)0x7fff001fec9a = t649;
    *(uint8_t*)0x7fff001fec99 = t650;
    *(uint64_t*)0x7fff001fec98 = v4884;

    // 0x1425c4612: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t651;
    *(uint8_t*)0x7fff001fed16 = t652;
    *(uint8_t*)0x7fff001fed15 = t653;
    *(uint8_t*)0x7fff001fed14 = t654;
    *(uint8_t*)0x7fff001fed13 = t655;
    *(uint8_t*)0x7fff001fed12 = t656;
    *(uint8_t*)0x7fff001fed11 = t657;
    *(uint64_t*)0x7fff001fed10 = v4905;

    // 0x1425c4626: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t658;
    *(uint8_t*)0x7fff001fecae = t659;
    *(uint8_t*)0x7fff001fecad = t660;
    *(uint8_t*)0x7fff001fecac = t661;
    *(uint8_t*)0x7fff001fecab = t662;
    *(uint8_t*)0x7fff001fecaa = t663;
    *(uint8_t*)0x7fff001feca9 = t664;
    *(uint64_t*)0x7fff001feca8 = v4928;

    // 0x1425c463b: cmp r13, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x1425c4641: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4971;

    // 0x1425c464e: and edi, r14d
    *(bytes<0>*)<sym> = t666;

    // 0x1425c4654: and edx, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x1425c4656: and edx, edi
    *(bytes<0>*)<sym> = t668;

    // 0x1425c4658: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t669;
    *(uint8_t*)0x7fff001fed66 = t670;
    *(uint8_t*)0x7fff001fed65 = t671;
    *(uint8_t*)0x7fff001fed64 = t672;
    *(uint8_t*)0x7fff001fed63 = t673;
    *(uint8_t*)0x7fff001fed62 = t674;
    *(uint8_t*)0x7fff001fed61 = t675;
    *(uint64_t*)0x7fff001fed60 = v5007;

    // 0x1425c4674: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5043;

    // 0x1425c4693: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5083;

    // 0x1425c46a7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5119;

    // 0x1425c46b7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5141;

    // 0x1425c46c8: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5161;

    // 0x1425c4709: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t676;
    *(uint8_t*)0x7fff001fec96 = t677;
    *(uint8_t*)0x7fff001fec95 = t678;
    *(uint8_t*)0x7fff001fec94 = t679;
    *(uint8_t*)0x7fff001fec93 = t680;
    *(uint8_t*)0x7fff001fec92 = t681;
    *(uint8_t*)0x7fff001fec91 = t682;
    *(uint64_t*)0x7fff001fec90 = v5222;

    // 0x1425c471d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x25;
    *(uint8_t*)0x7fff001fed1e = 0xca;
    *(uint8_t*)0x7fff001fed1d = 0x7;
    *(uint8_t*)0x7fff001fed1c = 0xac;
    *(uint8_t*)0x7fff001fed1b = 0x76;
    *(uint8_t*)0x7fff001fed1a = 0xc6;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v5239;

    // 0x1425c4729: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t683;
    *(uint8_t*)0x7fff001fece6 = t684;
    *(uint8_t*)0x7fff001fece5 = t685;
    *(uint8_t*)0x7fff001fece4 = t686;
    *(uint8_t*)0x7fff001fece3 = t687;
    *(uint8_t*)0x7fff001fece2 = t688;
    *(uint8_t*)0x7fff001fece1 = t689;
    *(uint64_t*)0x7fff001fece0 = v5252;

    // 0x1425c4735: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v5265;

    // 0x1425c4741: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5278;

    // 0x1425c4750: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5291;

    // 0x1425c475c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5304;

    // 0x1425c476b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5317;

    // 0x1425c4777: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5330;

    // 0x1425c4786: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1425c4794: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t690;
    *(uint8_t*)0x7fff001fedfe = t691;
    *(uint8_t*)0x7fff001fedfd = t692;
    *(uint8_t*)0x7fff001fedfc = t693;
    *(uint8_t*)0x7fff001fedfb = t694;
    *(uint8_t*)0x7fff001fedfa = t695;
    *(uint8_t*)0x7fff001fedf9 = t696;
    *(uint64_t*)0x7fff001fedf8 = v5352;

    // 0x1425c47a0: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5365;

    // 0x1425c47af: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5378;

    // 0x1425c47bb: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xfc;
    *(uint8_t*)0x7fff001fed26 = 0x8c;
    *(uint8_t*)0x7fff001fed25 = 0x93;
    *(uint8_t*)0x7fff001fed24 = 0x15;
    *(uint8_t*)0x7fff001fed23 = 0x3f;
    *(uint8_t*)0x7fff001fed22 = 0xf0;
    *(uint8_t*)0x7fff001fed21 = 0x16;
    *(uint64_t*)0x7fff001fed20 = v5391;

    // 0x1425c497e: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x1425c4986: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5933;

    // 0x1425c4991: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5948;

    // 0x1425c499c: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5963;

    // 0x1425c49d1: cmp r8d, 0x1a
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c4a06: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x5262ae;

    // 0x1425c4a16: cmp r9d, 0xeff0c4
    *(bytes<0>*)<sym> = 0xffad9d52;

    // 0x1425c4a94: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1425c4a9a: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c4ace: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6341;

    // 0x1425c4ada: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1425c4af2: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c4b52: test dl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c4b5c: cmp dl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c4c61: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v6875;

    // 0x1425c4cbd: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6974;

    // 0x1425c4ce8: mov ecx, edx
    *(bytes<0>*)<sym> = t697;

    // 0x1425c4cf8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t698;
    *(uint8_t*)0x7fff001fedae = t699;
    *(uint8_t*)0x7fff001fedad = t700;
    *(uint8_t*)0x7fff001fedac = t701;
    *(uint8_t*)0x7fff001fedab = t702;
    *(uint8_t*)0x7fff001fedaa = t703;
    *(uint8_t*)0x7fff001feda9 = t704;
    *(uint64_t*)0x7fff001feda8 = v7049;

    // 0x1425c4d03: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v7067;

    // 0x1425c4d41: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7114;

    // 0x1425c4d6e: mov ecx, eax
    *(bytes<0>*)<sym> = t705;

    // 0x1425c4d7a: and r15d, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x1425c4d8e: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t707;
    *(uint8_t*)0x7fff001fed9e = t708;
    *(uint8_t*)0x7fff001fed9d = t709;
    *(uint8_t*)0x7fff001fed9c = t710;
    *(uint8_t*)0x7fff001fed9b = t711;
    *(uint8_t*)0x7fff001fed9a = t712;
    *(uint8_t*)0x7fff001fed99 = t713;
    *(uint64_t*)0x7fff001fed98 = v7195;

    // 0x1425c4ddb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7282;

    // 0x1425c4dfe: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7310;

    // 0x1425c4e92: mov ecx, edx
    *(bytes<0>*)<sym> = t714;

    // 0x1425c4ea5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t715;
    *(uint8_t*)0x7fff001fed86 = t716;
    *(uint8_t*)0x7fff001fed85 = t717;
    *(uint8_t*)0x7fff001fed84 = t718;
    *(uint8_t*)0x7fff001fed83 = t719;
    *(uint8_t*)0x7fff001fed82 = t720;
    *(uint8_t*)0x7fff001fed81 = t721;
    *(uint64_t*)0x7fff001fed80 = v7489;

    // 0x1425c4f17: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t722;
    *(uint8_t*)0x7fff001fed8e = t723;
    *(uint8_t*)0x7fff001fed8d = t724;
    *(uint8_t*)0x7fff001fed8c = t725;
    *(uint8_t*)0x7fff001fed8b = t726;
    *(uint8_t*)0x7fff001fed8a = t727;
    *(uint8_t*)0x7fff001fed89 = t728;
    *(uint64_t*)0x7fff001fed88 = v7615;

    // 0x1425c4f69: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t729;
    *(uint8_t*)0x7fff001fee26 = t730;
    *(uint8_t*)0x7fff001fee25 = t731;
    *(uint8_t*)0x7fff001fee24 = t732;
    *(uint8_t*)0x7fff001fee23 = t733;
    *(uint8_t*)0x7fff001fee22 = t734;
    *(uint8_t*)0x7fff001fee21 = t735;
    *(uint64_t*)0x7fff001fee20 = v7697;

    // 0x1425c4fbb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t736;
    *(uint8_t*)0x7fff001fedce = t737;
    *(uint8_t*)0x7fff001fedcd = t738;
    *(uint8_t*)0x7fff001fedcc = t739;
    *(uint8_t*)0x7fff001fedcb = t740;
    *(uint8_t*)0x7fff001fedca = t741;
    *(uint8_t*)0x7fff001fedc9 = t742;
    *(uint64_t*)0x7fff001fedc8 = v7836;

    // 0x1425c500e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t743;
    *(uint8_t*)0x7fff001fedf6 = t744;
    *(uint8_t*)0x7fff001fedf5 = t745;
    *(uint8_t*)0x7fff001fedf4 = t746;
    *(uint8_t*)0x7fff001fedf3 = t747;
    *(uint8_t*)0x7fff001fedf2 = t748;
    *(uint8_t*)0x7fff001fedf1 = t749;
    *(uint64_t*)0x7fff001fedf0 = v7950;

    // 0x1425c5023: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7973;

    // 0x1425c5050: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8017;

    // 0x1425c5081: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t750;
    *(uint8_t*)0x7fff001fed76 = t751;
    *(uint8_t*)0x7fff001fed75 = t752;
    *(uint8_t*)0x7fff001fed74 = t753;
    *(uint8_t*)0x7fff001fed73 = t754;
    *(uint8_t*)0x7fff001fed72 = t755;
    *(uint8_t*)0x7fff001fed71 = t756;
    *(uint64_t*)0x7fff001fed70 = v7177;

    // 0x1425c50b5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8113;

    // 0x1425c5115: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t757;
    *(uint8_t*)0x7fff001fedfe = t758;
    *(uint8_t*)0x7fff001fedfd = t759;
    *(uint8_t*)0x7fff001fedfc = t760;
    *(uint8_t*)0x7fff001fedfb = t761;
    *(uint8_t*)0x7fff001fedfa = t762;
    *(uint8_t*)0x7fff001fedf9 = t763;
    *(uint64_t*)0x7fff001fedf8 = v8256;

    // 0x1425c5137: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8295;

    // 0x1425c5154: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v8328;

    // 0x1425c5191: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t764;
    *(uint8_t*)0x7fff001fee46 = t765;
    *(uint8_t*)0x7fff001fee45 = t766;
    *(uint8_t*)0x7fff001fee44 = t767;
    *(uint8_t*)0x7fff001fee43 = t768;
    *(uint8_t*)0x7fff001fee42 = t769;
    *(uint8_t*)0x7fff001fee41 = t770;
    *(uint64_t*)0x7fff001fee40 = v8383;

    // 0x1425c5199: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t771;
    *(uint8_t*)0x7fff001fee4e = t772;
    *(uint8_t*)0x7fff001fee4d = t773;
    *(uint8_t*)0x7fff001fee4c = t774;
    *(uint8_t*)0x7fff001fee4b = t775;
    *(uint8_t*)0x7fff001fee4a = t776;
    *(uint8_t*)0x7fff001fee49 = t777;
    *(uint64_t*)0x7fff001fee48 = v8396;

    // 0x1425c51a2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t778;
    *(uint8_t*)0x7fff001fee76 = t779;
    *(uint8_t*)0x7fff001fee75 = t780;
    *(uint8_t*)0x7fff001fee74 = t781;
    *(uint8_t*)0x7fff001fee73 = t782;
    *(uint8_t*)0x7fff001fee72 = t783;
    *(uint8_t*)0x7fff001fee71 = t784;
    *(uint64_t*)0x7fff001fee70 = v8409;

    // 0x1425c51a7: mov qword ptr [r12 + 0x70], rsi
    *(uint64_t*)0x7fff001feeb0 = v8005;

    // 0x1425c51b0: mov qword ptr [r12 + 0x68], rax
    *(uint64_t*)0x7fff001feea8 = v8433;

    // 0x1425c51bc: mov qword ptr [r12 + 0xb0], rax
    *(uint64_t*)0x7fff001feef0 = v8446;

    // 0x1425c51c4: mov qword ptr [r12 + 0xb8], r8
    *(uint64_t*)0x7fff001feef8 = v8049;

    // 0x1425c51cc: mov qword ptr [r12 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v8101;

    // 0x1425c51d4: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fef58 = v8143;

    // 0x1425c51e0: mov qword ptr [r12 + 0x110], rax
    *(uint64_t*)0x7fff001fef50 = v8492;

    // 0x1425c51ef: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t785;
    *(uint8_t*)0x7fff001fef9e = t786;
    *(uint8_t*)0x7fff001fef9d = t787;
    *(uint8_t*)0x7fff001fef9c = t788;
    *(uint8_t*)0x7fff001fef9b = t789;
    *(uint8_t*)0x7fff001fef9a = t790;
    *(uint8_t*)0x7fff001fef99 = t791;
    *(uint64_t*)0x7fff001fef98 = v8505;

    // 0x1425c51fb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t792;
    *(uint8_t*)0x7fff001fefb6 = t793;
    *(uint8_t*)0x7fff001fefb5 = t794;
    *(uint8_t*)0x7fff001fefb4 = t795;
    *(uint8_t*)0x7fff001fefb3 = t796;
    *(uint8_t*)0x7fff001fefb2 = t797;
    *(uint8_t*)0x7fff001fefb1 = t798;
    *(uint64_t*)0x7fff001fefb0 = v8518;

    // 0x1425c520b: movzx ecx, al
    *(bytes<0>*)<sym> = t799;
    *(bytes<0>*)<sym> = t800;

    // 0x1425c5225: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t801;
    *(uint8_t*)0x7fff001fefc6 = t802;
    *(uint8_t*)0x7fff001fefc5 = t803;
    *(uint8_t*)0x7fff001fefc4 = t804;
    *(uint8_t*)0x7fff001fefc3 = t805;
    *(uint8_t*)0x7fff001fefc2 = t806;
    *(uint8_t*)0x7fff001fefc1 = t807;
    *(uint64_t*)0x7fff001fefc0 = v8584;

    // 0x1425c522d: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t808;
    *(uint8_t*)0x7fff001fefbe = t809;
    *(uint8_t*)0x7fff001fefbd = t810;
    *(uint8_t*)0x7fff001fefbc = t811;
    *(uint8_t*)0x7fff001fefbb = t812;
    *(uint8_t*)0x7fff001fefba = t813;
    *(uint8_t*)0x7fff001fefb9 = t814;
    *(uint64_t*)0x7fff001fefb8 = v8576;

    // 0x1425c523c: mov ecx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t590;

    // 0x1425c523f: and ecx, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1425c5244: mov edi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t556;

    // 0x1425c5247: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t816;

    // 0x1425c524a: and edi, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x1425c524f: or edi, eax
    *(bytes<0>*)<sym> = t818;

    // 0x1425c5251: mov eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t612;

    // 0x1425c525a: mov ebx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t594;

    // 0x1425c5260: and ebx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t819;

    // 0x1425c529e: imul edx, r10d
    *(bytes<0>*)<sym> = t820;

    // 0x1425c52a2: add edx, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x1425c52ab: sub r9d, edx
    *(bytes<0>*)<sym> = t822;

    // 0x1425c52ae: imul r9d, edi
    *(bytes<0>*)<sym> = t823;

    // 0x1425c52b2: mov esi, eax
    *(bytes<0>*)<sym> = t824;

    // 0x1425c52b4: sub esi, edx
    *(bytes<0>*)<sym> = t825;

    // 0x1425c52b6: add edx, r9d
    *(bytes<0>*)<sym> = t826;

    // 0x1425c52b9: sub esi, r9d
    *(bytes<0>*)<sym> = t827;

    // 0x1425c52c1: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t828;
    *(uint8_t*)0x7fff001fefda = t829;
    *(uint8_t*)0x7fff001fefd9 = t830;
    *(uint32_t*)0x7fff001fefd8 = v8775;

    // 0x1425c52d4: imul edx, r10d
    *(bytes<0>*)<sym> = t831;

    // 0x1425c52db: add edx, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x1425c52df: neg ecx
    *(bytes<0>*)<sym> = t833;

    // 0x1425c52e1: imul ecx, edi
    *(bytes<0>*)<sym> = t834;

    // 0x1425c52e8: sub eax, edx
    *(bytes<0>*)<sym> = t835;

    // 0x1425c52ea: add edx, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x1425c52ec: sub eax, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x1425c52f3: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t838;
    *(uint8_t*)0x7fff001fefde = t839;
    *(uint8_t*)0x7fff001fefdd = t840;
    *(uint8_t*)0x7fff001fefdc = t841;
    *(uint32_t*)0x7fff001fefdc = v8877;

    // 0x1425c52fb: imul eax, edi, 0x51900ff5
    *(bytes<0>*)<sym> = t842;

    // 0x1425c5301: add eax, 0xae6ff00b
    *(bytes<0>*)<sym> = t843;

    // 0x1425c5306: mov dword ptr [r12 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t844;
    *(uint8_t*)0x7fff001fefe2 = t845;
    *(uint8_t*)0x7fff001fefe1 = t846;
    *(uint32_t*)0x7fff001fefe0 = v8919;

    // 0x1425c530e: imul eax, edi, 0x51261e9e
    *(bytes<0>*)<sym> = t847;

    // 0x1425c5314: add eax, 0xaed9e162
    *(bytes<0>*)<sym> = t848;

    // 0x1425c5319: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t849;
    *(uint8_t*)0x7fff001fefe6 = t850;
    *(uint8_t*)0x7fff001fefe5 = t851;
    *(uint8_t*)0x7fff001fefe4 = t852;
    *(uint32_t*)0x7fff001fefe4 = v8940;

    // 0x1425c532d: imul eax, edi
    *(bytes<0>*)<sym> = t853;

    // 0x1425c5330: add eax, 0x627b573d
    *(bytes<0>*)<sym> = t854;

    // 0x1425c5335: mov dword ptr [r12 + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = t855;
    *(uint8_t*)0x7fff001fefea = t856;
    *(uint8_t*)0x7fff001fefe9 = t857;
    *(uint32_t*)0x7fff001fefe8 = v8971;

    // 0x1425c536f: mov qword ptr [r12 + 0x1ac], rcx
    *(uint8_t*)0x7fff001feff3 = t858;
    *(uint8_t*)0x7fff001feff2 = t859;
    *(uint8_t*)0x7fff001feff1 = t860;
    *(uint8_t*)0x7fff001fefef = t861;
    *(uint8_t*)0x7fff001fefee = t862;
    *(uint8_t*)0x7fff001fefed = t863;
    *(uint64_t*)0x7fff001fefec = v9025;

    // 0x1425c53a4: mov dword ptr [r12 + 0x1b4], 0
    *(uint32_t*)0x7fff001feff4 = 0x0;

    // 0x1425c53b3: mov qword ptr [r12 + 0x1b8], rcx
    *(uint8_t*)0x7fff001fefff = t864;
    *(uint8_t*)0x7fff001feffe = t865;
    *(uint8_t*)0x7fff001feffd = t866;
    *(uint8_t*)0x7fff001feffc = t867;
    *(uint8_t*)0x7fff001feffb = t868;
    *(uint8_t*)0x7fff001feffa = t869;
    *(uint8_t*)0x7fff001feff9 = t870;
    *(uint64_t*)0x7fff001feff8 = v9085;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t871;

    // 0x140491fa7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x140491fab;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t872;
    *(uint8_t*)0x7fff001fee3e = t873;
    *(uint8_t*)0x7fff001fee3d = t874;
    *(uint8_t*)0x7fff001fee3c = t875;
    *(uint8_t*)0x7fff001fee3b = t876;
    *(uint8_t*)0x7fff001fee3a = t877;
    *(uint8_t*)0x7fff001fee39 = t878;
    *(uint64_t*)0x7fff001fee38 = v9310;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t879;
    *(uint8_t*)0x7fff001fee66 = t880;
    *(uint8_t*)0x7fff001fee65 = t881;
    *(uint8_t*)0x7fff001fee64 = t882;
    *(uint8_t*)0x7fff001fee63 = t883;
    *(uint8_t*)0x7fff001fee62 = t884;
    *(uint8_t*)0x7fff001fee61 = t885;
    *(uint64_t*)0x7fff001fee60 = v9316;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9320;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t886;
    *(uint8_t*)0x7fff001fee86 = t887;
    *(uint8_t*)0x7fff001fee85 = t888;
    *(uint8_t*)0x7fff001fee84 = t889;
    *(uint8_t*)0x7fff001fee83 = t890;
    *(uint8_t*)0x7fff001fee82 = t891;
    *(uint8_t*)0x7fff001fee81 = t892;
    *(uint64_t*)0x7fff001fee80 = v9322;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t893;
    *(uint8_t*)0x7fff001feebe = t894;
    *(uint8_t*)0x7fff001feebd = t895;
    *(uint8_t*)0x7fff001feebc = t896;
    *(uint8_t*)0x7fff001feebb = t897;
    *(uint8_t*)0x7fff001feeba = t898;
    *(uint8_t*)0x7fff001feeb9 = t899;
    *(uint64_t*)0x7fff001feeb8 = v9330;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9342;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9597;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9611;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9645;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9658;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t900;
    *(uint8_t*)0x7fff001fee1e = t901;
    *(uint8_t*)0x7fff001fee1d = t902;
    *(uint8_t*)0x7fff001fee1c = t903;
    *(uint8_t*)0x7fff001fee1b = t904;
    *(uint8_t*)0x7fff001fee1a = t905;
    *(uint8_t*)0x7fff001fee19 = t906;
    *(uint64_t*)0x7fff001fee18 = v9360;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9720;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t907;
    *(uint8_t*)0x7fff001fef1e = t908;
    *(uint8_t*)0x7fff001fef1d = t909;
    *(uint8_t*)0x7fff001fef1c = t910;
    *(uint8_t*)0x7fff001fef1b = t911;
    *(uint8_t*)0x7fff001fef1a = t912;
    *(uint8_t*)0x7fff001fef19 = t913;
    *(uint64_t*)0x7fff001fef18 = v9340;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9736;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t914;
    *(uint8_t*)0x7fff001fef2e = t915;
    *(uint8_t*)0x7fff001fef2d = t916;
    *(uint8_t*)0x7fff001fef2c = t917;
    *(uint8_t*)0x7fff001fef2b = t918;
    *(uint8_t*)0x7fff001fef2a = t919;
    *(uint8_t*)0x7fff001fef29 = t920;
    *(uint64_t*)0x7fff001fef28 = v9344;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t921;
    *(uint8_t*)0x7fff001fef36 = t922;
    *(uint8_t*)0x7fff001fef35 = t923;
    *(uint8_t*)0x7fff001fef34 = t924;
    *(uint8_t*)0x7fff001fef33 = t925;
    *(uint8_t*)0x7fff001fef32 = t926;
    *(uint8_t*)0x7fff001fef31 = t927;
    *(uint64_t*)0x7fff001fef30 = v9346;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9348;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t928;
    *(uint8_t*)0x7fff001fef56 = t929;
    *(uint8_t*)0x7fff001fef55 = t930;
    *(uint8_t*)0x7fff001fef54 = t931;
    *(uint8_t*)0x7fff001fef53 = t932;
    *(uint8_t*)0x7fff001fef52 = t933;
    *(uint8_t*)0x7fff001fef51 = t934;
    *(uint64_t*)0x7fff001fef50 = v9352;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9354;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t935;
    *(uint8_t*)0x7fff001fef86 = t936;
    *(uint8_t*)0x7fff001fef85 = t937;
    *(uint8_t*)0x7fff001fef84 = t938;
    *(uint8_t*)0x7fff001fef83 = t939;
    *(uint8_t*)0x7fff001fef82 = t940;
    *(uint8_t*)0x7fff001fef81 = t941;
    *(uint64_t*)0x7fff001fef80 = v9733;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t942;
    *(uint8_t*)0x7fff001fef8e = t943;
    *(uint8_t*)0x7fff001fef8d = t944;
    *(uint8_t*)0x7fff001fef8c = t945;
    *(uint8_t*)0x7fff001fef8b = t946;
    *(uint8_t*)0x7fff001fef8a = t947;
    *(uint8_t*)0x7fff001fef89 = t948;
    *(uint64_t*)0x7fff001fef88 = v9362;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t949;
    *(uint8_t*)0x7fff001fefa6 = t950;
    *(uint8_t*)0x7fff001fefa5 = t951;
    *(uint8_t*)0x7fff001fefa4 = t952;
    *(uint8_t*)0x7fff001fefa3 = t953;
    *(uint8_t*)0x7fff001fefa2 = t954;
    *(uint8_t*)0x7fff001fefa1 = t955;
    *(uint64_t*)0x7fff001fefa0 = v9366;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = v8593;
    *(uint8_t*)0x7fff001fefb6 = v8594;
    *(uint8_t*)0x7fff001fefb5 = v8595;
    *(uint8_t*)0x7fff001fefb4 = v8596;
    *(uint8_t*)0x7fff001fefb3 = v8597;
    *(uint8_t*)0x7fff001fefb2 = v8598;
    *(uint8_t*)0x7fff001fefb1 = v8599;
    *(uint8_t*)0x7fff001fefaf = v8604;
    *(uint8_t*)0x7fff001fefae = v8605;
    *(uint8_t*)0x7fff001fefad = v8606;
    *(uint8_t*)0x7fff001fefac = v8607;
    *(uint8_t*)0x7fff001fefab = v8608;
    *(uint8_t*)0x7fff001fefaa = v8609;
    *(uint8_t*)0x7fff001fefa9 = v8610;
    *(uint128_t*)0x7fff001fefa8 = v9368;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10036;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10058;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t956;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9424;
    *(uint8_t*)0x7fff001fedde = v9425;
    *(uint8_t*)0x7fff001feddd = v9426;
    *(uint8_t*)0x7fff001feddc = v9427;
    *(uint8_t*)0x7fff001feddb = v9428;
    *(uint8_t*)0x7fff001fedda = v9429;
    *(uint8_t*)0x7fff001fedd9 = v9430;
    *(uint8_t*)0x7fff001fedd7 = v9405;
    *(uint8_t*)0x7fff001fedd6 = v9406;
    *(uint8_t*)0x7fff001fedd5 = v9407;
    *(uint8_t*)0x7fff001fedd4 = v9408;
    *(uint8_t*)0x7fff001fedd3 = v9409;
    *(uint8_t*)0x7fff001fedd2 = v9410;
    *(uint8_t*)0x7fff001fedd1 = v9411;
    *(uint128_t*)0x7fff001fedd0 = v10091;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t957;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9454;
    *(uint8_t*)0x7fff001fedfe = v9455;
    *(uint8_t*)0x7fff001fedfd = v9456;
    *(uint8_t*)0x7fff001fedfc = v9457;
    *(uint8_t*)0x7fff001fedfb = v9458;
    *(uint8_t*)0x7fff001fedfa = v9459;
    *(uint8_t*)0x7fff001fedf9 = v9460;
    *(uint8_t*)0x7fff001fedf7 = v9435;
    *(uint8_t*)0x7fff001fedf6 = v9436;
    *(uint8_t*)0x7fff001fedf5 = v9437;
    *(uint8_t*)0x7fff001fedf4 = v9438;
    *(uint8_t*)0x7fff001fedf3 = v9439;
    *(uint8_t*)0x7fff001fedf2 = v9440;
    *(uint8_t*)0x7fff001fedf1 = v9441;
    *(uint128_t*)0x7fff001fedf0 = v10168;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t958;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9495;
    *(uint8_t*)0x7fff001fee1e = v9496;
    *(uint8_t*)0x7fff001fee1d = v9497;
    *(uint8_t*)0x7fff001fee1c = v9498;
    *(uint8_t*)0x7fff001fee1b = v9499;
    *(uint8_t*)0x7fff001fee1a = v9500;
    *(uint8_t*)0x7fff001fee19 = v9501;
    *(uint8_t*)0x7fff001fee17 = v9484;
    *(uint8_t*)0x7fff001fee16 = v9485;
    *(uint8_t*)0x7fff001fee15 = v9486;
    *(uint8_t*)0x7fff001fee14 = v9487;
    *(uint8_t*)0x7fff001fee13 = v9488;
    *(uint8_t*)0x7fff001fee12 = v9489;
    *(uint8_t*)0x7fff001fee11 = v9490;
    *(uint128_t*)0x7fff001fee10 = v10245;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t959;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9601;
    *(uint8_t*)0x7fff001fee5e = v9602;
    *(uint8_t*)0x7fff001fee5d = v9603;
    *(uint8_t*)0x7fff001fee5c = v9604;
    *(uint8_t*)0x7fff001fee5b = v9605;
    *(uint8_t*)0x7fff001fee5a = v9606;
    *(uint8_t*)0x7fff001fee59 = v9607;
    *(uint8_t*)0x7fff001fee58 = v9608;
    *(uint8_t*)0x7fff001fee57 = v9563;
    *(uint8_t*)0x7fff001fee56 = v9564;
    *(uint8_t*)0x7fff001fee55 = v9565;
    *(uint8_t*)0x7fff001fee54 = v9566;
    *(uint8_t*)0x7fff001fee53 = v9567;
    *(uint8_t*)0x7fff001fee52 = v9568;
    *(uint8_t*)0x7fff001fee51 = v9569;
    *(uint128_t*)0x7fff001fee50 = v10398;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t960;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9791;
    *(uint8_t*)0x7fff001feebe = v9792;
    *(uint8_t*)0x7fff001feebd = v9793;
    *(uint8_t*)0x7fff001feebc = v9794;
    *(uint8_t*)0x7fff001feebb = v9795;
    *(uint8_t*)0x7fff001feeba = v9796;
    *(uint8_t*)0x7fff001feeb9 = v9797;
    *(uint8_t*)0x7fff001feeb7 = v9780;
    *(uint8_t*)0x7fff001feeb6 = v9781;
    *(uint8_t*)0x7fff001feeb5 = v9782;
    *(uint8_t*)0x7fff001feeb4 = v9783;
    *(uint8_t*)0x7fff001feeb3 = v9784;
    *(uint8_t*)0x7fff001feeb2 = v9785;
    *(uint8_t*)0x7fff001feeb1 = v9786;
    *(uint128_t*)0x7fff001feeb0 = v10627;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t961;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9813;
    *(uint8_t*)0x7fff001feece = v9814;
    *(uint8_t*)0x7fff001feecd = v9815;
    *(uint8_t*)0x7fff001feecc = v9816;
    *(uint8_t*)0x7fff001feecb = v9817;
    *(uint8_t*)0x7fff001feeca = v9818;
    *(uint8_t*)0x7fff001feec9 = v9819;
    *(uint8_t*)0x7fff001feec7 = v9802;
    *(uint8_t*)0x7fff001feec6 = v9803;
    *(uint8_t*)0x7fff001feec5 = v9804;
    *(uint8_t*)0x7fff001feec4 = v9805;
    *(uint8_t*)0x7fff001feec3 = v9806;
    *(uint8_t*)0x7fff001feec2 = v9807;
    *(uint8_t*)0x7fff001feec1 = v9808;
    *(uint128_t*)0x7fff001feec0 = v10666;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t962;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9854;
    *(uint8_t*)0x7fff001feeee = v9855;
    *(uint8_t*)0x7fff001feeed = v9856;
    *(uint8_t*)0x7fff001feeec = v9857;
    *(uint8_t*)0x7fff001feeeb = v9858;
    *(uint8_t*)0x7fff001feeea = v9859;
    *(uint8_t*)0x7fff001feee9 = v9860;
    *(uint8_t*)0x7fff001feee7 = v9835;
    *(uint8_t*)0x7fff001feee6 = v9836;
    *(uint8_t*)0x7fff001feee5 = v9837;
    *(uint8_t*)0x7fff001feee4 = v9838;
    *(uint8_t*)0x7fff001feee3 = v9839;
    *(uint8_t*)0x7fff001feee2 = v9840;
    *(uint8_t*)0x7fff001feee1 = v9841;
    *(uint128_t*)0x7fff001feee0 = v10743;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t963;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9914;
    *(uint8_t*)0x7fff001fef1e = v9915;
    *(uint8_t*)0x7fff001fef1d = v9916;
    *(uint8_t*)0x7fff001fef1c = v9917;
    *(uint8_t*)0x7fff001fef1b = v9918;
    *(uint8_t*)0x7fff001fef1a = v9919;
    *(uint8_t*)0x7fff001fef19 = v9920;
    *(uint8_t*)0x7fff001fef17 = v9895;
    *(uint8_t*)0x7fff001fef16 = v9896;
    *(uint8_t*)0x7fff001fef15 = v9897;
    *(uint8_t*)0x7fff001fef14 = v9898;
    *(uint8_t*)0x7fff001fef13 = v9899;
    *(uint8_t*)0x7fff001fef12 = v9900;
    *(uint8_t*)0x7fff001fef11 = v9901;
    *(uint128_t*)0x7fff001fef10 = v10858;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t964;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9944;
    *(uint8_t*)0x7fff001fef2e = v9945;
    *(uint8_t*)0x7fff001fef2d = v9946;
    *(uint8_t*)0x7fff001fef2c = v9947;
    *(uint8_t*)0x7fff001fef2b = v9948;
    *(uint8_t*)0x7fff001fef2a = v9949;
    *(uint8_t*)0x7fff001fef29 = v9950;
    *(uint8_t*)0x7fff001fef27 = v9925;
    *(uint8_t*)0x7fff001fef26 = v9926;
    *(uint8_t*)0x7fff001fef25 = v9927;
    *(uint8_t*)0x7fff001fef24 = v9928;
    *(uint8_t*)0x7fff001fef23 = v9929;
    *(uint8_t*)0x7fff001fef22 = v9930;
    *(uint8_t*)0x7fff001fef21 = v9931;
    *(uint128_t*)0x7fff001fef20 = v10897;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t965;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9955;
    *(uint8_t*)0x7fff001fef3e = v9956;
    *(uint8_t*)0x7fff001fef3d = v9957;
    *(uint8_t*)0x7fff001fef3c = v9958;
    *(uint8_t*)0x7fff001fef3b = v9959;
    *(uint8_t*)0x7fff001fef3a = v9960;
    *(uint8_t*)0x7fff001fef39 = v9961;
    *(uint8_t*)0x7fff001fef37 = v9936;
    *(uint8_t*)0x7fff001fef36 = v9937;
    *(uint8_t*)0x7fff001fef35 = v9938;
    *(uint8_t*)0x7fff001fef34 = v9939;
    *(uint8_t*)0x7fff001fef33 = v9940;
    *(uint8_t*)0x7fff001fef32 = v9941;
    *(uint8_t*)0x7fff001fef31 = v9942;
    *(uint128_t*)0x7fff001fef30 = v10936;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = v8593;
    *(uint8_t*)0x7fff001fef4e = v8594;
    *(uint8_t*)0x7fff001fef4d = v8595;
    *(uint8_t*)0x7fff001fef4c = v8596;
    *(uint8_t*)0x7fff001fef4b = v8597;
    *(uint8_t*)0x7fff001fef4a = v8598;
    *(uint8_t*)0x7fff001fef49 = v8599;
    *(uint8_t*)0x7fff001fef47 = v8604;
    *(uint8_t*)0x7fff001fef46 = v8605;
    *(uint8_t*)0x7fff001fef45 = v8606;
    *(uint8_t*)0x7fff001fef44 = v8607;
    *(uint8_t*)0x7fff001fef43 = v8608;
    *(uint8_t*)0x7fff001fef42 = v8609;
    *(uint8_t*)0x7fff001fef41 = v8610;
    *(uint128_t*)0x7fff001fef40 = v9368;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t928;
    *(uint8_t*)0x7fff001fedc6 = t929;
    *(uint8_t*)0x7fff001fedc5 = t930;
    *(uint8_t*)0x7fff001fedc4 = t931;
    *(uint8_t*)0x7fff001fedc3 = t932;
    *(uint8_t*)0x7fff001fedc2 = t933;
    *(uint8_t*)0x7fff001fedc1 = t934;
    *(uint64_t*)0x7fff001fedc0 = v9352;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t966;
    *(uint8_t*)0x7fff001fedae = t967;
    *(uint8_t*)0x7fff001fedad = t968;
    *(uint8_t*)0x7fff001fedac = t969;
    *(uint8_t*)0x7fff001fedab = t970;
    *(uint8_t*)0x7fff001fedaa = t971;
    *(uint8_t*)0x7fff001feda9 = t972;
    *(uint64_t*)0x7fff001feda8 = v11092;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t973;
    *(uint8_t*)0x7fff001feda6 = t974;
    *(uint8_t*)0x7fff001feda5 = t975;
    *(uint8_t*)0x7fff001feda4 = t976;
    *(uint8_t*)0x7fff001feda3 = t977;
    *(uint8_t*)0x7fff001feda2 = t978;
    *(uint8_t*)0x7fff001feda1 = t979;
    *(uint64_t*)0x7fff001feda0 = v11107;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t980;
    *(uint8_t*)0x7fff001fed9e = t981;
    *(uint8_t*)0x7fff001fed9d = t982;
    *(uint8_t*)0x7fff001fed9c = t983;
    *(uint8_t*)0x7fff001fed9b = t984;
    *(uint8_t*)0x7fff001fed9a = t985;
    *(uint8_t*)0x7fff001fed99 = t986;
    *(uint64_t*)0x7fff001fed98 = v11120;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t987;
    *(uint8_t*)0x7fff001fed96 = t988;
    *(uint8_t*)0x7fff001fed95 = t989;
    *(uint8_t*)0x7fff001fed94 = t990;
    *(uint8_t*)0x7fff001fed93 = t991;
    *(uint8_t*)0x7fff001fed92 = t992;
    *(uint8_t*)0x7fff001fed91 = t993;
    *(uint64_t*)0x7fff001fed90 = v11137;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t973;
    *(uint8_t*)0x7fff001feff6 = t974;
    *(uint8_t*)0x7fff001feff5 = t975;
    *(uint8_t*)0x7fff001feff4 = t976;
    *(uint8_t*)0x7fff001feff3 = t977;
    *(uint8_t*)0x7fff001feff2 = t978;
    *(uint8_t*)0x7fff001feff1 = t979;
    *(uint64_t*)0x7fff001feff0 = v11107;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t980;
    *(uint8_t*)0x7fff001fefee = t981;
    *(uint8_t*)0x7fff001fefed = t982;
    *(uint8_t*)0x7fff001fefeb = t984;
    *(uint8_t*)0x7fff001fefea = t985;
    *(uint8_t*)0x7fff001fefe9 = t986;
    *(uint64_t*)0x7fff001fefe8 = v11120;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t994;
    *(uint8_t*)0x7fff001fefe6 = t995;
    *(uint8_t*)0x7fff001fefe5 = t996;
    *(uint8_t*)0x7fff001fefe4 = t997;
    *(uint8_t*)0x7fff001fefe3 = t998;
    *(uint8_t*)0x7fff001fefe2 = t999;
    *(uint8_t*)0x7fff001fefe1 = t1000;
    *(uint64_t*)0x7fff001fefe0 = v11152;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t1001;
    *(uint8_t*)0x7fff001fefde = t1002;
    *(uint8_t*)0x7fff001fefdd = t1003;
    *(uint8_t*)0x7fff001fefdc = t1004;
    *(uint8_t*)0x7fff001fefdb = t1005;
    *(uint8_t*)0x7fff001fefda = t1006;
    *(uint8_t*)0x7fff001fefd9 = t1007;
    *(uint64_t*)0x7fff001fefd8 = v11150;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v11154;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v11224;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t1008;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t1009;
    *(uint8_t*)0x7fff001fedb6 = t1010;
    *(uint8_t*)0x7fff001fedb5 = t1011;
    *(uint8_t*)0x7fff001fedb4 = t1012;
    *(uint8_t*)0x7fff001fedb3 = t1013;
    *(uint8_t*)0x7fff001fedb2 = t1014;
    *(uint8_t*)0x7fff001fedb1 = t1015;
    *(uint64_t*)0x7fff001fedb0 = v11280;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t1008;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t1008;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t1008;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v11370;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t1016;
    *(uint8_t*)0x7fff001fedd6 = t1017;
    *(uint8_t*)0x7fff001fedd5 = t1018;
    *(uint8_t*)0x7fff001fedd4 = t1019;
    *(uint8_t*)0x7fff001fedd3 = t1020;
    *(uint8_t*)0x7fff001fedd2 = t1021;
    *(uint8_t*)0x7fff001fedd1 = t1022;
    *(uint64_t*)0x7fff001fedd0 = v11355;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t1023;
    *(uint8_t*)0x7fff001fedfe = t1024;
    *(uint8_t*)0x7fff001fedfd = t1025;
    *(uint8_t*)0x7fff001fedfc = t1026;
    *(uint8_t*)0x7fff001fedfb = t1027;
    *(uint8_t*)0x7fff001fedfa = t1028;
    *(uint8_t*)0x7fff001fedf9 = t1029;
    *(uint64_t*)0x7fff001fedf8 = v11333;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t1030;
    *(uint8_t*)0x7fff001fee1e = t1031;
    *(uint8_t*)0x7fff001fee1d = t1032;
    *(uint8_t*)0x7fff001fee1c = t1033;
    *(uint8_t*)0x7fff001fee1b = t1034;
    *(uint8_t*)0x7fff001fee1a = t1035;
    *(uint8_t*)0x7fff001fee19 = t1036;
    *(uint64_t*)0x7fff001fee18 = v11335;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t1037;
    *(uint8_t*)0x7fff001fee56 = t1038;
    *(uint8_t*)0x7fff001fee55 = t1039;
    *(uint8_t*)0x7fff001fee54 = t1040;
    *(uint8_t*)0x7fff001fee53 = t1041;
    *(uint8_t*)0x7fff001fee52 = t1042;
    *(uint8_t*)0x7fff001fee51 = t1043;
    *(uint64_t*)0x7fff001fee50 = v11337;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v11433;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t1044;
    *(uint8_t*)0x7fff001feeb6 = t1045;
    *(uint8_t*)0x7fff001feeb5 = t1046;
    *(uint8_t*)0x7fff001feeb4 = t1047;
    *(uint8_t*)0x7fff001feeb3 = t1048;
    *(uint8_t*)0x7fff001feeb2 = t1049;
    *(uint8_t*)0x7fff001feeb1 = t1050;
    *(uint64_t*)0x7fff001feeb0 = v11339;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t1051;
    *(uint8_t*)0x7fff001feebe = t1052;
    *(uint8_t*)0x7fff001feebd = t1053;
    *(uint8_t*)0x7fff001feebc = t1054;
    *(uint8_t*)0x7fff001feebb = t1055;
    *(uint8_t*)0x7fff001feeba = t1056;
    *(uint8_t*)0x7fff001feeb9 = t1057;
    *(uint64_t*)0x7fff001feeb8 = v11274;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t1058;
    *(uint8_t*)0x7fff001fef1e = t1059;
    *(uint8_t*)0x7fff001fef1d = t1060;
    *(uint8_t*)0x7fff001fef1c = t1061;
    *(uint8_t*)0x7fff001fef1b = t1062;
    *(uint8_t*)0x7fff001fef1a = t1063;
    *(uint8_t*)0x7fff001fef19 = t1064;
    *(uint64_t*)0x7fff001fef18 = v11305;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t1065;
    *(uint8_t*)0x7fff001fef26 = t1066;
    *(uint8_t*)0x7fff001fef25 = t1067;
    *(uint8_t*)0x7fff001fef24 = t1068;
    *(uint8_t*)0x7fff001fef23 = t1069;
    *(uint8_t*)0x7fff001fef22 = t1070;
    *(uint8_t*)0x7fff001fef21 = t1071;
    *(uint64_t*)0x7fff001fef20 = v11309;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t1072;
    *(uint8_t*)0x7fff001fef3e = t1073;
    *(uint8_t*)0x7fff001fef3d = t1074;
    *(uint8_t*)0x7fff001fef3c = t1075;
    *(uint8_t*)0x7fff001fef3b = t1076;
    *(uint8_t*)0x7fff001fef3a = t1077;
    *(uint8_t*)0x7fff001fef39 = t1078;
    *(uint64_t*)0x7fff001fef38 = v11313;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t1079;
    *(uint8_t*)0x7fff001fef86 = t1080;
    *(uint8_t*)0x7fff001fef85 = t1081;
    *(uint8_t*)0x7fff001fef84 = t1082;
    *(uint8_t*)0x7fff001fef83 = t1083;
    *(uint8_t*)0x7fff001fef82 = t1084;
    *(uint8_t*)0x7fff001fef81 = t1085;
    *(uint64_t*)0x7fff001fef80 = v11547;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t1086;
    *(uint8_t*)0x7fff001fef7e = t1087;
    *(uint8_t*)0x7fff001fef7d = t1088;
    *(uint8_t*)0x7fff001fef7c = t1089;
    *(uint8_t*)0x7fff001fef7b = t1090;
    *(uint8_t*)0x7fff001fef7a = t1091;
    *(uint8_t*)0x7fff001fef79 = t1092;
    *(uint64_t*)0x7fff001fef78 = v11555;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t1093;
    *(uint8_t*)0x7fff001fef76 = t1094;
    *(uint8_t*)0x7fff001fef75 = t1095;
    *(uint8_t*)0x7fff001fef74 = t1096;
    *(uint8_t*)0x7fff001fef73 = t1097;
    *(uint8_t*)0x7fff001fef72 = t1098;
    *(uint8_t*)0x7fff001fef71 = t1099;
    *(uint64_t*)0x7fff001fef70 = v11587;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t1100;
    *(uint8_t*)0x7fff001fef6e = t1101;
    *(uint8_t*)0x7fff001fef6d = t1102;
    *(uint8_t*)0x7fff001fef6c = t1103;
    *(uint8_t*)0x7fff001fef6b = t1104;
    *(uint8_t*)0x7fff001fef6a = t1105;
    *(uint8_t*)0x7fff001fef69 = t1106;
    *(uint64_t*)0x7fff001fef68 = v11585;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xa58138fe62a09ee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;
```
