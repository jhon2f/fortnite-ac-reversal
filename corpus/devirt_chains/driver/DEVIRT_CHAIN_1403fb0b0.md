# Devirtualized pseudocode — chain driver_1403fb0b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fb0b0` |
| seed | `0x9d4a172e371d0255` |
| insns_emulated | `3733` |
| expected_insns | `1124` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x39b08bdf0a35180e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1092 |
| raw mem_writes | 6277 |
| stmts after lifting | 2413 |
| constant-only writes before fold | 1039 |
| constant-only writes after fold  | 1039 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 481 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x88aed142eb8b76ae
   rcx = 0xd8027fa7652b6052
   rdx = 0x39b08bdf0a35045e
   r12 = 0x6390c70af9556af1
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x39b08bdf0a351810
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2838)
    t2 = (v2843 ^ v2841)
    t3 = (v2845 * v2841)
    t4 = (v2856 >> 0x3c)
    t5 = (v2865 >> 0x20)
    t6 = (v2867 >> (zext<64>(extract<7:0>(v2858)) & 0x3f))
    t7 = (v2874 ^ v2852)
    t8 = (v2889 * v2841)
    t9 = (v2902 ^ v2900)
   t10 = (v2904 * v2900)
   t11 = (v2915 >> 0x3c)
   t12 = (v2924 >> 0x20)
   t13 = (v2926 >> (zext<64>(extract<7:0>(v2917)) & 0x3f))
   t14 = (v2933 ^ v2911)
   t15 = (v2940 * v2900)
   t16 = (v2947 ^ v2896)
   t17 = (v2958 ^ v2951)
   t18 = (v2969 ^ v2967)
   t19 = (v2971 * v2967)
   t20 = (v2982 >> 0x3c)
   t21 = (v2991 >> 0x20)
   t22 = (v2993 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
   t23 = (v3000 ^ v2978)
   t24 = (v3007 * v2967)
   t25 = (v3014 ^ v2896)
   t26 = (v3025 ^ v3018)
   t27 = (v3027 | v2960)
   t28 = concat(0x0, ((v3046 == 1) ? 0x1 : 0x0))
   t29 = (v3052 ^ v3050)
   t30 = (v3054 * v3050)
   t31 = (v3065 >> 0x3c)
   t32 = (v3074 >> 0x20)
   t33 = (v3076 >> (zext<64>(extract<7:0>(v3067)) & 0x3f))
   t34 = (v3083 ^ v3061)
   t35 = (v3090 * v3050)
   t36 = (v3097 ^ v2896)
   t37 = concat(0x0, ((v3116 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3122)
   t39 = (v2881 * v3123)
   t40 = (v3130 + v2782)
   t41 = (v3189 + 0xffffffffffffff80)
   t42 = (v3199 - v3191)
   t43 = (v3250 + v3257)
   t44 = -(v3270)
   t45 = (v3283 + v2782)
   t46 = (v3291 + 0xffffffffffffff80)
   t47 = (v3307 + v3299)
   t48 = (v3317 - v3191)
   t49 = (v3319 + v3250)
   t50 = zext<?>(v3348)
   t51 = (v3309 * v3349)
   t52 = (v3371 + v3367)
   t53 = (v3327 - v3209)
   t54 = (v3373 + v3381)
   t55 = (v3201 - v3209)
   t56 = (v3209 + v3191)
   t57 = (v3473 * v3123)
   t58 = (v3494 - v3481)
   t59 = (v3510 + v3502)
   t60 = (v3535 - v3481)
   t61 = (v3543 - v3522)
   t62 = (v3559 + v3551)
   t63 = (v3586 + v3481)
   t64 = (v3578 - v3481)
   t65 = (v3588 + v3522)
   t66 = (v3596 - v3522)
   t67 = (v3662 + v3654)
   t68 = (v2839 ^ v3872)
   t69 = (v3874 * v3872)
   t70 = (v3885 >> 0x3c)
   t71 = (v3894 >> 0x20)
   t72 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t73 = (v3903 ^ v3881)
   t74 = (v3910 * v3872)
   t75 = (v3917 ^ v2896)
   t76 = (v3932 ^ v3930)
   t77 = (v3934 * v3930)
   t78 = (v3945 >> 0x3c)
   t79 = (v3954 >> 0x20)
   t80 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t81 = (v3970 + v3921)
   t82 = (v3963 ^ v3941)
   t83 = (v3980 * v3930)
   t84 = (v3993 ^ v3991)
   t85 = (v3995 * v3991)
   t86 = (v4006 >> 0x3c)
   t87 = (v4015 >> 0x20)
   t88 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t89 = (v4024 ^ v4002)
   t90 = (v4031 * v3991)
   t91 = (v4038 ^ v3987)
   t92 = (v4049 ^ v4042)
   t93 = (v4060 ^ v4058)
   t94 = (v4062 * v4058)
   t95 = (v4073 >> 0x3c)
   t96 = (v4082 >> 0x20)
   t97 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t98 = (v4091 ^ v4069)
   t99 = (v4098 * v4058)
  t100 = (v4105 ^ v3987)
  t101 = (v4116 ^ v4109)
  t102 = (v3972 * v3123)
  t103 = (v4118 | v4051)
  t104 = concat(0x0, ((v4173 == 1) ? 0x1 : 0x0))
  t105 = (v4179 ^ v4177)
  t106 = (v4181 * v4177)
  t107 = (v4192 >> 0x3c)
  t108 = (v4201 >> 0x20)
  t109 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
  t110 = (v4210 ^ v4188)
  t111 = (v4217 * v4177)
  t112 = (v4224 ^ v3987)
  t113 = concat(0x0, ((v4243 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4331)
  t115 = (v4354 ^ v4352)
  t116 = (v4356 * v4352)
  t117 = (v4367 >> 0x3c)
  t118 = (v4376 >> 0x20)
  t119 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
  t120 = (v4385 ^ v4363)
  t121 = (v4392 * v4352)
  t122 = (v4399 ^ v3987)
  t123 = (v4403 - v4157)
  t124 = (v4418 + v4410)
  t125 = (v4420 * v4339)
  t126 = (v4428 + v4157)
  t127 = (v4444 ^ v4440)
  t128 = (v4446 * v4440)
  t129 = (v4457 >> 0x3c)
  t130 = (v4466 >> 0x20)
  t131 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
  t132 = (v4475 ^ v4453)
  t133 = (v4284 ^ v4489)
  t134 = (v4491 * v4489)
  t135 = (v4502 >> 0x3c)
  t136 = (v4511 >> 0x20)
  t137 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
  t138 = (v4482 * v4440)
  t139 = (v4520 ^ v4498)
  t140 = (v4531 * v4489)
  t141 = (v4538 ^ v4527)
  t142 = (v4551 ^ v4549)
  t143 = (v4553 * v4549)
  t144 = (v4564 >> 0x3c)
  t145 = (v4573 >> 0x20)
  t146 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
  t147 = (v4589 ^ v4542)
  t148 = (v4582 ^ v4560)
  t149 = (v4611 * v4549)
  t150 = (v4618 ^ v4527)
  t151 = (v4629 ^ v4622)
  t152 = (v4653 ^ v4651)
  t153 = (v4668 * v4651)
  t154 = (v4679 >> 0x3c)
  t155 = (v4688 >> 0x20)
  t156 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
  t157 = (v4697 ^ v4675)
  t158 = (v4704 * v4651)
  t159 = (v4711 ^ v4527)
  t160 = (v4722 ^ v4715)
  t161 = (v4781 - v4432)
  t162 = (v4795 | v4598)
  t163 = (v4797 | v4731)
  t164 = concat(0x0, ((v4816 == 1) ? 0x1 : 0x0))
  t165 = (v4824 ^ v4822)
  t166 = (v4826 * v4822)
  t167 = (v4837 >> 0x3c)
  t168 = (v4846 >> 0x20)
  t169 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t170 = zext<?>(v4862)
  t171 = (v4855 ^ v4833)
  t172 = (v4883 * v4822)
  t173 = (v4890 ^ v4527)
  t174 = (v4894 - v4432)
  t175 = (v4901 - v4791)
  t176 = (v4917 + v4909)
  t177 = (v4919 * v4870)
  t178 = (v4791 + v5118)
  t179 = (v5186 + v4432)
  t180 = (v5214 - v5212)
  t181 = (v5441 - v4432)
  t182 = (v5443 - v5199)
  t183 = (v5451 - v5118)
  t184 = (v5475 + v5467)
  t185 = (v5501 ^ v5499)
  t186 = (v5503 * v5499)
  t187 = (v5514 >> 0x3c)
  t188 = (v5523 >> 0x20)
  t189 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t190 = (v5539 - v5491)
  t191 = (v5532 ^ v5510)
  t192 = (v5549 * v5499)
  t193 = (v5562 ^ v5560)
  t194 = (v5564 * v5560)
  t195 = (v5575 >> 0x3c)
  t196 = (v5584 >> 0x20)
  t197 = (v5586 >> (zext<64>(extract<7:0>(v5577)) & 0x3f))
  t198 = (v5593 ^ v5571)
  t199 = (v5600 * v5560)
  t200 = (v5607 ^ v5556)
  t201 = (v5620 ^ v5618)
  t202 = (v5622 * v5618)
  t203 = (v5633 >> 0x3c)
  t204 = (v5642 >> 0x20)
  t205 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t206 = (v5658 ^ v5611)
  t207 = (v5651 ^ v5629)
  t208 = (v5667 * v5618)
  t209 = (v5674 ^ v5556)
  t210 = (v5685 ^ v5678)
  t211 = (v5687 | v5660)
  t212 = (v5703 ^ v5701)
  t213 = (v5705 * v5701)
  t214 = (v5716 >> 0x3c)
  t215 = (v5725 >> 0x20)
  t216 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t217 = (v5734 ^ v5712)
  t218 = (v5741 * v5701)
  t219 = (v5748 ^ v5556)
  t220 = (v5759 ^ v5752)
  t221 = (v5761 | v5694)
  t222 = concat(0x0, ((v5801 == 1) ? 0x1 : 0x0))
  t223 = (v3928 ^ v5827)
  t224 = (v5829 * v5827)
  t225 = (v5840 >> 0x3c)
  t226 = (v5849 >> 0x20)
  t227 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t228 = (v5858 ^ v5836)
  t229 = (v5865 * v5827)
  t230 = (v5872 ^ v5556)
  t231 = (v5894 - v4432)
  t232 = (v5896 - v4791)
  t233 = (v5904 - v5118)
  t234 = (v4432 + v4245)
  t235 = (v5936 + v5186)
  t236 = (v5976 + v5968)
  t237 = (v5960 + v5986)
  t238 = (v6019 & v6021)
  t239 = (v6023 + v6023)
  t240 = (v6038 + v6021)
  t241 = (v6040 - v6030)
  t242 = (v6058 * v6060)
  t243 = (v6060 * v6066)
  t244 = (v6085 & v6083)
  t245 = (v6048 & v6083)
  t246 = (v6101 >> 0x23)
  t247 = (v6110 >> 0x22)
  t248 = zext<?>(v6119)
  t249 = zext<?>(v6135)
  t250 = (v6050 & v6083)
  t251 = zext<?>(v6159)
  t252 = zext<?>(v6168)
  t253 = (v6169 << 0x23)
  t254 = (v6144 + v6062)
  t255 = (v6184 + v6177)
  t256 = (v6200 | v4332)
  t257 = (v6192 * v6202)
  t258 = (v6224 | v4763)
  t259 = (v6062 - v6220)
  t260 = (v6244 + v6252)
  t261 = (v6254 * v6226)
  t262 = zext<?>(v6282)
  t263 = zext<?>(v6285)
  t264 = zext<?>(v6293)
  t265 = zext<?>(v6302)
  t266 = zext<?>(v6307)
  t267 = zext<?>(v6315)
  t268 = zext<?>(v6324)
  t269 = zext<?>(v6327)
  t270 = zext<?>(v6336)
  t271 = (v6344 >> 0x19)
  t272 = (v6353 >> 0x18)
  t273 = zext<?>(v6373)
  t274 = zext<?>(v6376)
  t275 = concat(0x0, ((v6393 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((~(v6410) & ~(v6414)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v6418)
  t278 = zext<?>(v6429)
  t279 = zext<?>(v6440)
  t280 = zext<?>(v6448)
  t281 = zext<?>(v6457)
  t282 = zext<?>(v6466)
  t283 = (v6458 << 0x19)
  t284 = (v6337 | v6474)
  t285 = (v6488 >> 0x32)
  t286 = (v6497 >> 0x31)
  t287 = zext<?>(v6506)
  t288 = concat(0x0, ((v6526 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v6530)
  t290 = concat(0x0, ((v6549 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v6557)
  t292 = concat(0x0, (((~(v6574) & ~(v6578)) == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v6606)
  t294 = concat(0x0, ((v6612 == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v6616)
  t296 = zext<?>(v6624)
  t297 = zext<?>(v6632)
  t298 = zext<?>(v6640)
  t299 = zext<?>(v6649)
  t300 = (v6658 & v6481)
  t301 = zext<?>(v6667)
  t302 = (v6668 << 0x32)
  t303 = (v6660 | v6676)
  t304 = (v6244 - v6256)
  t305 = (v6690 + v6698)
  t306 = (v6698 * v6702)
  t307 = (v6220 + v6068)
  t308 = (v6708 + v6256)
  t309 = (v6704 + v6690)
  t310 = (v6690 + v6683)
  t311 = zext<?>(v6796)
  t312 = zext<?>(v6799)
  t313 = zext<?>(v6807)
  t314 = zext<?>(v6816)
  t315 = zext<?>(v6821)
  t316 = zext<?>(v6829)
  t317 = zext<?>(v6838)
  t318 = zext<?>(v6847)
  t319 = zext<?>(v6856)
  t320 = (v6864 >> 0x17)
  t321 = zext<?>(v6873)
  t322 = concat(0x0, ((v6890 == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, (((~(v6907) & ~(v6911)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v6917)
  t325 = zext<?>(v6920)
  t326 = zext<?>(v6931)
  t327 = zext<?>(v6939)
  t328 = zext<?>(v6948)
  t329 = zext<?>(v6957)
  t330 = (v6949 << 0x18)
  t331 = (v6857 | v6965)
  t332 = zext<?>(v6979)
  t333 = (v6982 >> 0x30)
  t334 = (v6991 >> 0x2f)
  t335 = zext<?>(v7000)
  t336 = concat(0x0, ((v7017 == 1) ? 0x1 : 0x0))
  t337 = concat(0x0, ((v7037 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v7041)
  t339 = zext<?>(v7049)
  t340 = zext<?>(v7057)
  t341 = zext<?>(v7065)
  t342 = concat(0x0, ((v7086 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v7090)
  t344 = concat(0x0, (((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v7115)
  t346 = zext<?>(v7123)
  t347 = zext<?>(v7132)
  t348 = zext<?>(v7141)
  t349 = (v7150 & v6972)
  t350 = zext<?>(v7159)
  t351 = (v7160 << 0x30)
  t352 = (v7152 | v7168)
  t353 = (v7182 | v4631)
  t354 = concat(extract<63:8>(v7066), 0x1e)
  t355 = zext<?>(v7193)
  t356 = concat(extract<63:8>(v6972), 0x0)
  t357 = concat(extract<63:8>(v7194), 0x1e)
  t358 = (v7184 | v4591)
  t359 = concat(extract<63:8>(v7124), ((v7210 == 0) ? 0x1 : 0x0))
  t360 = concat(extract<63:8>(v7124), (((v7210 == 0) ? 0x1 : 0x0) & 0x1e))
  t361 = zext<?>(v7260)
  t362 = concat(extract<63:8>(v7270), (extract<7:0>(v3348) ^ 0x1))
  t363 = concat(extract<63:8>(v7261), 0x1)
  t364 = concat(extract<63:8>(v7270), ((extract<7:0>(v3348) ^ 0x1) | 0x1))
  t365 = zext<?>(v7290)
  t366 = concat(extract<63:8>(v7291), 0x1f)
  t367 = zext<?>(v7300)
  t368 = zext<?>(v7304)
  t369 = zext<?>(v7309)
  t370 = (v7326 - v7175)
  t371 = (v7328 * v7319)
  t372 = (v7336 + v7175)
  t373 = zext<?>(v7368)
  t374 = (v6021 - v6683)
  t375 = (v7383 * v7376)
  t376 = (v7391 + v6683)
  t377 = (v7454 * v7439)
  t378 = (v7467 + v7461)
  t379 = (v7498 * v7319)
  t380 = (v7541 - v7523)
  t381 = (v7543 + v7551)
  t382 = (v7561 | v6202)
  t383 = (v7563 * v7553)
  t384 = (v7570 + v7523)
  t385 = (v7941 & 0xffffffffffffff00)
  t386 = (v7943 - v7933)
  t387 = (v7950 + v7551)
  t388 = (v7976 - v7933)
  t389 = (v8005 + v7997)
  t390 = (v7551 - v7933)
  t391 = (v8159 + v8151)
  t392 = -(v8196)
  t393 = (v8198 * v6202)
  t394 = (v8206 + v8196)
  t395 = (v7175 - v8210)
  t396 = (v8218 * v6226)
  t397 = (v8230 - v8210)
  t398 = (v8232 - v8226)
  t399 = (v8256 - v8240)
  t400 = (v8240 + v8226)
  t401 = (v8258 - v8226)
  t402 = (v8331 + v8339)
  t403 = (v8392 * v8394)
  t404 = (v8400 * v8394)
  t405 = (v8406 + v8402)
  t406 = (v8408 * v4332)
  t407 = (v8402 - v8416)
  t408 = (v8428 + v8420)
  t409 = (v8420 - v8438)
  t410 = (v8459 + v8451)
  t411 = (v8461 * v8444)
  t412 = (v8451 - v8469)
  t413 = (v8497 + v8487)
  t414 = (v8396 + v3810)
  t415 = (v8523 + v8416)
  t416 = (v8531 + v8438)
  t417 = (v8539 + v8469)
  t418 = (v8579 + v8571)
  t419 = (v8581 + v7861)
  t420 = (v8739 * v8737)
  t421 = (v8745 >> 0x20)
  t422 = (v8754 >> 0x3c)
  t423 = (v8747 >> (zext<64>(extract<7:0>(v8756)) & 0x3f))
  t424 = (v8763 ^ v8741)
  t425 = (v8770 * v8737)
  t426 = (v8777 ^ v8681)
  t427 = concat(extract<63:8>(v8675), 0x0)
  t428 = (v8792 * v8781)
  t429 = (v8798 ^ v8681)
  t430 = (v8800 ^ v8794)
  t431 = (v8814 * v8781)
  t432 = (v8820 - v8816)
  t433 = extract<63:56>(v2048)
  t434 = extract<55:48>(v2048)
  t435 = extract<47:40>(v2048)
  t436 = extract<39:32>(v2048)
  t437 = extract<31:24>(v2048)
  t438 = extract<23:16>(v2048)
  t439 = extract<15:8>(v2048)
  t440 = extract<63:56>(v2050)
  t441 = extract<55:48>(v2050)
  t442 = extract<47:40>(v2050)
  t443 = extract<39:32>(v2050)
  t444 = extract<31:24>(v2050)
  t445 = extract<23:16>(v2050)
  t446 = extract<15:8>(v2050)
  t447 = extract<63:56>(v2054)
  t448 = extract<55:48>(v2054)
  t449 = extract<47:40>(v2054)
  t450 = extract<39:32>(v2054)
  t451 = extract<31:24>(v2054)
  t452 = extract<23:16>(v2054)
  t453 = extract<15:8>(v2054)
  t454 = extract<63:56>(v2058)
  t455 = extract<55:48>(v2058)
  t456 = extract<47:40>(v2058)
  t457 = extract<39:32>(v2058)
  t458 = extract<31:24>(v2058)
  t459 = extract<23:16>(v2058)
  t460 = extract<15:8>(v2058)
  t461 = extract<63:56>(v2056)
  t462 = extract<55:48>(v2056)
  t463 = extract<47:40>(v2056)
  t464 = extract<39:32>(v2056)
  t465 = extract<31:24>(v2056)
  t466 = extract<23:16>(v2056)
  t467 = extract<15:8>(v2056)
  t468 = extract<63:56>(v2051)
  t469 = extract<55:48>(v2051)
  t470 = extract<47:40>(v2051)
  t471 = extract<39:32>(v2051)
  t472 = extract<31:24>(v2051)
  t473 = extract<23:16>(v2051)
  t474 = extract<15:8>(v2051)
  t475 = extract<63:56>(v2053)
  t476 = extract<55:48>(v2053)
  t477 = extract<47:40>(v2053)
  t478 = extract<39:32>(v2053)
  t479 = extract<31:24>(v2053)
  t480 = extract<23:16>(v2053)
  t481 = extract<15:8>(v2053)
  t482 = extract<63:56>(v2055)
  t483 = extract<55:48>(v2055)
  t484 = extract<47:40>(v2055)
  t485 = extract<39:32>(v2055)
  t486 = extract<31:24>(v2055)
  t487 = extract<23:16>(v2055)
  t488 = extract<15:8>(v2055)
  t489 = extract<63:56>(v2057)
  t490 = extract<55:48>(v2057)
  t491 = extract<47:40>(v2057)
  t492 = extract<39:32>(v2057)
  t493 = extract<31:24>(v2057)
  t494 = extract<23:16>(v2057)
  t495 = extract<15:8>(v2057)
  t496 = extract<63:56>(v2403)
  t497 = extract<55:48>(v2403)
  t498 = extract<47:40>(v2403)
  t499 = extract<39:32>(v2403)
  t500 = extract<31:24>(v2403)
  t501 = extract<23:16>(v2403)
  t502 = extract<15:8>(v2403)
  t503 = extract<63:56>(v2059)
  t504 = extract<55:48>(v2059)
  t505 = extract<47:40>(v2059)
  t506 = extract<39:32>(v2059)
  t507 = extract<31:24>(v2059)
  t508 = extract<23:16>(v2059)
  t509 = extract<15:8>(v2059)
  t510 = extract<63:56>(v2049)
  t511 = extract<55:48>(v2049)
  t512 = extract<47:40>(v2049)
  t513 = extract<39:32>(v2049)
  t514 = extract<31:24>(v2049)
  t515 = extract<23:16>(v2049)
  t516 = extract<15:8>(v2049)
  t517 = extract<63:56>(v2794)
  t518 = extract<55:48>(v2794)
  t519 = extract<47:40>(v2794)
  t520 = extract<39:32>(v2794)
  t521 = extract<31:24>(v2794)
  t522 = extract<23:16>(v2794)
  t523 = extract<15:8>(v2794)
  t524 = extract<31:0>(v2794)
  t525 = (v3101 - v3108)
  t526 = (extract<31:0>(v3120) & extract<31:0>(v3048))
  t527 = extract<63:56>(v3123)
  t528 = extract<55:48>(v3123)
  t529 = extract<47:40>(v3123)
  t530 = extract<39:32>(v3123)
  t531 = extract<31:24>(v3122)
  t532 = extract<23:16>(v3122)
  t533 = extract<15:8>(v3122)
  t534 = extract<63:56>(v3257)
  t535 = extract<55:48>(v3257)
  t536 = extract<47:40>(v3257)
  t537 = extract<39:32>(v3257)
  t538 = extract<31:24>(v3257)
  t539 = extract<23:16>(v3257)
  t540 = extract<15:8>(v3257)
  t541 = extract<63:56>(v3335)
  t542 = extract<55:48>(v3335)
  t543 = extract<47:40>(v3335)
  t544 = extract<39:32>(v3335)
  t545 = extract<31:24>(v3335)
  t546 = extract<23:16>(v3335)
  t547 = extract<15:8>(v3335)
  t548 = (extract<31:0>(v3335) >> 0x1f)
  t549 = extract<63:56>(v3349)
  t550 = extract<55:48>(v3349)
  t551 = extract<47:40>(v3349)
  t552 = extract<39:32>(v3349)
  t553 = extract<31:24>(v3348)
  t554 = extract<23:16>(v3348)
  t555 = extract<15:8>(v3348)
  t556 = extract<63:56>(v3635)
  t557 = extract<55:48>(v3635)
  t558 = extract<47:40>(v3635)
  t559 = extract<39:32>(v3635)
  t560 = extract<31:24>(v3635)
  t561 = extract<23:16>(v3635)
  t562 = extract<15:8>(v3635)
  t563 = extract<63:56>(v3664)
  t564 = extract<55:48>(v3664)
  t565 = extract<47:40>(v3664)
  t566 = extract<39:32>(v3664)
  t567 = extract<31:24>(v3664)
  t568 = extract<23:16>(v3664)
  t569 = extract<15:8>(v3664)
  t570 = (v4228 - v4235)
  t571 = extract<63:56>(v4258)
  t572 = extract<55:48>(v4258)
  t573 = extract<47:40>(v4258)
  t574 = extract<39:32>(v4258)
  t575 = extract<31:24>(v4258)
  t576 = extract<23:16>(v4258)
  t577 = extract<15:8>(v4258)
  t578 = extract<63:56>(v4299)
  t579 = extract<55:48>(v4299)
  t580 = extract<47:40>(v4299)
  t581 = extract<39:32>(v4299)
  t582 = extract<31:24>(v4299)
  t583 = extract<23:16>(v4299)
  t584 = extract<15:8>(v4299)
  t585 = extract<63:56>(v4312)
  t586 = extract<55:48>(v4312)
  t587 = extract<47:40>(v4312)
  t588 = extract<39:32>(v4312)
  t589 = extract<31:24>(v4312)
  t590 = extract<23:16>(v4312)
  t591 = extract<15:8>(v4312)
  t592 = (extract<31:0>(v4329) & extract<31:0>(v4175))
  t593 = extract<63:56>(v4332)
  t594 = extract<55:48>(v4332)
  t595 = extract<47:40>(v4332)
  t596 = extract<39:32>(v4332)
  t597 = extract<31:24>(v4331)
  t598 = extract<23:16>(v4331)
  t599 = extract<15:8>(v4331)
  t600 = extract<63:56>(v4591)
  t601 = extract<55:48>(v4591)
  t602 = extract<47:40>(v4591)
  t603 = extract<39:32>(v4591)
  t604 = extract<31:24>(v4591)
  t605 = extract<23:16>(v4591)
  t606 = extract<15:8>(v4591)
  t607 = extract<63:56>(v4631)
  t608 = extract<55:48>(v4631)
  t609 = extract<47:40>(v4631)
  t610 = extract<39:32>(v4631)
  t611 = extract<31:24>(v4631)
  t612 = extract<23:16>(v4631)
  t613 = extract<15:8>(v4631)
  t614 = extract<63:56>(v4442)
  t615 = extract<55:48>(v4442)
  t616 = extract<47:40>(v4442)
  t617 = extract<39:32>(v4442)
  t618 = extract<31:24>(v4442)
  t619 = extract<23:16>(v4442)
  t620 = extract<15:8>(v4442)
  t621 = extract<63:56>(v4724)
  t622 = extract<55:48>(v4724)
  t623 = extract<47:40>(v4724)
  t624 = extract<39:32>(v4724)
  t625 = extract<31:24>(v4724)
  t626 = extract<23:16>(v4724)
  t627 = extract<15:8>(v4724)
  t628 = (extract<31:0>(v4820) & 0x1)
  t629 = extract<63:56>(v4863)
  t630 = extract<55:48>(v4863)
  t631 = extract<47:40>(v4863)
  t632 = extract<39:32>(v4863)
  t633 = extract<31:24>(v4862)
  t634 = extract<23:16>(v4862)
  t635 = extract<15:8>(v4862)
  t636 = extract<63:56>(v5186)
  t637 = extract<55:48>(v5186)
  t638 = extract<47:40>(v5186)
  t639 = extract<39:32>(v5186)
  t640 = extract<31:24>(v5186)
  t641 = extract<23:16>(v5186)
  t642 = extract<15:8>(v5186)
  t643 = extract<63:56>(v4791)
  t644 = extract<55:48>(v4791)
  t645 = extract<47:40>(v4791)
  t646 = extract<39:32>(v4791)
  t647 = extract<31:24>(v4791)
  t648 = extract<23:16>(v4791)
  t649 = extract<15:8>(v4791)
  t650 = extract<63:56>(v5876)
  t651 = extract<55:48>(v5876)
  t652 = extract<47:40>(v5876)
  t653 = extract<39:32>(v5876)
  t654 = extract<31:24>(v5876)
  t655 = extract<23:16>(v5876)
  t656 = extract<15:8>(v5876)
  t657 = extract<63:56>(v6000)
  t658 = extract<55:48>(v6000)
  t659 = extract<47:40>(v6000)
  t660 = extract<39:32>(v6000)
  t661 = extract<31:24>(v6000)
  t662 = extract<23:16>(v6000)
  t663 = extract<15:8>(v6000)
  t664 = extract<63:56>(v6068)
  t665 = extract<55:48>(v6068)
  t666 = extract<47:40>(v6068)
  t667 = extract<39:32>(v6068)
  t668 = extract<31:24>(v6068)
  t669 = extract<23:16>(v6068)
  t670 = extract<15:8>(v6068)
  t671 = (extract<31:0>(v6112) & 0xb4d2af1)
  t672 = (v6094 - v6087)
  t673 = (extract<31:0>(v6103) + zext<?>(v6129))
  t674 = (v6094 - v6144)
  t675 = (v6135 - (v6119 + zext<?>(v6153)))
  t676 = (v6159 + 0x15a69578)
  t677 = extract<63:56>(v6202)
  t678 = extract<55:48>(v6202)
  t679 = extract<47:40>(v6202)
  t680 = extract<39:32>(v6202)
  t681 = extract<31:24>(v6202)
  t682 = extract<23:16>(v6202)
  t683 = extract<15:8>(v6202)
  t684 = extract<63:56>(v6226)
  t685 = extract<55:48>(v6226)
  t686 = extract<47:40>(v6226)
  t687 = extract<39:32>(v6226)
  t688 = extract<31:24>(v6226)
  t689 = extract<23:16>(v6226)
  t690 = extract<15:8>(v6226)
  t691 = extract<31:0>(v6021)
  t692 = (v6282 & 0xb164da)
  t693 = (v6285 + v6285)
  t694 = extract<31:0>((v6280 + v6021))
  t695 = (v6302 & 0x1ffffff)
  t696 = -(v6293)
  t697 = extract<31:0>((v6316 + v6021))
  t698 = (v6324 + 0xb164da)
  t699 = (v6327 & 0x1ffffff)
  t700 = extract<63:56>(v6355)
  t701 = extract<55:48>(v6355)
  t702 = extract<47:40>(v6355)
  t703 = extract<39:32>(v6355)
  t704 = extract<31:24>(v6355)
  t705 = extract<23:16>(v6355)
  t706 = extract<15:8>(v6355)
  t707 = extract<31:0>(v6355)
  t708 = (v6373 & 0x4b534a)
  t709 = (v6307 - 0xb164da)
  t710 = (v6336 - v6307)
  t711 = (extract<31:0>(v6346) + extract<31:0>(v6399))
  t712 = (0x25a9a5 + v6418)
  t713 = (v6429 & 0x1ffffff)
  t714 = (v6429 - v6376)
  t715 = (v6448 - extract<31:0>(v6416))
  t716 = (0x1ffffff & v6457)
  t717 = (extract<31:0>(v6499) & 0x167c)
  t718 = (v6418 & 0x1ffffff)
  t719 = (extract<31:0>(v6528) & extract<31:0>(v6399))
  t720 = (v6440 - 0x25a9a5)
  t721 = (extract<31:0>(v6555) | v6530)
  t722 = (v6466 - v6440)
  t723 = (v6376 | extract<31:0>(v6416))
  t724 = (extract<31:0>(v6614) & extract<31:0>(v6416))
  t725 = (v6616 | extract<31:0>(v6580))
  t726 = (v6624 | v6506)
  t727 = (v6557 + extract<31:0>(v6490))
  t728 = (v6640 - v6632)
  t729 = (v6649 + 0x2b3e)
  t730 = (v6796 & 0x556af1)
  t731 = (v6799 + v6799)
  t732 = extract<31:0>((v6794 + v6021))
  t733 = (v6816 & 0xffffff)
  t734 = -(v6807)
  t735 = (v6829 + extract<31:0>(v6021))
  t736 = (v6838 + 0x556af1)
  t737 = (v6847 & 0xffffff)
  t738 = (extract<31:0>(v6866) & 0xff8e15f2)
  t739 = (v6821 - 0x556af1)
  t740 = (v6856 - v6821)
  t741 = extract<31:0>((v6896 + v6915))
  t742 = (v6917 + 0xffc70af9)
  t743 = (v6920 & 0xffffff)
  t744 = (v6920 - v6873)
  t745 = (v6939 - extract<31:0>(v6913))
  t746 = (0xffffff & v6948)
  t747 = (extract<31:0>(v6993) & 0x1c721)
  t748 = (v6931 - 0xc70af9)
  t749 = (v6979 & 0xffffff)
  t750 = (extract<31:0>(v7039) & extract<31:0>(v6896))
  t751 = (v7041 | extract<31:0>(v7023))
  t752 = (v6873 | extract<31:0>(v6913))
  t753 = -(v7057)
  t754 = (v7065 & 0xffffff)
  t755 = (extract<31:0>(v7088) & extract<31:0>(v6913))
  t756 = (v6957 - v6931)
  t757 = (extract<31:0>(v7113) | v7090)
  t758 = (v7115 + v7000)
  t759 = (v7049 + extract<31:0>(v6984))
  t760 = (v7132 - v7123)
  t761 = (v7141 + 0x6390)
  t762 = extract<31:0>(v7191)
  t763 = (((v7210 == 0) ? 0x1 : 0x0) & 0x1e)
  t764 = zext<?>(v7259)
  t765 = extract<31:0>(v7279)
  t766 = ((extract<7:0>(v3348) ^ 0x1) | 0x1)
  t767 = zext<?>(v7303)
  t768 = (v7304 & 0x1f)
  t769 = (0x1 & v7309)
  t770 = extract<63:56>(v7395)
  t771 = extract<55:48>(v7395)
  t772 = extract<47:40>(v7395)
  t773 = extract<39:32>(v7395)
  t774 = extract<31:24>(v7395)
  t775 = extract<23:16>(v7395)
  t776 = extract<15:8>(v7395)
  t777 = extract<63:56>(v7506)
  t778 = extract<55:48>(v7506)
  t779 = extract<47:40>(v7506)
  t780 = extract<39:32>(v7506)
  t781 = extract<31:24>(v7506)
  t782 = extract<23:16>(v7506)
  t783 = extract<15:8>(v7506)
  t784 = extract<63:56>(v7861)
  t785 = extract<55:48>(v7861)
  t786 = extract<47:40>(v7861)
  t787 = extract<39:32>(v7861)
  t788 = extract<31:24>(v7861)
  t789 = extract<23:16>(v7861)
  t790 = extract<15:8>(v7861)
  t791 = extract<63:56>(v6786)
  t792 = extract<55:48>(v6786)
  t793 = extract<47:40>(v6786)
  t794 = extract<39:32>(v6786)
  t795 = extract<31:24>(v6786)
  t796 = extract<23:16>(v6786)
  t797 = extract<15:8>(v6786)
  t798 = extract<63:56>(v7340)
  t799 = extract<55:48>(v7340)
  t800 = extract<47:40>(v7340)
  t801 = extract<39:32>(v7340)
  t802 = extract<31:24>(v7340)
  t803 = extract<23:16>(v7340)
  t804 = extract<15:8>(v7340)
  t805 = extract<63:56>(v7896)
  t806 = extract<55:48>(v7896)
  t807 = extract<47:40>(v7896)
  t808 = extract<39:32>(v7896)
  t809 = extract<31:24>(v7896)
  t810 = extract<23:16>(v7896)
  t811 = extract<15:8>(v7896)
  t812 = extract<63:56>(v7475)
  t813 = extract<55:48>(v7475)
  t814 = extract<47:40>(v7475)
  t815 = extract<39:32>(v7475)
  t816 = extract<31:24>(v7475)
  t817 = extract<23:16>(v7475)
  t818 = extract<15:8>(v7475)
  t819 = extract<63:56>(v7837)
  t820 = extract<55:48>(v7837)
  t821 = extract<47:40>(v7837)
  t822 = extract<39:32>(v7837)
  t823 = extract<31:24>(v7837)
  t824 = extract<23:16>(v7837)
  t825 = extract<15:8>(v7837)
  t826 = extract<63:56>(v8175)
  t827 = extract<55:48>(v8175)
  t828 = extract<47:40>(v8175)
  t829 = extract<39:32>(v8175)
  t830 = extract<31:24>(v8175)
  t831 = extract<23:16>(v8175)
  t832 = extract<15:8>(v8175)
  t833 = extract<63:56>(v8296)
  t834 = extract<55:48>(v8296)
  t835 = extract<47:40>(v8296)
  t836 = extract<39:32>(v8296)
  t837 = extract<31:24>(v8296)
  t838 = extract<23:16>(v8296)
  t839 = extract<15:8>(v8296)
  t840 = extract<63:56>(v8645)
  t841 = extract<55:48>(v8645)
  t842 = extract<47:40>(v8645)
  t843 = extract<39:32>(v8645)
  t844 = extract<31:24>(v8645)
  t845 = extract<23:16>(v8645)
  t846 = extract<15:8>(v8645)
  t847 = extract<63:56>(v8675)
  t848 = extract<55:48>(v8675)
  t849 = extract<47:40>(v8675)
  t850 = extract<39:32>(v8675)
  t851 = extract<31:24>(v8675)
  t852 = extract<23:16>(v8675)
  t853 = extract<15:8>(v8675)
  t854 = extract<7:0>(v8816)
  t855 = (0x2 * extract<7:0>(v8816))
  t856 = (0x3 * extract<7:0>(v8816))
  t857 = (0x4 * extract<7:0>(v8816))
  t858 = (0x5 * extract<7:0>(v8816))
  t859 = (0x6 * extract<7:0>(v8816))
  t860 = (0x7 * extract<7:0>(v8816))
  t861 = (0x8 * extract<7:0>(v8816))
  t862 = (0x9 * extract<7:0>(v8816))
  t863 = (0xa * extract<7:0>(v8816))
  t864 = (0xb * extract<7:0>(v8816))
  t865 = (0xc * extract<7:0>(v8816))
  t866 = (0xd * extract<7:0>(v8816))
  t867 = (0xe * extract<7:0>(v8816))
  t868 = (0xf * extract<7:0>(v8816))
  t869 = (0x10 * extract<7:0>(v8816))
  t870 = (0x11 * extract<7:0>(v8816))
  t871 = (0x12 * extract<7:0>(v8816))
  t872 = (0x13 * extract<7:0>(v8816))
  t873 = (0x14 * extract<7:0>(v8816))
  t874 = (0x15 * extract<7:0>(v8816))
  t875 = (0x16 * extract<7:0>(v8816))
  t876 = (0x17 * extract<7:0>(v8816))
  t877 = (0x18 * extract<7:0>(v8816))
  t878 = (0x19 * extract<7:0>(v8816))
  t879 = (0x1a * extract<7:0>(v8816))
  t880 = (0x1b * extract<7:0>(v8816))
  t881 = (0x1c * extract<7:0>(v8816))
  t882 = (0x1d * extract<7:0>(v8816))
  t883 = (0x1e * extract<7:0>(v8816))
  t884 = (0x1f * extract<7:0>(v8816))
  t885 = (0x20 * extract<7:0>(v8816))
  t886 = (0x21 * extract<7:0>(v8816))
  t887 = (0x22 * extract<7:0>(v8816))
  t888 = (0x23 * extract<7:0>(v8816))
  t889 = (0x24 * extract<7:0>(v8816))
  t890 = (0x25 * extract<7:0>(v8816))
  t891 = (0x26 * extract<7:0>(v8816))
  t892 = (0x27 * extract<7:0>(v8816))
  t893 = (0x28 * extract<7:0>(v8816))
  t894 = (0x29 * extract<7:0>(v8816))
  t895 = (0x2a * extract<7:0>(v8816))
  t896 = (0x2b * extract<7:0>(v8816))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dcff8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142021acb: mov rbp, rsp
    rbp = v2770;

    // 0x142021ad5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142021add: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142021ae9: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142021b12: mov r13d, eax
    r13 = t1;

    // 0x142021b1f: mov r10, r13
    r10 = v2839;

    // 0x142021b22: xor r10, r9
    r10 = t2;

    // 0x142021b25: imul r10, r9
    r10 = t3;

    // 0x142021b29: mov rcx, r10
    rcx = v2852;

    // 0x142021b2c: shr rcx, 0x3c
    rcx = t4;

    // 0x142021b30: mov r14, r10
    r14 = v2852;

    // 0x142021b33: shr r14, 0x20
    r14 = t5;

    // 0x142021b37: shr r14, cl
    r14 = t6;

    // 0x142021b3d: xor r14, r10
    r14 = t7;

    // 0x142021b40: imul r14, r9
    r14 = t8;

    // 0x142021b4e: mov r9, r13
    r9 = v2839;

    // 0x142021b51: xor r9, rdi
    r9 = t9;

    // 0x142021b54: imul r9, rdi
    r9 = t10;

    // 0x142021b58: mov rcx, r9
    rcx = v2911;

    // 0x142021b5b: shr rcx, 0x3c
    rcx = t11;

    // 0x142021b5f: mov r10, r9
    r10 = v2911;

    // 0x142021b62: shr r10, 0x20
    r10 = t12;

    // 0x142021b66: shr r10, cl
    r10 = t13;

    // 0x142021b69: xor r10, r9
    r10 = t14;

    // 0x142021b6c: imul r10, rdi
    r10 = t15;

    // 0x142021b70: xor r10, r14
    r10 = t16;

    // 0x142021b7d: xor r9, r10
    r9 = t17;

    // 0x142021b8a: mov r10, r13
    r10 = v2839;

    // 0x142021b8d: xor r10, rdi
    r10 = t18;

    // 0x142021b90: imul r10, rdi
    r10 = t19;

    // 0x142021b94: mov rcx, r10
    rcx = v2978;

    // 0x142021b97: shr rcx, 0x3c
    rcx = t20;

    // 0x142021b9b: mov r11, r10
    r11 = v2978;

    // 0x142021b9e: shr r11, 0x20
    r11 = t21;

    // 0x142021ba2: shr r11, cl
    r11 = t22;

    // 0x142021ba5: xor r11, r10
    r11 = t23;

    // 0x142021ba8: imul r11, rdi
    r11 = t24;

    // 0x142021bac: xor r11, r14
    r11 = t25;

    // 0x142021bb9: xor rcx, r11
    rcx = t26;

    // 0x142021bbe: or rcx, r9
    rcx = t27;

    // 0x142021bc1: sete dil
    rdi = t28;

    // 0x142021bcf: mov r10, r13
    r10 = v2839;

    // 0x142021bd2: xor r10, r9
    r10 = t29;

    // 0x142021bd5: imul r10, r9
    r10 = t30;

    // 0x142021bd9: mov rcx, r10
    rcx = v3061;

    // 0x142021bdc: shr rcx, 0x3c
    rcx = t31;

    // 0x142021be0: mov r11, r10
    r11 = v3061;

    // 0x142021be3: shr r11, 0x20
    r11 = t32;

    // 0x142021be7: shr r11, cl
    r11 = t33;

    // 0x142021bea: xor r11, r10
    r11 = t34;

    // 0x142021bed: imul r11, r9
    r11 = t35;

    // 0x142021bf1: xor r11, r14
    r11 = t36;

    // 0x142021c06: sete dl
    rdx = t37;

    // 0x142021c09: and edx, edi
    rdx = t38;

    // 0x142021c0b: imul rbx, rdx
    rbx = t39;

    // 0x142021c3c: lea rcx, [rbx + rbp]
    rcx = t40;

    // 0x142021c40: add rcx, -0x80
    rcx = t41;

    // 0x142021c4b: sub rdi, rcx
    rdi = t42;

    // 0x142021c4e: imul r9, rdi
    r9 = v3201;

    // 0x142021c75: mov r15, rax
    r15 = v3244;

    // 0x142021c85: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142021c94: lea r11, [r10 + rax]
    r11 = t43;

    // 0x142021c9f: neg r11
    r11 = t44;

    // 0x142021ca2: add r11, rbp
    r11 = t45;

    // 0x142021ca5: add r11, -0x80
    r11 = t46;

    // 0x142021cb3: add rbx, r11
    rbx = t47;

    // 0x142021cb6: mov r11, rax
    r11 = v3257;

    // 0x142021cb9: sub r11, rcx
    r11 = t48;

    // 0x142021cbc: add r11, r10
    r11 = t49;

    // 0x142021cbf: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142021cce: shr eax, 0x1f
    rax = t50;

    // 0x142021cd5: imul rbx, rax
    rbx = t51;

    // 0x142021ce3: add r10, rbx
    r10 = t52;

    // 0x142021ce6: sub r11, r9
    r11 = t53;

    // 0x142021ce9: add r10, r11
    r10 = t54;

    // 0x142021cf0: mov r12, r15
    r12 = v3246;

    // 0x142021d07: sub rdi, r9
    rdi = t55;

    // 0x142021d0a: add r9, rcx
    r9 = t56;

    // 0x142021d0d: sub rdi, r10
    rdi = v3422;

    // 0x142021d10: add r9, r10
    r9 = v3430;

    // 0x142021d30: imul rcx, rdx
    rcx = t57;

    // 0x142021d44: sub r11, rcx
    r11 = t58;

    // 0x142021d51: add r10, r11
    r10 = t59;

    // 0x142021d54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3176;

    // 0x142021d58: imul r10, rdx
    r10 = v3512;

    // 0x142021d6c: sub r11, rcx
    r11 = t60;

    // 0x142021d6f: sub r11, r10
    r11 = t61;

    // 0x142021d7c: add rbx, r11
    rbx = t62;

    // 0x142021d93: add rax, rcx
    rax = t63;

    // 0x142021d96: sub r11, rcx
    r11 = t64;

    // 0x142021d99: add rax, r10
    rax = t65;

    // 0x142021d9c: sub r11, r10
    r11 = t66;

    // 0x142021da7: add rax, rbx
    rax = v3604;

    // 0x142021db1: sub r11, rbx
    r11 = v3612;

    // 0x142021dbe: add rax, r11
    rax = t67;

    // 0x142021df3: imul rcx, rdx
    rcx = v3722;

    // 0x142021e2b: sub rsi, r10
    rsi = v3782;

    // 0x142021e3b: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142021e42: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x142021e53: add rcx, r10
    rcx = v3823;

    // 0x142021e67: add rax, r11
    rax = v3841;

    // 0x142021e7b: xor r13, r10
    r13 = t68;

    // 0x142021e7e: imul r13, r10
    r13 = t69;

    // 0x142021e82: mov rcx, r13
    rcx = v3881;

    // 0x142021e85: shr rcx, 0x3c
    rcx = t70;

    // 0x142021e89: mov rsi, r13
    rsi = v3881;

    // 0x142021e8c: shr rsi, 0x20
    rsi = t71;

    // 0x142021e90: shr rsi, cl
    rsi = t72;

    // 0x142021e93: xor rsi, r13
    rsi = t73;

    // 0x142021e96: imul rsi, r10
    rsi = t74;

    // 0x142021e9a: xor rsi, r14
    rsi = t75;

    // 0x142021e9d: mov r12, qword ptr [r8 + 0x50]
    r12 = v2054;

    // 0x142021eab: mov rbx, r12
    rbx = v3928;

    // 0x142021eae: xor rbx, r11
    rbx = t76;

    // 0x142021eb1: imul rbx, r11
    rbx = t77;

    // 0x142021eb5: mov rcx, rbx
    rcx = v3941;

    // 0x142021eb8: shr rcx, 0x3c
    rcx = t78;

    // 0x142021ebc: mov rdx, rbx
    rdx = v3941;

    // 0x142021ebf: shr rdx, 0x20
    rdx = t79;

    // 0x142021ec3: shr rdx, cl
    rdx = t80;

    // 0x142021ed0: add rax, rsi
    rax = t81;

    // 0x142021ed3: xor rdx, rbx
    rdx = t82;

    // 0x142021ed6: imul rdx, r11
    rdx = t83;

    // 0x142021ee4: mov r11, r12
    r11 = v3928;

    // 0x142021ee7: xor r11, rsi
    r11 = t84;

    // 0x142021eea: imul r11, rsi
    r11 = t85;

    // 0x142021eee: mov rcx, r11
    rcx = v4002;

    // 0x142021ef1: shr rcx, 0x3c
    rcx = t86;

    // 0x142021ef5: mov rbx, r11
    rbx = v4002;

    // 0x142021ef8: shr rbx, 0x20
    rbx = t87;

    // 0x142021efc: shr rbx, cl
    rbx = t88;

    // 0x142021eff: xor rbx, r11
    rbx = t89;

    // 0x142021f02: imul rbx, rsi
    rbx = t90;

    // 0x142021f06: xor rbx, rdx
    rbx = t91;

    // 0x142021f13: xor r11, rbx
    r11 = t92;

    // 0x142021f20: mov rbx, r12
    rbx = v3928;

    // 0x142021f23: xor rbx, rsi
    rbx = t93;

    // 0x142021f26: imul rbx, rsi
    rbx = t94;

    // 0x142021f2a: mov rcx, rbx
    rcx = v4069;

    // 0x142021f2d: shr rcx, 0x3c
    rcx = t95;

    // 0x142021f31: mov r14, rbx
    r14 = v4069;

    // 0x142021f34: shr r14, 0x20
    r14 = t96;

    // 0x142021f38: shr r14, cl
    r14 = t97;

    // 0x142021f3b: xor r14, rbx
    r14 = t98;

    // 0x142021f3e: imul r14, rsi
    r14 = t99;

    // 0x142021f42: xor r14, rdx
    r14 = t100;

    // 0x142021f4f: xor rcx, r14
    rcx = t101;

    // 0x142021f5a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3664;

    // 0x142021f66: imul rax, qword ptr [rbp - 0x70]
    rax = t102;

    // 0x142021f6d: or rcx, r11
    rcx = t103;

    // 0x142021f70: sete sil
    rsi = t104;

    // 0x142021f7e: mov rbx, r12
    rbx = v3928;

    // 0x142021f81: xor rbx, r11
    rbx = t105;

    // 0x142021f84: imul rbx, r11
    rbx = t106;

    // 0x142021f88: mov rcx, rbx
    rcx = v4188;

    // 0x142021f8b: shr rcx, 0x3c
    rcx = t107;

    // 0x142021f8f: mov r14, rbx
    r14 = v4188;

    // 0x142021f92: shr r14, 0x20
    r14 = t108;

    // 0x142021f96: shr r14, cl
    r14 = t109;

    // 0x142021f99: xor r14, rbx
    r14 = t110;

    // 0x142021f9c: imul r14, r11
    r14 = t111;

    // 0x142021fa0: xor r14, rdx
    r14 = t112;

    // 0x142021fb0: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x142021fba: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x142021fcd: mov r11, qword ptr [r8 + 0x88]
    r11 = v2058;

    // 0x142021fd4: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2406;

    // 0x142021fe2: mov rcx, qword ptr [r8 + 0x150]
    rcx = v2403;

    // 0x142021ff0: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x142022007: sete cl
    rcx = t113;

    // 0x14202200a: and ecx, esi
    rcx = t114;

    // 0x14202200c: mov rdi, rcx
    rdi = v4332;

    // 0x142022020: mov r8, r12
    r8 = v3928;

    // 0x142022023: xor r8, rsi
    r8 = t115;

    // 0x142022026: imul r8, rsi
    r8 = t116;

    // 0x14202202a: mov rcx, r8
    rcx = v4363;

    // 0x14202202d: shr rcx, 0x3c
    rcx = t117;

    // 0x142022031: mov r9, r8
    r9 = v4363;

    // 0x142022034: shr r9, 0x20
    r9 = t118;

    // 0x142022038: shr r9, cl
    r9 = t119;

    // 0x14202203b: xor r9, r8
    r9 = t120;

    // 0x14202203e: imul r9, rsi
    r9 = t121;

    // 0x142022042: xor r9, rdx
    r9 = t122;

    // 0x142022045: sub r9, rax
    r9 = t123;

    // 0x142022052: add r10, r9
    r10 = t124;

    // 0x142022055: imul r10, rdi
    r10 = t125;

    // 0x142022059: add r10, rax
    r10 = t126;

    // 0x142022066: mov rsi, r11
    rsi = v4284;

    // 0x142022069: mov r8, r11
    r8 = v4284;

    // 0x14202206c: xor r8, rdx
    r8 = t127;

    // 0x14202206f: imul r8, rdx
    r8 = t128;

    // 0x142022073: mov rcx, r8
    rcx = v4453;

    // 0x142022076: shr rcx, 0x3c
    rcx = t129;

    // 0x14202207a: mov rax, r8
    rax = v4453;

    // 0x14202207d: shr rax, 0x20
    rax = t130;

    // 0x142022081: shr rax, cl
    rax = t131;

    // 0x142022084: xor rax, r8
    rax = t132;

    // 0x142022091: xor r11, r9
    r11 = t133;

    // 0x142022094: imul r11, r9
    r11 = t134;

    // 0x142022098: mov rcx, r11
    rcx = v4498;

    // 0x14202209b: shr rcx, 0x3c
    rcx = t135;

    // 0x14202209f: mov r8, r11
    r8 = v4498;

    // 0x1420220a2: shr r8, 0x20
    r8 = t136;

    // 0x1420220a6: shr r8, cl
    r8 = t137;

    // 0x1420220a9: imul rax, rdx
    rax = t138;

    // 0x1420220ad: xor r8, r11
    r8 = t139;

    // 0x1420220b0: imul r8, r9
    r8 = t140;

    // 0x1420220b4: xor r8, rax
    r8 = t141;

    // 0x1420220c1: mov r9, rsi
    r9 = v4442;

    // 0x1420220c4: xor r9, rdx
    r9 = t142;

    // 0x1420220c7: imul r9, rdx
    r9 = t143;

    // 0x1420220cb: mov rcx, r9
    rcx = v4560;

    // 0x1420220ce: shr rcx, 0x3c
    rcx = t144;

    // 0x1420220d2: mov r11, r9
    r11 = v4560;

    // 0x1420220d5: shr r11, 0x20
    r11 = t145;

    // 0x1420220d9: shr r11, cl
    r11 = t146;

    // 0x1420220e6: xor rcx, r8
    rcx = t147;

    // 0x1420220e9: mov rdi, rcx
    rdi = v4591;

    // 0x1420220f3: xor r11, r9
    r11 = t148;

    // 0x1420220f6: imul r11, rdx
    r11 = t149;

    // 0x1420220fa: xor r11, rax
    r11 = t150;

    // 0x142022107: xor rcx, r11
    rcx = t151;

    // 0x14202210a: mov r11, rcx
    r11 = v4631;

    // 0x14202211e: mov r8, rsi
    r8 = v4442;

    // 0x142022121: mov rbx, rsi
    rbx = v4442;

    // 0x142022128: xor r8, rdx
    r8 = t152;

    // 0x14202212b: imul r8, rdx
    r8 = t153;

    // 0x14202212f: mov rcx, r8
    rcx = v4675;

    // 0x142022132: shr rcx, 0x3c
    rcx = t154;

    // 0x142022136: mov r9, r8
    r9 = v4675;

    // 0x142022139: shr r9, 0x20
    r9 = t155;

    // 0x14202213d: shr r9, cl
    r9 = t156;

    // 0x142022140: xor r9, r8
    r9 = t157;

    // 0x142022143: imul r9, rdx
    r9 = t158;

    // 0x142022147: xor r9, rax
    r9 = t159;

    // 0x142022154: xor rcx, r9
    rcx = t160;

    // 0x142022157: mov rsi, rcx
    rsi = v4724;

    // 0x142022161: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x142022171: mov r9, qword ptr [rbp - 0x10]
    r9 = v3176;

    // 0x142022189: sub r15, r10
    r15 = t161;

    // 0x14202218c: imul r15, rcx
    r15 = v4783;

    // 0x142022190: mov rcx, r11
    rcx = v4638;

    // 0x142022193: or rcx, rdi
    rcx = t162;

    // 0x142022198: or rcx, rsi
    rcx = t163;

    // 0x14202219b: sete dl
    rdx = t164;

    // 0x14202219e: mov rdi, rdx
    rdi = v4818;

    // 0x1420221ab: mov r8, rbx
    r8 = v4655;

    // 0x1420221ae: xor r8, rdx
    r8 = t165;

    // 0x1420221b1: imul r8, rdx
    r8 = t166;

    // 0x1420221b5: mov rcx, r8
    rcx = v4833;

    // 0x1420221b8: shr rcx, 0x3c
    rcx = t167;

    // 0x1420221bc: mov rbx, r8
    rbx = v4833;

    // 0x1420221bf: shr rbx, 0x20
    rbx = t168;

    // 0x1420221c3: shr rbx, cl
    rbx = t169;

    // 0x1420221c6: and edi, r9d
    rdi = t170;

    // 0x1420221c9: mov r9, rdi
    r9 = v4863;

    // 0x1420221d3: xor rbx, r8
    rbx = t171;

    // 0x1420221d6: imul rbx, rdx
    rbx = t172;

    // 0x1420221da: xor rbx, rax
    rbx = t173;

    // 0x1420221dd: sub rbx, r10
    rbx = t174;

    // 0x1420221e0: sub rbx, r15
    rbx = t175;

    // 0x1420221ed: add r11, rbx
    r11 = t176;

    // 0x1420221fa: mov rsi, r14
    rsi = v4325;

    // 0x1420221fd: mov rdi, r14
    rdi = v4325;

    // 0x142022200: xor rdi, rdx
    rdi = v4927;

    // 0x142022207: mov rcx, rdi
    rcx = v4940;

    // 0x14202220e: mov rax, rdi
    rax = v4940;

    // 0x142022222: mov rbx, r14
    rbx = v4325;

    // 0x142022225: xor rbx, r8
    rbx = v4969;

    // 0x14202222c: mov rcx, rbx
    rcx = v4980;

    // 0x142022233: mov r14, rbx
    r14 = v4980;

    // 0x142022265: mov r14, rsi
    r14 = v4929;

    // 0x142022268: mov r8, rsi
    r8 = v4929;

    // 0x14202226b: xor r8, rdi
    r8 = v5047;

    // 0x142022272: mov rcx, r8
    rcx = v5060;

    // 0x142022279: mov rbx, r8
    rbx = v5060;

    // 0x14202229a: mov rsi, rcx
    rsi = v5109;

    // 0x14202229d: imul r11, r9
    r11 = t177;

    // 0x1420222a1: mov r8, qword ptr [rbp - 0x20]
    r8 = v3401;

    // 0x1420222c5: or rcx, rdi
    rcx = v5142;

    // 0x1420222cc: lea rdi, [r15 + r11]
    rdi = t178;

    // 0x1420222d4: mov r13, r15
    r13 = v4791;

    // 0x1420222db: lea r15, [rdi + r10]
    r15 = t179;

    // 0x1420222e9: sub r9, r15
    r9 = t180;

    // 0x142022307: mov rbx, r14
    rbx = v5049;

    // 0x14202230a: mov rsi, r14
    rsi = v5049;

    // 0x142022314: xor rbx, rdi
    rbx = v5248;

    // 0x14202231b: mov rcx, rbx
    rcx = v5272;

    // 0x142022322: mov r14, rbx
    r14 = v5272;

    // 0x14202235b: mov r8, rdi
    r8 = v5352;

    // 0x14202236c: mov rdi, rsi
    rdi = v5252;

    // 0x14202236f: xor rdi, rdx
    rdi = v5372;

    // 0x142022376: mov rcx, rdi
    rcx = v5383;

    // 0x14202237d: mov rbx, rdi
    rbx = v5383;

    // 0x142022398: mov rax, rbx
    rax = v5423;

    // 0x14202239b: sub rax, r10
    rax = t181;

    // 0x14202239e: sub rax, r13
    rax = t182;

    // 0x1420223a1: sub rax, r11
    rax = t183;

    // 0x1420223a4: sub rax, r9
    rax = v5459;

    // 0x1420223b1: add rdi, rax
    rdi = t184;

    // 0x1420223bc: add r15, r8
    r15 = v5212;

    // 0x1420223c9: mov r14, r12
    r14 = v3928;

    // 0x1420223cc: xor r14, rbx
    r14 = t185;

    // 0x1420223cf: imul r14, rbx
    r14 = t186;

    // 0x1420223d3: mov rcx, r14
    rcx = v5510;

    // 0x1420223d6: shr rcx, 0x3c
    rcx = t187;

    // 0x1420223da: mov rax, r14
    rax = v5510;

    // 0x1420223dd: shr rax, 0x20
    rax = t188;

    // 0x1420223e1: shr rax, cl
    rax = t189;

    // 0x1420223ee: sub rdx, r15
    rdx = t190;

    // 0x1420223f1: xor rax, r14
    rax = t191;

    // 0x1420223f4: imul rax, rbx
    rax = t192;

    // 0x142022402: mov r15, r12
    r15 = v3928;

    // 0x142022405: xor r15, r14
    r15 = t193;

    // 0x142022408: imul r15, r14
    r15 = t194;

    // 0x14202240c: mov rcx, r15
    rcx = v5571;

    // 0x14202240f: shr rcx, 0x3c
    rcx = t195;

    // 0x142022413: mov rbx, r15
    rbx = v5571;

    // 0x142022416: shr rbx, 0x20
    rbx = t196;

    // 0x14202241a: shr rbx, cl
    rbx = t197;

    // 0x14202241d: xor rbx, r15
    rbx = t198;

    // 0x142022420: imul rbx, r14
    rbx = t199;

    // 0x142022424: xor rbx, rax
    rbx = t200;

    // 0x142022431: mov r15, r12
    r15 = v3928;

    // 0x142022434: xor r15, r14
    r15 = t201;

    // 0x142022437: imul r15, r14
    r15 = t202;

    // 0x14202243b: mov rcx, r15
    rcx = v5629;

    // 0x14202243e: shr rcx, 0x3c
    rcx = t203;

    // 0x142022442: mov r13, r15
    r13 = v5629;

    // 0x142022445: shr r13, 0x20
    r13 = t204;

    // 0x142022449: shr r13, cl
    r13 = t205;

    // 0x142022456: xor rcx, rbx
    rcx = t206;

    // 0x142022459: xor r13, r15
    r13 = t207;

    // 0x14202245c: imul r13, r14
    r13 = t208;

    // 0x142022460: xor r13, rax
    r13 = t209;

    // 0x14202246d: xor rbx, r13
    rbx = t210;

    // 0x142022470: or rbx, rcx
    rbx = t211;

    // 0x14202247d: mov r15, r12
    r15 = v3928;

    // 0x142022480: xor r15, r14
    r15 = t212;

    // 0x142022483: imul r15, r14
    r15 = t213;

    // 0x142022487: mov rcx, r15
    rcx = v5712;

    // 0x14202248a: shr rcx, 0x3c
    rcx = t214;

    // 0x14202248e: mov r13, r15
    r13 = v5712;

    // 0x142022491: shr r13, 0x20
    r13 = t215;

    // 0x142022495: shr r13, cl
    r13 = t216;

    // 0x142022498: xor r13, r15
    r13 = t217;

    // 0x14202249b: imul r13, r14
    r13 = t218;

    // 0x14202249f: xor r13, rax
    r13 = t219;

    // 0x1420224ac: xor rcx, r13
    rcx = t220;

    // 0x1420224af: mov r15, qword ptr [rbp - 0x18]
    r15 = v3420;

    // 0x1420224c6: or rcx, rbx
    rcx = t221;

    // 0x1420224ce: sete cl
    rcx = t222;

    // 0x1420224d4: mov r14, rcx
    r14 = v5807;

    // 0x1420224e5: xor r12, rbx
    r12 = t223;

    // 0x1420224e8: imul r12, rbx
    r12 = t224;

    // 0x1420224ec: mov rcx, r12
    rcx = v5836;

    // 0x1420224ef: shr rcx, 0x3c
    rcx = t225;

    // 0x1420224f3: mov rsi, r12
    rsi = v5836;

    // 0x1420224f6: shr rsi, 0x20
    rsi = t226;

    // 0x1420224fa: shr rsi, cl
    rsi = t227;

    // 0x1420224fd: xor rsi, r12
    rsi = t228;

    // 0x142022500: imul rsi, rbx
    rsi = t229;

    // 0x142022504: xor rsi, rax
    rsi = t230;

    // 0x14202250e: mov rax, rsi
    rax = v5876;

    // 0x142022511: sub rax, r10
    rax = t231;

    // 0x142022514: sub rax, qword ptr [rbp - 0x30]
    rax = t232;

    // 0x142022518: sub rax, r11
    rax = t233;

    // 0x14202251b: sub rax, r9
    rax = v5912;

    // 0x14202251e: sub rax, rdi
    rax = v5920;

    // 0x142022521: add r10, qword ptr [rbp - 0xb8]
    r10 = t234;

    // 0x142022528: add r10, qword ptr [rbp - 0x38]
    r10 = t235;

    // 0x14202252c: add r10, r8
    r10 = v5944;

    // 0x14202252f: sub rax, rdx
    rax = v5928;

    // 0x142022532: add r10, rdx
    r10 = v5952;

    // 0x14202253f: add rcx, r10
    rcx = t236;

    // 0x14202254c: add rax, rdx
    rax = t237;

    // 0x142022553: add rcx, rax
    rcx = v5978;

    // 0x142022567: mov r13, qword ptr [rbp - 0x68]
    r13 = v4442;

    // 0x14202256b: and rax, r13
    rax = t238;

    // 0x14202256e: add rax, rax
    rax = t239;

    // 0x14202257b: add r15, r13
    r15 = t240;

    // 0x14202257e: mov rcx, r15
    rcx = v6040;

    // 0x142022581: sub r15, rax
    r15 = t241;

    // 0x14202258e: mov rax, qword ptr [rbp - 0x40]
    rax = v4258;

    // 0x142022592: imul r11, rax
    r11 = t242;

    // 0x1420225a0: imul rax, rdx
    rax = t243;

    // 0x1420225b5: mov rdx, r13
    rdx = v6021;

    // 0x1420225b8: and rdx, rax
    rdx = t244;

    // 0x1420225bb: and rcx, rax
    rcx = t245;

    // 0x1420225be: mov rsi, r13
    rsi = v6021;

    // 0x1420225c1: shr rsi, 0x23
    rsi = t246;

    // 0x1420225c5: mov rdi, r13
    rdi = v6021;

    // 0x1420225c8: shr rdi, 0x22
    rdi = t247;

    // 0x1420225cc: and edi, 0xb4d2af1
    rdi = t248;

    // 0x1420225d5: adc esi, 0
    rsi = t249;

    // 0x1420225d8: and r15, rax
    r15 = t250;

    // 0x1420225de: sbb esi, edi
    rsi = t251;

    // 0x1420225e0: add esi, 0x15a69578
    rsi = t252;

    // 0x1420225e6: shl rsi, 0x23
    rsi = t253;

    // 0x1420225ea: add r15, r11
    r15 = t254;

    // 0x1420225ed: add r15, rsi
    r15 = t255;

    // 0x1420225f0: mov rax, qword ptr [rbp - 0x70]
    rax = v3123;

    // 0x1420225f4: or rax, qword ptr [rbp - 0xb0]
    rax = t256;

    // 0x1420225ff: imul r15, rax
    r15 = t257;

    // 0x142022603: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4863;

    // 0x14202260a: or rcx, qword ptr [rbp - 0xa0]
    rcx = t258;

    // 0x142022615: sub r11, r15
    r11 = t259;

    // 0x142022618: mov rax, qword ptr [rbp - 0xc8]
    rax = v3257;

    // 0x14202261f: lea rbx, [r11 + rax]
    rbx = t260;

    // 0x142022623: imul rbx, rcx
    rbx = t261;

    // 0x142022627: mov rax, qword ptr [rbp - 0x60]
    rax = v5352;

    // 0x14202262b: or rax, qword ptr [rbp - 0x10]
    rax = v5168;

    // 0x142022638: mov eax, r13d
    rax = t262;

    // 0x14202263b: and eax, ecx
    rax = t263;

    // 0x14202263d: add eax, eax
    rax = t264;

    // 0x14202263f: lea edx, [rcx + r13]
    rdx = t265;

    // 0x142022648: and edx, edi
    rdx = t266;

    // 0x14202264a: neg eax
    rax = t267;

    // 0x14202264c: lea r10d, [rax + r13]
    r10 = t268;

    // 0x142022650: add r10d, 0xb164da
    r10 = t269;

    // 0x142022657: and r10d, edi
    r10 = t270;

    // 0x14202265a: mov r14, r13
    r14 = v6021;

    // 0x14202265d: shr r14, 0x19
    r14 = t271;

    // 0x142022661: mov rax, r13
    rax = v6021;

    // 0x142022664: shr rax, 0x18
    rax = t272;

    // 0x14202266f: mov r8d, eax
    r8 = t273;

    // 0x142022672: and r8d, 0x4b534a
    r8 = t274;

    // 0x14202267d: setb al
    rax = t275;

    // 0x142022686: seta r12b
    r12 = t276;

    // 0x14202268a: add r14d, eax
    r14 = t277;

    // 0x142022692: add ecx, r14d
    rcx = t278;

    // 0x142022695: mov esi, ecx
    rsi = t278;

    // 0x142022697: and esi, edi
    rsi = t279;

    // 0x142022699: sub ecx, r8d
    rcx = t280;

    // 0x14202269c: sub ecx, r12d
    rcx = t281;

    // 0x14202269f: and edi, ecx
    rdi = t282;

    // 0x1420226a1: shl rcx, 0x19
    rcx = t283;

    // 0x1420226a5: or r10, rcx
    r10 = t284;

    // 0x1420226a8: mov r9, r13
    r9 = v6021;

    // 0x1420226ab: shr r9, 0x32
    r9 = t285;

    // 0x1420226af: mov rdx, r13
    rdx = v6021;

    // 0x1420226b2: shr rdx, 0x31
    rdx = t286;

    // 0x1420226b6: and edx, 0x167c
    rdx = t287;

    // 0x1420226c5: sete cl
    rcx = t288;

    // 0x1420226c8: and ecx, eax
    rcx = t289;

    // 0x1420226d5: setb al
    rax = t290;

    // 0x1420226d8: or eax, ecx
    rax = t291;

    // 0x1420226de: seta cl
    rcx = t292;

    // 0x1420226e1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3635;

    // 0x1420226e8: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3853;

    // 0x1420226ef: mov r14, qword ptr [rbp - 0x28]
    r14 = v4142;

    // 0x1420226f9: or r8d, r12d
    r8 = t293;

    // 0x1420226fc: sete sil
    rsi = t294;

    // 0x142022700: and esi, r12d
    rsi = t295;

    // 0x142022703: or esi, ecx
    rsi = t296;

    // 0x142022705: or esi, edx
    rsi = t297;

    // 0x142022707: add eax, r9d
    rax = t298;

    // 0x14202270a: sub eax, esi
    rax = t299;

    // 0x142022716: and rcx, r10
    rcx = t300;

    // 0x142022719: add eax, 0x2b3e
    rax = t301;

    // 0x14202271e: shl rax, 0x32
    rax = t302;

    // 0x142022722: or rcx, rax
    rcx = t303;

    // 0x142022725: sub r11, rbx
    r11 = t304;

    // 0x142022728: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4299;

    // 0x14202272f: lea rax, [r11 + rsi]
    rax = t305;

    // 0x14202273d: imul rsi, rdx
    rsi = t306;

    // 0x142022741: add r15, qword ptr [rbp - 0xd8]
    r15 = t307;

    // 0x142022748: add r15, rbx
    r15 = t308;

    // 0x14202274b: add rsi, r11
    rsi = t309;

    // 0x14202274e: lea rdx, [r11 + rcx]
    rdx = t310;

    // 0x142022757: sub rax, rdx
    rax = v6700;

    // 0x14202275a: sub rsi, rdx
    rsi = v6724;

    // 0x14202275d: add r15, rdx
    r15 = v6716;

    // 0x142022765: sub rsi, rax
    rsi = v6746;

    // 0x142022768: add r15, rax
    r15 = v6754;

    // 0x142022770: add r15, rsi
    r15 = v6774;

    // 0x142022778: mov edx, r13d
    rdx = t311;

    // 0x14202277b: and edx, eax
    rdx = t312;

    // 0x14202277d: add edx, edx
    rdx = t313;

    // 0x14202277f: lea esi, [rax + r13]
    rsi = t314;

    // 0x142022788: and esi, edi
    rsi = t315;

    // 0x14202278a: neg edx
    rdx = t316;

    // 0x14202278c: add edx, r13d
    rdx = t317;

    // 0x14202278f: add edx, 0x556af1
    rdx = t318;

    // 0x142022795: and edx, edi
    rdx = t319;

    // 0x142022797: mov r8, r13
    r8 = v6021;

    // 0x14202279a: shr r8, 0x17
    r8 = t320;

    // 0x14202279e: and r8d, 0xff8e15f2
    r8 = t321;

    // 0x1420227aa: setb r9b
    r9 = t322;

    // 0x1420227b2: seta bl
    rbx = t323;

    // 0x1420227b5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6355;

    // 0x1420227bc: lea eax, [r9 + rsi]
    rax = t324;

    // 0x1420227c0: add eax, 0xffc70af9
    rax = t325;

    // 0x1420227c5: mov r10d, eax
    r10 = t325;

    // 0x1420227c8: and r10d, edi
    r10 = t326;

    // 0x1420227cb: sub eax, r8d
    rax = t327;

    // 0x1420227ce: sub eax, ebx
    rax = t328;

    // 0x1420227d0: and edi, eax
    rdi = t329;

    // 0x1420227d2: shl rax, 0x18
    rax = t330;

    // 0x1420227d6: or rdx, rax
    rdx = t331;

    // 0x1420227d9: lea r14d, [r9 + rsi]
    r14 = t332;

    // 0x1420227dd: mov r11, r13
    r11 = v6021;

    // 0x1420227e0: shr r11, 0x30
    r11 = t333;

    // 0x1420227e4: mov rsi, r13
    rsi = v6021;

    // 0x1420227e7: shr rsi, 0x2f
    rsi = t334;

    // 0x1420227eb: and esi, 0x1c721
    rsi = t335;

    // 0x1420227fb: setb r12b
    r12 = t336;

    // 0x142022808: sete al
    rax = t337;

    // 0x14202280b: and eax, r9d
    rax = t338;

    // 0x14202280e: or eax, r12d
    rax = t339;

    // 0x142022811: or r8d, ebx
    r8 = t340;

    // 0x142022814: neg r8d
    r8 = t341;

    // 0x142022821: sete r9b
    r9 = t342;

    // 0x142022825: and r9d, ebx
    r9 = t343;

    // 0x14202282d: seta bl
    rbx = t344;

    // 0x142022830: or ebx, r9d
    rbx = t345;

    // 0x142022833: add ebx, esi
    rbx = t346;

    // 0x142022835: add eax, r11d
    rax = t347;

    // 0x142022838: sub eax, ebx
    rax = t348;

    // 0x142022844: and r12, rdx
    r12 = t349;

    // 0x142022847: add eax, 0x6390
    rax = t350;

    // 0x14202284c: shl rax, 0x30
    rax = t351;

    // 0x142022850: or r12, rax
    r12 = t352;

    // 0x142022853: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4724;

    // 0x14202285a: or rsi, qword ptr [rbp - 0x110]
    rsi = t353;

    // 0x142022861: mov r8b, byte ptr [rbp - 1]
    r8 = t354;

    // 0x142022865: mov eax, r8d
    rax = t355;

    // 0x142022868: mov dl, byte ptr [rbp - 2]
    rdx = t356;

    // 0x14202286b: or al, dl
    rax = t357;

    // 0x14202286d: or rsi, qword ptr [rbp - 0x118]
    rsi = t358;

    // 0x142022874: setne bl
    rbx = t359;

    // 0x142022877: or bl, dl
    rbx = t359;

    // 0x142022879: and bl, al
    rbx = t360;

    // 0x14202287b: mov rax, qword ptr [rbp - 0x18]
    rax = v5807;

    // 0x14202287f: or rax, qword ptr [rbp - 0x20]
    rax = v5779;

    // 0x142022883: mov rdx, rax
    rdx = v7230;

    // 0x142022886: mov r11, rax
    r11 = v7230;

    // 0x14202288d: or rdx, qword ptr [rbp - 0x10]
    rdx = v5168;

    // 0x142022891: movzx eax, bl
    rax = t361;

    // 0x142022894: or rdx, rax
    rdx = v7261;

    // 0x142022897: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3349;

    // 0x14202289b: xor sil, 1
    rsi = t362;

    // 0x14202289f: mov al, byte ptr [rbp - 0x58]
    rax = t363;

    // 0x1420228a2: or sil, al
    rsi = t364;

    // 0x1420228a5: mov rdi, rsi
    rdi = v7281;

    // 0x1420228a8: mov ebx, r8d
    rbx = t365;

    // 0x1420228ab: or bl, al
    rbx = t366;

    // 0x1420228ad: mov esi, eax
    rsi = t367;

    // 0x1420228af: movzx r8d, dil
    r8 = t368;

    // 0x1420228b6: and r8d, eax
    r8 = t369;

    // 0x1420228b9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5352;

    // 0x1420228bd: or rdx, rdi
    rdx = v7263;

    // 0x1420228c0: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4271;

    // 0x1420228c7: sub rbx, r12
    rbx = t370;

    // 0x1420228ca: imul rbx, rdx
    rbx = t371;

    // 0x1420228ce: add rbx, r12
    rbx = t372;

    // 0x1420228d1: mov rax, qword ptr [rbp - 0xe8]
    rax = v5328;

    // 0x1420228e8: and eax, r8d
    rax = t373;

    // 0x1420228eb: or rax, r11
    rax = v7369;

    // 0x1420228ee: sub r13, rcx
    r13 = t374;

    // 0x1420228f1: imul r13, rax
    r13 = t375;

    // 0x1420228f5: add r13, rcx
    r13 = t376;

    // 0x142022906: mov r10, qword ptr [rbp - 0x50]
    r10 = v2807;

    // 0x14202290d: mov r9, qword ptr [rbp - 0x148]
    r9 = v4286;

    // 0x142022914: mov rcx, r9
    rcx = v7425;

    // 0x142022927: or r8, r11
    r8 = v7310;

    // 0x14202292a: or r8, rdi
    r8 = v7447;

    // 0x14202292d: imul r8, rsi
    r8 = t377;

    // 0x14202293e: add r14, r8
    r14 = t378;

    // 0x142022948: mov rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x14202294c: sub rax, rcx
    rax = v7496;

    // 0x14202294f: imul rax, rdx
    rax = t379;

    // 0x142022968: mov rax, qword ptr [rbp - 0xc0]
    rax = v3335;

    // 0x14202296f: sub rax, rcx
    rax = t380;

    // 0x14202297c: add rax, r9
    rax = t381;

    // 0x14202297f: mov r10, qword ptr [rbp - 0x30]
    r10 = v6226;

    // 0x142022983: or r10, qword ptr [rbp - 0x38]
    r10 = t382;

    // 0x142022987: imul r10, rax
    r10 = t383;

    // 0x142022995: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5049;

    // 0x14202299c: mov r13, rdi
    r13 = v7576;

    // 0x14202299f: xor r13, r11
    r13 = v7574;

    // 0x1420229a6: mov rcx, r13
    rcx = v7587;

    // 0x1420229ad: mov rsi, r13
    rsi = v7587;

    // 0x1420229c1: mov r8, rdi
    r8 = v7576;

    // 0x1420229c4: xor r8, rdx
    r8 = v7616;

    // 0x1420229cb: mov rcx, r8
    rcx = v7627;

    // 0x1420229d2: mov rax, r8
    rax = v7627;

    // 0x142022a04: mov rsi, rdi
    rsi = v7576;

    // 0x142022a07: xor rsi, rdx
    rsi = v7694;

    // 0x142022a0e: mov rcx, rsi
    rcx = v7705;

    // 0x142022a15: mov r11, rsi
    r11 = v7705;

    // 0x142022a40: xor rdi, rdx
    rdi = v7761;

    // 0x142022a47: mov rcx, rdi
    rcx = v7770;

    // 0x142022a4e: mov r13, rdi
    r13 = v7770;

    // 0x142022a58: or rsi, r8
    rsi = v7687;

    // 0x142022a72: mov r8, qword ptr [rbp - 0x58]
    r8 = v7483;

    // 0x142022a76: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7506;

    // 0x142022a7a: add rdx, r8
    rdx = v7835;

    // 0x142022a7f: or rax, rsi
    rax = v7799;

    // 0x142022a82: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x142022a89: mov r13, qword ptr [rbp - 0xe0]
    r13 = v6000;

    // 0x142022a9b: mov rax, qword ptr [rbp - 0x68]
    rax = v7395;

    // 0x142022ab7: add r10, qword ptr [rbp - 0x48]
    r10 = t384;

    // 0x142022abb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3335;

    // 0x142022ac2: and rdx, 0xffffffffffffff00
    rdx = t385;

    // 0x142022ac9: sub rdx, r10
    rdx = t386;

    // 0x142022acc: add rdx, r9
    rdx = t387;

    // 0x142022acf: add rdx, rcx
    rdx = v7958;

    // 0x142022ae0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5155;

    // 0x142022aeb: sub rcx, r10
    rcx = t388;

    // 0x142022aee: sub rcx, rdi
    rcx = v7989;

    // 0x142022afb: add rax, rcx
    rax = t389;

    // 0x142022b06: sub r9, r10
    r9 = t390;

    // 0x142022b17: lea rsi, [r9 + r8]
    rsi = v8019;

    // 0x142022b1b: add rcx, r9
    rcx = v8019;

    // 0x142022b1e: sub rdx, rdi
    rdx = v7966;

    // 0x142022b21: sub rsi, rdi
    rsi = v8033;

    // 0x142022b24: sub rcx, rdi
    rcx = v8035;

    // 0x142022b27: add rdi, r10
    rdi = v7933;

    // 0x142022b2a: sub rdx, rax
    rdx = v8043;

    // 0x142022b2d: sub rsi, rax
    rsi = v8051;

    // 0x142022b30: sub rcx, rax
    rcx = v8059;

    // 0x142022b33: add rdi, rax
    rdi = v8067;

    // 0x142022b36: mov r9, qword ptr [rbp - 0x60]
    r9 = v5352;

    // 0x142022b3e: sub rsi, rdx
    rsi = v8083;

    // 0x142022b41: sub rcx, rdx
    rcx = v8091;

    // 0x142022b44: add rdi, rdx
    rdi = v8099;

    // 0x142022b47: mov r10, qword ptr [rbp - 0x20]
    r10 = v5779;

    // 0x142022b4f: sub rcx, rsi
    rcx = v8121;

    // 0x142022b52: add rdi, rsi
    rdi = v8129;

    // 0x142022b5f: add rax, rdi
    rax = t391;

    // 0x142022b62: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5807;

    // 0x142022b6a: add rax, rcx
    rax = v8161;

    // 0x142022b74: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5049;

    // 0x142022b7b: mov rax, qword ptr [rbp - 0x150]
    rax = v4312;

    // 0x142022b82: sub rcx, rax
    rcx = t392;

    // 0x142022b85: imul rcx, qword ptr [rbp - 0x38]
    rcx = t393;

    // 0x142022b8a: add rcx, rax
    rcx = t394;

    // 0x142022b8d: sub r12, rcx
    r12 = t395;

    // 0x142022b90: imul r12, qword ptr [rbp - 0x30]
    r12 = t396;

    // 0x142022b95: mov rax, qword ptr [rbp - 0xc8]
    rax = v3257;

    // 0x142022b9c: sub rax, rcx
    rax = t397;

    // 0x142022b9f: mov rsi, rcx
    rsi = v8210;

    // 0x142022ba2: sub rax, r12
    rax = t398;

    // 0x142022baa: mov rcx, rax
    rcx = v8250;

    // 0x142022bad: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4271;

    // 0x142022bb4: sub rdx, rsi
    rdx = t399;

    // 0x142022bb7: lea rax, [rsi + r12]
    rax = t400;

    // 0x142022bbb: sub rdx, r12
    rdx = t401;

    // 0x142022bbe: add rax, rcx
    rax = v8266;

    // 0x142022bc1: sub rdx, rcx
    rdx = v8268;

    // 0x142022bc9: add rdx, rax
    rdx = v8276;

    // 0x142022be8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5876;

    // 0x142022bef: sub rcx, rax
    rcx = v8329;

    // 0x142022bfc: add rcx, rdx
    rcx = t402;

    // 0x142022bff: mov rdx, rcx
    rdx = v8341;

    // 0x142022c02: add rax, qword ptr [rbp - 0xb8]
    rax = v4245;

    // 0x142022c1a: add rcx, rdx
    rcx = v8361;

    // 0x142022c2e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3123;

    // 0x142022c32: imul rax, rdx
    rax = t403;

    // 0x142022c40: imul rcx, rdx
    rcx = t404;

    // 0x142022c4e: add rdx, rcx
    rdx = t405;

    // 0x142022c51: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t406;

    // 0x142022c59: sub rcx, rdx
    rcx = t407;

    // 0x142022c66: add rsi, rcx
    rsi = t408;

    // 0x142022c69: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v8430;

    // 0x142022c71: mov r8, qword ptr [rbp - 0x10]
    r8 = v5168;

    // 0x142022c75: or r8, qword ptr [rbp - 0x90]
    r8 = v4863;

    // 0x142022c7c: sub rcx, rsi
    rcx = t409;

    // 0x142022c89: add rdi, rcx
    rdi = t410;

    // 0x142022c8c: imul rdi, r8
    rdi = t411;

    // 0x142022c90: sub rcx, rdi
    rcx = t412;

    // 0x142022c93: mov r8, r9
    r8 = v8107;

    // 0x142022c9a: sub rcx, r8
    rcx = v8473;

    // 0x142022c9d: mov r9, r8
    r9 = v8483;

    // 0x142022caa: add r8, rcx
    r8 = t413;

    // 0x142022cb1: sub rcx, r8
    rcx = v8487;

    // 0x142022cb8: add rax, qword ptr [rbp - 0x158]
    rax = t414;

    // 0x142022cbf: add rax, rdx
    rax = t415;

    // 0x142022cc2: add rax, rsi
    rax = t416;

    // 0x142022cc5: add rax, rdi
    rax = t417;

    // 0x142022cc8: add rax, r9
    rax = v8547;

    // 0x142022ccb: add rax, r8
    rax = v8555;

    // 0x142022cce: add rax, rcx
    rax = v8563;

    // 0x142022cdb: add rcx, rax
    rcx = t418;

    // 0x142022cde: add rcx, r13
    rcx = t419;

    // 0x142022ce1: mov r12, r11
    r12 = v7859;

    // 0x142022ceb: pop rbp
    rbp = v2057;

    // 0x1403af8a7: mov rsp, r12
    rsp = v8597;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6786;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7340;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7896;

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
    rax = v7475;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7837;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8175;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8296;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000f69e: mov rax, rcx
    rax = v8625;

    // 0x14000f6a1: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000f6ab: mov r9, rdx
    r9 = v8681;

    // 0x14000f6ae: imul r9, r8
    r9 = t420;

    // 0x14000f6b2: mov r10, r9
    r10 = v8741;

    // 0x14000f6b5: shr r10, 0x20
    r10 = t421;

    // 0x14000f6b9: mov rcx, r9
    rcx = v8741;

    // 0x14000f6bc: shr rcx, 0x3c
    rcx = t422;

    // 0x14000f6c0: shr r10, cl
    r10 = t423;

    // 0x14000f6c3: xor r10, r9
    r10 = t424;

    // 0x14000f6c6: imul r10, r8
    r10 = t425;

    // 0x14000f6ca: xor r10, rdx
    r10 = t426;

    // 0x14000f6cd: mov bl, byte ptr [rax + 8]
    rbx = t427;

    // 0x14000f6d0: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000f6e3: imul rax, r10
    rax = t428;

    // 0x14000f6f1: xor rcx, rdx
    rcx = t429;

    // 0x14000f6f4: xor rcx, rax
    rcx = t430;

    // 0x14000f701: imul rax, r10
    rax = t431;

    // 0x14000f70c: sub rdx, rax
    rdx = t432;

    // 0x14000f70f: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t440;
    *(uint8_t*)0x7fff001fee76 = t441;
    *(uint8_t*)0x7fff001fee75 = t442;
    *(uint8_t*)0x7fff001fee74 = t443;
    *(uint8_t*)0x7fff001fee73 = t444;
    *(uint8_t*)0x7fff001fee72 = t445;
    *(uint8_t*)0x7fff001fee71 = t446;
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
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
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
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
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
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t475;
    *(uint8_t*)0x7fff001fef3e = t476;
    *(uint8_t*)0x7fff001fef3d = t477;
    *(uint8_t*)0x7fff001fef3c = t478;
    *(uint8_t*)0x7fff001fef3b = t479;
    *(uint8_t*)0x7fff001fef3a = t480;
    *(uint8_t*)0x7fff001fef39 = t481;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t482;
    *(uint8_t*)0x7fff001fef46 = t483;
    *(uint8_t*)0x7fff001fef45 = t484;
    *(uint8_t*)0x7fff001fef44 = t485;
    *(uint8_t*)0x7fff001fef43 = t486;
    *(uint8_t*)0x7fff001fef42 = t487;
    *(uint8_t*)0x7fff001fef41 = t488;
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
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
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
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t503;
    *(uint8_t*)0x7fff001fef9e = t504;
    *(uint8_t*)0x7fff001fef9d = t505;
    *(uint8_t*)0x7fff001fef9c = t506;
    *(uint8_t*)0x7fff001fef9b = t507;
    *(uint8_t*)0x7fff001fef9a = t508;
    *(uint8_t*)0x7fff001fef99 = t509;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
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

    // 0x1403fb0c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dd009: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dd01a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142021aca: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142021ae5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t517;
    *(uint8_t*)0x7fff001fedbe = t518;
    *(uint8_t*)0x7fff001fedbd = t519;
    *(uint8_t*)0x7fff001fedbc = t520;
    *(uint8_t*)0x7fff001fedbb = t521;
    *(uint8_t*)0x7fff001fedba = t522;
    *(uint8_t*)0x7fff001fedb9 = t523;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x142021b12: mov r13d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x142021bfe: cmp r11, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x142021c09: and edx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x142021c0f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t527;
    *(uint8_t*)0x7fff001fedc6 = t528;
    *(uint8_t*)0x7fff001fedc5 = t529;
    *(uint8_t*)0x7fff001fedc4 = t530;
    *(uint8_t*)0x7fff001fedc3 = t531;
    *(uint8_t*)0x7fff001fedc2 = t532;
    *(uint8_t*)0x7fff001fedc1 = t533;
    *(uint64_t*)0x7fff001fedc0 = v3123;

    // 0x142021c1d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x116c739986b5e183;

    // 0x142021c20: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142021c31: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x116c739986b5e184;

    // 0x142021c38: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3176;

    // 0x142021c5c: cmp r8, r10
    *(bytes<0>*)<sym> = 0xca54643eaf6f398b;

    // 0x142021c6f: cmp r8, r10
    *(bytes<0>*)<sym> = 0xca54643eaf6f398c;

    // 0x142021c8d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x142021c98: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t534;
    *(uint8_t*)0x7fff001fed6e = t535;
    *(uint8_t*)0x7fff001fed6d = t536;
    *(uint8_t*)0x7fff001fed6c = t537;
    *(uint8_t*)0x7fff001fed6b = t538;
    *(uint8_t*)0x7fff001fed6a = t539;
    *(uint8_t*)0x7fff001fed69 = t540;
    *(uint64_t*)0x7fff001fed68 = v3257;

    // 0x142021cc7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t541;
    *(uint8_t*)0x7fff001fed76 = t542;
    *(uint8_t*)0x7fff001fed75 = t543;
    *(uint8_t*)0x7fff001fed74 = t544;
    *(uint8_t*)0x7fff001fed73 = t545;
    *(uint8_t*)0x7fff001fed72 = t546;
    *(uint8_t*)0x7fff001fed71 = t547;
    *(uint64_t*)0x7fff001fed70 = v3335;

    // 0x142021cce: shr eax, 0x1f
    *(bytes<0>*)<sym> = t548;

    // 0x142021cd1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t549;
    *(uint8_t*)0x7fff001fedee = t550;
    *(uint8_t*)0x7fff001feded = t551;
    *(uint8_t*)0x7fff001fedec = t552;
    *(uint8_t*)0x7fff001fedeb = t553;
    *(uint8_t*)0x7fff001fedea = t554;
    *(uint8_t*)0x7fff001fede9 = t555;
    *(uint64_t*)0x7fff001fede8 = v3349;

    // 0x142021d00: cmp r8, r11
    *(bytes<0>*)<sym> = 0xa578548df449c53e;

    // 0x142021d9f: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3401;

    // 0x142021daa: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t556;
    *(uint8_t*)0x7fff001fecf6 = t557;
    *(uint8_t*)0x7fff001fecf5 = t558;
    *(uint8_t*)0x7fff001fecf4 = t559;
    *(uint8_t*)0x7fff001fecf3 = t560;
    *(uint8_t*)0x7fff001fecf2 = t561;
    *(uint8_t*)0x7fff001fecf1 = t562;
    *(uint64_t*)0x7fff001fecf0 = v3635;

    // 0x142021dc1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t563;
    *(uint8_t*)0x7fff001fee0e = t564;
    *(uint8_t*)0x7fff001fee0d = t565;
    *(uint8_t*)0x7fff001fee0c = t566;
    *(uint8_t*)0x7fff001fee0b = t567;
    *(uint8_t*)0x7fff001fee0a = t568;
    *(uint8_t*)0x7fff001fee09 = t569;
    *(uint64_t*)0x7fff001fee08 = v3664;

    // 0x142021ddf: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x66;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0xe0;
    *(uint8_t*)0x7fff001fede4 = 0x7e;
    *(uint8_t*)0x7fff001fede3 = 0x7d;
    *(uint8_t*)0x7fff001fede2 = 0xe0;
    *(uint8_t*)0x7fff001fede1 = 0xd9;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x142021e49: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3810;

    // 0x142021e6a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0xf6;
    *(uint64_t*)0x7fff001fed10 = v3853;

    // 0x142021f52: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3420;

    // 0x142021f62: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4142;

    // 0x142021fad: cmp r14, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x142021fb3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x17;
    *(uint8_t*)0x7fff001fed7e = 0x37;
    *(uint8_t*)0x7fff001fed7d = 0x82;
    *(uint8_t*)0x7fff001fed7c = 0x2c;
    *(uint8_t*)0x7fff001fed7b = 0xf2;
    *(uint8_t*)0x7fff001fed7a = 0x95;
    *(uint8_t*)0x7fff001fed79 = 0xd1;
    *(uint64_t*)0x7fff001fed78 = v4245;

    // 0x142021fbe: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t571;
    *(uint8_t*)0x7fff001fedf6 = t572;
    *(uint8_t*)0x7fff001fedf5 = t573;
    *(uint8_t*)0x7fff001fedf4 = t574;
    *(uint8_t*)0x7fff001fedf3 = t575;
    *(uint8_t*)0x7fff001fedf2 = t576;
    *(uint8_t*)0x7fff001fedf1 = t577;
    *(uint64_t*)0x7fff001fedf0 = v4258;

    // 0x142021fc6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4271;

    // 0x142021fdb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4286;

    // 0x142021fe9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t578;
    *(uint8_t*)0x7fff001fed2e = t579;
    *(uint8_t*)0x7fff001fed2d = t580;
    *(uint8_t*)0x7fff001fed2c = t581;
    *(uint8_t*)0x7fff001fed2b = t582;
    *(uint8_t*)0x7fff001fed2a = t583;
    *(uint8_t*)0x7fff001fed29 = t584;
    *(uint64_t*)0x7fff001fed28 = v4299;

    // 0x142021ff7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t585;
    *(uint8_t*)0x7fff001fece6 = t586;
    *(uint8_t*)0x7fff001fece5 = t587;
    *(uint8_t*)0x7fff001fece4 = t588;
    *(uint8_t*)0x7fff001fece3 = t589;
    *(uint8_t*)0x7fff001fece2 = t590;
    *(uint8_t*)0x7fff001fece1 = t591;
    *(uint64_t*)0x7fff001fece0 = v4312;

    // 0x14202200a: and ecx, esi
    *(bytes<0>*)<sym> = t592;

    // 0x14202200f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t593;
    *(uint8_t*)0x7fff001fed86 = t594;
    *(uint8_t*)0x7fff001fed85 = t595;
    *(uint8_t*)0x7fff001fed84 = t596;
    *(uint8_t*)0x7fff001fed83 = t597;
    *(uint8_t*)0x7fff001fed82 = t598;
    *(uint8_t*)0x7fff001fed81 = t599;
    *(uint64_t*)0x7fff001fed80 = v4332;

    // 0x1420220ec: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t600;
    *(uint8_t*)0x7fff001fed1e = t601;
    *(uint8_t*)0x7fff001fed1d = t602;
    *(uint8_t*)0x7fff001fed1c = t603;
    *(uint8_t*)0x7fff001fed1b = t604;
    *(uint8_t*)0x7fff001fed1a = t605;
    *(uint8_t*)0x7fff001fed19 = t606;
    *(uint64_t*)0x7fff001fed18 = v4591;

    // 0x14202210d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t607;
    *(uint8_t*)0x7fff001fed26 = t608;
    *(uint8_t*)0x7fff001fed25 = t609;
    *(uint8_t*)0x7fff001fed24 = t610;
    *(uint8_t*)0x7fff001fed23 = t611;
    *(uint8_t*)0x7fff001fed22 = t612;
    *(uint8_t*)0x7fff001fed21 = t613;
    *(uint64_t*)0x7fff001fed20 = v4631;

    // 0x142022124: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t614;
    *(uint8_t*)0x7fff001fedce = t615;
    *(uint8_t*)0x7fff001fedcd = t616;
    *(uint8_t*)0x7fff001fedcc = t617;
    *(uint8_t*)0x7fff001fedcb = t618;
    *(uint8_t*)0x7fff001fedca = t619;
    *(uint8_t*)0x7fff001fedc9 = t620;
    *(uint64_t*)0x7fff001fedc8 = v4442;

    // 0x14202215a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t621;
    *(uint8_t*)0x7fff001fed36 = t622;
    *(uint8_t*)0x7fff001fed35 = t623;
    *(uint8_t*)0x7fff001fed34 = t624;
    *(uint8_t*)0x7fff001fed33 = t625;
    *(uint8_t*)0x7fff001fed32 = t626;
    *(uint8_t*)0x7fff001fed31 = t627;
    *(uint64_t*)0x7fff001fed30 = v4724;

    // 0x14202216b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1e;

    // 0x142022178: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4763;

    // 0x1420221c6: and edi, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x1420221cc: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t629;
    *(uint8_t*)0x7fff001feda6 = t630;
    *(uint8_t*)0x7fff001feda5 = t631;
    *(uint8_t*)0x7fff001feda4 = t632;
    *(uint8_t*)0x7fff001feda3 = t633;
    *(uint8_t*)0x7fff001feda2 = t634;
    *(uint8_t*)0x7fff001feda1 = t635;
    *(uint64_t*)0x7fff001feda0 = v4863;

    // 0x1420222b4: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5142;

    // 0x1420222be: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5155;

    // 0x1420222c8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5168;

    // 0x1420222d0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t636;
    *(uint8_t*)0x7fff001fedfe = t637;
    *(uint8_t*)0x7fff001fedfd = t638;
    *(uint8_t*)0x7fff001fedfc = t639;
    *(uint8_t*)0x7fff001fedfb = t640;
    *(uint8_t*)0x7fff001fedfa = t641;
    *(uint8_t*)0x7fff001fedf9 = t642;
    *(uint64_t*)0x7fff001fedf8 = v5186;

    // 0x1420222d7: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t643;
    *(uint8_t*)0x7fff001fee06 = t644;
    *(uint8_t*)0x7fff001fee05 = t645;
    *(uint8_t*)0x7fff001fee04 = t646;
    *(uint8_t*)0x7fff001fee03 = t647;
    *(uint8_t*)0x7fff001fee02 = t648;
    *(uint8_t*)0x7fff001fee01 = t649;
    *(uint64_t*)0x7fff001fee00 = v4791;

    // 0x1420222f3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xfb;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xdd;
    *(uint8_t*)0x7fff001fed42 = 0xbf;
    *(uint8_t*)0x7fff001fed41 = 0xf5;
    *(uint64_t*)0x7fff001fed40 = v5228;

    // 0x14202230d: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5049;

    // 0x142022346: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xf2;
    *(uint8_t*)0x7fff001fed4e = 0x81;
    *(uint8_t*)0x7fff001fed4d = 0x4;
    *(uint8_t*)0x7fff001fed4c = 0xc7;
    *(uint8_t*)0x7fff001fed4b = 0xcb;
    *(uint8_t*)0x7fff001fed4a = 0x3;
    *(uint8_t*)0x7fff001fed49 = 0x85;
    *(uint64_t*)0x7fff001fed48 = v5328;

    // 0x14202235e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5352;

    // 0x142022391: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xc9;
    *(uint8_t*)0x7fff001fecfe = 0x88;
    *(uint8_t*)0x7fff001fecfd = 0xb3;
    *(uint8_t*)0x7fff001fecfc = 0xc7;
    *(uint8_t*)0x7fff001fecfb = 0x82;
    *(uint8_t*)0x7fff001fecfa = 0x34;
    *(uint8_t*)0x7fff001fecf9 = 0x79;
    *(uint64_t*)0x7fff001fecf8 = v5423;

    // 0x1420224be: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5779;

    // 0x1420224d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5807;

    // 0x142022507: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t650;
    *(uint8_t*)0x7fff001fed3e = t651;
    *(uint8_t*)0x7fff001fed3d = t652;
    *(uint8_t*)0x7fff001fed3c = t653;
    *(uint8_t*)0x7fff001fed3b = t654;
    *(uint8_t*)0x7fff001fed3a = t655;
    *(uint8_t*)0x7fff001fed39 = t656;
    *(uint64_t*)0x7fff001fed38 = v5876;

    // 0x142022556: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t657;
    *(uint8_t*)0x7fff001fed56 = t658;
    *(uint8_t*)0x7fff001fed55 = t659;
    *(uint8_t*)0x7fff001fed54 = t660;
    *(uint8_t*)0x7fff001fed53 = t661;
    *(uint8_t*)0x7fff001fed52 = t662;
    *(uint8_t*)0x7fff001fed51 = t663;
    *(uint64_t*)0x7fff001fed50 = v6000;

    // 0x1420225a4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t664;
    *(uint8_t*)0x7fff001fed5e = t665;
    *(uint8_t*)0x7fff001fed5d = t666;
    *(uint8_t*)0x7fff001fed5c = t667;
    *(uint8_t*)0x7fff001fed5b = t668;
    *(uint8_t*)0x7fff001fed5a = t669;
    *(uint8_t*)0x7fff001fed59 = t670;
    *(uint64_t*)0x7fff001fed58 = v6068;

    // 0x1420225cc: and edi, 0xb4d2af1
    *(bytes<0>*)<sym> = t671;

    // 0x1420225d2: cmp rcx, rdx
    *(bytes<0>*)<sym> = t672;

    // 0x1420225d5: adc esi, 0
    *(bytes<0>*)<sym> = t673;

    // 0x1420225db: cmp rcx, r15
    *(bytes<0>*)<sym> = t674;

    // 0x1420225de: sbb esi, edi
    *(bytes<0>*)<sym> = t675;

    // 0x1420225e0: add esi, 0x15a69578
    *(bytes<0>*)<sym> = t676;

    // 0x1420225fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t677;
    *(uint8_t*)0x7fff001fedfe = t678;
    *(uint8_t*)0x7fff001fedfd = t679;
    *(uint8_t*)0x7fff001fedfc = t680;
    *(uint8_t*)0x7fff001fedfb = t681;
    *(uint8_t*)0x7fff001fedfa = t682;
    *(uint8_t*)0x7fff001fedf9 = t683;
    *(uint64_t*)0x7fff001fedf8 = v6202;

    // 0x142022611: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v6226;

    // 0x14202262f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6262;

    // 0x142022638: mov eax, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x14202263b: and eax, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x14202263d: add eax, eax
    *(bytes<0>*)<sym> = t693;

    // 0x14202263f: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t694;

    // 0x142022648: and edx, edi
    *(bytes<0>*)<sym> = t695;

    // 0x14202264a: neg eax
    *(bytes<0>*)<sym> = t696;

    // 0x14202264c: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t697;

    // 0x142022650: add r10d, 0xb164da
    *(bytes<0>*)<sym> = t698;

    // 0x142022657: and r10d, edi
    *(bytes<0>*)<sym> = t699;

    // 0x142022668: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t700;
    *(uint8_t*)0x7fff001fed66 = t701;
    *(uint8_t*)0x7fff001fed65 = t702;
    *(uint8_t*)0x7fff001fed64 = t703;
    *(uint8_t*)0x7fff001fed63 = t704;
    *(uint8_t*)0x7fff001fed62 = t705;
    *(uint8_t*)0x7fff001fed61 = t706;
    *(uint64_t*)0x7fff001fed60 = v6355;

    // 0x14202266f: mov r8d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x142022672: and r8d, 0x4b534a
    *(bytes<0>*)<sym> = t708;

    // 0x14202267b: cmp edx, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x142022683: cmp r10d, edx
    *(bytes<0>*)<sym> = t710;

    // 0x14202268a: add r14d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x142022692: add ecx, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x142022697: and esi, edi
    *(bytes<0>*)<sym> = t713;

    // 0x142022699: sub ecx, r8d
    *(bytes<0>*)<sym> = t714;

    // 0x14202269c: sub ecx, r12d
    *(bytes<0>*)<sym> = t715;

    // 0x14202269f: and edi, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x1420226b6: and edx, 0x167c
    *(bytes<0>*)<sym> = t717;

    // 0x1420226be: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t718;

    // 0x1420226c8: and ecx, eax
    *(bytes<0>*)<sym> = t719;

    // 0x1420226d2: cmp esi, r14d
    *(bytes<0>*)<sym> = t720;

    // 0x1420226d8: or eax, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x1420226dc: cmp edi, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1420226f3: mov qword ptr [r14 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf6;
    *(uint64_t*)0x7fff001ff008 = v6584;

    // 0x1420226f9: or r8d, r12d
    *(bytes<0>*)<sym> = t723;

    // 0x142022700: and esi, r12d
    *(bytes<0>*)<sym> = t724;

    // 0x142022703: or esi, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x142022705: or esi, edx
    *(bytes<0>*)<sym> = t726;

    // 0x142022707: add eax, r9d
    *(bytes<0>*)<sym> = t727;

    // 0x14202270a: sub eax, esi
    *(bytes<0>*)<sym> = t728;

    // 0x142022719: add eax, 0x2b3e
    *(bytes<0>*)<sym> = t729;

    // 0x142022778: mov edx, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x14202277b: and edx, eax
    *(bytes<0>*)<sym> = t730;

    // 0x14202277d: add edx, edx
    *(bytes<0>*)<sym> = t731;

    // 0x14202277f: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t732;

    // 0x142022788: and esi, edi
    *(bytes<0>*)<sym> = t733;

    // 0x14202278a: neg edx
    *(bytes<0>*)<sym> = t734;

    // 0x14202278c: add edx, r13d
    *(bytes<0>*)<sym> = t735;

    // 0x14202278f: add edx, 0x556af1
    *(bytes<0>*)<sym> = t736;

    // 0x142022795: and edx, edi
    *(bytes<0>*)<sym> = t737;

    // 0x14202279e: and r8d, 0xff8e15f2
    *(bytes<0>*)<sym> = t738;

    // 0x1420227a8: cmp esi, eax
    *(bytes<0>*)<sym> = t739;

    // 0x1420227b0: cmp edx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x1420227bc: lea eax, [r9 + rsi]
    *(bytes<0>*)<sym> = t741;

    // 0x1420227c0: add eax, 0xffc70af9
    *(bytes<0>*)<sym> = t742;

    // 0x1420227c8: and r10d, edi
    *(bytes<0>*)<sym> = t743;

    // 0x1420227cb: sub eax, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x1420227ce: sub eax, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x1420227d0: and edi, eax
    *(bytes<0>*)<sym> = t746;

    // 0x1420227d9: lea r14d, [r9 + rsi]
    *(bytes<0>*)<sym> = t741;

    // 0x1420227eb: and esi, 0x1c721
    *(bytes<0>*)<sym> = t747;

    // 0x1420227f4: cmp r10d, 0xc70af9
    *(bytes<0>*)<sym> = t748;

    // 0x142022801: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t749;

    // 0x14202280b: and eax, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x14202280e: or eax, r12d
    *(bytes<0>*)<sym> = t751;

    // 0x142022811: or r8d, ebx
    *(bytes<0>*)<sym> = t752;

    // 0x142022814: neg r8d
    *(bytes<0>*)<sym> = t753;

    // 0x14202281a: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t754;

    // 0x142022825: and r9d, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x14202282a: cmp edi, r10d
    *(bytes<0>*)<sym> = t756;

    // 0x142022830: or ebx, r9d
    *(bytes<0>*)<sym> = t757;

    // 0x142022833: add ebx, esi
    *(bytes<0>*)<sym> = t758;

    // 0x142022835: add eax, r11d
    *(bytes<0>*)<sym> = t759;

    // 0x142022838: sub eax, ebx
    *(bytes<0>*)<sym> = t760;

    // 0x142022847: add eax, 0x6390
    *(bytes<0>*)<sym> = t761;

    // 0x142022865: mov eax, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x142022889: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7230;

    // 0x142022891: movzx eax, bl
    *(bytes<0>*)<sym> = t763;
    *(bytes<0>*)<sym> = t764;

    // 0x1420228a8: mov ebx, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x1420228ad: mov esi, eax
    *(bytes<0>*)<sym> = t765;

    // 0x1420228af: movzx r8d, dil
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x1420228b6: and r8d, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1420228e8: and eax, r8d
    *(bytes<0>*)<sym> = t769;

    // 0x1420228f8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t770;
    *(uint8_t*)0x7fff001fedce = t771;
    *(uint8_t*)0x7fff001fedcd = t772;
    *(uint8_t*)0x7fff001fedcc = t773;
    *(uint8_t*)0x7fff001fedcb = t774;
    *(uint8_t*)0x7fff001fedca = t775;
    *(uint8_t*)0x7fff001fedc9 = t776;
    *(uint64_t*)0x7fff001fedc8 = v7395;

    // 0x142022944: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7483;

    // 0x142022953: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t777;
    *(uint8_t*)0x7fff001fedbe = t778;
    *(uint8_t*)0x7fff001fedbd = t779;
    *(uint8_t*)0x7fff001fedbc = t780;
    *(uint8_t*)0x7fff001fedbb = t781;
    *(uint8_t*)0x7fff001fedba = t782;
    *(uint8_t*)0x7fff001fedb9 = t783;
    *(uint64_t*)0x7fff001fedb8 = v7506;

    // 0x142022964: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xd4;
    *(uint8_t*)0x7fff001fedee = 0xd5;
    *(uint8_t*)0x7fff001feded = 0xd5;
    *(uint8_t*)0x7fff001fedec = 0x1e;
    *(uint8_t*)0x7fff001fedeb = 0x12;
    *(uint8_t*)0x7fff001fedea = 0x27;
    *(uint8_t*)0x7fff001fede9 = 0xcb;
    *(uint64_t*)0x7fff001fede8 = v7523;

    // 0x142022a90: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t784;
    *(uint8_t*)0x7fff001fee46 = t785;
    *(uint8_t*)0x7fff001fee45 = t786;
    *(uint8_t*)0x7fff001fee44 = t787;
    *(uint8_t*)0x7fff001fee43 = t788;
    *(uint8_t*)0x7fff001fee42 = t789;
    *(uint8_t*)0x7fff001fee41 = t790;
    *(uint64_t*)0x7fff001fee40 = v7861;

    // 0x142022a93: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t791;
    *(uint8_t*)0x7fff001fee4e = t792;
    *(uint8_t*)0x7fff001fee4d = t793;
    *(uint8_t*)0x7fff001fee4c = t794;
    *(uint8_t*)0x7fff001fee4b = t795;
    *(uint8_t*)0x7fff001fee4a = t796;
    *(uint8_t*)0x7fff001fee49 = t797;
    *(uint64_t*)0x7fff001fee48 = v6786;

    // 0x142022a97: mov qword ptr [r11 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t798;
    *(uint8_t*)0x7fff001fee8e = t799;
    *(uint8_t*)0x7fff001fee8d = t800;
    *(uint8_t*)0x7fff001fee8c = t801;
    *(uint8_t*)0x7fff001fee8b = t802;
    *(uint8_t*)0x7fff001fee8a = t803;
    *(uint8_t*)0x7fff001fee89 = t804;
    *(uint64_t*)0x7fff001fee88 = v7340;

    // 0x142022a9f: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t805;
    *(uint8_t*)0x7fff001feece = t806;
    *(uint8_t*)0x7fff001feecd = t807;
    *(uint8_t*)0x7fff001feecc = t808;
    *(uint8_t*)0x7fff001feecb = t809;
    *(uint8_t*)0x7fff001feeca = t810;
    *(uint8_t*)0x7fff001feec9 = t811;
    *(uint64_t*)0x7fff001feec8 = v7896;

    // 0x142022aa6: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t812;
    *(uint8_t*)0x7fff001fef36 = t813;
    *(uint8_t*)0x7fff001fef35 = t814;
    *(uint8_t*)0x7fff001fef34 = t815;
    *(uint8_t*)0x7fff001fef33 = t816;
    *(uint8_t*)0x7fff001fef32 = t817;
    *(uint8_t*)0x7fff001fef31 = t818;
    *(uint64_t*)0x7fff001fef30 = v7475;

    // 0x142022aad: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t819;
    *(uint8_t*)0x7fff001fef66 = t820;
    *(uint8_t*)0x7fff001fef65 = t821;
    *(uint8_t*)0x7fff001fef64 = t822;
    *(uint8_t*)0x7fff001fef63 = t823;
    *(uint8_t*)0x7fff001fef62 = t824;
    *(uint8_t*)0x7fff001fef61 = t825;
    *(uint64_t*)0x7fff001fef60 = v7837;

    // 0x142022b6d: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t826;
    *(uint8_t*)0x7fff001fef9e = t827;
    *(uint8_t*)0x7fff001fef9d = t828;
    *(uint8_t*)0x7fff001fef9c = t829;
    *(uint8_t*)0x7fff001fef9b = t830;
    *(uint8_t*)0x7fff001fef9a = t831;
    *(uint8_t*)0x7fff001fef99 = t832;
    *(uint64_t*)0x7fff001fef98 = v8175;

    // 0x142022bcc: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t833;
    *(uint8_t*)0x7fff001fefb6 = t834;
    *(uint8_t*)0x7fff001fefb5 = t835;
    *(uint8_t*)0x7fff001fefb4 = t836;
    *(uint8_t*)0x7fff001fefb3 = t837;
    *(uint8_t*)0x7fff001fefb2 = t838;
    *(uint8_t*)0x7fff001fefb1 = t839;
    *(uint64_t*)0x7fff001fefb0 = v8296;

    // 0x142022c1d: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0xdb;
    *(uint8_t*)0x7fff001fefdd = 0x1b;
    *(uint8_t*)0x7fff001fefdc = 0x8c;
    *(uint8_t*)0x7fff001fefdb = 0xae;
    *(uint8_t*)0x7fff001fefda = 0xf2;
    *(uint8_t*)0x7fff001fefd9 = 0xa8;
    *(uint64_t*)0x7fff001fefd8 = v8373;

    // 0x1403af8aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1403af8af;

    // 0x1403af8b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1403af8bb;

    // 0x14000f698: push rsi
    *(uint8_t*)0x7fff001feff7 = t840;
    *(uint8_t*)0x7fff001feff6 = t841;
    *(uint8_t*)0x7fff001feff5 = t842;
    *(uint8_t*)0x7fff001feff4 = t843;
    *(uint8_t*)0x7fff001feff3 = t844;
    *(uint8_t*)0x7fff001feff2 = t845;
    *(uint8_t*)0x7fff001feff1 = t846;
    *(uint64_t*)0x7fff001feff0 = v8645;

    // 0x14000f699: push rbx
    *(uint8_t*)0x7fff001fefef = t847;
    *(uint8_t*)0x7fff001fefee = t848;
    *(uint8_t*)0x7fff001fefed = t849;
    *(uint8_t*)0x7fff001fefec = t850;
    *(uint8_t*)0x7fff001fefeb = t851;
    *(uint8_t*)0x7fff001fefea = t852;
    *(uint8_t*)0x7fff001fefe9 = t853;
    *(uint64_t*)0x7fff001fefe8 = v8675;

    // 0x14000f70f: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xf7;
    *(uint64_t*)0x7fff001fefb8 = 0x14000f711;

    // 0x39b08bdf0a35045e: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t854;
    *(uint8_t*)0x88aed142eb8b76ae = t854;

    // 0x39b08bdf0a350460: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t855;
    *(uint8_t*)0x88aed142eb8b76ae = t855;

    // 0x39b08bdf0a350462: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t856;
    *(uint8_t*)0x88aed142eb8b76ae = t856;

    // 0x39b08bdf0a350464: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t857;
    *(uint8_t*)0x88aed142eb8b76ae = t857;

    // 0x39b08bdf0a350466: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t858;
    *(uint8_t*)0x88aed142eb8b76ae = t858;

    // 0x39b08bdf0a350468: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t859;
    *(uint8_t*)0x88aed142eb8b76ae = t859;

    // 0x39b08bdf0a35046a: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t860;
    *(uint8_t*)0x88aed142eb8b76ae = t860;

    // 0x39b08bdf0a35046c: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t861;
    *(uint8_t*)0x88aed142eb8b76ae = t861;

    // 0x39b08bdf0a35046e: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t862;
    *(uint8_t*)0x88aed142eb8b76ae = t862;

    // 0x39b08bdf0a350470: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t863;
    *(uint8_t*)0x88aed142eb8b76ae = t863;

    // 0x39b08bdf0a350472: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t864;
    *(uint8_t*)0x88aed142eb8b76ae = t864;

    // 0x39b08bdf0a350474: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t865;
    *(uint8_t*)0x88aed142eb8b76ae = t865;

    // 0x39b08bdf0a350476: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t866;
    *(uint8_t*)0x88aed142eb8b76ae = t866;

    // 0x39b08bdf0a350478: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t867;
    *(uint8_t*)0x88aed142eb8b76ae = t867;

    // 0x39b08bdf0a35047a: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t868;
    *(uint8_t*)0x88aed142eb8b76ae = t868;

    // 0x39b08bdf0a35047c: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t869;
    *(uint8_t*)0x88aed142eb8b76ae = t869;

    // 0x39b08bdf0a35047e: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t870;
    *(uint8_t*)0x88aed142eb8b76ae = t870;

    // 0x39b08bdf0a350480: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t871;
    *(uint8_t*)0x88aed142eb8b76ae = t871;

    // 0x39b08bdf0a350482: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t872;
    *(uint8_t*)0x88aed142eb8b76ae = t872;

    // 0x39b08bdf0a350484: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t873;
    *(uint8_t*)0x88aed142eb8b76ae = t873;

    // 0x39b08bdf0a350486: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t874;
    *(uint8_t*)0x88aed142eb8b76ae = t874;

    // 0x39b08bdf0a350488: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t875;
    *(uint8_t*)0x88aed142eb8b76ae = t875;

    // 0x39b08bdf0a35048a: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t876;
    *(uint8_t*)0x88aed142eb8b76ae = t876;

    // 0x39b08bdf0a35048c: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t877;
    *(uint8_t*)0x88aed142eb8b76ae = t877;

    // 0x39b08bdf0a35048e: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t878;
    *(uint8_t*)0x88aed142eb8b76ae = t878;

    // 0x39b08bdf0a350490: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t879;
    *(uint8_t*)0x88aed142eb8b76ae = t879;

    // 0x39b08bdf0a350492: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t880;
    *(uint8_t*)0x88aed142eb8b76ae = t880;

    // 0x39b08bdf0a350494: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t881;
    *(uint8_t*)0x88aed142eb8b76ae = t881;

    // 0x39b08bdf0a350496: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t882;
    *(uint8_t*)0x88aed142eb8b76ae = t882;

    // 0x39b08bdf0a350498: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t883;
    *(uint8_t*)0x88aed142eb8b76ae = t883;

    // 0x39b08bdf0a35049a: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t884;
    *(uint8_t*)0x88aed142eb8b76ae = t884;

    // 0x39b08bdf0a35049c: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t885;
    *(uint8_t*)0x88aed142eb8b76ae = t885;

    // 0x39b08bdf0a35049e: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t886;
    *(uint8_t*)0x88aed142eb8b76ae = t886;

    // 0x39b08bdf0a3504a0: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t887;
    *(uint8_t*)0x88aed142eb8b76ae = t887;

    // 0x39b08bdf0a3504a2: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t888;
    *(uint8_t*)0x88aed142eb8b76ae = t888;

    // 0x39b08bdf0a3504a4: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t889;
    *(uint8_t*)0x88aed142eb8b76ae = t889;

    // 0x39b08bdf0a3504a6: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t890;
    *(uint8_t*)0x88aed142eb8b76ae = t890;

    // 0x39b08bdf0a3504a8: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t891;
    *(uint8_t*)0x88aed142eb8b76ae = t891;

    // 0x39b08bdf0a3504aa: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t892;
    *(uint8_t*)0x88aed142eb8b76ae = t892;

    // 0x39b08bdf0a3504ac: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t893;
    *(uint8_t*)0x88aed142eb8b76ae = t893;

    // 0x39b08bdf0a3504ae: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t894;
    *(uint8_t*)0x88aed142eb8b76ae = t894;

    // 0x39b08bdf0a3504b0: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t895;
    *(uint8_t*)0x88aed142eb8b76ae = t895;

    // 0x39b08bdf0a3504b2: add byte ptr [rax], al
    *(uint8_t*)0x88aed142eb8b76ae = t896;
    *(uint8_t*)0x88aed142eb8b76ae = t896;
```
