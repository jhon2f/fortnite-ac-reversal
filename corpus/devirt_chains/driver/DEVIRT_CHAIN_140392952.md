# Devirtualized pseudocode — chain driver_140392952

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140392952` |
| seed | `0x80a98e2243ab1e95` |
| insns_emulated | `3611` |
| expected_insns | `1124` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdd369c572ffbb077` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1092 |
| raw mem_writes | 6036 |
| stmts after lifting | 2416 |
| constant-only writes before fold | 961 |
| constant-only writes after fold  | 961 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 451 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xe528c0cac5c4dd51
   rcx = 0x8969dd1dc47b54a1
   rdx = 0xdd369c572ffb9dbb
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xdd369c572ffbb079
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
   t57 = (v3422 - v3397)
   t58 = (v3430 + v3397)
   t59 = (v3473 * v3123)
   t60 = (v3494 - v3481)
   t61 = (v3510 + v3502)
   t62 = (v3535 - v3481)
   t63 = (v3543 - v3522)
   t64 = (v3559 + v3551)
   t65 = (v3586 + v3481)
   t66 = (v3578 - v3481)
   t67 = (v3588 + v3522)
   t68 = (v3596 - v3522)
   t69 = (v3604 + v3631)
   t70 = (v3612 - v3631)
   t71 = (v3662 + v3654)
   t72 = (v2839 ^ v3872)
   t73 = (v3874 * v3872)
   t74 = (v3885 >> 0x3c)
   t75 = (v3894 >> 0x20)
   t76 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t77 = (v3903 ^ v3881)
   t78 = (v3910 * v3872)
   t79 = (v3917 ^ v2896)
   t80 = (v3932 ^ v3930)
   t81 = (v3934 * v3930)
   t82 = (v3945 >> 0x3c)
   t83 = (v3954 >> 0x20)
   t84 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t85 = (v3970 + v3921)
   t86 = (v3963 ^ v3941)
   t87 = (v3980 * v3930)
   t88 = (v3993 ^ v3991)
   t89 = (v3995 * v3991)
   t90 = (v4006 >> 0x3c)
   t91 = (v4015 >> 0x20)
   t92 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t93 = (v4024 ^ v4002)
   t94 = (v4031 * v3991)
   t95 = (v4038 ^ v3987)
   t96 = (v4049 ^ v4042)
   t97 = (v4060 ^ v4058)
   t98 = (v4062 * v4058)
   t99 = (v4073 >> 0x3c)
  t100 = (v4082 >> 0x20)
  t101 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
  t102 = (v4091 ^ v4069)
  t103 = (v4098 * v4058)
  t104 = (v4105 ^ v3987)
  t105 = (v4116 ^ v4109)
  t106 = (v3972 * v3123)
  t107 = (v4118 | v4051)
  t108 = concat(0x0, ((v4173 == 1) ? 0x1 : 0x0))
  t109 = (v4179 ^ v4177)
  t110 = (v4181 * v4177)
  t111 = (v4192 >> 0x3c)
  t112 = (v4201 >> 0x20)
  t113 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
  t114 = (v4210 ^ v4188)
  t115 = (v4217 * v4177)
  t116 = (v4224 ^ v3987)
  t117 = concat(0x0, ((v4243 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v4331)
  t119 = (v4354 ^ v4352)
  t120 = (v4356 * v4352)
  t121 = (v4367 >> 0x3c)
  t122 = (v4376 >> 0x20)
  t123 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
  t124 = (v4385 ^ v4363)
  t125 = (v4392 * v4352)
  t126 = (v4399 ^ v3987)
  t127 = (v4403 - v4157)
  t128 = (v4418 + v4410)
  t129 = (v4420 * v4339)
  t130 = (v4428 + v4157)
  t131 = (v4444 ^ v4440)
  t132 = (v4446 * v4440)
  t133 = (v4457 >> 0x3c)
  t134 = (v4466 >> 0x20)
  t135 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
  t136 = (v4475 ^ v4453)
  t137 = (v4284 ^ v4489)
  t138 = (v4491 * v4489)
  t139 = (v4502 >> 0x3c)
  t140 = (v4511 >> 0x20)
  t141 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
  t142 = (v4482 * v4440)
  t143 = (v4520 ^ v4498)
  t144 = (v4531 * v4489)
  t145 = (v4538 ^ v4527)
  t146 = (v4551 ^ v4549)
  t147 = (v4553 * v4549)
  t148 = (v4564 >> 0x3c)
  t149 = (v4573 >> 0x20)
  t150 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
  t151 = (v4589 ^ v4542)
  t152 = (v4582 ^ v4560)
  t153 = (v4611 * v4549)
  t154 = (v4618 ^ v4527)
  t155 = (v4629 ^ v4622)
  t156 = (v4653 ^ v4651)
  t157 = (v4668 * v4651)
  t158 = (v4679 >> 0x3c)
  t159 = (v4688 >> 0x20)
  t160 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
  t161 = (v4697 ^ v4675)
  t162 = (v4704 * v4651)
  t163 = (v4711 ^ v4527)
  t164 = (v4722 ^ v4715)
  t165 = (v4781 - v4432)
  t166 = (v4795 | v4598)
  t167 = (v4797 | v4731)
  t168 = concat(0x0, ((v4816 == 1) ? 0x1 : 0x0))
  t169 = (v4824 ^ v4822)
  t170 = (v4826 * v4822)
  t171 = (v4837 >> 0x3c)
  t172 = (v4846 >> 0x20)
  t173 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t174 = zext<?>(v4862)
  t175 = (v4855 ^ v4833)
  t176 = (v4883 * v4822)
  t177 = (v4890 ^ v4527)
  t178 = (v4894 - v4432)
  t179 = (v4901 - v4791)
  t180 = (v4917 + v4909)
  t181 = (v4919 * v4870)
  t182 = concat(0x0, (0x1 & v3364))
  t183 = zext<?>(v5143)
  t184 = (v5157 | v5144)
  t185 = (v4791 + v5118)
  t186 = (v5188 + v4432)
  t187 = (v5216 - v5214)
  t188 = (v5218 * v5170)
  t189 = (v5443 - v4432)
  t190 = (v5445 - v5201)
  t191 = (v5453 - v5118)
  t192 = (v5461 - v5226)
  t193 = (v5477 + v5469)
  t194 = (v5214 + v5491)
  t195 = (v5503 ^ v5501)
  t196 = (v5505 * v5501)
  t197 = (v5516 >> 0x3c)
  t198 = (v5525 >> 0x20)
  t199 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
  t200 = (v5541 - v5493)
  t201 = (v5534 ^ v5512)
  t202 = (v5551 * v5501)
  t203 = (v5564 ^ v5562)
  t204 = (v5566 * v5562)
  t205 = (v5577 >> 0x3c)
  t206 = (v5586 >> 0x20)
  t207 = (v5588 >> (zext<64>(extract<7:0>(v5579)) & 0x3f))
  t208 = (v5595 ^ v5573)
  t209 = (v5602 * v5562)
  t210 = (v5609 ^ v5558)
  t211 = (v5622 ^ v5620)
  t212 = (v5624 * v5620)
  t213 = (v5635 >> 0x3c)
  t214 = (v5644 >> 0x20)
  t215 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
  t216 = (v5660 ^ v5613)
  t217 = (v5653 ^ v5631)
  t218 = (v5669 * v5620)
  t219 = (v5676 ^ v5558)
  t220 = (v5687 ^ v5680)
  t221 = (v5689 | v5662)
  t222 = (v5705 ^ v5703)
  t223 = (v5707 * v5703)
  t224 = (v5718 >> 0x3c)
  t225 = (v5727 >> 0x20)
  t226 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
  t227 = (v5736 ^ v5714)
  t228 = (v5743 * v5703)
  t229 = (v5750 ^ v5558)
  t230 = (v5761 ^ v5754)
  t231 = (v5763 | v5696)
  t232 = concat(0x0, ((v5803 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v5809)
  t234 = (v3928 ^ v5830)
  t235 = (v5832 * v5830)
  t236 = (v5843 >> 0x3c)
  t237 = (v5852 >> 0x20)
  t238 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
  t239 = (v5861 ^ v5839)
  t240 = (v5868 * v5830)
  t241 = (v5875 ^ v5558)
  t242 = (v5897 - v4432)
  t243 = (v5899 - v4791)
  t244 = (v5907 - v5118)
  t245 = (v5915 - v5226)
  t246 = (v4432 + v4245)
  t247 = (v5939 + v5188)
  t248 = (v5947 + v5491)
  t249 = (v5931 - v5794)
  t250 = (v5955 + v5794)
  t251 = (v5979 + v5971)
  t252 = (v5963 + v5989)
  t253 = (v5991 * v5817)
  t254 = (v5981 + v5999)
  t255 = (v6022 & v6024)
  t256 = (v6026 + v6026)
  t257 = (v6041 + v6024)
  t258 = (v6043 - v6033)
  t259 = (v6061 * v6063)
  t260 = (v6063 * v6069)
  t261 = (v6088 & v6086)
  t262 = (v6051 & v6086)
  t263 = (v6104 >> 0x23)
  t264 = (v6113 >> 0x22)
  t265 = zext<?>(v6122)
  t266 = zext<?>(v6138)
  t267 = (v6053 & v6086)
  t268 = zext<?>(v6162)
  t269 = zext<?>(v6171)
  t270 = (v6172 << 0x23)
  t271 = (v6147 + v6065)
  t272 = (v6187 + v6180)
  t273 = (v6203 | v4332)
  t274 = (v6195 * v6205)
  t275 = (v6227 | v4763)
  t276 = (v6065 - v6223)
  t277 = (v6247 + v6255)
  t278 = (v6257 * v6229)
  t279 = zext<?>(v6285)
  t280 = zext<?>(v6288)
  t281 = zext<?>(v6296)
  t282 = zext<?>(v6305)
  t283 = zext<?>(v6310)
  t284 = zext<?>(v6318)
  t285 = zext<?>(v6327)
  t286 = zext<?>(v6330)
  t287 = zext<?>(v6339)
  t288 = (v6347 >> 0x19)
  t289 = (v6356 >> 0x18)
  t290 = zext<?>(v6376)
  t291 = zext<?>(v6379)
  t292 = concat(0x0, ((v6396 == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, (((~(v6413) & ~(v6417)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v6421)
  t295 = zext<?>(v6432)
  t296 = zext<?>(v6443)
  t297 = zext<?>(v6451)
  t298 = zext<?>(v6460)
  t299 = zext<?>(v6469)
  t300 = (v6461 << 0x19)
  t301 = (v6340 | v6477)
  t302 = (v6491 >> 0x32)
  t303 = (v6500 >> 0x31)
  t304 = zext<?>(v6509)
  t305 = concat(0x0, ((v6529 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v6533)
  t307 = concat(0x0, ((v6552 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v6560)
  t309 = concat(0x0, (((~(v6577) & ~(v6581)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v6609)
  t311 = concat(0x0, ((v6615 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v6619)
  t313 = zext<?>(v6627)
  t314 = zext<?>(v6635)
  t315 = zext<?>(v6643)
  t316 = zext<?>(v6652)
  t317 = (v6661 & v6484)
  t318 = zext<?>(v6670)
  t319 = (v6671 << 0x32)
  t320 = (v6663 | v6679)
  t321 = (v6247 - v6259)
  t322 = (v6693 + v6701)
  t323 = (v6701 * v6705)
  t324 = (v6223 + v6071)
  t325 = (v6711 + v6259)
  t326 = (v6707 + v6693)
  t327 = (v6693 + v6686)
  t328 = (v6735 * v6265)
  t329 = (v6703 - v6737)
  t330 = (v6727 - v6737)
  t331 = (v6719 + v6737)
  t332 = (v6749 - v6765)
  t333 = (v6757 + v6765)
  t334 = (v6769 * v5810)
  t335 = (v6777 + v6785)
  t336 = zext<?>(v6799)
  t337 = zext<?>(v6802)
  t338 = zext<?>(v6810)
  t339 = zext<?>(v6819)
  t340 = zext<?>(v6824)
  t341 = zext<?>(v6832)
  t342 = zext<?>(v6841)
  t343 = zext<?>(v6850)
  t344 = zext<?>(v6859)
  t345 = (v6867 >> 0x17)
  t346 = zext<?>(v6876)
  t347 = concat(0x0, ((v6893 == 1) ? 0x1 : 0x0))
  t348 = concat(0x0, (((~(v6910) & ~(v6914)) == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v6920)
  t350 = zext<?>(v6923)
  t351 = zext<?>(v6934)
  t352 = zext<?>(v6942)
  t353 = zext<?>(v6951)
  t354 = zext<?>(v6960)
  t355 = (v6952 << 0x18)
  t356 = (v6860 | v6968)
  t357 = zext<?>(v6982)
  t358 = (v6985 >> 0x30)
  t359 = (v6994 >> 0x2f)
  t360 = zext<?>(v7003)
  t361 = concat(0x0, ((v7020 == 1) ? 0x1 : 0x0))
  t362 = concat(0x0, ((v7040 == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v7044)
  t364 = zext<?>(v7052)
  t365 = zext<?>(v7060)
  t366 = zext<?>(v7068)
  t367 = concat(0x0, ((v7089 == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v7093)
  t369 = concat(0x0, (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v7118)
  t371 = zext<?>(v7126)
  t372 = zext<?>(v7135)
  t373 = zext<?>(v7144)
  t374 = (v7153 & v6975)
  t375 = zext<?>(v7162)
  t376 = (v7163 << 0x30)
  t377 = (v7155 | v7171)
  t378 = (v7185 | v4631)
  t379 = concat(extract<63:8>(v7069), 0x1e)
  t380 = zext<?>(v7196)
  t381 = concat(extract<63:8>(v6975), 0x0)
  t382 = concat(extract<63:8>(v7197), 0x1e)
  t383 = (v7187 | v4591)
  t384 = concat(extract<63:8>(v7127), ((v7213 == 0) ? 0x1 : 0x0))
  t385 = concat(extract<63:8>(v7127), (((v7213 == 0) ? 0x1 : 0x0) & 0x1e))
  t386 = (v7231 | v5781)
  t387 = (v7240 | v5170)
  t388 = zext<?>(v7263)
  t389 = (v7255 | v7264)
  t390 = concat(extract<63:8>(v7273), (extract<7:0>(v3348) ^ 0x1))
  t391 = concat(extract<63:8>(v7264), 0x0)
  t392 = zext<?>(v7293)
  t393 = concat(extract<63:8>(v7294), 0x1e)
  t394 = zext<?>(v7303)
  t395 = zext<?>(v7307)
  t396 = zext<?>(v7312)
  t397 = (v7329 - v7178)
  t398 = (v7331 * v7322)
  t399 = (v7339 + v7178)
  t400 = zext<?>(v7371)
  t401 = (v7372 | v7242)
  t402 = (v6024 - v6686)
  t403 = (v7386 * v7379)
  t404 = (v7394 + v6686)
  t405 = (v7313 | v7242)
  t406 = (v7457 * v7442)
  t407 = (v7470 + v7464)
  t408 = (v7501 * v7322)
  t409 = (v7544 - v7526)
  t410 = (v7546 + v7554)
  t411 = (v7564 | v6205)
  t412 = (v7566 * v7556)
  t413 = (v7573 + v7526)
  t414 = (v7944 & 0xffffffffffffff00)
  t415 = (v7946 - v7936)
  t416 = (v7953 + v7554)
  t417 = (v7979 - v7936)
  t418 = (v7992 - v7988)
  t419 = (v8008 + v8000)
  t420 = (v8010 * v5144)
  t421 = (v7554 - v7936)
  t422 = (v7969 - v7988)
  t423 = (v8036 - v7988)
  t424 = (v8038 - v7988)
  t425 = (v7988 + v7936)
  t426 = (v8046 - v8018)
  t427 = (v8054 - v8018)
  t428 = (v8062 - v8018)
  t429 = (v8070 + v8018)
  t430 = (v8124 - v8142)
  t431 = (v8132 + v8142)
  t432 = (v8162 + v8154)
  t433 = (v8146 * v8172)
  t434 = (v8164 + v8174)
  t435 = -(v8199)
  t436 = (v8201 * v6205)
  t437 = (v8209 + v8199)
  t438 = (v7178 - v8213)
  t439 = (v8221 * v6229)
  t440 = (v8233 - v8213)
  t441 = (v8235 - v8229)
  t442 = (v8245 * v6265)
  t443 = (v8259 - v8243)
  t444 = (v8243 + v8229)
  t445 = (v8261 - v8229)
  t446 = (v8269 + v8257)
  t447 = (v8271 - v8257)
  t448 = (v8287 * v7233)
  t449 = (v8295 + v8279)
  t450 = (v8334 + v8342)
  t451 = (v8352 * v8172)
  t452 = (v8364 + v8372)
  t453 = (v8395 * v8397)
  t454 = (v8403 * v8397)
  t455 = (v8409 + v8405)
  t456 = (v8411 * v4332)
  t457 = (v8405 - v8419)
  t458 = (v8431 + v8423)
  t459 = (v8445 | v4863)
  t460 = (v8423 - v8441)
  t461 = (v8462 + v8454)
  t462 = (v8464 * v8447)
  t463 = (v8454 - v8472)
  t464 = (v8500 + v8490)
  t465 = (v8490 - v8510)
  t466 = (v8514 * v8172)
  t467 = (v8399 + v3810)
  t468 = (v8526 + v8419)
  t469 = (v8534 + v8441)
  t470 = (v8542 + v8472)
  t471 = (v8558 + v8510)
  t472 = (v8566 + v8522)
  t473 = (v8582 + v8574)
  t474 = (v8584 + v7864)
  t475 = (v8742 * v8740)
  t476 = (v8748 >> 0x20)
  t477 = (v8757 >> 0x3c)
  t478 = (v8750 >> (zext<64>(extract<7:0>(v8759)) & 0x3f))
  t479 = (v8766 ^ v8744)
  t480 = (v8773 * v8740)
  t481 = (v8780 ^ v8684)
  t482 = concat(extract<63:8>(v8678), 0x0)
  t483 = (v8795 * v8784)
  t484 = (v8801 ^ v8684)
  t485 = (v8803 ^ v8797)
  t486 = (v8817 * v8784)
  t487 = (v8823 - v8819)
  t488 = extract<63:56>(v2048)
  t489 = extract<55:48>(v2048)
  t490 = extract<47:40>(v2048)
  t491 = extract<39:32>(v2048)
  t492 = extract<31:24>(v2048)
  t493 = extract<23:16>(v2048)
  t494 = extract<15:8>(v2048)
  t495 = extract<63:56>(v2050)
  t496 = extract<55:48>(v2050)
  t497 = extract<47:40>(v2050)
  t498 = extract<39:32>(v2050)
  t499 = extract<31:24>(v2050)
  t500 = extract<23:16>(v2050)
  t501 = extract<15:8>(v2050)
  t502 = extract<63:56>(v2054)
  t503 = extract<55:48>(v2054)
  t504 = extract<47:40>(v2054)
  t505 = extract<39:32>(v2054)
  t506 = extract<31:24>(v2054)
  t507 = extract<23:16>(v2054)
  t508 = extract<15:8>(v2054)
  t509 = extract<63:56>(v2058)
  t510 = extract<55:48>(v2058)
  t511 = extract<47:40>(v2058)
  t512 = extract<39:32>(v2058)
  t513 = extract<31:24>(v2058)
  t514 = extract<23:16>(v2058)
  t515 = extract<15:8>(v2058)
  t516 = extract<63:56>(v2056)
  t517 = extract<55:48>(v2056)
  t518 = extract<47:40>(v2056)
  t519 = extract<39:32>(v2056)
  t520 = extract<31:24>(v2056)
  t521 = extract<23:16>(v2056)
  t522 = extract<15:8>(v2056)
  t523 = extract<63:56>(v2051)
  t524 = extract<55:48>(v2051)
  t525 = extract<47:40>(v2051)
  t526 = extract<39:32>(v2051)
  t527 = extract<31:24>(v2051)
  t528 = extract<23:16>(v2051)
  t529 = extract<15:8>(v2051)
  t530 = extract<63:56>(v2053)
  t531 = extract<55:48>(v2053)
  t532 = extract<47:40>(v2053)
  t533 = extract<39:32>(v2053)
  t534 = extract<31:24>(v2053)
  t535 = extract<23:16>(v2053)
  t536 = extract<15:8>(v2053)
  t537 = extract<63:56>(v2055)
  t538 = extract<55:48>(v2055)
  t539 = extract<47:40>(v2055)
  t540 = extract<39:32>(v2055)
  t541 = extract<31:24>(v2055)
  t542 = extract<23:16>(v2055)
  t543 = extract<15:8>(v2055)
  t544 = extract<63:56>(v2057)
  t545 = extract<55:48>(v2057)
  t546 = extract<47:40>(v2057)
  t547 = extract<39:32>(v2057)
  t548 = extract<31:24>(v2057)
  t549 = extract<23:16>(v2057)
  t550 = extract<15:8>(v2057)
  t551 = extract<63:56>(v2403)
  t552 = extract<55:48>(v2403)
  t553 = extract<47:40>(v2403)
  t554 = extract<39:32>(v2403)
  t555 = extract<31:24>(v2403)
  t556 = extract<23:16>(v2403)
  t557 = extract<15:8>(v2403)
  t558 = extract<63:56>(v2059)
  t559 = extract<55:48>(v2059)
  t560 = extract<47:40>(v2059)
  t561 = extract<39:32>(v2059)
  t562 = extract<31:24>(v2059)
  t563 = extract<23:16>(v2059)
  t564 = extract<15:8>(v2059)
  t565 = extract<63:56>(v2049)
  t566 = extract<55:48>(v2049)
  t567 = extract<47:40>(v2049)
  t568 = extract<39:32>(v2049)
  t569 = extract<31:24>(v2049)
  t570 = extract<23:16>(v2049)
  t571 = extract<15:8>(v2049)
  t572 = extract<63:56>(v2794)
  t573 = extract<55:48>(v2794)
  t574 = extract<47:40>(v2794)
  t575 = extract<39:32>(v2794)
  t576 = extract<31:24>(v2794)
  t577 = extract<23:16>(v2794)
  t578 = extract<15:8>(v2794)
  t579 = extract<31:0>(v2794)
  t580 = (v3101 - v3108)
  t581 = (extract<31:0>(v3120) & extract<31:0>(v3048))
  t582 = extract<63:56>(v3123)
  t583 = extract<55:48>(v3123)
  t584 = extract<47:40>(v3123)
  t585 = extract<39:32>(v3123)
  t586 = extract<31:24>(v3122)
  t587 = extract<23:16>(v3122)
  t588 = extract<15:8>(v3122)
  t589 = extract<63:56>(v3257)
  t590 = extract<55:48>(v3257)
  t591 = extract<47:40>(v3257)
  t592 = extract<39:32>(v3257)
  t593 = extract<31:24>(v3257)
  t594 = extract<23:16>(v3257)
  t595 = extract<15:8>(v3257)
  t596 = extract<63:56>(v3335)
  t597 = extract<55:48>(v3335)
  t598 = extract<47:40>(v3335)
  t599 = extract<39:32>(v3335)
  t600 = extract<31:24>(v3335)
  t601 = extract<23:16>(v3335)
  t602 = extract<15:8>(v3335)
  t603 = (extract<31:0>(v3335) >> 0x1f)
  t604 = extract<63:56>(v3349)
  t605 = extract<55:48>(v3349)
  t606 = extract<47:40>(v3349)
  t607 = extract<39:32>(v3349)
  t608 = extract<31:24>(v3348)
  t609 = extract<23:16>(v3348)
  t610 = extract<15:8>(v3348)
  t611 = extract<63:56>(v3635)
  t612 = extract<55:48>(v3635)
  t613 = extract<47:40>(v3635)
  t614 = extract<39:32>(v3635)
  t615 = extract<31:24>(v3635)
  t616 = extract<23:16>(v3635)
  t617 = extract<15:8>(v3635)
  t618 = extract<63:56>(v3664)
  t619 = extract<55:48>(v3664)
  t620 = extract<47:40>(v3664)
  t621 = extract<39:32>(v3664)
  t622 = extract<31:24>(v3664)
  t623 = extract<23:16>(v3664)
  t624 = extract<15:8>(v3664)
  t625 = extract<63:56>(v4142)
  t626 = extract<55:48>(v4142)
  t627 = extract<47:40>(v4142)
  t628 = extract<39:32>(v4142)
  t629 = extract<31:24>(v4142)
  t630 = extract<23:16>(v4142)
  t631 = extract<15:8>(v4142)
  t632 = (v4228 - v4235)
  t633 = extract<63:56>(v4258)
  t634 = extract<55:48>(v4258)
  t635 = extract<47:40>(v4258)
  t636 = extract<39:32>(v4258)
  t637 = extract<31:24>(v4258)
  t638 = extract<23:16>(v4258)
  t639 = extract<15:8>(v4258)
  t640 = extract<63:56>(v4299)
  t641 = extract<55:48>(v4299)
  t642 = extract<47:40>(v4299)
  t643 = extract<39:32>(v4299)
  t644 = extract<31:24>(v4299)
  t645 = extract<23:16>(v4299)
  t646 = extract<15:8>(v4299)
  t647 = extract<63:56>(v4312)
  t648 = extract<55:48>(v4312)
  t649 = extract<47:40>(v4312)
  t650 = extract<39:32>(v4312)
  t651 = extract<31:24>(v4312)
  t652 = extract<23:16>(v4312)
  t653 = extract<15:8>(v4312)
  t654 = (extract<31:0>(v4329) & extract<31:0>(v4175))
  t655 = extract<63:56>(v4332)
  t656 = extract<55:48>(v4332)
  t657 = extract<47:40>(v4332)
  t658 = extract<39:32>(v4332)
  t659 = extract<31:24>(v4331)
  t660 = extract<23:16>(v4331)
  t661 = extract<15:8>(v4331)
  t662 = extract<63:56>(v4591)
  t663 = extract<55:48>(v4591)
  t664 = extract<47:40>(v4591)
  t665 = extract<39:32>(v4591)
  t666 = extract<31:24>(v4591)
  t667 = extract<23:16>(v4591)
  t668 = extract<15:8>(v4591)
  t669 = extract<63:56>(v4631)
  t670 = extract<55:48>(v4631)
  t671 = extract<47:40>(v4631)
  t672 = extract<39:32>(v4631)
  t673 = extract<31:24>(v4631)
  t674 = extract<23:16>(v4631)
  t675 = extract<15:8>(v4631)
  t676 = extract<63:56>(v4442)
  t677 = extract<55:48>(v4442)
  t678 = extract<47:40>(v4442)
  t679 = extract<39:32>(v4442)
  t680 = extract<31:24>(v4442)
  t681 = extract<23:16>(v4442)
  t682 = extract<15:8>(v4442)
  t683 = extract<63:56>(v4724)
  t684 = extract<55:48>(v4724)
  t685 = extract<47:40>(v4724)
  t686 = extract<39:32>(v4724)
  t687 = extract<31:24>(v4724)
  t688 = extract<23:16>(v4724)
  t689 = extract<15:8>(v4724)
  t690 = (extract<31:0>(v4820) & 0x1)
  t691 = extract<63:56>(v4863)
  t692 = extract<55:48>(v4863)
  t693 = extract<47:40>(v4863)
  t694 = extract<39:32>(v4863)
  t695 = extract<31:24>(v4862)
  t696 = extract<23:16>(v4862)
  t697 = extract<15:8>(v4862)
  t698 = (0x1 & v3364)
  t699 = zext<?>(v5142)
  t700 = extract<63:56>(v5144)
  t701 = extract<55:48>(v5144)
  t702 = extract<47:40>(v5144)
  t703 = extract<39:32>(v5144)
  t704 = extract<31:24>(v5143)
  t705 = extract<23:16>(v5143)
  t706 = extract<15:8>(v5143)
  t707 = extract<63:56>(v5170)
  t708 = extract<55:48>(v5170)
  t709 = extract<47:40>(v5170)
  t710 = extract<39:32>(v5170)
  t711 = extract<31:24>(v5170)
  t712 = extract<23:16>(v5170)
  t713 = extract<15:8>(v5170)
  t714 = extract<63:56>(v5188)
  t715 = extract<55:48>(v5188)
  t716 = extract<47:40>(v5188)
  t717 = extract<39:32>(v5188)
  t718 = extract<31:24>(v5188)
  t719 = extract<23:16>(v5188)
  t720 = extract<15:8>(v5188)
  t721 = extract<63:56>(v4791)
  t722 = extract<55:48>(v4791)
  t723 = extract<47:40>(v4791)
  t724 = extract<39:32>(v4791)
  t725 = extract<31:24>(v4791)
  t726 = extract<23:16>(v4791)
  t727 = extract<15:8>(v4791)
  t728 = (extract<31:0>(v5807) & 0x1)
  t729 = extract<63:56>(v5810)
  t730 = extract<55:48>(v5810)
  t731 = extract<47:40>(v5810)
  t732 = extract<39:32>(v5810)
  t733 = extract<31:24>(v5809)
  t734 = extract<23:16>(v5809)
  t735 = extract<15:8>(v5809)
  t736 = extract<63:56>(v5879)
  t737 = extract<55:48>(v5879)
  t738 = extract<47:40>(v5879)
  t739 = extract<39:32>(v5879)
  t740 = extract<31:24>(v5879)
  t741 = extract<23:16>(v5879)
  t742 = extract<15:8>(v5879)
  t743 = extract<63:56>(v6003)
  t744 = extract<55:48>(v6003)
  t745 = extract<47:40>(v6003)
  t746 = extract<39:32>(v6003)
  t747 = extract<31:24>(v6003)
  t748 = extract<23:16>(v6003)
  t749 = extract<15:8>(v6003)
  t750 = extract<63:56>(v6071)
  t751 = extract<55:48>(v6071)
  t752 = extract<47:40>(v6071)
  t753 = extract<39:32>(v6071)
  t754 = extract<31:24>(v6071)
  t755 = extract<23:16>(v6071)
  t756 = extract<15:8>(v6071)
  t757 = (extract<31:0>(v6115) & 0xb4d2af1)
  t758 = (v6097 - v6090)
  t759 = (extract<31:0>(v6106) + zext<?>(v6132))
  t760 = (v6097 - v6147)
  t761 = (v6138 - (v6122 + zext<?>(v6156)))
  t762 = (v6162 + 0x15a69578)
  t763 = extract<63:56>(v6205)
  t764 = extract<55:48>(v6205)
  t765 = extract<47:40>(v6205)
  t766 = extract<39:32>(v6205)
  t767 = extract<31:24>(v6205)
  t768 = extract<23:16>(v6205)
  t769 = extract<15:8>(v6205)
  t770 = extract<63:56>(v6229)
  t771 = extract<55:48>(v6229)
  t772 = extract<47:40>(v6229)
  t773 = extract<39:32>(v6229)
  t774 = extract<31:24>(v6229)
  t775 = extract<23:16>(v6229)
  t776 = extract<15:8>(v6229)
  t777 = extract<63:56>(v6265)
  t778 = extract<55:48>(v6265)
  t779 = extract<47:40>(v6265)
  t780 = extract<39:32>(v6265)
  t781 = extract<31:24>(v6265)
  t782 = extract<23:16>(v6265)
  t783 = extract<15:8>(v6265)
  t784 = extract<31:0>(v6024)
  t785 = (v6285 & 0xb164da)
  t786 = (v6288 + v6288)
  t787 = extract<31:0>((v6283 + v6024))
  t788 = (v6305 & 0x1ffffff)
  t789 = -(v6296)
  t790 = extract<31:0>((v6319 + v6024))
  t791 = (v6327 + 0xb164da)
  t792 = (v6330 & 0x1ffffff)
  t793 = extract<63:56>(v6358)
  t794 = extract<55:48>(v6358)
  t795 = extract<47:40>(v6358)
  t796 = extract<39:32>(v6358)
  t797 = extract<31:24>(v6358)
  t798 = extract<23:16>(v6358)
  t799 = extract<15:8>(v6358)
  t800 = extract<31:0>(v6358)
  t801 = (v6376 & 0x4b534a)
  t802 = (v6310 - 0xb164da)
  t803 = (v6339 - v6310)
  t804 = (extract<31:0>(v6349) + extract<31:0>(v6402))
  t805 = (0x25a9a5 + v6421)
  t806 = (v6432 & 0x1ffffff)
  t807 = (v6432 - v6379)
  t808 = (v6451 - extract<31:0>(v6419))
  t809 = (0x1ffffff & v6460)
  t810 = (extract<31:0>(v6502) & 0x167c)
  t811 = (v6421 & 0x1ffffff)
  t812 = (extract<31:0>(v6531) & extract<31:0>(v6402))
  t813 = (v6443 - 0x25a9a5)
  t814 = (extract<31:0>(v6558) | v6533)
  t815 = (v6469 - v6443)
  t816 = (v6379 | extract<31:0>(v6419))
  t817 = (extract<31:0>(v6617) & extract<31:0>(v6419))
  t818 = (v6619 | extract<31:0>(v6583))
  t819 = (v6627 | v6509)
  t820 = (v6560 + extract<31:0>(v6493))
  t821 = (v6643 - v6635)
  t822 = (v6652 + 0x2b3e)
  t823 = (v6799 & 0x556af1)
  t824 = (v6802 + v6802)
  t825 = extract<31:0>((v6797 + v6024))
  t826 = (v6819 & 0xffffff)
  t827 = -(v6810)
  t828 = (v6832 + extract<31:0>(v6024))
  t829 = (v6841 + 0x556af1)
  t830 = (v6850 & 0xffffff)
  t831 = (extract<31:0>(v6869) & 0xff8e15f2)
  t832 = (v6824 - 0x556af1)
  t833 = (v6859 - v6824)
  t834 = extract<31:0>((v6899 + v6918))
  t835 = (v6920 + 0xffc70af9)
  t836 = (v6923 & 0xffffff)
  t837 = (v6923 - v6876)
  t838 = (v6942 - extract<31:0>(v6916))
  t839 = (0xffffff & v6951)
  t840 = (extract<31:0>(v6996) & 0x1c721)
  t841 = (v6934 - 0xc70af9)
  t842 = (v6982 & 0xffffff)
  t843 = (extract<31:0>(v7042) & extract<31:0>(v6899))
  t844 = (v7044 | extract<31:0>(v7026))
  t845 = (v6876 | extract<31:0>(v6916))
  t846 = -(v7060)
  t847 = (v7068 & 0xffffff)
  t848 = (extract<31:0>(v7091) & extract<31:0>(v6916))
  t849 = (v6960 - v6934)
  t850 = (extract<31:0>(v7116) | v7093)
  t851 = (v7118 + v7003)
  t852 = (v7052 + extract<31:0>(v6987))
  t853 = (v7135 - v7126)
  t854 = (v7144 + 0x6390)
  t855 = extract<31:0>(v7194)
  t856 = extract<63:56>(v7233)
  t857 = extract<55:48>(v7233)
  t858 = extract<47:40>(v7233)
  t859 = extract<39:32>(v7233)
  t860 = extract<31:24>(v7233)
  t861 = extract<23:16>(v7233)
  t862 = extract<15:8>(v7233)
  t863 = (((v7213 == 0) ? 0x1 : 0x0) & 0x1e)
  t864 = zext<?>(v7262)
  t865 = extract<31:0>(v7282)
  t866 = (extract<7:0>(v3348) ^ 0x1)
  t867 = zext<?>(v7306)
  t868 = (v7307 & 0x1e)
  t869 = (0x1 & v7312)
  t870 = extract<63:56>(v7398)
  t871 = extract<55:48>(v7398)
  t872 = extract<47:40>(v7398)
  t873 = extract<39:32>(v7398)
  t874 = extract<31:24>(v7398)
  t875 = extract<23:16>(v7398)
  t876 = extract<15:8>(v7398)
  t877 = extract<63:56>(v7509)
  t878 = extract<55:48>(v7509)
  t879 = extract<47:40>(v7509)
  t880 = extract<39:32>(v7509)
  t881 = extract<31:24>(v7509)
  t882 = extract<23:16>(v7509)
  t883 = extract<15:8>(v7509)
  t884 = extract<63:56>(v7864)
  t885 = extract<55:48>(v7864)
  t886 = extract<47:40>(v7864)
  t887 = extract<39:32>(v7864)
  t888 = extract<31:24>(v7864)
  t889 = extract<23:16>(v7864)
  t890 = extract<15:8>(v7864)
  t891 = extract<63:56>(v6789)
  t892 = extract<55:48>(v6789)
  t893 = extract<47:40>(v6789)
  t894 = extract<39:32>(v6789)
  t895 = extract<31:24>(v6789)
  t896 = extract<23:16>(v6789)
  t897 = extract<15:8>(v6789)
  t898 = extract<63:56>(v7343)
  t899 = extract<55:48>(v7343)
  t900 = extract<47:40>(v7343)
  t901 = extract<39:32>(v7343)
  t902 = extract<31:24>(v7343)
  t903 = extract<23:16>(v7343)
  t904 = extract<15:8>(v7343)
  t905 = extract<63:56>(v7899)
  t906 = extract<55:48>(v7899)
  t907 = extract<47:40>(v7899)
  t908 = extract<39:32>(v7899)
  t909 = extract<31:24>(v7899)
  t910 = extract<23:16>(v7899)
  t911 = extract<15:8>(v7899)
  t912 = extract<63:56>(v7478)
  t913 = extract<55:48>(v7478)
  t914 = extract<47:40>(v7478)
  t915 = extract<39:32>(v7478)
  t916 = extract<31:24>(v7478)
  t917 = extract<23:16>(v7478)
  t918 = extract<15:8>(v7478)
  t919 = extract<63:56>(v7840)
  t920 = extract<55:48>(v7840)
  t921 = extract<47:40>(v7840)
  t922 = extract<39:32>(v7840)
  t923 = extract<31:24>(v7840)
  t924 = extract<23:16>(v7840)
  t925 = extract<15:8>(v7840)
  t926 = extract<63:56>(v8178)
  t927 = extract<55:48>(v8178)
  t928 = extract<47:40>(v8178)
  t929 = extract<39:32>(v8178)
  t930 = extract<31:24>(v8178)
  t931 = extract<23:16>(v8178)
  t932 = extract<15:8>(v8178)
  t933 = extract<63:56>(v8299)
  t934 = extract<55:48>(v8299)
  t935 = extract<47:40>(v8299)
  t936 = extract<39:32>(v8299)
  t937 = extract<31:24>(v8299)
  t938 = extract<23:16>(v8299)
  t939 = extract<15:8>(v8299)
  t940 = extract<63:56>(v8376)
  t941 = extract<55:48>(v8376)
  t942 = extract<47:40>(v8376)
  t943 = extract<39:32>(v8376)
  t944 = extract<31:24>(v8376)
  t945 = extract<23:16>(v8376)
  t946 = extract<15:8>(v8376)
  t947 = extract<63:56>(v8648)
  t948 = extract<55:48>(v8648)
  t949 = extract<47:40>(v8648)
  t950 = extract<39:32>(v8648)
  t951 = extract<31:24>(v8648)
  t952 = extract<23:16>(v8648)
  t953 = extract<15:8>(v8648)
  t954 = extract<63:56>(v8678)
  t955 = extract<55:48>(v8678)
  t956 = extract<47:40>(v8678)
  t957 = extract<39:32>(v8678)
  t958 = extract<31:24>(v8678)
  t959 = extract<23:16>(v8678)
  t960 = extract<15:8>(v8678)
  t961 = extract<7:0>(v8819)
  t962 = (0x2 * extract<7:0>(v8819))
  t963 = (0x3 * extract<7:0>(v8819))
  t964 = (0x4 * extract<7:0>(v8819))
  t965 = (0x5 * extract<7:0>(v8819))
  t966 = (0x6 * extract<7:0>(v8819))
  t967 = (0x7 * extract<7:0>(v8819))
  t968 = (0x8 * extract<7:0>(v8819))
  t969 = (0x9 * extract<7:0>(v8819))
  t970 = (0xa * extract<7:0>(v8819))
  t971 = (0xb * extract<7:0>(v8819))
  t972 = (0xc * extract<7:0>(v8819))
  t973 = (0xd * extract<7:0>(v8819))
  t974 = (0xe * extract<7:0>(v8819))
  t975 = (0xf * extract<7:0>(v8819))
  t976 = (0x10 * extract<7:0>(v8819))
  t977 = (0x11 * extract<7:0>(v8819))
  t978 = (0x12 * extract<7:0>(v8819))
  t979 = (0x13 * extract<7:0>(v8819))
  t980 = (0x14 * extract<7:0>(v8819))
  t981 = (0x15 * extract<7:0>(v8819))
  t982 = (0x16 * extract<7:0>(v8819))
  t983 = (0x17 * extract<7:0>(v8819))
  t984 = (0x18 * extract<7:0>(v8819))
  t985 = (0x19 * extract<7:0>(v8819))
  t986 = (0x1a * extract<7:0>(v8819))
  t987 = (0x1b * extract<7:0>(v8819))
  t988 = (0x1c * extract<7:0>(v8819))
  t989 = (0x1d * extract<7:0>(v8819))
  t990 = (0x1e * extract<7:0>(v8819))
  t991 = (0x1f * extract<7:0>(v8819))
  t992 = (0x20 * extract<7:0>(v8819))
  t993 = (0x21 * extract<7:0>(v8819))
  t994 = (0x22 * extract<7:0>(v8819))
  t995 = (0x23 * extract<7:0>(v8819))
  t996 = (0x24 * extract<7:0>(v8819))
  t997 = (0x25 * extract<7:0>(v8819))
  t998 = (0x26 * extract<7:0>(v8819))
  t999 = (0x27 * extract<7:0>(v8819))
  t1000 = (0x28 * extract<7:0>(v8819))
  t1001 = (0x29 * extract<7:0>(v8819))
  t1002 = (0x2a * extract<7:0>(v8819))
  t1003 = (0x2b * extract<7:0>(v8819))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142638b33: mov rax, qword ptr [r12]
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

    // 0x142021cec: imul r10, r15
    r10 = v3389;

    // 0x142021cf0: mov r12, r15
    r12 = v3246;

    // 0x142021d07: sub rdi, r9
    rdi = t55;

    // 0x142021d0a: add r9, rcx
    r9 = t56;

    // 0x142021d0d: sub rdi, r10
    rdi = t57;

    // 0x142021d10: add r9, r10
    r9 = t58;

    // 0x142021d30: imul rcx, rdx
    rcx = t59;

    // 0x142021d44: sub r11, rcx
    r11 = t60;

    // 0x142021d51: add r10, r11
    r10 = t61;

    // 0x142021d54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3176;

    // 0x142021d58: imul r10, rdx
    r10 = v3512;

    // 0x142021d6c: sub r11, rcx
    r11 = t62;

    // 0x142021d6f: sub r11, r10
    r11 = t63;

    // 0x142021d7c: add rbx, r11
    rbx = t64;

    // 0x142021d93: add rax, rcx
    rax = t65;

    // 0x142021d96: sub r11, rcx
    r11 = t66;

    // 0x142021d99: add rax, r10
    rax = t67;

    // 0x142021d9c: sub r11, r10
    r11 = t68;

    // 0x142021da3: imul rbx, r12
    rbx = v3561;

    // 0x142021da7: add rax, rbx
    rax = t69;

    // 0x142021db1: sub r11, rbx
    r11 = t70;

    // 0x142021dbe: add rax, r11
    rax = t71;

    // 0x142021df3: imul rcx, rdx
    rcx = v3722;

    // 0x142021e17: imul r10, r12
    r10 = v3761;

    // 0x142021e3b: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142021e42: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x142021e63: imul r11, r15
    r11 = v3800;

    // 0x142021e7b: xor r13, r10
    r13 = t72;

    // 0x142021e7e: imul r13, r10
    r13 = t73;

    // 0x142021e82: mov rcx, r13
    rcx = v3881;

    // 0x142021e85: shr rcx, 0x3c
    rcx = t74;

    // 0x142021e89: mov rsi, r13
    rsi = v3881;

    // 0x142021e8c: shr rsi, 0x20
    rsi = t75;

    // 0x142021e90: shr rsi, cl
    rsi = t76;

    // 0x142021e93: xor rsi, r13
    rsi = t77;

    // 0x142021e96: imul rsi, r10
    rsi = t78;

    // 0x142021e9a: xor rsi, r14
    rsi = t79;

    // 0x142021e9d: mov r12, qword ptr [r8 + 0x50]
    r12 = v2054;

    // 0x142021eab: mov rbx, r12
    rbx = v3928;

    // 0x142021eae: xor rbx, r11
    rbx = t80;

    // 0x142021eb1: imul rbx, r11
    rbx = t81;

    // 0x142021eb5: mov rcx, rbx
    rcx = v3941;

    // 0x142021eb8: shr rcx, 0x3c
    rcx = t82;

    // 0x142021ebc: mov rdx, rbx
    rdx = v3941;

    // 0x142021ebf: shr rdx, 0x20
    rdx = t83;

    // 0x142021ec3: shr rdx, cl
    rdx = t84;

    // 0x142021ed0: add rax, rsi
    rax = t85;

    // 0x142021ed3: xor rdx, rbx
    rdx = t86;

    // 0x142021ed6: imul rdx, r11
    rdx = t87;

    // 0x142021ee4: mov r11, r12
    r11 = v3928;

    // 0x142021ee7: xor r11, rsi
    r11 = t88;

    // 0x142021eea: imul r11, rsi
    r11 = t89;

    // 0x142021eee: mov rcx, r11
    rcx = v4002;

    // 0x142021ef1: shr rcx, 0x3c
    rcx = t90;

    // 0x142021ef5: mov rbx, r11
    rbx = v4002;

    // 0x142021ef8: shr rbx, 0x20
    rbx = t91;

    // 0x142021efc: shr rbx, cl
    rbx = t92;

    // 0x142021eff: xor rbx, r11
    rbx = t93;

    // 0x142021f02: imul rbx, rsi
    rbx = t94;

    // 0x142021f06: xor rbx, rdx
    rbx = t95;

    // 0x142021f13: xor r11, rbx
    r11 = t96;

    // 0x142021f20: mov rbx, r12
    rbx = v3928;

    // 0x142021f23: xor rbx, rsi
    rbx = t97;

    // 0x142021f26: imul rbx, rsi
    rbx = t98;

    // 0x142021f2a: mov rcx, rbx
    rcx = v4069;

    // 0x142021f2d: shr rcx, 0x3c
    rcx = t99;

    // 0x142021f31: mov r14, rbx
    r14 = v4069;

    // 0x142021f34: shr r14, 0x20
    r14 = t100;

    // 0x142021f38: shr r14, cl
    r14 = t101;

    // 0x142021f3b: xor r14, rbx
    r14 = t102;

    // 0x142021f3e: imul r14, rsi
    r14 = t103;

    // 0x142021f42: xor r14, rdx
    r14 = t104;

    // 0x142021f4f: xor rcx, r14
    rcx = t105;

    // 0x142021f56: imul rdi, r15
    rdi = v3438;

    // 0x142021f5a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3664;

    // 0x142021f5e: imul rsi, r15
    rsi = v4140;

    // 0x142021f66: imul rax, qword ptr [rbp - 0x70]
    rax = t106;

    // 0x142021f6d: or rcx, r11
    rcx = t107;

    // 0x142021f70: sete sil
    rsi = t108;

    // 0x142021f7e: mov rbx, r12
    rbx = v3928;

    // 0x142021f81: xor rbx, r11
    rbx = t109;

    // 0x142021f84: imul rbx, r11
    rbx = t110;

    // 0x142021f88: mov rcx, rbx
    rcx = v4188;

    // 0x142021f8b: shr rcx, 0x3c
    rcx = t111;

    // 0x142021f8f: mov r14, rbx
    r14 = v4188;

    // 0x142021f92: shr r14, 0x20
    r14 = t112;

    // 0x142021f96: shr r14, cl
    r14 = t113;

    // 0x142021f99: xor r14, rbx
    r14 = t114;

    // 0x142021f9c: imul r14, r11
    r14 = t115;

    // 0x142021fa0: xor r14, rdx
    r14 = t116;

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
    rcx = t117;

    // 0x14202200a: and ecx, esi
    rcx = t118;

    // 0x14202200c: mov rdi, rcx
    rdi = v4332;

    // 0x142022020: mov r8, r12
    r8 = v3928;

    // 0x142022023: xor r8, rsi
    r8 = t119;

    // 0x142022026: imul r8, rsi
    r8 = t120;

    // 0x14202202a: mov rcx, r8
    rcx = v4363;

    // 0x14202202d: shr rcx, 0x3c
    rcx = t121;

    // 0x142022031: mov r9, r8
    r9 = v4363;

    // 0x142022034: shr r9, 0x20
    r9 = t122;

    // 0x142022038: shr r9, cl
    r9 = t123;

    // 0x14202203b: xor r9, r8
    r9 = t124;

    // 0x14202203e: imul r9, rsi
    r9 = t125;

    // 0x142022042: xor r9, rdx
    r9 = t126;

    // 0x142022045: sub r9, rax
    r9 = t127;

    // 0x142022052: add r10, r9
    r10 = t128;

    // 0x142022055: imul r10, rdi
    r10 = t129;

    // 0x142022059: add r10, rax
    r10 = t130;

    // 0x142022066: mov rsi, r11
    rsi = v4284;

    // 0x142022069: mov r8, r11
    r8 = v4284;

    // 0x14202206c: xor r8, rdx
    r8 = t131;

    // 0x14202206f: imul r8, rdx
    r8 = t132;

    // 0x142022073: mov rcx, r8
    rcx = v4453;

    // 0x142022076: shr rcx, 0x3c
    rcx = t133;

    // 0x14202207a: mov rax, r8
    rax = v4453;

    // 0x14202207d: shr rax, 0x20
    rax = t134;

    // 0x142022081: shr rax, cl
    rax = t135;

    // 0x142022084: xor rax, r8
    rax = t136;

    // 0x142022091: xor r11, r9
    r11 = t137;

    // 0x142022094: imul r11, r9
    r11 = t138;

    // 0x142022098: mov rcx, r11
    rcx = v4498;

    // 0x14202209b: shr rcx, 0x3c
    rcx = t139;

    // 0x14202209f: mov r8, r11
    r8 = v4498;

    // 0x1420220a2: shr r8, 0x20
    r8 = t140;

    // 0x1420220a6: shr r8, cl
    r8 = t141;

    // 0x1420220a9: imul rax, rdx
    rax = t142;

    // 0x1420220ad: xor r8, r11
    r8 = t143;

    // 0x1420220b0: imul r8, r9
    r8 = t144;

    // 0x1420220b4: xor r8, rax
    r8 = t145;

    // 0x1420220c1: mov r9, rsi
    r9 = v4442;

    // 0x1420220c4: xor r9, rdx
    r9 = t146;

    // 0x1420220c7: imul r9, rdx
    r9 = t147;

    // 0x1420220cb: mov rcx, r9
    rcx = v4560;

    // 0x1420220ce: shr rcx, 0x3c
    rcx = t148;

    // 0x1420220d2: mov r11, r9
    r11 = v4560;

    // 0x1420220d5: shr r11, 0x20
    r11 = t149;

    // 0x1420220d9: shr r11, cl
    r11 = t150;

    // 0x1420220e6: xor rcx, r8
    rcx = t151;

    // 0x1420220e9: mov rdi, rcx
    rdi = v4591;

    // 0x1420220f3: xor r11, r9
    r11 = t152;

    // 0x1420220f6: imul r11, rdx
    r11 = t153;

    // 0x1420220fa: xor r11, rax
    r11 = t154;

    // 0x142022107: xor rcx, r11
    rcx = t155;

    // 0x14202210a: mov r11, rcx
    r11 = v4631;

    // 0x14202211e: mov r8, rsi
    r8 = v4442;

    // 0x142022121: mov rbx, rsi
    rbx = v4442;

    // 0x142022128: xor r8, rdx
    r8 = t156;

    // 0x14202212b: imul r8, rdx
    r8 = t157;

    // 0x14202212f: mov rcx, r8
    rcx = v4675;

    // 0x142022132: shr rcx, 0x3c
    rcx = t158;

    // 0x142022136: mov r9, r8
    r9 = v4675;

    // 0x142022139: shr r9, 0x20
    r9 = t159;

    // 0x14202213d: shr r9, cl
    r9 = t160;

    // 0x142022140: xor r9, r8
    r9 = t161;

    // 0x142022143: imul r9, rdx
    r9 = t162;

    // 0x142022147: xor r9, rax
    r9 = t163;

    // 0x142022154: xor rcx, r9
    rcx = t164;

    // 0x142022157: mov rsi, rcx
    rsi = v4724;

    // 0x142022161: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x142022171: mov r9, qword ptr [rbp - 0x10]
    r9 = v3176;

    // 0x142022189: sub r15, r10
    r15 = t165;

    // 0x14202218c: imul r15, rcx
    r15 = v4783;

    // 0x142022190: mov rcx, r11
    rcx = v4638;

    // 0x142022193: or rcx, rdi
    rcx = t166;

    // 0x142022198: or rcx, rsi
    rcx = t167;

    // 0x14202219b: sete dl
    rdx = t168;

    // 0x14202219e: mov rdi, rdx
    rdi = v4818;

    // 0x1420221ab: mov r8, rbx
    r8 = v4655;

    // 0x1420221ae: xor r8, rdx
    r8 = t169;

    // 0x1420221b1: imul r8, rdx
    r8 = t170;

    // 0x1420221b5: mov rcx, r8
    rcx = v4833;

    // 0x1420221b8: shr rcx, 0x3c
    rcx = t171;

    // 0x1420221bc: mov rbx, r8
    rbx = v4833;

    // 0x1420221bf: shr rbx, 0x20
    rbx = t172;

    // 0x1420221c3: shr rbx, cl
    rbx = t173;

    // 0x1420221c6: and edi, r9d
    rdi = t174;

    // 0x1420221c9: mov r9, rdi
    r9 = v4863;

    // 0x1420221d3: xor rbx, r8
    rbx = t175;

    // 0x1420221d6: imul rbx, rdx
    rbx = t176;

    // 0x1420221da: xor rbx, rax
    rbx = t177;

    // 0x1420221dd: sub rbx, r10
    rbx = t178;

    // 0x1420221e0: sub rbx, r15
    rbx = t179;

    // 0x1420221ed: add r11, rbx
    r11 = t180;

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
    r11 = t181;

    // 0x1420222a1: mov r8, qword ptr [rbp - 0x20]
    r8 = v3401;

    // 0x1420222a8: and cl, byte ptr [rbp - 0x48]
    rcx = t182;

    // 0x1420222b1: movzx edi, cl
    rdi = t183;

    // 0x1420222c5: or rcx, rdi
    rcx = t184;

    // 0x1420222cc: lea rdi, [r15 + r11]
    rdi = t185;

    // 0x1420222d4: mov r13, r15
    r13 = v4791;

    // 0x1420222db: lea r15, [rdi + r10]
    r15 = t186;

    // 0x1420222e9: sub r9, r15
    r9 = t187;

    // 0x1420222ec: imul r9, rcx
    r9 = t188;

    // 0x142022307: mov rbx, r14
    rbx = v5049;

    // 0x14202230a: mov rsi, r14
    rsi = v5049;

    // 0x142022314: xor rbx, rdi
    rbx = v5250;

    // 0x14202231b: mov rcx, rbx
    rcx = v5274;

    // 0x142022322: mov r14, rbx
    r14 = v5274;

    // 0x14202235b: mov r8, rdi
    r8 = v5354;

    // 0x14202236c: mov rdi, rsi
    rdi = v5254;

    // 0x14202236f: xor rdi, rdx
    rdi = v5374;

    // 0x142022376: mov rcx, rdi
    rcx = v5385;

    // 0x14202237d: mov rbx, rdi
    rbx = v5385;

    // 0x142022398: mov rax, rbx
    rax = v5425;

    // 0x14202239b: sub rax, r10
    rax = t189;

    // 0x14202239e: sub rax, r13
    rax = t190;

    // 0x1420223a1: sub rax, r11
    rax = t191;

    // 0x1420223a4: sub rax, r9
    rax = t192;

    // 0x1420223b1: add rdi, rax
    rdi = t193;

    // 0x1420223b8: lea r8, [r9 + rdi]
    r8 = v5226;

    // 0x1420223bc: add r15, r8
    r15 = t194;

    // 0x1420223c9: mov r14, r12
    r14 = v3928;

    // 0x1420223cc: xor r14, rbx
    r14 = t195;

    // 0x1420223cf: imul r14, rbx
    r14 = t196;

    // 0x1420223d3: mov rcx, r14
    rcx = v5512;

    // 0x1420223d6: shr rcx, 0x3c
    rcx = t197;

    // 0x1420223da: mov rax, r14
    rax = v5512;

    // 0x1420223dd: shr rax, 0x20
    rax = t198;

    // 0x1420223e1: shr rax, cl
    rax = t199;

    // 0x1420223ee: sub rdx, r15
    rdx = t200;

    // 0x1420223f1: xor rax, r14
    rax = t201;

    // 0x1420223f4: imul rax, rbx
    rax = t202;

    // 0x142022402: mov r15, r12
    r15 = v3928;

    // 0x142022405: xor r15, r14
    r15 = t203;

    // 0x142022408: imul r15, r14
    r15 = t204;

    // 0x14202240c: mov rcx, r15
    rcx = v5573;

    // 0x14202240f: shr rcx, 0x3c
    rcx = t205;

    // 0x142022413: mov rbx, r15
    rbx = v5573;

    // 0x142022416: shr rbx, 0x20
    rbx = t206;

    // 0x14202241a: shr rbx, cl
    rbx = t207;

    // 0x14202241d: xor rbx, r15
    rbx = t208;

    // 0x142022420: imul rbx, r14
    rbx = t209;

    // 0x142022424: xor rbx, rax
    rbx = t210;

    // 0x142022431: mov r15, r12
    r15 = v3928;

    // 0x142022434: xor r15, r14
    r15 = t211;

    // 0x142022437: imul r15, r14
    r15 = t212;

    // 0x14202243b: mov rcx, r15
    rcx = v5631;

    // 0x14202243e: shr rcx, 0x3c
    rcx = t213;

    // 0x142022442: mov r13, r15
    r13 = v5631;

    // 0x142022445: shr r13, 0x20
    r13 = t214;

    // 0x142022449: shr r13, cl
    r13 = t215;

    // 0x142022456: xor rcx, rbx
    rcx = t216;

    // 0x142022459: xor r13, r15
    r13 = t217;

    // 0x14202245c: imul r13, r14
    r13 = t218;

    // 0x142022460: xor r13, rax
    r13 = t219;

    // 0x14202246d: xor rbx, r13
    rbx = t220;

    // 0x142022470: or rbx, rcx
    rbx = t221;

    // 0x14202247d: mov r15, r12
    r15 = v3928;

    // 0x142022480: xor r15, r14
    r15 = t222;

    // 0x142022483: imul r15, r14
    r15 = t223;

    // 0x142022487: mov rcx, r15
    rcx = v5714;

    // 0x14202248a: shr rcx, 0x3c
    rcx = t224;

    // 0x14202248e: mov r13, r15
    r13 = v5714;

    // 0x142022491: shr r13, 0x20
    r13 = t225;

    // 0x142022495: shr r13, cl
    r13 = t226;

    // 0x142022498: xor r13, r15
    r13 = t227;

    // 0x14202249b: imul r13, r14
    r13 = t228;

    // 0x14202249f: xor r13, rax
    r13 = t229;

    // 0x1420224ac: xor rcx, r13
    rcx = t230;

    // 0x1420224af: mov r15, qword ptr [rbp - 0x18]
    r15 = v3420;

    // 0x1420224c2: imul rdx, rsi
    rdx = v5543;

    // 0x1420224c6: or rcx, rbx
    rcx = t231;

    // 0x1420224ce: sete cl
    rcx = t232;

    // 0x1420224d1: and ecx, r15d
    rcx = t233;

    // 0x1420224d4: mov r14, rcx
    r14 = v5810;

    // 0x1420224e5: xor r12, rbx
    r12 = t234;

    // 0x1420224e8: imul r12, rbx
    r12 = t235;

    // 0x1420224ec: mov rcx, r12
    rcx = v5839;

    // 0x1420224ef: shr rcx, 0x3c
    rcx = t236;

    // 0x1420224f3: mov rsi, r12
    rsi = v5839;

    // 0x1420224f6: shr rsi, 0x20
    rsi = t237;

    // 0x1420224fa: shr rsi, cl
    rsi = t238;

    // 0x1420224fd: xor rsi, r12
    rsi = t239;

    // 0x142022500: imul rsi, rbx
    rsi = t240;

    // 0x142022504: xor rsi, rax
    rsi = t241;

    // 0x14202250e: mov rax, rsi
    rax = v5879;

    // 0x142022511: sub rax, r10
    rax = t242;

    // 0x142022514: sub rax, qword ptr [rbp - 0x30]
    rax = t243;

    // 0x142022518: sub rax, r11
    rax = t244;

    // 0x14202251b: sub rax, r9
    rax = t245;

    // 0x14202251e: sub rax, rdi
    rax = v5923;

    // 0x142022521: add r10, qword ptr [rbp - 0xb8]
    r10 = t246;

    // 0x142022528: add r10, qword ptr [rbp - 0x38]
    r10 = t247;

    // 0x14202252c: add r10, r8
    r10 = t248;

    // 0x14202252f: sub rax, rdx
    rax = t249;

    // 0x142022532: add r10, rdx
    r10 = t250;

    // 0x14202253f: add rcx, r10
    rcx = t251;

    // 0x14202254c: add rax, rdx
    rax = t252;

    // 0x14202254f: imul rax, r14
    rax = t253;

    // 0x142022553: add rcx, rax
    rcx = t254;

    // 0x142022567: mov r13, qword ptr [rbp - 0x68]
    r13 = v4442;

    // 0x14202256b: and rax, r13
    rax = t255;

    // 0x14202256e: add rax, rax
    rax = t256;

    // 0x14202257b: add r15, r13
    r15 = t257;

    // 0x14202257e: mov rcx, r15
    rcx = v6043;

    // 0x142022581: sub r15, rax
    r15 = t258;

    // 0x14202258e: mov rax, qword ptr [rbp - 0x40]
    rax = v4258;

    // 0x142022592: imul r11, rax
    r11 = t259;

    // 0x1420225a0: imul rax, rdx
    rax = t260;

    // 0x1420225b5: mov rdx, r13
    rdx = v6024;

    // 0x1420225b8: and rdx, rax
    rdx = t261;

    // 0x1420225bb: and rcx, rax
    rcx = t262;

    // 0x1420225be: mov rsi, r13
    rsi = v6024;

    // 0x1420225c1: shr rsi, 0x23
    rsi = t263;

    // 0x1420225c5: mov rdi, r13
    rdi = v6024;

    // 0x1420225c8: shr rdi, 0x22
    rdi = t264;

    // 0x1420225cc: and edi, 0xb4d2af1
    rdi = t265;

    // 0x1420225d5: adc esi, 0
    rsi = t266;

    // 0x1420225d8: and r15, rax
    r15 = t267;

    // 0x1420225de: sbb esi, edi
    rsi = t268;

    // 0x1420225e0: add esi, 0x15a69578
    rsi = t269;

    // 0x1420225e6: shl rsi, 0x23
    rsi = t270;

    // 0x1420225ea: add r15, r11
    r15 = t271;

    // 0x1420225ed: add r15, rsi
    r15 = t272;

    // 0x1420225f0: mov rax, qword ptr [rbp - 0x70]
    rax = v3123;

    // 0x1420225f4: or rax, qword ptr [rbp - 0xb0]
    rax = t273;

    // 0x1420225ff: imul r15, rax
    r15 = t274;

    // 0x142022603: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4863;

    // 0x14202260a: or rcx, qword ptr [rbp - 0xa0]
    rcx = t275;

    // 0x142022615: sub r11, r15
    r11 = t276;

    // 0x142022618: mov rax, qword ptr [rbp - 0xc8]
    rax = v3257;

    // 0x14202261f: lea rbx, [r11 + rax]
    rbx = t277;

    // 0x142022623: imul rbx, rcx
    rbx = t278;

    // 0x142022627: mov rax, qword ptr [rbp - 0x60]
    rax = v5354;

    // 0x14202262b: or rax, qword ptr [rbp - 0x10]
    rax = v5170;

    // 0x142022638: mov eax, r13d
    rax = t279;

    // 0x14202263b: and eax, ecx
    rax = t280;

    // 0x14202263d: add eax, eax
    rax = t281;

    // 0x14202263f: lea edx, [rcx + r13]
    rdx = t282;

    // 0x142022648: and edx, edi
    rdx = t283;

    // 0x14202264a: neg eax
    rax = t284;

    // 0x14202264c: lea r10d, [rax + r13]
    r10 = t285;

    // 0x142022650: add r10d, 0xb164da
    r10 = t286;

    // 0x142022657: and r10d, edi
    r10 = t287;

    // 0x14202265a: mov r14, r13
    r14 = v6024;

    // 0x14202265d: shr r14, 0x19
    r14 = t288;

    // 0x142022661: mov rax, r13
    rax = v6024;

    // 0x142022664: shr rax, 0x18
    rax = t289;

    // 0x14202266f: mov r8d, eax
    r8 = t290;

    // 0x142022672: and r8d, 0x4b534a
    r8 = t291;

    // 0x14202267d: setb al
    rax = t292;

    // 0x142022686: seta r12b
    r12 = t293;

    // 0x14202268a: add r14d, eax
    r14 = t294;

    // 0x142022692: add ecx, r14d
    rcx = t295;

    // 0x142022695: mov esi, ecx
    rsi = t295;

    // 0x142022697: and esi, edi
    rsi = t296;

    // 0x142022699: sub ecx, r8d
    rcx = t297;

    // 0x14202269c: sub ecx, r12d
    rcx = t298;

    // 0x14202269f: and edi, ecx
    rdi = t299;

    // 0x1420226a1: shl rcx, 0x19
    rcx = t300;

    // 0x1420226a5: or r10, rcx
    r10 = t301;

    // 0x1420226a8: mov r9, r13
    r9 = v6024;

    // 0x1420226ab: shr r9, 0x32
    r9 = t302;

    // 0x1420226af: mov rdx, r13
    rdx = v6024;

    // 0x1420226b2: shr rdx, 0x31
    rdx = t303;

    // 0x1420226b6: and edx, 0x167c
    rdx = t304;

    // 0x1420226c5: sete cl
    rcx = t305;

    // 0x1420226c8: and ecx, eax
    rcx = t306;

    // 0x1420226d5: setb al
    rax = t307;

    // 0x1420226d8: or eax, ecx
    rax = t308;

    // 0x1420226de: seta cl
    rcx = t309;

    // 0x1420226e1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3635;

    // 0x1420226e8: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3853;

    // 0x1420226ef: mov r14, qword ptr [rbp - 0x28]
    r14 = v4142;

    // 0x1420226f9: or r8d, r12d
    r8 = t310;

    // 0x1420226fc: sete sil
    rsi = t311;

    // 0x142022700: and esi, r12d
    rsi = t312;

    // 0x142022703: or esi, ecx
    rsi = t313;

    // 0x142022705: or esi, edx
    rsi = t314;

    // 0x142022707: add eax, r9d
    rax = t315;

    // 0x14202270a: sub eax, esi
    rax = t316;

    // 0x142022716: and rcx, r10
    rcx = t317;

    // 0x142022719: add eax, 0x2b3e
    rax = t318;

    // 0x14202271e: shl rax, 0x32
    rax = t319;

    // 0x142022722: or rcx, rax
    rcx = t320;

    // 0x142022725: sub r11, rbx
    r11 = t321;

    // 0x142022728: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4299;

    // 0x14202272f: lea rax, [r11 + rsi]
    rax = t322;

    // 0x14202273d: imul rsi, rdx
    rsi = t323;

    // 0x142022741: add r15, qword ptr [rbp - 0xd8]
    r15 = t324;

    // 0x142022748: add r15, rbx
    r15 = t325;

    // 0x14202274b: add rsi, r11
    rsi = t326;

    // 0x14202274e: lea rdx, [r11 + rcx]
    rdx = t327;

    // 0x142022752: imul rdx, qword ptr [rbp - 0x40]
    rdx = t328;

    // 0x142022757: sub rax, rdx
    rax = t329;

    // 0x14202275a: sub rsi, rdx
    rsi = t330;

    // 0x14202275d: add r15, rdx
    r15 = t331;

    // 0x142022760: imul rax, qword ptr [rbp - 0x20]
    rax = v6741;

    // 0x142022765: sub rsi, rax
    rsi = t332;

    // 0x142022768: add r15, rax
    r15 = t333;

    // 0x14202276b: imul rsi, qword ptr [rbp - 0x18]
    rsi = t334;

    // 0x142022770: add r15, rsi
    r15 = t335;

    // 0x142022778: mov edx, r13d
    rdx = t336;

    // 0x14202277b: and edx, eax
    rdx = t337;

    // 0x14202277d: add edx, edx
    rdx = t338;

    // 0x14202277f: lea esi, [rax + r13]
    rsi = t339;

    // 0x142022788: and esi, edi
    rsi = t340;

    // 0x14202278a: neg edx
    rdx = t341;

    // 0x14202278c: add edx, r13d
    rdx = t342;

    // 0x14202278f: add edx, 0x556af1
    rdx = t343;

    // 0x142022795: and edx, edi
    rdx = t344;

    // 0x142022797: mov r8, r13
    r8 = v6024;

    // 0x14202279a: shr r8, 0x17
    r8 = t345;

    // 0x14202279e: and r8d, 0xff8e15f2
    r8 = t346;

    // 0x1420227aa: setb r9b
    r9 = t347;

    // 0x1420227b2: seta bl
    rbx = t348;

    // 0x1420227b5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6358;

    // 0x1420227bc: lea eax, [r9 + rsi]
    rax = t349;

    // 0x1420227c0: add eax, 0xffc70af9
    rax = t350;

    // 0x1420227c5: mov r10d, eax
    r10 = t350;

    // 0x1420227c8: and r10d, edi
    r10 = t351;

    // 0x1420227cb: sub eax, r8d
    rax = t352;

    // 0x1420227ce: sub eax, ebx
    rax = t353;

    // 0x1420227d0: and edi, eax
    rdi = t354;

    // 0x1420227d2: shl rax, 0x18
    rax = t355;

    // 0x1420227d6: or rdx, rax
    rdx = t356;

    // 0x1420227d9: lea r14d, [r9 + rsi]
    r14 = t357;

    // 0x1420227dd: mov r11, r13
    r11 = v6024;

    // 0x1420227e0: shr r11, 0x30
    r11 = t358;

    // 0x1420227e4: mov rsi, r13
    rsi = v6024;

    // 0x1420227e7: shr rsi, 0x2f
    rsi = t359;

    // 0x1420227eb: and esi, 0x1c721
    rsi = t360;

    // 0x1420227fb: setb r12b
    r12 = t361;

    // 0x142022808: sete al
    rax = t362;

    // 0x14202280b: and eax, r9d
    rax = t363;

    // 0x14202280e: or eax, r12d
    rax = t364;

    // 0x142022811: or r8d, ebx
    r8 = t365;

    // 0x142022814: neg r8d
    r8 = t366;

    // 0x142022821: sete r9b
    r9 = t367;

    // 0x142022825: and r9d, ebx
    r9 = t368;

    // 0x14202282d: seta bl
    rbx = t369;

    // 0x142022830: or ebx, r9d
    rbx = t370;

    // 0x142022833: add ebx, esi
    rbx = t371;

    // 0x142022835: add eax, r11d
    rax = t372;

    // 0x142022838: sub eax, ebx
    rax = t373;

    // 0x142022844: and r12, rdx
    r12 = t374;

    // 0x142022847: add eax, 0x6390
    rax = t375;

    // 0x14202284c: shl rax, 0x30
    rax = t376;

    // 0x142022850: or r12, rax
    r12 = t377;

    // 0x142022853: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4724;

    // 0x14202285a: or rsi, qword ptr [rbp - 0x110]
    rsi = t378;

    // 0x142022861: mov r8b, byte ptr [rbp - 1]
    r8 = t379;

    // 0x142022865: mov eax, r8d
    rax = t380;

    // 0x142022868: mov dl, byte ptr [rbp - 2]
    rdx = t381;

    // 0x14202286b: or al, dl
    rax = t382;

    // 0x14202286d: or rsi, qword ptr [rbp - 0x118]
    rsi = t383;

    // 0x142022874: setne bl
    rbx = t384;

    // 0x142022877: or bl, dl
    rbx = t384;

    // 0x142022879: and bl, al
    rbx = t385;

    // 0x14202287b: mov rax, qword ptr [rbp - 0x18]
    rax = v5810;

    // 0x14202287f: or rax, qword ptr [rbp - 0x20]
    rax = t386;

    // 0x142022883: mov rdx, rax
    rdx = v7233;

    // 0x142022886: mov r11, rax
    r11 = v7233;

    // 0x14202288d: or rdx, qword ptr [rbp - 0x10]
    rdx = t387;

    // 0x142022891: movzx eax, bl
    rax = t388;

    // 0x142022894: or rdx, rax
    rdx = t389;

    // 0x142022897: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3349;

    // 0x14202289b: xor sil, 1
    rsi = t390;

    // 0x14202289f: mov al, byte ptr [rbp - 0x58]
    rax = t391;

    // 0x1420228a2: or sil, al
    rsi = t390;

    // 0x1420228a5: mov rdi, rsi
    rdi = v7284;

    // 0x1420228a8: mov ebx, r8d
    rbx = t392;

    // 0x1420228ab: or bl, al
    rbx = t393;

    // 0x1420228ad: mov esi, eax
    rsi = t394;

    // 0x1420228af: movzx r8d, dil
    r8 = t395;

    // 0x1420228b6: and r8d, eax
    r8 = t396;

    // 0x1420228b9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5354;

    // 0x1420228bd: or rdx, rdi
    rdx = v7266;

    // 0x1420228c0: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4271;

    // 0x1420228c7: sub rbx, r12
    rbx = t397;

    // 0x1420228ca: imul rbx, rdx
    rbx = t398;

    // 0x1420228ce: add rbx, r12
    rbx = t399;

    // 0x1420228d1: mov rax, qword ptr [rbp - 0xe8]
    rax = v5330;

    // 0x1420228e8: and eax, r8d
    rax = t400;

    // 0x1420228eb: or rax, r11
    rax = t401;

    // 0x1420228ee: sub r13, rcx
    r13 = t402;

    // 0x1420228f1: imul r13, rax
    r13 = t403;

    // 0x1420228f5: add r13, rcx
    r13 = t404;

    // 0x142022906: mov r10, qword ptr [rbp - 0x50]
    r10 = v2807;

    // 0x14202290d: mov r9, qword ptr [rbp - 0x148]
    r9 = v4286;

    // 0x142022914: mov rcx, r9
    rcx = v7428;

    // 0x142022927: or r8, r11
    r8 = t405;

    // 0x14202292a: or r8, rdi
    r8 = v7450;

    // 0x14202292d: imul r8, rsi
    r8 = t406;

    // 0x14202293e: add r14, r8
    r14 = t407;

    // 0x142022948: mov rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x14202294c: sub rax, rcx
    rax = v7499;

    // 0x14202294f: imul rax, rdx
    rax = t408;

    // 0x142022968: mov rax, qword ptr [rbp - 0xc0]
    rax = v3335;

    // 0x14202296f: sub rax, rcx
    rax = t409;

    // 0x14202297c: add rax, r9
    rax = t410;

    // 0x14202297f: mov r10, qword ptr [rbp - 0x30]
    r10 = v6229;

    // 0x142022983: or r10, qword ptr [rbp - 0x38]
    r10 = t411;

    // 0x142022987: imul r10, rax
    r10 = t412;

    // 0x142022995: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5049;

    // 0x14202299c: mov r13, rdi
    r13 = v7579;

    // 0x14202299f: xor r13, r11
    r13 = v7577;

    // 0x1420229a6: mov rcx, r13
    rcx = v7590;

    // 0x1420229ad: mov rsi, r13
    rsi = v7590;

    // 0x1420229c1: mov r8, rdi
    r8 = v7579;

    // 0x1420229c4: xor r8, rdx
    r8 = v7619;

    // 0x1420229cb: mov rcx, r8
    rcx = v7630;

    // 0x1420229d2: mov rax, r8
    rax = v7630;

    // 0x142022a04: mov rsi, rdi
    rsi = v7579;

    // 0x142022a07: xor rsi, rdx
    rsi = v7697;

    // 0x142022a0e: mov rcx, rsi
    rcx = v7708;

    // 0x142022a15: mov r11, rsi
    r11 = v7708;

    // 0x142022a40: xor rdi, rdx
    rdi = v7764;

    // 0x142022a47: mov rcx, rdi
    rcx = v7773;

    // 0x142022a4e: mov r13, rdi
    r13 = v7773;

    // 0x142022a58: or rsi, r8
    rsi = v7690;

    // 0x142022a72: mov r8, qword ptr [rbp - 0x58]
    r8 = v7486;

    // 0x142022a76: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7509;

    // 0x142022a7a: add rdx, r8
    rdx = v7838;

    // 0x142022a7f: or rax, rsi
    rax = v7802;

    // 0x142022a82: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x142022a89: mov r13, qword ptr [rbp - 0xe0]
    r13 = v6003;

    // 0x142022a9b: mov rax, qword ptr [rbp - 0x68]
    rax = v7398;

    // 0x142022ab7: add r10, qword ptr [rbp - 0x48]
    r10 = t413;

    // 0x142022abb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3335;

    // 0x142022ac2: and rdx, 0xffffffffffffff00
    rdx = t414;

    // 0x142022ac9: sub rdx, r10
    rdx = t415;

    // 0x142022acc: add rdx, r9
    rdx = t416;

    // 0x142022acf: add rdx, rcx
    rdx = v7961;

    // 0x142022ae0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5157;

    // 0x142022ae7: imul rdi, rdx
    rdi = v7969;

    // 0x142022aeb: sub rcx, r10
    rcx = t417;

    // 0x142022aee: sub rcx, rdi
    rcx = t418;

    // 0x142022afb: add rax, rcx
    rax = t419;

    // 0x142022afe: imul rax, qword ptr [rbp - 0x130]
    rax = t420;

    // 0x142022b06: sub r9, r10
    r9 = t421;

    // 0x142022b17: lea rsi, [r9 + r8]
    rsi = v8022;

    // 0x142022b1b: add rcx, r9
    rcx = v8022;

    // 0x142022b1e: sub rdx, rdi
    rdx = t422;

    // 0x142022b21: sub rsi, rdi
    rsi = t423;

    // 0x142022b24: sub rcx, rdi
    rcx = t424;

    // 0x142022b27: add rdi, r10
    rdi = t425;

    // 0x142022b2a: sub rdx, rax
    rdx = t426;

    // 0x142022b2d: sub rsi, rax
    rsi = t427;

    // 0x142022b30: sub rcx, rax
    rcx = t428;

    // 0x142022b33: add rdi, rax
    rdi = t429;

    // 0x142022b36: mov r9, qword ptr [rbp - 0x60]
    r9 = v5354;

    // 0x142022b3e: sub rsi, rdx
    rsi = v8086;

    // 0x142022b41: sub rcx, rdx
    rcx = v8094;

    // 0x142022b44: add rdi, rdx
    rdi = v8102;

    // 0x142022b47: mov r10, qword ptr [rbp - 0x20]
    r10 = v5781;

    // 0x142022b4b: imul rsi, r10
    rsi = v8116;

    // 0x142022b4f: sub rcx, rsi
    rcx = t430;

    // 0x142022b52: add rdi, rsi
    rdi = t431;

    // 0x142022b5f: add rax, rdi
    rax = t432;

    // 0x142022b62: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5810;

    // 0x142022b66: imul rcx, rbx
    rcx = t433;

    // 0x142022b6a: add rax, rcx
    rax = t434;

    // 0x142022b74: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5049;

    // 0x142022b7b: mov rax, qword ptr [rbp - 0x150]
    rax = v4312;

    // 0x142022b82: sub rcx, rax
    rcx = t435;

    // 0x142022b85: imul rcx, qword ptr [rbp - 0x38]
    rcx = t436;

    // 0x142022b8a: add rcx, rax
    rcx = t437;

    // 0x142022b8d: sub r12, rcx
    r12 = t438;

    // 0x142022b90: imul r12, qword ptr [rbp - 0x30]
    r12 = t439;

    // 0x142022b95: mov rax, qword ptr [rbp - 0xc8]
    rax = v3257;

    // 0x142022b9c: sub rax, rcx
    rax = t440;

    // 0x142022b9f: mov rsi, rcx
    rsi = v8213;

    // 0x142022ba2: sub rax, r12
    rax = t441;

    // 0x142022ba5: imul rax, qword ptr [rbp - 0x40]
    rax = t442;

    // 0x142022baa: mov rcx, rax
    rcx = v8253;

    // 0x142022bad: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4271;

    // 0x142022bb4: sub rdx, rsi
    rdx = t443;

    // 0x142022bb7: lea rax, [rsi + r12]
    rax = t444;

    // 0x142022bbb: sub rdx, r12
    rdx = t445;

    // 0x142022bbe: add rax, rcx
    rax = t446;

    // 0x142022bc1: sub rdx, rcx
    rdx = t447;

    // 0x142022bc4: imul rdx, qword ptr [rbp - 0x28]
    rdx = t448;

    // 0x142022bc9: add rdx, rax
    rdx = t449;

    // 0x142022be8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5879;

    // 0x142022bef: sub rcx, rax
    rcx = v8332;

    // 0x142022bfc: add rcx, rdx
    rcx = t450;

    // 0x142022bff: mov rdx, rcx
    rdx = v8344;

    // 0x142022c02: add rax, qword ptr [rbp - 0xb8]
    rax = v4245;

    // 0x142022c16: imul rdx, rbx
    rdx = t451;

    // 0x142022c1a: add rcx, rdx
    rcx = t452;

    // 0x142022c2e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3123;

    // 0x142022c32: imul rax, rdx
    rax = t453;

    // 0x142022c40: imul rcx, rdx
    rcx = t454;

    // 0x142022c4e: add rdx, rcx
    rdx = t455;

    // 0x142022c51: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t456;

    // 0x142022c59: sub rcx, rdx
    rcx = t457;

    // 0x142022c66: add rsi, rcx
    rsi = t458;

    // 0x142022c69: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v8433;

    // 0x142022c71: mov r8, qword ptr [rbp - 0x10]
    r8 = v5170;

    // 0x142022c75: or r8, qword ptr [rbp - 0x90]
    r8 = t459;

    // 0x142022c7c: sub rcx, rsi
    rcx = t460;

    // 0x142022c89: add rdi, rcx
    rdi = t461;

    // 0x142022c8c: imul rdi, r8
    rdi = t462;

    // 0x142022c90: sub rcx, rdi
    rcx = t463;

    // 0x142022c93: mov r8, r9
    r8 = v8110;

    // 0x142022c9a: sub rcx, r8
    rcx = v8476;

    // 0x142022c9d: mov r9, r8
    r9 = v8486;

    // 0x142022caa: add r8, rcx
    r8 = t464;

    // 0x142022cad: imul r8, r10
    r8 = v8502;

    // 0x142022cb1: sub rcx, r8
    rcx = t465;

    // 0x142022cb4: imul rcx, rbx
    rcx = t466;

    // 0x142022cb8: add rax, qword ptr [rbp - 0x158]
    rax = t467;

    // 0x142022cbf: add rax, rdx
    rax = t468;

    // 0x142022cc2: add rax, rsi
    rax = t469;

    // 0x142022cc5: add rax, rdi
    rax = t470;

    // 0x142022cc8: add rax, r9
    rax = v8550;

    // 0x142022ccb: add rax, r8
    rax = t471;

    // 0x142022cce: add rax, rcx
    rax = t472;

    // 0x142022cdb: add rcx, rax
    rcx = t473;

    // 0x142022cde: add rcx, r13
    rcx = t474;

    // 0x142022ce1: mov r12, r11
    r12 = v7862;

    // 0x142022ceb: pop rbp
    rbp = v2057;

    // 0x1403a2dac: mov rsp, r12
    rsp = v8600;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6789;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7343;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7899;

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
    rax = v7478;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7840;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8178;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8299;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000f69e: mov rax, rcx
    rax = v8628;

    // 0x14000f6a1: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000f6ab: mov r9, rdx
    r9 = v8684;

    // 0x14000f6ae: imul r9, r8
    r9 = t475;

    // 0x14000f6b2: mov r10, r9
    r10 = v8744;

    // 0x14000f6b5: shr r10, 0x20
    r10 = t476;

    // 0x14000f6b9: mov rcx, r9
    rcx = v8744;

    // 0x14000f6bc: shr rcx, 0x3c
    rcx = t477;

    // 0x14000f6c0: shr r10, cl
    r10 = t478;

    // 0x14000f6c3: xor r10, r9
    r10 = t479;

    // 0x14000f6c6: imul r10, r8
    r10 = t480;

    // 0x14000f6ca: xor r10, rdx
    r10 = t481;

    // 0x14000f6cd: mov bl, byte ptr [rax + 8]
    rbx = t482;

    // 0x14000f6d0: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000f6e3: imul rax, r10
    rax = t483;

    // 0x14000f6f1: xor rcx, rdx
    rcx = t484;

    // 0x14000f6f4: xor rcx, rax
    rcx = t485;

    // 0x14000f701: imul rax, r10
    rax = t486;

    // 0x14000f70c: sub rdx, rax
    rdx = t487;

    // 0x14000f70f: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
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
    *(uint8_t*)0x7fff001fee77 = t495;
    *(uint8_t*)0x7fff001fee76 = t496;
    *(uint8_t*)0x7fff001fee75 = t497;
    *(uint8_t*)0x7fff001fee74 = t498;
    *(uint8_t*)0x7fff001fee73 = t499;
    *(uint8_t*)0x7fff001fee72 = t500;
    *(uint8_t*)0x7fff001fee71 = t501;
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
    *(uint8_t*)0x7fff001fee97 = t502;
    *(uint8_t*)0x7fff001fee96 = t503;
    *(uint8_t*)0x7fff001fee95 = t504;
    *(uint8_t*)0x7fff001fee94 = t505;
    *(uint8_t*)0x7fff001fee93 = t506;
    *(uint8_t*)0x7fff001fee92 = t507;
    *(uint8_t*)0x7fff001fee91 = t508;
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
    *(uint8_t*)0x7fff001feecf = t509;
    *(uint8_t*)0x7fff001feece = t510;
    *(uint8_t*)0x7fff001feecd = t511;
    *(uint8_t*)0x7fff001feecc = t512;
    *(uint8_t*)0x7fff001feecb = t513;
    *(uint8_t*)0x7fff001feeca = t514;
    *(uint8_t*)0x7fff001feec9 = t515;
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
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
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
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t530;
    *(uint8_t*)0x7fff001fef3e = t531;
    *(uint8_t*)0x7fff001fef3d = t532;
    *(uint8_t*)0x7fff001fef3c = t533;
    *(uint8_t*)0x7fff001fef3b = t534;
    *(uint8_t*)0x7fff001fef3a = t535;
    *(uint8_t*)0x7fff001fef39 = t536;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t537;
    *(uint8_t*)0x7fff001fef46 = t538;
    *(uint8_t*)0x7fff001fef45 = t539;
    *(uint8_t*)0x7fff001fef44 = t540;
    *(uint8_t*)0x7fff001fef43 = t541;
    *(uint8_t*)0x7fff001fef42 = t542;
    *(uint8_t*)0x7fff001fef41 = t543;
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
    *(uint8_t*)0x7fff001fef67 = t544;
    *(uint8_t*)0x7fff001fef66 = t545;
    *(uint8_t*)0x7fff001fef65 = t546;
    *(uint8_t*)0x7fff001fef64 = t547;
    *(uint8_t*)0x7fff001fef63 = t548;
    *(uint8_t*)0x7fff001fef62 = t549;
    *(uint8_t*)0x7fff001fef61 = t550;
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
    *(uint8_t*)0x7fff001fef97 = t551;
    *(uint8_t*)0x7fff001fef96 = t552;
    *(uint8_t*)0x7fff001fef95 = t553;
    *(uint8_t*)0x7fff001fef94 = t554;
    *(uint8_t*)0x7fff001fef93 = t555;
    *(uint8_t*)0x7fff001fef92 = t556;
    *(uint8_t*)0x7fff001fef91 = t557;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t558;
    *(uint8_t*)0x7fff001fef9e = t559;
    *(uint8_t*)0x7fff001fef9d = t560;
    *(uint8_t*)0x7fff001fef9c = t561;
    *(uint8_t*)0x7fff001fef9b = t562;
    *(uint8_t*)0x7fff001fef9a = t563;
    *(uint8_t*)0x7fff001fef99 = t564;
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
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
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

    // 0x140392969: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142638b44: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142638b55: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142021aca: push rbp
    *(uint8_t*)0x7fff001fee37 = t544;
    *(uint8_t*)0x7fff001fee36 = t545;
    *(uint8_t*)0x7fff001fee35 = t546;
    *(uint8_t*)0x7fff001fee34 = t547;
    *(uint8_t*)0x7fff001fee33 = t548;
    *(uint8_t*)0x7fff001fee32 = t549;
    *(uint8_t*)0x7fff001fee31 = t550;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142021ae5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t572;
    *(uint8_t*)0x7fff001fedbe = t573;
    *(uint8_t*)0x7fff001fedbd = t574;
    *(uint8_t*)0x7fff001fedbc = t575;
    *(uint8_t*)0x7fff001fedbb = t576;
    *(uint8_t*)0x7fff001fedba = t577;
    *(uint8_t*)0x7fff001fedb9 = t578;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x142021b12: mov r13d, eax
    *(bytes<0>*)<sym> = t579;

    // 0x142021bfe: cmp r11, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x142021c09: and edx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x142021c0f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t582;
    *(uint8_t*)0x7fff001fedc6 = t583;
    *(uint8_t*)0x7fff001fedc5 = t584;
    *(uint8_t*)0x7fff001fedc4 = t585;
    *(uint8_t*)0x7fff001fedc3 = t586;
    *(uint8_t*)0x7fff001fedc2 = t587;
    *(uint8_t*)0x7fff001fedc1 = t588;
    *(uint64_t*)0x7fff001fedc0 = v3123;

    // 0x142021c1d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x72f91f0c4301c983;

    // 0x142021c20: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142021c31: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x72f91f0c4301c984;

    // 0x142021c38: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3176;

    // 0x142021c5c: cmp r8, r10
    *(bytes<0>*)<sym> = 0x2be10fb16bbb218b;

    // 0x142021c6f: cmp r8, r10
    *(bytes<0>*)<sym> = 0x2be10fb16bbb218c;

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
    *(uint8_t*)0x7fff001fed6f = t589;
    *(uint8_t*)0x7fff001fed6e = t590;
    *(uint8_t*)0x7fff001fed6d = t591;
    *(uint8_t*)0x7fff001fed6c = t592;
    *(uint8_t*)0x7fff001fed6b = t593;
    *(uint8_t*)0x7fff001fed6a = t594;
    *(uint8_t*)0x7fff001fed69 = t595;
    *(uint64_t*)0x7fff001fed68 = v3257;

    // 0x142021cc7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t596;
    *(uint8_t*)0x7fff001fed76 = t597;
    *(uint8_t*)0x7fff001fed75 = t598;
    *(uint8_t*)0x7fff001fed74 = t599;
    *(uint8_t*)0x7fff001fed73 = t600;
    *(uint8_t*)0x7fff001fed72 = t601;
    *(uint8_t*)0x7fff001fed71 = t602;
    *(uint64_t*)0x7fff001fed70 = v3335;

    // 0x142021cce: shr eax, 0x1f
    *(bytes<0>*)<sym> = t603;

    // 0x142021cd1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t604;
    *(uint8_t*)0x7fff001fedee = t605;
    *(uint8_t*)0x7fff001feded = t606;
    *(uint8_t*)0x7fff001fedec = t607;
    *(uint8_t*)0x7fff001fedeb = t608;
    *(uint8_t*)0x7fff001fedea = t609;
    *(uint8_t*)0x7fff001fede9 = t610;
    *(uint64_t*)0x7fff001fede8 = v3349;

    // 0x142021d00: cmp r8, r11
    *(bytes<0>*)<sym> = 0x7050000b095ad3e;

    // 0x142021d9f: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3401;

    // 0x142021daa: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t611;
    *(uint8_t*)0x7fff001fecf6 = t612;
    *(uint8_t*)0x7fff001fecf5 = t613;
    *(uint8_t*)0x7fff001fecf4 = t614;
    *(uint8_t*)0x7fff001fecf3 = t615;
    *(uint8_t*)0x7fff001fecf2 = t616;
    *(uint8_t*)0x7fff001fecf1 = t617;
    *(uint64_t*)0x7fff001fecf0 = v3635;

    // 0x142021dc1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v3664;

    // 0x142021ddf: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xc8;
    *(uint8_t*)0x7fff001fede6 = 0x41;
    *(uint8_t*)0x7fff001fede5 = 0x8b;
    *(uint8_t*)0x7fff001fede4 = 0xf1;
    *(uint8_t*)0x7fff001fede3 = 0x3a;
    *(uint8_t*)0x7fff001fede2 = 0x2c;
    *(uint8_t*)0x7fff001fede1 = 0xc1;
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
    *(uint8_t*)0x7fff001fee0f = t625;
    *(uint8_t*)0x7fff001fee0e = t626;
    *(uint8_t*)0x7fff001fee0d = t627;
    *(uint8_t*)0x7fff001fee0c = t628;
    *(uint8_t*)0x7fff001fee0b = t629;
    *(uint8_t*)0x7fff001fee0a = t630;
    *(uint8_t*)0x7fff001fee09 = t631;
    *(uint64_t*)0x7fff001fee08 = v4142;

    // 0x142021fad: cmp r14, rcx
    *(bytes<0>*)<sym> = t632;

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
    *(uint8_t*)0x7fff001fedf7 = t633;
    *(uint8_t*)0x7fff001fedf6 = t634;
    *(uint8_t*)0x7fff001fedf5 = t635;
    *(uint8_t*)0x7fff001fedf4 = t636;
    *(uint8_t*)0x7fff001fedf3 = t637;
    *(uint8_t*)0x7fff001fedf2 = t638;
    *(uint8_t*)0x7fff001fedf1 = t639;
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
    *(uint8_t*)0x7fff001fed2f = t640;
    *(uint8_t*)0x7fff001fed2e = t641;
    *(uint8_t*)0x7fff001fed2d = t642;
    *(uint8_t*)0x7fff001fed2c = t643;
    *(uint8_t*)0x7fff001fed2b = t644;
    *(uint8_t*)0x7fff001fed2a = t645;
    *(uint8_t*)0x7fff001fed29 = t646;
    *(uint64_t*)0x7fff001fed28 = v4299;

    // 0x142021ff7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t647;
    *(uint8_t*)0x7fff001fece6 = t648;
    *(uint8_t*)0x7fff001fece5 = t649;
    *(uint8_t*)0x7fff001fece4 = t650;
    *(uint8_t*)0x7fff001fece3 = t651;
    *(uint8_t*)0x7fff001fece2 = t652;
    *(uint8_t*)0x7fff001fece1 = t653;
    *(uint64_t*)0x7fff001fece0 = v4312;

    // 0x14202200a: and ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x14202200f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t655;
    *(uint8_t*)0x7fff001fed86 = t656;
    *(uint8_t*)0x7fff001fed85 = t657;
    *(uint8_t*)0x7fff001fed84 = t658;
    *(uint8_t*)0x7fff001fed83 = t659;
    *(uint8_t*)0x7fff001fed82 = t660;
    *(uint8_t*)0x7fff001fed81 = t661;
    *(uint64_t*)0x7fff001fed80 = v4332;

    // 0x1420220ec: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t662;
    *(uint8_t*)0x7fff001fed1e = t663;
    *(uint8_t*)0x7fff001fed1d = t664;
    *(uint8_t*)0x7fff001fed1c = t665;
    *(uint8_t*)0x7fff001fed1b = t666;
    *(uint8_t*)0x7fff001fed1a = t667;
    *(uint8_t*)0x7fff001fed19 = t668;
    *(uint64_t*)0x7fff001fed18 = v4591;

    // 0x14202210d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t669;
    *(uint8_t*)0x7fff001fed26 = t670;
    *(uint8_t*)0x7fff001fed25 = t671;
    *(uint8_t*)0x7fff001fed24 = t672;
    *(uint8_t*)0x7fff001fed23 = t673;
    *(uint8_t*)0x7fff001fed22 = t674;
    *(uint8_t*)0x7fff001fed21 = t675;
    *(uint64_t*)0x7fff001fed20 = v4631;

    // 0x142022124: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t676;
    *(uint8_t*)0x7fff001fedce = t677;
    *(uint8_t*)0x7fff001fedcd = t678;
    *(uint8_t*)0x7fff001fedcc = t679;
    *(uint8_t*)0x7fff001fedcb = t680;
    *(uint8_t*)0x7fff001fedca = t681;
    *(uint8_t*)0x7fff001fedc9 = t682;
    *(uint64_t*)0x7fff001fedc8 = v4442;

    // 0x14202215a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t683;
    *(uint8_t*)0x7fff001fed36 = t684;
    *(uint8_t*)0x7fff001fed35 = t685;
    *(uint8_t*)0x7fff001fed34 = t686;
    *(uint8_t*)0x7fff001fed33 = t687;
    *(uint8_t*)0x7fff001fed32 = t688;
    *(uint8_t*)0x7fff001fed31 = t689;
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
    *(bytes<0>*)<sym> = t690;

    // 0x1420221cc: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t691;
    *(uint8_t*)0x7fff001feda6 = t692;
    *(uint8_t*)0x7fff001feda5 = t693;
    *(uint8_t*)0x7fff001feda4 = t694;
    *(uint8_t*)0x7fff001feda3 = t695;
    *(uint8_t*)0x7fff001feda2 = t696;
    *(uint8_t*)0x7fff001feda1 = t697;
    *(uint64_t*)0x7fff001feda0 = v4863;

    // 0x1420222b1: movzx edi, cl
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x1420222b4: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t700;
    *(uint8_t*)0x7fff001fed06 = t701;
    *(uint8_t*)0x7fff001fed05 = t702;
    *(uint8_t*)0x7fff001fed04 = t703;
    *(uint8_t*)0x7fff001fed03 = t704;
    *(uint8_t*)0x7fff001fed02 = t705;
    *(uint8_t*)0x7fff001fed01 = t706;
    *(uint64_t*)0x7fff001fed00 = v5144;

    // 0x1420222be: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5157;

    // 0x1420222c8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t707;
    *(uint8_t*)0x7fff001fee26 = t708;
    *(uint8_t*)0x7fff001fee25 = t709;
    *(uint8_t*)0x7fff001fee24 = t710;
    *(uint8_t*)0x7fff001fee23 = t711;
    *(uint8_t*)0x7fff001fee22 = t712;
    *(uint8_t*)0x7fff001fee21 = t713;
    *(uint64_t*)0x7fff001fee20 = v5170;

    // 0x1420222d0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t714;
    *(uint8_t*)0x7fff001fedfe = t715;
    *(uint8_t*)0x7fff001fedfd = t716;
    *(uint8_t*)0x7fff001fedfc = t717;
    *(uint8_t*)0x7fff001fedfb = t718;
    *(uint8_t*)0x7fff001fedfa = t719;
    *(uint8_t*)0x7fff001fedf9 = t720;
    *(uint64_t*)0x7fff001fedf8 = v5188;

    // 0x1420222d7: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t721;
    *(uint8_t*)0x7fff001fee06 = t722;
    *(uint8_t*)0x7fff001fee05 = t723;
    *(uint8_t*)0x7fff001fee04 = t724;
    *(uint8_t*)0x7fff001fee03 = t725;
    *(uint8_t*)0x7fff001fee02 = t726;
    *(uint8_t*)0x7fff001fee01 = t727;
    *(uint64_t*)0x7fff001fee00 = v4791;

    // 0x1420222f3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xfb;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xdd;
    *(uint8_t*)0x7fff001fed42 = 0xbf;
    *(uint8_t*)0x7fff001fed41 = 0xf5;
    *(uint64_t*)0x7fff001fed40 = v5230;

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
    *(uint64_t*)0x7fff001fed48 = v5330;

    // 0x14202235e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5354;

    // 0x142022391: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xc9;
    *(uint8_t*)0x7fff001fecfe = 0x88;
    *(uint8_t*)0x7fff001fecfd = 0xb3;
    *(uint8_t*)0x7fff001fecfc = 0xc7;
    *(uint8_t*)0x7fff001fecfb = 0x82;
    *(uint8_t*)0x7fff001fecfa = 0x34;
    *(uint8_t*)0x7fff001fecf9 = 0x79;
    *(uint64_t*)0x7fff001fecf8 = v5425;

    // 0x1420224be: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5781;

    // 0x1420224d1: and ecx, r15d
    *(bytes<0>*)<sym> = t728;

    // 0x1420224d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t729;
    *(uint8_t*)0x7fff001fee1e = t730;
    *(uint8_t*)0x7fff001fee1d = t731;
    *(uint8_t*)0x7fff001fee1c = t732;
    *(uint8_t*)0x7fff001fee1b = t733;
    *(uint8_t*)0x7fff001fee1a = t734;
    *(uint8_t*)0x7fff001fee19 = t735;
    *(uint64_t*)0x7fff001fee18 = v5810;

    // 0x142022507: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t736;
    *(uint8_t*)0x7fff001fed3e = t737;
    *(uint8_t*)0x7fff001fed3d = t738;
    *(uint8_t*)0x7fff001fed3c = t739;
    *(uint8_t*)0x7fff001fed3b = t740;
    *(uint8_t*)0x7fff001fed3a = t741;
    *(uint8_t*)0x7fff001fed39 = t742;
    *(uint64_t*)0x7fff001fed38 = v5879;

    // 0x142022556: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t743;
    *(uint8_t*)0x7fff001fed56 = t744;
    *(uint8_t*)0x7fff001fed55 = t745;
    *(uint8_t*)0x7fff001fed54 = t746;
    *(uint8_t*)0x7fff001fed53 = t747;
    *(uint8_t*)0x7fff001fed52 = t748;
    *(uint8_t*)0x7fff001fed51 = t749;
    *(uint64_t*)0x7fff001fed50 = v6003;

    // 0x1420225a4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t750;
    *(uint8_t*)0x7fff001fed5e = t751;
    *(uint8_t*)0x7fff001fed5d = t752;
    *(uint8_t*)0x7fff001fed5c = t753;
    *(uint8_t*)0x7fff001fed5b = t754;
    *(uint8_t*)0x7fff001fed5a = t755;
    *(uint8_t*)0x7fff001fed59 = t756;
    *(uint64_t*)0x7fff001fed58 = v6071;

    // 0x1420225cc: and edi, 0xb4d2af1
    *(bytes<0>*)<sym> = t757;

    // 0x1420225d2: cmp rcx, rdx
    *(bytes<0>*)<sym> = t758;

    // 0x1420225d5: adc esi, 0
    *(bytes<0>*)<sym> = t759;

    // 0x1420225db: cmp rcx, r15
    *(bytes<0>*)<sym> = t760;

    // 0x1420225de: sbb esi, edi
    *(bytes<0>*)<sym> = t761;

    // 0x1420225e0: add esi, 0x15a69578
    *(bytes<0>*)<sym> = t762;

    // 0x1420225fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t763;
    *(uint8_t*)0x7fff001fedfe = t764;
    *(uint8_t*)0x7fff001fedfd = t765;
    *(uint8_t*)0x7fff001fedfc = t766;
    *(uint8_t*)0x7fff001fedfb = t767;
    *(uint8_t*)0x7fff001fedfa = t768;
    *(uint8_t*)0x7fff001fedf9 = t769;
    *(uint64_t*)0x7fff001fedf8 = v6205;

    // 0x142022611: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t770;
    *(uint8_t*)0x7fff001fee06 = t771;
    *(uint8_t*)0x7fff001fee05 = t772;
    *(uint8_t*)0x7fff001fee04 = t773;
    *(uint8_t*)0x7fff001fee03 = t774;
    *(uint8_t*)0x7fff001fee02 = t775;
    *(uint8_t*)0x7fff001fee01 = t776;
    *(uint64_t*)0x7fff001fee00 = v6229;

    // 0x14202262f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t777;
    *(uint8_t*)0x7fff001fedf6 = t778;
    *(uint8_t*)0x7fff001fedf5 = t779;
    *(uint8_t*)0x7fff001fedf4 = t780;
    *(uint8_t*)0x7fff001fedf3 = t781;
    *(uint8_t*)0x7fff001fedf2 = t782;
    *(uint8_t*)0x7fff001fedf1 = t783;
    *(uint64_t*)0x7fff001fedf0 = v6265;

    // 0x142022638: mov eax, r13d
    *(bytes<0>*)<sym> = t784;

    // 0x14202263b: and eax, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x14202263d: add eax, eax
    *(bytes<0>*)<sym> = t786;

    // 0x14202263f: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t787;

    // 0x142022648: and edx, edi
    *(bytes<0>*)<sym> = t788;

    // 0x14202264a: neg eax
    *(bytes<0>*)<sym> = t789;

    // 0x14202264c: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t790;

    // 0x142022650: add r10d, 0xb164da
    *(bytes<0>*)<sym> = t791;

    // 0x142022657: and r10d, edi
    *(bytes<0>*)<sym> = t792;

    // 0x142022668: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t793;
    *(uint8_t*)0x7fff001fed66 = t794;
    *(uint8_t*)0x7fff001fed65 = t795;
    *(uint8_t*)0x7fff001fed64 = t796;
    *(uint8_t*)0x7fff001fed63 = t797;
    *(uint8_t*)0x7fff001fed62 = t798;
    *(uint8_t*)0x7fff001fed61 = t799;
    *(uint64_t*)0x7fff001fed60 = v6358;

    // 0x14202266f: mov r8d, eax
    *(bytes<0>*)<sym> = t800;

    // 0x142022672: and r8d, 0x4b534a
    *(bytes<0>*)<sym> = t801;

    // 0x14202267b: cmp edx, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x142022683: cmp r10d, edx
    *(bytes<0>*)<sym> = t803;

    // 0x14202268a: add r14d, eax
    *(bytes<0>*)<sym> = t804;

    // 0x142022692: add ecx, r14d
    *(bytes<0>*)<sym> = t805;

    // 0x142022697: and esi, edi
    *(bytes<0>*)<sym> = t806;

    // 0x142022699: sub ecx, r8d
    *(bytes<0>*)<sym> = t807;

    // 0x14202269c: sub ecx, r12d
    *(bytes<0>*)<sym> = t808;

    // 0x14202269f: and edi, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x1420226b6: and edx, 0x167c
    *(bytes<0>*)<sym> = t810;

    // 0x1420226be: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t811;

    // 0x1420226c8: and ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x1420226d2: cmp esi, r14d
    *(bytes<0>*)<sym> = t813;

    // 0x1420226d8: or eax, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x1420226dc: cmp edi, esi
    *(bytes<0>*)<sym> = t815;

    // 0x1420226f3: mov qword ptr [r14 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf6;
    *(uint64_t*)0x7fff001ff008 = v6587;

    // 0x1420226f9: or r8d, r12d
    *(bytes<0>*)<sym> = t816;

    // 0x142022700: and esi, r12d
    *(bytes<0>*)<sym> = t817;

    // 0x142022703: or esi, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x142022705: or esi, edx
    *(bytes<0>*)<sym> = t819;

    // 0x142022707: add eax, r9d
    *(bytes<0>*)<sym> = t820;

    // 0x14202270a: sub eax, esi
    *(bytes<0>*)<sym> = t821;

    // 0x142022719: add eax, 0x2b3e
    *(bytes<0>*)<sym> = t822;

    // 0x142022778: mov edx, r13d
    *(bytes<0>*)<sym> = t784;

    // 0x14202277b: and edx, eax
    *(bytes<0>*)<sym> = t823;

    // 0x14202277d: add edx, edx
    *(bytes<0>*)<sym> = t824;

    // 0x14202277f: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t825;

    // 0x142022788: and esi, edi
    *(bytes<0>*)<sym> = t826;

    // 0x14202278a: neg edx
    *(bytes<0>*)<sym> = t827;

    // 0x14202278c: add edx, r13d
    *(bytes<0>*)<sym> = t828;

    // 0x14202278f: add edx, 0x556af1
    *(bytes<0>*)<sym> = t829;

    // 0x142022795: and edx, edi
    *(bytes<0>*)<sym> = t830;

    // 0x14202279e: and r8d, 0xff8e15f2
    *(bytes<0>*)<sym> = t831;

    // 0x1420227a8: cmp esi, eax
    *(bytes<0>*)<sym> = t832;

    // 0x1420227b0: cmp edx, esi
    *(bytes<0>*)<sym> = t833;

    // 0x1420227bc: lea eax, [r9 + rsi]
    *(bytes<0>*)<sym> = t834;

    // 0x1420227c0: add eax, 0xffc70af9
    *(bytes<0>*)<sym> = t835;

    // 0x1420227c8: and r10d, edi
    *(bytes<0>*)<sym> = t836;

    // 0x1420227cb: sub eax, r8d
    *(bytes<0>*)<sym> = t837;

    // 0x1420227ce: sub eax, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x1420227d0: and edi, eax
    *(bytes<0>*)<sym> = t839;

    // 0x1420227d9: lea r14d, [r9 + rsi]
    *(bytes<0>*)<sym> = t834;

    // 0x1420227eb: and esi, 0x1c721
    *(bytes<0>*)<sym> = t840;

    // 0x1420227f4: cmp r10d, 0xc70af9
    *(bytes<0>*)<sym> = t841;

    // 0x142022801: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t842;

    // 0x14202280b: and eax, r9d
    *(bytes<0>*)<sym> = t843;

    // 0x14202280e: or eax, r12d
    *(bytes<0>*)<sym> = t844;

    // 0x142022811: or r8d, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x142022814: neg r8d
    *(bytes<0>*)<sym> = t846;

    // 0x14202281a: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t847;

    // 0x142022825: and r9d, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x14202282a: cmp edi, r10d
    *(bytes<0>*)<sym> = t849;

    // 0x142022830: or ebx, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x142022833: add ebx, esi
    *(bytes<0>*)<sym> = t851;

    // 0x142022835: add eax, r11d
    *(bytes<0>*)<sym> = t852;

    // 0x142022838: sub eax, ebx
    *(bytes<0>*)<sym> = t853;

    // 0x142022847: add eax, 0x6390
    *(bytes<0>*)<sym> = t854;

    // 0x142022865: mov eax, r8d
    *(bytes<0>*)<sym> = t855;

    // 0x142022889: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t856;
    *(uint8_t*)0x7fff001fee0e = t857;
    *(uint8_t*)0x7fff001fee0d = t858;
    *(uint8_t*)0x7fff001fee0c = t859;
    *(uint8_t*)0x7fff001fee0b = t860;
    *(uint8_t*)0x7fff001fee0a = t861;
    *(uint8_t*)0x7fff001fee09 = t862;
    *(uint64_t*)0x7fff001fee08 = v7233;

    // 0x142022891: movzx eax, bl
    *(bytes<0>*)<sym> = t863;
    *(bytes<0>*)<sym> = t864;

    // 0x1420228a8: mov ebx, r8d
    *(bytes<0>*)<sym> = t855;

    // 0x1420228ad: mov esi, eax
    *(bytes<0>*)<sym> = t865;

    // 0x1420228af: movzx r8d, dil
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1420228b6: and r8d, eax
    *(bytes<0>*)<sym> = t868;

    // 0x1420228e8: and eax, r8d
    *(bytes<0>*)<sym> = t869;

    // 0x1420228f8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t870;
    *(uint8_t*)0x7fff001fedce = t871;
    *(uint8_t*)0x7fff001fedcd = t872;
    *(uint8_t*)0x7fff001fedcc = t873;
    *(uint8_t*)0x7fff001fedcb = t874;
    *(uint8_t*)0x7fff001fedca = t875;
    *(uint8_t*)0x7fff001fedc9 = t876;
    *(uint64_t*)0x7fff001fedc8 = v7398;

    // 0x142022944: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7486;

    // 0x142022953: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t877;
    *(uint8_t*)0x7fff001fedbe = t878;
    *(uint8_t*)0x7fff001fedbd = t879;
    *(uint8_t*)0x7fff001fedbc = t880;
    *(uint8_t*)0x7fff001fedbb = t881;
    *(uint8_t*)0x7fff001fedba = t882;
    *(uint8_t*)0x7fff001fedb9 = t883;
    *(uint64_t*)0x7fff001fedb8 = v7509;

    // 0x142022964: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x7a;
    *(uint8_t*)0x7fff001fedee = 0x20;
    *(uint8_t*)0x7fff001feded = 0xbe;
    *(uint8_t*)0x7fff001fedec = 0x91;
    *(uint8_t*)0x7fff001fedeb = 0x55;
    *(uint8_t*)0x7fff001fedea = 0xeb;
    *(uint8_t*)0x7fff001fede9 = 0xd3;
    *(uint64_t*)0x7fff001fede8 = v7526;

    // 0x142022a90: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t884;
    *(uint8_t*)0x7fff001fee46 = t885;
    *(uint8_t*)0x7fff001fee45 = t886;
    *(uint8_t*)0x7fff001fee44 = t887;
    *(uint8_t*)0x7fff001fee43 = t888;
    *(uint8_t*)0x7fff001fee42 = t889;
    *(uint8_t*)0x7fff001fee41 = t890;
    *(uint64_t*)0x7fff001fee40 = v7864;

    // 0x142022a93: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t891;
    *(uint8_t*)0x7fff001fee4e = t892;
    *(uint8_t*)0x7fff001fee4d = t893;
    *(uint8_t*)0x7fff001fee4c = t894;
    *(uint8_t*)0x7fff001fee4b = t895;
    *(uint8_t*)0x7fff001fee4a = t896;
    *(uint8_t*)0x7fff001fee49 = t897;
    *(uint64_t*)0x7fff001fee48 = v6789;

    // 0x142022a97: mov qword ptr [r11 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t898;
    *(uint8_t*)0x7fff001fee8e = t899;
    *(uint8_t*)0x7fff001fee8d = t900;
    *(uint8_t*)0x7fff001fee8c = t901;
    *(uint8_t*)0x7fff001fee8b = t902;
    *(uint8_t*)0x7fff001fee8a = t903;
    *(uint8_t*)0x7fff001fee89 = t904;
    *(uint64_t*)0x7fff001fee88 = v7343;

    // 0x142022a9f: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t905;
    *(uint8_t*)0x7fff001feece = t906;
    *(uint8_t*)0x7fff001feecd = t907;
    *(uint8_t*)0x7fff001feecc = t908;
    *(uint8_t*)0x7fff001feecb = t909;
    *(uint8_t*)0x7fff001feeca = t910;
    *(uint8_t*)0x7fff001feec9 = t911;
    *(uint64_t*)0x7fff001feec8 = v7899;

    // 0x142022aa6: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t912;
    *(uint8_t*)0x7fff001fef36 = t913;
    *(uint8_t*)0x7fff001fef35 = t914;
    *(uint8_t*)0x7fff001fef34 = t915;
    *(uint8_t*)0x7fff001fef33 = t916;
    *(uint8_t*)0x7fff001fef32 = t917;
    *(uint8_t*)0x7fff001fef31 = t918;
    *(uint64_t*)0x7fff001fef30 = v7478;

    // 0x142022aad: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t919;
    *(uint8_t*)0x7fff001fef66 = t920;
    *(uint8_t*)0x7fff001fef65 = t921;
    *(uint8_t*)0x7fff001fef64 = t922;
    *(uint8_t*)0x7fff001fef63 = t923;
    *(uint8_t*)0x7fff001fef62 = t924;
    *(uint8_t*)0x7fff001fef61 = t925;
    *(uint64_t*)0x7fff001fef60 = v7840;

    // 0x142022b6d: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t926;
    *(uint8_t*)0x7fff001fef9e = t927;
    *(uint8_t*)0x7fff001fef9d = t928;
    *(uint8_t*)0x7fff001fef9c = t929;
    *(uint8_t*)0x7fff001fef9b = t930;
    *(uint8_t*)0x7fff001fef9a = t931;
    *(uint8_t*)0x7fff001fef99 = t932;
    *(uint64_t*)0x7fff001fef98 = v8178;

    // 0x142022bcc: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t933;
    *(uint8_t*)0x7fff001fefb6 = t934;
    *(uint8_t*)0x7fff001fefb5 = t935;
    *(uint8_t*)0x7fff001fefb4 = t936;
    *(uint8_t*)0x7fff001fefb3 = t937;
    *(uint8_t*)0x7fff001fefb2 = t938;
    *(uint8_t*)0x7fff001fefb1 = t939;
    *(uint64_t*)0x7fff001fefb0 = v8299;

    // 0x142022c1d: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t940;
    *(uint8_t*)0x7fff001fefde = t941;
    *(uint8_t*)0x7fff001fefdd = t942;
    *(uint8_t*)0x7fff001fefdc = t943;
    *(uint8_t*)0x7fff001fefdb = t944;
    *(uint8_t*)0x7fff001fefda = t945;
    *(uint8_t*)0x7fff001fefd9 = t946;
    *(uint64_t*)0x7fff001fefd8 = v8376;

    // 0x1403a2daf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2db4;

    // 0x1403a2dbc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2dc0;

    // 0x14000f698: push rsi
    *(uint8_t*)0x7fff001feff7 = t947;
    *(uint8_t*)0x7fff001feff6 = t948;
    *(uint8_t*)0x7fff001feff5 = t949;
    *(uint8_t*)0x7fff001feff4 = t950;
    *(uint8_t*)0x7fff001feff3 = t951;
    *(uint8_t*)0x7fff001feff2 = t952;
    *(uint8_t*)0x7fff001feff1 = t953;
    *(uint64_t*)0x7fff001feff0 = v8648;

    // 0x14000f699: push rbx
    *(uint8_t*)0x7fff001fefef = t954;
    *(uint8_t*)0x7fff001fefee = t955;
    *(uint8_t*)0x7fff001fefed = t956;
    *(uint8_t*)0x7fff001fefec = t957;
    *(uint8_t*)0x7fff001fefeb = t958;
    *(uint8_t*)0x7fff001fefea = t959;
    *(uint8_t*)0x7fff001fefe9 = t960;
    *(uint64_t*)0x7fff001fefe8 = v8678;

    // 0x14000f70f: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xf7;
    *(uint64_t*)0x7fff001fefb8 = 0x14000f711;

    // 0xdd369c572ffb9dbb: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t961;
    *(uint8_t*)0xe528c0cac5c4dd51 = t961;

    // 0xdd369c572ffb9dbd: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t962;
    *(uint8_t*)0xe528c0cac5c4dd51 = t962;

    // 0xdd369c572ffb9dbf: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t963;
    *(uint8_t*)0xe528c0cac5c4dd51 = t963;

    // 0xdd369c572ffb9dc1: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t964;
    *(uint8_t*)0xe528c0cac5c4dd51 = t964;

    // 0xdd369c572ffb9dc3: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t965;
    *(uint8_t*)0xe528c0cac5c4dd51 = t965;

    // 0xdd369c572ffb9dc5: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t966;
    *(uint8_t*)0xe528c0cac5c4dd51 = t966;

    // 0xdd369c572ffb9dc7: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t967;
    *(uint8_t*)0xe528c0cac5c4dd51 = t967;

    // 0xdd369c572ffb9dc9: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t968;
    *(uint8_t*)0xe528c0cac5c4dd51 = t968;

    // 0xdd369c572ffb9dcb: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t969;
    *(uint8_t*)0xe528c0cac5c4dd51 = t969;

    // 0xdd369c572ffb9dcd: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t970;
    *(uint8_t*)0xe528c0cac5c4dd51 = t970;

    // 0xdd369c572ffb9dcf: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t971;
    *(uint8_t*)0xe528c0cac5c4dd51 = t971;

    // 0xdd369c572ffb9dd1: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t972;
    *(uint8_t*)0xe528c0cac5c4dd51 = t972;

    // 0xdd369c572ffb9dd3: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t973;
    *(uint8_t*)0xe528c0cac5c4dd51 = t973;

    // 0xdd369c572ffb9dd5: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t974;
    *(uint8_t*)0xe528c0cac5c4dd51 = t974;

    // 0xdd369c572ffb9dd7: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t975;
    *(uint8_t*)0xe528c0cac5c4dd51 = t975;

    // 0xdd369c572ffb9dd9: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t976;
    *(uint8_t*)0xe528c0cac5c4dd51 = t976;

    // 0xdd369c572ffb9ddb: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t977;
    *(uint8_t*)0xe528c0cac5c4dd51 = t977;

    // 0xdd369c572ffb9ddd: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t978;
    *(uint8_t*)0xe528c0cac5c4dd51 = t978;

    // 0xdd369c572ffb9ddf: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t979;
    *(uint8_t*)0xe528c0cac5c4dd51 = t979;

    // 0xdd369c572ffb9de1: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t980;
    *(uint8_t*)0xe528c0cac5c4dd51 = t980;

    // 0xdd369c572ffb9de3: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t981;
    *(uint8_t*)0xe528c0cac5c4dd51 = t981;

    // 0xdd369c572ffb9de5: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t982;
    *(uint8_t*)0xe528c0cac5c4dd51 = t982;

    // 0xdd369c572ffb9de7: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t983;
    *(uint8_t*)0xe528c0cac5c4dd51 = t983;

    // 0xdd369c572ffb9de9: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t984;
    *(uint8_t*)0xe528c0cac5c4dd51 = t984;

    // 0xdd369c572ffb9deb: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t985;
    *(uint8_t*)0xe528c0cac5c4dd51 = t985;

    // 0xdd369c572ffb9ded: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t986;
    *(uint8_t*)0xe528c0cac5c4dd51 = t986;

    // 0xdd369c572ffb9def: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t987;
    *(uint8_t*)0xe528c0cac5c4dd51 = t987;

    // 0xdd369c572ffb9df1: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t988;
    *(uint8_t*)0xe528c0cac5c4dd51 = t988;

    // 0xdd369c572ffb9df3: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t989;
    *(uint8_t*)0xe528c0cac5c4dd51 = t989;

    // 0xdd369c572ffb9df5: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t990;
    *(uint8_t*)0xe528c0cac5c4dd51 = t990;

    // 0xdd369c572ffb9df7: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t991;
    *(uint8_t*)0xe528c0cac5c4dd51 = t991;

    // 0xdd369c572ffb9df9: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t992;
    *(uint8_t*)0xe528c0cac5c4dd51 = t992;

    // 0xdd369c572ffb9dfb: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t993;
    *(uint8_t*)0xe528c0cac5c4dd51 = t993;

    // 0xdd369c572ffb9dfd: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t994;
    *(uint8_t*)0xe528c0cac5c4dd51 = t994;

    // 0xdd369c572ffb9dff: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t995;
    *(uint8_t*)0xe528c0cac5c4dd51 = t995;

    // 0xdd369c572ffb9e01: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t996;
    *(uint8_t*)0xe528c0cac5c4dd51 = t996;

    // 0xdd369c572ffb9e03: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t997;
    *(uint8_t*)0xe528c0cac5c4dd51 = t997;

    // 0xdd369c572ffb9e05: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t998;
    *(uint8_t*)0xe528c0cac5c4dd51 = t998;

    // 0xdd369c572ffb9e07: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t999;
    *(uint8_t*)0xe528c0cac5c4dd51 = t999;

    // 0xdd369c572ffb9e09: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t1000;
    *(uint8_t*)0xe528c0cac5c4dd51 = t1000;

    // 0xdd369c572ffb9e0b: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t1001;
    *(uint8_t*)0xe528c0cac5c4dd51 = t1001;

    // 0xdd369c572ffb9e0d: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t1002;
    *(uint8_t*)0xe528c0cac5c4dd51 = t1002;

    // 0xdd369c572ffb9e0f: add byte ptr [rax], al
    *(uint8_t*)0xe528c0cac5c4dd51 = t1003;
    *(uint8_t*)0xe528c0cac5c4dd51 = t1003;
```
