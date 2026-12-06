# Devirtualized pseudocode — chain driver_140473553

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140473553` |
| seed | `0x82f4b02d53175553` |
| insns_emulated | `4000` |
| expected_insns | `1757` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1665 |
| raw mem_writes | 5956 |
| stmts after lifting | 3413 |
| constant-only writes before fold | 1681 |
| constant-only writes after fold  | 1681 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 1130 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256d4
```

## CSE common sub-expressions

```
    t1 = (v3158 ^ v3156)
    t2 = (v3160 * v3156)
    t3 = (v3171 >> 0x3c)
    t4 = (v3180 >> 0x20)
    t5 = (v3182 >> (zext<64>(extract<7:0>(v3173)) & 0x3f))
    t6 = (v3189 ^ v3167)
    t7 = (v3216 * v3156)
    t8 = (v3229 ^ v3227)
    t9 = (v3231 * v3227)
   t10 = (v3242 >> 0x3c)
   t11 = (v3251 >> 0x20)
   t12 = (v3253 >> (zext<64>(extract<7:0>(v3244)) & 0x3f))
   t13 = (v3260 ^ v3238)
   t14 = (v3267 * v3227)
   t15 = (v3223 ^ v3274)
   t16 = (v3285 + v3278)
   t17 = (v3297 ^ v3295)
   t18 = (v3299 * v3295)
   t19 = (v3310 >> 0x3c)
   t20 = (v3319 >> 0x20)
   t21 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t22 = (v3328 ^ v3306)
   t23 = (v3335 * v3295)
   t24 = (v3342 ^ v3274)
   t25 = (v3355 ^ v3353)
   t26 = (v3357 * v3353)
   t27 = (v3368 >> 0x3c)
   t28 = (v3377 >> 0x20)
   t29 = (v3379 >> (zext<64>(extract<7:0>(v3370)) & 0x3f))
   t30 = (v3393 ^ v3346)
   t31 = (v3386 ^ v3364)
   t32 = (v3402 * v3353)
   t33 = (v3409 ^ v3274)
   t34 = (v3420 ^ v3413)
   t35 = (v3422 | v3395)
   t36 = concat(0x0, ((v3441 == 1) ? 0x1 : 0x0))
   t37 = (v3131 ^ v3445)
   t38 = (v3447 * v3445)
   t39 = (v3458 >> 0x3c)
   t40 = (v3467 >> 0x20)
   t41 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t42 = (v3476 ^ v3454)
   t43 = (v3483 * v3445)
   t44 = (v3490 ^ v3274)
   t45 = concat(0x0, ((v3516 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3522)
   t47 = (v3523 * v3287)
   t48 = (v3555 ^ v3553)
   t49 = (v3557 * v3553)
   t50 = (v3568 >> 0x3c)
   t51 = (v3577 >> 0x20)
   t52 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t53 = (v3586 ^ v3564)
   t54 = (v3593 * v3553)
   t55 = (v3606 ^ v3604)
   t56 = (v3610 * v3604)
   t57 = (v3621 >> 0x3c)
   t58 = (v3630 >> 0x20)
   t59 = (v3632 >> (zext<64>(extract<7:0>(v3623)) & 0x3f))
   t60 = (v3639 ^ v3617)
   t61 = (v3646 * v3604)
   t62 = (v3653 ^ v3600)
   t63 = (v3664 ^ v3657)
   t64 = (v3675 ^ v3673)
   t65 = (v3677 * v3673)
   t66 = (v3688 >> 0x3c)
   t67 = (v3697 >> 0x20)
   t68 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t69 = (v3706 ^ v3684)
   t70 = (v3713 * v3673)
   t71 = (v3720 ^ v3600)
   t72 = (v3733 ^ v3731)
   t73 = (v3746 * v3731)
   t74 = (v3757 >> 0x3c)
   t75 = (v3766 >> 0x20)
   t76 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t77 = (v3782 ^ v3724)
   t78 = (v3784 | v3666)
   t79 = (v3775 ^ v3753)
   t80 = (v3798 * v3731)
   t81 = (v3805 ^ v3600)
   t82 = (v3816 ^ v3809)
   t83 = (v3858 - v3530)
   t84 = (v3818 | v3791)
   t85 = concat(0x0, ((v3884 == 1) ? 0x1 : 0x0))
   t86 = (v3608 ^ v3890)
   t87 = (v3892 * v3890)
   t88 = (v3903 >> 0x3c)
   t89 = (v3912 >> 0x20)
   t90 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t91 = zext<?>(v3928)
   t92 = (v3921 ^ v3899)
   t93 = (v3947 * v3890)
   t94 = (v3954 ^ v3600)
   t95 = (v3868 + v3530)
   t96 = (v3984 - v3976)
   t97 = (v3994 + v3986)
   t98 = (v3996 * v3929)
   t99 = (v4004 + v3976)
  t100 = (v4242 - v4027)
  t101 = (v4558 - v4027)
  t102 = (v4560 - v4256)
  t103 = (v4587 + v4568)
  t104 = (v4599 ^ v4597)
  t105 = (v4601 * v4597)
  t106 = (v4612 >> 0x3c)
  t107 = (v4621 >> 0x20)
  t108 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
  t109 = (v4630 ^ v4608)
  t110 = (v4646 ^ v4644)
  t111 = (v4648 * v4644)
  t112 = (v4659 >> 0x3c)
  t113 = (v4668 >> 0x20)
  t114 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
  t115 = (v4637 * v4597)
  t116 = (v4677 ^ v4655)
  t117 = (v4688 * v4644)
  t118 = (v4695 ^ v4684)
  t119 = (v4708 ^ v4706)
  t120 = (v4710 * v4706)
  t121 = (v4721 >> 0x3c)
  t122 = (v4730 >> 0x20)
  t123 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
  t124 = (v4746 ^ v4699)
  t125 = (v4739 ^ v4717)
  t126 = (v4755 * v4706)
  t127 = (v4762 ^ v4684)
  t128 = (v4773 ^ v4766)
  t129 = (v4775 | v4748)
  t130 = (v4791 ^ v4789)
  t131 = (v4793 * v4789)
  t132 = (v4804 >> 0x3c)
  t133 = (v4813 >> 0x20)
  t134 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
  t135 = (v4822 ^ v4800)
  t136 = (v4829 * v4789)
  t137 = (v4836 ^ v4684)
  t138 = (v4847 ^ v4840)
  t139 = (v4871 + v4027)
  t140 = (v4887 - v4879)
  t141 = (v4849 | v4782)
  t142 = concat(0x0, ((v4926 == 1) ? 0x1 : 0x0))
  t143 = (v4359 ^ v4932)
  t144 = (v4934 * v4932)
  t145 = (v4945 >> 0x3c)
  t146 = (v4954 >> 0x20)
  t147 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
  t148 = (v4963 ^ v4941)
  t149 = (v4979 * v4932)
  t150 = (v4986 ^ v4684)
  t151 = (v5047 + v4990)
  t152 = (v4990 - v4027)
  t153 = (v5084 - v4256)
  t154 = (v5116 + v5108)
  t155 = (v4879 + v5019)
  t156 = (v5142 + v5134)
  t157 = (v5232 - v5234)
  t158 = (v5260 + v5234)
  t159 = (v5296 - v5194)
  t160 = (v5306 + v5298)
  t161 = (v5318 + v5326)
  t162 = (v5384 | v3929)
  t163 = (v5395 * v5386)
  t164 = (v5407 + v5403)
  t165 = (v5403 - v5419)
  t166 = (v5423 + v5431)
  t167 = (v5449 + v5441)
  t168 = (v5472 - v5474)
  t169 = (v5486 | v5386)
  t170 = (v5500 * v5476)
  t171 = (v5507 + v5474)
  t172 = (v5530 - v5532)
  t173 = (v5542 + v5534)
  t174 = (v5558 + v5552)
  t175 = (v5609 + v5599)
  t176 = (v5668 + v3958)
  t177 = (v5670 * v3929)
  t178 = (v5696 + v5678)
  t179 = (v5723 * v5386)
  t180 = (v5729 + v5737)
  t181 = (v5725 + v5682)
  t182 = (v5751 + v5419)
  t183 = (v5791 + v5783)
  t184 = (v5793 + v5169)
  t185 = (v5870 - v5857)
  t186 = (v5872 + v5891)
  t187 = (v5893 - v5863)
  t188 = (v5872 + v6394)
  t189 = (v6396 - v5863)
  t190 = (v6404 - v6291)
  t191 = (v6291 + v5857)
  t192 = (v6424 + v5863)
  t193 = (v6432 + v6420)
  t194 = (v8089 ^ v8085)
  t195 = (v8091 * v8085)
  t196 = (v8102 >> 0x3c)
  t197 = (v8111 >> 0x20)
  t198 = (v8113 >> (zext<64>(extract<7:0>(v8104)) & 0x3f))
  t199 = (v8120 ^ v8098)
  t200 = (v8135 * v8085)
  t201 = (v8148 ^ v8146)
  t202 = (v8152 * v8146)
  t203 = (v8163 >> 0x3c)
  t204 = (v8172 >> 0x20)
  t205 = (v8174 >> (zext<64>(extract<7:0>(v8165)) & 0x3f))
  t206 = (v8181 ^ v8159)
  t207 = (v8087 ^ v8197)
  t208 = (v8199 * v8197)
  t209 = (v8210 >> 0x3c)
  t210 = (v8219 >> 0x20)
  t211 = (v8221 >> (zext<64>(extract<7:0>(v8212)) & 0x3f))
  t212 = (v8195 * v8146)
  t213 = (v8228 ^ v8206)
  t214 = (v8239 * v8197)
  t215 = (v8246 ^ v8142)
  t216 = (v8259 ^ v8257)
  t217 = (v8261 * v8257)
  t218 = (v8272 >> 0x3c)
  t219 = (v8281 >> 0x20)
  t220 = (v8283 >> (zext<64>(extract<7:0>(v8274)) & 0x3f))
  t221 = (v8297 ^ v8250)
  t222 = (v8290 ^ v8268)
  t223 = (v8306 * v8257)
  t224 = (v8313 ^ v8142)
  t225 = (v8324 ^ v8317)
  t226 = (v8235 ^ v8142)
  t227 = (v8351 + v8333)
  t228 = (v8326 | v8299)
  t229 = concat(0x0, ((v8373 == 1) ? 0x1 : 0x0))
  t230 = (v8413 ^ v8411)
  t231 = (v8415 * v8411)
  t232 = (v8426 >> 0x3c)
  t233 = (v8435 >> 0x20)
  t234 = (v8437 >> (zext<64>(extract<7:0>(v8428)) & 0x3f))
  t235 = (v8444 ^ v8422)
  t236 = (v8466 * v8411)
  t237 = (v8473 ^ v8142)
  t238 = concat(0x0, ((v8499 == 1) ? 0x1 : 0x0))
  t239 = (v8507 ^ v8505)
  t240 = (v8509 * v8505)
  t241 = (v8520 >> 0x3c)
  t242 = (v8529 >> 0x20)
  t243 = (v8531 >> (zext<64>(extract<7:0>(v8522)) & 0x3f))
  t244 = zext<?>(v8545)
  t245 = (v8538 ^ v8516)
  t246 = (v8566 * v8505)
  t247 = (v8579 ^ v8577)
  t248 = (v8581 * v8577)
  t249 = (v8592 >> 0x3c)
  t250 = (v8601 >> 0x20)
  t251 = (v8603 >> (zext<64>(extract<7:0>(v8594)) & 0x3f))
  t252 = (v8610 ^ v8588)
  t253 = (v8617 * v8577)
  t254 = (v8624 ^ v8573)
  t255 = (v8635 ^ v8628)
  t256 = (v8646 ^ v8644)
  t257 = (v8648 * v8644)
  t258 = (v8659 >> 0x3c)
  t259 = (v8668 >> 0x20)
  t260 = (v8670 >> (zext<64>(extract<7:0>(v8661)) & 0x3f))
  t261 = (v8677 ^ v8655)
  t262 = (v8684 * v8644)
  t263 = (v8353 * v8553)
  t264 = (v8736 - v8695)
  t265 = (v8691 ^ v8573)
  t266 = (v8757 ^ v8750)
  t267 = concat(0x0, ((v8771 == 1) ? 0x1 : 0x0))
  t268 = (v8784 ^ v8782)
  t269 = (v8786 * v8782)
  t270 = (v8797 >> 0x3c)
  t271 = (v8806 >> 0x20)
  t272 = (v8808 >> (zext<64>(extract<7:0>(v8799)) & 0x3f))
  t273 = (v8815 ^ v8793)
  t274 = (v8822 * v8782)
  t275 = (v8829 ^ v8573)
  t276 = (v8840 ^ v8833)
  t277 = (v8842 | v8637)
  t278 = (v8766 | v8849)
  t279 = concat(0x0, ((v8879 == 0) ? 0x1 : 0x0))
  t280 = zext<?>(v8883)
  t281 = zext<?>(v8940)
  t282 = (v8746 + v8695)
  t283 = (v8970 - v8977)
  t284 = (v8993 + v8985)
  t285 = (v8995 * v8941)
  t286 = (v9003 + v8977)
  t287 = (v9019 ^ v9015)
  t288 = (v9021 * v9015)
  t289 = (v9032 >> 0x3c)
  t290 = (v9041 >> 0x20)
  t291 = (v9043 >> (zext<64>(extract<7:0>(v9034)) & 0x3f))
  t292 = (v9050 ^ v9028)
  t293 = (v9066 ^ v9064)
  t294 = (v9068 * v9064)
  t295 = (v9079 >> 0x3c)
  t296 = (v9088 >> 0x20)
  t297 = (v9090 >> (zext<64>(extract<7:0>(v9081)) & 0x3f))
  t298 = (v9057 * v9015)
  t299 = (v9097 ^ v9075)
  t300 = (v9108 * v9064)
  t301 = (v9115 ^ v9104)
  t302 = (v9128 ^ v9126)
  t303 = (v9130 * v9126)
  t304 = (v9141 >> 0x3c)
  t305 = (v9150 >> 0x20)
  t306 = (v9152 >> (zext<64>(extract<7:0>(v9143)) & 0x3f))
  t307 = (v9166 ^ v9119)
  t308 = (v9159 ^ v9137)
  t309 = (v9175 * v9126)
  t310 = (v9182 ^ v9104)
  t311 = (v9193 ^ v9186)
  t312 = (v9213 - v9007)
  t313 = (v9195 | v9168)
  t314 = concat(0x0, ((v9245 == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (((v9245 == 1) ? 0x1 : 0x0) & 0x1))
  t316 = (v9258 ^ v9256)
  t317 = (v9262 * v9256)
  t318 = (v9273 >> 0x3c)
  t319 = (v9282 >> 0x20)
  t320 = (v9284 >> (zext<64>(extract<7:0>(v9275)) & 0x3f))
  t321 = (v9291 ^ v9269)
  t322 = (v9298 * v9256)
  t323 = (v9305 ^ v9104)
  t324 = (v9316 ^ v9309)
  t325 = concat(0x0, ((v9330 == 1) ? 0x1 : 0x0))
  t326 = (v9349 ^ v9347)
  t327 = (v9351 * v9347)
  t328 = (v9362 >> 0x3c)
  t329 = (v9371 >> 0x20)
  t330 = (v9373 >> (zext<64>(extract<7:0>(v9364)) & 0x3f))
  t331 = zext<?>(v9388)
  t332 = zext<?>(v9391)
  t333 = (v9380 ^ v9358)
  t334 = (v9412 * v9347)
  t335 = (v9419 ^ v9104)
  t336 = (v9423 - v9007)
  t337 = (v9430 - v9236)
  t338 = (v9446 + v9438)
  t339 = (v9448 * v9399)
  t340 = (v9236 + v9643)
  t341 = (v9658 + v9007)
  t342 = (v9668 - v9660)
  t343 = (v9868 - v9007)
  t344 = (v9870 - v9236)
  t345 = (v9878 - v9643)
  t346 = (v9902 + v9894)
  t347 = (v9660 + v7482)
  t348 = (v9928 + v9920)
  t349 = (v10001 * v8546)
  t350 = (v10041 - v10037)
  t351 = (v10059 - v10051)
  t352 = (v10061 + v10043)
  t353 = (v10077 - v10051)
  t354 = (v10108 - v10037)
  t355 = (v10116 - v10095)
  t356 = (v10132 + v10124)
  t357 = (v10051 + v10037)
  t358 = (v10168 - v10095)
  t359 = (v10069 - v10095)
  t360 = (v10176 + v10095)
  t361 = (v10134 * v10208)
  t362 = (v10184 - v10210)
  t363 = (v10192 - v10210)
  t364 = (v10200 + v10210)
  t365 = (v10238 | v9223)
  t366 = (v10214 * v10240)
  t367 = (v10222 - v10258)
  t368 = (v10230 + v10258)
  t369 = (v10278 + v10270)
  t370 = (v10322 - v10324)
  t371 = concat(extract<63:8>(v10037), 0x0)
  t372 = concat(extract<63:8>(v10303), ((v10368 == 0) ? 0x1 : 0x0))
  t373 = concat(extract<63:8>(v10303), (((v10368 == 0) ? 0x1 : 0x0) & 0x12))
  t374 = zext<?>(v10414)
  t375 = zext<?>(v10428)
  t376 = (v10447 * v10326)
  t377 = (v10454 + v10324)
  t378 = (v10466 * v10468)
  t379 = zext<?>(v10534)
  t380 = zext<?>(v10542)
  t381 = zext<?>(v10557)
  t382 = zext<?>(v10560)
  t383 = zext<?>(v10584)
  t384 = (v10601 >> 0x1f)
  t385 = zext<?>(v10610)
  t386 = zext<?>(v10613)
  t387 = zext<?>(v10657)
  t388 = zext<?>(v10665)
  t389 = concat(0x0, (((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0))
  t390 = (v10728 >> 0x3e)
  t391 = zext<?>(v10737)
  t392 = concat(0x0, extract<7:0>(v10730))
  t393 = concat(extract<63:8>(v10738), 0x0)
  t394 = zext<?>(v10755)
  t395 = zext<?>(v10770)
  t396 = (v10764 << 0x1f)
  t397 = zext<?>(v10794)
  t398 = concat(extract<63:8>(v10795), (((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v10861)
  t400 = zext<?>(v10870)
  t401 = concat(extract<63:8>(v10771), ((v10884 == 1) ? 0x1 : 0x0))
  t402 = concat(0x0, ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0)))
  t403 = concat(extract<63:8>(v10795), ((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0))))
  t404 = concat(0x0, -(((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0)))))
  t405 = zext<?>(v10911)
  t406 = (v10912 << 0x3e)
  t407 = (v10785 & v10921)
  t408 = (v10923 | v10914)
  t409 = (v10937 - v10930)
  t410 = (v10947 * v10939)
  t411 = concat(0x0, (((~(v10975) & ~(v10979)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v10983)
  t413 = (v10984 << 0x1f)
  t414 = zext<?>(v11010)
  t415 = zext<?>(v11018)
  t416 = zext<?>(v11027)
  t417 = concat(0x7fffff, (((~(v11037) & ~(v11041)) == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v11045)
  t419 = concat(extract<63:8>(v11046), ((v11059 == 1) ? 0x1 : 0x0))
  t420 = concat(0x0, ((((~(v10975) & ~(v10979)) == 1) ? 0x1 : 0x0) & ((v11059 == 1) ? 0x1 : 0x0)))
  t421 = concat(0x0, (((((~(v10975) & ~(v10979)) == 1) ? 0x1 : 0x0) & ((v11059 == 1) ? 0x1 : 0x0)) | (((~(v11037) & ~(v11041)) == 1) ? 0x1 : 0x0)))
  t422 = concat(0x7fff001ff0, (((~(v11087) & ~(v11091)) == 1) ? 0x1 : 0x0))
  t423 = concat(0x7fff001ff0, ((((~(v11087) & ~(v11091)) == 1) ? 0x1 : 0x0) | ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0))))
  t424 = (v11001 & v10921)
  t425 = concat(0x0, ((((((~(v10975) & ~(v10979)) == 1) ? 0x1 : 0x0) & ((v11059 == 1) ? 0x1 : 0x0)) | (((~(v11037) & ~(v11041)) == 1) ? 0x1 : 0x0)) - ((((~(v11087) & ~(v11091)) == 1) ? 0x1 : 0x0) | ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0)))))
  t426 = zext<?>(v11183)
  t427 = (v11184 << 0x3e)
  t428 = (v11167 | v11186)
  t429 = (v11211 - v11193)
  t430 = (v11213 * v11204)
  t431 = (v11221 + v11193)
  t432 = (v11193 - v10930)
  t433 = (v11243 + v10930)
  t434 = (v11235 - v11243)
  t435 = (v11255 - v11243)
  t436 = (v11247 * v11265)
  t437 = (v11245 + v11267)
  t438 = (v11257 - v11267)
  t439 = (v11330 | v11332)
  t440 = (v11334 | v11323)
  t441 = (v11352 * v11354)
  t442 = (v11360 * v11356)
  t443 = (v11362 + v11350)
  t444 = (v11384 * v11356)
  t445 = (v11386 + v11376)
  t446 = (v11390 * v11348)
  t447 = (v11398 + v11366)
  t448 = -(v11432)
  t449 = concat(0x0, ((v11457 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v11461)
  t451 = zext<?>(v11464)
  t452 = zext<?>(v11506)
  t453 = (v11507 | v11265)
  t454 = (v11514 * v11436)
  t455 = (v11527 - v11525)
  t456 = (v11525 + v11521)
  t457 = (v11529 - v11521)
  t458 = (v11576 - v11578)
  t459 = (v11592 - v11578)
  t460 = (v11612 + v11610)
  t461 = (v11578 + v7482)
  t462 = (v11642 + v11634)
  t463 = (v11671 * v11354)
  t464 = (v11677 * v11354)
  t465 = (v11683 + v11679)
  t466 = (v11679 - v11693)
  t467 = (v11705 + v11697)
  t468 = (v11707 * v11332)
  t469 = (v11697 - v11715)
  t470 = (v11727 + v11719)
  t471 = (v11729 * v11265)
  t472 = (v11719 - v11737)
  t473 = (v11749 + v11741)
  t474 = (v11673 + v6468)
  t475 = (v11763 + v11693)
  t476 = (v11771 + v11715)
  t477 = (v11779 + v11737)
  t478 = (v11803 + v11795)
  t479 = (v11805 + v11095)
  t480 = (v11987 * v11985)
  t481 = (v11993 >> 0x20)
  t482 = (v12002 >> 0x3c)
  t483 = (v11995 >> (zext<64>(extract<7:0>(v12004)) & 0x3f))
  t484 = (v12011 ^ v11989)
  t485 = (v12020 * v11985)
  t486 = (v12027 ^ v11981)
  t487 = (v11983 << 0x30)
  t488 = (v12038 | v11877)
  t489 = (v12052 * v12031)
  t490 = -(v12054)
  t491 = (v12070 * v12031)
  t492 = (v12076 ^ v11981)
  t493 = (v12078 ^ v12072)
  t494 = (v12092 * v12031)
  t495 = (v12098 - v12094)
  t496 = extract<63:56>(v2048)
  t497 = extract<55:48>(v2048)
  t498 = extract<47:40>(v2048)
  t499 = extract<39:32>(v2048)
  t500 = extract<31:24>(v2048)
  t501 = extract<23:16>(v2048)
  t502 = extract<15:8>(v2048)
  t503 = extract<63:56>(v2050)
  t504 = extract<55:48>(v2050)
  t505 = extract<47:40>(v2050)
  t506 = extract<39:32>(v2050)
  t507 = extract<31:24>(v2050)
  t508 = extract<23:16>(v2050)
  t509 = extract<15:8>(v2050)
  t510 = extract<63:56>(v2054)
  t511 = extract<55:48>(v2054)
  t512 = extract<47:40>(v2054)
  t513 = extract<39:32>(v2054)
  t514 = extract<31:24>(v2054)
  t515 = extract<23:16>(v2054)
  t516 = extract<15:8>(v2054)
  t517 = extract<63:56>(v2058)
  t518 = extract<55:48>(v2058)
  t519 = extract<47:40>(v2058)
  t520 = extract<39:32>(v2058)
  t521 = extract<31:24>(v2058)
  t522 = extract<23:16>(v2058)
  t523 = extract<15:8>(v2058)
  t524 = extract<63:56>(v2056)
  t525 = extract<55:48>(v2056)
  t526 = extract<47:40>(v2056)
  t527 = extract<39:32>(v2056)
  t528 = extract<31:24>(v2056)
  t529 = extract<23:16>(v2056)
  t530 = extract<15:8>(v2056)
  t531 = extract<63:56>(v2051)
  t532 = extract<55:48>(v2051)
  t533 = extract<47:40>(v2051)
  t534 = extract<39:32>(v2051)
  t535 = extract<31:24>(v2051)
  t536 = extract<23:16>(v2051)
  t537 = extract<15:8>(v2051)
  t538 = extract<63:56>(v2053)
  t539 = extract<55:48>(v2053)
  t540 = extract<47:40>(v2053)
  t541 = extract<39:32>(v2053)
  t542 = extract<31:24>(v2053)
  t543 = extract<23:16>(v2053)
  t544 = extract<15:8>(v2053)
  t545 = extract<63:56>(v2055)
  t546 = extract<55:48>(v2055)
  t547 = extract<47:40>(v2055)
  t548 = extract<39:32>(v2055)
  t549 = extract<31:24>(v2055)
  t550 = extract<23:16>(v2055)
  t551 = extract<15:8>(v2055)
  t552 = extract<63:56>(v2057)
  t553 = extract<55:48>(v2057)
  t554 = extract<47:40>(v2057)
  t555 = extract<39:32>(v2057)
  t556 = extract<31:24>(v2057)
  t557 = extract<23:16>(v2057)
  t558 = extract<15:8>(v2057)
  t559 = extract<63:56>(v2403)
  t560 = extract<55:48>(v2403)
  t561 = extract<47:40>(v2403)
  t562 = extract<39:32>(v2403)
  t563 = extract<31:24>(v2403)
  t564 = extract<23:16>(v2403)
  t565 = extract<15:8>(v2403)
  t566 = extract<63:56>(v2059)
  t567 = extract<55:48>(v2059)
  t568 = extract<47:40>(v2059)
  t569 = extract<39:32>(v2059)
  t570 = extract<31:24>(v2059)
  t571 = extract<23:16>(v2059)
  t572 = extract<15:8>(v2059)
  t573 = extract<63:56>(v2049)
  t574 = extract<55:48>(v2049)
  t575 = extract<47:40>(v2049)
  t576 = extract<39:32>(v2049)
  t577 = extract<31:24>(v2049)
  t578 = extract<23:16>(v2049)
  t579 = extract<15:8>(v2049)
  t580 = (v3494 - v3501)
  t581 = (extract<31:0>(v3520) & extract<31:0>(v3443))
  t582 = extract<63:56>(v3608)
  t583 = extract<55:48>(v3608)
  t584 = extract<47:40>(v3608)
  t585 = extract<39:32>(v3608)
  t586 = extract<31:24>(v3608)
  t587 = extract<23:16>(v3608)
  t588 = extract<15:8>(v3608)
  t589 = (extract<31:0>(v3888) & 0x1)
  t590 = extract<63:56>(v3929)
  t591 = extract<55:48>(v3929)
  t592 = extract<47:40>(v3929)
  t593 = extract<39:32>(v3929)
  t594 = extract<31:24>(v3928)
  t595 = extract<23:16>(v3928)
  t596 = extract<15:8>(v3928)
  t597 = extract<63:56>(v3958)
  t598 = extract<55:48>(v3958)
  t599 = extract<47:40>(v3958)
  t600 = extract<39:32>(v3958)
  t601 = extract<31:24>(v3958)
  t602 = extract<23:16>(v3958)
  t603 = extract<15:8>(v3958)
  t604 = extract<63:56>(v4333)
  t605 = extract<55:48>(v4333)
  t606 = extract<47:40>(v4333)
  t607 = extract<39:32>(v4333)
  t608 = extract<31:24>(v4333)
  t609 = extract<23:16>(v4333)
  t610 = extract<15:8>(v4333)
  t611 = extract<63:56>(v4374)
  t612 = extract<55:48>(v4374)
  t613 = extract<47:40>(v4374)
  t614 = extract<39:32>(v4374)
  t615 = extract<31:24>(v4374)
  t616 = extract<23:16>(v4374)
  t617 = extract<15:8>(v4374)
  t618 = extract<63:56>(v4387)
  t619 = extract<55:48>(v4387)
  t620 = extract<47:40>(v4387)
  t621 = extract<39:32>(v4387)
  t622 = extract<31:24>(v4387)
  t623 = extract<23:16>(v4387)
  t624 = extract<15:8>(v4387)
  t625 = extract<63:56>(v4256)
  t626 = extract<55:48>(v4256)
  t627 = extract<47:40>(v4256)
  t628 = extract<39:32>(v4256)
  t629 = extract<31:24>(v4256)
  t630 = extract<23:16>(v4256)
  t631 = extract<15:8>(v4256)
  t632 = extract<63:56>(v5169)
  t633 = extract<55:48>(v5169)
  t634 = extract<47:40>(v5169)
  t635 = extract<39:32>(v5169)
  t636 = extract<31:24>(v5169)
  t637 = extract<23:16>(v5169)
  t638 = extract<15:8>(v5169)
  t639 = extract<63:56>(v5177)
  t640 = extract<55:48>(v5177)
  t641 = extract<47:40>(v5177)
  t642 = extract<39:32>(v5177)
  t643 = extract<31:24>(v5177)
  t644 = extract<23:16>(v5177)
  t645 = extract<15:8>(v5177)
  t646 = extract<63:56>(v5264)
  t647 = extract<55:48>(v5264)
  t648 = extract<47:40>(v5264)
  t649 = extract<39:32>(v5264)
  t650 = extract<31:24>(v5264)
  t651 = extract<23:16>(v5264)
  t652 = extract<15:8>(v5264)
  t653 = extract<63:56>(v5330)
  t654 = extract<55:48>(v5330)
  t655 = extract<47:40>(v5330)
  t656 = extract<39:32>(v5330)
  t657 = extract<31:24>(v5330)
  t658 = extract<23:16>(v5330)
  t659 = extract<15:8>(v5330)
  t660 = extract<63:56>(v5511)
  t661 = extract<55:48>(v5511)
  t662 = extract<47:40>(v5511)
  t663 = extract<39:32>(v5511)
  t664 = extract<31:24>(v5511)
  t665 = extract<23:16>(v5511)
  t666 = extract<15:8>(v5511)
  t667 = extract<63:56>(v5566)
  t668 = extract<55:48>(v5566)
  t669 = extract<47:40>(v5566)
  t670 = extract<39:32>(v5566)
  t671 = extract<31:24>(v5566)
  t672 = extract<23:16>(v5566)
  t673 = extract<15:8>(v5566)
  t674 = extract<63:56>(v5704)
  t675 = extract<55:48>(v5704)
  t676 = extract<47:40>(v5704)
  t677 = extract<39:32>(v5704)
  t678 = extract<31:24>(v5704)
  t679 = extract<23:16>(v5704)
  t680 = extract<15:8>(v5704)
  t681 = extract<63:56>(v5817)
  t682 = extract<55:48>(v5817)
  t683 = extract<47:40>(v5817)
  t684 = extract<39:32>(v5817)
  t685 = extract<31:24>(v5817)
  t686 = extract<23:16>(v5817)
  t687 = extract<15:8>(v5817)
  t688 = extract<63:56>(v5857)
  t689 = extract<55:48>(v5857)
  t690 = extract<47:40>(v5857)
  t691 = extract<39:32>(v5857)
  t692 = extract<31:24>(v5857)
  t693 = extract<23:16>(v5857)
  t694 = extract<15:8>(v5857)
  t695 = extract<63:56>(v6440)
  t696 = extract<55:48>(v6440)
  t697 = extract<47:40>(v6440)
  t698 = extract<39:32>(v6440)
  t699 = extract<31:24>(v6440)
  t700 = extract<23:16>(v6440)
  t701 = extract<15:8>(v6440)
  t702 = extract<63:56>(v7482)
  t703 = extract<55:48>(v7482)
  t704 = extract<47:40>(v7482)
  t705 = extract<39:32>(v7482)
  t706 = extract<31:24>(v7482)
  t707 = extract<23:16>(v7482)
  t708 = extract<15:8>(v7482)
  t709 = extract<63:56>(v7495)
  t710 = extract<55:48>(v7495)
  t711 = extract<47:40>(v7495)
  t712 = extract<39:32>(v7495)
  t713 = extract<31:24>(v7495)
  t714 = extract<23:16>(v7495)
  t715 = extract<15:8>(v7495)
  t716 = extract<63:56>(v7508)
  t717 = extract<55:48>(v7508)
  t718 = extract<47:40>(v7508)
  t719 = extract<39:32>(v7508)
  t720 = extract<31:24>(v7508)
  t721 = extract<23:16>(v7508)
  t722 = extract<15:8>(v7508)
  t723 = extract<63:56>(v7521)
  t724 = extract<55:48>(v7521)
  t725 = extract<47:40>(v7521)
  t726 = extract<39:32>(v7521)
  t727 = extract<31:24>(v7521)
  t728 = extract<23:16>(v7521)
  t729 = extract<15:8>(v7521)
  t730 = extract<63:56>(v7534)
  t731 = extract<55:48>(v7534)
  t732 = extract<47:40>(v7534)
  t733 = extract<39:32>(v7534)
  t734 = extract<31:24>(v7534)
  t735 = extract<23:16>(v7534)
  t736 = extract<15:8>(v7534)
  t737 = extract<63:56>(v7549)
  t738 = extract<55:48>(v7549)
  t739 = extract<47:40>(v7549)
  t740 = extract<39:32>(v7549)
  t741 = extract<31:24>(v7549)
  t742 = extract<23:16>(v7549)
  t743 = extract<15:8>(v7549)
  t744 = extract<63:56>(v7562)
  t745 = extract<55:48>(v7562)
  t746 = extract<47:40>(v7562)
  t747 = extract<39:32>(v7562)
  t748 = extract<31:24>(v7562)
  t749 = extract<23:16>(v7562)
  t750 = extract<15:8>(v7562)
  t751 = extract<63:56>(v7575)
  t752 = extract<55:48>(v7575)
  t753 = extract<47:40>(v7575)
  t754 = extract<39:32>(v7575)
  t755 = extract<31:24>(v7575)
  t756 = extract<23:16>(v7575)
  t757 = extract<15:8>(v7575)
  t758 = extract<63:56>(v7547)
  t759 = extract<55:48>(v7547)
  t760 = extract<47:40>(v7547)
  t761 = extract<39:32>(v7547)
  t762 = extract<31:24>(v7547)
  t763 = extract<23:16>(v7547)
  t764 = extract<15:8>(v7547)
  t765 = extract<63:56>(v8333)
  t766 = extract<55:48>(v8333)
  t767 = extract<47:40>(v8333)
  t768 = extract<39:32>(v8333)
  t769 = extract<31:24>(v8333)
  t770 = extract<23:16>(v8333)
  t771 = extract<15:8>(v8333)
  t772 = (v8477 - v8484)
  t773 = (extract<31:0>(v8503) & extract<31:0>(v8409))
  t774 = extract<63:56>(v8546)
  t775 = extract<55:48>(v8546)
  t776 = extract<47:40>(v8546)
  t777 = extract<39:32>(v8546)
  t778 = extract<31:24>(v8545)
  t779 = extract<23:16>(v8545)
  t780 = extract<15:8>(v8545)
  t781 = extract<31:0>(v8773)
  t782 = extract<63:56>(v8849)
  t783 = extract<55:48>(v8849)
  t784 = extract<47:40>(v8849)
  t785 = extract<39:32>(v8849)
  t786 = extract<31:24>(v8849)
  t787 = extract<23:16>(v8849)
  t788 = extract<15:8>(v8849)
  t789 = (extract<31:0>(v8881) & 0x1)
  t790 = (0x1 & v8883)
  t791 = extract<63:56>(v8941)
  t792 = extract<55:48>(v8941)
  t793 = extract<47:40>(v8941)
  t794 = extract<39:32>(v8941)
  t795 = extract<31:24>(v8940)
  t796 = extract<23:16>(v8940)
  t797 = extract<15:8>(v8940)
  t798 = extract<63:56>(v9325)
  t799 = extract<55:48>(v9325)
  t800 = extract<47:40>(v9325)
  t801 = extract<39:32>(v9325)
  t802 = extract<31:24>(v9325)
  t803 = extract<23:16>(v9325)
  t804 = extract<15:8>(v9325)
  t805 = (((v9245 == 1) ? 0x1 : 0x0) & 0x1)
  t806 = zext<?>(v9387)
  t807 = (extract<31:0>(v9345) & v9388)
  t808 = extract<63:56>(v9392)
  t809 = extract<55:48>(v9392)
  t810 = extract<47:40>(v9392)
  t811 = extract<39:32>(v9392)
  t812 = extract<31:24>(v9391)
  t813 = extract<23:16>(v9391)
  t814 = extract<15:8>(v9391)
  t815 = extract<63:56>(v9955)
  t816 = extract<55:48>(v9955)
  t817 = extract<47:40>(v9955)
  t818 = extract<39:32>(v9955)
  t819 = extract<31:24>(v9955)
  t820 = extract<23:16>(v9955)
  t821 = extract<15:8>(v9955)
  t822 = extract<63:56>(v10240)
  t823 = extract<55:48>(v10240)
  t824 = extract<47:40>(v10240)
  t825 = extract<39:32>(v10240)
  t826 = extract<31:24>(v10240)
  t827 = extract<23:16>(v10240)
  t828 = extract<15:8>(v10240)
  t829 = extract<63:56>(v10303)
  t830 = extract<55:48>(v10303)
  t831 = extract<47:40>(v10303)
  t832 = extract<39:32>(v10303)
  t833 = extract<31:24>(v10303)
  t834 = extract<23:16>(v10303)
  t835 = extract<15:8>(v10303)
  t836 = extract<63:56>((v9325 | v9240))
  t837 = extract<55:48>((v9325 | v9240))
  t838 = extract<47:40>((v9325 | v9240))
  t839 = extract<39:32>((v9325 | v9240))
  t840 = extract<31:24>((v9325 | v9240))
  t841 = extract<23:16>((v9325 | v9240))
  t842 = extract<15:8>((v9325 | v9240))
  t843 = (v9325 | v9240)
  t844 = extract<63:56>(v10395)
  t845 = extract<55:48>(v10395)
  t846 = extract<47:40>(v10395)
  t847 = extract<39:32>(v10395)
  t848 = (((v10368 == 0) ? 0x1 : 0x0) & 0x12)
  t849 = zext<?>(v10413)
  t850 = extract<63:56>(v10415)
  t851 = extract<55:48>(v10415)
  t852 = extract<47:40>(v10415)
  t853 = extract<39:32>(v10415)
  t854 = extract<31:24>(v10414)
  t855 = extract<23:16>(v10414)
  t856 = extract<15:8>(v10414)
  t857 = (v8940 & v10414)
  t858 = extract<63:56>(v10478)
  t859 = extract<55:48>(v10478)
  t860 = extract<47:40>(v10478)
  t861 = extract<39:32>(v10478)
  t862 = extract<31:24>(v10478)
  t863 = extract<23:16>(v10478)
  t864 = extract<15:8>(v10478)
  t865 = extract<31:0>(v10532)
  t866 = (v10557 & 0x7fffffff)
  t867 = (v10542 & 0x7fffffff)
  t868 = extract<31:0>(v10603)
  t869 = (v10610 & 0x7fffffff)
  t870 = extract<31:24>(v10613)
  t871 = extract<23:16>(v10613)
  t872 = extract<15:8>(v10613)
  t873 = extract<7:0>(v10613)
  t874 = extract<31:24>(v10584)
  t875 = extract<23:16>(v10584)
  t876 = extract<15:8>(v10584)
  t877 = -(v10584)
  t878 = extract<31:0>(v10730)
  t879 = -(extract<31:0>(v10719))
  t880 = (v10755 & 0x7fffffff)
  t881 = (v10665 & 0x7fffffff)
  t882 = (v10770 - v10794)
  t883 = (v10657 + extract<31:0>(v10719))
  t884 = -(v10861)
  t885 = (v10870 & 0x7fffffff)
  t886 = -(((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0))))
  t887 = zext<?>(v10910)
  t888 = extract<63:56>(v10949)
  t889 = extract<55:48>(v10949)
  t890 = extract<47:40>(v10949)
  t891 = extract<39:32>(v10949)
  t892 = extract<31:24>(v10949)
  t893 = extract<23:16>(v10949)
  t894 = extract<15:8>(v10949)
  t895 = (v10755 + extract<31:0>(v10981))
  t896 = (v10983 & 0x7fffffff)
  t897 = (v10665 + extract<31:0>(v10981))
  t898 = (v11018 & 0x7fffffff)
  t899 = -(v11027)
  t900 = (extract<31:0>(v10603) + extract<31:0>(v10981))
  t901 = (v11045 & 0x7fffffff)
  t902 = (v11010 - v11027)
  t903 = extract<63:56>(v11095)
  t904 = extract<55:48>(v11095)
  t905 = extract<47:40>(v11095)
  t906 = extract<39:32>(v11095)
  t907 = extract<31:24>(v11095)
  t908 = extract<23:16>(v11095)
  t909 = extract<15:8>(v11095)
  t910 = extract<63:56>(v11108)
  t911 = extract<55:48>(v11108)
  t912 = extract<47:40>(v11108)
  t913 = extract<39:32>(v11108)
  t914 = extract<31:24>(v11108)
  t915 = extract<23:16>(v11108)
  t916 = extract<15:8>(v11108)
  t917 = extract<63:56>(v10458)
  t918 = extract<55:48>(v10458)
  t919 = extract<47:40>(v10458)
  t920 = extract<39:32>(v10458)
  t921 = extract<31:24>(v10458)
  t922 = extract<23:16>(v10458)
  t923 = extract<15:8>(v10458)
  t924 = extract<63:56>(v11132)
  t925 = extract<55:48>(v11132)
  t926 = extract<47:40>(v11132)
  t927 = extract<39:32>(v11132)
  t928 = extract<31:24>(v11132)
  t929 = extract<23:16>(v11132)
  t930 = extract<15:8>(v11132)
  t931 = ((((((~(v10975) & ~(v10979)) == 1) ? 0x1 : 0x0) & ((v11059 == 1) ? 0x1 : 0x0)) | (((~(v11037) & ~(v11041)) == 1) ? 0x1 : 0x0)) - ((((~(v11087) & ~(v11091)) == 1) ? 0x1 : 0x0) | ((((~(v10713) & ~(v10717)) == 1) ? 0x1 : 0x0) & ((v10884 == 1) ? 0x1 : 0x0))))
  t932 = zext<?>(v11182)
  t933 = extract<63:56>(v11293)
  t934 = extract<55:48>(v11293)
  t935 = extract<47:40>(v11293)
  t936 = extract<39:32>(v11293)
  t937 = extract<31:24>(v11293)
  t938 = extract<23:16>(v11293)
  t939 = extract<15:8>(v11293)
  t940 = extract<63:56>(v11402)
  t941 = extract<55:48>(v11402)
  t942 = extract<47:40>(v11402)
  t943 = extract<39:32>(v11402)
  t944 = extract<31:24>(v11402)
  t945 = extract<23:16>(v11402)
  t946 = extract<15:8>(v11402)
  t947 = extract<63:56>(v11233)
  t948 = extract<55:48>(v11233)
  t949 = extract<47:40>(v11233)
  t950 = extract<39:32>(v11233)
  t951 = extract<31:24>(v11233)
  t952 = extract<23:16>(v11233)
  t953 = extract<15:8>(v11233)
  t954 = (v11461 & extract<31:0>(v11459))
  t955 = (v11464 & 0x1)
  t956 = extract<63:56>(v11557)
  t957 = extract<55:48>(v11557)
  t958 = extract<47:40>(v11557)
  t959 = extract<39:32>(v11557)
  t960 = extract<31:24>(v11557)
  t961 = extract<23:16>(v11557)
  t962 = extract<15:8>(v11557)
  t963 = extract<63:56>(v11652)
  t964 = extract<55:48>(v11652)
  t965 = extract<47:40>(v11652)
  t966 = extract<39:32>(v11652)
  t967 = extract<31:24>(v11652)
  t968 = extract<23:16>(v11652)
  t969 = extract<15:8>(v11652)
  t970 = extract<63:56>(v11859)
  t971 = extract<55:48>(v11859)
  t972 = extract<47:40>(v11859)
  t973 = extract<39:32>(v11859)
  t974 = extract<31:24>(v11859)
  t975 = extract<23:16>(v11859)
  t976 = extract<15:8>(v11859)
  t977 = extract<63:56>(v11867)
  t978 = extract<55:48>(v11867)
  t979 = extract<47:40>(v11867)
  t980 = extract<39:32>(v11867)
  t981 = extract<31:24>(v11867)
  t982 = extract<23:16>(v11867)
  t983 = extract<15:8>(v11867)
  t984 = extract<63:56>(v11899)
  t985 = extract<55:48>(v11899)
  t986 = extract<47:40>(v11899)
  t987 = extract<39:32>(v11899)
  t988 = extract<31:24>(v11899)
  t989 = extract<23:16>(v11899)
  t990 = extract<15:8>(v11899)
  t991 = extract<63:56>(v11897)
  t992 = extract<55:48>(v11897)
  t993 = extract<47:40>(v11897)
  t994 = extract<39:32>(v11897)
  t995 = extract<31:24>(v11897)
  t996 = extract<23:16>(v11897)
  t997 = extract<15:8>(v11897)
  t998 = extract<7:0>(v12045)
  t999 = (0x2 * extract<7:0>(v12045))
  t1000 = (0x3 * extract<7:0>(v12045))
  t1001 = (0x4 * extract<7:0>(v12045))
  t1002 = (0x5 * extract<7:0>(v12045))
  t1003 = (0x6 * extract<7:0>(v12045))
  t1004 = (0x7 * extract<7:0>(v12045))
  t1005 = (0x8 * extract<7:0>(v12045))
  t1006 = (0x9 * extract<7:0>(v12045))
  t1007 = (0xa * extract<7:0>(v12045))
  t1008 = (0xb * extract<7:0>(v12045))
  t1009 = (0xc * extract<7:0>(v12045))
  t1010 = (0xd * extract<7:0>(v12045))
  t1011 = (0xe * extract<7:0>(v12045))
  t1012 = (0xf * extract<7:0>(v12045))
  t1013 = (0x10 * extract<7:0>(v12045))
  t1014 = (0x11 * extract<7:0>(v12045))
  t1015 = (0x12 * extract<7:0>(v12045))
  t1016 = (0x13 * extract<7:0>(v12045))
  t1017 = (0x14 * extract<7:0>(v12045))
  t1018 = (0x15 * extract<7:0>(v12045))
  t1019 = (0x16 * extract<7:0>(v12045))
  t1020 = (0x17 * extract<7:0>(v12045))
  t1021 = (0x18 * extract<7:0>(v12045))
  t1022 = (0x19 * extract<7:0>(v12045))
  t1023 = (0x1a * extract<7:0>(v12045))
  t1024 = (0x1b * extract<7:0>(v12045))
  t1025 = (0x1c * extract<7:0>(v12045))
  t1026 = (0x1d * extract<7:0>(v12045))
  t1027 = (0x1e * extract<7:0>(v12045))
  t1028 = (0x1f * extract<7:0>(v12045))
  t1029 = (0x20 * extract<7:0>(v12045))
  t1030 = (0x21 * extract<7:0>(v12045))
  t1031 = (0x22 * extract<7:0>(v12045))
  t1032 = (0x23 * extract<7:0>(v12045))
  t1033 = (0x24 * extract<7:0>(v12045))
  t1034 = (0x25 * extract<7:0>(v12045))
  t1035 = (0x26 * extract<7:0>(v12045))
  t1036 = (0x27 * extract<7:0>(v12045))
  t1037 = (0x28 * extract<7:0>(v12045))
  t1038 = (0x29 * extract<7:0>(v12045))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14206e74c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140eb627d: mov rbp, rsp
    rbp = v2783;

    // 0x140eb6287: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140eb628f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140eb6297: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140eb6303: mov rdi, rdx
    rdi = v2807;

    // 0x140eb6306: mov r15, rdx
    r15 = v2807;

    // 0x140eb6317: mov rax, rdi
    rax = v2920;

    // 0x140eb631d: mov rcx, rax
    rcx = v2931;

    // 0x140eb6338: mov rax, rsi
    rax = v2909;

    // 0x140eb6343: add rax, rcx
    rax = v2936;

    // 0x140eb6352: lea rsi, [rax + rcx]
    rsi = v2992;

    // 0x140eb6363: add rcx, rcx
    rcx = v3006;

    // 0x140eb6366: mov r9, rsi
    r9 = v3002;

    // 0x140eb6369: sub rsi, rcx
    rsi = v3002;

    // 0x140eb636f: mov r8, rax
    r8 = v2984;

    // 0x140eb6379: mov rcx, rax
    rcx = v2984;

    // 0x140eb639f: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140eb63bf: mov r9, rax
    r9 = v3131;

    // 0x140eb63c2: xor r9, rdx
    r9 = t1;

    // 0x140eb63c5: imul r9, rdx
    r9 = t2;

    // 0x140eb63c9: mov rcx, r9
    rcx = v3167;

    // 0x140eb63cc: shr rcx, 0x3c
    rcx = t3;

    // 0x140eb63d0: mov rdi, r9
    rdi = v3167;

    // 0x140eb63d3: shr rdi, 0x20
    rdi = t4;

    // 0x140eb63d7: shr rdi, cl
    rdi = t5;

    // 0x140eb63dd: mov r13, r8
    r13 = v3196;

    // 0x140eb63e7: xor rdi, r9
    rdi = t6;

    // 0x140eb63ea: imul rdi, rdx
    rdi = t7;

    // 0x140eb63f8: mov r9, rax
    r9 = v3131;

    // 0x140eb63fb: xor r9, rdx
    r9 = t8;

    // 0x140eb63fe: imul r9, rdx
    r9 = t9;

    // 0x140eb6402: mov rcx, r9
    rcx = v3238;

    // 0x140eb6405: shr rcx, 0x3c
    rcx = t10;

    // 0x140eb6409: mov rsi, r9
    rsi = v3238;

    // 0x140eb640c: shr rsi, 0x20
    rsi = t11;

    // 0x140eb6410: shr rsi, cl
    rsi = t12;

    // 0x140eb6413: xor rsi, r9
    rsi = t13;

    // 0x140eb6416: imul rsi, rdx
    rsi = t14;

    // 0x140eb641a: xor rdi, rsi
    rdi = t15;

    // 0x140eb6427: add rdx, rdi
    rdx = t16;

    // 0x140eb6434: mov r10, rax
    r10 = v3131;

    // 0x140eb6437: xor r10, r9
    r10 = t17;

    // 0x140eb643a: imul r10, r9
    r10 = t18;

    // 0x140eb643e: mov rcx, r10
    rcx = v3306;

    // 0x140eb6441: shr rcx, 0x3c
    rcx = t19;

    // 0x140eb6445: mov rdi, r10
    rdi = v3306;

    // 0x140eb6448: shr rdi, 0x20
    rdi = t20;

    // 0x140eb644c: shr rdi, cl
    rdi = t21;

    // 0x140eb644f: xor rdi, r10
    rdi = t22;

    // 0x140eb6452: imul rdi, r9
    rdi = t23;

    // 0x140eb6456: xor rdi, rsi
    rdi = t24;

    // 0x140eb6463: mov r10, rax
    r10 = v3131;

    // 0x140eb6466: xor r10, r9
    r10 = t25;

    // 0x140eb6469: imul r10, r9
    r10 = t26;

    // 0x140eb646d: mov rcx, r10
    rcx = v3364;

    // 0x140eb6470: shr rcx, 0x3c
    rcx = t27;

    // 0x140eb6474: mov r11, r10
    r11 = v3364;

    // 0x140eb6477: shr r11, 0x20
    r11 = t28;

    // 0x140eb647b: shr r11, cl
    r11 = t29;

    // 0x140eb6488: xor rcx, rdi
    rcx = t30;

    // 0x140eb648b: xor r11, r10
    r11 = t31;

    // 0x140eb648e: imul r11, r9
    r11 = t32;

    // 0x140eb6492: xor r11, rsi
    r11 = t33;

    // 0x140eb649f: xor r9, r11
    r9 = t34;

    // 0x140eb64a4: or r9, rcx
    r9 = t35;

    // 0x140eb64a7: sete dil
    rdi = t36;

    // 0x140eb64b5: xor rax, r9
    rax = t37;

    // 0x140eb64b8: imul rax, r9
    rax = t38;

    // 0x140eb64bc: mov rcx, rax
    rcx = v3454;

    // 0x140eb64bf: shr rcx, 0x3c
    rcx = t39;

    // 0x140eb64c3: mov r10, rax
    r10 = v3454;

    // 0x140eb64c6: shr r10, 0x20
    r10 = t40;

    // 0x140eb64ca: shr r10, cl
    r10 = t41;

    // 0x140eb64cd: xor r10, rax
    r10 = t42;

    // 0x140eb64d0: imul r10, r9
    r10 = t43;

    // 0x140eb64d4: xor r10, rsi
    r10 = t44;

    // 0x140eb64e6: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x140eb64eb: sete al
    rax = t45;

    // 0x140eb64ee: and eax, edi
    rax = t46;

    // 0x140eb64f0: imul rax, rdx
    rax = t47;

    // 0x140eb6512: mov r9, r10
    r9 = v3518;

    // 0x140eb6515: xor r9, rdi
    r9 = t48;

    // 0x140eb6518: imul r9, rdi
    r9 = t49;

    // 0x140eb651c: mov rcx, r9
    rcx = v3564;

    // 0x140eb651f: shr rcx, 0x3c
    rcx = t50;

    // 0x140eb6523: mov rsi, r9
    rsi = v3564;

    // 0x140eb6526: shr rsi, 0x20
    rsi = t51;

    // 0x140eb652a: shr rsi, cl
    rsi = t52;

    // 0x140eb652d: xor rsi, r9
    rsi = t53;

    // 0x140eb6530: imul rsi, rdi
    rsi = t54;

    // 0x140eb653e: mov r9, r10
    r9 = v3518;

    // 0x140eb6541: mov rdx, r10
    rdx = v3518;

    // 0x140eb6544: xor r9, rdi
    r9 = t55;

    // 0x140eb6547: imul r9, rdi
    r9 = t56;

    // 0x140eb654b: mov rcx, r9
    rcx = v3617;

    // 0x140eb654e: shr rcx, 0x3c
    rcx = t57;

    // 0x140eb6552: mov r10, r9
    r10 = v3617;

    // 0x140eb6555: shr r10, 0x20
    r10 = t58;

    // 0x140eb6559: shr r10, cl
    r10 = t59;

    // 0x140eb655c: xor r10, r9
    r10 = t60;

    // 0x140eb655f: imul r10, rdi
    r10 = t61;

    // 0x140eb6563: xor r10, rsi
    r10 = t62;

    // 0x140eb6570: xor rdi, r10
    rdi = t63;

    // 0x140eb657d: mov r11, rdx
    r11 = v3608;

    // 0x140eb6580: xor r11, r10
    r11 = t64;

    // 0x140eb6583: imul r11, r10
    r11 = t65;

    // 0x140eb6587: mov rcx, r11
    rcx = v3684;

    // 0x140eb658a: shr rcx, 0x3c
    rcx = t66;

    // 0x140eb658e: mov r9, r11
    r9 = v3684;

    // 0x140eb6591: shr r9, 0x20
    r9 = t67;

    // 0x140eb6595: shr r9, cl
    r9 = t68;

    // 0x140eb6598: xor r9, r11
    r9 = t69;

    // 0x140eb659b: imul r9, r10
    r9 = t70;

    // 0x140eb659f: xor r9, rsi
    r9 = t71;

    // 0x140eb65ac: mov r11, rdx
    r11 = v3608;

    // 0x140eb65b6: xor r11, r10
    r11 = t72;

    // 0x140eb65b9: imul r11, r10
    r11 = t73;

    // 0x140eb65bd: mov rcx, r11
    rcx = v3753;

    // 0x140eb65c0: shr rcx, 0x3c
    rcx = t74;

    // 0x140eb65c4: mov rbx, r11
    rbx = v3753;

    // 0x140eb65c7: shr rbx, 0x20
    rbx = t75;

    // 0x140eb65cb: shr rbx, cl
    rbx = t76;

    // 0x140eb65d8: xor rcx, r9
    rcx = t77;

    // 0x140eb65db: or rcx, rdi
    rcx = t78;

    // 0x140eb65de: xor rbx, r11
    rbx = t79;

    // 0x140eb65e1: imul rbx, r10
    rbx = t80;

    // 0x140eb65e5: xor rbx, rsi
    rbx = t81;

    // 0x140eb65f2: xor r9, rbx
    r9 = t82;

    // 0x140eb65f5: mov r11, r14
    r11 = v2809;

    // 0x140eb6613: sub rdi, rax
    rdi = t83;

    // 0x140eb6616: imul rdi, r10
    rdi = v3860;

    // 0x140eb661d: or r9, rcx
    r9 = t84;

    // 0x140eb6620: sete r10b
    r10 = t85;

    // 0x140eb6624: mov rbx, r10
    rbx = v3886;

    // 0x140eb6631: xor rdx, r9
    rdx = t86;

    // 0x140eb6634: imul rdx, r9
    rdx = t87;

    // 0x140eb6638: mov rcx, rdx
    rcx = v3899;

    // 0x140eb663b: shr rcx, 0x3c
    rcx = t88;

    // 0x140eb663f: mov r14, rdx
    r14 = v3899;

    // 0x140eb6642: shr r14, 0x20
    r14 = t89;

    // 0x140eb6646: shr r14, cl
    r14 = t90;

    // 0x140eb6649: and ebx, r8d
    rbx = t91;

    // 0x140eb6650: xor r14, rdx
    r14 = t92;

    // 0x140eb6653: imul r14, r9
    r14 = t93;

    // 0x140eb6657: xor r14, rsi
    r14 = t94;

    // 0x140eb6661: add rdi, rax
    rdi = t95;

    // 0x140eb6664: mov rax, r14
    rax = v3958;

    // 0x140eb6667: sub rax, rdi
    rax = t96;

    // 0x140eb6674: add r14, rax
    r14 = t97;

    // 0x140eb6677: imul r14, rbx
    r14 = t98;

    // 0x140eb668d: add r14, rdi
    r14 = t99;

    // 0x140eb669a: mov r9, r15
    r9 = v2918;

    // 0x140eb669d: xor r9, rdi
    r9 = v4035;

    // 0x140eb66a4: mov rcx, r9
    rcx = v4046;

    // 0x140eb66ab: mov rsi, r9
    rsi = v4046;

    // 0x140eb66bf: mov rbx, r15
    rbx = v2918;

    // 0x140eb66c2: xor rbx, r10
    rbx = v4075;

    // 0x140eb66c9: mov rcx, rbx
    rcx = v4086;

    // 0x140eb66d0: mov rdx, rbx
    rdx = v4086;

    // 0x140eb6702: mov r9, r15
    r9 = v2918;

    // 0x140eb6705: xor r9, rsi
    r9 = v4153;

    // 0x140eb670c: mov rcx, r9
    rcx = v4164;

    // 0x140eb6713: mov r10, r9
    r10 = v4164;

    // 0x140eb674b: sub r8, r14
    r8 = t100;

    // 0x140eb674e: imul r8, rsi
    r8 = v4244;

    // 0x140eb6752: mov r12, r8
    r12 = v4252;

    // 0x140eb6765: mov rdi, r15
    rdi = v2918;

    // 0x140eb676c: xor rdi, rsi
    rdi = v4267;

    // 0x140eb6773: mov rcx, rdi
    rcx = v4289;

    // 0x140eb677a: mov r9, rdi
    r9 = v4289;

    // 0x140eb6784: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x140eb6788: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x140eb678f: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x140eb679f: mov r10, qword ptr [rcx + 0x88]
    r10 = v2058;

    // 0x140eb67a6: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x140eb67b4: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x140eb67c2: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x140eb67d0: mov r8, qword ptr [rcx + 0x198]
    r8 = v2729;

    // 0x140eb67e5: mov r8, qword ptr [rbp - 0x18]
    r8 = v2892;

    // 0x140eb6813: mov r9, rcx
    r9 = v4469;

    // 0x140eb6824: mov rsi, r15
    rsi = v2918;

    // 0x140eb6827: xor rsi, rax
    rsi = v4489;

    // 0x140eb682e: mov rcx, rsi
    rcx = v4500;

    // 0x140eb6835: mov rdi, rsi
    rdi = v4500;

    // 0x140eb684d: mov rax, rdi
    rax = v4540;

    // 0x140eb6850: sub rax, r14
    rax = t101;

    // 0x140eb6853: sub rax, r12
    rax = t102;

    // 0x140eb6864: add r15, rax
    r15 = t103;

    // 0x140eb6871: mov rsi, r10
    rsi = v4359;

    // 0x140eb6874: xor rsi, rax
    rsi = t104;

    // 0x140eb6877: imul rsi, rax
    rsi = t105;

    // 0x140eb687b: mov rcx, rsi
    rcx = v4608;

    // 0x140eb687e: shr rcx, 0x3c
    rcx = t106;

    // 0x140eb6882: mov rdx, rsi
    rdx = v4608;

    // 0x140eb6885: shr rdx, 0x20
    rdx = t107;

    // 0x140eb6889: shr rdx, cl
    rdx = t108;

    // 0x140eb688c: xor rdx, rsi
    rdx = t109;

    // 0x140eb6899: mov r8, r10
    r8 = v4359;

    // 0x140eb689c: xor r8, rdi
    r8 = t110;

    // 0x140eb689f: imul r8, rdi
    r8 = t111;

    // 0x140eb68a3: mov rcx, r8
    rcx = v4655;

    // 0x140eb68a6: shr rcx, 0x3c
    rcx = t112;

    // 0x140eb68aa: mov rsi, r8
    rsi = v4655;

    // 0x140eb68ad: shr rsi, 0x20
    rsi = t113;

    // 0x140eb68b1: shr rsi, cl
    rsi = t114;

    // 0x140eb68b4: imul rdx, rax
    rdx = t115;

    // 0x140eb68b8: xor rsi, r8
    rsi = t116;

    // 0x140eb68bb: imul rsi, rdi
    rsi = t117;

    // 0x140eb68bf: xor rsi, rdx
    rsi = t118;

    // 0x140eb68cc: mov rdi, r10
    rdi = v4359;

    // 0x140eb68cf: xor rdi, rax
    rdi = t119;

    // 0x140eb68d2: imul rdi, rax
    rdi = t120;

    // 0x140eb68d6: mov rcx, rdi
    rcx = v4717;

    // 0x140eb68d9: shr rcx, 0x3c
    rcx = t121;

    // 0x140eb68dd: mov r8, rdi
    r8 = v4717;

    // 0x140eb68e0: shr r8, 0x20
    r8 = t122;

    // 0x140eb68e4: shr r8, cl
    r8 = t123;

    // 0x140eb68f1: xor rcx, rsi
    rcx = t124;

    // 0x140eb68f4: xor r8, rdi
    r8 = t125;

    // 0x140eb68f7: imul r8, rax
    r8 = t126;

    // 0x140eb68fb: xor r8, rdx
    r8 = t127;

    // 0x140eb6908: xor rax, r8
    rax = t128;

    // 0x140eb690b: or rax, rcx
    rax = t129;

    // 0x140eb6918: mov rdi, r10
    rdi = v4359;

    // 0x140eb691b: xor rdi, rsi
    rdi = t130;

    // 0x140eb691e: imul rdi, rsi
    rdi = t131;

    // 0x140eb6922: mov rcx, rdi
    rcx = v4800;

    // 0x140eb6925: shr rcx, 0x3c
    rcx = t132;

    // 0x140eb6929: mov r8, rdi
    r8 = v4800;

    // 0x140eb692c: shr r8, 0x20
    r8 = t133;

    // 0x140eb6930: shr r8, cl
    r8 = t134;

    // 0x140eb6933: xor r8, rdi
    r8 = t135;

    // 0x140eb6936: imul r8, rsi
    r8 = t136;

    // 0x140eb693a: xor r8, rdx
    r8 = t137;

    // 0x140eb6947: xor rcx, r8
    rcx = t138;

    // 0x140eb694e: mov r9, qword ptr [rbp - 0x20]
    r9 = v2842;

    // 0x140eb6958: add r12, r15
    r12 = v4256;

    // 0x140eb695b: add r12, r14
    r12 = t139;

    // 0x140eb6968: sub r8, r12
    r8 = t140;

    // 0x140eb6979: or rcx, rax
    rcx = t141;

    // 0x140eb697c: sete sil
    rsi = t142;

    // 0x140eb6980: mov rdi, rsi
    rdi = v4928;

    // 0x140eb698d: xor r10, rsi
    r10 = t143;

    // 0x140eb6990: imul r10, rsi
    r10 = t144;

    // 0x140eb6994: mov rcx, r10
    rcx = v4941;

    // 0x140eb6997: shr rcx, 0x3c
    rcx = t145;

    // 0x140eb699b: mov rax, r10
    rax = v4941;

    // 0x140eb699e: shr rax, 0x20
    rax = t146;

    // 0x140eb69a2: shr rax, cl
    rax = t147;

    // 0x140eb69a8: mov rcx, rdi
    rcx = v4970;

    // 0x140eb69ab: xor rax, r10
    rax = t148;

    // 0x140eb69ae: imul rax, rsi
    rax = t149;

    // 0x140eb69b2: xor rax, rdx
    rax = t150;

    // 0x140eb69bf: mov rsi, r11
    rsi = v3825;

    // 0x140eb69c9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4320;

    // 0x140eb69cd: mov rdi, rdx
    rdi = v5019;

    // 0x140eb69e0: mov r13, qword ptr [rbp - 0x68]
    r13 = v4229;

    // 0x140eb69e4: imul r11, r13
    r11 = v5033;

    // 0x140eb69fc: add rdi, rax
    rdi = t151;

    // 0x140eb69ff: sub rax, r14
    rax = t152;

    // 0x140eb6a02: sub rax, qword ptr [rbp - 0x10]
    rax = t153;

    // 0x140eb6a06: sub rax, r15
    rax = v5092;

    // 0x140eb6a09: sub rax, r8
    rax = v5100;

    // 0x140eb6a16: add r14, rax
    r14 = t154;

    // 0x140eb6a19: add r12, rdx
    r12 = t155;

    // 0x140eb6a1c: add r12, r8
    r12 = v5126;

    // 0x140eb6a29: add rax, r12
    rax = t156;

    // 0x140eb6a2c: mov rdx, rcx
    rdx = v4977;

    // 0x140eb6a37: add rax, r14
    rax = v5144;

    // 0x140eb6a3a: mov r9, rax
    r9 = v5169;

    // 0x140eb6a4b: mov rax, rsi
    rax = v4999;

    // 0x140eb6a6c: mov rax, qword ptr [rbp - 0xb0]
    rax = v3608;

    // 0x140eb6a73: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4346;

    // 0x140eb6a77: sub rax, rcx
    rax = t157;

    // 0x140eb6a82: or r8, rdx
    r8 = v5246;

    // 0x140eb6a85: imul rax, r8
    rax = v5236;

    // 0x140eb6a89: add rax, rcx
    rax = t158;

    // 0x140eb6a8c: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x140eb6a99: mov rax, qword ptr [rbp - 0x80]
    rax = v4333;

    // 0x140eb6a9d: sub rax, r14
    rax = t159;

    // 0x140eb6aaa: add r15, rax
    r15 = t160;

    // 0x140eb6aba: imul r15, r8
    r15 = v5308;

    // 0x140eb6abe: add rax, r15
    rax = t161;

    // 0x140eb6ac6: mov rax, qword ptr [rbp - 0x70]
    rax = v2918;

    // 0x140eb6aca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3196;

    // 0x140eb6ad4: imul rax, r8
    rax = v5353;

    // 0x140eb6ae3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3829;

    // 0x140eb6aea: or rbx, qword ptr [rbp - 0x38]
    rbx = t162;

    // 0x140eb6aff: imul r9, rbx
    r9 = t163;

    // 0x140eb6b0d: add r14, r9
    r14 = t164;

    // 0x140eb6b10: mov rsi, r13
    rsi = v5041;

    // 0x140eb6b13: imul r14, r13
    r14 = v5409;

    // 0x140eb6b17: sub r9, r14
    r9 = t165;

    // 0x140eb6b24: lea r15, [r9 + rax]
    r15 = t166;

    // 0x140eb6b28: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4469;

    // 0x140eb6b30: sub r9, r15
    r9 = v5423;

    // 0x140eb6b3d: add r13, r9
    r13 = t167;

    // 0x140eb6b40: mov rax, qword ptr [rbp - 0x58]
    rax = v4897;

    // 0x140eb6b48: or rax, rsi
    rax = v5417;

    // 0x140eb6b4b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4374;

    // 0x140eb6b52: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4400;

    // 0x140eb6b59: sub rsi, rdx
    rsi = t168;

    // 0x140eb6b5c: mov r10, qword ptr [rbp - 0x48]
    r10 = v4977;

    // 0x140eb6b60: or rax, r10
    rax = v5465;

    // 0x140eb6b63: or rax, rbx
    rax = t169;

    // 0x140eb6b66: or rax, rcx
    rax = v5493;

    // 0x140eb6b69: imul rax, rsi
    rax = t170;

    // 0x140eb6b6d: add rax, rdx
    rax = t171;

    // 0x140eb6b78: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4387;

    // 0x140eb6b7f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5203;

    // 0x140eb6b83: sub rsi, rdx
    rsi = t172;

    // 0x140eb6b90: add rax, rsi
    rax = t173;

    // 0x140eb6b93: imul rax, r8
    rax = v5544;

    // 0x140eb6ba4: add r8, rax
    r8 = t174;

    // 0x140eb6baf: mov rax, qword ptr [rbp - 0x40]
    rax = v5057;

    // 0x140eb6bbb: sub rdi, rax
    rdi = v5076;

    // 0x140eb6bbe: mov rcx, rax
    rcx = v5595;

    // 0x140eb6bcb: add rax, rdi
    rax = t175;

    // 0x140eb6bd2: add r11, rcx
    r11 = v5619;

    // 0x140eb6be6: add rcx, rax
    rcx = v5637;

    // 0x140eb6bfb: add rax, qword ptr [rbp - 0xc0]
    rax = t176;

    // 0x140eb6c02: imul rax, qword ptr [rbp - 0x38]
    rax = t177;

    // 0x140eb6c07: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4361;

    // 0x140eb6c0e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4320;

    // 0x140eb6c22: add rcx, rax
    rcx = t178;

    // 0x140eb6c37: imul rax, rbx
    rax = t179;

    // 0x140eb6c3b: sub r9, r13
    r9 = v5441;

    // 0x140eb6c48: add r9, rcx
    r9 = t180;

    // 0x140eb6c4f: add rax, rsi
    rax = t181;

    // 0x140eb6c52: add rax, r14
    rax = t182;

    // 0x140eb6c55: add rax, r15
    rax = v5759;

    // 0x140eb6c58: add rax, r13
    rax = v5767;

    // 0x140eb6c5b: add rax, r9
    rax = v5775;

    // 0x140eb6c68: add rcx, rax
    rcx = t183;

    // 0x140eb6c6b: add rcx, qword ptr [rbp - 0x10]
    rcx = t184;

    // 0x140eb6c76: pop rbp
    rbp = v2057;

    // 0x142559cde: mov rbp, rsp
    rbp = v5822;

    // 0x142559ce8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v5365;

    // 0x142559cf4: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x142559cfc: mov r14, qword ptr [r12 + 0x198]
    r14 = v5649;

    // 0x142559d1b: sub rax, rbx
    rax = t185;

    // 0x142559d2c: lea r8, [rax + r10]
    r8 = t186;

    // 0x142559d3d: mov rsi, rcx
    rsi = v5895;

    // 0x142559d40: mov r15, rcx
    r15 = v5895;

    // 0x142559d43: xor rsi, rdx
    rsi = v5897;

    // 0x142559d4a: mov rcx, rsi
    rcx = v5910;

    // 0x142559d51: mov rdi, rsi
    rdi = v5910;

    // 0x142559d5b: sub r8, r11
    r8 = t187;

    // 0x142559d65: mov r9, rdi
    r9 = v5954;

    // 0x142559d72: mov rsi, r15
    rsi = v5901;

    // 0x142559d75: mov r13, r15
    r13 = v5901;

    // 0x142559d78: xor rsi, rdx
    rsi = v5960;

    // 0x142559d7f: mov rcx, rsi
    rcx = v5973;

    // 0x142559d86: mov rdi, rsi
    rdi = v5973;

    // 0x142559d8d: shr rdi, cl
    rdi = v5988;

    // 0x142559d9a: mov r15, r9
    r15 = v5958;

    // 0x142559dc5: mov rdi, r13
    rdi = v5964;

    // 0x142559dcc: xor rdi, rsi
    rdi = v6057;

    // 0x142559dd3: mov rcx, rdi
    rcx = v6079;

    // 0x142559dda: mov r9, rdi
    r9 = v6079;

    // 0x142559e29: mov rsi, r13
    rsi = v5964;

    // 0x142559e2c: xor rsi, rdx
    rsi = v6187;

    // 0x142559e33: mov rcx, rsi
    rcx = v6198;

    // 0x142559e3a: mov rdi, rsi
    rdi = v6198;

    // 0x142559e76: imul r8, rdx
    r8 = v5939;

    // 0x142559e7a: mov r9, rdx
    r9 = v6284;

    // 0x142559ea3: mov rsi, rdx
    rsi = v6328;

    // 0x142559eb8: mov r15, rdx
    r15 = v6349;

    // 0x142559eca: mov r13, r14
    r13 = v5859;

    // 0x142559ed7: or rdx, rsi
    rdx = v6330;

    // 0x142559eda: mov r14, rsi
    r14 = v6330;

    // 0x142559ee4: add rax, rcx
    rax = t188;

    // 0x142559ee7: sub rax, r11
    rax = t189;

    // 0x142559eea: sub rax, r8
    rax = t190;

    // 0x142559eed: imul rax, rdx
    rax = v6412;

    // 0x142559ef1: add r8, rbx
    r8 = t191;

    // 0x142559ef4: add r8, r11
    r8 = t192;

    // 0x142559ef7: add r8, rax
    r8 = t193;

    // 0x142559f0e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142559f20: mov rax, r10
    rax = v6481;

    // 0x142559f33: mov rax, rdi
    rax = v6468;

    // 0x142559f49: imul rsi, r9
    rsi = v6501;

    // 0x142559f4d: mov r8, r9
    r8 = v6295;

    // 0x142559f5a: imul rdi, r15
    rdi = v6554;

    // 0x142559f7e: imul rbx, r14
    rbx = v6593;

    // 0x142559fc6: imul rsi, r8
    rsi = v6651;

    // 0x142559fe1: imul rdi, r15
    rdi = v6681;

    // 0x142559ff9: imul r10, r14
    r10 = v6731;

    // 0x14255a021: imul rdi, r15
    rdi = v6792;

    // 0x14255a045: imul rdx, r14
    rdx = v6831;

    // 0x14255a04c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14255a078: add rdi, rax
    rdi = v6898;

    // 0x14255a084: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5844;

    // 0x14255a088: mov rdi, rcx
    rdi = v6931;

    // 0x14255a0de: mov r13, rdx
    r13 = v7055;

    // 0x14255a0f0: add r13, rax
    r13 = v7068;

    // 0x14255a0fa: mov r9, r11
    r9 = v7091;

    // 0x14255a101: add r9, r13
    r9 = v7083;

    // 0x14255a145: mov rax, r9
    rax = v7104;

    // 0x14255a1d4: mov rax, qword ptr [rbp - 0x60]
    rax = v5844;

    // 0x14255a1ef: mov r10, rsi
    r10 = v7132;

    // 0x14255a1f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7114;

    // 0x14255a203: mov r11, qword ptr [r12]
    r11 = v5177;

    // 0x14255a20b: mov r11, qword ptr [r12 + 8]
    r11 = v5264;

    // 0x14255a217: mov r11, qword ptr [r12 + 0x30]
    r11 = v5330;

    // 0x14255a223: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14255a22f: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x14255a23e: mov r11, qword ptr [r12 + 0x100]
    r11 = v5511;

    // 0x14255a246: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x14255a255: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x14255a261: mov r13, qword ptr [r12 + 0x170]
    r13 = v5566;

    // 0x14255a281: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6440;

    // 0x14255a34a: btr r12, 0x3f
    r12 = v7790;

    // 0x14255a34f: or r12, rax
    r12 = v7938;

    // 0x14255a363: mov r14, qword ptr [rbp - 0x70]
    r14 = v6370;

    // 0x14255a387: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v7988;

    // 0x14255a39f: mov rax, qword ptr [rbp - 0xe0]
    rax = v6468;

    // 0x14255a3bc: mov r15, qword ptr [rbp - 0x58]
    r15 = v6351;

    // 0x14255a3c0: imul rcx, r15
    rcx = v8028;

    // 0x14255a3d8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6392;

    // 0x14255a3dc: imul rax, rbx
    rax = v8069;

    // 0x14255a3ea: mov r9, qword ptr [rbp - 0x28]
    r9 = v7521;

    // 0x14255a3ee: mov r8, r9
    r8 = v8087;

    // 0x14255a3f1: xor r8, rdi
    r8 = t194;

    // 0x14255a3f4: imul r8, rdi
    r8 = t195;

    // 0x14255a3f8: mov rcx, r8
    rcx = v8098;

    // 0x14255a3fb: shr rcx, 0x3c
    rcx = t196;

    // 0x14255a3ff: mov rdx, r8
    rdx = v8098;

    // 0x14255a402: shr rdx, 0x20
    rdx = t197;

    // 0x14255a406: shr rdx, cl
    rdx = t198;

    // 0x14255a40c: xor rdx, r8
    rdx = t199;

    // 0x14255a40f: imul rdx, rdi
    rdx = t200;

    // 0x14255a41d: mov rdi, r9
    rdi = v8087;

    // 0x14255a420: mov r11, r9
    r11 = v8087;

    // 0x14255a423: xor rdi, rsi
    rdi = t201;

    // 0x14255a426: imul rdi, rsi
    rdi = t202;

    // 0x14255a42a: mov rcx, rdi
    rcx = v8159;

    // 0x14255a42d: shr rcx, 0x3c
    rcx = t203;

    // 0x14255a431: mov r8, rdi
    r8 = v8159;

    // 0x14255a434: shr r8, 0x20
    r8 = t204;

    // 0x14255a438: shr r8, cl
    r8 = t205;

    // 0x14255a43b: xor r8, rdi
    r8 = t206;

    // 0x14255a43e: mov r10, r8
    r10 = v8188;

    // 0x14255a44b: xor r9, r8
    r9 = t207;

    // 0x14255a44e: imul r9, r8
    r9 = t208;

    // 0x14255a452: mov rcx, r9
    rcx = v8206;

    // 0x14255a455: shr rcx, 0x3c
    rcx = t209;

    // 0x14255a459: mov rdi, r9
    rdi = v8206;

    // 0x14255a45c: shr rdi, 0x20
    rdi = t210;

    // 0x14255a460: shr rdi, cl
    rdi = t211;

    // 0x14255a463: imul r10, rsi
    r10 = t212;

    // 0x14255a467: xor rdi, r9
    rdi = t213;

    // 0x14255a46a: imul rdi, r8
    rdi = t214;

    // 0x14255a46e: xor rdi, rdx
    rdi = t215;

    // 0x14255a47b: mov r8, r11
    r8 = v8150;

    // 0x14255a47e: xor r8, rsi
    r8 = t216;

    // 0x14255a481: imul r8, rsi
    r8 = t217;

    // 0x14255a485: mov rcx, r8
    rcx = v8268;

    // 0x14255a488: shr rcx, 0x3c
    rcx = t218;

    // 0x14255a48c: mov r9, r8
    r9 = v8268;

    // 0x14255a48f: shr r9, 0x20
    r9 = t219;

    // 0x14255a493: shr r9, cl
    r9 = t220;

    // 0x14255a4a0: xor rcx, rdi
    rcx = t221;

    // 0x14255a4a3: xor r9, r8
    r9 = t222;

    // 0x14255a4a6: imul r9, rsi
    r9 = t223;

    // 0x14255a4aa: xor r9, rdx
    r9 = t224;

    // 0x14255a4b7: xor r8, r9
    r8 = t225;

    // 0x14255a4ba: xor r10, rdx
    r10 = t226;

    // 0x14255a4ce: add rsi, r10
    rsi = t227;

    // 0x14255a4d3: or r8, rcx
    r8 = t228;

    // 0x14255a4d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6958;

    // 0x14255a4da: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6996;

    // 0x14255a4e9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7013;

    // 0x14255a4f0: mov r8, qword ptr [rbp - 0x98]
    r8 = v7040;

    // 0x14255a502: sete dil
    rdi = t229;

    // 0x14255a510: mov r9, r11
    r9 = v8150;

    // 0x14255a513: xor r9, r8
    r9 = t230;

    // 0x14255a516: imul r9, r8
    r9 = t231;

    // 0x14255a51a: mov rcx, r9
    rcx = v8422;

    // 0x14255a51d: shr rcx, 0x3c
    rcx = t232;

    // 0x14255a521: mov r10, r9
    r10 = v8422;

    // 0x14255a524: shr r10, 0x20
    r10 = t233;

    // 0x14255a528: shr r10, cl
    r10 = t234;

    // 0x14255a535: mov r12, qword ptr [rbp - 0x48]
    r12 = v6910;

    // 0x14255a53d: xor r10, r9
    r10 = t235;

    // 0x14255a540: imul r10, r8
    r10 = t236;

    // 0x14255a544: xor r10, rdx
    r10 = t237;

    // 0x14255a556: sete cl
    rcx = t238;

    // 0x14255a559: mov r9, rcx
    r9 = v8501;

    // 0x14255a566: mov r8, r11
    r8 = v8150;

    // 0x14255a569: xor r8, rax
    r8 = t239;

    // 0x14255a56c: imul r8, rax
    r8 = t240;

    // 0x14255a570: mov rcx, r8
    rcx = v8516;

    // 0x14255a573: shr rcx, 0x3c
    rcx = t241;

    // 0x14255a577: mov rdx, r8
    rdx = v8516;

    // 0x14255a57a: shr rdx, 0x20
    rdx = t242;

    // 0x14255a57e: shr rdx, cl
    rdx = t243;

    // 0x14255a581: and r9d, edi
    r9 = t244;

    // 0x14255a584: mov r10, r9
    r10 = v8546;

    // 0x14255a58b: xor rdx, r8
    rdx = t245;

    // 0x14255a58e: imul rdx, rax
    rdx = t246;

    // 0x14255a59c: mov rdi, r11
    rdi = v8150;

    // 0x14255a59f: xor rdi, rax
    rdi = t247;

    // 0x14255a5a2: imul rdi, rax
    rdi = t248;

    // 0x14255a5a6: mov rcx, rdi
    rcx = v8588;

    // 0x14255a5a9: shr rcx, 0x3c
    rcx = t249;

    // 0x14255a5ad: mov r8, rdi
    r8 = v8588;

    // 0x14255a5b0: shr r8, 0x20
    r8 = t250;

    // 0x14255a5b4: shr r8, cl
    r8 = t251;

    // 0x14255a5b7: xor r8, rdi
    r8 = t252;

    // 0x14255a5ba: imul r8, rax
    r8 = t253;

    // 0x14255a5be: xor r8, rdx
    r8 = t254;

    // 0x14255a5cb: xor rdi, r8
    rdi = t255;

    // 0x14255a5d8: mov r8, r11
    r8 = v8150;

    // 0x14255a5db: xor r8, rax
    r8 = t256;

    // 0x14255a5de: imul r8, rax
    r8 = t257;

    // 0x14255a5e2: mov rcx, r8
    rcx = v8655;

    // 0x14255a5e5: shr rcx, 0x3c
    rcx = t258;

    // 0x14255a5e9: mov r9, r8
    r9 = v8655;

    // 0x14255a5ec: shr r9, 0x20
    r9 = t259;

    // 0x14255a5f0: shr r9, cl
    r9 = t260;

    // 0x14255a5f3: xor r9, r8
    r9 = t261;

    // 0x14255a5f6: imul r9, rax
    r9 = t262;

    // 0x14255a5fa: imul rsi, r10
    rsi = t263;

    // 0x14255a5fe: mov r12, r14
    r12 = v7960;

    // 0x14255a60c: mov r14, r15
    r14 = v8053;

    // 0x14255a620: sub rax, rsi
    rax = t264;

    // 0x14255a623: imul rax, rcx
    rax = v8738;

    // 0x14255a627: xor r9, rdx
    r9 = t265;

    // 0x14255a636: xor r8, r9
    r8 = t266;

    // 0x14255a639: sete cl
    rcx = t267;

    // 0x14255a64c: mov r10, r11
    r10 = v8150;

    // 0x14255a64f: xor r10, r9
    r10 = t268;

    // 0x14255a652: imul r10, r9
    r10 = t269;

    // 0x14255a656: mov rcx, r10
    rcx = v8793;

    // 0x14255a659: shr rcx, 0x3c
    rcx = t270;

    // 0x14255a65d: mov r11, r10
    r11 = v8793;

    // 0x14255a660: shr r11, 0x20
    r11 = t271;

    // 0x14255a664: shr r11, cl
    r11 = t272;

    // 0x14255a667: xor r11, r10
    r11 = t273;

    // 0x14255a66a: imul r11, r9
    r11 = t274;

    // 0x14255a66e: xor r11, rdx
    r11 = t275;

    // 0x14255a67b: xor rcx, r11
    rcx = t276;

    // 0x14255a67e: or rcx, rdi
    rcx = t277;

    // 0x14255a68a: or r8, rcx
    r8 = t278;

    // 0x14255a68d: setne dl
    rdx = t279;

    // 0x14255a690: and edx, dword ptr [rbp - 0x88]
    rdx = t280;

    // 0x14255a6a0: mov r9, qword ptr [rbp - 0x30]
    r9 = v5964;

    // 0x14255a6a4: xor r9, rdi
    r9 = v8891;

    // 0x14255a6ab: mov rcx, r9
    rcx = v8902;

    // 0x14255a6b2: mov r8, r9
    r8 = v8902;

    // 0x14255a6bc: mov rcx, r15
    rcx = v8053;

    // 0x14255a6c2: and ecx, edx
    rcx = t281;

    // 0x14255a6d3: add rax, rsi
    rax = t282;

    // 0x14255a6d6: sub r8, rax
    r8 = t283;

    // 0x14255a6e3: add r14, r8
    r14 = t284;

    // 0x14255a6e6: imul r14, rcx
    r14 = t285;

    // 0x14255a6ea: add r14, rax
    r14 = t286;

    // 0x14255a6f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v7562;

    // 0x14255a6fb: mov rsi, r9
    rsi = v9017;

    // 0x14255a6fe: xor rsi, rdx
    rsi = t287;

    // 0x14255a701: imul rsi, rdx
    rsi = t288;

    // 0x14255a705: mov rcx, rsi
    rcx = v9028;

    // 0x14255a708: shr rcx, 0x3c
    rcx = t289;

    // 0x14255a70c: mov rax, rsi
    rax = v9028;

    // 0x14255a70f: shr rax, 0x20
    rax = t290;

    // 0x14255a713: shr rax, cl
    rax = t291;

    // 0x14255a716: xor rax, rsi
    rax = t292;

    // 0x14255a723: mov r8, r9
    r8 = v9017;

    // 0x14255a726: xor r8, rdi
    r8 = t293;

    // 0x14255a729: imul r8, rdi
    r8 = t294;

    // 0x14255a72d: mov rcx, r8
    rcx = v9075;

    // 0x14255a730: shr rcx, 0x3c
    rcx = t295;

    // 0x14255a734: mov rsi, r8
    rsi = v9075;

    // 0x14255a737: shr rsi, 0x20
    rsi = t296;

    // 0x14255a73b: shr rsi, cl
    rsi = t297;

    // 0x14255a73e: imul rax, rdx
    rax = t298;

    // 0x14255a742: xor rsi, r8
    rsi = t299;

    // 0x14255a745: imul rsi, rdi
    rsi = t300;

    // 0x14255a749: xor rsi, rax
    rsi = t301;

    // 0x14255a756: mov rdi, r9
    rdi = v9017;

    // 0x14255a759: xor rdi, rdx
    rdi = t302;

    // 0x14255a75c: imul rdi, rdx
    rdi = t303;

    // 0x14255a760: mov rcx, rdi
    rcx = v9137;

    // 0x14255a763: shr rcx, 0x3c
    rcx = t304;

    // 0x14255a767: mov r8, rdi
    r8 = v9137;

    // 0x14255a76a: shr r8, 0x20
    r8 = t305;

    // 0x14255a76e: shr r8, cl
    r8 = t306;

    // 0x14255a77b: xor rcx, rsi
    rcx = t307;

    // 0x14255a77e: xor r8, rdi
    r8 = t308;

    // 0x14255a781: imul r8, rdx
    r8 = t309;

    // 0x14255a785: xor r8, rax
    r8 = t310;

    // 0x14255a792: xor r15, r8
    r15 = t311;

    // 0x14255a798: mov rsi, rbx
    rsi = v8079;

    // 0x14255a7a8: sub r11, r14
    r11 = t312;

    // 0x14255a7b2: imul r11, rdx
    r11 = v9215;

    // 0x14255a7b6: or r15, rcx
    r15 = t313;

    // 0x14255a7b9: sete dl
    rdx = t314;

    // 0x14255a7bc: and dl, sil
    rdx = t315;

    // 0x14255a7c9: mov rdi, r9
    rdi = v9017;

    // 0x14255a7cc: mov r10, r9
    r10 = v9017;

    // 0x14255a7cf: xor rdi, rsi
    rdi = t316;

    // 0x14255a7d2: imul rdi, rsi
    rdi = t317;

    // 0x14255a7d6: mov rcx, rdi
    rcx = v9269;

    // 0x14255a7d9: shr rcx, 0x3c
    rcx = t318;

    // 0x14255a7dd: mov r8, rdi
    r8 = v9269;

    // 0x14255a7e0: shr r8, 0x20
    r8 = t319;

    // 0x14255a7e4: shr r8, cl
    r8 = t320;

    // 0x14255a7e7: xor r8, rdi
    r8 = t321;

    // 0x14255a7ea: imul r8, rsi
    r8 = t322;

    // 0x14255a7ee: xor r8, rax
    r8 = t323;

    // 0x14255a7fd: xor rsi, r8
    rsi = t324;

    // 0x14255a804: sete cl
    rcx = t325;

    // 0x14255a807: mov r9, rcx
    r9 = v9343;

    // 0x14255a814: mov rdi, r10
    rdi = v9260;

    // 0x14255a817: xor rdi, rsi
    rdi = t326;

    // 0x14255a81a: imul rdi, rsi
    rdi = t327;

    // 0x14255a81e: mov rcx, rdi
    rcx = v9358;

    // 0x14255a821: shr rcx, 0x3c
    rcx = t328;

    // 0x14255a825: mov r8, rdi
    r8 = v9358;

    // 0x14255a828: shr r8, 0x20
    r8 = t329;

    // 0x14255a82c: shr r8, cl
    r8 = t330;

    // 0x14255a82f: movzx ecx, dl
    rcx = t331;

    // 0x14255a832: and r9d, ecx
    r9 = t332;

    // 0x14255a835: mov rbx, r9
    rbx = v9392;

    // 0x14255a83c: xor r8, rdi
    r8 = t333;

    // 0x14255a83f: imul r8, rsi
    r8 = t334;

    // 0x14255a843: xor r8, rax
    r8 = t335;

    // 0x14255a846: sub r8, r14
    r8 = t336;

    // 0x14255a849: sub r8, r11
    r8 = t337;

    // 0x14255a856: add rax, r8
    rax = t338;

    // 0x14255a863: mov r13, qword ptr [rbp - 0x60]
    r13 = v5844;

    // 0x14255a867: mov rdi, r13
    rdi = v9458;

    // 0x14255a86a: xor rdi, rsi
    rdi = v9456;

    // 0x14255a871: mov rcx, rdi
    rcx = v9469;

    // 0x14255a878: mov rdx, rdi
    rdx = v9469;

    // 0x14255a88c: mov r9, r13
    r9 = v9458;

    // 0x14255a88f: xor r9, r8
    r9 = v9498;

    // 0x14255a896: mov rcx, r9
    rcx = v9509;

    // 0x14255a89d: mov r10, r9
    r10 = v9509;

    // 0x14255a8cf: mov rdi, r13
    rdi = v9458;

    // 0x14255a8d2: xor rdi, rsi
    rdi = v9576;

    // 0x14255a8d9: mov rcx, rdi
    rcx = v9587;

    // 0x14255a8e0: mov r9, rdi
    r9 = v9587;

    // 0x14255a901: imul rax, rbx
    rax = t339;

    // 0x14255a905: mov r9, qword ptr [rbp - 0x90]
    r9 = v6630;

    // 0x14255a912: lea rsi, [r11 + rax]
    rsi = t340;

    // 0x14255a916: add rsi, r14
    rsi = t341;

    // 0x14255a923: sub rdi, rsi
    rdi = t342;

    // 0x14255a945: mov r9, r13
    r9 = v9458;

    // 0x14255a948: xor r9, r8
    r9 = v9711;

    // 0x14255a94f: mov rcx, r9
    rcx = v9722;

    // 0x14255a956: mov r10, r9
    r10 = v9722;

    // 0x14255a97e: mov r10, r8
    r10 = v9786;

    // 0x14255a98b: mov r9, r13
    r9 = v9458;

    // 0x14255a98e: xor r9, r8
    r9 = v9790;

    // 0x14255a995: mov rcx, r9
    rcx = v9801;

    // 0x14255a99c: mov r13, r9
    r13 = v9801;

    // 0x14255a9a3: shr r13, cl
    r13 = v9816;

    // 0x14255a9bd: mov rcx, r13
    rcx = v9850;

    // 0x14255a9c0: sub rcx, r14
    rcx = t343;

    // 0x14255a9c3: sub rcx, r11
    rcx = t344;

    // 0x14255a9c6: sub rcx, rax
    rcx = t345;

    // 0x14255a9c9: sub rcx, rdi
    rcx = v9886;

    // 0x14255a9d6: add rax, rcx
    rax = t346;

    // 0x14255a9d9: add rsi, qword ptr [rbp - 0x50]
    rsi = t347;

    // 0x14255a9dd: add rsi, rdi
    rsi = v9912;

    // 0x14255a9ea: add rcx, rsi
    rcx = t348;

    // 0x14255a9f1: mov rbx, r10
    rbx = v9832;

    // 0x14255a9fb: add rcx, rax
    rcx = v9930;

    // 0x14255aa19: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6468;

    // 0x14255aa3d: mov r11, qword ptr [rbp - 0x80]
    r11 = v8379;

    // 0x14255aa41: mov rsi, r11
    rsi = v10026;

    // 0x14255aa47: imul rdx, qword ptr [rbp - 0x40]
    rdx = t349;

    // 0x14255aa56: sub rcx, rdx
    rcx = t350;

    // 0x14255aa5c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7495;

    // 0x14255aa63: sub r10, rax
    r10 = t351;

    // 0x14255aa66: add r10, rcx
    r10 = t352;

    // 0x14255aa69: mov rdi, rcx
    rdi = v10043;

    // 0x14255aa6c: sub rdi, rax
    rdi = t353;

    // 0x14255aa6f: add rsi, rdi
    rsi = v10079;

    // 0x14255aa72: imul rsi, qword ptr [rbp - 0x48]
    rsi = v10087;

    // 0x14255aa87: sub rcx, rdx
    rcx = t354;

    // 0x14255aa8a: sub rcx, rsi
    rcx = t355;

    // 0x14255aa97: add r8, rcx
    r8 = t356;

    // 0x14255aa9a: mov rcx, r12
    rcx = v8699;

    // 0x14255aaa3: mov r9, r11
    r9 = v10026;

    // 0x14255aaa9: add r9, rdi
    r9 = v10079;

    // 0x14255aaac: add rax, rdx
    rax = t357;

    // 0x14255aaaf: sub r9, rsi
    r9 = t358;

    // 0x14255aab2: sub r10, rsi
    r10 = t359;

    // 0x14255aab5: add rax, rsi
    rax = t360;

    // 0x14255aab8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8941;

    // 0x14255aabc: imul r8, rdi
    r8 = t361;

    // 0x14255aac0: sub r9, r8
    r9 = t362;

    // 0x14255aac3: sub r10, r8
    r10 = t363;

    // 0x14255aac6: add rax, r8
    rax = t364;

    // 0x14255aac9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9392;

    // 0x14255aacd: or rcx, qword ptr [rbp - 0x38]
    rcx = t365;

    // 0x14255aad8: imul r9, rcx
    r9 = t366;

    // 0x14255aadc: sub r10, r9
    r10 = t367;

    // 0x14255aadf: add rax, r9
    rax = t368;

    // 0x14255aaec: add rcx, rax
    rcx = t369;

    // 0x14255aaef: mov rax, rbx
    rax = v9942;

    // 0x14255aaf2: or rax, qword ptr [rbp - 0x30]
    rax = v9678;

    // 0x14255aafa: mov r9, rax
    r9 = v10290;

    // 0x14255aafd: add rcx, r10
    rcx = v10280;

    // 0x14255ab04: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7508;

    // 0x14255ab0b: mov r8, qword ptr [rbp - 0x18]
    r8 = v7562;

    // 0x14255ab0f: sub rsi, r8
    rsi = t370;

    // 0x14255ab1d: mov dl, byte ptr [rbp - 0xd8]
    rdx = t371;

    // 0x14255ab29: setne cl
    rcx = t372;

    // 0x14255ab2c: or cl, dl
    rcx = t372;

    // 0x14255ab2e: and cl, al
    rcx = t373;

    // 0x14255ab30: mov r13, r10
    r13 = v10338;

    // 0x14255ab33: or r13, qword ptr [rbp - 0x100]
    r13 = v6372;

    // 0x14255ab3a: or r13, rdi
    r13 = v10208;

    // 0x14255ab41: movzx eax, cl
    rax = t374;

    // 0x14255ab4b: and r13d, eax
    r13 = t375;

    // 0x14255ab52: or r13, r9
    r13 = v10429;

    // 0x14255ab55: imul r13, rsi
    r13 = t376;

    // 0x14255ab59: add r13, r8
    r13 = t377;

    // 0x14255ab66: mov rax, qword ptr [rbp - 0x28]
    rax = v7521;

    // 0x14255ab6a: imul rcx, rax
    rcx = t378;

    // 0x14255ab72: add rcx, rax
    rcx = v10468;

    // 0x14255ab83: mov rax, qword ptr [rbp - 0xd0]
    rax = v6851;

    // 0x14255ab92: add rcx, rax
    rcx = v10499;

    // 0x14255ab99: mov rdi, r11
    rdi = v10026;

    // 0x14255ab9e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7549;

    // 0x14255aba5: or eax, ecx
    rax = t379;

    // 0x14255aba7: lea r10d, [r11 + rcx]
    r10 = t380;

    // 0x14255abab: mov esi, r10d
    rsi = t380;

    // 0x14255abb6: mov edx, ecx
    rdx = t381;

    // 0x14255abb8: and edx, eax
    rdx = t382;

    // 0x14255abc4: and esi, eax
    rsi = t383;

    // 0x14255abc6: mov ebx, esi
    rbx = t383;

    // 0x14255abcb: mov r9, rcx
    r9 = v10532;

    // 0x14255abce: shr r9, 0x1f
    r9 = t384;

    // 0x14255abd2: mov esi, r9d
    rsi = t385;

    // 0x14255abd5: and esi, eax
    rsi = t386;

    // 0x14255abe2: mov r12, r11
    r12 = v10026;

    // 0x14255abf7: or esi, r9d
    rsi = t387;

    // 0x14255abfa: lea r8d, [r12 + r9]
    r8 = t388;

    // 0x14255abfe: mov r15d, r8d
    r15 = t388;

    // 0x14255ac06: mov r14d, ebx
    r14 = t383;

    // 0x14255ac16: seta bl
    rbx = t389;

    // 0x14255ac1d: mov rdx, rcx
    rdx = v10532;

    // 0x14255ac20: shr rdx, 0x3e
    rdx = t390;

    // 0x14255ac24: lea r14d, [rdi + rdx]
    r14 = t391;

    // 0x14255ac28: or dil, dl
    rdi = t392;

    // 0x14255ac2b: sub r14b, dil
    r14 = t393;

    // 0x14255ac2e: sub r15d, ebx
    r15 = t394;

    // 0x14255ac31: lea edi, [r15 + rax]
    rdi = t394;

    // 0x14255ac35: mov edx, edi
    rdx = t394;

    // 0x14255ac3d: and edx, r11d
    rdx = t395;

    // 0x14255ac40: shl rdi, 0x1f
    rdi = t396;

    // 0x14255ac44: or rdi, r10
    rdi = v10778;

    // 0x14255ac47: lea ecx, [rax + r8]
    rcx = t388;

    // 0x14255ac4b: and ecx, r11d
    rcx = t397;

    // 0x14255ac71: seta cl
    rcx = t398;

    // 0x14255ac74: add esi, ebx
    rsi = t399;

    // 0x14255ac76: neg esi
    rsi = t400;

    // 0x14255ac7e: sete dl
    rdx = t401;

    // 0x14255ac81: and bl, dl
    rbx = t402;

    // 0x14255ac83: or cl, bl
    rcx = t403;

    // 0x14255ac85: sub al, cl
    rax = t404;

    // 0x14255ac87: movzx ecx, al
    rcx = t405;

    // 0x14255ac8a: shl rcx, 0x3e
    rcx = t406;

    // 0x14255ac98: and rdi, rax
    rdi = t407;

    // 0x14255ac9b: or rdi, rcx
    rdi = t408;

    // 0x14255ac9e: mov r11, qword ptr [rbp - 0x110]
    r11 = v7534;

    // 0x14255aca5: sub r11, rdi
    r11 = t409;

    // 0x14255aca8: mov rcx, qword ptr [rbp - 8]
    rcx = v10395;

    // 0x14255acac: imul rcx, r11
    rcx = t410;

    // 0x14255acb6: mov edx, dword ptr [rbp - 0x10]
    rdx = t383;

    // 0x14255acbf: seta cl
    rcx = t411;

    // 0x14255acc2: add r15d, ecx
    r15 = t412;

    // 0x14255acc5: mov edx, r15d
    rdx = t412;

    // 0x14255acc8: shl r15, 0x1f
    r15 = t413;

    // 0x14255accc: or r15, r10
    r15 = v10994;

    // 0x14255acd4: and edx, esi
    rdx = t414;

    // 0x14255acd6: add r8d, ecx
    r8 = t415;

    // 0x14255acd9: and r8d, esi
    r8 = t416;

    // 0x14255ace3: seta sil
    rsi = t417;

    // 0x14255ace7: add r9d, ecx
    r9 = t418;

    // 0x14255acf1: sete r9b
    r9 = t419;

    // 0x14255acf5: and cl, r9b
    rcx = t420;

    // 0x14255acf8: or cl, sil
    rcx = t421;

    // 0x14255acfb: add cl, r14b
    rcx = t421;

    // 0x14255ad01: mov r12, qword ptr [rbp - 0x118]
    r12 = v5272;

    // 0x14255ad08: mov r14, qword ptr [rbp - 0x78]
    r14 = v9955;

    // 0x14255ad10: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10303;

    // 0x14255ad1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10478;

    // 0x14255ad2a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10509;

    // 0x14255ad36: seta dl
    rdx = t422;

    // 0x14255ad39: or dl, bl
    rdx = t423;

    // 0x14255ad3b: and r15, rax
    r15 = t424;

    // 0x14255ad3e: sub cl, dl
    rcx = t425;

    // 0x14255ad40: movzx eax, cl
    rax = t426;

    // 0x14255ad43: shl rax, 0x3e
    rax = t427;

    // 0x14255ad47: or r15, rax
    r15 = t428;

    // 0x14255ad4a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10415;

    // 0x14255ad51: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10301;

    // 0x14255ad55: or rcx, rsi
    rcx = v11200;

    // 0x14255ad58: mov rax, qword ptr [rbp - 0xf8]
    rax = v7549;

    // 0x14255ad5f: sub rax, r15
    rax = t429;

    // 0x14255ad62: imul rax, rcx
    rax = t430;

    // 0x14255ad66: add rax, r15
    rax = t431;

    // 0x14255ad69: mov r8, rax
    r8 = v11225;

    // 0x14255ad6c: sub r15, rdi
    r15 = t432;

    // 0x14255ad6f: mov rdx, qword ptr [rbp - 8]
    rdx = v10949;

    // 0x14255ad73: lea rax, [rdx + rdi]
    rax = t433;

    // 0x14255ad77: sub r15, rdx
    r15 = t434;

    // 0x14255ad7a: mov rcx, r11
    rcx = v10939;

    // 0x14255ad7d: sub rcx, rdx
    rcx = t435;

    // 0x14255ad80: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10240;

    // 0x14255ad87: imul r15, r11
    r15 = t436;

    // 0x14255ad8b: add rax, r15
    rax = t437;

    // 0x14255ad8e: sub rcx, r15
    rcx = t438;

    // 0x14255ad91: mov r15, rsi
    r15 = v11202;

    // 0x14255ad98: add rcx, rax
    rcx = v11271;

    // 0x14255ada3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8718;

    // 0x14255ada7: mov rax, qword ptr [rbp - 0x38]
    rax = v9223;

    // 0x14255adab: or rax, rdi
    rax = v11314;

    // 0x14255adae: or rax, rsi
    rax = v11316;

    // 0x14255adb1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9392;

    // 0x14255adb5: mov r13, qword ptr [rbp - 0x58]
    r13 = v8941;

    // 0x14255adb9: or rcx, r13
    rcx = t439;

    // 0x14255adbc: or rcx, rax
    rcx = t440;

    // 0x14255adbf: mov r10, rcx
    r10 = v11341;

    // 0x14255adc2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7940;

    // 0x14255adc9: mov rax, rdx
    rax = v11350;

    // 0x14255adcc: mov r9, qword ptr [rbp - 0x40]
    r9 = v8546;

    // 0x14255add0: imul rax, r9
    rax = t441;

    // 0x14255adde: imul rcx, rax
    rcx = t442;

    // 0x14255ade2: add rcx, rdx
    rcx = t443;

    // 0x14255ade5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5844;

    // 0x14255adf6: imul rdx, rax
    rdx = t444;

    // 0x14255adfa: add rdx, rsi
    rdx = t445;

    // 0x14255adfd: imul rdx, r10
    rdx = t446;

    // 0x14255ae01: add rdx, rcx
    rdx = t447;

    // 0x14255ae14: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5857;

    // 0x14255ae1b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8396;

    // 0x14255ae22: sub rsi, rcx
    rsi = t448;

    // 0x14255ae2f: sete al
    rax = t449;

    // 0x14255ae32: mov ebx, dword ptr [rbp - 0xa8]
    rbx = t450;

    // 0x14255ae38: and ebx, eax
    rbx = t451;

    // 0x14255ae4e: or eax, ebx
    rax = t451;

    // 0x14255ae50: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6154;

    // 0x14255ae57: or edx, eax
    rdx = t451;

    // 0x14255ae59: and edx, edi
    rdx = t452;

    // 0x14255ae5b: or rdx, r11
    rdx = t453;

    // 0x14255ae5e: imul rdx, rsi
    rdx = t454;

    // 0x14255ae62: mov rax, rcx
    rax = v11432;

    // 0x14255ae65: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7575;

    // 0x14255ae6c: sub rcx, rax
    rcx = t455;

    // 0x14255ae6f: add rax, rdx
    rax = t456;

    // 0x14255ae72: sub rcx, rdx
    rcx = t457;

    // 0x14255ae79: add rcx, rax
    rcx = v11537;

    // 0x14255ae8e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8333;

    // 0x14255ae95: sub rax, rdx
    rax = t458;

    // 0x14255ae9d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9850;

    // 0x14255aea4: sub rcx, rdx
    rcx = t459;

    // 0x14255aea7: sub rcx, rax
    rcx = v11594;

    // 0x14255aeaa: mov rsi, rcx
    rsi = v11602;

    // 0x14255aeb7: add rcx, rsi
    rcx = t460;

    // 0x14255aec2: add rdx, qword ptr [rbp - 0x50]
    rdx = t461;

    // 0x14255aec6: add rdx, rax
    rdx = v11626;

    // 0x14255aed3: add rax, rdx
    rax = t462;

    // 0x14255aed6: add rax, rcx
    rax = v11644;

    // 0x14255aeeb: imul rax, r9
    rax = t463;

    // 0x14255aef9: imul rdx, r9
    rdx = t464;

    // 0x14255af07: add rcx, rdx
    rcx = t465;

    // 0x14255af0a: imul rcx, rdi
    rcx = v11685;

    // 0x14255af0e: sub rdx, rcx
    rdx = t466;

    // 0x14255af1b: add rsi, rdx
    rsi = t467;

    // 0x14255af1e: imul rsi, r13
    rsi = t468;

    // 0x14255af22: sub rdx, rsi
    rdx = t469;

    // 0x14255af2f: add rdi, rdx
    rdi = t470;

    // 0x14255af32: imul rdi, r11
    rdi = t471;

    // 0x14255af36: sub rdx, rdi
    rdx = t472;

    // 0x14255af43: add r8, rdx
    r8 = t473;

    // 0x14255af4a: add rax, qword ptr [rbp - 0xe0]
    rax = t474;

    // 0x14255af51: add rax, rcx
    rax = t475;

    // 0x14255af54: add rax, rsi
    rax = t476;

    // 0x14255af57: add rax, rdi
    rax = t477;

    // 0x14255af5a: add rax, r8
    rax = v11787;

    // 0x14255af67: add rcx, rax
    rcx = t478;

    // 0x14255af6a: add rcx, r14
    rcx = t479;

    // 0x14255af74: pop rbp
    rbp = v5817;

    // 0x1403c3352: mov rsp, r12
    rsp = v11093;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11108;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10458;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11132;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11293;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11402;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5511;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11233;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11557;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11853;

    // 0x14014ff7b: mov rax, rcx
    rax = v11847;

    // 0x14014ff88: mov r10, rsi
    r10 = v11981;

    // 0x14014ff8b: imul r10, r8
    r10 = t480;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11989;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t481;

    // 0x14014ff96: mov rcx, r10
    rcx = v11989;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t482;

    // 0x14014ff9d: shr rbx, cl
    rbx = t483;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11903;

    // 0x14014ffa3: xor rbx, r10
    rbx = t484;

    // 0x14014ffa6: imul rbx, r8
    rbx = t485;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t486;

    // 0x14014ffad: shl rax, 0x30
    rax = t487;

    // 0x14014ffb1: or rax, r9
    rax = t488;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t489;

    // 0x14014ffc9: neg rcx
    rcx = t490;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t491;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t492;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t493;

    // 0x14014fff8: imul rdx, rbx
    rdx = t494;

    // 0x140150003: sub r9, rdx
    r9 = t495;

    // 0x140150006: mov rdx, rax
    rdx = v12045;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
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
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t510;
    *(uint8_t*)0x7fff001fee96 = t511;
    *(uint8_t*)0x7fff001fee95 = t512;
    *(uint8_t*)0x7fff001fee94 = t513;
    *(uint8_t*)0x7fff001fee93 = t514;
    *(uint8_t*)0x7fff001fee92 = t515;
    *(uint8_t*)0x7fff001fee91 = t516;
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
    *(uint8_t*)0x7fff001feecf = t517;
    *(uint8_t*)0x7fff001feece = t518;
    *(uint8_t*)0x7fff001feecd = t519;
    *(uint8_t*)0x7fff001feecc = t520;
    *(uint8_t*)0x7fff001feecb = t521;
    *(uint8_t*)0x7fff001feeca = t522;
    *(uint8_t*)0x7fff001feec9 = t523;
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
    *(uint8_t*)0x7fff001fee27 = t524;
    *(uint8_t*)0x7fff001fee26 = t525;
    *(uint8_t*)0x7fff001fee25 = t526;
    *(uint8_t*)0x7fff001fee24 = t527;
    *(uint8_t*)0x7fff001fee23 = t528;
    *(uint8_t*)0x7fff001fee22 = t529;
    *(uint8_t*)0x7fff001fee21 = t530;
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
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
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
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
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
    *(uint8_t*)0x7fff001fef97 = t559;
    *(uint8_t*)0x7fff001fef96 = t560;
    *(uint8_t*)0x7fff001fef95 = t561;
    *(uint8_t*)0x7fff001fef94 = t562;
    *(uint8_t*)0x7fff001fef93 = t563;
    *(uint8_t*)0x7fff001fef92 = t564;
    *(uint8_t*)0x7fff001fef91 = t565;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t566;
    *(uint8_t*)0x7fff001fef9e = t567;
    *(uint8_t*)0x7fff001fef9d = t568;
    *(uint8_t*)0x7fff001fef9c = t569;
    *(uint8_t*)0x7fff001fef9b = t570;
    *(uint8_t*)0x7fff001fef9a = t571;
    *(uint8_t*)0x7fff001fef99 = t572;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x14047356a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14206e75d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14206e76b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14206e780: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140eb627c: push rbp
    *(uint8_t*)0x7fff001fee37 = t552;
    *(uint8_t*)0x7fff001fee36 = t553;
    *(uint8_t*)0x7fff001fee35 = t554;
    *(uint8_t*)0x7fff001fee34 = t555;
    *(uint8_t*)0x7fff001fee33 = t556;
    *(uint8_t*)0x7fff001fee32 = t557;
    *(uint8_t*)0x7fff001fee31 = t558;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140eb62a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe8e4965d90097321;

    // 0x140eb62bc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe8e4965d90097322;

    // 0x140eb62c3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x140eb62f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x140eb6390: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb6398: cmp r9, rcx
    *(bytes<0>*)<sym> = v3063;

    // 0x140eb63e0: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3196;

    // 0x140eb64e3: cmp r10, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x140eb64ee: and eax, edi
    *(bytes<0>*)<sym> = t581;

    // 0x140eb6501: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2743d1d7a8648292;

    // 0x140eb65af: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t582;
    *(uint8_t*)0x7fff001fed86 = t583;
    *(uint8_t*)0x7fff001fed85 = t584;
    *(uint8_t*)0x7fff001fed84 = t585;
    *(uint8_t*)0x7fff001fed83 = t586;
    *(uint8_t*)0x7fff001fed82 = t587;
    *(uint8_t*)0x7fff001fed81 = t588;
    *(uint64_t*)0x7fff001fed80 = v3608;

    // 0x140eb65fe: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3829;

    // 0x140eb6605: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140eb6649: and ebx, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x140eb664c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t590;
    *(uint8_t*)0x7fff001fedfe = t591;
    *(uint8_t*)0x7fff001fedfd = t592;
    *(uint8_t*)0x7fff001fedfc = t593;
    *(uint8_t*)0x7fff001fedfb = t594;
    *(uint8_t*)0x7fff001fedfa = t595;
    *(uint8_t*)0x7fff001fedf9 = t596;
    *(uint64_t*)0x7fff001fedf8 = v3929;

    // 0x140eb665a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t597;
    *(uint8_t*)0x7fff001fed76 = t598;
    *(uint8_t*)0x7fff001fed75 = t599;
    *(uint8_t*)0x7fff001fed74 = t600;
    *(uint8_t*)0x7fff001fed73 = t601;
    *(uint8_t*)0x7fff001fed72 = t602;
    *(uint8_t*)0x7fff001fed71 = t603;
    *(uint64_t*)0x7fff001fed70 = v3958;

    // 0x140eb6687: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbb4dfa3580e361a;

    // 0x140eb673d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4229;

    // 0x140eb6768: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x140eb678b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4320;

    // 0x140eb6793: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t604;
    *(uint8_t*)0x7fff001fedb6 = t605;
    *(uint8_t*)0x7fff001fedb5 = t606;
    *(uint8_t*)0x7fff001fedb4 = t607;
    *(uint8_t*)0x7fff001fedb3 = t608;
    *(uint8_t*)0x7fff001fedb2 = t609;
    *(uint8_t*)0x7fff001fedb1 = t610;
    *(uint64_t*)0x7fff001fedb0 = v4333;

    // 0x140eb679b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4346;

    // 0x140eb67ad: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4361;

    // 0x140eb67bb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t611;
    *(uint8_t*)0x7fff001fed9e = t612;
    *(uint8_t*)0x7fff001fed9d = t613;
    *(uint8_t*)0x7fff001fed9c = t614;
    *(uint8_t*)0x7fff001fed9b = t615;
    *(uint8_t*)0x7fff001fed9a = t616;
    *(uint8_t*)0x7fff001fed99 = t617;
    *(uint64_t*)0x7fff001fed98 = v4374;

    // 0x140eb67c9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t618;
    *(uint8_t*)0x7fff001fed96 = t619;
    *(uint8_t*)0x7fff001fed95 = t620;
    *(uint8_t*)0x7fff001fed94 = t621;
    *(uint8_t*)0x7fff001fed93 = t622;
    *(uint8_t*)0x7fff001fed92 = t623;
    *(uint8_t*)0x7fff001fed91 = t624;
    *(uint64_t*)0x7fff001fed90 = v4387;

    // 0x140eb67d7: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4400;

    // 0x140eb67e9: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fed68 = v3203;

    // 0x140eb6803: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe6e7762aff7d2429;

    // 0x140eb6816: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4469;

    // 0x140eb6849: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x140eb6856: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t625;
    *(uint8_t*)0x7fff001fee26 = t626;
    *(uint8_t*)0x7fff001fee25 = t627;
    *(uint8_t*)0x7fff001fee24 = t628;
    *(uint8_t*)0x7fff001fee23 = t629;
    *(uint8_t*)0x7fff001fee22 = t630;
    *(uint8_t*)0x7fff001fee21 = t631;
    *(uint64_t*)0x7fff001fee20 = v4256;

    // 0x140eb696f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4897;

    // 0x140eb69c5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5001;

    // 0x140eb69f8: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5057;

    // 0x140eb6a2f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4977;

    // 0x140eb6a3d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t632;
    *(uint8_t*)0x7fff001fee26 = t633;
    *(uint8_t*)0x7fff001fee25 = t634;
    *(uint8_t*)0x7fff001fee24 = t635;
    *(uint8_t*)0x7fff001fee23 = t636;
    *(uint8_t*)0x7fff001fee22 = t637;
    *(uint8_t*)0x7fff001fee21 = t638;
    *(uint64_t*)0x7fff001fee20 = v5169;

    // 0x140eb6a5e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5203;

    // 0x140eb6a90: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t639;
    *(uint8_t*)0x7fff001fee46 = t640;
    *(uint8_t*)0x7fff001fee45 = t641;
    *(uint8_t*)0x7fff001fee44 = t642;
    *(uint8_t*)0x7fff001fee43 = t643;
    *(uint8_t*)0x7fff001fee42 = t644;
    *(uint8_t*)0x7fff001fee41 = t645;
    *(uint64_t*)0x7fff001fee40 = v5177;

    // 0x140eb6a94: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t646;
    *(uint8_t*)0x7fff001fee4e = t647;
    *(uint8_t*)0x7fff001fee4d = t648;
    *(uint8_t*)0x7fff001fee4c = t649;
    *(uint8_t*)0x7fff001fee4b = t650;
    *(uint8_t*)0x7fff001fee4a = t651;
    *(uint8_t*)0x7fff001fee49 = t652;
    *(uint64_t*)0x7fff001fee48 = v5264;

    // 0x140eb6ac1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t653;
    *(uint8_t*)0x7fff001fee76 = t654;
    *(uint8_t*)0x7fff001fee75 = t655;
    *(uint8_t*)0x7fff001fee74 = t656;
    *(uint8_t*)0x7fff001fee73 = t657;
    *(uint8_t*)0x7fff001fee72 = t658;
    *(uint8_t*)0x7fff001fee71 = t659;
    *(uint64_t*)0x7fff001fee70 = v5330;

    // 0x140eb6adb: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5365;

    // 0x140eb6b70: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t660;
    *(uint8_t*)0x7fff001fef46 = t661;
    *(uint8_t*)0x7fff001fef45 = t662;
    *(uint8_t*)0x7fff001fef44 = t663;
    *(uint8_t*)0x7fff001fef43 = t664;
    *(uint8_t*)0x7fff001fef42 = t665;
    *(uint8_t*)0x7fff001fef41 = t666;
    *(uint64_t*)0x7fff001fef40 = v5511;

    // 0x140eb6ba7: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v5566;

    // 0x140eb6be9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5649;

    // 0x140eb6c25: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v5704;

    // 0x142559cdd: push rbp
    *(uint8_t*)0x7fff001fee37 = t681;
    *(uint8_t*)0x7fff001fee36 = t682;
    *(uint8_t*)0x7fff001fee35 = t683;
    *(uint8_t*)0x7fff001fee34 = t684;
    *(uint8_t*)0x7fff001fee33 = t685;
    *(uint8_t*)0x7fff001fee32 = t686;
    *(uint8_t*)0x7fff001fee31 = t687;
    *(uint64_t*)0x7fff001fee30 = v5817;

    // 0x142559cf0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5844;

    // 0x142559d1e: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t688;
    *(uint8_t*)0x7fff001fed0e = t689;
    *(uint8_t*)0x7fff001fed0d = t690;
    *(uint8_t*)0x7fff001fed0c = t691;
    *(uint8_t*)0x7fff001fed0b = t692;
    *(uint8_t*)0x7fff001fed0a = t693;
    *(uint8_t*)0x7fff001fed09 = t694;
    *(uint64_t*)0x7fff001fed08 = v5857;

    // 0x142559dab: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142559db2: mov dword ptr [rbp - 0xec], esi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x142559dc8: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5964;

    // 0x142559dee: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6020;

    // 0x142559dfe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142559e05: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6154;

    // 0x142559e19: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x142559e5a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142559e60: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142559e6e: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x142559e87: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x35e26731138dc9d;

    // 0x142559e9d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x35e26731138dc9e;

    // 0x142559eb2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x99dc698aff75c07e;

    // 0x142559ec7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x99dc698aff75c07d;

    // 0x142559ed0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6372;

    // 0x142559efa: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t695;
    *(uint8_t*)0x7fff001fed6e = t696;
    *(uint8_t*)0x7fff001fed6d = t697;
    *(uint8_t*)0x7fff001fed6c = t698;
    *(uint8_t*)0x7fff001fed6b = t699;
    *(uint8_t*)0x7fff001fed6a = t700;
    *(uint8_t*)0x7fff001fed69 = t701;
    *(uint64_t*)0x7fff001fed68 = v6440;

    // 0x142559f16: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v6468;

    // 0x142559f50: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v6295;

    // 0x142559f92: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf9cd29dcabd21316;

    // 0x142559fdd: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6351;

    // 0x142559ff5: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v6392;

    // 0x14255a00a: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v6370;

    // 0x14255a054: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v6851;

    // 0x14255a07b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6910;

    // 0x14255a09f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6958;

    // 0x14255a0a6: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6630;

    // 0x14255a0b1: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6996;

    // 0x14255a0c2: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7013;

    // 0x14255a0d0: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7040;

    // 0x14255a0ec: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7068;

    // 0x14255a111: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v7114;

    // 0x14255a15a: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a164: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a16e: mov dword ptr [rbp - 8], r10d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14255a1a4: mov dword ptr [rbp - 0x68], r15d
    *(uint32_t*)0x7fff001fedc8 = 0x2db14;

    // 0x14255a1ab: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a1b4: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a1fc: cmp qword ptr [rbp - 0x50], rdx
    *(bytes<0>*)<sym> = v7068;

    // 0x14255a207: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t702;
    *(uint8_t*)0x7fff001fede6 = t703;
    *(uint8_t*)0x7fff001fede5 = t704;
    *(uint8_t*)0x7fff001fede4 = t705;
    *(uint8_t*)0x7fff001fede3 = t706;
    *(uint8_t*)0x7fff001fede2 = t707;
    *(uint8_t*)0x7fff001fede1 = t708;
    *(uint64_t*)0x7fff001fede0 = v7482;

    // 0x14255a210: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t709;
    *(uint8_t*)0x7fff001fed96 = t710;
    *(uint8_t*)0x7fff001fed95 = t711;
    *(uint8_t*)0x7fff001fed94 = t712;
    *(uint8_t*)0x7fff001fed93 = t713;
    *(uint8_t*)0x7fff001fed92 = t714;
    *(uint8_t*)0x7fff001fed91 = t715;
    *(uint64_t*)0x7fff001fed90 = v7495;

    // 0x14255a21c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t716;
    *(uint8_t*)0x7fff001fed86 = t717;
    *(uint8_t*)0x7fff001fed85 = t718;
    *(uint8_t*)0x7fff001fed84 = t719;
    *(uint8_t*)0x7fff001fed83 = t720;
    *(uint8_t*)0x7fff001fed82 = t721;
    *(uint8_t*)0x7fff001fed81 = t722;
    *(uint64_t*)0x7fff001fed80 = v7508;

    // 0x14255a22b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t723;
    *(uint8_t*)0x7fff001fee0e = t724;
    *(uint8_t*)0x7fff001fee0d = t725;
    *(uint8_t*)0x7fff001fee0c = t726;
    *(uint8_t*)0x7fff001fee0b = t727;
    *(uint8_t*)0x7fff001fee0a = t728;
    *(uint8_t*)0x7fff001fee09 = t729;
    *(uint64_t*)0x7fff001fee08 = v7521;

    // 0x14255a237: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t730;
    *(uint8_t*)0x7fff001fed26 = t731;
    *(uint8_t*)0x7fff001fed25 = t732;
    *(uint8_t*)0x7fff001fed24 = t733;
    *(uint8_t*)0x7fff001fed23 = t734;
    *(uint8_t*)0x7fff001fed22 = t735;
    *(uint8_t*)0x7fff001fed21 = t736;
    *(uint64_t*)0x7fff001fed20 = v7534;

    // 0x14255a24e: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t737;
    *(uint8_t*)0x7fff001fed3e = t738;
    *(uint8_t*)0x7fff001fed3d = t739;
    *(uint8_t*)0x7fff001fed3c = t740;
    *(uint8_t*)0x7fff001fed3b = t741;
    *(uint8_t*)0x7fff001fed3a = t742;
    *(uint8_t*)0x7fff001fed39 = t743;
    *(uint64_t*)0x7fff001fed38 = v7549;

    // 0x14255a25d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t744;
    *(uint8_t*)0x7fff001fee1e = t745;
    *(uint8_t*)0x7fff001fee1d = t746;
    *(uint8_t*)0x7fff001fee1c = t747;
    *(uint8_t*)0x7fff001fee1b = t748;
    *(uint8_t*)0x7fff001fee1a = t749;
    *(uint8_t*)0x7fff001fee19 = t750;
    *(uint64_t*)0x7fff001fee18 = v7562;

    // 0x14255a269: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t751;
    *(uint8_t*)0x7fff001fed16 = t752;
    *(uint8_t*)0x7fff001fed15 = t753;
    *(uint8_t*)0x7fff001fed14 = t754;
    *(uint8_t*)0x7fff001fed13 = t755;
    *(uint8_t*)0x7fff001fed12 = t756;
    *(uint8_t*)0x7fff001fed11 = t757;
    *(uint64_t*)0x7fff001fed10 = v7575;

    // 0x14255a270: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v5272;

    // 0x14255a288: mov qword ptr [r12 + r13], r11
    *(uint8_t*)0x7fff001fed2f = t758;
    *(uint8_t*)0x7fff001fed2e = t759;
    *(uint8_t*)0x7fff001fed2d = t760;
    *(uint8_t*)0x7fff001fed2c = t761;
    *(uint8_t*)0x7fff001fed2b = t762;
    *(uint8_t*)0x7fff001fed2a = t763;
    *(uint8_t*)0x7fff001fed29 = t764;
    *(uint64_t*)0x7fff001fed28 = v7547;

    // 0x14255a28c: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7132;

    // 0x14255a2c1: cmp dword ptr [rbp - 0x68], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a30b: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a318: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a339: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a352: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x46;
    *(uint8_t*)0x7fff001fed6e = 0x50;
    *(uint8_t*)0x7fff001fed6d = 0x54;
    *(uint8_t*)0x7fff001fed6c = 0x5b;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v7940;

    // 0x14255a4bd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t765;
    *(uint8_t*)0x7fff001fed76 = t766;
    *(uint8_t*)0x7fff001fed75 = t767;
    *(uint8_t*)0x7fff001fed74 = t768;
    *(uint8_t*)0x7fff001fed73 = t769;
    *(uint8_t*)0x7fff001fed72 = t770;
    *(uint8_t*)0x7fff001fed71 = t771;
    *(uint64_t*)0x7fff001fed70 = v8333;

    // 0x14255a4e5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8379;

    // 0x14255a4fb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8396;

    // 0x14255a539: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8127;

    // 0x14255a553: cmp r10, rax
    *(bytes<0>*)<sym> = t772;

    // 0x14255a581: and r9d, edi
    *(bytes<0>*)<sym> = t773;

    // 0x14255a587: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t774;
    *(uint8_t*)0x7fff001fedf6 = t775;
    *(uint8_t*)0x7fff001fedf5 = t776;
    *(uint8_t*)0x7fff001fedf4 = t777;
    *(uint8_t*)0x7fff001fedf3 = t778;
    *(uint8_t*)0x7fff001fedf2 = t779;
    *(uint8_t*)0x7fff001fedf1 = t780;
    *(uint64_t*)0x7fff001fedf0 = v8546;

    // 0x14255a612: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8718;

    // 0x14255a63c: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t781;

    // 0x14255a681: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t782;
    *(uint8_t*)0x7fff001fed9e = t783;
    *(uint8_t*)0x7fff001fed9d = t784;
    *(uint8_t*)0x7fff001fed9c = t785;
    *(uint8_t*)0x7fff001fed9b = t786;
    *(uint8_t*)0x7fff001fed9a = t787;
    *(uint8_t*)0x7fff001fed99 = t788;
    *(uint64_t*)0x7fff001fed98 = v8849;

    // 0x14255a690: and edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t789;

    // 0x14255a6c2: and ecx, edx
    *(bytes<0>*)<sym> = t790;

    // 0x14255a6c4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t791;
    *(uint8_t*)0x7fff001fedde = t792;
    *(uint8_t*)0x7fff001feddd = t793;
    *(uint8_t*)0x7fff001feddc = t794;
    *(uint8_t*)0x7fff001feddb = t795;
    *(uint8_t*)0x7fff001fedda = t796;
    *(uint8_t*)0x7fff001fedd9 = t797;
    *(uint64_t*)0x7fff001fedd8 = v8941;

    // 0x14255a7ae: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9223;

    // 0x14255a800: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t798;
    *(uint8_t*)0x7fff001fee26 = t799;
    *(uint8_t*)0x7fff001fee25 = t800;
    *(uint8_t*)0x7fff001fee24 = t801;
    *(uint8_t*)0x7fff001fee23 = t802;
    *(uint8_t*)0x7fff001fee22 = t803;
    *(uint8_t*)0x7fff001fee21 = t804;
    *(uint64_t*)0x7fff001fee20 = v9325;

    // 0x14255a82f: movzx ecx, dl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x14255a832: and r9d, ecx
    *(bytes<0>*)<sym> = t807;

    // 0x14255a838: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t808;
    *(uint8_t*)0x7fff001fee16 = t809;
    *(uint8_t*)0x7fff001fee15 = t810;
    *(uint8_t*)0x7fff001fee14 = t811;
    *(uint8_t*)0x7fff001fee13 = t812;
    *(uint8_t*)0x7fff001fee12 = t813;
    *(uint8_t*)0x7fff001fee11 = t814;
    *(uint64_t*)0x7fff001fee10 = v9392;

    // 0x14255a92a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9678;

    // 0x14255a977: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29f23793707c707;

    // 0x14255a9b6: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x36;
    *(uint8_t*)0x7fff001feda5 = 0xc2;
    *(uint8_t*)0x7fff001feda4 = 0x22;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0xd0;
    *(uint8_t*)0x7fff001feda1 = 0xe2;
    *(uint64_t*)0x7fff001feda0 = v9850;

    // 0x14255a9f4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9832;

    // 0x14255a9fe: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t815;
    *(uint8_t*)0x7fff001fedbe = t816;
    *(uint8_t*)0x7fff001fedbd = t817;
    *(uint8_t*)0x7fff001fedbc = t818;
    *(uint8_t*)0x7fff001fedbb = t819;
    *(uint8_t*)0x7fff001fedba = t820;
    *(uint8_t*)0x7fff001fedb9 = t821;
    *(uint64_t*)0x7fff001fedb8 = v9955;

    // 0x14255aad1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t822;
    *(uint8_t*)0x7fff001fed96 = t823;
    *(uint8_t*)0x7fff001fed95 = t824;
    *(uint8_t*)0x7fff001fed94 = t825;
    *(uint8_t*)0x7fff001fed93 = t826;
    *(uint8_t*)0x7fff001fed92 = t827;
    *(uint8_t*)0x7fff001fed91 = t828;
    *(uint64_t*)0x7fff001fed90 = v10240;

    // 0x14255ab00: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t829;
    *(uint8_t*)0x7fff001fedce = t830;
    *(uint8_t*)0x7fff001fedcd = t831;
    *(uint8_t*)0x7fff001fedcc = t832;
    *(uint8_t*)0x7fff001fedcb = t833;
    *(uint8_t*)0x7fff001fedca = t834;
    *(uint8_t*)0x7fff001fedc9 = t835;
    *(uint64_t*)0x7fff001fedc8 = v10303;

    // 0x14255ab25: or qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t836;
    *(uint8_t*)0x7fff001fee26 = t837;
    *(uint8_t*)0x7fff001fee25 = t838;
    *(uint8_t*)0x7fff001fee24 = t839;
    *(uint8_t*)0x7fff001fee23 = t840;
    *(uint8_t*)0x7fff001fee22 = t841;
    *(uint8_t*)0x7fff001fee21 = t842;
    *(uint64_t*)0x7fff001fee20 = t843;

    // 0x14255ab3d: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t844;
    *(uint8_t*)0x7fff001fee2e = t845;
    *(uint8_t*)0x7fff001fee2d = t846;
    *(uint8_t*)0x7fff001fee2c = t847;
    *(uint8_t*)0x7fff001fee2b = t795;
    *(uint8_t*)0x7fff001fee2a = t796;
    *(uint8_t*)0x7fff001fee29 = t797;
    *(uint64_t*)0x7fff001fee28 = v10395;

    // 0x14255ab41: movzx eax, cl
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x14255ab44: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t850;
    *(uint8_t*)0x7fff001fed5e = t851;
    *(uint8_t*)0x7fff001fed5d = t852;
    *(uint8_t*)0x7fff001fed5c = t853;
    *(uint8_t*)0x7fff001fed5b = t854;
    *(uint8_t*)0x7fff001fed5a = t855;
    *(uint8_t*)0x7fff001fed59 = t856;
    *(uint64_t*)0x7fff001fed58 = v10415;

    // 0x14255ab4b: and r13d, eax
    *(bytes<0>*)<sym> = t857;

    // 0x14255ab4e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10301;

    // 0x14255ab75: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t858;
    *(uint8_t*)0x7fff001fee0e = t859;
    *(uint8_t*)0x7fff001fee0d = t860;
    *(uint8_t*)0x7fff001fee0c = t861;
    *(uint8_t*)0x7fff001fee0b = t862;
    *(uint8_t*)0x7fff001fee0a = t863;
    *(uint8_t*)0x7fff001fee09 = t864;
    *(uint64_t*)0x7fff001fee08 = v10478;

    // 0x14255ab95: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v10509;

    // 0x14255aba5: or eax, ecx
    *(bytes<0>*)<sym> = t865;

    // 0x14255aba7: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t865;

    // 0x14255abb6: mov edx, ecx
    *(bytes<0>*)<sym> = t865;

    // 0x14255abb8: and edx, eax
    *(bytes<0>*)<sym> = t866;

    // 0x14255abbe: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14255abc4: and esi, eax
    *(bytes<0>*)<sym> = t867;

    // 0x14255abd2: mov esi, r9d
    *(bytes<0>*)<sym> = t868;

    // 0x14255abd5: and esi, eax
    *(bytes<0>*)<sym> = t869;

    // 0x14255abd7: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = t870;
    *(uint8_t*)0x7fff001fed4e = t871;
    *(uint8_t*)0x7fff001fed4d = t872;
    *(uint8_t*)0x7fff001fed4c = t873;
    *(uint32_t*)0x7fff001fed4c = v10613;

    // 0x14255abee: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14255abf7: or esi, r9d
    *(bytes<0>*)<sym> = t868;

    // 0x14255abfa: lea r8d, [r12 + r9]
    *(bytes<0>*)<sym> = t868;

    // 0x14255ac09: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = t874;
    *(uint8_t*)0x7fff001fee22 = t875;
    *(uint8_t*)0x7fff001fee21 = t876;
    *(uint32_t*)0x7fff001fee20 = v10584;

    // 0x14255ac0c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255ac13: cmp r10d, r14d
    *(bytes<0>*)<sym> = t877;

    // 0x14255ac24: lea r14d, [rdi + rdx]
    *(bytes<0>*)<sym> = t878;

    // 0x14255ac2e: sub r15d, ebx
    *(bytes<0>*)<sym> = t879;

    // 0x14255ac3d: and edx, r11d
    *(bytes<0>*)<sym> = t880;

    // 0x14255ac4b: and ecx, r11d
    *(bytes<0>*)<sym> = t881;

    // 0x14255ac4e: cmp dword ptr [rbp - 0xe4], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255ac5b: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255ac6f: cmp edx, ecx
    *(bytes<0>*)<sym> = t882;

    // 0x14255ac74: add esi, ebx
    *(bytes<0>*)<sym> = t883;

    // 0x14255ac76: neg esi
    *(bytes<0>*)<sym> = t884;

    // 0x14255ac78: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t885;

    // 0x14255ac87: movzx ecx, al
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x14255acb0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t888;
    *(uint8_t*)0x7fff001fee2e = t889;
    *(uint8_t*)0x7fff001fee2d = t890;
    *(uint8_t*)0x7fff001fee2c = t891;
    *(uint8_t*)0x7fff001fee2b = t892;
    *(uint8_t*)0x7fff001fee2a = t893;
    *(uint8_t*)0x7fff001fee29 = t894;
    *(uint64_t*)0x7fff001fee28 = v10949;

    // 0x14255acb9: cmp dword ptr [rbp - 0xb0], edx
    *(bytes<0>*)<sym> = t877;

    // 0x14255acc2: add r15d, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x14255acd4: and edx, esi
    *(bytes<0>*)<sym> = t896;

    // 0x14255acd6: add r8d, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x14255acd9: and r8d, esi
    *(bytes<0>*)<sym> = t898;

    // 0x14255acdc: cmp dword ptr [rbp - 0xd0], r8d
    *(bytes<0>*)<sym> = t899;

    // 0x14255ace7: add r9d, ecx
    *(bytes<0>*)<sym> = t900;

    // 0x14255acea: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t901;

    // 0x14255acfe: cmp edx, r8d
    *(bytes<0>*)<sym> = t902;

    // 0x14255ad0c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t903;
    *(uint8_t*)0x7fff001fee46 = t904;
    *(uint8_t*)0x7fff001fee45 = t905;
    *(uint8_t*)0x7fff001fee44 = t906;
    *(uint8_t*)0x7fff001fee43 = t907;
    *(uint8_t*)0x7fff001fee42 = t908;
    *(uint8_t*)0x7fff001fee41 = t909;
    *(uint64_t*)0x7fff001fee40 = v11095;

    // 0x14255ad14: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t910;
    *(uint8_t*)0x7fff001fee4e = t911;
    *(uint8_t*)0x7fff001fee4d = t912;
    *(uint8_t*)0x7fff001fee4c = t913;
    *(uint8_t*)0x7fff001fee4b = t914;
    *(uint8_t*)0x7fff001fee4a = t915;
    *(uint8_t*)0x7fff001fee49 = t916;
    *(uint64_t*)0x7fff001fee48 = v11108;

    // 0x14255ad19: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t917;
    *(uint8_t*)0x7fff001fee76 = t918;
    *(uint8_t*)0x7fff001fee75 = t919;
    *(uint8_t*)0x7fff001fee74 = t920;
    *(uint8_t*)0x7fff001fee73 = t921;
    *(uint8_t*)0x7fff001fee72 = t922;
    *(uint8_t*)0x7fff001fee71 = t923;
    *(uint64_t*)0x7fff001fee70 = v10458;

    // 0x14255ad22: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t924;
    *(uint8_t*)0x7fff001feece = t925;
    *(uint8_t*)0x7fff001feecd = t926;
    *(uint8_t*)0x7fff001feecc = t927;
    *(uint8_t*)0x7fff001feecb = t928;
    *(uint8_t*)0x7fff001feeca = t929;
    *(uint8_t*)0x7fff001feec9 = t930;
    *(uint64_t*)0x7fff001feec8 = v11132;

    // 0x14255ad2e: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11145;

    // 0x14255ad40: movzx eax, cl
    *(bytes<0>*)<sym> = t931;
    *(bytes<0>*)<sym> = t932;

    // 0x14255ad9b: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t933;
    *(uint8_t*)0x7fff001fef2e = t934;
    *(uint8_t*)0x7fff001fef2d = t935;
    *(uint8_t*)0x7fff001fef2c = t936;
    *(uint8_t*)0x7fff001fef2b = t937;
    *(uint8_t*)0x7fff001fef2a = t938;
    *(uint8_t*)0x7fff001fef29 = t939;
    *(uint64_t*)0x7fff001fef28 = v11293;

    // 0x14255ae04: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t940;
    *(uint8_t*)0x7fff001fef36 = t941;
    *(uint8_t*)0x7fff001fef35 = t942;
    *(uint8_t*)0x7fff001fef34 = t943;
    *(uint8_t*)0x7fff001fef33 = t944;
    *(uint8_t*)0x7fff001fef32 = t945;
    *(uint8_t*)0x7fff001fef31 = t946;
    *(uint64_t*)0x7fff001fef30 = v11402;

    // 0x14255ae0c: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t947;
    *(uint8_t*)0x7fff001fef96 = t948;
    *(uint8_t*)0x7fff001fef95 = t949;
    *(uint8_t*)0x7fff001fef94 = t950;
    *(uint8_t*)0x7fff001fef93 = t951;
    *(uint8_t*)0x7fff001fef92 = t952;
    *(uint8_t*)0x7fff001fef91 = t953;
    *(uint64_t*)0x7fff001fef90 = v11233;

    // 0x14255ae27: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v8849;

    // 0x14255ae32: mov ebx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t781;

    // 0x14255ae38: and ebx, eax
    *(bytes<0>*)<sym> = t954;

    // 0x14255ae59: and edx, edi
    *(bytes<0>*)<sym> = t955;

    // 0x14255ae7c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t956;
    *(uint8_t*)0x7fff001fefb6 = t957;
    *(uint8_t*)0x7fff001fefb5 = t958;
    *(uint8_t*)0x7fff001fefb4 = t959;
    *(uint8_t*)0x7fff001fefb3 = t960;
    *(uint8_t*)0x7fff001fefb2 = t961;
    *(uint8_t*)0x7fff001fefb1 = t962;
    *(uint64_t*)0x7fff001fefb0 = v11557;

    // 0x14255aed9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t963;
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefdd = t965;
    *(uint8_t*)0x7fff001fefdc = t966;
    *(uint8_t*)0x7fff001fefdb = t967;
    *(uint8_t*)0x7fff001fefda = t968;
    *(uint8_t*)0x7fff001fefd9 = t969;
    *(uint64_t*)0x7fff001fefd8 = v11652;

    // 0x1403c3355: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1403c335a;

    // 0x1403c3362: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1403c3366;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t970;
    *(uint8_t*)0x7fff001feff6 = t971;
    *(uint8_t*)0x7fff001feff5 = t972;
    *(uint8_t*)0x7fff001feff4 = t973;
    *(uint8_t*)0x7fff001feff3 = t974;
    *(uint8_t*)0x7fff001feff2 = t975;
    *(uint8_t*)0x7fff001feff1 = t976;
    *(uint64_t*)0x7fff001feff0 = v11859;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t977;
    *(uint8_t*)0x7fff001fefee = t978;
    *(uint8_t*)0x7fff001fefed = t979;
    *(uint8_t*)0x7fff001fefec = t980;
    *(uint8_t*)0x7fff001fefeb = t981;
    *(uint8_t*)0x7fff001fefea = t982;
    *(uint8_t*)0x7fff001fefe9 = t983;
    *(uint64_t*)0x7fff001fefe8 = v11867;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t984;
    *(uint8_t*)0x7fff001fefe6 = t985;
    *(uint8_t*)0x7fff001fefe5 = t986;
    *(uint8_t*)0x7fff001fefe4 = t987;
    *(uint8_t*)0x7fff001fefe3 = t988;
    *(uint8_t*)0x7fff001fefe2 = t989;
    *(uint8_t*)0x7fff001fefe1 = t990;
    *(uint64_t*)0x7fff001fefe0 = v11899;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t991;
    *(uint8_t*)0x7fff001fefde = t992;
    *(uint8_t*)0x7fff001fefdd = t993;
    *(uint8_t*)0x7fff001fefdc = t994;
    *(uint8_t*)0x7fff001fefdb = t995;
    *(uint8_t*)0x7fff001fefda = t996;
    *(uint8_t*)0x7fff001fefd9 = t997;
    *(uint64_t*)0x7fff001fefd8 = v11897;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;
```
