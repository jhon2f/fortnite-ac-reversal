# Devirtualized pseudocode — chain driver_140427cb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140427cb9` |
| seed | `0x93abb65f875c0680` |
| insns_emulated | `1414` |
| expected_insns | `1270` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1226 |
| raw mem_writes | 1983 |
| stmts after lifting | 3209 |
| constant-only writes before fold | 1715 |
| constant-only writes after fold  | 1715 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1022 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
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
    t9 = (v3066 >> 0x2c)
   t10 = zext<?>(v3077)
   t11 = (v3070 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t12 = (v3089 ^ v3087)
   t13 = (v3091 * v3087)
   t14 = (v3102 >> 0x3c)
   t15 = (v3111 >> 0x2c)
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
   t28 = (v3236 >> 0x2c)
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
   t39 = (v3354 >> 0x2c)
   t40 = zext<?>(v3365)
   t41 = (v3358 >> (zext<64>(extract<7:0>(v3347)) & 0x3f))
   t42 = (v3368 ^ v3341)
   t43 = (v3375 * v3330)
   t44 = (v3390 ^ v3388)
   t45 = (v3394 * v3388)
   t46 = (v3405 >> 0x3c)
   t47 = (v3431 >> 0x8)
   t48 = zext<?>(v3442)
   t49 = (v3435 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t50 = (v3445 ^ v3401)
   t51 = (v3461 ^ v3459)
   t52 = (v3463 * v3459)
   t53 = (v3474 >> 0x3c)
   t54 = (v3483 >> 0x8)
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
   t67 = (v3604 >> 0x8)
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
   t78 = (v3718 >> 0x8)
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
   t89 = (v4227 >> 0x20)
   t90 = zext<?>(v4238)
   t91 = (v4231 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t92 = (v4250 ^ v4248)
   t93 = (v4252 * v4248)
   t94 = (v4263 >> 0x3c)
   t95 = (v4272 >> 0x20)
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
  t108 = (v4388 >> 0x20)
  t109 = zext<?>(v4403)
  t110 = (v4396 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
  t111 = (v4406 ^ v4375)
  t112 = (v4413 * v4353)
  t113 = zext<?>(v4428)
  t114 = (v4420 ^ v4322)
  t115 = concat(0x0, ((v4471 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v4475)
  t117 = (v4487 ^ v4485)
  t118 = (v4489 * v4485)
  t119 = (v4500 >> 0x3c)
  t120 = (v4509 >> 0x20)
  t121 = zext<?>(v4520)
  t122 = (v4513 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
  t123 = (v4523 ^ v4496)
  t124 = (v4530 * v4485)
  t125 = (v4537 ^ v4443)
  t126 = concat(0x0, ((v4556 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4571)
  t128 = zext<?>(v4579)
  t129 = zext<?>(v4679)
  t130 = concat(extract<63:8>(v4682), (((v3672 == 1) ? 0x1 : 0x0) & 0x1))
  t131 = zext<?>(v4693)
  t132 = concat(extract<63:8>(v4682), ((((v3672 == 1) ? 0x1 : 0x0) & 0x1) & ((v3547 == 1) ? 0x1 : 0x0)))
  t133 = zext<?>(v4704)
  t134 = zext<?>(v4707)
  t135 = zext<?>(v4710)
  t136 = zext<?>(v4725)
  t137 = zext<?>(v4733)
  t138 = (v4743 * v4741)
  t139 = extract<127:64>((zext<?>(v4743) * 0xe8b12f948e40cb2a))
  t140 = (v4754 * v4734)
  t141 = (v4752 + v4756)
  t142 = (v4768 * v4734)
  t143 = (v4776 * v4774)
  t144 = extract<127:64>((zext<?>(v4776) * 0x5fc27b640a2ce2fc))
  t145 = (v4785 + v4770)
  t146 = (v4795 * v4734)
  t147 = (v4803 * v4801)
  t148 = extract<127:64>((zext<?>(v4803) * 0x5b90d73605510392))
  t149 = (v4806 + v4797)
  t150 = (v4805 + v4818)
  t151 = ((v4841 + v4810) + zext<?>(v4822))
  t152 = (v4862 + v4783)
  t153 = ((v4885 + v4787) + zext<?>(v4866))
  t154 = (v4906 + v4750)
  t155 = ((v4929 + v4760) + zext<?>(v4910))
  t156 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, ((v4972 == 0) ? 0x1 : 0x0))
  t158 = zext<?>(v4991)
  t159 = zext<?>(v5001)
  t160 = zext<?>(v5009)
  t161 = (v4987 | v3188)
  t162 = (v5073 | v5066)
  t163 = (v5157 | v4580)
  t164 = (v5182 | v5010)
  t165 = (v5184 | v5164)
  t166 = (v5207 * v5205)
  t167 = (v5213 + v5209)
  t168 = (v5215 * v2059)
  t169 = (v5447 - v5438)
  t170 = (v5457 + v5449)
  t171 = (v5438 + v5473)
  t172 = (v5475 + v5469)
  t173 = (v5521 - v5514)
  t174 = (v5533 + v5525)
  t175 = (v5514 + v5473)
  t176 = (v5549 + v5543)
  t177 = (v5595 - v5588)
  t178 = (v5605 + v5597)
  t179 = (v5588 + v5473)
  t180 = (v5619 + v5615)
  t181 = (v5665 - v5658)
  t182 = (v5675 + v5667)
  t183 = (v5658 + v5473)
  t184 = (v5689 + v5685)
  t185 = (v5735 - v5728)
  t186 = (v5745 + v5737)
  t187 = (v5728 + v5473)
  t188 = (v5759 + v5755)
  t189 = (v5805 - v5798)
  t190 = (v5815 + v5807)
  t191 = (v5798 + v5473)
  t192 = (v5829 + v5825)
  t193 = (v5875 - v5868)
  t194 = (v5885 + v5877)
  t195 = (v5868 + v5473)
  t196 = (v5899 + v5895)
  t197 = (v5983 - v5985)
  t198 = (v6217 - v6210)
  t199 = (v6227 + v6219)
  t200 = (v6210 + v6243)
  t201 = (v6245 + v6237)
  t202 = (v6505 - v6498)
  t203 = (v6515 + v6507)
  t204 = (v6498 + v6243)
  t205 = (v6529 + v6525)
  t206 = concat(extract<63:8>(v6507), 0x0)
  t207 = (v6639 - v6632)
  t208 = (v6649 + v6641)
  t209 = (v6632 + v6243)
  t210 = (v6663 + v6659)
  t211 = (v5523 - v6681)
  t212 = (v6696 + v6688)
  t213 = (v6706 + v6681)
  t214 = (v6720 - v6710)
  t215 = (v6735 + v6727)
  t216 = (v6753 - v6710)
  t217 = (v6760 - v6747)
  t218 = (v6776 + v6768)
  t219 = (v6710 + v6243)
  t220 = (v6786 + v6747)
  t221 = (v6794 + v6804)
  t222 = (v6998 ^ v6996)
  t223 = (v7000 * v6996)
  t224 = (v7011 >> 0x3c)
  t225 = (v7020 >> 0x2c)
  t226 = zext<?>(v7031)
  t227 = (v7024 >> (zext<64>(extract<7:0>(v7013)) & 0x3f))
  t228 = (v7034 ^ v7007)
  t229 = (v7041 * v6996)
  t230 = (v7048 ^ v3139)
  t231 = (v7085 + v7052)
  t232 = (v7102 | v3170)
  t233 = concat(0x0, ((v7109 == 1) ? 0x1 : 0x0))
  t234 = (v7134 ^ v7132)
  t235 = (v7136 * v7132)
  t236 = (v7147 >> 0x3c)
  t237 = (v7156 >> 0x8)
  t238 = zext<?>(v7167)
  t239 = (v7160 >> (zext<64>(extract<7:0>(v7149)) & 0x3f))
  t240 = zext<?>(v7179)
  t241 = (v7170 ^ v7143)
  t242 = (v7187 * v7132)
  t243 = (v7194 ^ v3515)
  t244 = (v7087 * v7180)
  t245 = (v7222 - v7218)
  t246 = (v7232 + v7218)
  t247 = (v7205 - v7236)
  t248 = (v7252 + v7244)
  t249 = (v7254 * v5010)
  t250 = (v7262 + v7236)
  t251 = (v7392 - v7266)
  t252 = (v7385 - v7266)
  t253 = (v7408 - v7404)
  t254 = (v7424 + v7416)
  t255 = (v7436 ^ v7434)
  t256 = (v7438 * v7434)
  t257 = (v7449 >> 0x3c)
  t258 = concat(extract<63:8>(v7445), 0x20)
  t259 = (v7458 >> 0x20)
  t260 = zext<?>(v7471)
  t261 = (v7464 >> (zext<64>(extract<7:0>(v7451)) & 0x3f))
  t262 = (v7474 ^ v7460)
  t263 = (v7481 * v7434)
  t264 = (v7488 ^ v4322)
  t265 = (v7516 + v7266)
  t266 = (v7526 - v7266)
  t267 = (v7528 - v7404)
  t268 = (v7552 - v7518)
  t269 = (v7544 - v7564)
  t270 = (v7576 + v7568)
  t271 = (v7518 + v5242)
  t272 = (v7586 + v7564)
  t273 = (v7602 + v7594)
  t274 = (v7578 * v7612)
  t275 = (v7604 + v7614)
  t276 = (v7637 * v7639)
  t277 = (v7645 * v7180)
  t278 = (v7678 - v7657)
  t279 = (v7680 + v7669)
  t280 = (v7696 | v7698)
  t281 = (v7718 - v7657)
  t282 = (v7728 * v7700)
  t283 = -(v7657)
  t284 = (v7745 - v7730)
  t285 = (v7688 - v7730)
  t286 = (v7730 + v7761)
  t287 = (v7765 - v7761)
  t288 = (v7789 + v7781)
  t289 = (v7657 + v7773)
  t290 = (v7720 - v7773)
  t291 = (v7799 + v7815)
  t292 = (v7807 - v7815)
  t293 = (v7827 * v7612)
  t294 = (v7835 + v7819)
  t295 = (v7676 - v7867)
  t296 = (v7869 + v7860)
  t297 = (v7885 + v7877)
  t298 = (v7899 - v7867)
  t299 = (v7901 - v7895)
  t300 = (v7917 + v7895)
  t301 = (v7867 + v7923)
  t302 = -(v7923)
  t303 = (v7939 * v7612)
  t304 = (v7947 + v7931)
  t305 = (v7180 | v7698)
  t306 = (v8079 | v5164)
  t307 = (v8166 | v8066)
  t308 = (v8168 * v8158)
  t309 = (v8181 - v8175)
  t310 = (v8197 + v8175)
  t311 = (v8158 - v8201)
  t312 = -(v8201)
  t313 = (v8209 + v8233)
  t314 = (v8217 - v8233)
  t315 = (v8245 * v7951)
  t316 = (v8255 + v8237)
  t317 = (v8346 | v3667)
  t318 = zext<?>(v8357)
  t319 = (v8348 | v3542)
  t320 = concat(extract<63:8>(v8522), ((v8385 == 0) ? 0x1 : 0x0))
  t321 = concat(extract<63:8>(v8522), (((v8385 == 0) ? 0x1 : 0x0) & 0x4))
  t322 = zext<?>(v8552)
  t323 = (v8553 | v8358)
  t324 = (v8562 * v8298)
  t325 = extract<127:64>((zext<?>(v8562) * 0xffffffff5f350dad))
  t326 = (v8321 * v8555)
  t327 = (v8565 | v8569)
  t328 = (v8564 + v8291)
  t329 = (v8573 + zext<?>(v8582))
  t330 = zext<?>(v8620)
  t331 = zext<?>(v8623)
  t332 = zext<?>(v8638)
  t333 = zext<?>(v8641)
  t334 = zext<?>(v8649)
  t335 = zext<?>(v8659)
  t336 = zext<?>(v8667)
  t337 = zext<?>(v8670)
  t338 = zext<?>(v8678)
  t339 = zext<?>(v8681)
  t340 = zext<?>(v8689)
  t341 = (v8701 + v7492)
  t342 = zext<?>(v8739)
  t343 = zext<?>(v8744)
  t344 = zext<?>(v8755)
  t345 = zext<?>(v8764)
  t346 = zext<?>(v8769)
  t347 = zext<?>(v8772)
  t348 = zext<?>(v8781)
  t349 = zext<?>(v8790)
  t350 = zext<?>(v8799)
  t351 = zext<?>(v8804)
  t352 = zext<?>(v8837)
  t353 = zext<?>(v8844)
  t354 = zext<?>(v8855)
  t355 = zext<?>(v8864)
  t356 = (v8709 >> 0x20)
  t357 = zext<?>(v8876)
  t358 = zext<?>(v8885)
  t359 = zext<?>(v8894)
  t360 = zext<?>(v8903)
  t361 = zext<?>(v8908)
  t362 = zext<?>(v8924)
  t363 = zext<?>(v8929)
  t364 = zext<?>(v8945)
  t365 = zext<?>(v8950)
  t366 = zext<?>(v8976)
  t367 = zext<?>(v8981)
  t368 = (v8997 + v8699)
  t369 = (v9007 - v8999)
  t370 = (v9019 + v9017)
  t371 = (v9009 * v9029)
  t372 = (v9021 + v9031)
  t373 = (v9054 + v7198)
  t374 = (v9056 * v5010)
  t375 = (v9080 + v9064)
  t376 = (v9114 * v8842)
  t377 = (v9120 * v8842)
  t378 = (v9126 + v9122)
  t379 = (v9128 * v9029)
  t380 = (v9122 - v9136)
  t381 = (v9148 + v9140)
  t382 = (v9140 - v9158)
  t383 = (v9170 + v9162)
  t384 = (v9192 + v9184)
  t385 = (v9184 - v9202)
  t386 = (v9214 + v9206)
  t387 = (v9216 * v4580)
  t388 = (v9116 + v9068)
  t389 = (v9228 + v9136)
  t390 = (v9236 + v9158)
  t391 = (v9252 + v9202)
  t392 = (v9260 + v9224)
  t393 = (v9276 + v9268)
  t394 = (v9278 + v8387)
  t395 = zext<?>(v9378)
  t396 = (v9376 * v9592)
  t397 = (v9598 >> 0x20)
  t398 = (v9607 >> 0x3c)
  t399 = (v9600 >> (zext<64>(extract<7:0>(v9609)) & 0x3f))
  t400 = (v9616 ^ v9594)
  t401 = (v9625 * v9592)
  t402 = (v9632 ^ v9588)
  t403 = (v9643 * v9636)
  t404 = (v9649 ^ v9645)
  t405 = concat(extract<63:8>(v9651), 0x0)
  t406 = concat(extract<63:8>(v9651), 0x8)
  t407 = extract<63:56>(v2048)
  t408 = extract<55:48>(v2048)
  t409 = extract<47:40>(v2048)
  t410 = extract<39:32>(v2048)
  t411 = extract<31:24>(v2048)
  t412 = extract<23:16>(v2048)
  t413 = extract<15:8>(v2048)
  t414 = extract<63:56>(v2050)
  t415 = extract<55:48>(v2050)
  t416 = extract<47:40>(v2050)
  t417 = extract<39:32>(v2050)
  t418 = extract<31:24>(v2050)
  t419 = extract<23:16>(v2050)
  t420 = extract<15:8>(v2050)
  t421 = extract<63:56>(v2054)
  t422 = extract<55:48>(v2054)
  t423 = extract<47:40>(v2054)
  t424 = extract<39:32>(v2054)
  t425 = extract<31:24>(v2054)
  t426 = extract<23:16>(v2054)
  t427 = extract<15:8>(v2054)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2056)
  t436 = extract<55:48>(v2056)
  t437 = extract<47:40>(v2056)
  t438 = extract<39:32>(v2056)
  t439 = extract<31:24>(v2056)
  t440 = extract<23:16>(v2056)
  t441 = extract<15:8>(v2056)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2053)
  t450 = extract<55:48>(v2053)
  t451 = extract<47:40>(v2053)
  t452 = extract<39:32>(v2053)
  t453 = extract<31:24>(v2053)
  t454 = extract<23:16>(v2053)
  t455 = extract<15:8>(v2053)
  t456 = extract<63:56>(v2055)
  t457 = extract<55:48>(v2055)
  t458 = extract<47:40>(v2055)
  t459 = extract<39:32>(v2055)
  t460 = extract<31:24>(v2055)
  t461 = extract<23:16>(v2055)
  t462 = extract<15:8>(v2055)
  t463 = extract<63:56>(v2057)
  t464 = extract<55:48>(v2057)
  t465 = extract<47:40>(v2057)
  t466 = extract<39:32>(v2057)
  t467 = extract<31:24>(v2057)
  t468 = extract<23:16>(v2057)
  t469 = extract<15:8>(v2057)
  t470 = extract<63:56>(v2403)
  t471 = extract<55:48>(v2403)
  t472 = extract<47:40>(v2403)
  t473 = extract<39:32>(v2403)
  t474 = extract<31:24>(v2403)
  t475 = extract<23:16>(v2403)
  t476 = extract<15:8>(v2403)
  t477 = extract<63:56>(v2059)
  t478 = extract<55:48>(v2059)
  t479 = extract<47:40>(v2059)
  t480 = extract<39:32>(v2059)
  t481 = extract<31:24>(v2059)
  t482 = extract<23:16>(v2059)
  t483 = extract<15:8>(v2059)
  t484 = extract<63:56>(v2049)
  t485 = extract<55:48>(v2049)
  t486 = extract<47:40>(v2049)
  t487 = extract<39:32>(v2049)
  t488 = extract<31:24>(v2049)
  t489 = extract<23:16>(v2049)
  t490 = extract<15:8>(v2049)
  t491 = extract<63:56>(v2874)
  t492 = extract<55:48>(v2874)
  t493 = extract<47:40>(v2874)
  t494 = extract<39:32>(v2874)
  t495 = extract<31:24>(v2874)
  t496 = extract<23:16>(v2874)
  t497 = extract<15:8>(v2874)
  t498 = extract<63:56>(v2891)
  t499 = extract<55:48>(v2891)
  t500 = extract<47:40>(v2891)
  t501 = extract<39:32>(v2891)
  t502 = extract<31:24>(v2891)
  t503 = extract<23:16>(v2891)
  t504 = extract<15:8>(v2891)
  t505 = extract<63:56>(v2940)
  t506 = extract<55:48>(v2940)
  t507 = extract<47:40>(v2940)
  t508 = extract<39:32>(v2940)
  t509 = extract<31:24>(v2940)
  t510 = extract<23:16>(v2940)
  t511 = extract<15:8>(v2940)
  t512 = extract<31:0>(v3042)
  t513 = extract<31:0>(v3104)
  t514 = extract<63:56>(v3170)
  t515 = extract<55:48>(v3170)
  t516 = extract<47:40>(v3170)
  t517 = extract<39:32>(v3170)
  t518 = extract<31:24>(v3170)
  t519 = extract<23:16>(v3170)
  t520 = extract<15:8>(v3170)
  t521 = extract<63:56>(v3027)
  t522 = extract<55:48>(v3027)
  t523 = extract<47:40>(v3027)
  t524 = extract<39:32>(v3027)
  t525 = extract<31:24>(v3027)
  t526 = extract<23:16>(v3027)
  t527 = extract<15:8>(v3027)
  t528 = extract<31:0>(v3229)
  t529 = extract<63:56>(v3139)
  t530 = extract<55:48>(v3139)
  t531 = extract<47:40>(v3139)
  t532 = extract<39:32>(v3139)
  t533 = extract<31:24>(v3139)
  t534 = extract<23:16>(v3139)
  t535 = extract<15:8>(v3139)
  t536 = extract<63:56>(v3299)
  t537 = extract<55:48>(v3299)
  t538 = extract<47:40>(v3299)
  t539 = extract<39:32>(v3299)
  t540 = extract<31:24>(v3299)
  t541 = extract<23:16>(v3299)
  t542 = extract<15:8>(v3299)
  t543 = extract<31:0>(v3347)
  t544 = extract<31:0>(v3407)
  t545 = extract<31:0>(v3476)
  t546 = extract<63:56>(v3542)
  t547 = extract<55:48>(v3542)
  t548 = extract<47:40>(v3542)
  t549 = extract<39:32>(v3542)
  t550 = extract<31:24>(v3542)
  t551 = extract<23:16>(v3542)
  t552 = extract<15:8>(v3542)
  t553 = ((v3547 == 1) ? 0x1 : 0x0)
  t554 = extract<31:0>(v3560)
  t555 = extract<63:56>(v3392)
  t556 = extract<55:48>(v3392)
  t557 = extract<47:40>(v3392)
  t558 = extract<39:32>(v3392)
  t559 = extract<31:24>(v3392)
  t560 = extract<23:16>(v3392)
  t561 = extract<15:8>(v3392)
  t562 = extract<31:0>(v3597)
  t563 = extract<63:56>(v3515)
  t564 = extract<55:48>(v3515)
  t565 = extract<47:40>(v3515)
  t566 = extract<39:32>(v3515)
  t567 = extract<31:24>(v3515)
  t568 = extract<23:16>(v3515)
  t569 = extract<15:8>(v3515)
  t570 = extract<63:56>(v3667)
  t571 = extract<55:48>(v3667)
  t572 = extract<47:40>(v3667)
  t573 = extract<39:32>(v3667)
  t574 = extract<31:24>(v3667)
  t575 = extract<23:16>(v3667)
  t576 = extract<15:8>(v3667)
  t577 = ((v3672 == 1) ? 0x1 : 0x0)
  t578 = extract<31:0>(v3685)
  t579 = extract<31:0>(v3711)
  t580 = extract<63:56>(v3766)
  t581 = extract<55:48>(v3766)
  t582 = extract<47:40>(v3766)
  t583 = extract<39:32>(v3766)
  t584 = extract<31:24>(v3766)
  t585 = extract<23:16>(v3766)
  t586 = extract<15:8>(v3766)
  t587 = ((v3771 == 1) ? 0x1 : 0x0)
  t588 = extract<31:0>(v3784)
  t589 = extract<31:0>(v4192)
  t590 = extract<31:0>(v4265)
  t591 = (v4315 - v4324)
  t592 = extract<31:0>(v4341)
  t593 = ((v4339 == 1) ? 0x1 : 0x0)
  t594 = extract<63:56>(v4177)
  t595 = extract<55:48>(v4177)
  t596 = extract<47:40>(v4177)
  t597 = extract<39:32>(v4177)
  t598 = extract<31:24>(v4177)
  t599 = extract<23:16>(v4177)
  t600 = extract<15:8>(v4177)
  t601 = extract<31:0>(v4381)
  t602 = (v4343 & 0x1)
  t603 = extract<63:56>(v4322)
  t604 = extract<55:48>(v4322)
  t605 = extract<47:40>(v4322)
  t606 = extract<39:32>(v4322)
  t607 = extract<31:24>(v4322)
  t608 = extract<23:16>(v4322)
  t609 = extract<15:8>(v4322)
  t610 = (v4436 - v4456)
  t611 = extract<31:0>(v4473)
  t612 = ((v4471 == 1) ? 0x1 : 0x0)
  t613 = extract<31:0>(v4502)
  t614 = (v4541 - v4548)
  t615 = ((v4556 == 1) ? 0x1 : 0x0)
  t616 = extract<31:0>(v4560)
  t617 = (v4475 & extract<31:0>(v4560))
  t618 = (v4571 & v4428)
  t619 = extract<63:56>(v4580)
  t620 = extract<55:48>(v4580)
  t621 = extract<47:40>(v4580)
  t622 = extract<39:32>(v4580)
  t623 = extract<31:24>(v4579)
  t624 = extract<23:16>(v4579)
  t625 = extract<15:8>(v4579)
  t626 = ((((v3672 == 1) ? 0x1 : 0x0) & 0x1) & ((v3547 == 1) ? 0x1 : 0x0))
  t627 = zext<?>(v4703)
  t628 = (v4704 & v4707)
  t629 = (v4710 | v4579)
  t630 = (v4725 | 0x1)
  t631 = extract<63:56>(v4820)
  t632 = extract<55:48>(v4820)
  t633 = extract<47:40>(v4820)
  t634 = extract<39:32>(v4820)
  t635 = extract<31:24>(v4820)
  t636 = extract<23:16>(v4820)
  t637 = extract<15:8>(v4820)
  t638 = extract<63:56>(v4843)
  t639 = extract<55:48>(v4843)
  t640 = extract<47:40>(v4843)
  t641 = extract<39:32>(v4843)
  t642 = extract<31:24>(v4843)
  t643 = extract<23:16>(v4843)
  t644 = extract<15:8>(v4843)
  t645 = extract<63:56>(v4864)
  t646 = extract<55:48>(v4864)
  t647 = extract<47:40>(v4864)
  t648 = extract<39:32>(v4864)
  t649 = extract<31:24>(v4864)
  t650 = extract<23:16>(v4864)
  t651 = extract<15:8>(v4864)
  t652 = extract<63:56>(v4887)
  t653 = extract<55:48>(v4887)
  t654 = extract<47:40>(v4887)
  t655 = extract<39:32>(v4887)
  t656 = extract<31:24>(v4887)
  t657 = extract<23:16>(v4887)
  t658 = extract<15:8>(v4887)
  t659 = extract<63:56>(v4908)
  t660 = extract<55:48>(v4908)
  t661 = extract<47:40>(v4908)
  t662 = extract<39:32>(v4908)
  t663 = extract<31:24>(v4908)
  t664 = extract<23:16>(v4908)
  t665 = extract<15:8>(v4908)
  t666 = extract<63:56>(v4931)
  t667 = extract<55:48>(v4931)
  t668 = extract<47:40>(v4931)
  t669 = extract<39:32>(v4931)
  t670 = extract<31:24>(v4931)
  t671 = extract<23:16>(v4931)
  t672 = extract<15:8>(v4931)
  t673 = (v3519 - v4950)
  t674 = (v4693 & 0x1)
  t675 = (v4679 & v4707)
  t676 = (v5001 & v4991)
  t677 = extract<63:56>(v5010)
  t678 = extract<55:48>(v5010)
  t679 = extract<47:40>(v5010)
  t680 = extract<39:32>(v5010)
  t681 = extract<31:24>(v5009)
  t682 = extract<23:16>(v5009)
  t683 = extract<15:8>(v5009)
  t684 = extract<63:56>(v5164)
  t685 = extract<55:48>(v5164)
  t686 = extract<47:40>(v5164)
  t687 = extract<39:32>(v5164)
  t688 = extract<31:24>(v5164)
  t689 = extract<23:16>(v5164)
  t690 = extract<15:8>(v5164)
  t691 = extract<63:56>(v5225)
  t692 = extract<55:48>(v5225)
  t693 = extract<47:40>(v5225)
  t694 = extract<39:32>(v5225)
  t695 = extract<31:24>(v5225)
  t696 = extract<23:16>(v5225)
  t697 = extract<15:8>(v5225)
  t698 = extract<63:56>(v5255)
  t699 = extract<55:48>(v5255)
  t700 = extract<47:40>(v5255)
  t701 = extract<39:32>(v5255)
  t702 = extract<31:24>(v5255)
  t703 = extract<23:16>(v5255)
  t704 = extract<15:8>(v5255)
  t705 = extract<63:56>(v5355)
  t706 = extract<55:48>(v5355)
  t707 = extract<47:40>(v5355)
  t708 = extract<39:32>(v5355)
  t709 = extract<31:24>(v5355)
  t710 = extract<23:16>(v5355)
  t711 = extract<15:8>(v5355)
  t712 = extract<31:0>(v7013)
  t713 = extract<63:56>(v7052)
  t714 = extract<55:48>(v7052)
  t715 = extract<47:40>(v7052)
  t716 = extract<39:32>(v7052)
  t717 = extract<31:24>(v7052)
  t718 = extract<23:16>(v7052)
  t719 = extract<15:8>(v7052)
  t720 = extract<31:0>(v7149)
  t721 = (extract<31:0>(v7177) & extract<31:0>(v7130))
  t722 = extract<63:56>(v7198)
  t723 = extract<55:48>(v7198)
  t724 = extract<47:40>(v7198)
  t725 = extract<39:32>(v7198)
  t726 = extract<31:24>(v7198)
  t727 = extract<23:16>(v7198)
  t728 = extract<15:8>(v7198)
  t729 = extract<31:0>(v7451)
  t730 = extract<63:56>(v7492)
  t731 = extract<55:48>(v7492)
  t732 = extract<47:40>(v7492)
  t733 = extract<39:32>(v7492)
  t734 = extract<31:24>(v7492)
  t735 = extract<23:16>(v7492)
  t736 = extract<15:8>(v7492)
  t737 = extract<63:56>(v7618)
  t738 = extract<55:48>(v7618)
  t739 = extract<47:40>(v7618)
  t740 = extract<39:32>(v7618)
  t741 = extract<31:24>(v7618)
  t742 = extract<23:16>(v7618)
  t743 = extract<15:8>(v7618)
  t744 = extract<63:56>(v7700)
  t745 = extract<55:48>(v7700)
  t746 = extract<47:40>(v7700)
  t747 = extract<39:32>(v7700)
  t748 = extract<31:24>(v7700)
  t749 = extract<23:16>(v7700)
  t750 = extract<15:8>(v7700)
  t751 = extract<63:56>(v7839)
  t752 = extract<55:48>(v7839)
  t753 = extract<47:40>(v7839)
  t754 = extract<39:32>(v7839)
  t755 = extract<31:24>(v7839)
  t756 = extract<23:16>(v7839)
  t757 = extract<15:8>(v7839)
  t758 = extract<63:56>(v7953)
  t759 = extract<55:48>(v7953)
  t760 = extract<47:40>(v7953)
  t761 = extract<39:32>(v7953)
  t762 = extract<31:24>(v7953)
  t763 = extract<23:16>(v7953)
  t764 = extract<15:8>(v7953)
  t765 = extract<63:56>(v7180)
  t766 = extract<55:48>(v7180)
  t767 = extract<47:40>(v7180)
  t768 = extract<39:32>(v7180)
  t769 = extract<31:24>(v7179)
  t770 = extract<23:16>(v7179)
  t771 = extract<15:8>(v7179)
  t772 = extract<63:56>(v8259)
  t773 = extract<55:48>(v8259)
  t774 = extract<47:40>(v8259)
  t775 = extract<39:32>(v8259)
  t776 = extract<31:24>(v8259)
  t777 = extract<23:16>(v8259)
  t778 = extract<15:8>(v8259)
  t779 = (0x1 | v4579)
  t780 = extract<63:56>(v8387)
  t781 = extract<55:48>(v8387)
  t782 = extract<47:40>(v8387)
  t783 = extract<39:32>(v8387)
  t784 = extract<31:24>(v8387)
  t785 = extract<23:16>(v8387)
  t786 = extract<15:8>(v8387)
  t787 = extract<63:56>(v8400)
  t788 = extract<55:48>(v8400)
  t789 = extract<47:40>(v8400)
  t790 = extract<39:32>(v8400)
  t791 = extract<31:24>(v8400)
  t792 = extract<23:16>(v8400)
  t793 = extract<15:8>(v8400)
  t794 = extract<63:56>(v8413)
  t795 = extract<55:48>(v8413)
  t796 = extract<47:40>(v8413)
  t797 = extract<39:32>(v8413)
  t798 = extract<31:24>(v8413)
  t799 = extract<23:16>(v8413)
  t800 = extract<15:8>(v8413)
  t801 = extract<63:56>(v8509)
  t802 = extract<55:48>(v8509)
  t803 = extract<47:40>(v8509)
  t804 = extract<39:32>(v8509)
  t805 = extract<31:24>(v8509)
  t806 = extract<23:16>(v8509)
  t807 = extract<15:8>(v8509)
  t808 = extract<63:56>(v8522)
  t809 = extract<55:48>(v8522)
  t810 = extract<47:40>(v8522)
  t811 = extract<39:32>(v8522)
  t812 = extract<31:24>(v8522)
  t813 = extract<23:16>(v8522)
  t814 = extract<15:8>(v8522)
  t815 = (((v8385 == 0) ? 0x1 : 0x0) & 0x4)
  t816 = zext<?>(v8551)
  t817 = extract<63:56>(v8588)
  t818 = extract<55:48>(v8588)
  t819 = extract<47:40>(v8588)
  t820 = extract<39:32>(v8588)
  t821 = extract<31:24>(v8588)
  t822 = extract<23:16>(v8588)
  t823 = extract<15:8>(v8588)
  t824 = extract<63:56>(v8580)
  t825 = extract<55:48>(v8580)
  t826 = extract<47:40>(v8580)
  t827 = extract<39:32>(v8580)
  t828 = extract<31:24>(v8580)
  t829 = extract<23:16>(v8580)
  t830 = extract<15:8>(v8580)
  t831 = (v8620 & 0x1)
  t832 = (v8638 & extract<31:0>(v3685))
  t833 = (v8641 & v8623)
  t834 = (v8649 | 0x1)
  t835 = (v8667 & 0x1)
  t836 = (v8678 & extract<31:0>(v4560))
  t837 = (v8681 & v8670)
  t838 = (0x197df180 * v7179)
  t839 = (v8739 + 0xbdc7a4e3)
  t840 = -(v8744)
  t841 = (v8755 * v8659)
  t842 = extract<31:0>(v8709)
  t843 = (v8769 - v8744)
  t844 = (v8744 + v8764)
  t845 = (v8772 - v8764)
  t846 = (v8790 * v8689)
  t847 = (v8799 + v8781)
  t848 = extract<31:24>(v8804)
  t849 = extract<23:16>(v8804)
  t850 = extract<15:8>(v8804)
  t851 = (0xbb3f4755 * v7179)
  t852 = (v8837 + 0x1a393d49)
  t853 = -(v8844)
  t854 = (v8855 * v8659)
  t855 = (extract<31:0>(v8869) - v8844)
  t856 = (v8844 + v8864)
  t857 = (v8876 - v8864)
  t858 = (v8894 * v8689)
  t859 = (v8903 + v8885)
  t860 = extract<31:24>(v8908)
  t861 = extract<23:16>(v8908)
  t862 = extract<15:8>(v8908)
  t863 = extract<7:0>(v8908)
  t864 = (v8659 * 0x51900ff5)
  t865 = (v8924 + 0xae6ff00b)
  t866 = extract<31:24>(v8929)
  t867 = extract<23:16>(v8929)
  t868 = extract<15:8>(v8929)
  t869 = (v8659 * 0x51261e9e)
  t870 = (v8945 + 0xaed9e162)
  t871 = extract<31:24>(v8950)
  t872 = extract<23:16>(v8950)
  t873 = extract<15:8>(v8950)
  t874 = extract<7:0>(v8950)
  t875 = (0x3e4f9b16 * v8659)
  t876 = (v8976 + 0x627b573d)
  t877 = extract<31:24>(v8981)
  t878 = extract<23:16>(v8981)
  t879 = extract<15:8>(v8981)
  t880 = extract<63:56>(v9035)
  t881 = extract<55:48>(v9035)
  t882 = extract<47:40>(v9035)
  t883 = extract<31:24>(v9035)
  t884 = extract<23:16>(v9035)
  t885 = extract<15:8>(v9035)
  t886 = extract<63:56>(v9095)
  t887 = extract<55:48>(v9095)
  t888 = extract<47:40>(v9095)
  t889 = extract<39:32>(v9095)
  t890 = extract<31:24>(v9095)
  t891 = extract<23:16>(v9095)
  t892 = extract<15:8>(v9095)
  t893 = concat(v8597, v8598, v8599, v8600, v8601, v8602, v8603, v8604, v8608, v8609, v8610, v8611, v8612, v8613, v8614, v8615)
  t894 = extract<63:56>(v9356)
  t895 = extract<55:48>(v9356)
  t896 = extract<47:40>(v9356)
  t897 = extract<39:32>(v9356)
  t898 = extract<31:24>(v9356)
  t899 = extract<23:16>(v9356)
  t900 = extract<15:8>(v9356)
  t901 = extract<63:56>(v9332)
  t902 = extract<55:48>(v9332)
  t903 = extract<47:40>(v9332)
  t904 = extract<31:24>(v9332)
  t905 = extract<23:16>(v9332)
  t906 = extract<15:8>(v9332)
  t907 = extract<63:56>(v9354)
  t908 = extract<55:48>(v9354)
  t909 = extract<47:40>(v9354)
  t910 = extract<39:32>(v9354)
  t911 = extract<31:24>(v9354)
  t912 = extract<23:16>(v9354)
  t913 = extract<15:8>(v9354)
  t914 = extract<63:56>(v9340)
  t915 = extract<55:48>(v9340)
  t916 = extract<47:40>(v9340)
  t917 = extract<39:32>(v9340)
  t918 = extract<31:24>(v9340)
  t919 = extract<23:16>(v9340)
  t920 = extract<15:8>(v9340)
  t921 = extract<63:56>(v9372)
  t922 = extract<55:48>(v9372)
  t923 = extract<47:40>(v9372)
  t924 = extract<39:32>(v9372)
  t925 = extract<31:24>(v9372)
  t926 = extract<23:16>(v9372)
  t927 = extract<15:8>(v9372)
  t928 = extract<63:56>(v9370)
  t929 = extract<55:48>(v9370)
  t930 = extract<47:40>(v9370)
  t931 = extract<39:32>(v9370)
  t932 = extract<31:24>(v9370)
  t933 = extract<23:16>(v9370)
  t934 = extract<15:8>(v9370)
  t935 = (v9651 - 0x40)
  t936 = (v9651 - 0x320)
  t937 = extract<63:56>(v9590)
  t938 = extract<55:48>(v9590)
  t939 = extract<47:40>(v9590)
  t940 = extract<39:32>(v9590)
  t941 = extract<31:24>(v9590)
  t942 = extract<23:16>(v9590)
  t943 = extract<15:8>(v9590)
  t944 = extract<63:56>(v9651)
  t945 = extract<55:48>(v9651)
  t946 = extract<47:40>(v9651)
  t947 = extract<39:32>(v9651)
  t948 = extract<31:24>(v9651)
  t949 = extract<23:16>(v9651)
  t950 = extract<15:8>(v9651)
  t951 = extract<63:56>(v9588)
  t952 = extract<55:48>(v9588)
  t953 = extract<47:40>(v9588)
  t954 = extract<39:32>(v9588)
  t955 = extract<31:24>(v9588)
  t956 = extract<23:16>(v9588)
  t957 = extract<15:8>(v9588)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141744259: mov rax, qword ptr [r12]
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

    // 0x1425c42b7: xor r8, rsi
    r8 = v3821;

    // 0x1425c42be: xor rbx, r11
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

    // 0x1425c431a: xor r9, rsi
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

    // 0x1425c436b: xor r11, r9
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

    // 0x1425c4461: and edx, r15d
    rdx = t113;

    // 0x1425c4464: xor r11, r14
    r11 = t114;

    // 0x1425c4467: mov r9, r14
    r9 = v4322;

    // 0x1425c4480: sete cl
    rcx = t115;

    // 0x1425c4483: mov esi, ecx
    rsi = t116;

    // 0x1425c4495: mov r11, r8
    r11 = v4177;

    // 0x1425c4498: xor r11, rdi
    r11 = t117;

    // 0x1425c449b: imul r11, rdi
    r11 = t118;

    // 0x1425c449f: mov rax, r11
    rax = v4496;

    // 0x1425c44a2: shr rax, 0x3c
    rax = t119;

    // 0x1425c44a6: mov r14, r11
    r14 = v4496;

    // 0x1425c44ab: shr r14, cl
    r14 = t120;

    // 0x1425c44ae: mov ecx, eax
    rcx = t121;

    // 0x1425c44b0: shr r14, cl
    r14 = t122;

    // 0x1425c44b3: xor r14, r11
    r14 = t123;

    // 0x1425c44b6: imul r14, rdi
    r14 = t124;

    // 0x1425c44ba: xor r14, r9
    r14 = t125;

    // 0x1425c44cf: sete cl
    rcx = t126;

    // 0x1425c44d8: mov eax, esi
    rax = t116;

    // 0x1425c44da: and eax, ecx
    rax = t127;

    // 0x1425c44dc: and eax, edx
    rax = t128;

    // 0x1425c44de: mov r11, rax
    r11 = v4580;

    // 0x1425c44eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2976;

    // 0x1425c44ff: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2859;

    // 0x1425c4518: mov r8d, dword ptr [rbp - 0x48]
    r8 = t129;

    // 0x1425c451c: mov eax, r8d
    rax = t129;

    // 0x1425c451f: and al, dil
    rax = t130;

    // 0x1425c4522: mov r12, rdi
    r12 = v4636;

    // 0x1425c4525: mov edi, dword ptr [rbp - 0x4c]
    rdi = t131;

    // 0x1425c4528: and al, dil
    rax = t132;

    // 0x1425c452b: movzx r9d, al
    r9 = t133;

    // 0x1425c452f: mov ebx, dword ptr [rbp - 0x44]
    rbx = t134;

    // 0x1425c4532: and r9d, ebx
    r9 = t135;

    // 0x1425c4537: or r9d, r11d
    r9 = t136;

    // 0x1425c453a: or r9d, edx
    r9 = t137;

    // 0x1425c4547: mov rax, r9
    rax = v4734;

    // 0x1425c454a: mul rcx
    rax = t138;
    rdx = t139;

    // 0x1425c454d: mov r11, rax
    r11 = v4745;

    // 0x1425c4550: mov rcx, rdx
    rcx = v4746;

    // 0x1425c455d: imul rax, r9
    rax = t140;

    // 0x1425c4561: add rcx, rax
    rcx = t141;

    // 0x1425c456e: imul r15, r9
    r15 = t142;

    // 0x1425c457c: mov rax, r9
    rax = v4734;

    // 0x1425c457f: mul rdx
    rax = t143;
    rdx = t144;

    // 0x1425c4582: mov rsi, rax
    rsi = v4778;

    // 0x1425c4585: mov r14, rdx
    r14 = v4779;

    // 0x1425c4588: add r14, r15
    r14 = t145;

    // 0x1425c4595: imul r15, r9
    r15 = t146;

    // 0x1425c45a3: mov rax, r9
    rax = v4734;

    // 0x1425c45a6: mul rdx
    rax = t147;
    rdx = t148;

    // 0x1425c45a9: add rdx, r15
    rdx = t149;

    // 0x1425c45b6: add rax, r9
    rax = t150;

    // 0x1425c45b9: mov r9, rax
    r9 = v4820;

    // 0x1425c45cd: adc rax, rdx
    rax = t151;

    // 0x1425c45e1: add rax, rsi
    rax = t152;

    // 0x1425c45e4: mov r15, rax
    r15 = v4864;

    // 0x1425c45f8: adc rax, r14
    rax = t153;

    // 0x1425c460c: add rax, r11
    rax = t154;

    // 0x1425c460f: mov r11, rax
    r11 = v4908;

    // 0x1425c4623: adc rax, rcx
    rax = t155;

    // 0x1425c463e: sete dl
    rdx = t156;

    // 0x1425c4648: setne al
    rax = t157;

    // 0x1425c464b: mov r14, r12
    r14 = v4691;

    // 0x1425c464e: and edi, r14d
    rdi = t158;

    // 0x1425c4651: mov edx, r8d
    rdx = t129;

    // 0x1425c4654: and edx, ebx
    rdx = t159;

    // 0x1425c4656: and edx, edi
    rdx = t160;

    // 0x1425c4663: mov r12, qword ptr [rbp - 0x20]
    r12 = v2976;

    // 0x1425c4671: mov r8, rcx
    r8 = v5046;

    // 0x1425c467b: or rax, qword ptr [rbp - 0x38]
    rax = t161;

    // 0x1425c467f: mov r10, qword ptr [rbp - 0x58]
    r10 = v3317;

    // 0x1425c4683: or r10, rax
    r10 = t162;

    // 0x1425c4686: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2815;

    // 0x1425c469d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3010;

    // 0x1425c46ae: mov rdi, rsi
    rdi = v5086;

    // 0x1425c46be: or rdi, rax
    rdi = v5137;

    // 0x1425c46c1: or rdi, qword ptr [rbp - 0xd8]
    rdi = t163;

    // 0x1425c46cf: mov rax, r10
    rax = v5075;

    // 0x1425c46d2: or rax, rdx
    rax = t164;

    // 0x1425c46d5: or rax, rdi
    rax = t165;

    // 0x1425c46d8: or rax, r8
    rax = v5191;

    // 0x1425c46db: mov rcx, rax
    rcx = v5198;

    // 0x1425c46e8: imul rax, rcx
    rax = t166;

    // 0x1425c46f6: add rcx, rax
    rcx = t167;

    // 0x1425c46f9: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2991;

    // 0x1425c4700: imul rcx, qword ptr [r12 + 0x158]
    rcx = t168;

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
    rdx = v5445;

    // 0x1425c47fd: sub rdx, rax
    rdx = t169;

    // 0x1425c480a: add rsi, rdx
    rsi = t170;

    // 0x1425c480d: mov r12, r14
    r12 = v4989;

    // 0x1425c4810: imul rsi, r14
    rsi = v5459;

    // 0x1425c4814: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2874;

    // 0x1425c4818: add rax, rdi
    rax = t171;

    // 0x1425c481b: add rax, rsi
    rax = t172;

    // 0x1425c4839: mov rdx, rcx
    rdx = v5445;

    // 0x1425c483c: mov r14, rcx
    r14 = v5445;

    // 0x1425c483f: sub rdx, rax
    rdx = t173;

    // 0x1425c484c: add rsi, rdx
    rsi = t174;

    // 0x1425c484f: imul rsi, r12
    rsi = v5535;

    // 0x1425c4853: mov rcx, r12
    rcx = v5467;

    // 0x1425c4856: add rax, rdi
    rax = t175;

    // 0x1425c4859: add rax, rsi
    rax = t176;

    // 0x1425c4877: mov rdx, r14
    rdx = v5523;

    // 0x1425c487a: sub rdx, rax
    rdx = t177;

    // 0x1425c4887: add rsi, rdx
    rsi = t178;

    // 0x1425c488a: imul rsi, r12
    rsi = v5607;

    // 0x1425c488e: add rax, rdi
    rax = t179;

    // 0x1425c4891: add rax, rsi
    rax = t180;

    // 0x1425c48af: mov rdx, r14
    rdx = v5523;

    // 0x1425c48b2: sub rdx, rax
    rdx = t181;

    // 0x1425c48bf: add rsi, rdx
    rsi = t182;

    // 0x1425c48c2: imul rsi, r12
    rsi = v5677;

    // 0x1425c48c6: add rax, rdi
    rax = t183;

    // 0x1425c48c9: add rax, rsi
    rax = t184;

    // 0x1425c48e7: mov rdx, r14
    rdx = v5523;

    // 0x1425c48ea: sub rdx, rax
    rdx = t185;

    // 0x1425c48f7: add rsi, rdx
    rsi = t186;

    // 0x1425c48fa: imul rsi, r12
    rsi = v5747;

    // 0x1425c48fe: add rax, rdi
    rax = t187;

    // 0x1425c4901: add rax, rsi
    rax = t188;

    // 0x1425c491f: mov rdx, r14
    rdx = v5523;

    // 0x1425c4922: sub rdx, rax
    rdx = t189;

    // 0x1425c492f: add rsi, rdx
    rsi = t190;

    // 0x1425c4932: imul rsi, r12
    rsi = v5817;

    // 0x1425c4936: add rax, rdi
    rax = t191;

    // 0x1425c4939: add rax, rsi
    rax = t192;

    // 0x1425c4957: mov rdx, r14
    rdx = v5523;

    // 0x1425c495a: sub rdx, rax
    rdx = t193;

    // 0x1425c4967: add rsi, rdx
    rsi = t194;

    // 0x1425c496a: imul rsi, r12
    rsi = v5887;

    // 0x1425c496e: add rax, rdi
    rax = t195;

    // 0x1425c4971: add rax, rsi
    rax = t196;

    // 0x1425c49aa: mov rdx, r12
    rdx = v5981;

    // 0x1425c49ad: mov rax, qword ptr [rbp - 0x40]
    rax = v3027;

    // 0x1425c49b1: sub rdx, rax
    rdx = t197;

    // 0x1425c49b4: imul rdx, rcx
    rdx = v5987;

    // 0x1425c49c8: mov r9, rsi
    r9 = v5999;

    // 0x1425c49db: mov rdi, r9
    rdi = v6038;

    // 0x1425c49e2: or rdi, r8
    rdi = v6005;

    // 0x1425c4a3e: mov r8, r12
    r8 = v5981;

    // 0x1425c4a41: mov rsi, r12
    rsi = v5981;

    // 0x1425c4a47: imul r8, rcx
    r8 = v6194;

    // 0x1425c4a5c: mov r9, r14
    r9 = v5523;

    // 0x1425c4a5f: sub r9, rdi
    r9 = t198;

    // 0x1425c4a6c: add r10, r9
    r10 = t199;

    // 0x1425c4a6f: imul r10, rcx
    r10 = v6229;

    // 0x1425c4a73: mov r11, rcx
    r11 = v5547;

    // 0x1425c4a76: mov r15, qword ptr [rbp - 0x30]
    r15 = v2874;

    // 0x1425c4a7a: add rdi, r15
    rdi = t200;

    // 0x1425c4a7d: add rdi, r10
    rdi = t201;

    // 0x1425c4ab8: mov r12, qword ptr [rbp - 0x40]
    r12 = v3027;

    // 0x1425c4acb: mov rdx, rcx
    rdx = v6344;

    // 0x1425c4ae8: or rdx, r8
    rdx = v6357;

    // 0x1425c4aeb: mov rax, rcx
    rax = v6344;

    // 0x1425c4b0c: or rdx, rax
    rdx = v6459;

    // 0x1425c4b12: imul rsi, r11
    rsi = v6482;

    // 0x1425c4b26: mov rsi, r14
    rsi = v5523;

    // 0x1425c4b29: sub rsi, rax
    rsi = t202;

    // 0x1425c4b36: add rdi, rsi
    rdi = t203;

    // 0x1425c4b39: imul rdi, r11
    rdi = v6517;

    // 0x1425c4b3d: add rax, r15
    rax = t204;

    // 0x1425c4b40: add rax, rdi
    rax = t205;

    // 0x1425c4b54: sete sil
    rsi = t206;

    // 0x1425c4b5f: sbb sil, 0
    rsi = t206;

    // 0x1425c4b63: shl sil, 5
    rsi = t206;

    // 0x1425c4b67: or sil, dil
    rsi = t206;

    // 0x1425c4b85: mov rdx, r14
    rdx = v5523;

    // 0x1425c4b88: sub rdx, rax
    rdx = t207;

    // 0x1425c4b95: add rdi, rdx
    rdi = t208;

    // 0x1425c4b98: imul rdi, r11
    rdi = v6651;

    // 0x1425c4b9c: add rax, r15
    rax = t209;

    // 0x1425c4b9f: add rax, rdi
    rax = t210;

    // 0x1425c4baf: sub r14, rdx
    r14 = t211;

    // 0x1425c4bbc: add rdi, r14
    rdi = t212;

    // 0x1425c4bbf: imul rdi, r11
    rdi = v6698;

    // 0x1425c4bc3: add rdi, rdx
    rdi = t213;

    // 0x1425c4bd3: sub rdx, rdi
    rdx = t214;

    // 0x1425c4be0: add r8, rdx
    r8 = t215;

    // 0x1425c4be3: mov r11, qword ptr [rbp - 0x20]
    r11 = v2976;

    // 0x1425c4be7: imul r8, r11
    r8 = v6737;

    // 0x1425c4bf8: sub rdx, rdi
    rdx = t216;

    // 0x1425c4bfb: sub rdx, r8
    rdx = t217;

    // 0x1425c4c08: add r9, rdx
    r9 = t218;

    // 0x1425c4c0b: add rdi, r15
    rdi = t219;

    // 0x1425c4c0e: add rdi, r8
    rdi = t220;

    // 0x1425c4c11: mov r10, qword ptr [rbp - 0x60]
    r10 = v3010;

    // 0x1425c4c15: imul r9, r10
    r9 = v6778;

    // 0x1425c4c19: add rdi, r9
    rdi = t221;

    // 0x1425c4c30: mov r8, qword ptr [rbp - 0x70]
    r8 = v5294;

    // 0x1425c4c3a: mov r9, r8
    r9 = v6829;

    // 0x1425c4c4a: imul r8, r11
    r8 = v6849;

    // 0x1425c4c75: mov rbx, rcx
    rbx = v6907;

    // 0x1425c4cb3: imul r8, r10
    r8 = v6945;

    // 0x1425c4cb7: mov r11, r10
    r11 = v6802;

    // 0x1425c4ccb: mov r9, r12
    r9 = v6342;

    // 0x1425c4cce: xor r9, r8
    r9 = t222;

    // 0x1425c4cd1: imul r9, r8
    r9 = t223;

    // 0x1425c4cd5: mov rdx, r9
    rdx = v7007;

    // 0x1425c4cd8: shr rdx, 0x3c
    rdx = t224;

    // 0x1425c4cdc: mov r10, r9
    r10 = v7007;

    // 0x1425c4ce5: shr r10, cl
    r10 = t225;

    // 0x1425c4ce8: mov ecx, edx
    rcx = t226;

    // 0x1425c4cea: shr r10, cl
    r10 = t227;

    // 0x1425c4ced: xor r10, r9
    r10 = t228;

    // 0x1425c4cf0: imul r10, r8
    r10 = t229;

    // 0x1425c4cf4: xor r10, qword ptr [rbp - 0x80]
    r10 = t230;

    // 0x1425c4cff: imul rbx, r11
    rbx = v6915;

    // 0x1425c4d11: add r8, r10
    r8 = t231;

    // 0x1425c4d17: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3299;

    // 0x1425c4d1e: or rcx, qword ptr [rbp - 0x98]
    rcx = t232;

    // 0x1425c4d45: sete r9b
    r9 = t233;

    // 0x1425c4d53: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3392;

    // 0x1425c4d57: xor rdx, rdi
    rdx = t234;

    // 0x1425c4d5a: imul rdx, rdi
    rdx = t235;

    // 0x1425c4d5e: mov rax, rdx
    rax = v7143;

    // 0x1425c4d61: shr rax, 0x3c
    rax = t236;

    // 0x1425c4d65: mov r10, rdx
    r10 = v7143;

    // 0x1425c4d6b: shr r10, cl
    r10 = t237;

    // 0x1425c4d6e: mov ecx, eax
    rcx = t238;

    // 0x1425c4d70: shr r10, cl
    r10 = t239;

    // 0x1425c4d73: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4974;

    // 0x1425c4d7a: and r15d, r9d
    r15 = t240;

    // 0x1425c4d7d: xor r10, rdx
    r10 = t241;

    // 0x1425c4d80: imul r10, rdi
    r10 = t242;

    // 0x1425c4d84: xor r10, qword ptr [rbp - 0x190]
    r10 = t243;

    // 0x1425c4d8b: mov rcx, r10
    rcx = v7198;

    // 0x1425c4d95: imul r8, r15
    r8 = t244;

    // 0x1425c4da3: sub rax, r8
    rax = t245;

    // 0x1425c4da6: imul rax, qword ptr [rbp - 0x10]
    rax = v7224;

    // 0x1425c4dab: add rax, r8
    rax = t246;

    // 0x1425c4dae: sub rcx, rax
    rcx = t247;

    // 0x1425c4dbb: add r8, rcx
    r8 = t248;

    // 0x1425c4dbe: imul r8, qword ptr [rbp - 0xd0]
    r8 = t249;

    // 0x1425c4dc6: add r8, rax
    r8 = t250;

    // 0x1425c4dc9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6344;

    // 0x1425c4dd8: or rdx, rax
    rdx = v7283;

    // 0x1425c4ddf: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2991;

    // 0x1425c4df4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3812;

    // 0x1425c4dfb: add rcx, rax
    rcx = v7311;

    // 0x1425c4e0f: xor rax, rsi
    rax = v7332;

    // 0x1425c4e16: mov rdx, rax
    rdx = v7341;

    // 0x1425c4e1d: mov rdi, rax
    rdi = v7341;

    // 0x1425c4e2e: xor rdi, rax
    rdi = v7341;

    // 0x1425c4e46: sub rax, r8
    rax = t251;

    // 0x1425c4e49: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5122;

    // 0x1425c4e50: imul rax, rbx
    rax = v7394;

    // 0x1425c4e54: sub rdi, r8
    rdi = t252;

    // 0x1425c4e57: sub rdi, rax
    rdi = t253;

    // 0x1425c4e64: add rsi, rdi
    rsi = t254;

    // 0x1425c4e71: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4177;

    // 0x1425c4e78: xor rcx, rdi
    rcx = t255;

    // 0x1425c4e7b: imul rcx, rdi
    rcx = t256;

    // 0x1425c4e7f: mov rdx, rcx
    rdx = v7445;

    // 0x1425c4e82: shr rdx, 0x3c
    rdx = t257;

    // 0x1425c4e86: mov r10, rcx
    r10 = v7445;

    // 0x1425c4e89: mov r9, rcx
    r9 = v7445;

    // 0x1425c4e8c: mov cl, byte ptr [rbp - 2]
    rcx = t258;

    // 0x1425c4e8f: shr r10, cl
    r10 = t259;

    // 0x1425c4e92: mov ecx, edx
    rcx = t260;

    // 0x1425c4e94: shr r10, cl
    r10 = t261;

    // 0x1425c4e97: xor r10, r9
    r10 = t262;

    // 0x1425c4e9a: imul r10, rdi
    r10 = t263;

    // 0x1425c4e9e: xor r10, qword ptr [rbp - 0x1a8]
    r10 = t264;

    // 0x1425c4eac: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5046;

    // 0x1425c4eb7: lea rcx, [rax + rsi]
    rcx = v7404;

    // 0x1425c4ebb: add rcx, r8
    rcx = t265;

    // 0x1425c4ebe: mov rdx, r10
    rdx = v7492;

    // 0x1425c4ec1: sub rdx, r8
    rdx = t266;

    // 0x1425c4ec4: sub rdx, rax
    rdx = t267;

    // 0x1425c4ec7: sub rdx, rsi
    rdx = v7536;

    // 0x1425c4ed4: sub rax, rcx
    rax = t268;

    // 0x1425c4ed7: mov r10, qword ptr [rbp - 0x108]
    r10 = v5144;

    // 0x1425c4ede: imul rax, r10
    rax = v7554;

    // 0x1425c4ee2: sub rdx, rax
    rdx = t269;

    // 0x1425c4eef: add rsi, rdx
    rsi = t270;

    // 0x1425c4ef2: add rcx, qword ptr [rbp - 0x118]
    rcx = t271;

    // 0x1425c4ef9: add rcx, rax
    rcx = t272;

    // 0x1425c4f06: add rax, rcx
    rax = t273;

    // 0x1425c4f09: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4580;

    // 0x1425c4f10: imul rsi, r11
    rsi = t274;

    // 0x1425c4f14: add rax, rsi
    rax = t275;

    // 0x1425c4f28: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3392;

    // 0x1425c4f2c: imul rax, rsi
    rax = t276;

    // 0x1425c4f30: sub rax, r13
    rax = v7641;

    // 0x1425c4f33: imul rax, r15
    rax = t277;

    // 0x1425c4f37: add rax, r13
    rax = v7653;

    // 0x1425c4f44: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2815;

    // 0x1425c4f4e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2874;

    // 0x1425c4f52: mov rdx, r14
    rdx = v7676;

    // 0x1425c4f55: sub rdx, rax
    rdx = t278;

    // 0x1425c4f58: add rdx, rcx
    rdx = t279;

    // 0x1425c4f5b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5086;

    // 0x1425c4f5f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5010;

    // 0x1425c4f66: or r9, r13
    r9 = t280;

    // 0x1425c4f6d: mov rcx, rsi
    rcx = v7639;

    // 0x1425c4f70: sub rcx, rax
    rcx = t281;

    // 0x1425c4f73: mov rsi, rcx
    rsi = v7720;

    // 0x1425c4f76: imul rsi, r9
    rsi = t282;

    // 0x1425c4f7a: mov r9, rdi
    r9 = v7510;

    // 0x1425c4f7d: or r9, rbx
    r9 = v7402;

    // 0x1425c4f80: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7117;

    // 0x1425c4f84: sub rdi, rax
    rdi = t283;

    // 0x1425c4f87: sub rdi, rsi
    rdi = t284;

    // 0x1425c4f8a: imul rdi, r9
    rdi = v7753;

    // 0x1425c4f8e: sub rdx, rsi
    rdx = t285;

    // 0x1425c4f91: add rsi, rdi
    rsi = t286;

    // 0x1425c4f94: sub rdx, rdi
    rdx = t287;

    // 0x1425c4fa1: add rdi, rdx
    rdi = t288;

    // 0x1425c4fa4: add rax, rsi
    rax = t289;

    // 0x1425c4fa7: sub rcx, rsi
    rcx = t290;

    // 0x1425c4faa: imul rdi, r10
    rdi = v7791;

    // 0x1425c4fae: add rax, rdi
    rax = t291;

    // 0x1425c4fb1: sub rcx, rdi
    rcx = t292;

    // 0x1425c4fb4: imul rcx, r11
    rcx = t293;

    // 0x1425c4fb8: add rcx, rax
    rcx = t294;

    // 0x1425c4fcc: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5255;

    // 0x1425c4fd3: sub r14, rcx
    r14 = t295;

    // 0x1425c4fd6: add r14, rax
    r14 = t296;

    // 0x1425c4fe3: add rax, r14
    rax = t297;

    // 0x1425c4fe6: imul rax, r9
    rax = v7887;

    // 0x1425c4fea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3027;

    // 0x1425c4fee: sub rdx, rcx
    rdx = t298;

    // 0x1425c4ff1: sub rdx, rax
    rdx = t299;

    // 0x1425c4ff4: imul rdx, r10
    rdx = v7909;

    // 0x1425c4ff8: mov rbx, r10
    rbx = v7562;

    // 0x1425c4ffb: add rdx, rax
    rdx = t300;

    // 0x1425c4ffe: add rcx, rdx
    rcx = t301;

    // 0x1425c5001: neg rdx
    rdx = t302;

    // 0x1425c5004: imul rdx, r11
    rdx = t303;

    // 0x1425c5008: mov r14, r11
    r14 = v7612;

    // 0x1425c500b: add rdx, rcx
    rdx = t304;

    // 0x1425c5012: mov rax, qword ptr [rbp - 0x120]
    rax = v4908;

    // 0x1425c5019: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5281;

    // 0x1425c5027: mov rsi, rdx
    rsi = v7977;

    // 0x1425c502a: mov rax, qword ptr [rbp - 0x188]
    rax = v4931;

    // 0x1425c5035: add rsi, rax
    rsi = v7996;

    // 0x1425c5038: add rsi, qword ptr [rbp - 0x128]
    rsi = v5936;

    // 0x1425c503f: mov rax, qword ptr [rbp - 0x130]
    rax = v4864;

    // 0x1425c5046: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5307;

    // 0x1425c5057: mov r8, rdx
    r8 = v8021;

    // 0x1425c505a: mov rax, qword ptr [rbp - 0x198]
    rax = v4887;

    // 0x1425c5065: add r8, rax
    r8 = v8040;

    // 0x1425c5068: add r8, qword ptr [rbp - 0x138]
    r8 = v5951;

    // 0x1425c507e: mov r10, r15
    r10 = v7180;

    // 0x1425c5088: or r15, r13
    r15 = t305;

    // 0x1425c508b: or r15, qword ptr [rbp - 0x170]
    r15 = t306;

    // 0x1425c5092: or r15, qword ptr [rbp - 0xc8]
    r15 = v8086;

    // 0x1425c50a1: add r15, rax
    r15 = v8062;

    // 0x1425c50a4: mov rax, qword ptr [rbp - 0x140]
    rax = v4820;

    // 0x1425c50ab: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5333;

    // 0x1425c50b9: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4843;

    // 0x1425c50c4: add rdx, rax
    rdx = v8134;

    // 0x1425c50c7: add rdx, qword ptr [rbp - 0x148]
    rdx = v5966;

    // 0x1425c50ce: mov rax, qword ptr [rbp - 0x38]
    rax = v5355;

    // 0x1425c50d2: mov r11, qword ptr [rbp - 0x20]
    r11 = v7117;

    // 0x1425c50d6: sub rax, r11
    rax = v8154;

    // 0x1425c50d9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7700;

    // 0x1425c50dd: or rdi, r10
    rdi = t307;

    // 0x1425c50e0: imul rdi, rax
    rdi = t308;

    // 0x1425c50e4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5268;

    // 0x1425c50eb: sub rcx, r11
    rcx = v8179;

    // 0x1425c50ee: sub rcx, rdi
    rcx = t309;

    // 0x1425c50f1: imul rcx, r9
    rcx = v8189;

    // 0x1425c50f5: add rcx, rdi
    rcx = t310;

    // 0x1425c50f8: add r11, rcx
    r11 = v8201;

    // 0x1425c50fb: sub rax, rcx
    rax = t311;

    // 0x1425c50fe: neg rcx
    rcx = t312;

    // 0x1425c5101: imul rcx, rbx
    rcx = v8225;

    // 0x1425c5105: add r11, rcx
    r11 = t313;

    // 0x1425c5108: sub rax, rcx
    rax = t314;

    // 0x1425c510b: mov r13, r14
    r13 = v7951;

    // 0x1425c510e: imul rax, r14
    rax = t315;

    // 0x1425c5112: add rax, r11
    rax = t316;

    // 0x1425c5123: mov rax, qword ptr [rbp - 0x28]
    rax = v5381;

    // 0x1425c5131: or r9, rcx
    r9 = v8289;

    // 0x1425c513b: mov r14, qword ptr [rbp - 0x180]
    r14 = v5368;

    // 0x1425c5142: mov rbx, r14
    rbx = v8317;

    // 0x1425c5148: mov rax, qword ptr [rbp - 0x78]
    rax = v6878;

    // 0x1425c514c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6977;

    // 0x1425c5150: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7070;

    // 0x1425c5158: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3766;

    // 0x1425c515f: or rax, qword ptr [rbp - 0x1d0]
    rax = t317;

    // 0x1425c5166: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v4661;

    // 0x1425c516d: or r10d, r13d
    r10 = t318;

    // 0x1425c5170: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2815;

    // 0x1425c5183: or rax, qword ptr [rbp - 0x1d8]
    rax = t319;

    // 0x1425c518a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7618;

    // 0x1425c5195: mov rax, qword ptr [rbp - 0x68]
    rax = v7839;

    // 0x1425c519e: mov rax, qword ptr [rbp - 0x40]
    rax = v7953;

    // 0x1425c51ac: mov rax, qword ptr [rbp - 0x30]
    rax = v7976;

    // 0x1425c51b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v8020;

    // 0x1425c51dc: mov rax, qword ptr [rbp - 0x18]
    rax = v8116;

    // 0x1425c51e8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5225;

    // 0x1425c51f7: mov rax, qword ptr [rbp - 0x38]
    rax = v8259;

    // 0x1425c5203: setne al
    rax = t320;

    // 0x1425c5206: or al, dil
    rax = t320;

    // 0x1425c5209: and al, cl
    rax = t321;

    // 0x1425c520b: movzx ecx, al
    rcx = t322;

    // 0x1425c520e: or rcx, r10
    rcx = t323;

    // 0x1425c5211: mov rax, rcx
    rax = v8555;

    // 0x1425c5214: mul qword ptr [rbp - 0x28]
    rax = t324;
    rdx = t325;

    // 0x1425c5218: imul rbx, rcx
    rbx = t326;

    // 0x1425c521c: or rdx, rbx
    rdx = t327;

    // 0x1425c521f: add rax, r9
    rax = t328;

    // 0x1425c5222: adc rdx, r14
    rdx = t329;

    // 0x1425c5235: mov rax, qword ptr [rbp - 0xf0]
    rax = v2859;

    // 0x1425c523c: mov ecx, dword ptr [rbp - 0x44]
    rcx = t330;

    // 0x1425c523f: and ecx, eax
    rcx = t331;

    // 0x1425c5244: mov edi, dword ptr [rbp - 0x4c]
    rdi = t332;

    // 0x1425c5247: and edi, dword ptr [rbp - 0x48]
    rdi = t333;

    // 0x1425c524a: and edi, ecx
    rdi = t334;

    // 0x1425c524f: or edi, eax
    rdi = t335;

    // 0x1425c5251: mov eax, dword ptr [rbp - 0xe0]
    rax = t336;

    // 0x1425c5257: and eax, dword ptr [rbp - 0x60]
    rax = t337;

    // 0x1425c525a: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t338;

    // 0x1425c5260: and ebx, dword ptr [rbp - 0xe4]
    rbx = t339;

    // 0x1425c5266: and ebx, eax
    rbx = t340;

    // 0x1425c5272: mov r8, qword ptr [rbp - 0x118]
    r8 = v5242;

    // 0x1425c527c: add rax, qword ptr [rbp - 0xb0]
    rax = t341;

    // 0x1425c5297: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7180;

    // 0x1425c529e: imul edx, r10d
    rdx = t342;

    // 0x1425c52a2: add edx, ecx
    rdx = t343;

    // 0x1425c52ab: sub r9d, edx
    r9 = t344;

    // 0x1425c52ae: imul r9d, edi
    r9 = t345;

    // 0x1425c52b2: mov esi, eax
    rsi = t346;

    // 0x1425c52b4: sub esi, edx
    rsi = t347;

    // 0x1425c52b6: add edx, r9d
    rdx = t348;

    // 0x1425c52b9: sub esi, r9d
    rsi = t349;

    // 0x1425c52bc: imul esi, ebx
    rsi = t350;

    // 0x1425c52bf: add esi, edx
    rsi = t351;

    // 0x1425c52d4: imul edx, r10d
    rdx = t352;

    // 0x1425c52d8: mov rsi, r10
    rsi = v8737;

    // 0x1425c52db: add edx, ecx
    rdx = t353;

    // 0x1425c52dd: mov ecx, edx
    rcx = t353;

    // 0x1425c52df: neg ecx
    rcx = t354;

    // 0x1425c52e1: imul ecx, edi
    rcx = t355;

    // 0x1425c52e4: shr rax, 0x20
    rax = t356;

    // 0x1425c52e8: sub eax, edx
    rax = t357;

    // 0x1425c52ea: add edx, ecx
    rdx = t358;

    // 0x1425c52ec: sub eax, ecx
    rax = t359;

    // 0x1425c52ee: imul eax, ebx
    rax = t360;

    // 0x1425c52f1: add eax, edx
    rax = t361;

    // 0x1425c52fb: imul eax, edi, 0x51900ff5
    rax = t362;

    // 0x1425c5301: add eax, 0xae6ff00b
    rax = t363;

    // 0x1425c530e: imul eax, edi, 0x51261e9e
    rax = t364;

    // 0x1425c5314: add eax, 0xaed9e162
    rax = t365;

    // 0x1425c5321: mov rax, qword ptr [rbp - 0x110]
    rax = v5394;

    // 0x1425c532d: imul eax, edi
    rax = t366;

    // 0x1425c5330: add eax, 0x627b573d
    rax = t367;

    // 0x1425c533d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7052;

    // 0x1425c5344: add rcx, r8
    rcx = t368;

    // 0x1425c5351: sub rax, rcx
    rax = t369;

    // 0x1425c5354: mov rdx, rcx
    rdx = v8999;

    // 0x1425c5361: add rcx, rdx
    rcx = t370;

    // 0x1425c5364: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7700;

    // 0x1425c5368: imul rax, rdi
    rax = t371;

    // 0x1425c536c: add rcx, rax
    rcx = t372;

    // 0x1425c5381: add rax, qword ptr [rbp - 0x98]
    rax = t373;

    // 0x1425c5388: imul rax, qword ptr [rbp - 0xd0]
    rax = t374;

    // 0x1425c5390: mov r10, qword ptr [rbp - 0x58]
    r10 = v5320;

    // 0x1425c53b0: add rcx, rax
    rcx = t375;

    // 0x1425c53c5: imul rax, rsi
    rax = t376;

    // 0x1425c53d3: imul rdx, rsi
    rdx = t377;

    // 0x1425c53e1: add rcx, rdx
    rcx = t378;

    // 0x1425c53e4: imul rcx, rdi
    rcx = t379;

    // 0x1425c53e8: sub rdx, rcx
    rdx = t380;

    // 0x1425c53f5: add rsi, rdx
    rsi = t381;

    // 0x1425c53f8: imul rsi, qword ptr [rbp - 0x100]
    rsi = v9150;

    // 0x1425c5400: sub rdx, rsi
    rdx = t382;

    // 0x1425c540d: add rdi, rdx
    rdi = t383;

    // 0x1425c5418: sub rdx, rdi
    rdx = v9162;

    // 0x1425c5425: add r8, rdx
    r8 = t384;

    // 0x1425c5428: imul r8, qword ptr [rbp - 0x108]
    r8 = v9194;

    // 0x1425c5430: sub rdx, r8
    rdx = t385;

    // 0x1425c543d: add r9, rdx
    r9 = t386;

    // 0x1425c5440: imul r9, qword ptr [rbp - 0xd8]
    r9 = t387;

    // 0x1425c5448: add rax, r10
    rax = t388;

    // 0x1425c544b: add rax, rcx
    rax = t389;

    // 0x1425c544e: add rax, rsi
    rax = t390;

    // 0x1425c5451: add rax, rdi
    rax = v9244;

    // 0x1425c5454: add rax, r8
    rax = t391;

    // 0x1425c5457: add rax, r9
    rax = t392;

    // 0x1425c5464: add rcx, rax
    rcx = t393;

    // 0x1425c5467: add rcx, r13
    rcx = t394;

    // 0x1425c5471: pop rbp
    rbp = v2057;

    // 0x140428537: mov rsp, r12
    rsp = v7303;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8400;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8413;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8104;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8509;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8522;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t395;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v9326;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v9376;

    // 0x14001ac30: mov rdi, rcx
    rdi = v9320;

    // 0x14001ac3d: imul rdx, rax
    rdx = t396;

    // 0x14001ac41: mov r15, rdx
    r15 = v9594;

    // 0x14001ac44: shr r15, 0x20
    r15 = t397;

    // 0x14001ac48: mov rcx, rdx
    rcx = v9594;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t398;

    // 0x14001ac4f: shr r15, cl
    r15 = t399;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t400;

    // 0x14001ac5f: imul r15, rax
    r15 = t401;

    // 0x14001ac63: xor r15, rbx
    r15 = t402;

    // 0x14001ac70: imul rax, r15
    rax = t403;

    // 0x14001ac7e: xor r8, rax
    r8 = t404;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v9665;

    // 0x14027c200: mov rax, rcx
    rax = v9667;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t405;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t406;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint8_t*)0x7fff001fef2f = t442;
    *(uint8_t*)0x7fff001fef2e = t443;
    *(uint8_t*)0x7fff001fef2d = t444;
    *(uint8_t*)0x7fff001fef2c = t445;
    *(uint8_t*)0x7fff001fef2b = t446;
    *(uint8_t*)0x7fff001fef2a = t447;
    *(uint8_t*)0x7fff001fef29 = t448;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t449;
    *(uint8_t*)0x7fff001fef3e = t450;
    *(uint8_t*)0x7fff001fef3d = t451;
    *(uint8_t*)0x7fff001fef3c = t452;
    *(uint8_t*)0x7fff001fef3b = t453;
    *(uint8_t*)0x7fff001fef3a = t454;
    *(uint8_t*)0x7fff001fef39 = t455;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t463;
    *(uint8_t*)0x7fff001fef66 = t464;
    *(uint8_t*)0x7fff001fef65 = t465;
    *(uint8_t*)0x7fff001fef64 = t466;
    *(uint8_t*)0x7fff001fef63 = t467;
    *(uint8_t*)0x7fff001fef62 = t468;
    *(uint8_t*)0x7fff001fef61 = t469;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t470;
    *(uint8_t*)0x7fff001fef96 = t471;
    *(uint8_t*)0x7fff001fef95 = t472;
    *(uint8_t*)0x7fff001fef94 = t473;
    *(uint8_t*)0x7fff001fef93 = t474;
    *(uint8_t*)0x7fff001fef92 = t475;
    *(uint8_t*)0x7fff001fef91 = t476;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t477;
    *(uint8_t*)0x7fff001fef9e = t478;
    *(uint8_t*)0x7fff001fef9d = t479;
    *(uint8_t*)0x7fff001fef9c = t480;
    *(uint8_t*)0x7fff001fef9b = t481;
    *(uint8_t*)0x7fff001fef9a = t482;
    *(uint8_t*)0x7fff001fef99 = t483;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140427cd0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14174426a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141744275: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x993d2818530cabff05092cfa0caf253;

    // 0x14174428b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1425c3f33: push rbp
    *(uint8_t*)0x7fff001fee37 = t463;
    *(uint8_t*)0x7fff001fee36 = t464;
    *(uint8_t*)0x7fff001fee35 = t465;
    *(uint8_t*)0x7fff001fee34 = t466;
    *(uint8_t*)0x7fff001fee33 = t467;
    *(uint8_t*)0x7fff001fee32 = t468;
    *(uint8_t*)0x7fff001fee31 = t469;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425c3f63: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd5032e94f8c7de59;

    // 0x1425c3f76: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd5032e94f8c7de5a;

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
    *(uint8_t*)0x7fff001fee07 = t491;
    *(uint8_t*)0x7fff001fee06 = t492;
    *(uint8_t*)0x7fff001fee05 = t493;
    *(uint8_t*)0x7fff001fee04 = t494;
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x1425c3f9e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t498;
    *(uint8_t*)0x7fff001fedbe = t499;
    *(uint8_t*)0x7fff001fedbd = t500;
    *(uint8_t*)0x7fff001fedbc = t501;
    *(uint8_t*)0x7fff001fedbb = t502;
    *(uint8_t*)0x7fff001fedba = t503;
    *(uint8_t*)0x7fff001fedb9 = t504;
    *(uint64_t*)0x7fff001fedb8 = v2891;

    // 0x1425c3fbc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t505;
    *(uint8_t*)0x7fff001fee1e = t506;
    *(uint8_t*)0x7fff001fee1d = t507;
    *(uint8_t*)0x7fff001fee1c = t508;
    *(uint8_t*)0x7fff001fee1b = t509;
    *(uint8_t*)0x7fff001fee1a = t510;
    *(uint8_t*)0x7fff001fee19 = t511;
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x1425c3fcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4fefc1fb7d116f0e;

    // 0x1425c3fd2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2976;

    // 0x1425c3fec: cmp r12, rax
    *(bytes<0>*)<sym> = 0x13c5b250e83e9a3a;

    // 0x1425c3ff2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3010;

    // 0x1425c4025: mov ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1425c404d: mov ecx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1425c4072: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t514;
    *(uint8_t*)0x7fff001fed9e = t515;
    *(uint8_t*)0x7fff001fed9d = t516;
    *(uint8_t*)0x7fff001fed9c = t517;
    *(uint8_t*)0x7fff001fed9b = t518;
    *(uint8_t*)0x7fff001fed9a = t519;
    *(uint8_t*)0x7fff001fed99 = t520;
    *(uint64_t*)0x7fff001fed98 = v3170;

    // 0x1425c407c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x1425c408a: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t521;
    *(uint8_t*)0x7fff001fedf6 = t522;
    *(uint8_t*)0x7fff001fedf5 = t523;
    *(uint8_t*)0x7fff001fedf4 = t524;
    *(uint8_t*)0x7fff001fedf3 = t525;
    *(uint8_t*)0x7fff001fedf2 = t526;
    *(uint8_t*)0x7fff001fedf1 = t527;
    *(uint64_t*)0x7fff001fedf0 = v3027;

    // 0x1425c40ad: mov ecx, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1425c40bc: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x1425c40cf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t536;
    *(uint8_t*)0x7fff001feda6 = t537;
    *(uint8_t*)0x7fff001feda5 = t538;
    *(uint8_t*)0x7fff001feda4 = t539;
    *(uint8_t*)0x7fff001feda3 = t540;
    *(uint8_t*)0x7fff001feda2 = t541;
    *(uint8_t*)0x7fff001feda1 = t542;
    *(uint64_t*)0x7fff001feda0 = v3299;

    // 0x1425c40d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3317;

    // 0x1425c4100: mov ecx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1425c413f: mov ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1425c416a: mov ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1425c418f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t546;
    *(uint8_t*)0x7fff001fec5e = t547;
    *(uint8_t*)0x7fff001fec5d = t548;
    *(uint8_t*)0x7fff001fec5c = t549;
    *(uint8_t*)0x7fff001fec5b = t550;
    *(uint8_t*)0x7fff001fec5a = t551;
    *(uint8_t*)0x7fff001fec59 = t552;
    *(uint64_t*)0x7fff001fec58 = v3542;

    // 0x1425c4199: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t553;
    *(uint32_t*)0x7fff001fede4 = t554;

    // 0x1425c41a6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t555;
    *(uint8_t*)0x7fff001fedce = t556;
    *(uint8_t*)0x7fff001fedcd = t557;
    *(uint8_t*)0x7fff001fedcc = t558;
    *(uint8_t*)0x7fff001fedcb = t559;
    *(uint8_t*)0x7fff001fedca = t560;
    *(uint8_t*)0x7fff001fedc9 = t561;
    *(uint64_t*)0x7fff001fedc8 = v3392;

    // 0x1425c41c6: mov ecx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1425c41d5: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t563;
    *(uint8_t*)0x7fff001feca6 = t564;
    *(uint8_t*)0x7fff001feca5 = t565;
    *(uint8_t*)0x7fff001feca4 = t566;
    *(uint8_t*)0x7fff001feca3 = t567;
    *(uint8_t*)0x7fff001feca2 = t568;
    *(uint8_t*)0x7fff001feca1 = t569;
    *(uint64_t*)0x7fff001feca0 = v3515;

    // 0x1425c41eb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t570;
    *(uint8_t*)0x7fff001fec66 = t571;
    *(uint8_t*)0x7fff001fec65 = t572;
    *(uint8_t*)0x7fff001fec64 = t573;
    *(uint8_t*)0x7fff001fec63 = t574;
    *(uint8_t*)0x7fff001fec62 = t575;
    *(uint8_t*)0x7fff001fec61 = t576;
    *(uint64_t*)0x7fff001fec60 = v3667;

    // 0x1425c41f5: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = t577;
    *(uint32_t*)0x7fff001fede8 = t578;

    // 0x1425c421b: mov ecx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x1425c4239: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t580;
    *(uint8_t*)0x7fff001fec6e = t581;
    *(uint8_t*)0x7fff001fec6d = t582;
    *(uint8_t*)0x7fff001fec6c = t583;
    *(uint8_t*)0x7fff001fec6b = t584;
    *(uint8_t*)0x7fff001fec6a = t585;
    *(uint8_t*)0x7fff001fec69 = t586;
    *(uint64_t*)0x7fff001fec68 = v3766;

    // 0x1425c4243: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t587;
    *(uint32_t*)0x7fff001fedec = t588;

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
    *(bytes<0>*)<sym> = 0x6ddaa35e64c9a4a4;

    // 0x1425c42dd: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1425c42ed: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3812;

    // 0x1425c4324: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3944;

    // 0x1425c433b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd2c402615a069296;

    // 0x1425c4381: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7af860b2e8e60bf6;

    // 0x1425c4387: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1425c43b2: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xfd;
    *(uint8_t*)0x7fff001fed7e = 0xa6;
    *(uint8_t*)0x7fff001fed7d = 0xa6;
    *(uint8_t*)0x7fff001fed7c = 0xf1;
    *(uint8_t*)0x7fff001fed7b = 0x72;
    *(uint8_t*)0x7fff001fed7a = 0x71;
    *(uint8_t*)0x7fff001fed79 = 0x91;
    *(uint64_t*)0x7fff001fed78 = v2815;

    // 0x1425c43c7: mov ecx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x1425c43ef: mov ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x1425c4414: cmp r11, rax
    *(bytes<0>*)<sym> = t591;

    // 0x1425c441a: mov esi, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1425c441c: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t593;
    *(uint32_t*)0x7fff001fed48 = t592;

    // 0x1425c442c: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t594;
    *(uint8_t*)0x7fff001fec7e = t595;
    *(uint8_t*)0x7fff001fec7d = t596;
    *(uint8_t*)0x7fff001fec7c = t597;
    *(uint8_t*)0x7fff001fec7b = t598;
    *(uint8_t*)0x7fff001fec7a = t599;
    *(uint8_t*)0x7fff001fec79 = t600;
    *(uint64_t*)0x7fff001fec78 = v4177;

    // 0x1425c444f: mov ecx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1425c4461: and edx, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x1425c446a: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t603;
    *(uint8_t*)0x7fff001fec8e = t604;
    *(uint8_t*)0x7fff001fec8d = t605;
    *(uint8_t*)0x7fff001fec8c = t606;
    *(uint8_t*)0x7fff001fec8b = t607;
    *(uint8_t*)0x7fff001fec8a = t608;
    *(uint8_t*)0x7fff001fec89 = t609;
    *(uint64_t*)0x7fff001fec88 = v4322;

    // 0x1425c447d: cmp r11, rax
    *(bytes<0>*)<sym> = t610;

    // 0x1425c4483: mov esi, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1425c4485: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t612;
    *(uint32_t*)0x7fff001fed50 = t611;

    // 0x1425c44ae: mov ecx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1425c44c7: cmp r14, rax
    *(bytes<0>*)<sym> = t614;

    // 0x1425c44d2: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t615;
    *(uint32_t*)0x7fff001fed4c = t616;

    // 0x1425c44da: and eax, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x1425c44dc: and eax, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1425c44e1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t619;
    *(uint8_t*)0x7fff001fed5e = t620;
    *(uint8_t*)0x7fff001fed5d = t621;
    *(uint8_t*)0x7fff001fed5c = t622;
    *(uint8_t*)0x7fff001fed5b = t623;
    *(uint8_t*)0x7fff001fed5a = t624;
    *(uint8_t*)0x7fff001fed59 = t625;
    *(uint64_t*)0x7fff001fed58 = v4580;

    // 0x1425c4511: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4661;

    // 0x1425c4518: mov r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t578;

    // 0x1425c4525: mov edi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t554;

    // 0x1425c452b: movzx r9d, al
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x1425c452f: mov ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t588;

    // 0x1425c4532: and r9d, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x1425c4537: or r9d, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x1425c453a: or r9d, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1425c45bc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t631;
    *(uint8_t*)0x7fff001fecf6 = t632;
    *(uint8_t*)0x7fff001fecf5 = t633;
    *(uint8_t*)0x7fff001fecf4 = t634;
    *(uint8_t*)0x7fff001fecf3 = t635;
    *(uint8_t*)0x7fff001fecf2 = t636;
    *(uint8_t*)0x7fff001fecf1 = t637;
    *(uint64_t*)0x7fff001fecf0 = v4820;

    // 0x1425c45d0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t638;
    *(uint8_t*)0x7fff001fec86 = t639;
    *(uint8_t*)0x7fff001fec85 = t640;
    *(uint8_t*)0x7fff001fec84 = t641;
    *(uint8_t*)0x7fff001fec83 = t642;
    *(uint8_t*)0x7fff001fec82 = t643;
    *(uint8_t*)0x7fff001fec81 = t644;
    *(uint64_t*)0x7fff001fec80 = v4843;

    // 0x1425c45e7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t645;
    *(uint8_t*)0x7fff001fed06 = t646;
    *(uint8_t*)0x7fff001fed05 = t647;
    *(uint8_t*)0x7fff001fed04 = t648;
    *(uint8_t*)0x7fff001fed03 = t649;
    *(uint8_t*)0x7fff001fed02 = t650;
    *(uint8_t*)0x7fff001fed01 = t651;
    *(uint64_t*)0x7fff001fed00 = v4864;

    // 0x1425c45fb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t652;
    *(uint8_t*)0x7fff001fec9e = t653;
    *(uint8_t*)0x7fff001fec9d = t654;
    *(uint8_t*)0x7fff001fec9c = t655;
    *(uint8_t*)0x7fff001fec9b = t656;
    *(uint8_t*)0x7fff001fec9a = t657;
    *(uint8_t*)0x7fff001fec99 = t658;
    *(uint64_t*)0x7fff001fec98 = v4887;

    // 0x1425c4612: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t659;
    *(uint8_t*)0x7fff001fed16 = t660;
    *(uint8_t*)0x7fff001fed15 = t661;
    *(uint8_t*)0x7fff001fed14 = t662;
    *(uint8_t*)0x7fff001fed13 = t663;
    *(uint8_t*)0x7fff001fed12 = t664;
    *(uint8_t*)0x7fff001fed11 = t665;
    *(uint64_t*)0x7fff001fed10 = v4908;

    // 0x1425c4626: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t666;
    *(uint8_t*)0x7fff001fecae = t667;
    *(uint8_t*)0x7fff001fecad = t668;
    *(uint8_t*)0x7fff001fecac = t669;
    *(uint8_t*)0x7fff001fecab = t670;
    *(uint8_t*)0x7fff001fecaa = t671;
    *(uint8_t*)0x7fff001feca9 = t672;
    *(uint64_t*)0x7fff001feca8 = v4931;

    // 0x1425c463b: cmp r13, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x1425c4641: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4974;

    // 0x1425c464e: and edi, r14d
    *(bytes<0>*)<sym> = t674;

    // 0x1425c4654: and edx, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x1425c4656: and edx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1425c4658: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t677;
    *(uint8_t*)0x7fff001fed66 = t678;
    *(uint8_t*)0x7fff001fed65 = t679;
    *(uint8_t*)0x7fff001fed64 = t680;
    *(uint8_t*)0x7fff001fed63 = t681;
    *(uint8_t*)0x7fff001fed62 = t682;
    *(uint8_t*)0x7fff001fed61 = t683;
    *(uint64_t*)0x7fff001fed60 = v5010;

    // 0x1425c4674: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5046;

    // 0x1425c4693: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5086;

    // 0x1425c46a7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5122;

    // 0x1425c46b7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5144;

    // 0x1425c46c8: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t684;
    *(uint8_t*)0x7fff001fecc6 = t685;
    *(uint8_t*)0x7fff001fecc5 = t686;
    *(uint8_t*)0x7fff001fecc4 = t687;
    *(uint8_t*)0x7fff001fecc3 = t688;
    *(uint8_t*)0x7fff001fecc2 = t689;
    *(uint8_t*)0x7fff001fecc1 = t690;
    *(uint64_t*)0x7fff001fecc0 = v5164;

    // 0x1425c4709: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t691;
    *(uint8_t*)0x7fff001fec96 = t692;
    *(uint8_t*)0x7fff001fec95 = t693;
    *(uint8_t*)0x7fff001fec94 = t694;
    *(uint8_t*)0x7fff001fec93 = t695;
    *(uint8_t*)0x7fff001fec92 = t696;
    *(uint8_t*)0x7fff001fec91 = t697;
    *(uint64_t*)0x7fff001fec90 = v5225;

    // 0x1425c471d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x25;
    *(uint8_t*)0x7fff001fed1e = 0xca;
    *(uint8_t*)0x7fff001fed1d = 0x7;
    *(uint8_t*)0x7fff001fed1c = 0xac;
    *(uint8_t*)0x7fff001fed1b = 0x76;
    *(uint8_t*)0x7fff001fed1a = 0xc6;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v5242;

    // 0x1425c4729: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t698;
    *(uint8_t*)0x7fff001fece6 = t699;
    *(uint8_t*)0x7fff001fece5 = t700;
    *(uint8_t*)0x7fff001fece4 = t701;
    *(uint8_t*)0x7fff001fece3 = t702;
    *(uint8_t*)0x7fff001fece2 = t703;
    *(uint8_t*)0x7fff001fece1 = t704;
    *(uint64_t*)0x7fff001fece0 = v5255;

    // 0x1425c4735: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v5268;

    // 0x1425c4741: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5281;

    // 0x1425c4750: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5294;

    // 0x1425c475c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5307;

    // 0x1425c476b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v5320;

    // 0x1425c4777: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5333;

    // 0x1425c4786: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1425c4794: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t705;
    *(uint8_t*)0x7fff001fedfe = t706;
    *(uint8_t*)0x7fff001fedfd = t707;
    *(uint8_t*)0x7fff001fedfc = t708;
    *(uint8_t*)0x7fff001fedfb = t709;
    *(uint8_t*)0x7fff001fedfa = t710;
    *(uint8_t*)0x7fff001fedf9 = t711;
    *(uint64_t*)0x7fff001fedf8 = v5355;

    // 0x1425c47a0: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5368;

    // 0x1425c47af: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5381;

    // 0x1425c47bb: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0x50;
    *(uint8_t*)0x7fff001fed25 = 0x92;
    *(uint8_t*)0x7fff001fed24 = 0xcf;
    *(uint8_t*)0x7fff001fed23 = 0xa0;
    *(uint8_t*)0x7fff001fed22 = 0xca;
    *(uint8_t*)0x7fff001fed21 = 0xf2;
    *(uint64_t*)0x7fff001fed20 = v5394;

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
    *(uint64_t*)0x7fff001fed08 = v5936;

    // 0x1425c4991: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5951;

    // 0x1425c499c: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5966;

    // 0x1425c49d1: cmp r8d, 0x1a
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c4a06: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xdaea8c;

    // 0x1425c4a16: cmp r9d, 0xeff0c4
    *(bytes<0>*)<sym> = 0xff251574;

    // 0x1425c4a94: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1425c4a9a: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c4ace: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6344;

    // 0x1425c4ada: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1425c4af2: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c4b52: test dl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c4b5c: cmp dl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c4c61: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x2e;
    *(uint8_t*)0x7fff001fedbe = 0x73;
    *(uint8_t*)0x7fff001fedbd = 0x4b;
    *(uint8_t*)0x7fff001fedbc = 0xb4;
    *(uint8_t*)0x7fff001fedbb = 0xd7;
    *(uint8_t*)0x7fff001fedba = 0xa8;
    *(uint8_t*)0x7fff001fedb9 = 0x67;
    *(uint64_t*)0x7fff001fedb8 = v6878;

    // 0x1425c4cbd: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x1;
    *(uint8_t*)0x7fff001fedc1 = 0xab;
    *(uint64_t*)0x7fff001fedc0 = v6977;

    // 0x1425c4ce8: mov ecx, edx
    *(bytes<0>*)<sym> = t712;

    // 0x1425c4cf8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t713;
    *(uint8_t*)0x7fff001fedae = t714;
    *(uint8_t*)0x7fff001fedad = t715;
    *(uint8_t*)0x7fff001fedac = t716;
    *(uint8_t*)0x7fff001fedab = t717;
    *(uint8_t*)0x7fff001fedaa = t718;
    *(uint8_t*)0x7fff001feda9 = t719;
    *(uint64_t*)0x7fff001feda8 = v7052;

    // 0x1425c4d03: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xd1;
    *(uint8_t*)0x7fff001fedb6 = 0x8d;
    *(uint8_t*)0x7fff001fedb5 = 0x34;
    *(uint8_t*)0x7fff001fedb4 = 0x4a;
    *(uint8_t*)0x7fff001fedb3 = 0x28;
    *(uint8_t*)0x7fff001fedb2 = 0x77;
    *(uint8_t*)0x7fff001fedb1 = 0x88;
    *(uint64_t*)0x7fff001fedb0 = v7070;

    // 0x1425c4d41: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7117;

    // 0x1425c4d6e: mov ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1425c4d7a: and r15d, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x1425c4d8e: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t722;
    *(uint8_t*)0x7fff001fed9e = t723;
    *(uint8_t*)0x7fff001fed9d = t724;
    *(uint8_t*)0x7fff001fed9c = t725;
    *(uint8_t*)0x7fff001fed9b = t726;
    *(uint8_t*)0x7fff001fed9a = t727;
    *(uint8_t*)0x7fff001fed99 = t728;
    *(uint64_t*)0x7fff001fed98 = v7198;

    // 0x1425c4ddb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7285;

    // 0x1425c4dfe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7313;

    // 0x1425c4e92: mov ecx, edx
    *(bytes<0>*)<sym> = t729;

    // 0x1425c4ea5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t730;
    *(uint8_t*)0x7fff001fed86 = t731;
    *(uint8_t*)0x7fff001fed85 = t732;
    *(uint8_t*)0x7fff001fed84 = t733;
    *(uint8_t*)0x7fff001fed83 = t734;
    *(uint8_t*)0x7fff001fed82 = t735;
    *(uint8_t*)0x7fff001fed81 = t736;
    *(uint64_t*)0x7fff001fed80 = v7492;

    // 0x1425c4f17: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t737;
    *(uint8_t*)0x7fff001fed8e = t738;
    *(uint8_t*)0x7fff001fed8d = t739;
    *(uint8_t*)0x7fff001fed8c = t740;
    *(uint8_t*)0x7fff001fed8b = t741;
    *(uint8_t*)0x7fff001fed8a = t742;
    *(uint8_t*)0x7fff001fed89 = t743;
    *(uint64_t*)0x7fff001fed88 = v7618;

    // 0x1425c4f69: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t744;
    *(uint8_t*)0x7fff001fee26 = t745;
    *(uint8_t*)0x7fff001fee25 = t746;
    *(uint8_t*)0x7fff001fee24 = t747;
    *(uint8_t*)0x7fff001fee23 = t748;
    *(uint8_t*)0x7fff001fee22 = t749;
    *(uint8_t*)0x7fff001fee21 = t750;
    *(uint64_t*)0x7fff001fee20 = v7700;

    // 0x1425c4fbb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t751;
    *(uint8_t*)0x7fff001fedce = t752;
    *(uint8_t*)0x7fff001fedcd = t753;
    *(uint8_t*)0x7fff001fedcc = t754;
    *(uint8_t*)0x7fff001fedcb = t755;
    *(uint8_t*)0x7fff001fedca = t756;
    *(uint8_t*)0x7fff001fedc9 = t757;
    *(uint64_t*)0x7fff001fedc8 = v7839;

    // 0x1425c500e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t758;
    *(uint8_t*)0x7fff001fedf6 = t759;
    *(uint8_t*)0x7fff001fedf5 = t760;
    *(uint8_t*)0x7fff001fedf4 = t761;
    *(uint8_t*)0x7fff001fedf3 = t762;
    *(uint8_t*)0x7fff001fedf2 = t763;
    *(uint8_t*)0x7fff001fedf1 = t764;
    *(uint64_t*)0x7fff001fedf0 = v7953;

    // 0x1425c5023: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7976;

    // 0x1425c5050: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8020;

    // 0x1425c5081: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t765;
    *(uint8_t*)0x7fff001fed76 = t766;
    *(uint8_t*)0x7fff001fed75 = t767;
    *(uint8_t*)0x7fff001fed74 = t768;
    *(uint8_t*)0x7fff001fed73 = t769;
    *(uint8_t*)0x7fff001fed72 = t770;
    *(uint8_t*)0x7fff001fed71 = t771;
    *(uint64_t*)0x7fff001fed70 = v7180;

    // 0x1425c50b5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8116;

    // 0x1425c5115: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t772;
    *(uint8_t*)0x7fff001fedfe = t773;
    *(uint8_t*)0x7fff001fedfd = t774;
    *(uint8_t*)0x7fff001fedfc = t775;
    *(uint8_t*)0x7fff001fedfb = t776;
    *(uint8_t*)0x7fff001fedfa = t777;
    *(uint8_t*)0x7fff001fedf9 = t778;
    *(uint64_t*)0x7fff001fedf8 = v8259;

    // 0x1425c5137: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x5f;
    *(uint8_t*)0x7fff001fee0a = 0x35;
    *(uint8_t*)0x7fff001fee09 = 0xd;
    *(uint64_t*)0x7fff001fee08 = v8298;

    // 0x1425c5154: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v8331;

    // 0x1425c516d: or r10d, r13d
    *(bytes<0>*)<sym> = t779;

    // 0x1425c5191: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t780;
    *(uint8_t*)0x7fff001fee46 = t781;
    *(uint8_t*)0x7fff001fee45 = t782;
    *(uint8_t*)0x7fff001fee44 = t783;
    *(uint8_t*)0x7fff001fee43 = t784;
    *(uint8_t*)0x7fff001fee42 = t785;
    *(uint8_t*)0x7fff001fee41 = t786;
    *(uint64_t*)0x7fff001fee40 = v8387;

    // 0x1425c5199: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t787;
    *(uint8_t*)0x7fff001fee4e = t788;
    *(uint8_t*)0x7fff001fee4d = t789;
    *(uint8_t*)0x7fff001fee4c = t790;
    *(uint8_t*)0x7fff001fee4b = t791;
    *(uint8_t*)0x7fff001fee4a = t792;
    *(uint8_t*)0x7fff001fee49 = t793;
    *(uint64_t*)0x7fff001fee48 = v8400;

    // 0x1425c51a2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t794;
    *(uint8_t*)0x7fff001fee76 = t795;
    *(uint8_t*)0x7fff001fee75 = t796;
    *(uint8_t*)0x7fff001fee74 = t797;
    *(uint8_t*)0x7fff001fee73 = t798;
    *(uint8_t*)0x7fff001fee72 = t799;
    *(uint8_t*)0x7fff001fee71 = t800;
    *(uint64_t*)0x7fff001fee70 = v8413;

    // 0x1425c51a7: mov qword ptr [r12 + 0x70], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8008;

    // 0x1425c51b0: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8437;

    // 0x1425c51bc: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8450;

    // 0x1425c51c4: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8052;

    // 0x1425c51cc: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8104;

    // 0x1425c51d4: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8146;

    // 0x1425c51e0: mov qword ptr [r12 + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8496;

    // 0x1425c51ef: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t801;
    *(uint8_t*)0x7fff001fef9e = t802;
    *(uint8_t*)0x7fff001fef9d = t803;
    *(uint8_t*)0x7fff001fef9c = t804;
    *(uint8_t*)0x7fff001fef9b = t805;
    *(uint8_t*)0x7fff001fef9a = t806;
    *(uint8_t*)0x7fff001fef99 = t807;
    *(uint64_t*)0x7fff001fef98 = v8509;

    // 0x1425c51fb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t808;
    *(uint8_t*)0x7fff001fefb6 = t809;
    *(uint8_t*)0x7fff001fefb5 = t810;
    *(uint8_t*)0x7fff001fefb4 = t811;
    *(uint8_t*)0x7fff001fefb3 = t812;
    *(uint8_t*)0x7fff001fefb2 = t813;
    *(uint8_t*)0x7fff001fefb1 = t814;
    *(uint64_t*)0x7fff001fefb0 = v8522;

    // 0x1425c520b: movzx ecx, al
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x1425c5225: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t817;
    *(uint8_t*)0x7fff001fefc6 = t818;
    *(uint8_t*)0x7fff001fefc5 = t819;
    *(uint8_t*)0x7fff001fefc4 = t820;
    *(uint8_t*)0x7fff001fefc3 = t821;
    *(uint8_t*)0x7fff001fefc2 = t822;
    *(uint8_t*)0x7fff001fefc1 = t823;
    *(uint64_t*)0x7fff001fefc0 = v8588;

    // 0x1425c522d: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t824;
    *(uint8_t*)0x7fff001fefbe = t825;
    *(uint8_t*)0x7fff001fefbd = t826;
    *(uint8_t*)0x7fff001fefbc = t827;
    *(uint8_t*)0x7fff001fefbb = t828;
    *(uint8_t*)0x7fff001fefba = t829;
    *(uint8_t*)0x7fff001fefb9 = t830;
    *(uint64_t*)0x7fff001fefb8 = v8580;

    // 0x1425c523c: mov ecx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t588;

    // 0x1425c523f: and ecx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x1425c5244: mov edi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t554;

    // 0x1425c5247: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t832;

    // 0x1425c524a: and edi, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x1425c524f: or edi, eax
    *(bytes<0>*)<sym> = t834;

    // 0x1425c5251: mov eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t611;

    // 0x1425c5257: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t835;

    // 0x1425c525a: mov ebx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t592;

    // 0x1425c5260: and ebx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t836;

    // 0x1425c5266: and ebx, eax
    *(bytes<0>*)<sym> = t837;

    // 0x1425c529e: imul edx, r10d
    *(bytes<0>*)<sym> = t838;

    // 0x1425c52a2: add edx, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x1425c52ab: sub r9d, edx
    *(bytes<0>*)<sym> = t840;

    // 0x1425c52ae: imul r9d, edi
    *(bytes<0>*)<sym> = t841;

    // 0x1425c52b2: mov esi, eax
    *(bytes<0>*)<sym> = t842;

    // 0x1425c52b4: sub esi, edx
    *(bytes<0>*)<sym> = t843;

    // 0x1425c52b6: add edx, r9d
    *(bytes<0>*)<sym> = t844;

    // 0x1425c52b9: sub esi, r9d
    *(bytes<0>*)<sym> = t845;

    // 0x1425c52bc: imul esi, ebx
    *(bytes<0>*)<sym> = t846;

    // 0x1425c52bf: add esi, edx
    *(bytes<0>*)<sym> = t847;

    // 0x1425c52c1: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t848;
    *(uint8_t*)0x7fff001fefda = t849;
    *(uint8_t*)0x7fff001fefd9 = t850;
    *(uint32_t*)0x7fff001fefd8 = v8804;

    // 0x1425c52d4: imul edx, r10d
    *(bytes<0>*)<sym> = t851;

    // 0x1425c52db: add edx, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x1425c52df: neg ecx
    *(bytes<0>*)<sym> = t853;

    // 0x1425c52e1: imul ecx, edi
    *(bytes<0>*)<sym> = t854;

    // 0x1425c52e8: sub eax, edx
    *(bytes<0>*)<sym> = t855;

    // 0x1425c52ea: add edx, ecx
    *(bytes<0>*)<sym> = t856;

    // 0x1425c52ec: sub eax, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x1425c52ee: imul eax, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x1425c52f1: add eax, edx
    *(bytes<0>*)<sym> = t859;

    // 0x1425c52f3: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t860;
    *(uint8_t*)0x7fff001fefde = t861;
    *(uint8_t*)0x7fff001fefdd = t862;
    *(uint8_t*)0x7fff001fefdc = t863;
    *(uint32_t*)0x7fff001fefdc = v8908;

    // 0x1425c52fb: imul eax, edi, 0x51900ff5
    *(bytes<0>*)<sym> = t864;

    // 0x1425c5301: add eax, 0xae6ff00b
    *(bytes<0>*)<sym> = t865;

    // 0x1425c5306: mov dword ptr [r12 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t866;
    *(uint8_t*)0x7fff001fefe2 = t867;
    *(uint8_t*)0x7fff001fefe1 = t868;
    *(uint32_t*)0x7fff001fefe0 = v8929;

    // 0x1425c530e: imul eax, edi, 0x51261e9e
    *(bytes<0>*)<sym> = t869;

    // 0x1425c5314: add eax, 0xaed9e162
    *(bytes<0>*)<sym> = t870;

    // 0x1425c5319: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t871;
    *(uint8_t*)0x7fff001fefe6 = t872;
    *(uint8_t*)0x7fff001fefe5 = t873;
    *(uint8_t*)0x7fff001fefe4 = t874;
    *(uint32_t*)0x7fff001fefe4 = v8950;

    // 0x1425c532d: imul eax, edi
    *(bytes<0>*)<sym> = t875;

    // 0x1425c5330: add eax, 0x627b573d
    *(bytes<0>*)<sym> = t876;

    // 0x1425c5335: mov dword ptr [r12 + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = t877;
    *(uint8_t*)0x7fff001fefea = t878;
    *(uint8_t*)0x7fff001fefe9 = t879;
    *(uint32_t*)0x7fff001fefe8 = v8981;

    // 0x1425c536f: mov qword ptr [r12 + 0x1ac], rcx
    *(uint8_t*)0x7fff001feff3 = t880;
    *(uint8_t*)0x7fff001feff2 = t881;
    *(uint8_t*)0x7fff001feff1 = t882;
    *(uint8_t*)0x7fff001fefef = t883;
    *(uint8_t*)0x7fff001fefee = t884;
    *(uint8_t*)0x7fff001fefed = t885;
    *(uint64_t*)0x7fff001fefec = v9035;

    // 0x1425c53a4: mov dword ptr [r12 + 0x1b4], 0
    *(uint32_t*)0x7fff001feff4 = 0x0;

    // 0x1425c53b3: mov qword ptr [r12 + 0x1b8], rcx
    *(uint8_t*)0x7fff001fefff = t886;
    *(uint8_t*)0x7fff001feffe = t887;
    *(uint8_t*)0x7fff001feffd = t888;
    *(uint8_t*)0x7fff001feffc = t889;
    *(uint8_t*)0x7fff001feffb = t890;
    *(uint8_t*)0x7fff001feffa = t891;
    *(uint8_t*)0x7fff001feff9 = t892;
    *(uint64_t*)0x7fff001feff8 = v9095;

    // 0x14042853a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x14042853f;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t893;

    // 0x140428547: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x14042854b;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t894;
    *(uint8_t*)0x7fff001feff6 = t895;
    *(uint8_t*)0x7fff001feff5 = t896;
    *(uint8_t*)0x7fff001feff4 = t897;
    *(uint8_t*)0x7fff001feff3 = t898;
    *(uint8_t*)0x7fff001feff2 = t899;
    *(uint8_t*)0x7fff001feff1 = t900;
    *(uint64_t*)0x7fff001feff0 = v9356;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t901;
    *(uint8_t*)0x7fff001fefee = t902;
    *(uint8_t*)0x7fff001fefed = t903;
    *(uint8_t*)0x7fff001fefeb = t904;
    *(uint8_t*)0x7fff001fefea = t905;
    *(uint8_t*)0x7fff001fefe9 = t906;
    *(uint64_t*)0x7fff001fefe8 = v9332;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t907;
    *(uint8_t*)0x7fff001fefe6 = t908;
    *(uint8_t*)0x7fff001fefe5 = t909;
    *(uint8_t*)0x7fff001fefe4 = t910;
    *(uint8_t*)0x7fff001fefe3 = t911;
    *(uint8_t*)0x7fff001fefe2 = t912;
    *(uint8_t*)0x7fff001fefe1 = t913;
    *(uint64_t*)0x7fff001fefe0 = v9354;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9330;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t914;
    *(uint8_t*)0x7fff001fefd6 = t915;
    *(uint8_t*)0x7fff001fefd5 = t916;
    *(uint8_t*)0x7fff001fefd4 = t917;
    *(uint8_t*)0x7fff001fefd3 = t918;
    *(uint8_t*)0x7fff001fefd2 = t919;
    *(uint8_t*)0x7fff001fefd1 = t920;
    *(uint64_t*)0x7fff001fefd0 = v9340;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t921;
    *(uint8_t*)0x7fff001fefce = t922;
    *(uint8_t*)0x7fff001fefcd = t923;
    *(uint8_t*)0x7fff001fefcc = t924;
    *(uint8_t*)0x7fff001fefcb = t925;
    *(uint8_t*)0x7fff001fefca = t926;
    *(uint8_t*)0x7fff001fefc9 = t927;
    *(uint64_t*)0x7fff001fefc8 = v9372;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t928;
    *(uint8_t*)0x7fff001fefc6 = t929;
    *(uint8_t*)0x7fff001fefc5 = t930;
    *(uint8_t*)0x7fff001fefc4 = t931;
    *(uint8_t*)0x7fff001fefc3 = t932;
    *(uint8_t*)0x7fff001fefc2 = t933;
    *(uint8_t*)0x7fff001fefc1 = t934;
    *(uint64_t*)0x7fff001fefc0 = v9370;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t935;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t936;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t937;
    *(uint8_t*)0x7fff001fee96 = t938;
    *(uint8_t*)0x7fff001fee95 = t939;
    *(uint8_t*)0x7fff001fee94 = t940;
    *(uint8_t*)0x7fff001fee93 = t941;
    *(uint8_t*)0x7fff001fee92 = t942;
    *(uint8_t*)0x7fff001fee91 = t943;
    *(uint64_t*)0x7fff001fee90 = v9590;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v9692;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t944;
    *(uint8_t*)0x7fff001fee7e = t945;
    *(uint8_t*)0x7fff001fee7d = t946;
    *(uint8_t*)0x7fff001fee7c = t947;
    *(uint8_t*)0x7fff001fee7b = t948;
    *(uint8_t*)0x7fff001fee7a = t949;
    *(uint8_t*)0x7fff001fee79 = t950;
    *(uint64_t*)0x7fff001fee78 = v9651;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9694;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v9667;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v9688;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t951;
    *(uint8_t*)0x7fff001fee26 = t952;
    *(uint8_t*)0x7fff001fee25 = t953;
    *(uint8_t*)0x7fff001fee24 = t954;
    *(uint8_t*)0x7fff001fee23 = t955;
    *(uint8_t*)0x7fff001fee22 = t956;
    *(uint8_t*)0x7fff001fee21 = t957;
    *(uint64_t*)0x7fff001fee20 = v9588;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
