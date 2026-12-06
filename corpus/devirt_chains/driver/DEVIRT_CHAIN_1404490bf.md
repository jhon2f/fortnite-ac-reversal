# Devirtualized pseudocode — chain driver_1404490bf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404490bf` |
| seed | `0x4e96944b85297302` |
| insns_emulated | `4000` |
| expected_insns | `756` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfd214b08bf20f54a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1599 |
| raw mem_writes | 6697 |
| stmts after lifting | 3998 |
| constant-only writes before fold | 2167 |
| constant-only writes after fold  | 2167 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 1634 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.05 |

## Final register state (meta.final_regs)

```
   rax = 0x80a8f0ee79ea2b3e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xfd214b08bf20f54c
```

## CSE common sub-expressions

```
    t1 = (v2843 - v2796)
    t2 = (v2889 ^ v2887)
    t3 = (v2891 * v2887)
    t4 = (v2902 >> 0x3c)
    t5 = (v2911 >> 0x20)
    t6 = (v2913 >> (zext<64>(extract<7:0>(v2904)) & 0x3f))
    t7 = (v2920 ^ v2898)
    t8 = (v2936 ^ v2934)
    t9 = (v2938 * v2934)
   t10 = (v2949 >> 0x3c)
   t11 = (v2958 >> 0x20)
   t12 = (v2960 >> (zext<64>(extract<7:0>(v2951)) & 0x3f))
   t13 = (v2927 * v2887)
   t14 = (v2967 ^ v2945)
   t15 = (v2978 * v2934)
   t16 = (v2974 ^ v2985)
   t17 = (v2996 ^ v2989)
   t18 = concat(0x0, ((v3010 == 0) ? 0x1 : 0x0))
   t19 = (v3049 ^ v3036)
   t20 = (v3051 * v3036)
   t21 = (v3062 >> 0x3c)
   t22 = (v3071 >> 0x20)
   t23 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
   t24 = (v3080 ^ v3058)
   t25 = (v3087 * v3036)
   t26 = (v3094 ^ v2985)
   t27 = (v3105 ^ v3098)
   t28 = concat(0x0, ((v3119 == 0) ? 0x1 : 0x0))
   t29 = (v3147 ^ v3145)
   t30 = (v3149 * v3145)
   t31 = (v3160 >> 0x3c)
   t32 = (v3169 >> 0x20)
   t33 = (v3171 >> (zext<64>(extract<7:0>(v3162)) & 0x3f))
   t34 = (v3178 ^ v3156)
   t35 = (v3185 * v3145)
   t36 = (v3192 ^ v2985)
   t37 = (v3203 ^ v3196)
   t38 = concat(0x0, ((v3217 == 0) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v2945), 0x0)
   t40 = (v3259 ^ v3257)
   t41 = (v3261 * v3257)
   t42 = (v3272 >> 0x3c)
   t43 = (v3281 >> 0x20)
   t44 = (v3283 >> (zext<64>(extract<7:0>(v3274)) & 0x3f))
   t45 = (v3299 ^ v3297)
   t46 = (v3301 * v3297)
   t47 = (v3312 >> 0x3c)
   t48 = (v3321 >> 0x20)
   t49 = (v3323 >> (zext<64>(extract<7:0>(v3314)) & 0x3f))
   t50 = (v3290 ^ v3268)
   t51 = (v3337 * v3257)
   t52 = (v3330 ^ v3308)
   t53 = (v3348 * v3297)
   t54 = (v3355 ^ v3344)
   t55 = (v3366 ^ v3359)
   t56 = (v3388 ^ v3375)
   t57 = (v3390 * v3375)
   t58 = (v3401 >> 0x3c)
   t59 = (v3410 >> 0x20)
   t60 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t61 = (v3419 ^ v3397)
   t62 = (v3426 * v3375)
   t63 = (v3433 ^ v3344)
   t64 = (v3455 ^ v3437)
   t65 = (v3457 | v3368)
   t66 = concat(extract<63:8>(v3368), ((v3478 == 1) ? 0x1 : 0x0))
   t67 = (v3255 ^ v3482)
   t68 = (v3484 * v3482)
   t69 = (v3495 >> 0x3c)
   t70 = (v3504 >> 0x20)
   t71 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t72 = (v3513 ^ v3491)
   t73 = (v3520 * v3482)
   t74 = concat(extract<63:8>(v3368), 0x0)
   t75 = (v3527 ^ v3344)
   t76 = concat(0x0, ((v3553 == 1) ? 0x1 : 0x0))
   t77 = (v3579 | v3132)
   t78 = (v3588 | v3581)
   t79 = (v3590 | v2874)
   t80 = (v3655 * v3637)
   t81 = (v3661 + v3657)
   t82 = zext<?>(v3861)
   t83 = (v3875 - v3788)
   t84 = (v4332 ^ v4328)
   t85 = (v4334 * v4328)
   t86 = (v4345 >> 0x3c)
   t87 = (v4354 >> 0x20)
   t88 = (v4356 >> (zext<64>(extract<7:0>(v4347)) & 0x3f))
   t89 = (v4363 ^ v4341)
   t90 = (v4401 * v4328)
   t91 = (v4414 ^ v4412)
   t92 = (v4416 * v4412)
   t93 = (v4427 >> 0x3c)
   t94 = (v4436 >> 0x20)
   t95 = (v4438 >> (zext<64>(extract<7:0>(v4429)) & 0x3f))
   t96 = (v4445 ^ v4423)
   t97 = (v4452 * v4412)
   t98 = (v4408 ^ v4459)
   t99 = (v4472 ^ v4470)
  t100 = (v4474 * v4470)
  t101 = (v4485 >> 0x3c)
  t102 = (v4494 >> 0x20)
  t103 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
  t104 = (v4510 ^ v4463)
  t105 = (v4503 ^ v4481)
  t106 = (v4519 * v4470)
  t107 = (v4526 ^ v4459)
  t108 = (v4537 ^ v4530)
  t109 = (v4539 | v4512)
  t110 = concat(0x56eece68ba2662, ((v4580 == 1) ? 0x1 : 0x0))
  t111 = (v4586 ^ v4584)
  t112 = (v4588 * v4584)
  t113 = (v4599 >> 0x3c)
  t114 = (v4608 >> 0x20)
  t115 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
  t116 = (v4617 ^ v4595)
  t117 = (v4624 * v4584)
  t118 = (v4631 ^ v4459)
  t119 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
  t120 = (v4330 ^ v4672)
  t121 = (v4674 * v4672)
  t122 = (v4685 >> 0x3c)
  t123 = (v4694 >> 0x20)
  t124 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
  t125 = (v4703 ^ v4681)
  t126 = (v4717 * v4672)
  t127 = (v4724 ^ v4459)
  t128 = (v4764 + v4756)
  t129 = (v4820 | v3005)
  t130 = (v4822 | v3212)
  t131 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
  t132 = (v4896 ^ v4894)
  t133 = (v4898 * v4894)
  t134 = (v4909 >> 0x3c)
  t135 = (v4918 >> 0x20)
  t136 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t137 = (v4927 ^ v4905)
  t138 = (v4941 * v4894)
  t139 = (v4948 ^ v2985)
  t140 = (v4972 * v3637)
  t141 = (v4978 + v4974)
  t142 = (v4980 * v5004)
  t143 = (v5004 ^ v5010)
  t144 = (v5012 * v5010)
  t145 = (v5023 >> 0x3c)
  t146 = (v5034 >> 0x20)
  t147 = (v5036 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
  t148 = (v5050 + v4996)
  t149 = (v5043 ^ v5019)
  t150 = (v5060 * v5010)
  t151 = (v5067 ^ v3344)
  t152 = (v5164 + v5156)
  t153 = (v5225 * v5227)
  t154 = (v5351 * v5353)
  t155 = (v5355 - v5359)
  t156 = (v5353 - v5359)
  t157 = concat(0x0, (((v3217 == 0) ? 0x1 : 0x0) | v3142))
  t158 = concat(0x0, (((v3010 == 0) ? 0x1 : 0x0) | (((v3217 == 0) ? 0x1 : 0x0) | v3142)))
  t159 = zext<?>(v5673)
  t160 = zext<?>(v5676)
  t161 = zext<?>(v5684)
  t162 = (v5892 & v5894)
  t163 = (v5896 + v5896)
  t164 = (v5911 + v5894)
  t165 = (v5913 - v5903)
  t166 = (v5933 & v5931)
  t167 = (v5921 & v5931)
  t168 = (v5949 >> 0x23)
  t169 = (v5894 >> 0x22)
  t170 = zext<?>(v5965)
  t171 = zext<?>(v5981)
  t172 = (v5923 & v5931)
  t173 = zext<?>(v6005)
  t174 = zext<?>(v6014)
  t175 = (v6015 << 0x23)
  t176 = (v6023 | v5990)
  t177 = (v6037 * v6039)
  t178 = (v6041 - v6030)
  t179 = (v6081 * v6039)
  t180 = (v6039 - v6073)
  t181 = (v6083 - v6073)
  t182 = (v6188 + v4728)
  t183 = (v6290 + v6282)
  t184 = (v6372 + v4952)
  t185 = (v8166 ^ v8164)
  t186 = (v8168 * v8164)
  t187 = (v8179 >> 0x3c)
  t188 = (v8188 >> 0x20)
  t189 = (v8190 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t190 = (v8206 ^ v8204)
  t191 = (v8208 * v8204)
  t192 = (v8219 >> 0x3c)
  t193 = (v8228 >> 0x20)
  t194 = (v8230 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t195 = (v8197 ^ v8175)
  t196 = (v8244 * v8164)
  t197 = (v8237 ^ v8215)
  t198 = (v8255 * v8204)
  t199 = (v8262 ^ v8251)
  t200 = (v8273 ^ v8266)
  t201 = (v8284 ^ v8282)
  t202 = (v8286 * v8282)
  t203 = (v8297 >> 0x3c)
  t204 = (v8306 >> 0x20)
  t205 = (v8308 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
  t206 = (v8315 ^ v8293)
  t207 = (v8322 * v8282)
  t208 = (v8329 ^ v8251)
  t209 = (v8370 ^ v8363)
  t210 = concat(0x0, ((v8384 == 1) ? 0x1 : 0x0))
  t211 = (v8401 ^ v8399)
  t212 = (v8403 * v8399)
  t213 = (v8414 >> 0x3c)
  t214 = (v8423 >> 0x20)
  t215 = (v8425 >> (zext<64>(extract<7:0>(v8416)) & 0x3f))
  t216 = (v8432 ^ v8410)
  t217 = (v8439 * v8399)
  t218 = (v8446 ^ v8251)
  t219 = (v8457 ^ v8450)
  t220 = (v8459 | v8275)
  t221 = (v8379 | v8466)
  t222 = concat(0x0, ((v8496 == 0) ? 0x1 : 0x0))
  t223 = zext<?>(v8626)
  t224 = (v8713 * v8698)
  t225 = (v8756 * v8700)
  t226 = (v8768 + v8764)
  t227 = (v9147 ^ v9145)
  t228 = (v9149 * v9145)
  t229 = (v9160 >> 0x3c)
  t230 = (v9169 >> 0x20)
  t231 = (v9171 >> (zext<64>(extract<7:0>(v9162)) & 0x3f))
  t232 = (v9178 ^ v9156)
  t233 = (v9205 * v9145)
  t234 = (v9218 ^ v9216)
  t235 = (v9220 * v9216)
  t236 = (v9231 >> 0x3c)
  t237 = (v9240 >> 0x20)
  t238 = (v9242 >> (zext<64>(extract<7:0>(v9233)) & 0x3f))
  t239 = (v9249 ^ v9227)
  t240 = (v9256 * v9216)
  t241 = (v9212 ^ v9263)
  t242 = (v9274 ^ v9267)
  t243 = (v9285 ^ v9283)
  t244 = (v9287 * v9283)
  t245 = (v9298 >> 0x3c)
  t246 = (v9307 >> 0x20)
  t247 = (v9309 >> (zext<64>(extract<7:0>(v9300)) & 0x3f))
  t248 = (v9316 ^ v9294)
  t249 = (v9323 * v9283)
  t250 = (v9330 ^ v9263)
  t251 = (v9341 ^ v9334)
  t252 = (v8764 - v8778)
  t253 = (v9360 + v9350)
  t254 = (v9412 + v9404)
  t255 = (v9343 | v9276)
  t256 = concat(0x9bfc14, ((v9446 == 1) ? 0x1 : 0x0))
  t257 = concat(0x9bfc14, (((v9446 == 1) ? 0x1 : 0x0) & 0x1))
  t258 = (v9459 ^ v9457)
  t259 = (v9461 * v9457)
  t260 = (v9472 >> 0x3c)
  t261 = (v9481 >> 0x20)
  t262 = (v9483 >> (zext<64>(extract<7:0>(v9474)) & 0x3f))
  t263 = (v9490 ^ v9468)
  t264 = (v9497 * v9457)
  t265 = (v9504 ^ v9263)
  t266 = concat(0x0, ((v9530 == 1) ? 0x1 : 0x0))
  t267 = (v9538 ^ v9536)
  t268 = (v9540 * v9536)
  t269 = (v9551 >> 0x3c)
  t270 = (v9560 >> 0x20)
  t271 = (v9562 >> (zext<64>(extract<7:0>(v9553)) & 0x3f))
  t272 = zext<?>(v9577)
  t273 = zext<?>(v9580)
  t274 = (v9569 ^ v9547)
  t275 = (v9601 * v9536)
  t276 = (v9608 ^ v9263)
  t277 = (v9612 + v9404)
  t278 = (v9619 - v9439)
  t279 = (v9635 + v9627)
  t280 = (v9649 ^ v9645)
  t281 = (v9651 * v9645)
  t282 = (v9662 >> 0x3c)
  t283 = (v9671 >> 0x20)
  t284 = (v9673 >> (zext<64>(extract<7:0>(v9664)) & 0x3f))
  t285 = (v9689 ^ v9687)
  t286 = (v9693 * v9687)
  t287 = (v9704 >> 0x3c)
  t288 = (v9713 >> 0x20)
  t289 = (v9715 >> (zext<64>(extract<7:0>(v9706)) & 0x3f))
  t290 = (v9680 ^ v9658)
  t291 = (v9729 * v9645)
  t292 = (v9722 ^ v9700)
  t293 = (v9740 * v9687)
  t294 = (v9736 ^ v9747)
  t295 = (v9758 ^ v9751)
  t296 = (v9769 ^ v9767)
  t297 = (v9771 * v9767)
  t298 = (v9782 >> 0x3c)
  t299 = (v9791 >> 0x20)
  t300 = (v9793 >> (zext<64>(extract<7:0>(v9784)) & 0x3f))
  t301 = (v9800 ^ v9778)
  t302 = (v9807 * v9767)
  t303 = (v9814 ^ v9747)
  t304 = (v9825 ^ v9818)
  t305 = (v9836 ^ v9834)
  t306 = (v9838 * v9834)
  t307 = (v9849 >> 0x3c)
  t308 = (v9858 >> 0x20)
  t309 = (v9860 >> (zext<64>(extract<7:0>(v9851)) & 0x3f))
  t310 = (v9827 | v9760)
  t311 = (v9867 ^ v9845)
  t312 = (v9881 * v9834)
  t313 = (v9888 ^ v9747)
  t314 = (v9899 ^ v9892)
  t315 = (v9637 * v9588)
  t316 = (v9901 | v9874)
  t317 = concat(0x0, ((v9924 == 0) ? 0x1 : 0x0))
  t318 = (v9439 + v9908)
  t319 = (v9947 - v9934)
  t320 = (v9957 + v9949)
  t321 = (v9404 + v10327)
  t322 = (v10334 - v9439)
  t323 = (v10342 - v9908)
  t324 = (v10366 + v10358)
  t325 = (v10378 + v10376)
  t326 = (v10380 + v8778)
  t327 = (v10396 + v9934)
  t328 = (v10422 + v10420)
  t329 = concat(0x0, ((v10560 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v10566)
  t331 = (v10567 | v10540)
  t332 = (v10612 * v10508)
  t333 = (v10500 + v10630)
  t334 = zext<?>(v10666)
  t335 = zext<?>(v10669)
  t336 = zext<?>(v10677)
  t337 = zext<?>(v10680)
  t338 = zext<?>(v10688)
  t339 = zext<?>(v10697)
  t340 = zext<?>(v10700)
  t341 = zext<?>(v10708)
  t342 = zext<?>(v10717)
  t343 = zext<?>(v10720)
  t344 = zext<?>(v10729)
  t345 = (v10737 >> 0x19)
  t346 = zext<?>(v10746)
  t347 = zext<?>(v10749)
  t348 = (v10757 >> 0x18)
  t349 = zext<?>(v10766)
  t350 = concat(0x0, (((~(v10783) & ~(v10787)) == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v10799)
  t352 = zext<?>(v10810)
  t353 = zext<?>(v10819)
  t354 = (v10820 << 0x19)
  t355 = (v10730 | v10830)
  t356 = zext<?>(v10844)
  t357 = zext<?>(v10852)
  t358 = (v10860 >> 0x32)
  t359 = (v8162 >> 0x31)
  t360 = zext<?>(v10876)
  t361 = zext<?>(v10884)
  t362 = zext<?>(v10893)
  t363 = concat(0x0, ((v10914 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v10918)
  t365 = concat(0x0, (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v10943)
  t367 = zext<?>(v10951)
  t368 = concat(extract<63:16>(v10862), (extract<15:0>(v10862) + zext<?>(v10961)))
  t369 = zext<?>(v10975)
  t370 = (v10984 & v10837)
  t371 = (v10986 + v10504)
  t372 = zext<?>(v11001)
  t373 = (v11002 << 0x32)
  t374 = (v10993 + v11010)
  t375 = (v11092 * v11094)
  t376 = (v11100 - v10376)
  t377 = (v11110 + v11102)
  t378 = (v11084 * v11094)
  t379 = (v11130 + v11126)
  t380 = (v9581 | v10592)
  t381 = (v11157 | v11155)
  t382 = (v11096 - v11122)
  t383 = (v11072 + v11166)
  t384 = (v11126 - v11140)
  t385 = (v11196 + v11188)
  t386 = (v11166 + v7638)
  t387 = (v11242 + v11234)
  t388 = (v11102 - v11252)
  t389 = (v11280 + v11272)
  t390 = (v11310 + v11302)
  t391 = (v11312 * v11155)
  t392 = (v11302 - v11333)
  t393 = (v11345 + v11337)
  t394 = (v11369 + v11367)
  t395 = (v11381 | v11320)
  t396 = (v11441 - v11439)
  t397 = (v11451 - v11439)
  t398 = (v11443 * v11320)
  t399 = (v11465 + v11461)
  t400 = (v11453 - v11461)
  t401 = (v11521 * v11395)
  t402 = (v11527 + v11523)
  t403 = (v11529 * v8570)
  t404 = (v11413 * v11554)
  t405 = (v11566 + v11562)
  t406 = (v11589 - v11587)
  t407 = (v11591 + v11599)
  t408 = (v11609 * v11601)
  t409 = (v11615 - v11611)
  t410 = (v11617 - v11587)
  t411 = (v11625 + v11633)
  t412 = (v11635 * v11155)
  t413 = (v11601 - v11643)
  t414 = (v11647 - v11611)
  t415 = (v11611 + v7789)
  t416 = (v11667 + v11643)
  t417 = (v11702 * v11704)
  t418 = (v11706 + v11710)
  t419 = (v11712 + v11252)
  t420 = (v11736 + v11728)
  t421 = (v11794 * v11704)
  t422 = (v11796 + v7638)
  t423 = (v11800 + v11140)
  t424 = (v11816 + v11333)
  t425 = (v11850 + v11848)
  t426 = (v11852 + v10436)
  t427 = (v12020 * v12018)
  t428 = (v12026 >> 0x20)
  t429 = (v12035 >> 0x3c)
  t430 = (v12028 >> (zext<64>(extract<7:0>(v12037)) & 0x3f))
  t431 = (v12044 ^ v12022)
  t432 = (v12051 * v12018)
  t433 = (v12058 ^ v12016)
  t434 = (v12089 * v12062)
  t435 = -(v12091)
  t436 = (v12107 * v12062)
  t437 = -(v12109)
  t438 = (v12125 * v12062)
  t439 = (v12131 ^ v12016)
  t440 = (v12133 ^ v12127)
  t441 = (v12163 * v12062)
  t442 = (v12169 - v12165)
  t443 = extract<63:56>(v2048)
  t444 = extract<55:48>(v2048)
  t445 = extract<47:40>(v2048)
  t446 = extract<39:32>(v2048)
  t447 = extract<31:24>(v2048)
  t448 = extract<23:16>(v2048)
  t449 = extract<15:8>(v2048)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2054)
  t458 = extract<55:48>(v2054)
  t459 = extract<47:40>(v2054)
  t460 = extract<39:32>(v2054)
  t461 = extract<31:24>(v2054)
  t462 = extract<23:16>(v2054)
  t463 = extract<15:8>(v2054)
  t464 = extract<63:56>(v2058)
  t465 = extract<55:48>(v2058)
  t466 = extract<47:40>(v2058)
  t467 = extract<39:32>(v2058)
  t468 = extract<31:24>(v2058)
  t469 = extract<23:16>(v2058)
  t470 = extract<15:8>(v2058)
  t471 = extract<63:56>(v2056)
  t472 = extract<55:48>(v2056)
  t473 = extract<47:40>(v2056)
  t474 = extract<39:32>(v2056)
  t475 = extract<31:24>(v2056)
  t476 = extract<23:16>(v2056)
  t477 = extract<15:8>(v2056)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2055)
  t493 = extract<55:48>(v2055)
  t494 = extract<47:40>(v2055)
  t495 = extract<39:32>(v2055)
  t496 = extract<31:24>(v2055)
  t497 = extract<23:16>(v2055)
  t498 = extract<15:8>(v2055)
  t499 = extract<63:56>(v2057)
  t500 = extract<55:48>(v2057)
  t501 = extract<47:40>(v2057)
  t502 = extract<39:32>(v2057)
  t503 = extract<31:24>(v2057)
  t504 = extract<23:16>(v2057)
  t505 = extract<15:8>(v2057)
  t506 = extract<63:56>(v2403)
  t507 = extract<55:48>(v2403)
  t508 = extract<47:40>(v2403)
  t509 = extract<39:32>(v2403)
  t510 = extract<31:24>(v2403)
  t511 = extract<23:16>(v2403)
  t512 = extract<15:8>(v2403)
  t513 = extract<63:56>(v2059)
  t514 = extract<55:48>(v2059)
  t515 = extract<47:40>(v2059)
  t516 = extract<39:32>(v2059)
  t517 = extract<31:24>(v2059)
  t518 = extract<23:16>(v2059)
  t519 = extract<15:8>(v2059)
  t520 = extract<63:56>(v2049)
  t521 = extract<55:48>(v2049)
  t522 = extract<47:40>(v2049)
  t523 = extract<39:32>(v2049)
  t524 = extract<31:24>(v2049)
  t525 = extract<23:16>(v2049)
  t526 = extract<15:8>(v2049)
  t527 = extract<63:56>(v2796)
  t528 = extract<55:48>(v2796)
  t529 = extract<47:40>(v2796)
  t530 = extract<39:32>(v2796)
  t531 = extract<31:24>(v2796)
  t532 = extract<23:16>(v2796)
  t533 = extract<15:8>(v2796)
  t534 = extract<63:56>(v3005)
  t535 = extract<55:48>(v3005)
  t536 = extract<47:40>(v3005)
  t537 = extract<39:32>(v3005)
  t538 = extract<31:24>(v3005)
  t539 = extract<23:16>(v3005)
  t540 = extract<15:8>(v3005)
  t541 = extract<63:56>(v2794)
  t542 = extract<55:48>(v2794)
  t543 = extract<47:40>(v2794)
  t544 = extract<39:32>(v2794)
  t545 = extract<31:24>(v2794)
  t546 = extract<23:16>(v2794)
  t547 = extract<15:8>(v2794)
  t548 = extract<63:56>(v3114)
  t549 = extract<55:48>(v3114)
  t550 = extract<47:40>(v3114)
  t551 = extract<39:32>(v3114)
  t552 = extract<31:24>(v3114)
  t553 = extract<23:16>(v3114)
  t554 = extract<15:8>(v3114)
  t555 = extract<63:56>(v3212)
  t556 = extract<55:48>(v3212)
  t557 = extract<47:40>(v3212)
  t558 = extract<39:32>(v3212)
  t559 = extract<31:24>(v3212)
  t560 = extract<23:16>(v3212)
  t561 = extract<15:8>(v3212)
  t562 = extract<63:56>(v3255)
  t563 = extract<55:48>(v3255)
  t564 = extract<47:40>(v3255)
  t565 = extract<39:32>(v3255)
  t566 = extract<31:24>(v3255)
  t567 = extract<23:16>(v3255)
  t568 = extract<15:8>(v3255)
  t569 = extract<63:56>(v3344)
  t570 = extract<55:48>(v3344)
  t571 = extract<47:40>(v3344)
  t572 = extract<39:32>(v3344)
  t573 = extract<31:24>(v3344)
  t574 = extract<23:16>(v3344)
  t575 = extract<15:8>(v3344)
  t576 = (v3538 - v3545)
  t577 = extract<63:56>(v3637)
  t578 = extract<55:48>(v3637)
  t579 = extract<47:40>(v3637)
  t580 = extract<39:32>(v3637)
  t581 = extract<31:24>(v3637)
  t582 = extract<23:16>(v3637)
  t583 = extract<15:8>(v3637)
  t584 = extract<63:56>(v3710)
  t585 = extract<55:48>(v3710)
  t586 = extract<47:40>(v3710)
  t587 = extract<39:32>(v3710)
  t588 = extract<31:24>(v3710)
  t589 = extract<23:16>(v3710)
  t590 = extract<15:8>(v3710)
  t591 = extract<63:56>(v3723)
  t592 = extract<55:48>(v3723)
  t593 = extract<47:40>(v3723)
  t594 = extract<39:32>(v3723)
  t595 = extract<31:24>(v3723)
  t596 = extract<23:16>(v3723)
  t597 = extract<15:8>(v3723)
  t598 = extract<63:56>(v3775)
  t599 = extract<55:48>(v3775)
  t600 = extract<47:40>(v3775)
  t601 = extract<39:32>(v3775)
  t602 = extract<31:24>(v3775)
  t603 = extract<23:16>(v3775)
  t604 = extract<15:8>(v3775)
  t605 = extract<63:56>(v3816)
  t606 = extract<55:48>(v3816)
  t607 = extract<47:40>(v3816)
  t608 = extract<39:32>(v3816)
  t609 = extract<31:24>(v3816)
  t610 = extract<23:16>(v3816)
  t611 = extract<15:8>(v3816)
  t612 = concat(v1027, v1025)
  t613 = zext<?>(v3860)
  t614 = extract<63:56>(v3862)
  t615 = extract<55:48>(v3862)
  t616 = extract<47:40>(v3862)
  t617 = extract<39:32>(v3862)
  t618 = extract<31:24>(v3861)
  t619 = extract<23:16>(v3861)
  t620 = (v4642 - v4649)
  t621 = extract<63:56>(v4728)
  t622 = extract<55:48>(v4728)
  t623 = extract<47:40>(v4728)
  t624 = extract<39:32>(v4728)
  t625 = extract<31:24>(v4728)
  t626 = extract<23:16>(v4728)
  t627 = extract<15:8>(v4728)
  t628 = extract<63:56>(v4952)
  t629 = extract<55:48>(v4952)
  t630 = extract<47:40>(v4952)
  t631 = extract<39:32>(v4952)
  t632 = extract<31:24>(v4952)
  t633 = extract<23:16>(v4952)
  t634 = extract<15:8>(v4952)
  t635 = extract<63:56>(v5071)
  t636 = extract<55:48>(v5071)
  t637 = extract<47:40>(v5071)
  t638 = extract<39:32>(v5071)
  t639 = extract<31:24>(v5071)
  t640 = extract<23:16>(v5071)
  t641 = extract<15:8>(v5071)
  t642 = extract<63:56>(v5433)
  t643 = extract<55:48>(v5433)
  t644 = extract<47:40>(v5433)
  t645 = extract<39:32>(v5433)
  t646 = (((v3010 == 0) ? 0x1 : 0x0) | (((v3217 == 0) ? 0x1 : 0x0) | v3142))
  t647 = zext<?>(v5672)
  t648 = (v5673 | 0x1)
  t649 = (v5676 & 0xa7)
  t650 = extract<63:56>(v5006)
  t651 = extract<55:48>(v5006)
  t652 = extract<47:40>(v5006)
  t653 = extract<39:32>(v5006)
  t654 = extract<31:24>(v5006)
  t655 = extract<23:16>(v5006)
  t656 = extract<15:8>(v5006)
  t657 = (extract<31:0>(v5958) & 0x71327b9)
  t658 = (v5942 - v5935)
  t659 = (extract<31:0>(v5951) + zext<?>(v5975))
  t660 = (v5942 - v5990)
  t661 = (v5981 - (v5965 + zext<?>(v5999)))
  t662 = (v6005 + 0x138993dc)
  t663 = extract<63:56>(v6169)
  t664 = extract<55:48>(v6169)
  t665 = extract<47:40>(v6169)
  t666 = extract<39:32>(v6169)
  t667 = extract<31:24>(v6169)
  t668 = extract<23:16>(v6169)
  t669 = extract<15:8>(v6169)
  t670 = extract<63:56>(v6380)
  t671 = extract<55:48>(v6380)
  t672 = extract<47:40>(v6380)
  t673 = extract<39:32>(v6380)
  t674 = extract<31:24>(v6380)
  t675 = extract<23:16>(v6380)
  t676 = extract<15:8>(v6380)
  t677 = extract<63:56>(v6575)
  t678 = extract<55:48>(v6575)
  t679 = extract<47:40>(v6575)
  t680 = extract<39:32>(v6575)
  t681 = extract<31:24>(v6575)
  t682 = extract<23:16>(v6575)
  t683 = extract<15:8>(v6575)
  t684 = extract<63:56>(v6607)
  t685 = extract<55:48>(v6607)
  t686 = extract<47:40>(v6607)
  t687 = extract<39:32>(v6607)
  t688 = extract<31:24>(v6607)
  t689 = extract<23:16>(v6607)
  t690 = extract<15:8>(v6607)
  t691 = extract<63:56>(v6597)
  t692 = extract<55:48>(v6597)
  t693 = extract<47:40>(v6597)
  t694 = extract<39:32>(v6597)
  t695 = extract<31:24>(v6597)
  t696 = extract<23:16>(v6597)
  t697 = extract<15:8>(v6597)
  t698 = extract<63:56>(v6605)
  t699 = extract<55:48>(v6605)
  t700 = extract<47:40>(v6605)
  t701 = extract<39:32>(v6605)
  t702 = extract<31:24>(v6605)
  t703 = extract<23:16>(v6605)
  t704 = extract<15:8>(v6605)
  t705 = extract<63:56>(v6561)
  t706 = extract<55:48>(v6561)
  t707 = extract<47:40>(v6561)
  t708 = extract<39:32>(v6561)
  t709 = extract<63:56>(v6567)
  t710 = extract<55:48>(v6567)
  t711 = extract<47:40>(v6567)
  t712 = extract<39:32>(v6567)
  t713 = extract<31:24>(v6567)
  t714 = extract<23:16>(v6567)
  t715 = extract<15:8>(v6567)
  t716 = extract<63:56>(v6698)
  t717 = extract<55:48>(v6698)
  t718 = extract<47:40>(v6698)
  t719 = extract<39:32>(v6698)
  t720 = extract<31:24>(v6698)
  t721 = extract<23:16>(v6698)
  t722 = extract<15:8>(v6698)
  t723 = extract<63:56>(v6689)
  t724 = extract<55:48>(v6689)
  t725 = extract<47:40>(v6689)
  t726 = extract<39:32>(v6689)
  t727 = extract<31:24>(v6689)
  t728 = extract<23:16>(v6689)
  t729 = extract<15:8>(v6689)
  t730 = extract<63:56>(v6589)
  t731 = extract<55:48>(v6589)
  t732 = extract<47:40>(v6589)
  t733 = extract<39:32>(v6589)
  t734 = extract<31:24>(v6589)
  t735 = extract<23:16>(v6589)
  t736 = extract<15:8>(v6589)
  t737 = extract<63:56>(v6591)
  t738 = extract<55:48>(v6591)
  t739 = extract<47:40>(v6591)
  t740 = extract<39:32>(v6591)
  t741 = extract<31:24>(v6591)
  t742 = extract<23:16>(v6591)
  t743 = extract<15:8>(v6591)
  t744 = extract<63:56>(v6692)
  t745 = extract<55:48>(v6692)
  t746 = extract<47:40>(v6692)
  t747 = extract<39:32>(v6692)
  t748 = extract<31:24>(v6692)
  t749 = extract<23:16>(v6692)
  t750 = extract<15:8>(v6692)
  t751 = extract<63:56>(v7046)
  t752 = extract<55:48>(v7046)
  t753 = extract<47:40>(v7046)
  t754 = extract<39:32>(v7046)
  t755 = extract<31:24>(v7046)
  t756 = extract<23:16>(v7046)
  t757 = extract<15:8>(v7046)
  t758 = extract<63:56>(v6695)
  t759 = extract<55:48>(v6695)
  t760 = extract<47:40>(v6695)
  t761 = extract<39:32>(v6695)
  t762 = extract<31:24>(v6695)
  t763 = extract<23:16>(v6695)
  t764 = extract<15:8>(v6695)
  t765 = extract<63:56>(v6611)
  t766 = extract<55:48>(v6611)
  t767 = extract<47:40>(v6611)
  t768 = extract<39:32>(v6611)
  t769 = extract<31:24>(v6611)
  t770 = extract<23:16>(v6611)
  t771 = extract<15:8>(v6611)
  t772 = extract<63:56>(v8466)
  t773 = extract<55:48>(v8466)
  t774 = extract<47:40>(v8466)
  t775 = extract<39:32>(v8466)
  t776 = extract<31:24>(v8466)
  t777 = extract<23:16>(v8466)
  t778 = extract<15:8>(v8466)
  t779 = extract<63:56>(v8583)
  t780 = extract<55:48>(v8583)
  t781 = extract<47:40>(v8583)
  t782 = extract<39:32>(v8583)
  t783 = extract<31:24>(v8583)
  t784 = extract<23:16>(v8583)
  t785 = extract<15:8>(v8583)
  t786 = extract<63:56>(v8596)
  t787 = extract<55:48>(v8596)
  t788 = extract<47:40>(v8596)
  t789 = extract<39:32>(v8596)
  t790 = extract<31:24>(v8596)
  t791 = extract<23:16>(v8596)
  t792 = extract<15:8>(v8596)
  t793 = (extract<31:0>(v8498) & 0x1)
  t794 = extract<63:56>(v8627)
  t795 = extract<55:48>(v8627)
  t796 = extract<47:40>(v8627)
  t797 = extract<39:32>(v8627)
  t798 = extract<31:24>(v8626)
  t799 = extract<23:16>(v8626)
  t800 = extract<15:8>(v8626)
  t801 = extract<63:56>(v8715)
  t802 = extract<55:48>(v8715)
  t803 = extract<47:40>(v8715)
  t804 = extract<39:32>(v8715)
  t805 = extract<31:24>(v8715)
  t806 = extract<23:16>(v8715)
  t807 = extract<15:8>(v8715)
  t808 = extract<63:56>(v8778)
  t809 = extract<55:48>(v8778)
  t810 = extract<47:40>(v8778)
  t811 = extract<39:32>(v8778)
  t812 = extract<31:24>(v8778)
  t813 = extract<23:16>(v8778)
  t814 = extract<15:8>(v8778)
  t815 = (v9508 - v9515)
  t816 = (((v9446 == 1) ? 0x1 : 0x0) & 0x1)
  t817 = zext<?>(v9576)
  t818 = (extract<31:0>(v9534) & v9577)
  t819 = extract<63:56>(v9581)
  t820 = extract<55:48>(v9581)
  t821 = extract<47:40>(v9581)
  t822 = extract<39:32>(v9581)
  t823 = extract<31:24>(v9580)
  t824 = extract<23:16>(v9580)
  t825 = extract<15:8>(v9580)
  t826 = extract<63:56>(v9934)
  t827 = extract<55:48>(v9934)
  t828 = extract<47:40>(v9934)
  t829 = extract<39:32>(v9934)
  t830 = extract<31:24>(v9934)
  t831 = extract<23:16>(v9934)
  t832 = extract<15:8>(v9934)
  t833 = extract<63:56>(v10436)
  t834 = extract<55:48>(v10436)
  t835 = extract<47:40>(v10436)
  t836 = extract<39:32>(v10436)
  t837 = extract<31:24>(v10436)
  t838 = extract<23:16>(v10436)
  t839 = extract<15:8>(v10436)
  t840 = (extract<31:0>(v10564) & extract<31:0>(v10562))
  t841 = extract<63:56>(v10574)
  t842 = extract<55:48>(v10574)
  t843 = extract<47:40>(v10574)
  t844 = extract<39:32>(v10574)
  t845 = extract<31:24>(v10574)
  t846 = extract<23:16>(v10574)
  t847 = extract<15:8>(v10574)
  t848 = extract<63:56>((v9581 | v10592))
  t849 = extract<55:48>((v9581 | v10592))
  t850 = extract<47:40>((v9581 | v10592))
  t851 = extract<39:32>((v9581 | v10592))
  t852 = extract<31:24>((v9581 | v10592))
  t853 = extract<23:16>((v9581 | v10592))
  t854 = extract<15:8>((v9581 | v10592))
  t855 = extract<63:56>(v10612)
  t856 = extract<55:48>(v10612)
  t857 = extract<47:40>(v10612)
  t858 = extract<39:32>(v10612)
  t859 = extract<31:24>(v10612)
  t860 = extract<23:16>(v10612)
  t861 = extract<15:8>(v10612)
  t862 = extract<63:56>(v10630)
  t863 = extract<55:48>(v10630)
  t864 = extract<47:40>(v10630)
  t865 = extract<39:32>(v10630)
  t866 = extract<31:24>(v10630)
  t867 = extract<23:16>(v10630)
  t868 = extract<15:8>(v10630)
  t869 = extract<63:56>(v10645)
  t870 = extract<55:48>(v10645)
  t871 = extract<47:40>(v10645)
  t872 = extract<39:32>(v10645)
  t873 = extract<31:24>(v10645)
  t874 = extract<23:16>(v10645)
  t875 = extract<15:8>(v10645)
  t876 = extract<31:0>(v8162)
  t877 = (v10666 & 0x1ffffff)
  t878 = (v10677 & 0xaa3061)
  t879 = (v10680 + v10680)
  t880 = extract<31:0>((0x1aa3061 + v8162))
  t881 = (v10697 & 0x1ffffff)
  t882 = -(v10688)
  t883 = extract<31:0>((v10709 + v8162))
  t884 = (v10717 + 0x1aa3061)
  t885 = (v10720 & 0x1ffffff)
  t886 = extract<31:0>(v10739)
  t887 = (v10746 & 0x1ffffff)
  t888 = (extract<31:0>(v10759) & 0x16fa17b)
  t889 = (v10729 - v10700)
  t890 = (v10700 - v10669)
  t891 = ((extract<31:0>(v10739) + 0xb7d0bd) + zext<?>(v10793))
  t892 = (v10799 - v10766)
  t893 = (v10810 - extract<31:0>(v10789))
  t894 = (v10819 & 0x1ffffff)
  t895 = (v10799 & 0x1ffffff)
  t896 = (extract<31:0>(v10869) & 0x2a3a)
  t897 = (v10766 + extract<31:0>(v10789))
  t898 = -(v10884)
  t899 = (v10893 & 0x1ffffff)
  t900 = (extract<31:0>(v10916) & extract<31:0>(v10789))
  t901 = (v10844 - v10852)
  t902 = (extract<31:0>(v10941) | v10918)
  t903 = (v10943 | v10876)
  t904 = (v10852 - v10749)
  t905 = (extract<31:0>(v10967) - v10951)
  t906 = (v10975 + 0x151d)
  t907 = extract<63:56>(v11017)
  t908 = extract<55:48>(v11017)
  t909 = extract<47:40>(v11017)
  t910 = extract<39:32>(v11017)
  t911 = extract<31:24>(v11017)
  t912 = extract<23:16>(v11017)
  t913 = extract<15:8>(v11017)
  t914 = extract<63:56>(v11140)
  t915 = extract<55:48>(v11140)
  t916 = extract<47:40>(v11140)
  t917 = extract<39:32>(v11140)
  t918 = extract<31:24>(v11140)
  t919 = extract<23:16>(v11140)
  t920 = extract<15:8>(v11140)
  t921 = extract<63:56>(v11155)
  t922 = extract<55:48>(v11155)
  t923 = extract<47:40>(v11155)
  t924 = extract<39:32>(v11155)
  t925 = extract<31:24>(v11155)
  t926 = extract<23:16>(v11155)
  t927 = extract<15:8>(v11155)
  t928 = extract<63:56>(v11395)
  t929 = extract<55:48>(v11395)
  t930 = extract<47:40>(v11395)
  t931 = extract<39:32>(v11395)
  t932 = extract<31:24>(v11395)
  t933 = extract<23:16>(v11395)
  t934 = extract<15:8>(v11395)
  t935 = extract<63:56>(v11497)
  t936 = extract<55:48>(v11497)
  t937 = extract<47:40>(v11497)
  t938 = extract<39:32>(v11497)
  t939 = extract<31:24>(v11497)
  t940 = extract<23:16>(v11497)
  t941 = extract<15:8>(v11497)
  t942 = extract<63:56>(v11487)
  t943 = extract<55:48>(v11487)
  t944 = extract<47:40>(v11487)
  t945 = extract<39:32>(v11487)
  t946 = extract<31:24>(v11487)
  t947 = extract<23:16>(v11487)
  t948 = extract<15:8>(v11487)
  t949 = extract<63:56>(v11537)
  t950 = extract<55:48>(v11537)
  t951 = extract<47:40>(v11537)
  t952 = extract<39:32>(v11537)
  t953 = extract<31:24>(v11537)
  t954 = extract<23:16>(v11537)
  t955 = extract<15:8>(v11537)
  t956 = extract<63:56>(v11568)
  t957 = extract<55:48>(v11568)
  t958 = extract<47:40>(v11568)
  t959 = extract<39:32>(v11568)
  t960 = extract<31:24>(v11568)
  t961 = extract<23:16>(v11568)
  t962 = extract<15:8>(v11568)
  t963 = extract<63:56>(v11683)
  t964 = extract<55:48>(v11683)
  t965 = extract<47:40>(v11683)
  t966 = extract<39:32>(v11683)
  t967 = extract<31:24>(v11683)
  t968 = extract<23:16>(v11683)
  t969 = extract<15:8>(v11683)
  t970 = extract<63:56>(v11746)
  t971 = extract<55:48>(v11746)
  t972 = extract<47:40>(v11746)
  t973 = extract<39:32>(v11746)
  t974 = extract<31:24>(v11746)
  t975 = extract<23:16>(v11746)
  t976 = extract<15:8>(v11746)
  t977 = extract<63:56>(v11914)
  t978 = extract<55:48>(v11914)
  t979 = extract<47:40>(v11914)
  t980 = extract<39:32>(v11914)
  t981 = extract<31:24>(v11914)
  t982 = extract<23:16>(v11914)
  t983 = extract<15:8>(v11914)
  t984 = extract<63:56>(v11946)
  t985 = extract<55:48>(v11946)
  t986 = extract<47:40>(v11946)
  t987 = extract<39:32>(v11946)
  t988 = extract<31:24>(v11946)
  t989 = extract<23:16>(v11946)
  t990 = extract<15:8>(v11946)
  t991 = extract<63:56>(v11944)
  t992 = extract<55:48>(v11944)
  t993 = extract<47:40>(v11944)
  t994 = extract<39:32>(v11944)
  t995 = extract<31:24>(v11944)
  t996 = extract<23:16>(v11944)
  t997 = extract<15:8>(v11944)
  t998 = extract<7:0>(v12165)
  t999 = (0x2 * extract<7:0>(v12165))
  t1000 = (0x3 * extract<7:0>(v12165))
  t1001 = (0x4 * extract<7:0>(v12165))
  t1002 = (0x5 * extract<7:0>(v12165))
  t1003 = (0x6 * extract<7:0>(v12165))
  t1004 = (0x7 * extract<7:0>(v12165))
  t1005 = (0x8 * extract<7:0>(v12165))
  t1006 = (0x9 * extract<7:0>(v12165))
  t1007 = (0xa * extract<7:0>(v12165))
  t1008 = (0xb * extract<7:0>(v12165))
  t1009 = (0xc * extract<7:0>(v12165))
  t1010 = (0xd * extract<7:0>(v12165))
  t1011 = (0xe * extract<7:0>(v12165))
  t1012 = (0xf * extract<7:0>(v12165))
  t1013 = (0x10 * extract<7:0>(v12165))
  t1014 = (0x11 * extract<7:0>(v12165))
  t1015 = (0x12 * extract<7:0>(v12165))
  t1016 = (0x13 * extract<7:0>(v12165))
  t1017 = (0x14 * extract<7:0>(v12165))
  t1018 = (0x15 * extract<7:0>(v12165))
  t1019 = (0x16 * extract<7:0>(v12165))
  t1020 = (0x17 * extract<7:0>(v12165))
  t1021 = (0x18 * extract<7:0>(v12165))
  t1022 = (0x19 * extract<7:0>(v12165))
  t1023 = (0x1a * extract<7:0>(v12165))
  t1024 = (0x1b * extract<7:0>(v12165))
  t1025 = (0x1c * extract<7:0>(v12165))
  t1026 = (0x1d * extract<7:0>(v12165))
  t1027 = (0x1e * extract<7:0>(v12165))
  t1028 = (0x1f * extract<7:0>(v12165))
  t1029 = (0x20 * extract<7:0>(v12165))
  t1030 = (0x21 * extract<7:0>(v12165))
  t1031 = (0x22 * extract<7:0>(v12165))
  t1032 = (0x23 * extract<7:0>(v12165))
  t1033 = (0x24 * extract<7:0>(v12165))
  t1034 = (0x25 * extract<7:0>(v12165))
  t1035 = (0x26 * extract<7:0>(v12165))
  t1036 = (0x27 * extract<7:0>(v12165))
  t1037 = (0x28 * extract<7:0>(v12165))
  t1038 = (0x29 * extract<7:0>(v12165))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14149e250: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f58e6f: mov rbp, rsp
    rbp = v2770;

    // 0x141f58e79: mov r14, r12
    r14 = v2673;

    // 0x141f58e7c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141f58e81: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141f58e8d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141f58eb3: mov r15, r9
    r15 = v2841;

    // 0x141f58eb6: sub r15, rsi
    r15 = t1;

    // 0x141f58ede: mov rsi, rax
    rsi = v2794;

    // 0x141f58ee1: xor rsi, r10
    rsi = t2;

    // 0x141f58ee4: imul rsi, r10
    rsi = t3;

    // 0x141f58ee8: mov rcx, rsi
    rcx = v2898;

    // 0x141f58eeb: shr rcx, 0x3c
    rcx = t4;

    // 0x141f58eef: mov rdi, rsi
    rdi = v2898;

    // 0x141f58ef2: shr rdi, 0x20
    rdi = t5;

    // 0x141f58ef6: shr rdi, cl
    rdi = t6;

    // 0x141f58ef9: xor rdi, rsi
    rdi = t7;

    // 0x141f58f06: mov rbx, rax
    rbx = v2794;

    // 0x141f58f09: xor rbx, r11
    rbx = t8;

    // 0x141f58f0c: imul rbx, r11
    rbx = t9;

    // 0x141f58f10: mov rcx, rbx
    rcx = v2945;

    // 0x141f58f13: shr rcx, 0x3c
    rcx = t10;

    // 0x141f58f17: mov r12, rbx
    r12 = v2945;

    // 0x141f58f1a: shr r12, 0x20
    r12 = t11;

    // 0x141f58f1e: shr r12, cl
    r12 = t12;

    // 0x141f58f21: imul rdi, r10
    rdi = t13;

    // 0x141f58f25: xor r12, rbx
    r12 = t14;

    // 0x141f58f28: imul r12, r11
    r12 = t15;

    // 0x141f58f2c: xor rdi, r12
    rdi = t16;

    // 0x141f58f3b: xor rdx, rdi
    rdx = t17;

    // 0x141f58f42: setne cl
    rcx = t18;

    // 0x141f58f57: mov r10, rax
    r10 = v2794;

    // 0x141f58f5a: xor r10, rdi
    r10 = t19;

    // 0x141f58f5d: imul r10, rdi
    r10 = t20;

    // 0x141f58f61: mov rcx, r10
    rcx = v3058;

    // 0x141f58f64: shr rcx, 0x3c
    rcx = t21;

    // 0x141f58f68: mov r11, r10
    r11 = v3058;

    // 0x141f58f6b: shr r11, 0x20
    r11 = t22;

    // 0x141f58f6f: shr r11, cl
    r11 = t23;

    // 0x141f58f72: xor r11, r10
    r11 = t24;

    // 0x141f58f75: imul r11, rdi
    r11 = t25;

    // 0x141f58f79: xor r11, r12
    r11 = t26;

    // 0x141f58f88: xor rdx, r11
    rdx = t27;

    // 0x141f58f8f: setne cl
    rcx = t28;

    // 0x141f58fa0: mov r10, rax
    r10 = v2794;

    // 0x141f58fa3: xor r10, rdi
    r10 = t29;

    // 0x141f58fa6: imul r10, rdi
    r10 = t30;

    // 0x141f58faa: mov rcx, r10
    rcx = v3156;

    // 0x141f58fad: shr rcx, 0x3c
    rcx = t31;

    // 0x141f58fb1: mov r11, r10
    r11 = v3156;

    // 0x141f58fb4: shr r11, 0x20
    r11 = t32;

    // 0x141f58fb8: shr r11, cl
    r11 = t33;

    // 0x141f58fbb: xor r11, r10
    r11 = t34;

    // 0x141f58fbe: imul r11, rdi
    r11 = t35;

    // 0x141f58fc2: xor r11, r12
    r11 = t36;

    // 0x141f58fd1: xor rcx, r11
    rcx = t37;

    // 0x141f58fd8: setne al
    rax = t38;

    // 0x141f58fec: seta bl
    rbx = t39;

    // 0x141f58fef: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x141f59000: mov r10, rsi
    r10 = v3255;

    // 0x141f59003: xor r10, rdi
    r10 = t40;

    // 0x141f59006: imul r10, rdi
    r10 = t41;

    // 0x141f5900a: mov rcx, r10
    rcx = v3268;

    // 0x141f5900d: shr rcx, 0x3c
    rcx = t42;

    // 0x141f59011: mov rdx, r10
    rdx = v3268;

    // 0x141f59014: shr rdx, 0x20
    rdx = t43;

    // 0x141f59018: shr rdx, cl
    rdx = t44;

    // 0x141f59025: mov rax, rsi
    rax = v3255;

    // 0x141f59028: xor rax, r11
    rax = t45;

    // 0x141f5902b: imul rax, r11
    rax = t46;

    // 0x141f5902f: mov rcx, rax
    rcx = v3308;

    // 0x141f59032: shr rcx, 0x3c
    rcx = t47;

    // 0x141f59036: mov r13, rax
    r13 = v3308;

    // 0x141f59039: shr r13, 0x20
    r13 = t48;

    // 0x141f5903d: shr r13, cl
    r13 = t49;

    // 0x141f59040: xor rdx, r10
    rdx = t50;

    // 0x141f59043: imul rdx, rdi
    rdx = t51;

    // 0x141f59047: xor r13, rax
    r13 = t52;

    // 0x141f5904a: imul r13, r11
    r13 = t53;

    // 0x141f5904e: xor r13, rdx
    r13 = t54;

    // 0x141f5905b: xor rax, r13
    rax = t55;

    // 0x141f5906c: mov r10, rsi
    r10 = v3255;

    // 0x141f5906f: xor r10, rdi
    r10 = t56;

    // 0x141f59072: imul r10, rdi
    r10 = t57;

    // 0x141f59076: mov rcx, r10
    rcx = v3397;

    // 0x141f59079: shr rcx, 0x3c
    rcx = t58;

    // 0x141f5907d: mov r11, r10
    r11 = v3397;

    // 0x141f59080: shr r11, 0x20
    r11 = t59;

    // 0x141f59084: shr r11, cl
    r11 = t60;

    // 0x141f59087: xor r11, r10
    r11 = t61;

    // 0x141f5908a: imul r11, rdi
    r11 = t62;

    // 0x141f5908e: xor r11, rdx
    r11 = t63;

    // 0x141f5909f: xor rcx, r11
    rcx = t64;

    // 0x141f590a8: or rcx, rax
    rcx = t65;

    // 0x141f590ab: sete al
    rax = t66;

    // 0x141f590b8: xor rsi, r10
    rsi = t67;

    // 0x141f590bb: imul rsi, r10
    rsi = t68;

    // 0x141f590bf: mov rcx, rsi
    rcx = v3491;

    // 0x141f590c2: shr rcx, 0x3c
    rcx = t69;

    // 0x141f590c6: mov r13, rsi
    r13 = v3491;

    // 0x141f590c9: shr r13, 0x20
    r13 = t70;

    // 0x141f590cd: shr r13, cl
    r13 = t71;

    // 0x141f590d0: xor r13, rsi
    r13 = t72;

    // 0x141f590d3: imul r13, r10
    r13 = t73;

    // 0x141f590d7: and al, bl
    rax = t74;

    // 0x141f590d9: xor r13, rdx
    r13 = t75;

    // 0x141f590ee: sete cl
    rcx = t76;

    // 0x141f590fa: mov rax, qword ptr [rbp - 0x48]
    rax = v3230;

    // 0x141f590fe: or rax, qword ptr [rbp - 0x50]
    rax = t77;

    // 0x141f59102: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3023;

    // 0x141f59106: or rdx, rax
    rdx = t78;

    // 0x141f59111: mov rax, rcx
    rax = v3561;

    // 0x141f59114: or rax, rdi
    rax = v3597;

    // 0x141f5911b: or rdx, qword ptr [rbp - 0x60]
    rdx = t79;

    // 0x141f5911f: or rdx, rax
    rdx = v3630;

    // 0x141f59133: imul rax, rdx
    rax = t80;

    // 0x141f59141: add rcx, rax
    rcx = t81;

    // 0x141f5915a: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x141f59161: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x141f5916c: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x141f59182: mov rdx, qword ptr [r14 + 0xa8]
    rdx = v2315;

    // 0x141f59190: mov rdi, qword ptr [r14 + 0xc0]
    rdi = v2390;

    // 0x141f5919e: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x141f591ac: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x141f591cf: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x141f591dd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2796;

    // 0x141f591ed: mov rcx, r9
    rcx = v2841;

    // 0x141f591f3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2828;

    // 0x141f591fb: movzx ecx, word ptr [rcx + r10]
    rcx = t82;

    // 0x141f59204: mov rcx, r9
    rcx = v2841;

    // 0x141f59207: sub rcx, rax
    rcx = t83;

    // 0x141f5921c: mov rcx, r8
    rcx = v2809;

    // 0x141f59239: add r8, rax
    r8 = v3902;

    // 0x141f59249: mov r13, rcx
    r13 = v3893;

    // 0x141f59266: mov r10, r14
    r10 = v3889;

    // 0x141f59269: xor r10, rdx
    r10 = v3969;

    // 0x141f59270: mov rcx, r10
    rcx = v3980;

    // 0x141f59277: mov rdi, r10
    rdi = v3980;

    // 0x141f5928b: mov r11, r14
    r11 = v3889;

    // 0x141f5928e: xor r11, rax
    r11 = v4009;

    // 0x141f59295: mov rcx, r11
    rcx = v4020;

    // 0x141f5929c: mov rbx, r11
    rbx = v4020;

    // 0x141f592ce: mov r10, r14
    r10 = v3889;

    // 0x141f592d1: xor r10, rax
    r10 = v4088;

    // 0x141f592d8: mov rcx, r10
    rcx = v4099;

    // 0x141f592df: mov r11, r10
    r11 = v4099;

    // 0x141f5930a: mov r11, r14
    r11 = v3889;

    // 0x141f59314: xor r11, r10
    r11 = v4155;

    // 0x141f5931b: mov rcx, r11
    rcx = v4177;

    // 0x141f59322: mov rbx, r11
    rbx = v4177;

    // 0x141f59355: mov r10, r14
    r10 = v3889;

    // 0x141f59358: xor r10, rax
    r10 = v4249;

    // 0x141f5935f: mov rcx, r10
    rcx = v4260;

    // 0x141f59366: mov r11, r10
    r11 = v4260;

    // 0x141f5938c: mov r11, rcx
    r11 = v4324;

    // 0x141f59399: mov r14, qword ptr [rbp - 0x10]
    r14 = v3255;

    // 0x141f5939d: mov rdi, r14
    rdi = v4330;

    // 0x141f593a0: xor rdi, rax
    rdi = t84;

    // 0x141f593a3: imul rdi, rax
    rdi = t85;

    // 0x141f593a7: mov rcx, rdi
    rcx = v4341;

    // 0x141f593aa: shr rcx, 0x3c
    rcx = t86;

    // 0x141f593ae: mov r10, rdi
    r10 = v4341;

    // 0x141f593b1: shr r10, 0x20
    r10 = t87;

    // 0x141f593b5: shr r10, cl
    r10 = t88;

    // 0x141f593d0: xor r10, rdi
    r10 = t89;

    // 0x141f593d3: imul r10, rax
    r10 = t90;

    // 0x141f593e1: mov r8, r14
    r8 = v4330;

    // 0x141f593e4: xor r8, rax
    r8 = t91;

    // 0x141f593e7: imul r8, rax
    r8 = t92;

    // 0x141f593eb: mov rcx, r8
    rcx = v4423;

    // 0x141f593ee: shr rcx, 0x3c
    rcx = t93;

    // 0x141f593f2: mov rdi, r8
    rdi = v4423;

    // 0x141f593f5: shr rdi, 0x20
    rdi = t94;

    // 0x141f593f9: shr rdi, cl
    rdi = t95;

    // 0x141f593fc: xor rdi, r8
    rdi = t96;

    // 0x141f593ff: imul rdi, rax
    rdi = t97;

    // 0x141f59403: xor r10, rdi
    r10 = t98;

    // 0x141f59410: mov r8, r14
    r8 = v4330;

    // 0x141f59413: xor r8, rax
    r8 = t99;

    // 0x141f59416: imul r8, rax
    r8 = t100;

    // 0x141f5941a: mov rcx, r8
    rcx = v4481;

    // 0x141f5941d: shr rcx, 0x3c
    rcx = t101;

    // 0x141f59421: mov r9, r8
    r9 = v4481;

    // 0x141f59424: shr r9, 0x20
    r9 = t102;

    // 0x141f59428: shr r9, cl
    r9 = t103;

    // 0x141f59435: xor rcx, r10
    rcx = t104;

    // 0x141f59438: xor r9, r8
    r9 = t105;

    // 0x141f5943b: imul r9, rax
    r9 = t106;

    // 0x141f5943f: xor r9, rdi
    r9 = t107;

    // 0x141f5944c: xor rax, r9
    rax = t108;

    // 0x141f59456: mov r11, r13
    r11 = v3949;

    // 0x141f59466: sub r8, rsi
    r8 = v4561;

    // 0x141f5946d: or rax, rcx
    rax = t109;

    // 0x141f59470: sete dl
    rdx = t110;

    // 0x141f5947d: mov rbx, r14
    rbx = v4330;

    // 0x141f59480: xor rbx, r10
    rbx = t111;

    // 0x141f59483: imul rbx, r10
    rbx = t112;

    // 0x141f59487: mov rcx, rbx
    rcx = v4595;

    // 0x141f5948a: shr rcx, 0x3c
    rcx = t113;

    // 0x141f5948e: mov r13, rbx
    r13 = v4595;

    // 0x141f59491: shr r13, 0x20
    r13 = t114;

    // 0x141f59495: shr r13, cl
    r13 = t115;

    // 0x141f59498: xor r13, rbx
    r13 = t116;

    // 0x141f5949b: imul r13, r10
    r13 = t117;

    // 0x141f594a2: xor r13, rdi
    r13 = t118;

    // 0x141f594b4: sete cl
    rcx = t119;

    // 0x141f594b7: mov r10, rcx
    r10 = v4666;

    // 0x141f594c8: xor r14, rbx
    r14 = t120;

    // 0x141f594cb: imul r14, rbx
    r14 = t121;

    // 0x141f594cf: mov rcx, r14
    rcx = v4681;

    // 0x141f594d2: shr rcx, 0x3c
    rcx = t122;

    // 0x141f594d6: mov r15, r14
    r15 = v4681;

    // 0x141f594d9: shr r15, 0x20
    r15 = t123;

    // 0x141f594dd: shr r15, cl
    r15 = t124;

    // 0x141f594e3: xor r15, r14
    r15 = t125;

    // 0x141f594e6: imul r15, rbx
    r15 = t126;

    // 0x141f594ea: xor r15, rdi
    r15 = t127;

    // 0x141f594f1: add r8, rsi
    r8 = v4546;

    // 0x141f594f4: mov rax, r15
    rax = v4728;

    // 0x141f594f7: sub rax, r8
    rax = v4754;

    // 0x141f59504: add rdi, rax
    rdi = t128;

    // 0x141f5950b: mov r15, r10
    r15 = v4710;

    // 0x141f59527: mov rbx, rdx
    rbx = v4808;

    // 0x141f5952a: add rdi, r8
    rdi = v4746;

    // 0x141f5952d: mov r8, qword ptr [rbp - 0x28]
    r8 = v3114;

    // 0x141f59531: or r8, qword ptr [rbp - 8]
    r8 = t129;

    // 0x141f5954c: sub rdx, rdi
    rdx = v4851;

    // 0x141f5955c: or r8, qword ptr [rbp - 0x20]
    r8 = t130;

    // 0x141f59560: sete al
    rax = t131;

    // 0x141f5956d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x141f59571: xor r13, r14
    r13 = t132;

    // 0x141f59574: imul r13, r14
    r13 = t133;

    // 0x141f59578: mov rcx, r13
    rcx = v4905;

    // 0x141f5957b: shr rcx, 0x3c
    rcx = t134;

    // 0x141f5957f: mov r8, r13
    r8 = v4905;

    // 0x141f59582: shr r8, 0x20
    r8 = t135;

    // 0x141f59586: shr r8, cl
    r8 = t136;

    // 0x141f5958b: xor r8, r13
    r8 = t137;

    // 0x141f5958e: imul r8, r14
    r8 = t138;

    // 0x141f59592: xor r8, r12
    r8 = t139;

    // 0x141f59595: mov r14, r8
    r14 = v4952;

    // 0x141f595a6: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t140;

    // 0x141f595b8: add r10, rcx
    r10 = t141;

    // 0x141f595bb: sub r14, rdi
    r14 = v4959;

    // 0x141f595be: sub r14, rdx
    r14 = v4988;

    // 0x141f595c1: mov r13, qword ptr [rbp - 0x10]
    r13 = v3255;

    // 0x141f595c5: imul r10, r13
    r10 = t142;

    // 0x141f595d3: xor r13, rax
    r13 = t143;

    // 0x141f595d6: imul r13, rax
    r13 = t144;

    // 0x141f595da: mov rcx, r13
    rcx = v5019;

    // 0x141f595dd: shr rcx, 0x3c
    rcx = t145;

    // 0x141f595e1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2792;

    // 0x141f595e8: mov rsi, r13
    rsi = v5019;

    // 0x141f595eb: shr rsi, 0x20
    rsi = t146;

    // 0x141f595ef: shr rsi, cl
    rsi = t147;

    // 0x141f595fc: add rcx, r14
    rcx = t148;

    // 0x141f595ff: xor rsi, r13
    rsi = t149;

    // 0x141f59602: imul rsi, rax
    rsi = t150;

    // 0x141f59606: xor rsi, qword ptr [rbp - 0x38]
    rsi = t151;

    // 0x141f5960e: mov r8, rbx
    r8 = v4934;

    // 0x141f59620: add rax, rdi
    rax = v4812;

    // 0x141f59623: mov r14, rsi
    r14 = v5071;

    // 0x141f59626: sub r14, rdi
    r14 = v5116;

    // 0x141f59629: sub r14, rdx
    r14 = v5118;

    // 0x141f5962c: sub r14, rcx
    r14 = v5126;

    // 0x141f59639: sub rcx, rax
    rcx = v5142;

    // 0x141f59641: sub r14, rcx
    r14 = v5134;

    // 0x141f5964e: add rdi, r14
    rdi = t152;

    // 0x141f59651: add rax, qword ptr [rbp - 0x70]
    rax = v3697;

    // 0x141f59655: add rax, rcx
    rax = v5174;

    // 0x141f5966a: add rcx, rdi
    rcx = v5192;

    // 0x141f5966d: mov rsi, rcx
    rsi = v5204;

    // 0x141f5967e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3710;

    // 0x141f59685: imul rax, rcx
    rax = t153;

    // 0x141f59689: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3831;

    // 0x141f59690: sub rax, rdx
    rax = v5229;

    // 0x141f59693: mov rbx, r15
    rbx = v4778;

    // 0x141f59696: or r15, r9
    r15 = v4554;

    // 0x141f59699: mov rdi, r15
    rdi = v5245;

    // 0x141f596a0: sub rcx, rdx
    rcx = v5227;

    // 0x141f596a7: sub rcx, rdi
    rcx = v5258;

    // 0x141f596aa: sub rax, rdi
    rax = v5235;

    // 0x141f596ad: mov rdi, r8
    rdi = v5089;

    // 0x141f596b0: mov r8, qword ptr [rbp - 8]
    r8 = v4861;

    // 0x141f596b4: or rdi, r8
    rdi = v5286;

    // 0x141f596bb: add r11, rcx
    r11 = v5295;

    // 0x141f596be: sub rax, rcx
    rax = v5276;

    // 0x141f596c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3612;

    // 0x141f596c9: add rax, r11
    rax = v5299;

    // 0x141f596df: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3723;

    // 0x141f596e6: imul rax, rdx
    rax = t154;

    // 0x141f596ea: mov r14, qword ptr [rbp - 0x30]
    r14 = v3862;

    // 0x141f596ee: sub rax, r14
    rax = t155;

    // 0x141f596f1: mov r11, r15
    r11 = v5245;

    // 0x141f596f8: sub rdx, r14
    rdx = t156;

    // 0x141f596fb: add r14, r11
    r14 = v5359;

    // 0x141f596fe: sub rdx, r11
    rdx = v5375;

    // 0x141f59701: sub rax, r11
    rax = v5361;

    // 0x141f59708: add r14, rdx
    r14 = v5383;

    // 0x141f5970b: sub rax, rdx
    rax = v5399;

    // 0x141f59712: mov rsi, rcx
    rsi = v5315;

    // 0x141f59715: add rax, r14
    rax = v5411;

    // 0x141f5971d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4552;

    // 0x141f5972a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3736;

    // 0x141f59731: mov r11, rcx
    r11 = v5471;

    // 0x141f5975e: sub r13, rax
    r13 = v5511;

    // 0x141f5976c: add r13, rax
    r13 = v5505;

    // 0x141f5977f: lea r11, [rcx + r13]
    r11 = v5471;

    // 0x141f59790: add r11, rdi
    r11 = v5574;

    // 0x141f59793: sub r13, rdi
    r13 = v5596;

    // 0x141f5979a: add r13, r11
    r13 = v5604;

    // 0x141f597a2: mov rax, qword ptr [rbp - 0x48]
    rax = v3230;

    // 0x141f597a6: or al, byte ptr [rbp - 0x50]
    rax = t157;

    // 0x141f597a9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3023;

    // 0x141f597ad: or dil, al
    rdi = t158;

    // 0x141f597b4: mov r11, qword ptr [rbp - 0x60]
    r11 = v2874;

    // 0x141f597bb: movzx edi, dil
    rdi = t159;

    // 0x141f597bf: or edi, r11d
    rdi = t160;

    // 0x141f597c2: and edi, eax
    rdi = t161;

    // 0x141f597c9: mov rdx, rsi
    rdx = v5431;

    // 0x141f597cc: or rax, rsi
    rax = v5431;

    // 0x141f597d9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3749;

    // 0x141f597e8: add rdi, rcx
    rdi = v5712;

    // 0x141f597f3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3775;

    // 0x141f597fa: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3889;

    // 0x141f59801: sub rcx, rdi
    rcx = v5741;

    // 0x141f59804: or r9, r8
    r9 = v5286;

    // 0x141f59807: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4934;

    // 0x141f5980e: or r9, rsi
    r9 = v5760;

    // 0x141f59811: or r9, rdx
    r9 = v5701;

    // 0x141f59814: or r9, rbx
    r9 = v5243;

    // 0x141f5981b: add r9, rdi
    r9 = v5743;

    // 0x141f59826: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3682;

    // 0x141f5983f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3790;

    // 0x141f5984e: add rdi, r9
    rdi = v5821;

    // 0x141f59863: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3803;

    // 0x141f59872: add rdi, r9
    rdi = v5852;

    // 0x141f5988f: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x141f59893: and rax, r14
    rax = t162;

    // 0x141f59896: add rax, rax
    rax = t163;

    // 0x141f598a3: add rdi, r14
    rdi = t164;

    // 0x141f598a6: mov rdx, rdi
    rdx = v5913;

    // 0x141f598a9: sub rdi, rax
    rdi = t165;

    // 0x141f598b6: mov r11, r14
    r11 = v5894;

    // 0x141f598b9: and r11, r9
    r11 = t166;

    // 0x141f598bc: and rdx, r9
    rdx = t167;

    // 0x141f598bf: mov rax, r14
    rax = v5894;

    // 0x141f598c2: shr rax, 0x23
    rax = t168;

    // 0x141f598c6: shr r14, 0x22
    r14 = t169;

    // 0x141f598ca: and r14d, 0x71327b9
    r14 = t170;

    // 0x141f598d4: adc eax, 0
    rax = t171;

    // 0x141f598d7: and rdi, r9
    rdi = t172;

    // 0x141f598dd: sbb eax, r14d
    rax = t173;

    // 0x141f598e0: add eax, 0x138993dc
    rax = t174;

    // 0x141f598e5: shl rax, 0x23
    rax = t175;

    // 0x141f598e9: or rax, rdi
    rax = t176;

    // 0x141f598f6: mov r13, qword ptr [rbp - 0x108]
    r13 = v3816;

    // 0x141f598fd: imul rdi, r13
    rdi = t177;

    // 0x141f59901: sub rdi, rax
    rdi = t178;

    // 0x141f5990e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4383;

    // 0x141f59923: lea r11, [r9 + rcx]
    r11 = v6061;

    // 0x141f5992f: add rax, r15
    rax = v6030;

    // 0x141f5993c: imul rdx, r13
    rdx = t179;

    // 0x141f59940: sub r13, rax
    r13 = t180;

    // 0x141f59943: mov rcx, qword ptr [rbp - 8]
    rcx = v4861;

    // 0x141f5994b: add r15, r13
    r15 = v6097;

    // 0x141f5994e: sub rdi, r15
    rdi = v6045;

    // 0x141f59951: sub rdx, rax
    rdx = t181;

    // 0x141f59954: sub rdx, r13
    rdx = v6117;

    // 0x141f59957: add r13, rax
    r13 = v6073;

    // 0x141f5995a: mov r10, rsi
    r10 = v5760;

    // 0x141f59961: sub rdi, rdx
    rdi = v6109;

    // 0x141f59964: add r13, rdx
    r13 = v6133;

    // 0x141f59967: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3612;

    // 0x141f5996f: add r13, rdi
    r13 = v6155;

    // 0x141f59984: add rax, qword ptr [rbp - 0x18]
    rax = t182;

    // 0x141f5999a: sub rdx, rax
    rdx = v6202;

    // 0x141f599a1: add rdx, rax
    rdx = v6198;

    // 0x141f599a4: mov rax, rdx
    rax = v6216;

    // 0x141f599aa: mov rdi, rax
    rdi = v6226;

    // 0x141f599ad: mov r15, qword ptr [rbp - 0x70]
    r15 = v3697;

    // 0x141f599c5: sub rax, r8
    rax = v6226;

    // 0x141f599c8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3597;

    // 0x141f599d0: add rax, qword ptr [rbp - 0x38]
    rax = v5071;

    // 0x141f599d4: sub rax, rdi
    rax = v6274;

    // 0x141f599e1: add rsi, rax
    rsi = t183;

    // 0x141f599e9: add rdx, r15
    rdx = v6236;

    // 0x141f599ec: add rdx, r8
    rdx = v6304;

    // 0x141f599ef: add rdx, rdi
    rdx = v6312;

    // 0x141f599ff: add rax, rsi
    rax = v6330;

    // 0x141f59a29: add rax, qword ptr [rbp - 0x20]
    rax = t184;

    // 0x141f59a43: sub r9, r11
    r9 = v6057;

    // 0x141f59a50: add rdx, r9
    rdx = v6413;

    // 0x141f59a57: sub r9, rdx
    r9 = v6405;

    // 0x141f59a64: add rsi, r9
    rsi = v6435;

    // 0x141f59a6b: sub r9, rsi
    r9 = v6427;

    // 0x141f59a78: add r9, rcx
    r9 = v6457;

    // 0x141f59a7f: add rax, qword ptr [rbp - 0x110]
    rax = v3762;

    // 0x141f59a86: add rax, r11
    rax = v6471;

    // 0x141f59a89: add rax, rdx
    rax = v6479;

    // 0x141f59a8c: add rax, rsi
    rax = v6487;

    // 0x141f59a8f: add rax, r9
    rax = v6495;

    // 0x141f59aaa: pop rbp
    rbp = v2057;

    // 0x1404422ce: mov rsp, r12
    rsp = v5032;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5321;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5433;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5624;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5787;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5806;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v5831;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v5862;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5006;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6169;

    // 0x1400827b3: pop rbx
    rbx = v6605;

    // 0x1400827b4: pop rbp
    rbp = v6597;

    // 0x1400827b5: pop rdi
    rdi = v6607;

    // 0x1400827b6: pop rsi
    rsi = v6575;

    // 0x14038d0ae: pop rax
    rax = v6587;

    // 0x14038d0c9: pop rax
    rax = v6924;

    // 0x14038d18b: pop rbx
    rbx = v6689;

    // 0x14038d18c: pop rax
    rax = v6971;

    // 0x141caea81: mov rax, qword ptr [r12]
    rax = v7320;

    // 0x142231004: mov rbp, rsp
    rbp = v7439;

    // 0x14223100e: mov rcx, r12
    rcx = v7316;

    // 0x142231011: mov r12, qword ptr [r12 + 0xa8]
    r12 = v6958;

    // 0x14223101f: mov rdi, qword ptr [rcx + 0x1a8]
    rdi = v7400;

    // 0x142231026: mov r11, rcx
    r11 = v7461;

    // 0x142231044: mov r9, r12
    r9 = v7463;

    // 0x14223106c: imul r15, r10
    r15 = v7547;

    // 0x1422310c7: mov r14, qword ptr [r11 + 0xc0]
    r14 = v7033;

    // 0x1422310ec: mov rax, rdi
    rax = v7467;

    // 0x142231109: mov rsi, r13
    rsi = v7505;

    // 0x14223110f: mov rdi, r11
    rdi = v7702;

    // 0x142231120: imul rdi, r8
    rdi = v7712;

    // 0x142231135: mov r13, rax
    r13 = v7671;

    // 0x142231157: imul rcx, r10
    rcx = v7621;

    // 0x14223115b: mov r15, r11
    r15 = v7702;

    // 0x142231168: imul r15, r8
    r15 = v7825;

    // 0x14223116c: imul rdx, r10
    rdx = v7690;

    // 0x142231176: mov rdi, r11
    rdi = v7868;

    // 0x142231179: imul rdi, r8
    rdi = v7876;

    // 0x142231180: mov rcx, rsi
    rcx = v7882;

    // 0x1422311b9: imul rdx, rsi
    rdx = v7946;

    // 0x142231210: mov rax, qword ptr [rbp - 8]
    rax = v7528;

    // 0x142231217: imul rcx, rsi
    rcx = v8080;

    // 0x14223122f: mov rcx, r14
    rcx = v7638;

    // 0x14223124c: mov r10, qword ptr [rbp - 0x98]
    r10 = v7461;

    // 0x142231253: mov r13, qword ptr [r10 + 0x50]
    r13 = v6567;

    // 0x142231261: mov rdi, r13
    rdi = v8162;

    // 0x142231264: xor rdi, rdx
    rdi = t185;

    // 0x142231267: imul rdi, rdx
    rdi = t186;

    // 0x14223126b: mov rcx, rdi
    rcx = v8175;

    // 0x14223126e: shr rcx, 0x3c
    rcx = t187;

    // 0x142231272: mov rax, rdi
    rax = v8175;

    // 0x142231275: shr rax, 0x20
    rax = t188;

    // 0x142231279: shr rax, cl
    rax = t189;

    // 0x142231286: mov r14, r13
    r14 = v8162;

    // 0x142231289: xor r14, r12
    r14 = t190;

    // 0x14223128c: imul r14, r12
    r14 = t191;

    // 0x142231290: mov rcx, r14
    rcx = v8215;

    // 0x142231293: shr rcx, 0x3c
    rcx = t192;

    // 0x142231297: mov r9, r14
    r9 = v8215;

    // 0x14223129a: shr r9, 0x20
    r9 = t193;

    // 0x14223129e: shr r9, cl
    r9 = t194;

    // 0x1422312a1: xor rax, rdi
    rax = t195;

    // 0x1422312a4: imul rax, rdx
    rax = t196;

    // 0x1422312a8: xor r9, r14
    r9 = t197;

    // 0x1422312ab: imul r9, r12
    r9 = t198;

    // 0x1422312af: xor r9, rax
    r9 = t199;

    // 0x1422312bc: xor rdx, r9
    rdx = t200;

    // 0x1422312c9: mov r9, r13
    r9 = v8162;

    // 0x1422312cc: xor r9, rdi
    r9 = t201;

    // 0x1422312cf: imul r9, rdi
    r9 = t202;

    // 0x1422312d3: mov rcx, r9
    rcx = v8293;

    // 0x1422312d6: shr rcx, 0x3c
    rcx = t203;

    // 0x1422312da: mov r14, r9
    r14 = v8293;

    // 0x1422312dd: shr r14, 0x20
    r14 = t204;

    // 0x1422312e1: shr r14, cl
    r14 = t205;

    // 0x1422312e4: xor r14, r9
    r14 = t206;

    // 0x1422312e7: imul r14, rdi
    r14 = t207;

    // 0x1422312fb: xor r14, rax
    r14 = t208;

    // 0x14223130a: xor rdi, r14
    rdi = t209;

    // 0x14223130d: sete cl
    rcx = t210;

    // 0x14223131e: mov r14, r13
    r14 = v8162;

    // 0x142231321: xor r14, r9
    r14 = t211;

    // 0x142231324: imul r14, r9
    r14 = t212;

    // 0x142231328: mov rcx, r14
    rcx = v8410;

    // 0x14223132b: shr rcx, 0x3c
    rcx = t213;

    // 0x14223132f: mov r12, r14
    r12 = v8410;

    // 0x142231332: shr r12, 0x20
    r12 = t214;

    // 0x142231336: shr r12, cl
    r12 = t215;

    // 0x142231339: xor r12, r14
    r12 = t216;

    // 0x14223133c: imul r12, r9
    r12 = t217;

    // 0x142231340: xor r12, rax
    r12 = t218;

    // 0x14223134d: xor rax, r12
    rax = t219;

    // 0x142231350: or rax, rdx
    rax = t220;

    // 0x14223135a: or rdi, rax
    rdi = t221;

    // 0x14223135d: setne r14b
    r14 = t222;

    // 0x142231361: mov rax, qword ptr [r10 + 0xf0]
    rax = v7049;

    // 0x142231372: mov rdi, rax
    rdi = v8500;

    // 0x142231375: mov r9, rax
    r9 = v8500;

    // 0x142231378: xor rdi, rdx
    rdi = v8502;

    // 0x14223137f: mov rcx, rdi
    rcx = v8515;

    // 0x142231386: mov rax, rdi
    rax = v8515;

    // 0x142231390: mov rcx, qword ptr [r10]
    rcx = v7353;

    // 0x14223139a: mov rcx, qword ptr [r10 + 8]
    rcx = v6555;

    // 0x1422313a2: mov rcx, qword ptr [r10 + 0x48]
    rcx = v6565;

    // 0x1422313ad: mov rcx, qword ptr [r10 + 0x158]
    rcx = v6695;

    // 0x1422313bb: mov rcx, qword ptr [r10 + 0x170]
    rcx = v6611;

    // 0x1422313c9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7789;

    // 0x1422313d0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7720;

    // 0x1422313d4: mov r8, qword ptr [rbp - 0x38]
    r8 = v7750;

    // 0x1422313dc: and r14d, dword ptr [rbp - 0x10]
    r14 = t223;

    // 0x1422313f1: mov rdi, r9
    rdi = v8506;

    // 0x1422313f4: mov rbx, r9
    rbx = v8506;

    // 0x1422313f7: xor rdi, rdx
    rdi = v8645;

    // 0x1422313fe: mov rcx, rdi
    rcx = v8658;

    // 0x142231405: mov r9, rdi
    r9 = v8658;

    // 0x142231420: mov rdi, r14
    rdi = v8627;

    // 0x142231427: mov rdx, r14
    rdx = v8627;

    // 0x14223142a: imul rdx, rcx
    rdx = t224;

    // 0x142231435: mov r14, qword ptr [rbp - 0x28]
    r14 = v7774;

    // 0x142231439: mov r10, qword ptr [rbp - 0x40]
    r10 = v7600;

    // 0x142231456: imul rdx, rdi
    rdx = t225;

    // 0x142231464: add rcx, rdx
    rcx = t226;

    // 0x142231467: imul rcx, r14
    rcx = v8770;

    // 0x142231495: mov r14, rbx
    r14 = v8649;

    // 0x142231498: xor r14, r9
    r14 = v8829;

    // 0x14223149f: mov rcx, r14
    rcx = v8840;

    // 0x1422314a6: mov r12, r14
    r12 = v8840;

    // 0x1422314e6: mov r14, rbx
    r14 = v8649;

    // 0x1422314f0: xor r14, r9
    r14 = v8925;

    // 0x1422314f7: mov rcx, r14
    rcx = v8947;

    // 0x1422314fe: mov r12, r14
    r12 = v8947;

    // 0x142231508: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7650;

    // 0x14223150c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7833;

    // 0x142231514: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7969;

    // 0x142231518: mov rsi, qword ptr [rbp - 8]
    rsi = v8102;

    // 0x14223154a: mov r8, rdi
    r8 = v9068;

    // 0x142231557: mov rdi, rbx
    rdi = v8649;

    // 0x14223155a: xor rdi, rsi
    rdi = v9072;

    // 0x142231561: mov rcx, rdi
    rcx = v9083;

    // 0x142231568: mov r9, rdi
    r9 = v9083;

    // 0x142231579: mov r11, r8
    r11 = v9114;

    // 0x142231591: mov r8, r13
    r8 = v8162;

    // 0x142231594: xor r8, rsi
    r8 = t227;

    // 0x142231597: imul r8, rsi
    r8 = t228;

    // 0x14223159b: mov rcx, r8
    rcx = v9156;

    // 0x14223159e: shr rcx, 0x3c
    rcx = t229;

    // 0x1422315a2: mov rdi, r8
    rdi = v9156;

    // 0x1422315a5: shr rdi, 0x20
    rdi = t230;

    // 0x1422315a9: shr rdi, cl
    rdi = t231;

    // 0x1422315af: mov rbx, r9
    rbx = v9185;

    // 0x1422315b6: xor rdi, r8
    rdi = t232;

    // 0x1422315b9: imul rdi, rsi
    rdi = t233;

    // 0x1422315c7: mov r8, r13
    r8 = v8162;

    // 0x1422315ca: xor r8, rsi
    r8 = t234;

    // 0x1422315cd: imul r8, rsi
    r8 = t235;

    // 0x1422315d1: mov rcx, r8
    rcx = v9227;

    // 0x1422315d4: shr rcx, 0x3c
    rcx = t236;

    // 0x1422315d8: mov rax, r8
    rax = v9227;

    // 0x1422315db: shr rax, 0x20
    rax = t237;

    // 0x1422315df: shr rax, cl
    rax = t238;

    // 0x1422315e2: xor rax, r8
    rax = t239;

    // 0x1422315e5: imul rax, rsi
    rax = t240;

    // 0x1422315e9: xor rdi, rax
    rdi = t241;

    // 0x1422315f6: xor rsi, rdi
    rsi = t242;

    // 0x142231603: mov r8, r13
    r8 = v8162;

    // 0x142231606: xor r8, rdi
    r8 = t243;

    // 0x142231609: imul r8, rdi
    r8 = t244;

    // 0x14223160d: mov rcx, r8
    rcx = v9294;

    // 0x142231610: shr rcx, 0x3c
    rcx = t245;

    // 0x142231614: mov r9, r8
    r9 = v9294;

    // 0x142231617: shr r9, 0x20
    r9 = t246;

    // 0x14223161b: shr r9, cl
    r9 = t247;

    // 0x14223161e: xor r9, r8
    r9 = t248;

    // 0x142231621: imul r9, rdi
    r9 = t249;

    // 0x142231625: xor r9, rax
    r9 = t250;

    // 0x142231632: xor rcx, r9
    rcx = t251;

    // 0x142231635: sub rdx, qword ptr [rbp - 0x10]
    rdx = t252;

    // 0x142231646: add r8, rdx
    r8 = t253;

    // 0x142231651: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7774;

    // 0x142231657: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7909;

    // 0x14223165e: sub rdx, r8
    rdx = v9350;

    // 0x14223166b: add r9, rdx
    r9 = t254;

    // 0x142231676: imul r9, r8
    r9 = v9414;

    // 0x14223167a: mov r10, r9
    r10 = v9435;

    // 0x14223167d: or rcx, rsi
    rcx = t255;

    // 0x142231680: sete bl
    rbx = t256;

    // 0x142231683: and bl, dil
    rbx = t257;

    // 0x142231690: mov r8, r13
    r8 = v8162;

    // 0x142231693: xor r8, rsi
    r8 = t258;

    // 0x142231696: imul r8, rsi
    r8 = t259;

    // 0x14223169a: mov rcx, r8
    rcx = v9468;

    // 0x14223169d: shr rcx, 0x3c
    rcx = t260;

    // 0x1422316a1: mov r11, r8
    r11 = v9468;

    // 0x1422316a4: shr r11, 0x20
    r11 = t261;

    // 0x1422316a8: shr r11, cl
    r11 = t262;

    // 0x1422316ab: xor r11, r8
    r11 = t263;

    // 0x1422316ae: imul r11, rsi
    r11 = t264;

    // 0x1422316b2: xor r11, rax
    r11 = t265;

    // 0x1422316c4: sete sil
    rsi = t266;

    // 0x1422316c8: mov rdi, rsi
    rdi = v9532;

    // 0x1422316d5: mov r8, r13
    r8 = v8162;

    // 0x1422316d8: xor r8, rsi
    r8 = t267;

    // 0x1422316db: imul r8, rsi
    r8 = t268;

    // 0x1422316df: mov rcx, r8
    rcx = v9547;

    // 0x1422316e2: shr rcx, 0x3c
    rcx = t269;

    // 0x1422316e6: mov r11, r8
    r11 = v9547;

    // 0x1422316e9: shr r11, 0x20
    r11 = t270;

    // 0x1422316ed: shr r11, cl
    r11 = t271;

    // 0x1422316f0: movzx ecx, bl
    rcx = t272;

    // 0x1422316f3: and edi, ecx
    rdi = t273;

    // 0x1422316f5: mov r9, rdi
    r9 = v9581;

    // 0x1422316fc: xor r11, r8
    r11 = t274;

    // 0x1422316ff: imul r11, rsi
    r11 = t275;

    // 0x142231703: xor r11, rax
    r11 = t276;

    // 0x142231706: add r11, rdx
    r11 = t277;

    // 0x142231709: sub r11, r10
    r11 = t278;

    // 0x142231716: add r15, r11
    r15 = t279;

    // 0x142231723: mov rax, qword ptr [rbp - 0x90]
    rax = v8583;

    // 0x14223172a: mov r11, rax
    r11 = v9647;

    // 0x14223172d: xor r11, rsi
    r11 = t280;

    // 0x142231730: imul r11, rsi
    r11 = t281;

    // 0x142231734: mov rcx, r11
    rcx = v9658;

    // 0x142231737: shr rcx, 0x3c
    rcx = t282;

    // 0x14223173b: mov r8, r11
    r8 = v9658;

    // 0x14223173e: shr r8, 0x20
    r8 = t283;

    // 0x142231742: shr r8, cl
    r8 = t284;

    // 0x14223174f: mov r14, rax
    r14 = v9647;

    // 0x142231752: mov rdi, rax
    rdi = v9647;

    // 0x142231755: xor r14, rbx
    r14 = t285;

    // 0x142231758: imul r14, rbx
    r14 = t286;

    // 0x14223175c: mov rcx, r14
    rcx = v9700;

    // 0x14223175f: shr rcx, 0x3c
    rcx = t287;

    // 0x142231763: mov rax, r14
    rax = v9700;

    // 0x142231766: shr rax, 0x20
    rax = t288;

    // 0x14223176a: shr rax, cl
    rax = t289;

    // 0x14223176d: xor r8, r11
    r8 = t290;

    // 0x142231770: imul r8, rsi
    r8 = t291;

    // 0x142231774: xor rax, r14
    rax = t292;

    // 0x142231777: imul rax, rbx
    rax = t293;

    // 0x14223177b: xor r8, rax
    r8 = t294;

    // 0x142231788: xor rsi, r8
    rsi = t295;

    // 0x142231795: mov r11, rdi
    r11 = v9691;

    // 0x142231798: xor r11, r8
    r11 = t296;

    // 0x14223179b: imul r11, r8
    r11 = t297;

    // 0x14223179f: mov rcx, r11
    rcx = v9778;

    // 0x1422317a2: shr rcx, 0x3c
    rcx = t298;

    // 0x1422317a6: mov rbx, r11
    rbx = v9778;

    // 0x1422317a9: shr rbx, 0x20
    rbx = t299;

    // 0x1422317ad: shr rbx, cl
    rbx = t300;

    // 0x1422317b0: xor rbx, r11
    rbx = t301;

    // 0x1422317b3: imul rbx, r8
    rbx = t302;

    // 0x1422317b7: xor rbx, rax
    rbx = t303;

    // 0x1422317c4: xor r8, rbx
    r8 = t304;

    // 0x1422317d1: mov rbx, rdi
    rbx = v9691;

    // 0x1422317d4: xor rbx, r11
    rbx = t305;

    // 0x1422317d7: imul rbx, r11
    rbx = t306;

    // 0x1422317db: mov rcx, rbx
    rcx = v9845;

    // 0x1422317de: shr rcx, 0x3c
    rcx = t307;

    // 0x1422317e2: mov r14, rbx
    r14 = v9845;

    // 0x1422317e5: shr r14, 0x20
    r14 = t308;

    // 0x1422317e9: shr r14, cl
    r14 = t309;

    // 0x1422317ec: or r8, rsi
    r8 = t310;

    // 0x1422317ef: xor r14, rbx
    r14 = t311;

    // 0x1422317f2: imul r14, r11
    r14 = t312;

    // 0x1422317f6: xor r14, rax
    r14 = t313;

    // 0x142231803: xor rax, r14
    rax = t314;

    // 0x142231806: imul r15, r9
    r15 = t315;

    // 0x14223180d: or rax, r8
    rax = t316;

    // 0x142231817: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8348;

    // 0x14223181b: mov r8, qword ptr [rcx + rax]
    r8 = v8976;

    // 0x14223181f: setne r9b
    r9 = t317;

    // 0x142231823: lea rcx, [r10 + r15]
    rcx = t318;

    // 0x14223182e: mov rax, rdx
    rax = v9404;

    // 0x142231831: sub rax, rcx
    rax = t319;

    // 0x14223183e: add rsi, rax
    rsi = t320;

    // 0x14223184b: mov r11, r8
    r11 = v9930;

    // 0x142231855: mov rcx, r11
    rcx = v9978;

    // 0x14223185c: mov rax, r11
    rax = v9978;

    // 0x142231870: mov r12, r8
    r12 = v9930;

    // 0x14223187a: mov rcx, r12
    rcx = v10018;

    // 0x142231881: mov r14, r12
    r14 = v10018;

    // 0x1422318b3: mov rbx, r8
    rbx = v9930;

    // 0x1422318bd: mov rcx, rbx
    rcx = v10096;

    // 0x1422318c4: mov r14, rbx
    r14 = v10096;

    // 0x1422318e5: mov r12, qword ptr [rbp - 0x58]
    r12 = v8005;

    // 0x142231904: mov r11, r8
    r11 = v9930;

    // 0x14223190e: mov rcx, r11
    rcx = v10196;

    // 0x142231915: mov r14, r11
    r14 = v10196;

    // 0x14223194f: mov rcx, r8
    rcx = v10278;

    // 0x142231956: mov r14, r8
    r14 = v10278;

    // 0x142231970: add rdx, r14
    rdx = t321;

    // 0x142231973: sub rdx, r10
    rdx = t322;

    // 0x142231976: sub rdx, r15
    rdx = t323;

    // 0x142231979: sub rdx, rsi
    rdx = v10350;

    // 0x142231986: add rax, rdx
    rax = t324;

    // 0x142231989: mov r15, qword ptr [rbp - 0x88]
    r15 = v8544;

    // 0x142231990: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8715;

    // 0x142231997: add rcx, r15
    rcx = t325;

    // 0x14223199a: add rcx, qword ptr [rbp - 0x10]
    rcx = t326;

    // 0x14223199e: add rcx, qword ptr [rbp - 0x40]
    rcx = v10388;

    // 0x1422319a2: add rcx, qword ptr [rbp - 0xb8]
    rcx = t327;

    // 0x1422319a9: add rcx, rsi
    rcx = v10404;

    // 0x1422319ac: mov rdx, rcx
    rdx = v10412;

    // 0x1422319b9: add rcx, rdx
    rcx = t328;

    // 0x1422319c0: add rcx, rax
    rcx = v10424;

    // 0x1422319c7: mov rax, qword ptr [rbp - 0x28]
    rax = v7774;

    // 0x1422319cf: mov rcx, rax
    rcx = v10464;

    // 0x1422319d2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8557;

    // 0x1422319d6: mov rax, rdx
    rax = v10474;

    // 0x1422319e2: or rcx, rax
    rcx = v10485;

    // 0x1422319f3: mov rsi, rax
    rsi = v10496;

    // 0x142231a04: add rdx, r11
    rdx = v10504;

    // 0x142231a16: or rax, qword ptr [rbp - 0x18]
    rax = v8734;

    // 0x142231a21: sete cl
    rcx = t329;

    // 0x142231a24: mov r9, qword ptr [rbp - 0x80]
    r9 = v8386;

    // 0x142231a28: and r9d, ecx
    r9 = t330;

    // 0x142231a2b: or r9, rax
    r9 = t331;

    // 0x142231a32: mov rax, qword ptr [rbp - 0x48]
    rax = v9422;

    // 0x142231a3a: mov rax, r9
    rax = v10574;

    // 0x142231a3d: or rax, qword ptr [rbp - 0x30]
    rax = v10610;

    // 0x142231a45: imul rax, rdx
    rax = t332;

    // 0x142231a4d: add rsi, rax
    rsi = t333;

    // 0x142231a59: mov r12d, r13d
    r12 = t334;

    // 0x142231a5c: and r12d, edx
    r12 = t335;

    // 0x142231a5f: mov eax, r13d
    rax = t336;

    // 0x142231a62: and eax, 0xaa3061
    rax = t337;

    // 0x142231a67: add eax, eax
    rax = t338;

    // 0x142231a69: lea r8d, [r13 + 0x1aa3061]
    r8 = t339;

    // 0x142231a70: and r8d, edx
    r8 = t340;

    // 0x142231a73: neg eax
    rax = t341;

    // 0x142231a75: lea esi, [rax + r13]
    rsi = t342;

    // 0x142231a79: add esi, 0x1aa3061
    rsi = t343;

    // 0x142231a7f: and esi, edx
    rsi = t344;

    // 0x142231a81: mov rax, r13
    rax = v8162;

    // 0x142231a84: shr rax, 0x19
    rax = t345;

    // 0x142231a88: mov ecx, eax
    rcx = t346;

    // 0x142231a8a: and ecx, edx
    rcx = t347;

    // 0x142231a8c: mov rdi, r13
    rdi = v8162;

    // 0x142231a8f: shr rdi, 0x18
    rdi = t348;

    // 0x142231a93: and edi, 0x16fa17b
    rdi = t349;

    // 0x142231a9f: seta r10b
    r10 = t350;

    // 0x142231aa6: adc eax, 0xb7d0bd
    rax = t351;

    // 0x142231aab: mov r8d, eax
    r8 = t351;

    // 0x142231aae: sub r8d, edi
    r8 = t352;

    // 0x142231ab1: sub r8d, r10d
    r8 = t353;

    // 0x142231ab4: mov r12d, r8d
    r12 = t353;

    // 0x142231ab7: shl r8, 0x19
    r8 = t354;

    // 0x142231abb: or rsi, r8
    rsi = t355;

    // 0x142231abe: and r12d, edx
    r12 = t356;

    // 0x142231ac1: and eax, edx
    rax = t357;

    // 0x142231ac3: mov rdx, r13
    rdx = v8162;

    // 0x142231ac6: shr rdx, 0x32
    rdx = t358;

    // 0x142231aca: shr r13, 0x31
    r13 = t359;

    // 0x142231ace: and r13d, 0x2a3a
    r13 = t360;

    // 0x142231ad5: add edi, r10d
    rdi = t361;

    // 0x142231ad8: neg edi
    rdi = t362;

    // 0x142231ae3: sete r8b
    r8 = t363;

    // 0x142231ae7: and r8d, r10d
    r8 = t364;

    // 0x142231aef: seta dil
    rdi = t365;

    // 0x142231af3: or edi, r8d
    rdi = t366;

    // 0x142231af6: or edi, r13d
    rdi = t367;

    // 0x142231afb: adc dx, 0
    rdx = t368;

    // 0x142231aff: sub edx, edi
    rdx = t369;

    // 0x142231b0b: and rax, rsi
    rax = t370;

    // 0x142231b0e: add rax, r11
    rax = t371;

    // 0x142231b11: add edx, 0x151d
    rdx = t372;

    // 0x142231b17: shl rdx, 0x32
    rdx = t373;

    // 0x142231b1b: add rax, rdx
    rax = t374;

    // 0x142231b22: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8903;

    // 0x142231b29: or rcx, qword ptr [rbp - 0xf0]
    rcx = v11036;

    // 0x142231b30: mov rax, qword ptr [rbp - 0xd0]
    rax = v8816;

    // 0x142231b68: mov rax, qword ptr [rbp - 0x38]
    rax = v8627;

    // 0x142231b6c: imul rdx, rax
    rdx = t375;

    // 0x142231b70: mov rcx, rdx
    rcx = v11096;

    // 0x142231b73: sub rcx, r15
    rcx = t376;

    // 0x142231b80: add r8, rcx
    r8 = t377;

    // 0x142231b83: mov r10, qword ptr [rbp - 0x18]
    r10 = v8734;

    // 0x142231b87: imul r8, r10
    r8 = v11112;

    // 0x142231b8b: imul r12, rax
    r12 = t378;

    // 0x142231b99: add rsi, r12
    rsi = t379;

    // 0x142231b9c: imul rsi, r10
    rsi = v11132;

    // 0x142231ba4: mov rdi, qword ptr [rbp - 0x20]
    rdi = t380;

    // 0x142231ba8: mov r10, qword ptr [rbp - 0x80]
    r10 = v10574;

    // 0x142231bac: or r10, rdi
    r10 = t381;

    // 0x142231baf: sub rdx, r8
    rdx = t382;

    // 0x142231bb2: add r9, rdx
    r9 = t383;

    // 0x142231bb5: mov rax, qword ptr [rbp - 0x30]
    rax = v9114;

    // 0x142231bbd: sub r12, rsi
    r12 = t384;

    // 0x142231bca: add r15, r12
    r15 = t385;

    // 0x142231bd1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10154;

    // 0x142231bd5: or rax, rsi
    rax = v11210;

    // 0x142231bd8: or rax, r10
    rax = v11159;

    // 0x142231bdb: add rdx, qword ptr [rbp - 0xa0]
    rdx = t386;

    // 0x142231be2: sub rdx, r9
    rdx = v11226;

    // 0x142231bef: add r11, rdx
    r11 = t387;

    // 0x142231bf2: add r9, r8
    r9 = v11122;

    // 0x142231bf9: sub rcx, r9
    rcx = t388;

    // 0x142231bfc: sub rcx, r11
    rcx = v11264;

    // 0x142231c09: add r10, rcx
    r10 = t389;

    // 0x142231c19: mov rdx, r12
    rdx = v11188;

    // 0x142231c1c: sub rdx, r15
    rdx = v11300;

    // 0x142231c29: add r8, rdx
    r8 = t390;

    // 0x142231c2c: mov r12, rdi
    r12 = v11155;

    // 0x142231c33: imul r8, rdi
    r8 = t391;

    // 0x142231c37: sub rdx, r8
    rdx = t392;

    // 0x142231c44: add rcx, rdx
    rcx = t393;

    // 0x142231c4b: sub rdx, rcx
    rdx = v11337;

    // 0x142231c4e: mov r14, rdx
    r14 = v11359;

    // 0x142231c5b: add rdx, r14
    rdx = t394;

    // 0x142231c5e: mov rdi, qword ptr [rbp - 8]
    rdi = v9055;

    // 0x142231c62: or rdi, rsi
    rdi = v11379;

    // 0x142231c65: or rdi, r12
    rdi = t395;

    // 0x142231c68: or rdi, rbx
    rdi = v11388;

    // 0x142231c6f: or rax, rbx
    rax = v11219;

    // 0x142231c7e: or rbx, rsi
    rbx = v11210;

    // 0x142231c81: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10630;

    // 0x142231c85: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11017;

    // 0x142231c89: sub rdi, rsi
    rdi = t396;

    // 0x142231c8c: mov r14, qword ptr [rbp - 0x78]
    r14 = v10508;

    // 0x142231c90: sub r14, rsi
    r14 = t397;

    // 0x142231c93: imul rdi, r12
    rdi = t398;

    // 0x142231c97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10645;

    // 0x142231c9b: add rsi, rdi
    rsi = t399;

    // 0x142231c9e: sub r14, rdi
    r14 = t400;

    // 0x142231ca5: add r14, rsi
    r14 = v11467;

    // 0x142231ca8: mov r12, qword ptr [rbp - 0x98]
    r12 = v7461;

    // 0x142231caf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10436;

    // 0x142231cc6: imul rdi, qword ptr [rbp - 8]
    rdi = t401;

    // 0x142231cd5: add r14, rdi
    r14 = t402;

    // 0x142231cd8: imul r14, qword ptr [rbp - 0xe0]
    r14 = t403;

    // 0x142231cef: add rdi, qword ptr [rbp - 0xd8]
    rdi = v11552;

    // 0x142231cf6: imul rax, rdi
    rax = t404;

    // 0x142231d04: add rdi, rax
    rdi = t405;

    // 0x142231d0f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7767;

    // 0x142231d16: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8596;

    // 0x142231d1d: sub r14, rdi
    r14 = t406;

    // 0x142231d2a: add r14, rax
    r14 = t407;

    // 0x142231d2d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10612;

    // 0x142231d31: imul rsi, r14
    rsi = t408;

    // 0x142231d35: mov rax, qword ptr [rbp - 0x90]
    rax = v8583;

    // 0x142231d3c: sub rax, rsi
    rax = t409;

    // 0x142231d3f: sub rax, rdi
    rax = t410;

    // 0x142231d4c: add rax, rdi
    rax = t411;

    // 0x142231d4f: imul rax, qword ptr [rbp - 0x20]
    rax = t412;

    // 0x142231d54: sub r14, rax
    r14 = t413;

    // 0x142231d57: sub r14, rsi
    r14 = t414;

    // 0x142231d5e: add rsi, qword ptr [rbp - 0xa8]
    rsi = t415;

    // 0x142231d65: add rsi, rax
    rsi = t416;

    // 0x142231d68: add rsi, r14
    rsi = v11675;

    // 0x142231d7d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8627;

    // 0x142231d81: imul rax, rbx
    rax = t417;

    // 0x142231d85: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8544;

    // 0x142231d8c: add rax, rdi
    rax = t418;

    // 0x142231d8f: add rax, r9
    rax = t419;

    // 0x142231d92: add rax, r11
    rax = v11720;

    // 0x142231d9f: add rsi, rax
    rsi = t420;

    // 0x142231da2: add rsi, r10
    rsi = v11738;

    // 0x142231dba: add rax, r13
    rax = v11767;

    // 0x142231dcf: imul rax, rbx
    rax = t421;

    // 0x142231dd3: add rax, qword ptr [rbp - 0xa0]
    rax = t422;

    // 0x142231dda: add rax, qword ptr [rbp - 0x18]
    rax = t423;

    // 0x142231dde: add rax, r15
    rax = v11808;

    // 0x142231de1: add rax, r8
    rax = t424;

    // 0x142231de4: add rax, rcx
    rax = v11824;

    // 0x142231de7: add rax, rdx
    rax = v11832;

    // 0x142231dea: mov rcx, rax
    rcx = v11840;

    // 0x142231df7: add rax, rcx
    rax = t425;

    // 0x142231dfa: add rax, qword ptr [rbp - 0x10]
    rax = t426;

    // 0x142231e05: pop rbp
    rbp = v6692;

    // 0x140470558: mov rsp, r12
    rsp = v11495;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11487;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6561;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11537;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6567;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6698;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6585;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11568;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6589;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6591;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6593;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6692;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6599;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7046;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6695;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11683;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400827bf: mov rax, rcx
    rax = v11894;

    // 0x1400827cc: mov r9, rcx
    r9 = v11894;

    // 0x1400827cf: imul r9, r8
    r9 = t427;

    // 0x1400827d3: mov rbx, r9
    rbx = v12022;

    // 0x1400827d6: shr rbx, 0x20
    rbx = t428;

    // 0x1400827da: mov rcx, r9
    rcx = v12022;

    // 0x1400827dd: shr rcx, 0x3c
    rcx = t429;

    // 0x1400827e1: shr rbx, cl
    rbx = t430;

    // 0x1400827e4: xor rbx, r9
    rbx = t431;

    // 0x1400827e7: imul rbx, r8
    rbx = t432;

    // 0x1400827eb: xor rbx, rax
    rbx = t433;

    // 0x140082800: add rsi, r8
    rsi = v12073;

    // 0x140082803: mov rdi, qword ptr [rcx]
    rdi = 0x0;

    // 0x140082810: imul rcx, rbx
    rcx = t434;

    // 0x14008281b: neg rcx
    rcx = t435;

    // 0x14008282c: imul rdx, rbx
    rdx = t436;

    // 0x140082837: neg rdx
    rdx = t437;

    // 0x14008283a: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x140082848: imul r9, rbx
    r9 = t438;

    // 0x140082856: xor r8, rax
    r8 = t439;

    // 0x140082859: xor r8, r9
    r8 = t440;

    // 0x140082866: and r9, rcx
    r9 = 0x0;

    // 0x140082869: shr rcx, 0x30
    rcx = 0x0;

    // 0x140082877: imul rax, rbx
    rax = t441;

    // 0x140082882: sub r10, rax
    r10 = t442;

    // 0x140082885: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t457;
    *(uint8_t*)0x7fff001fee96 = t458;
    *(uint8_t*)0x7fff001fee95 = t459;
    *(uint8_t*)0x7fff001fee94 = t460;
    *(uint8_t*)0x7fff001fee93 = t461;
    *(uint8_t*)0x7fff001fee92 = t462;
    *(uint8_t*)0x7fff001fee91 = t463;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t464;
    *(uint8_t*)0x7fff001feece = t465;
    *(uint8_t*)0x7fff001feecd = t466;
    *(uint8_t*)0x7fff001feecc = t467;
    *(uint8_t*)0x7fff001feecb = t468;
    *(uint8_t*)0x7fff001feeca = t469;
    *(uint8_t*)0x7fff001feec9 = t470;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t485;
    *(uint8_t*)0x7fff001fef3e = t486;
    *(uint8_t*)0x7fff001fef3d = t487;
    *(uint8_t*)0x7fff001fef3c = t488;
    *(uint8_t*)0x7fff001fef3b = t489;
    *(uint8_t*)0x7fff001fef3a = t490;
    *(uint8_t*)0x7fff001fef39 = t491;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t492;
    *(uint8_t*)0x7fff001fef46 = t493;
    *(uint8_t*)0x7fff001fef45 = t494;
    *(uint8_t*)0x7fff001fef44 = t495;
    *(uint8_t*)0x7fff001fef43 = t496;
    *(uint8_t*)0x7fff001fef42 = t497;
    *(uint8_t*)0x7fff001fef41 = t498;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t506;
    *(uint8_t*)0x7fff001fef96 = t507;
    *(uint8_t*)0x7fff001fef95 = t508;
    *(uint8_t*)0x7fff001fef94 = t509;
    *(uint8_t*)0x7fff001fef93 = t510;
    *(uint8_t*)0x7fff001fef92 = t511;
    *(uint8_t*)0x7fff001fef91 = t512;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t513;
    *(uint8_t*)0x7fff001fef9e = t514;
    *(uint8_t*)0x7fff001fef9d = t515;
    *(uint8_t*)0x7fff001fef9c = t516;
    *(uint8_t*)0x7fff001fef9b = t517;
    *(uint8_t*)0x7fff001fef9a = t518;
    *(uint8_t*)0x7fff001fef99 = t519;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404490d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14149e261: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14149e272: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f58e6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t499;
    *(uint8_t*)0x7fff001fee36 = t500;
    *(uint8_t*)0x7fff001fee35 = t501;
    *(uint8_t*)0x7fff001fee34 = t502;
    *(uint8_t*)0x7fff001fee33 = t503;
    *(uint8_t*)0x7fff001fee32 = t504;
    *(uint8_t*)0x7fff001fee31 = t505;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f58e89: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t527;
    *(uint8_t*)0x7fff001fee06 = t528;
    *(uint8_t*)0x7fff001fee05 = t529;
    *(uint8_t*)0x7fff001fee04 = t530;
    *(uint8_t*)0x7fff001fee03 = t531;
    *(uint8_t*)0x7fff001fee02 = t532;
    *(uint8_t*)0x7fff001fee01 = t533;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x141f58ea1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf72620372840c87c;

    // 0x141f58ea8: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2828;

    // 0x141f58ec9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb7dd715ceb7649bd;

    // 0x141f58ed0: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2874;

    // 0x141f58f3e: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t534;
    *(uint8_t*)0x7fff001fee2e = t535;
    *(uint8_t*)0x7fff001fee2d = t536;
    *(uint8_t*)0x7fff001fee2c = t537;
    *(uint8_t*)0x7fff001fee2b = t538;
    *(uint8_t*)0x7fff001fee2a = t539;
    *(uint8_t*)0x7fff001fee29 = t540;
    *(uint64_t*)0x7fff001fee28 = v3005;

    // 0x141f58f45: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3023;

    // 0x141f58f53: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t541;
    *(uint8_t*)0x7fff001fedce = t542;
    *(uint8_t*)0x7fff001fedcd = t543;
    *(uint8_t*)0x7fff001fedcc = t544;
    *(uint8_t*)0x7fff001fedcb = t545;
    *(uint8_t*)0x7fff001fedca = t546;
    *(uint8_t*)0x7fff001fedc9 = t547;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x141f58f8b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t548;
    *(uint8_t*)0x7fff001fee0e = t549;
    *(uint8_t*)0x7fff001fee0d = t550;
    *(uint8_t*)0x7fff001fee0c = t551;
    *(uint8_t*)0x7fff001fee0b = t552;
    *(uint8_t*)0x7fff001fee0a = t553;
    *(uint8_t*)0x7fff001fee09 = t554;
    *(uint64_t*)0x7fff001fee08 = v3114;

    // 0x141f58f92: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3132;

    // 0x141f58fd4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t555;
    *(uint8_t*)0x7fff001fee16 = t556;
    *(uint8_t*)0x7fff001fee15 = t557;
    *(uint8_t*)0x7fff001fee14 = t558;
    *(uint8_t*)0x7fff001fee13 = t559;
    *(uint8_t*)0x7fff001fee12 = t560;
    *(uint8_t*)0x7fff001fee11 = t561;
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x141f58fdb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3230;

    // 0x141f58fe9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8176b7b61e5480c2;

    // 0x141f59068: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t562;
    *(uint8_t*)0x7fff001fee26 = t563;
    *(uint8_t*)0x7fff001fee25 = t564;
    *(uint8_t*)0x7fff001fee24 = t565;
    *(uint8_t*)0x7fff001fee23 = t566;
    *(uint8_t*)0x7fff001fee22 = t567;
    *(uint8_t*)0x7fff001fee21 = t568;
    *(uint64_t*)0x7fff001fee20 = v3255;

    // 0x141f59091: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v3344;

    // 0x141f590e6: cmp r13, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x141f590f6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3561;

    // 0x141f5910d: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3597;

    // 0x141f59117: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3612;

    // 0x141f59122: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t577;
    *(uint8_t*)0x7fff001fed86 = t578;
    *(uint8_t*)0x7fff001fed85 = t579;
    *(uint8_t*)0x7fff001fed84 = t580;
    *(uint8_t*)0x7fff001fed83 = t581;
    *(uint8_t*)0x7fff001fed82 = t582;
    *(uint8_t*)0x7fff001fed81 = t583;
    *(uint64_t*)0x7fff001fed80 = v3637;

    // 0x141f59144: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141f59153: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3682;

    // 0x141f5915d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3697;

    // 0x141f59165: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t584;
    *(uint8_t*)0x7fff001fed6e = t585;
    *(uint8_t*)0x7fff001fed6d = t586;
    *(uint8_t*)0x7fff001fed6c = t587;
    *(uint8_t*)0x7fff001fed6b = t588;
    *(uint8_t*)0x7fff001fed6a = t589;
    *(uint8_t*)0x7fff001fed69 = t590;
    *(uint64_t*)0x7fff001fed68 = v3710;

    // 0x141f59170: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t591;
    *(uint8_t*)0x7fff001fed66 = t592;
    *(uint8_t*)0x7fff001fed65 = t593;
    *(uint8_t*)0x7fff001fed64 = t594;
    *(uint8_t*)0x7fff001fed63 = t595;
    *(uint8_t*)0x7fff001fed62 = t596;
    *(uint8_t*)0x7fff001fed61 = t597;
    *(uint64_t*)0x7fff001fed60 = v3723;

    // 0x141f5917b: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v3736;

    // 0x141f59189: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3749;

    // 0x141f59197: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3762;

    // 0x141f591a5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t598;
    *(uint8_t*)0x7fff001fed4e = t599;
    *(uint8_t*)0x7fff001fed4d = t600;
    *(uint8_t*)0x7fff001fed4c = t601;
    *(uint8_t*)0x7fff001fed4b = t602;
    *(uint8_t*)0x7fff001fed4a = t603;
    *(uint8_t*)0x7fff001fed49 = t604;
    *(uint64_t*)0x7fff001fed48 = v3775;

    // 0x141f591ba: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3790;

    // 0x141f591c8: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3803;

    // 0x141f591d6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t605;
    *(uint8_t*)0x7fff001fed2e = t606;
    *(uint8_t*)0x7fff001fed2d = t607;
    *(uint8_t*)0x7fff001fed2c = t608;
    *(uint8_t*)0x7fff001fed2b = t609;
    *(uint8_t*)0x7fff001fed2a = t610;
    *(uint8_t*)0x7fff001fed29 = t611;
    *(uint64_t*)0x7fff001fed28 = v3816;

    // 0x141f591e6: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3831;

    // 0x141f591fb: movzx ecx, word ptr [rcx + r10]
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x141f59200: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t614;
    *(uint8_t*)0x7fff001fee06 = t615;
    *(uint8_t*)0x7fff001fee05 = t616;
    *(uint8_t*)0x7fff001fee04 = t617;
    *(uint8_t*)0x7fff001fee03 = t618;
    *(uint8_t*)0x7fff001fee02 = t619;
    *(uint8_t*)0x7fff001fee01 = v1027;
    *(uint64_t*)0x7fff001fee00 = v3862;

    // 0x141f5930d: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3889;

    // 0x141f59386: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7b82fab5c62a7ad8;

    // 0x141f593c2: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001ff008 = v3961;

    // 0x141f593c9: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4383;

    // 0x141f594b1: cmp r13, rdx
    *(bytes<0>*)<sym> = t620;

    // 0x141f594ed: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t621;
    *(uint8_t*)0x7fff001fee1e = t622;
    *(uint8_t*)0x7fff001fee1d = t623;
    *(uint8_t*)0x7fff001fee1c = t624;
    *(uint8_t*)0x7fff001fee1b = t625;
    *(uint8_t*)0x7fff001fee1a = t626;
    *(uint8_t*)0x7fff001fee19 = t627;
    *(uint64_t*)0x7fff001fee18 = v4728;

    // 0x141f5951a: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4552;

    // 0x141f59521: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb7dd715ceb7649be;

    // 0x141f59552: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4861;

    // 0x141f59598: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t628;
    *(uint8_t*)0x7fff001fee16 = t629;
    *(uint8_t*)0x7fff001fee15 = t630;
    *(uint8_t*)0x7fff001fee14 = t631;
    *(uint8_t*)0x7fff001fee13 = t632;
    *(uint8_t*)0x7fff001fee12 = t633;
    *(uint8_t*)0x7fff001fee11 = t634;
    *(uint64_t*)0x7fff001fee10 = v4952;

    // 0x141f5960a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t635;
    *(uint8_t*)0x7fff001fedfe = t636;
    *(uint8_t*)0x7fff001fedfd = t637;
    *(uint8_t*)0x7fff001fedfc = t638;
    *(uint8_t*)0x7fff001fedfb = t639;
    *(uint8_t*)0x7fff001fedfa = t640;
    *(uint8_t*)0x7fff001fedf9 = t641;
    *(uint64_t*)0x7fff001fedf8 = v5071;

    // 0x141f59611: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4934;

    // 0x141f59670: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5204;

    // 0x141f596cc: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v5212;

    // 0x141f596d0: mov qword ptr [r12 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v5321;

    // 0x141f59718: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t642;
    *(uint8_t*)0x7fff001fee76 = t643;
    *(uint8_t*)0x7fff001fee75 = t644;
    *(uint8_t*)0x7fff001fee74 = t645;
    *(uint8_t*)0x7fff001fee73 = t618;
    *(uint8_t*)0x7fff001fee72 = t619;
    *(uint8_t*)0x7fff001fee71 = v1027;
    *(uint64_t*)0x7fff001fee70 = v5433;

    // 0x141f59765: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5243;

    // 0x141f5979d: mov qword ptr [r12 + 0x48], r13
    *(uint64_t*)0x7fff001fee88 = v5624;

    // 0x141f597bb: movzx edi, dil
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x141f597bf: or edi, r11d
    *(bytes<0>*)<sym> = t648;

    // 0x141f597c2: and edi, eax
    *(bytes<0>*)<sym> = t649;

    // 0x141f597eb: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v5722;

    // 0x141f5981e: mov qword ptr [r12 + 0xe8], r9
    *(uint64_t*)0x7fff001fef28 = v5787;

    // 0x141f5982d: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v5806;

    // 0x141f59851: mov qword ptr [r12 + 0x108], rdi
    *(uint64_t*)0x7fff001fef48 = v5831;

    // 0x141f59875: mov qword ptr [r12 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v5862;

    // 0x141f5987d: mov qword ptr [r12 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t650;
    *(uint8_t*)0x7fff001fef9e = t651;
    *(uint8_t*)0x7fff001fef9d = t652;
    *(uint8_t*)0x7fff001fef9c = t653;
    *(uint8_t*)0x7fff001fef9b = t654;
    *(uint8_t*)0x7fff001fef9a = t655;
    *(uint8_t*)0x7fff001fef99 = t656;
    *(uint64_t*)0x7fff001fef98 = v5006;

    // 0x141f598ca: and r14d, 0x71327b9
    *(bytes<0>*)<sym> = t657;

    // 0x141f598d1: cmp rdx, r11
    *(bytes<0>*)<sym> = t658;

    // 0x141f598d4: adc eax, 0
    *(bytes<0>*)<sym> = t659;

    // 0x141f598da: cmp rdx, rdi
    *(bytes<0>*)<sym> = t660;

    // 0x141f598dd: sbb eax, r14d
    *(bytes<0>*)<sym> = t661;

    // 0x141f598e0: add eax, 0x138993dc
    *(bytes<0>*)<sym> = t662;

    // 0x141f59972: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t663;
    *(uint8_t*)0x7fff001fefb6 = t664;
    *(uint8_t*)0x7fff001fefb5 = t665;
    *(uint8_t*)0x7fff001fefb4 = t666;
    *(uint8_t*)0x7fff001fefb3 = t667;
    *(uint8_t*)0x7fff001fefb2 = t668;
    *(uint8_t*)0x7fff001fefb1 = t669;
    *(uint64_t*)0x7fff001fefb0 = v6169;

    // 0x141f59a02: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6338;

    // 0x141f59a14: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6357;

    // 0x141f59a2d: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v6380;

    // 0x140082708: push rsi
    *(uint8_t*)0x7fff001feff7 = t677;
    *(uint8_t*)0x7fff001feff6 = t678;
    *(uint8_t*)0x7fff001feff5 = t679;
    *(uint8_t*)0x7fff001feff4 = t680;
    *(uint8_t*)0x7fff001feff3 = t681;
    *(uint8_t*)0x7fff001feff2 = t682;
    *(uint8_t*)0x7fff001feff1 = t683;
    *(uint64_t*)0x7fff001feff0 = v6575;

    // 0x140082709: push rdi
    *(uint8_t*)0x7fff001fefef = t684;
    *(uint8_t*)0x7fff001fefee = t685;
    *(uint8_t*)0x7fff001fefed = t686;
    *(uint8_t*)0x7fff001fefec = t687;
    *(uint8_t*)0x7fff001fefeb = t688;
    *(uint8_t*)0x7fff001fefea = t689;
    *(uint8_t*)0x7fff001fefe9 = t690;
    *(uint64_t*)0x7fff001fefe8 = v6607;

    // 0x14008270a: push rbp
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v6597;

    // 0x14008270b: push rbx
    *(uint8_t*)0x7fff001fefdf = t698;
    *(uint8_t*)0x7fff001fefde = t699;
    *(uint8_t*)0x7fff001fefdd = t700;
    *(uint8_t*)0x7fff001fefdc = t701;
    *(uint8_t*)0x7fff001fefdb = t702;
    *(uint8_t*)0x7fff001fefda = t703;
    *(uint8_t*)0x7fff001fefd9 = t704;
    *(uint64_t*)0x7fff001fefd8 = v6605;

    // 0x14008270c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v6555;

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
    *(uint8_t*)0x7fff001fee77 = t705;
    *(uint8_t*)0x7fff001fee76 = t706;
    *(uint8_t*)0x7fff001fee75 = t707;
    *(uint8_t*)0x7fff001fee74 = t708;
    *(uint8_t*)0x7fff001fee73 = t618;
    *(uint8_t*)0x7fff001fee72 = t619;
    *(uint8_t*)0x7fff001fee71 = v1027;
    *(uint64_t*)0x7fff001fee70 = v6561;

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
    *(uint64_t*)0x7fff001fee88 = v6565;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t709;
    *(uint8_t*)0x7fff001fee96 = t710;
    *(uint8_t*)0x7fff001fee95 = t711;
    *(uint8_t*)0x7fff001fee94 = t712;
    *(uint8_t*)0x7fff001fee93 = t713;
    *(uint8_t*)0x7fff001fee92 = t714;
    *(uint8_t*)0x7fff001fee91 = t715;
    *(uint64_t*)0x7fff001fee90 = v6567;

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
    *(uint8_t*)0x7fff001feecf = t716;
    *(uint8_t*)0x7fff001feece = t717;
    *(uint8_t*)0x7fff001feecd = t718;
    *(uint8_t*)0x7fff001feecc = t719;
    *(uint8_t*)0x7fff001feecb = t720;
    *(uint8_t*)0x7fff001feeca = t721;
    *(uint8_t*)0x7fff001feec9 = t722;
    *(uint64_t*)0x7fff001feec8 = v6698;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6587;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v6910;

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
    *(uint64_t*)0x7fff001fee30 = v6924;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6958;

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
    *(uint64_t*)0x7fff001fee28 = v6971;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t723;
    *(uint8_t*)0x7fff001fee26 = t724;
    *(uint8_t*)0x7fff001fee25 = t725;
    *(uint8_t*)0x7fff001fee24 = t726;
    *(uint8_t*)0x7fff001fee23 = t727;
    *(uint8_t*)0x7fff001fee22 = t728;
    *(uint8_t*)0x7fff001fee21 = t729;
    *(uint64_t*)0x7fff001fee20 = v6689;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v7033;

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
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6585;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7049;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t730;
    *(uint8_t*)0x7fff001fef3e = t731;
    *(uint8_t*)0x7fff001fef3d = t732;
    *(uint8_t*)0x7fff001fef3c = t733;
    *(uint8_t*)0x7fff001fef3b = t734;
    *(uint8_t*)0x7fff001fef3a = t735;
    *(uint8_t*)0x7fff001fef39 = t736;
    *(uint64_t*)0x7fff001fef38 = v6589;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t737;
    *(uint8_t*)0x7fff001fef46 = t738;
    *(uint8_t*)0x7fff001fef45 = t739;
    *(uint8_t*)0x7fff001fef44 = t740;
    *(uint8_t*)0x7fff001fef43 = t741;
    *(uint8_t*)0x7fff001fef42 = t742;
    *(uint8_t*)0x7fff001fef41 = t743;
    *(uint64_t*)0x7fff001fef40 = v6591;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6593;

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
    *(uint8_t*)0x7fff001fef67 = t744;
    *(uint8_t*)0x7fff001fef66 = t745;
    *(uint8_t*)0x7fff001fef65 = t746;
    *(uint8_t*)0x7fff001fef64 = t747;
    *(uint8_t*)0x7fff001fef63 = t748;
    *(uint8_t*)0x7fff001fef62 = t749;
    *(uint8_t*)0x7fff001fef61 = t750;
    *(uint64_t*)0x7fff001fef60 = v6692;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6599;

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
    *(uint8_t*)0x7fff001fef97 = t751;
    *(uint8_t*)0x7fff001fef96 = t752;
    *(uint8_t*)0x7fff001fef95 = t753;
    *(uint8_t*)0x7fff001fef94 = t754;
    *(uint8_t*)0x7fff001fef93 = t755;
    *(uint8_t*)0x7fff001fef92 = t756;
    *(uint8_t*)0x7fff001fef91 = t757;
    *(uint64_t*)0x7fff001fef90 = v7046;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t758;
    *(uint8_t*)0x7fff001fef9e = t759;
    *(uint8_t*)0x7fff001fef9d = t760;
    *(uint8_t*)0x7fff001fef9c = t761;
    *(uint8_t*)0x7fff001fef9b = t762;
    *(uint8_t*)0x7fff001fef9a = t763;
    *(uint8_t*)0x7fff001fef99 = t764;
    *(uint64_t*)0x7fff001fef98 = v6695;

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
    *(uint8_t*)0x7fff001fefb7 = t765;
    *(uint8_t*)0x7fff001fefb6 = t766;
    *(uint8_t*)0x7fff001fefb5 = t767;
    *(uint8_t*)0x7fff001fefb4 = t768;
    *(uint8_t*)0x7fff001fefb3 = t769;
    *(uint8_t*)0x7fff001fefb2 = t770;
    *(uint8_t*)0x7fff001fefb1 = t771;
    *(uint64_t*)0x7fff001fefb0 = v6611;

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

    // 0x1404422f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7320;

    // 0x141caea92: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7353;

    // 0x141caeaa0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7372;

    // 0x141caeab2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7385;

    // 0x141caeac7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7400;

    // 0x142231003: push rbp
    *(uint8_t*)0x7fff001fee37 = t744;
    *(uint8_t*)0x7fff001fee36 = t745;
    *(uint8_t*)0x7fff001fee35 = t746;
    *(uint8_t*)0x7fff001fee34 = t747;
    *(uint8_t*)0x7fff001fee33 = t748;
    *(uint8_t*)0x7fff001fee32 = t749;
    *(uint8_t*)0x7fff001fee31 = t750;
    *(uint64_t*)0x7fff001fee30 = v6692;

    // 0x142231029: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7461;

    // 0x142231033: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x103b29b;

    // 0x142231064: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7528;

    // 0x14223107c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x82854c3d7183e605;

    // 0x142231082: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7570;

    // 0x142231096: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x82854c3d7183e606;

    // 0x1422310de: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7650;

    // 0x142231118: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v7720;

    // 0x14223111c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7600;

    // 0x142231124: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7750;

    // 0x142231138: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xa0;
    *(uint8_t*)0x7fff001fed3e = 0x45;
    *(uint8_t*)0x7fff001fed3d = 0xa4;
    *(uint8_t*)0x7fff001fed3c = 0x62;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x63;
    *(uint8_t*)0x7fff001fed39 = 0x4f;
    *(uint64_t*)0x7fff001fed38 = v7767;

    // 0x14223114c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x90;
    *(uint8_t*)0x7fff001fed8e = 0x36;
    *(uint8_t*)0x7fff001fed8d = 0x5e;
    *(uint8_t*)0x7fff001fed8c = 0xa3;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0xc;
    *(uint8_t*)0x7fff001fed89 = 0xa1;
    *(uint64_t*)0x7fff001fed88 = v7789;

    // 0x142231153: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7498;

    // 0x142231164: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7833;

    // 0x14223118f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x26c0cf54d75bbb56;

    // 0x1422311bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7909;

    // 0x1422311c4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7969;

    // 0x1422311d5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdab8c22e0564836e;

    // 0x1422311ec: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v7774;

    // 0x1422311f6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7638;

    // 0x14223121e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8102;

    // 0x1422312eb: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8005;

    // 0x1422312f7: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8348;

    // 0x142231310: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8386;

    // 0x142231353: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t772;
    *(uint8_t*)0x7fff001fedce = t773;
    *(uint8_t*)0x7fff001fedcd = t774;
    *(uint8_t*)0x7fff001fedcc = t775;
    *(uint8_t*)0x7fff001fedcb = t776;
    *(uint8_t*)0x7fff001fedca = t777;
    *(uint8_t*)0x7fff001fedc9 = t778;
    *(uint64_t*)0x7fff001fedc8 = v8466;

    // 0x142231393: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x87;
    *(uint8_t*)0x7fff001fedae = 0x1b;
    *(uint8_t*)0x7fff001fedad = 0xaf;
    *(uint8_t*)0x7fff001fedac = 0x19;
    *(uint8_t*)0x7fff001fedab = 0xe5;
    *(uint8_t*)0x7fff001fedaa = 0xda;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v8544;

    // 0x14223139e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8557;

    // 0x1422313a6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v8570;

    // 0x1422313b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t779;
    *(uint8_t*)0x7fff001feda6 = t780;
    *(uint8_t*)0x7fff001feda5 = t781;
    *(uint8_t*)0x7fff001feda4 = t782;
    *(uint8_t*)0x7fff001feda3 = t783;
    *(uint8_t*)0x7fff001feda2 = t784;
    *(uint8_t*)0x7fff001feda1 = t785;
    *(uint64_t*)0x7fff001feda0 = v8583;

    // 0x1422313c2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t786;
    *(uint8_t*)0x7fff001fed4e = t787;
    *(uint8_t*)0x7fff001fed4d = t788;
    *(uint8_t*)0x7fff001fed4c = t789;
    *(uint8_t*)0x7fff001fed4b = t790;
    *(uint8_t*)0x7fff001fed4a = t791;
    *(uint8_t*)0x7fff001fed49 = t792;
    *(uint64_t*)0x7fff001fed48 = v8596;

    // 0x1422313d8: mov qword ptr [r8 + rsi], rcx
    *(uint64_t*)0x7fff001fed80 = v8609;

    // 0x1422313dc: and r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t793;

    // 0x142231423: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t794;
    *(uint8_t*)0x7fff001fedfe = t795;
    *(uint8_t*)0x7fff001fedfd = t796;
    *(uint8_t*)0x7fff001fedfc = t797;
    *(uint8_t*)0x7fff001fedfb = t798;
    *(uint8_t*)0x7fff001fedfa = t799;
    *(uint8_t*)0x7fff001fedf9 = t800;
    *(uint64_t*)0x7fff001fedf8 = v8627;

    // 0x14223142e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t801;
    *(uint8_t*)0x7fff001fed76 = t802;
    *(uint8_t*)0x7fff001fed75 = t803;
    *(uint8_t*)0x7fff001fed74 = t804;
    *(uint8_t*)0x7fff001fed73 = t805;
    *(uint8_t*)0x7fff001fed72 = t806;
    *(uint8_t*)0x7fff001fed71 = t807;
    *(uint64_t*)0x7fff001fed70 = v8715;

    // 0x142231440: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8734;

    // 0x14223146b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t808;
    *(uint8_t*)0x7fff001fee26 = t809;
    *(uint8_t*)0x7fff001fee25 = t810;
    *(uint8_t*)0x7fff001fee24 = t811;
    *(uint8_t*)0x7fff001fee23 = t812;
    *(uint8_t*)0x7fff001fee22 = t813;
    *(uint8_t*)0x7fff001fee21 = t814;
    *(uint64_t*)0x7fff001fee20 = v8778;

    // 0x142231484: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8816;

    // 0x1422314ce: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8903;

    // 0x1422314e9: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8649;

    // 0x142231510: mov qword ptr [r15 + rsi], rcx
    *(uint8_t*)0x7fff001fed87 = 0xaf;
    *(uint8_t*)0x7fff001fed86 = 0xc9;
    *(uint8_t*)0x7fff001fed85 = 0xe0;
    *(uint8_t*)0x7fff001fed84 = 0xcd;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0x5a;
    *(uint8_t*)0x7fff001fed81 = 0x1a;
    *(uint64_t*)0x7fff001fed80 = v8976;

    // 0x14223151c: mov qword ptr [r11 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x27;
    *(uint64_t*)0x7fff001ff008 = v8993;

    // 0x14223153b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb0dd204abe6ee503;

    // 0x142231542: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9055;

    // 0x14223157c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9114;

    // 0x1422315b2: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xea;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0x97;
    *(uint8_t*)0x7fff001fedd4 = 0x14;
    *(uint8_t*)0x7fff001fedd3 = 0xeb;
    *(uint8_t*)0x7fff001fedd2 = 0xa1;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v9185;

    // 0x14223164d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9376;

    // 0x142231672: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9422;

    // 0x1422316c1: cmp r11, rcx
    *(bytes<0>*)<sym> = t815;

    // 0x1422316f0: movzx ecx, bl
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x1422316f3: and edi, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x1422316f8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t819;
    *(uint8_t*)0x7fff001fee16 = t820;
    *(uint8_t*)0x7fff001fee15 = t821;
    *(uint8_t*)0x7fff001fee14 = t822;
    *(uint8_t*)0x7fff001fee13 = t823;
    *(uint8_t*)0x7fff001fee12 = t824;
    *(uint8_t*)0x7fff001fee11 = t825;
    *(uint64_t*)0x7fff001fee10 = v9581;

    // 0x142231827: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t826;
    *(uint8_t*)0x7fff001fed7e = t827;
    *(uint8_t*)0x7fff001fed7d = t828;
    *(uint8_t*)0x7fff001fed7c = t829;
    *(uint8_t*)0x7fff001fed7b = t830;
    *(uint8_t*)0x7fff001fed7a = t831;
    *(uint8_t*)0x7fff001fed79 = t832;
    *(uint64_t*)0x7fff001fed78 = v9934;

    // 0x1422318ec: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10154;

    // 0x142231938: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2c35509389b4c72;

    // 0x1422319c3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t833;
    *(uint8_t*)0x7fff001fee26 = t834;
    *(uint8_t*)0x7fff001fee25 = t835;
    *(uint8_t*)0x7fff001fee24 = t836;
    *(uint8_t*)0x7fff001fee23 = t837;
    *(uint8_t*)0x7fff001fee22 = t838;
    *(uint8_t*)0x7fff001fee21 = t839;
    *(uint64_t*)0x7fff001fee20 = v10436;

    // 0x142231a07: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x5d;
    *(uint8_t*)0x7fff001fedbe = 0xb2;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0x4c;
    *(uint8_t*)0x7fff001fedbb = 0xfe;
    *(uint8_t*)0x7fff001fedba = 0x23;
    *(uint8_t*)0x7fff001fedb9 = 0x5d;
    *(uint64_t*)0x7fff001fedb8 = v10508;

    // 0x142231a1c: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v8466;

    // 0x142231a28: and r9d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x142231a2e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t841;
    *(uint8_t*)0x7fff001fedb6 = t842;
    *(uint8_t*)0x7fff001fedb5 = t843;
    *(uint8_t*)0x7fff001fedb4 = t844;
    *(uint8_t*)0x7fff001fedb3 = t845;
    *(uint8_t*)0x7fff001fedb2 = t846;
    *(uint8_t*)0x7fff001fedb1 = t847;
    *(uint64_t*)0x7fff001fedb0 = v10574;

    // 0x142231a36: or qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t848;
    *(uint8_t*)0x7fff001fee16 = t849;
    *(uint8_t*)0x7fff001fee15 = t850;
    *(uint8_t*)0x7fff001fee14 = t851;
    *(uint8_t*)0x7fff001fee13 = t852;
    *(uint8_t*)0x7fff001fee12 = t853;
    *(uint8_t*)0x7fff001fee11 = t854;
    *(uint64_t*)0x7fff001fee10 = t380;

    // 0x142231a41: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t855;
    *(uint8_t*)0x7fff001fee0e = t856;
    *(uint8_t*)0x7fff001fee0d = t857;
    *(uint8_t*)0x7fff001fee0c = t858;
    *(uint8_t*)0x7fff001fee0b = t859;
    *(uint8_t*)0x7fff001fee0a = t860;
    *(uint8_t*)0x7fff001fee09 = t861;
    *(uint64_t*)0x7fff001fee08 = v10612;

    // 0x142231a49: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t862;
    *(uint8_t*)0x7fff001fedce = t863;
    *(uint8_t*)0x7fff001fedcd = t864;
    *(uint8_t*)0x7fff001fedcc = t865;
    *(uint8_t*)0x7fff001fedcb = t866;
    *(uint8_t*)0x7fff001fedca = t867;
    *(uint8_t*)0x7fff001fedc9 = t868;
    *(uint64_t*)0x7fff001fedc8 = v10630;

    // 0x142231a50: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t869;
    *(uint8_t*)0x7fff001fedc6 = t870;
    *(uint8_t*)0x7fff001fedc5 = t871;
    *(uint8_t*)0x7fff001fedc4 = t872;
    *(uint8_t*)0x7fff001fedc3 = t873;
    *(uint8_t*)0x7fff001fedc2 = t874;
    *(uint8_t*)0x7fff001fedc1 = t875;
    *(uint64_t*)0x7fff001fedc0 = v10645;

    // 0x142231a59: mov r12d, r13d
    *(bytes<0>*)<sym> = t876;

    // 0x142231a5c: and r12d, edx
    *(bytes<0>*)<sym> = t877;

    // 0x142231a5f: mov eax, r13d
    *(bytes<0>*)<sym> = t876;

    // 0x142231a62: and eax, 0xaa3061
    *(bytes<0>*)<sym> = t878;

    // 0x142231a67: add eax, eax
    *(bytes<0>*)<sym> = t879;

    // 0x142231a69: lea r8d, [r13 + 0x1aa3061]
    *(bytes<0>*)<sym> = t880;

    // 0x142231a70: and r8d, edx
    *(bytes<0>*)<sym> = t881;

    // 0x142231a73: neg eax
    *(bytes<0>*)<sym> = t882;

    // 0x142231a75: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t883;

    // 0x142231a79: add esi, 0x1aa3061
    *(bytes<0>*)<sym> = t884;

    // 0x142231a7f: and esi, edx
    *(bytes<0>*)<sym> = t885;

    // 0x142231a88: mov ecx, eax
    *(bytes<0>*)<sym> = t886;

    // 0x142231a8a: and ecx, edx
    *(bytes<0>*)<sym> = t887;

    // 0x142231a93: and edi, 0x16fa17b
    *(bytes<0>*)<sym> = t888;

    // 0x142231a9c: cmp esi, r8d
    *(bytes<0>*)<sym> = t889;

    // 0x142231aa3: cmp r8d, r12d
    *(bytes<0>*)<sym> = t890;

    // 0x142231aa6: adc eax, 0xb7d0bd
    *(bytes<0>*)<sym> = t891;

    // 0x142231aae: sub r8d, edi
    *(bytes<0>*)<sym> = t892;

    // 0x142231ab1: sub r8d, r10d
    *(bytes<0>*)<sym> = t893;

    // 0x142231abe: and r12d, edx
    *(bytes<0>*)<sym> = t894;

    // 0x142231ac1: and eax, edx
    *(bytes<0>*)<sym> = t895;

    // 0x142231ace: and r13d, 0x2a3a
    *(bytes<0>*)<sym> = t896;

    // 0x142231ad5: add edi, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x142231ad8: neg edi
    *(bytes<0>*)<sym> = t898;

    // 0x142231add: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t899;

    // 0x142231ae7: and r8d, r10d
    *(bytes<0>*)<sym> = t900;

    // 0x142231aec: cmp r12d, eax
    *(bytes<0>*)<sym> = t901;

    // 0x142231af3: or edi, r8d
    *(bytes<0>*)<sym> = t902;

    // 0x142231af6: or edi, r13d
    *(bytes<0>*)<sym> = t903;

    // 0x142231af9: cmp eax, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x142231aff: sub edx, edi
    *(bytes<0>*)<sym> = t905;

    // 0x142231b11: add edx, 0x151d
    *(bytes<0>*)<sym> = t906;

    // 0x142231b1e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t907;
    *(uint8_t*)0x7fff001fedde = t908;
    *(uint8_t*)0x7fff001feddd = t909;
    *(uint8_t*)0x7fff001feddc = t910;
    *(uint8_t*)0x7fff001feddb = t911;
    *(uint8_t*)0x7fff001fedda = t912;
    *(uint8_t*)0x7fff001fedd9 = t913;
    *(uint64_t*)0x7fff001fedd8 = v11017;

    // 0x142231b3a: or qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9055;

    // 0x142231ba0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t914;
    *(uint8_t*)0x7fff001fee1e = t915;
    *(uint8_t*)0x7fff001fee1d = t916;
    *(uint8_t*)0x7fff001fee1c = t917;
    *(uint8_t*)0x7fff001fee1b = t918;
    *(uint8_t*)0x7fff001fee1a = t919;
    *(uint8_t*)0x7fff001fee19 = t920;
    *(uint64_t*)0x7fff001fee18 = v11140;

    // 0x142231c2f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t921;
    *(uint8_t*)0x7fff001fee16 = t922;
    *(uint8_t*)0x7fff001fee15 = t923;
    *(uint8_t*)0x7fff001fee14 = t924;
    *(uint8_t*)0x7fff001fee13 = t925;
    *(uint8_t*)0x7fff001fee12 = t926;
    *(uint8_t*)0x7fff001fee11 = t927;
    *(uint64_t*)0x7fff001fee10 = v11155;

    // 0x142231c6b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t928;
    *(uint8_t*)0x7fff001fee2e = t929;
    *(uint8_t*)0x7fff001fee2d = t930;
    *(uint8_t*)0x7fff001fee2c = t931;
    *(uint8_t*)0x7fff001fee2b = t932;
    *(uint8_t*)0x7fff001fee2a = t933;
    *(uint8_t*)0x7fff001fee29 = t934;
    *(uint64_t*)0x7fff001fee28 = v11395;

    // 0x142231cb3: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t935;
    *(uint8_t*)0x7fff001fee46 = t936;
    *(uint8_t*)0x7fff001fee45 = t937;
    *(uint8_t*)0x7fff001fee44 = t938;
    *(uint8_t*)0x7fff001fee43 = t939;
    *(uint8_t*)0x7fff001fee42 = t940;
    *(uint8_t*)0x7fff001fee41 = t941;
    *(uint64_t*)0x7fff001fee40 = v11497;

    // 0x142231cb7: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t942;
    *(uint8_t*)0x7fff001fee4e = t943;
    *(uint8_t*)0x7fff001fee4d = t944;
    *(uint8_t*)0x7fff001fee4c = t945;
    *(uint8_t*)0x7fff001fee4b = t946;
    *(uint8_t*)0x7fff001fee4a = t947;
    *(uint8_t*)0x7fff001fee49 = t948;
    *(uint64_t*)0x7fff001fee48 = v11487;

    // 0x142231ce0: mov qword ptr [r12 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t949;
    *(uint8_t*)0x7fff001fee8e = t950;
    *(uint8_t*)0x7fff001fee8d = t951;
    *(uint8_t*)0x7fff001fee8c = t952;
    *(uint8_t*)0x7fff001fee8b = t953;
    *(uint8_t*)0x7fff001fee8a = t954;
    *(uint8_t*)0x7fff001fee89 = t955;
    *(uint64_t*)0x7fff001fee88 = v11537;

    // 0x142231d07: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t956;
    *(uint8_t*)0x7fff001fef36 = t957;
    *(uint8_t*)0x7fff001fef35 = t958;
    *(uint8_t*)0x7fff001fef34 = t959;
    *(uint8_t*)0x7fff001fef33 = t960;
    *(uint8_t*)0x7fff001fef32 = t961;
    *(uint8_t*)0x7fff001fef31 = t962;
    *(uint64_t*)0x7fff001fef30 = v11568;

    // 0x142231d6b: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t963;
    *(uint8_t*)0x7fff001fefb6 = t964;
    *(uint8_t*)0x7fff001fefb5 = t965;
    *(uint8_t*)0x7fff001fefb4 = t966;
    *(uint8_t*)0x7fff001fefb3 = t967;
    *(uint8_t*)0x7fff001fefb2 = t968;
    *(uint8_t*)0x7fff001fefb1 = t969;
    *(uint64_t*)0x7fff001fefb0 = v11683;

    // 0x142231da5: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t970;
    *(uint8_t*)0x7fff001fefde = t971;
    *(uint8_t*)0x7fff001fefdd = t972;
    *(uint8_t*)0x7fff001fefdc = t973;
    *(uint8_t*)0x7fff001fefdb = t974;
    *(uint8_t*)0x7fff001fefda = t975;
    *(uint8_t*)0x7fff001fefd9 = t976;
    *(uint64_t*)0x7fff001fefd8 = v11746;

    // 0x142231dbd: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11775;

    // 0x14047055b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x140470560;

    // 0x140470568: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x14047056c;

    // 0x1400827b8: push rsi
    *(uint8_t*)0x7fff001feff7 = t977;
    *(uint8_t*)0x7fff001feff6 = t978;
    *(uint8_t*)0x7fff001feff5 = t979;
    *(uint8_t*)0x7fff001feff4 = t980;
    *(uint8_t*)0x7fff001feff3 = t981;
    *(uint8_t*)0x7fff001feff2 = t982;
    *(uint8_t*)0x7fff001feff1 = t983;
    *(uint64_t*)0x7fff001feff0 = v11914;

    // 0x1400827b9: push rdi
    *(uint8_t*)0x7fff001fefef = t984;
    *(uint8_t*)0x7fff001fefee = t985;
    *(uint8_t*)0x7fff001fefed = t986;
    *(uint8_t*)0x7fff001fefec = t987;
    *(uint8_t*)0x7fff001fefeb = t988;
    *(uint8_t*)0x7fff001fefea = t989;
    *(uint8_t*)0x7fff001fefe9 = t990;
    *(uint64_t*)0x7fff001fefe8 = v11946;

    // 0x1400827ba: push rbx
    *(uint8_t*)0x7fff001fefe7 = t991;
    *(uint8_t*)0x7fff001fefe6 = t992;
    *(uint8_t*)0x7fff001fefe5 = t993;
    *(uint8_t*)0x7fff001fefe4 = t994;
    *(uint8_t*)0x7fff001fefe3 = t995;
    *(uint8_t*)0x7fff001fefe2 = t996;
    *(uint8_t*)0x7fff001fefe1 = t997;
    *(uint64_t*)0x7fff001fefe0 = v11944;

    // 0x140082885: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0x28;
    *(uint64_t*)0x7fff001fefb8 = 0x140082888;

    // 0xfd214b08bf20e430: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t998;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t998;

    // 0xfd214b08bf20e432: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t999;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t999;

    // 0xfd214b08bf20e434: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1000;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1000;

    // 0xfd214b08bf20e436: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1001;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1001;

    // 0xfd214b08bf20e438: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1002;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1002;

    // 0xfd214b08bf20e43a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1003;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1003;

    // 0xfd214b08bf20e43c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1004;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1004;

    // 0xfd214b08bf20e43e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1005;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1005;

    // 0xfd214b08bf20e440: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1006;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1006;

    // 0xfd214b08bf20e442: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1007;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1007;

    // 0xfd214b08bf20e444: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1008;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1008;

    // 0xfd214b08bf20e446: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1009;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1009;

    // 0xfd214b08bf20e448: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1010;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1010;

    // 0xfd214b08bf20e44a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1011;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1011;

    // 0xfd214b08bf20e44c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1012;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1012;

    // 0xfd214b08bf20e44e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1013;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1013;

    // 0xfd214b08bf20e450: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1014;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1014;

    // 0xfd214b08bf20e452: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1015;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1015;

    // 0xfd214b08bf20e454: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1016;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1016;

    // 0xfd214b08bf20e456: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1017;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1017;

    // 0xfd214b08bf20e458: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1018;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1018;

    // 0xfd214b08bf20e45a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1019;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1019;

    // 0xfd214b08bf20e45c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1020;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1020;

    // 0xfd214b08bf20e45e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1021;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1021;

    // 0xfd214b08bf20e460: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1022;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1022;

    // 0xfd214b08bf20e462: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1023;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1023;

    // 0xfd214b08bf20e464: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1024;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1024;

    // 0xfd214b08bf20e466: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1025;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1025;

    // 0xfd214b08bf20e468: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1026;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1026;

    // 0xfd214b08bf20e46a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1027;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1027;

    // 0xfd214b08bf20e46c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1028;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1028;

    // 0xfd214b08bf20e46e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1029;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1029;

    // 0xfd214b08bf20e470: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1030;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1030;

    // 0xfd214b08bf20e472: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1031;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1031;

    // 0xfd214b08bf20e474: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1032;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1032;

    // 0xfd214b08bf20e476: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1033;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1033;

    // 0xfd214b08bf20e478: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1034;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1034;

    // 0xfd214b08bf20e47a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1035;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1035;

    // 0xfd214b08bf20e47c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1036;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1036;

    // 0xfd214b08bf20e47e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1037;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1037;

    // 0xfd214b08bf20e480: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1038;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t1038;
```
