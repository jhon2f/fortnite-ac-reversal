# Devirtualized pseudocode — chain bdll_1803c9387

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9387` |
| seed | `0x634ae3e035645b5d` |
| insns_emulated | `4000` |
| expected_insns | `1174` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18174ad02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3548 |
| raw mem_writes | 4538 |
| stmts after lifting | 8086 |
| constant-only writes before fold | 5060 |
| constant-only writes after fold  | 5060 |
| byte-stores coalesced | 455 |
| stmts killed by DCE | 4214 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xaa4cd0fbaa92c4a0
   rcx = 0xf
   rdx = 0xad32669b95a5cb37
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fed08
   rip = 0x18174ad06
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2961)
    t2 = zext<?>(v2966)
    t3 = (v2974 >> 0x1a)
    t4 = concat(0x0, ((v3003 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3011)
    t6 = (v3014 << 0x1a)
    t7 = (v2967 | v3016)
    t8 = (v3030 >> 0x34)
    t9 = concat(0x0, ((v3062 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3066)
   t11 = (v3023 & v3074)
   t12 = (v3093 - v2884)
   t13 = (v3095 + v3076)
   t14 = zext<?>(v3111)
   t15 = (v3112 << 0x34)
   t16 = (v3103 + v3120)
   t17 = (v3141 - v2884)
   t18 = (v3085 + v3154)
   t19 = (v3173 - v3135)
   t20 = (v2952 + v2884)
   t21 = (v3189 + v3135)
   t22 = (v3213 ^ v3211)
   t23 = (v3217 * v3211)
   t24 = (v3228 >> 0x3c)
   t25 = (v3237 >> 0x20)
   t26 = (v3239 >> (zext<64>(extract<7:0>(v3230)) & 0x3f))
   t27 = (v3197 + v3205)
   t28 = (v3246 ^ v3224)
   t29 = (v3261 * v3211)
   t30 = (v3274 ^ v3272)
   t31 = (v3278 * v3272)
   t32 = (v3289 >> 0x3c)
   t33 = (v3298 >> 0x20)
   t34 = (v3300 >> (zext<64>(extract<7:0>(v3291)) & 0x3f))
   t35 = (v3307 ^ v3285)
   t36 = (v3314 * v3272)
   t37 = (v3321 ^ v3268)
   t38 = (v3332 ^ v3325)
   t39 = (v3343 ^ v3341)
   t40 = (v3356 * v3341)
   t41 = (v3367 >> 0x3c)
   t42 = (v3376 >> 0x20)
   t43 = (v3378 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t44 = (v3385 ^ v3363)
   t45 = (v3392 * v3341)
   t46 = (v3399 ^ v3268)
   t47 = (v3421 ^ v3403)
   t48 = (v3423 | v3334)
   t49 = concat(0x0, ((v3461 == 1) ? 0x1 : 0x0))
   t50 = (v3276 ^ v3465)
   t51 = (v3467 * v3465)
   t52 = (v3478 >> 0x3c)
   t53 = (v3487 >> 0x20)
   t54 = (v3489 >> (zext<64>(extract<7:0>(v3480)) & 0x3f))
   t55 = (v3496 ^ v3474)
   t56 = (v3503 * v3465)
   t57 = (v3510 ^ v3268)
   t58 = concat(0x0, ((v3529 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3535)
   t60 = (v3556 * v3543)
   t61 = (v3558 + v2234)
   t62 = (v3811 - v3644)
   t63 = (v3815 + v3793)
   t64 = (v3876 - v3672)
   t65 = (v3793 + v3878)
   t66 = (v3964 - v3441)
   t67 = (v3979 + v3957)
   t68 = (v3987 - v3995)
   t69 = (v4007 + v3999)
   t70 = (v4034 - v4044)
   t71 = (v4056 + v4048)
   t72 = (v4066 + v4044)
   t73 = (v4074 + v4082)
   t74 = (v3966 + v3803)
   t75 = (v3803 + v3886)
   t76 = (v4385 - v4367)
   t77 = (v4395 + v4367)
   t78 = zext<?>(v4431)
   t79 = zext<?>(v4436)
   t80 = concat(0x0, ((v4453 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4463)
   t82 = (v4472 << 0x1a)
   t83 = (v4437 | v4474)
   t84 = concat(0x0, ((v4500 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4504)
   t86 = zext<?>(v4512)
   t87 = (v4513 << 0x34)
   t88 = (v4481 & v4528)
   t89 = (v4530 | v4521)
   t90 = (v4923 - v4577)
   t91 = (v4943 - v4429)
   t92 = (v4945 + v4577)
   t93 = (v4953 + v4970)
   t94 = (v4935 + v3154)
   t95 = (v4984 - v4994)
   t96 = (v4420 + v4429)
   t97 = (v5006 + v4994)
   t98 = (v5024 ^ v5022)
   t99 = (v5026 * v5022)
  t100 = (v5037 >> 0x3c)
  t101 = (v5046 >> 0x20)
  t102 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
  t103 = (v5014 + v5064)
  t104 = (v5055 ^ v5033)
  t105 = (v5087 * v5022)
  t106 = (v5094 ^ v3268)
  t107 = (v5105 + v5098)
  t108 = (v5107 * v3536)
  t109 = concat(extract<63:8>(v4429), 0x1)
  t110 = (v5501 - v5221)
  t111 = (v5511 + v5221)
  t112 = (v5523 - v5515)
  t113 = (v5533 + v5525)
  t114 = (v5601 + v5515)
  t115 = (v5675 - v5605)
  t116 = (v6016 - v5685)
  t117 = (v6034 - v5715)
  t118 = (v6061 + v6053)
  t119 = (v6219 + v5685)
  t120 = (v6229 - v6221)
  t121 = (v6610 - v5685)
  t122 = (v6612 - v5715)
  t123 = (v6628 - v6252)
  t124 = (v6644 + v6636)
  t125 = (v6221 + v3592)
  t126 = (v6654 + v6252)
  t127 = (v6670 + v6662)
  t128 = (v6764 >> 0x34)
  t129 = (v3765 + v4205)
  t130 = (v6786 * v6766)
  t131 = (v6766 + v6792)
  t132 = (v6788 + v6792)
  t133 = (v6794 - v6782)
  t134 = (v6802 - v6782)
  t135 = (v6782 + v4174)
  t136 = (v6818 - v6836)
  t137 = (v6826 + v6836)
  t138 = (v6856 + v6848)
  t139 = (v6900 * v6902)
  t140 = (v6910 * v6908)
  t141 = (v6916 * v6902)
  t142 = (v6904 + v6937)
  t143 = (v6923 - v6937)
  t144 = (v6912 - v6937)
  t145 = (v6971 + v6957)
  t146 = (v6973 - v6967)
  t147 = (v6967 + v6989)
  t148 = (v6941 + v6993)
  t149 = (v6949 - v6993)
  t150 = (v6957 + v3631)
  t151 = (v7011 - v6967)
  t152 = (v7019 - v6989)
  t153 = (v7062 + v7039)
  t154 = (v7496 - v7494)
  t155 = (v7514 - v7494)
  t156 = (v7516 - v7510)
  t157 = (v7498 - v7510)
  t158 = (v7536 - v7532)
  t159 = (v7554 & v7552)
  t160 = (v7563 * v7556)
  t161 = (v7556 - v7494)
  t162 = (v7565 - v7494)
  t163 = (v7569 - v7510)
  t164 = (v7577 - v7510)
  t165 = (v7510 + v6570)
  t166 = (v7601 + v7490)
  t167 = (v7623 - v7532)
  t168 = (v7639 - v7532)
  t169 = (v7609 + v7532)
  t170 = (v7647 - v7671)
  t171 = (v7663 + v7671)
  t172 = (v7718 + v2884)
  t173 = (v7733 - v7725)
  t174 = (v7743 * v7745)
  t175 = (v7735 + v7745)
  t176 = (v7747 + v7735)
  t177 = (v7759 - v7755)
  t178 = (v7751 - v7755)
  t179 = (v7785 - v7755)
  t180 = (v7755 + v7725)
  t181 = (v7775 - v7809)
  t182 = (v7793 - v7809)
  t183 = (v7801 + v7809)
  t184 = (v7821 - v7839)
  t185 = (v7829 + v7839)
  t186 = (v7859 + v7851)
  t187 = (v7861 + v7869)
  t188 = (v8638 * v3536)
  t189 = (v8644 + v8640)
  t190 = (v8640 - v8654)
  t191 = (v8666 + v8658)
  t192 = (v8658 - v8676)
  t193 = (v8688 + v8680)
  t194 = (v8680 - v8698)
  t195 = (v8710 + v8702)
  t196 = (v8732 + v8724)
  t197 = (v8724 - v8742)
  t198 = (v8754 + v8746)
  t199 = (v8654 + v3573)
  t200 = (v8768 + v8676)
  t201 = (v8776 + v8698)
  t202 = (v8792 + v8742)
  t203 = (v8816 + v8808)
  t204 = (v8818 + v6693)
  t205 = (v9032 * v9030)
  t206 = (v9038 >> 0x20)
  t207 = (v9047 >> 0x3c)
  t208 = (v9040 >> (zext<64>(extract<7:0>(v9049)) & 0x3f))
  t209 = (v9056 ^ v9034)
  t210 = (v9067 * v9030)
  t211 = (v9074 ^ v9024)
  t212 = (v9020 << 0x34)
  t213 = (v9085 | v8876)
  t214 = (v9099 * v9078)
  t215 = (v9105 ^ v9101)
  t216 = (v9063 * v9078)
  t217 = (v9134 ^ v9026)
  t218 = zext<?>(v9156)
  t219 = zext<?>(v9161)
  t220 = (v9169 << (zext<64>(extract<7:0>(v9161)) & 0x3f))
  t221 = (v10099 - v10041)
  t222 = (v10101 - v10069)
  t223 = (v10128 + v10120)
  t224 = (v10069 + v10041)
  t225 = (v11476 - v11402)
  t226 = (v11465 + v11478)
  t227 = (v11496 + v11488)
  t228 = (v11510 - v11506)
  t229 = (v11506 + v11402)
  t230 = (v11814 - v11474)
  t231 = (v11806 + v10101)
  t232 = (v11795 + v11474)
  t233 = (v12009 - v12005)
  t234 = (v12017 + v12005)
  t235 = (v12057 + v11478)
  t236 = (v12072 + v12064)
  t237 = (v11486 + v12084)
  t238 = (v12147 - v12084)
  t239 = (v12618 ^ v12614)
  t240 = (v12620 * v12614)
  t241 = (v12631 >> 0x3c)
  t242 = (v12640 >> 0x20)
  t243 = (v12642 >> (zext<64>(extract<7:0>(v12633)) & 0x3f))
  t244 = (v12649 ^ v12627)
  t245 = (v12668 * v12614)
  t246 = (v12681 ^ v12679)
  t247 = (v12683 * v12679)
  t248 = (v12694 >> 0x3c)
  t249 = (v12703 >> 0x20)
  t250 = (v12705 >> (zext<64>(extract<7:0>(v12696)) & 0x3f))
  t251 = (v12712 ^ v12690)
  t252 = (v12719 * v12679)
  t253 = (v12726 ^ v12675)
  t254 = (v12739 ^ v12737)
  t255 = (v12741 * v12737)
  t256 = (v12752 >> 0x3c)
  t257 = (v12761 >> 0x20)
  t258 = (v12763 >> (zext<64>(extract<7:0>(v12754)) & 0x3f))
  t259 = (v12777 ^ v12730)
  t260 = (v12770 ^ v12748)
  t261 = (v12786 * v12737)
  t262 = (v12793 ^ v12675)
  t263 = (v12804 ^ v12797)
  t264 = (v12806 | v12779)
  t265 = (v12822 ^ v12820)
  t266 = (v12824 * v12820)
  t267 = (v12835 >> 0x3c)
  t268 = (v12844 >> 0x20)
  t269 = (v12846 >> (zext<64>(extract<7:0>(v12837)) & 0x3f))
  t270 = (v12853 ^ v12831)
  t271 = (v12860 * v12820)
  t272 = (v12867 ^ v12675)
  t273 = (v12878 ^ v12871)
  t274 = (v12880 | v12813)
  t275 = concat(0x0, ((v13015 == 1) ? 0x1 : 0x0))
  t276 = (v12616 ^ v13060)
  t277 = (v13062 * v13060)
  t278 = (v13073 >> 0x3c)
  t279 = (v13082 >> 0x20)
  t280 = zext<?>(v13091)
  t281 = (v13084 >> (zext<64>(extract<7:0>(v13075)) & 0x3f))
  t282 = (v13094 ^ v13069)
  t283 = (v13101 * v13060)
  t284 = (v13108 ^ v12675)
  t285 = (v13112 - v12660)
  t286 = (v13143 + v13135)
  t287 = (v13204 - v13206)
  t288 = (v13246 - v13206)
  t289 = (v13208 - v13283)
  t290 = -(v13283)
  t291 = (v13277 + v13307)
  t292 = (v13281 + v13311)
  t293 = (v13267 - v13311)
  t294 = (v13291 - v13307)
  t295 = (v13319 + v13343)
  t296 = (v13335 - v13343)
  t297 = (v13626 - v13529)
  t298 = (v13674 - v13619)
  t299 = (v13676 - v13670)
  t300 = (v13684 + v13656)
  t301 = (v13792 - v13790)
  t302 = (v13903 - v13895)
  t303 = (v13919 + v13895)
  t304 = (v13899 + v13923)
  t305 = -(v13923)
  t306 = (v13998 + v13019)
  t307 = (v15348 - v15352)
  t308 = (v15375 + v15354)
  t309 = (v15401 + v15393)
  t310 = (v15784 - v15749)
  t311 = (v15749 + v15352)
  t312 = (v16557 + v16564)
  t313 = (v16574 + v16566)
  t314 = (v16631 + v16564)
  t315 = (v16646 + v16638)
  t316 = (v17538 + v15354)
  t317 = (v17553 + v17545)
  t318 = (v18424 ^ v18420)
  t319 = (v18426 * v18420)
  t320 = (v18437 >> 0x3c)
  t321 = (v18446 >> 0x20)
  t322 = (v18448 >> (zext<64>(extract<7:0>(v18439)) & 0x3f))
  t323 = (v18489 ^ v18491)
  t324 = (v18493 * v18491)
  t325 = (v18504 >> 0x3c)
  t326 = (v18513 >> 0x20)
  t327 = (v18515 >> (zext<64>(extract<7:0>(v18506)) & 0x3f))
  t328 = (v18455 ^ v18433)
  t329 = (v18529 * v18420)
  t330 = (v18522 ^ v18500)
  t331 = (v18540 * v18491)
  t332 = (v18547 ^ v18536)
  t333 = (v18558 ^ v18551)
  t334 = (v18569 ^ v18567)
  t335 = (v18571 * v18567)
  t336 = (v18582 >> 0x3c)
  t337 = (v18591 >> 0x20)
  t338 = (v18593 >> (zext<64>(extract<7:0>(v18584)) & 0x3f))
  t339 = (v18600 ^ v18578)
  t340 = (v18607 * v18567)
  t341 = (v18614 ^ v18536)
  t342 = (v18625 ^ v18618)
  t343 = (v18627 | v18560)
  t344 = (v18643 ^ v18641)
  t345 = (v18645 * v18641)
  t346 = (v18656 >> 0x3c)
  t347 = (v18665 >> 0x20)
  t348 = (v18667 >> (zext<64>(extract<7:0>(v18658)) & 0x3f))
  t349 = (v18674 ^ v18652)
  t350 = (v18681 * v18641)
  t351 = (v18688 ^ v18536)
  t352 = (v18699 ^ v18692)
  t353 = (v18701 | v18634)
  t354 = concat(extract<63:8>(v18708), ((v18713 == 0) ? 0x1 : 0x0))
  t355 = concat(extract<63:8>(v18708), 0x0)
  t356 = (v19804 - v19806)
  t357 = (v19830 - v19828)
  t358 = concat(extract<63:8>(v19993), 0x0)
  t359 = (v20589 - v20591)
  t360 = (v20607 - v20591)
  t361 = (v20609 - v20603)
  t362 = (v20625 + v20603)
  t363 = (v20591 + v20629)
  t364 = -(v20629)
  t365 = (v20678 - v20676)
  t366 = (v22200 - v22198)
  t367 = (v22202 - v22142)
  t368 = (v22218 + v22210)
  t369 = (v22142 + v22198)
  t370 = (v22274 + v22228)
  t371 = (v22387 ^ v22385)
  t372 = (v22389 * v22385)
  t373 = (v22400 >> 0x3c)
  t374 = (v22409 >> 0x20)
  t375 = (v22411 >> (zext<64>(extract<7:0>(v22402)) & 0x3f))
  t376 = (v22418 ^ v22396)
  t377 = (v22447 * v22385)
  t378 = (v22460 ^ v22458)
  t379 = (v22462 * v22458)
  t380 = (v22473 >> 0x3c)
  t381 = (v22482 >> 0x20)
  t382 = (v22484 >> (zext<64>(extract<7:0>(v22475)) & 0x3f))
  t383 = (v22491 ^ v22469)
  t384 = (v22498 * v22458)
  t385 = (v22454 ^ v22505)
  t386 = (v22518 ^ v22516)
  t387 = (v22520 * v22516)
  t388 = (v22531 >> 0x3c)
  t389 = (v22540 >> 0x20)
  t390 = (v22542 >> (zext<64>(extract<7:0>(v22533)) & 0x3f))
  t391 = (v22556 + v22509)
  t392 = (v22549 ^ v22527)
  t393 = (v22566 * v22516)
  t394 = (v22573 ^ v22505)
  t395 = (v22586 ^ v22584)
  t396 = (v22588 * v22584)
  t397 = (v22599 >> 0x3c)
  t398 = (v22608 >> 0x20)
  t399 = (v22610 >> (zext<64>(extract<7:0>(v22601)) & 0x3f))
  t400 = (v22624 ^ v22577)
  t401 = (v22617 ^ v22595)
  t402 = (v22633 * v22584)
  t403 = (v22644 - v22282)
  t404 = (v22654 + v22646)
  t405 = (v22646 + v21346)
  t406 = (v22640 ^ v22505)
  t407 = (v22726 ^ v22719)
  t408 = (v22728 | v22626)
  t409 = concat(0x0, ((v22747 == 1) ? 0x1 : 0x0))
  t410 = (v22753 ^ v22751)
  t411 = (v22755 * v22751)
  t412 = (v22766 >> 0x3c)
  t413 = (v22775 >> 0x20)
  t414 = (v22777 >> (zext<64>(extract<7:0>(v22768)) & 0x3f))
  t415 = (v22784 ^ v22762)
  t416 = (v22791 * v22751)
  t417 = (v22798 ^ v22505)
  t418 = concat(0x0, ((v22817 == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v22823)
  t420 = (v22558 * v22831)
  t421 = (v22970 - v22946)
  t422 = (v22980 + v22946)
  t423 = (v23321 - v23313)
  t424 = (v23333 ^ v23331)
  t425 = (v23335 * v23331)
  t426 = (v23346 >> 0x3c)
  t427 = (v23355 >> 0x20)
  t428 = (v23357 >> (zext<64>(extract<7:0>(v23348)) & 0x3f))
  t429 = (v23371 + v23323)
  t430 = (v23364 ^ v23342)
  t431 = (v23381 * v23331)
  t432 = (v23394 ^ v23392)
  t433 = (v23396 * v23392)
  t434 = (v23407 >> 0x3c)
  t435 = (v23416 >> 0x20)
  t436 = (v23418 >> (zext<64>(extract<7:0>(v23409)) & 0x3f))
  t437 = (v23425 ^ v23403)
  t438 = (v23432 * v23392)
  t439 = (v23388 ^ v23439)
  t440 = (v23452 ^ v23450)
  t441 = (v23454 * v23450)
  t442 = (v23465 >> 0x3c)
  t443 = (v23474 >> 0x20)
  t444 = (v23476 >> (zext<64>(extract<7:0>(v23467)) & 0x3f))
  t445 = (v23490 ^ v23443)
  t446 = (v23483 ^ v23461)
  t447 = (v23499 * v23450)
  t448 = (v23506 ^ v23439)
  t449 = (v23517 ^ v23510)
  t450 = (v23519 | v23492)
  t451 = (v23535 ^ v23533)
  t452 = (v23548 * v23533)
  t453 = (v23559 >> 0x3c)
  t454 = (v23568 >> 0x20)
  t455 = (v23570 >> (zext<64>(extract<7:0>(v23561)) & 0x3f))
  t456 = (v23577 ^ v23555)
  t457 = (v23584 * v23533)
  t458 = (v23591 ^ v23439)
  t459 = (v23602 ^ v23595)
  t460 = (v23604 | v23526)
  t461 = concat(0x0, ((v23627 == 1) ? 0x1 : 0x0))
  t462 = (v23635 ^ v23633)
  t463 = (v23637 * v23633)
  t464 = (v23648 >> 0x3c)
  t465 = (v23657 >> 0x20)
  t466 = (v23659 >> (zext<64>(extract<7:0>(v23650)) & 0x3f))
  t467 = zext<?>(v23673)
  t468 = (v23666 ^ v23644)
  t469 = (v23692 * v23633)
  t470 = (v23699 ^ v23439)
  t471 = (v23611 + v23313)
  t472 = (v23703 - v23710)
  t473 = (v23726 + v23718)
  t474 = (v23728 * v23674)
  t475 = concat(extract<63:8>(v23674), 0x0)
  t476 = (v23710 + v23740)
  t477 = (v23949 - v23912)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2050)
  t486 = extract<55:48>(v2050)
  t487 = extract<47:40>(v2050)
  t488 = extract<39:32>(v2050)
  t489 = extract<31:24>(v2050)
  t490 = extract<23:16>(v2050)
  t491 = extract<15:8>(v2050)
  t492 = extract<63:56>(v2056)
  t493 = extract<55:48>(v2056)
  t494 = extract<47:40>(v2056)
  t495 = extract<39:32>(v2056)
  t496 = extract<31:24>(v2056)
  t497 = extract<23:16>(v2056)
  t498 = extract<15:8>(v2056)
  t499 = extract<63:56>(v2048)
  t500 = extract<55:48>(v2048)
  t501 = extract<47:40>(v2048)
  t502 = extract<39:32>(v2048)
  t503 = extract<31:24>(v2048)
  t504 = extract<23:16>(v2048)
  t505 = extract<15:8>(v2048)
  t506 = extract<63:56>(v2049)
  t507 = extract<55:48>(v2049)
  t508 = extract<47:40>(v2049)
  t509 = extract<39:32>(v2049)
  t510 = extract<31:24>(v2049)
  t511 = extract<23:16>(v2049)
  t512 = extract<15:8>(v2049)
  t513 = extract<63:56>(v2055)
  t514 = extract<55:48>(v2055)
  t515 = extract<47:40>(v2055)
  t516 = extract<39:32>(v2055)
  t517 = extract<31:24>(v2055)
  t518 = extract<23:16>(v2055)
  t519 = extract<15:8>(v2055)
  t520 = extract<63:56>(v2054)
  t521 = extract<55:48>(v2054)
  t522 = extract<47:40>(v2054)
  t523 = extract<39:32>(v2054)
  t524 = extract<31:24>(v2054)
  t525 = extract<23:16>(v2054)
  t526 = extract<15:8>(v2054)
  t527 = extract<63:56>(v2051)
  t528 = extract<55:48>(v2051)
  t529 = extract<47:40>(v2051)
  t530 = extract<39:32>(v2051)
  t531 = extract<31:24>(v2051)
  t532 = extract<23:16>(v2051)
  t533 = extract<15:8>(v2051)
  t534 = extract<63:56>(v2247)
  t535 = extract<55:48>(v2247)
  t536 = extract<47:40>(v2247)
  t537 = extract<39:32>(v2247)
  t538 = extract<31:24>(v2247)
  t539 = extract<23:16>(v2247)
  t540 = extract<15:8>(v2247)
  t541 = extract<63:56>(v2058)
  t542 = extract<55:48>(v2058)
  t543 = extract<47:40>(v2058)
  t544 = extract<39:32>(v2058)
  t545 = extract<31:24>(v2058)
  t546 = extract<23:16>(v2058)
  t547 = extract<15:8>(v2058)
  t548 = extract<63:56>(v2053)
  t549 = extract<55:48>(v2053)
  t550 = extract<47:40>(v2053)
  t551 = extract<39:32>(v2053)
  t552 = extract<31:24>(v2053)
  t553 = extract<23:16>(v2053)
  t554 = extract<15:8>(v2053)
  t555 = extract<63:56>(v2057)
  t556 = extract<55:48>(v2057)
  t557 = extract<47:40>(v2057)
  t558 = extract<39:32>(v2057)
  t559 = extract<31:24>(v2057)
  t560 = extract<23:16>(v2057)
  t561 = extract<15:8>(v2057)
  t562 = extract<31:0>((v2884 + v2959))
  t563 = (v2961 & 0x3ffffff)
  t564 = extract<63:56>(v2976)
  t565 = extract<55:48>(v2976)
  t566 = extract<47:40>(v2976)
  t567 = extract<39:32>(v2976)
  t568 = extract<31:24>(v2976)
  t569 = extract<23:16>(v2976)
  t570 = extract<15:8>(v2976)
  t571 = (v2966 - 0x928)
  t572 = extract<31:0>((v3009 + v2976))
  t573 = extract<63:56>(v3032)
  t574 = extract<55:48>(v3032)
  t575 = extract<47:40>(v3032)
  t576 = extract<39:32>(v3032)
  t577 = extract<31:24>(v3032)
  t578 = extract<23:16>(v3032)
  t579 = extract<15:8>(v3032)
  t580 = (v3011 & 0x3ffffff)
  t581 = (extract<31:0>(v3064) & extract<31:0>(v3009))
  t582 = (v3066 + extract<31:0>(v3032))
  t583 = extract<63:56>(v2884)
  t584 = extract<55:48>(v2884)
  t585 = extract<47:40>(v2884)
  t586 = extract<39:32>(v2884)
  t587 = extract<31:24>(v2884)
  t588 = extract<23:16>(v2884)
  t589 = extract<15:8>(v2884)
  t590 = extract<63:56>(v3154)
  t591 = extract<55:48>(v3154)
  t592 = extract<47:40>(v3154)
  t593 = extract<39:32>(v3154)
  t594 = extract<31:24>(v3154)
  t595 = extract<23:16>(v3154)
  t596 = extract<15:8>(v3154)
  t597 = extract<63:56>(v3276)
  t598 = extract<55:48>(v3276)
  t599 = extract<47:40>(v3276)
  t600 = extract<39:32>(v3276)
  t601 = extract<31:24>(v3276)
  t602 = extract<23:16>(v3276)
  t603 = extract<15:8>(v3276)
  t604 = extract<63:56>(v3268)
  t605 = extract<55:48>(v3268)
  t606 = extract<47:40>(v3268)
  t607 = extract<39:32>(v3268)
  t608 = extract<31:24>(v3268)
  t609 = extract<23:16>(v3268)
  t610 = extract<15:8>(v3268)
  t611 = (v3514 - v3521)
  t612 = (extract<31:0>(v3533) & extract<31:0>(v3463))
  t613 = extract<63:56>(v3536)
  t614 = extract<55:48>(v3536)
  t615 = extract<47:40>(v3536)
  t616 = extract<39:32>(v3536)
  t617 = extract<31:24>(v3535)
  t618 = extract<23:16>(v3535)
  t619 = extract<15:8>(v3535)
  t620 = extract<63:56>(v3573)
  t621 = extract<55:48>(v3573)
  t622 = extract<47:40>(v3573)
  t623 = extract<39:32>(v3573)
  t624 = extract<31:24>(v3573)
  t625 = extract<23:16>(v3573)
  t626 = extract<15:8>(v3573)
  t627 = extract<63:56>(v3605)
  t628 = extract<55:48>(v3605)
  t629 = extract<47:40>(v3605)
  t630 = extract<39:32>(v3605)
  t631 = extract<31:24>(v3605)
  t632 = extract<23:16>(v3605)
  t633 = extract<15:8>(v3605)
  t634 = extract<63:56>(v3618)
  t635 = extract<55:48>(v3618)
  t636 = extract<47:40>(v3618)
  t637 = extract<39:32>(v3618)
  t638 = extract<31:24>(v3618)
  t639 = extract<23:16>(v3618)
  t640 = extract<15:8>(v3618)
  t641 = extract<63:56>(v3631)
  t642 = extract<55:48>(v3631)
  t643 = extract<47:40>(v3631)
  t644 = extract<39:32>(v3631)
  t645 = extract<31:24>(v3631)
  t646 = extract<23:16>(v3631)
  t647 = extract<15:8>(v3631)
  t648 = extract<63:56>(v3646)
  t649 = extract<55:48>(v3646)
  t650 = extract<47:40>(v3646)
  t651 = extract<39:32>(v3646)
  t652 = extract<31:24>(v3646)
  t653 = extract<23:16>(v3646)
  t654 = extract<15:8>(v3646)
  t655 = extract<63:56>(v3674)
  t656 = extract<55:48>(v3674)
  t657 = extract<47:40>(v3674)
  t658 = extract<39:32>(v3674)
  t659 = extract<31:24>(v3674)
  t660 = extract<23:16>(v3674)
  t661 = extract<15:8>(v3674)
  t662 = extract<63:56>(v3765)
  t663 = extract<55:48>(v3765)
  t664 = extract<47:40>(v3765)
  t665 = extract<39:32>(v3765)
  t666 = extract<31:24>(v3765)
  t667 = extract<23:16>(v3765)
  t668 = extract<15:8>(v3765)
  t669 = extract<63:56>(v3838)
  t670 = extract<55:48>(v3838)
  t671 = extract<47:40>(v3838)
  t672 = extract<39:32>(v3838)
  t673 = extract<31:24>(v3838)
  t674 = extract<23:16>(v3838)
  t675 = extract<15:8>(v3838)
  t676 = extract<63:56>(v3861)
  t677 = extract<55:48>(v3861)
  t678 = extract<47:40>(v3861)
  t679 = extract<39:32>(v3861)
  t680 = extract<31:24>(v3861)
  t681 = extract<23:16>(v3861)
  t682 = extract<15:8>(v3861)
  t683 = extract<63:56>(v3672)
  t684 = extract<55:48>(v3672)
  t685 = extract<47:40>(v3672)
  t686 = extract<39:32>(v3672)
  t687 = extract<31:24>(v3672)
  t688 = extract<23:16>(v3672)
  t689 = extract<15:8>(v3672)
  t690 = extract<63:56>(v3907)
  t691 = extract<55:48>(v3907)
  t692 = extract<47:40>(v3907)
  t693 = extract<39:32>(v3907)
  t694 = extract<31:24>(v3907)
  t695 = extract<23:16>(v3907)
  t696 = extract<15:8>(v3907)
  t697 = extract<63:56>(v3922)
  t698 = extract<55:48>(v3922)
  t699 = extract<47:40>(v3922)
  t700 = extract<39:32>(v3922)
  t701 = extract<31:24>(v3922)
  t702 = extract<23:16>(v3922)
  t703 = extract<15:8>(v3922)
  t704 = extract<63:56>(v3813)
  t705 = extract<55:48>(v3813)
  t706 = extract<47:40>(v3813)
  t707 = extract<39:32>(v3813)
  t708 = extract<31:24>(v3813)
  t709 = extract<23:16>(v3813)
  t710 = extract<15:8>(v3813)
  t711 = extract<63:56>(v4086)
  t712 = extract<55:48>(v4086)
  t713 = extract<47:40>(v4086)
  t714 = extract<39:32>(v4086)
  t715 = extract<31:24>(v4086)
  t716 = extract<23:16>(v4086)
  t717 = extract<15:8>(v4086)
  t718 = extract<63:56>((v3765 + v4205))
  t719 = extract<55:48>((v3765 + v4205))
  t720 = extract<47:40>((v3765 + v4205))
  t721 = extract<39:32>((v3765 + v4205))
  t722 = extract<31:24>((v3765 + v4205))
  t723 = extract<23:16>((v3765 + v4205))
  t724 = extract<15:8>((v3765 + v4205))
  t725 = extract<63:56>(v4241)
  t726 = extract<55:48>(v4241)
  t727 = extract<47:40>(v4241)
  t728 = extract<39:32>(v4241)
  t729 = extract<31:24>(v4241)
  t730 = extract<23:16>(v4241)
  t731 = extract<15:8>(v4241)
  t732 = extract<63:56>(v4260)
  t733 = extract<55:48>(v4260)
  t734 = extract<47:40>(v4260)
  t735 = extract<39:32>(v4260)
  t736 = extract<31:24>(v4260)
  t737 = extract<23:16>(v4260)
  t738 = extract<15:8>(v4260)
  t739 = extract<63:56>(v4399)
  t740 = extract<55:48>(v4399)
  t741 = extract<47:40>(v4399)
  t742 = extract<39:32>(v4399)
  t743 = extract<31:24>(v4399)
  t744 = extract<23:16>(v4399)
  t745 = extract<15:8>(v4399)
  t746 = extract<31:0>((v4429 + v4427))
  t747 = (v4431 & 0x3ffffff)
  t748 = (v4436 - 0x920)
  t749 = (extract<31:0>(v4461) + extract<31:0>(v4459))
  t750 = (v4463 & 0x3ffffff)
  t751 = (extract<31:0>(v4502) & extract<31:0>(v4459))
  t752 = (v4504 + extract<31:0>(v3032))
  t753 = extract<63:56>(v5068)
  t754 = extract<55:48>(v5068)
  t755 = extract<47:40>(v5068)
  t756 = extract<39:32>(v5068)
  t757 = extract<31:24>(v5068)
  t758 = extract<23:16>(v5068)
  t759 = extract<15:8>(v5068)
  t760 = extract<63:56>(v5685)
  t761 = extract<55:48>(v5685)
  t762 = extract<47:40>(v5685)
  t763 = extract<39:32>(v5685)
  t764 = extract<31:24>(v5685)
  t765 = extract<23:16>(v5685)
  t766 = extract<15:8>(v5685)
  t767 = extract<63:56>(v5715)
  t768 = extract<55:48>(v5715)
  t769 = extract<47:40>(v5715)
  t770 = extract<39:32>(v5715)
  t771 = extract<31:24>(v5715)
  t772 = extract<23:16>(v5715)
  t773 = extract<15:8>(v5715)
  t774 = extract<63:56>(v6453)
  t775 = extract<55:48>(v6453)
  t776 = extract<47:40>(v6453)
  t777 = extract<39:32>(v6453)
  t778 = extract<31:24>(v6453)
  t779 = extract<23:16>(v6453)
  t780 = extract<15:8>(v6453)
  t781 = extract<63:56>(v6693)
  t782 = extract<55:48>(v6693)
  t783 = extract<47:40>(v6693)
  t784 = extract<39:32>(v6693)
  t785 = extract<31:24>(v6693)
  t786 = extract<23:16>(v6693)
  t787 = extract<15:8>(v6693)
  t788 = extract<63:56>(v6881)
  t789 = extract<55:48>(v6881)
  t790 = extract<47:40>(v6881)
  t791 = extract<39:32>(v6881)
  t792 = extract<31:24>(v6881)
  t793 = extract<23:16>(v6881)
  t794 = extract<15:8>(v6881)
  t795 = extract<63:56>(v7378)
  t796 = extract<55:48>(v7378)
  t797 = extract<47:40>(v7378)
  t798 = extract<39:32>(v7378)
  t799 = extract<31:24>(v7378)
  t800 = extract<23:16>(v7378)
  t801 = extract<15:8>(v7378)
  t802 = extract<63:56>(v7391)
  t803 = extract<55:48>(v7391)
  t804 = extract<47:40>(v7391)
  t805 = extract<39:32>(v7391)
  t806 = extract<31:24>(v7391)
  t807 = extract<23:16>(v7391)
  t808 = extract<15:8>(v7391)
  t809 = extract<63:56>(v7066)
  t810 = extract<55:48>(v7066)
  t811 = extract<47:40>(v7066)
  t812 = extract<39:32>(v7066)
  t813 = extract<31:24>(v7066)
  t814 = extract<23:16>(v7066)
  t815 = extract<15:8>(v7066)
  t816 = extract<63:56>(v7695)
  t817 = extract<55:48>(v7695)
  t818 = extract<47:40>(v7695)
  t819 = extract<39:32>(v7695)
  t820 = extract<31:24>(v7695)
  t821 = extract<23:16>(v7695)
  t822 = extract<15:8>(v7695)
  t823 = extract<63:56>(v7873)
  t824 = extract<55:48>(v7873)
  t825 = extract<47:40>(v7873)
  t826 = extract<39:32>(v7873)
  t827 = extract<31:24>(v7873)
  t828 = extract<23:16>(v7873)
  t829 = extract<15:8>(v7873)
  t830 = extract<63:56>(v7958)
  t831 = extract<55:48>(v7958)
  t832 = extract<47:40>(v7958)
  t833 = extract<39:32>(v7958)
  t834 = extract<31:24>(v7958)
  t835 = extract<23:16>(v7958)
  t836 = extract<15:8>(v7958)
  t837 = extract<63:56>(v8882)
  t838 = extract<55:48>(v8882)
  t839 = extract<47:40>(v8882)
  t840 = extract<39:32>(v8882)
  t841 = extract<31:24>(v8882)
  t842 = extract<23:16>(v8882)
  t843 = extract<15:8>(v8882)
  t844 = extract<63:56>(v8886)
  t845 = extract<55:48>(v8886)
  t846 = extract<47:40>(v8886)
  t847 = extract<39:32>(v8886)
  t848 = extract<31:24>(v8886)
  t849 = extract<23:16>(v8886)
  t850 = extract<15:8>(v8886)
  t851 = extract<63:56>(v8902)
  t852 = extract<55:48>(v8902)
  t853 = extract<47:40>(v8902)
  t854 = extract<39:32>(v8902)
  t855 = extract<31:24>(v8902)
  t856 = extract<23:16>(v8902)
  t857 = extract<15:8>(v8902)
  t858 = extract<63:56>(v8860)
  t859 = extract<55:48>(v8860)
  t860 = extract<47:40>(v8860)
  t861 = extract<39:32>(v8860)
  t862 = extract<31:24>(v8860)
  t863 = extract<23:16>(v8860)
  t864 = extract<15:8>(v8860)
  t865 = extract<63:56>(v8894)
  t866 = extract<55:48>(v8894)
  t867 = extract<47:40>(v8894)
  t868 = extract<39:32>(v8894)
  t869 = extract<31:24>(v8894)
  t870 = extract<23:16>(v8894)
  t871 = extract<15:8>(v8894)
  t872 = (v9018 - v9107)
  t873 = extract<63:56>(v9018)
  t874 = extract<55:48>(v9018)
  t875 = extract<47:40>(v9018)
  t876 = extract<39:32>(v9018)
  t877 = extract<31:24>(v9018)
  t878 = extract<23:16>(v9018)
  t879 = extract<15:8>(v9018)
  t880 = extract<63:56>(v9138)
  t881 = extract<55:48>(v9138)
  t882 = extract<47:40>(v9138)
  t883 = extract<39:32>(v9138)
  t884 = extract<31:24>(v9138)
  t885 = extract<23:16>(v9138)
  t886 = extract<15:8>(v9138)
  t887 = (extract<31:0>(v9078) * 0x9f683947)
  t888 = (0xc3a8354 ^ v9156)
  t889 = (v9173 - 0xf)
  t890 = extract<63:56>(v9240)
  t891 = extract<55:48>(v9240)
  t892 = extract<47:40>(v9240)
  t893 = extract<39:32>(v9240)
  t894 = extract<31:24>(v9240)
  t895 = extract<23:16>(v9240)
  t896 = extract<15:8>(v9240)
  t897 = extract<63:56>(v9196)
  t898 = extract<55:48>(v9196)
  t899 = extract<47:40>(v9196)
  t900 = extract<39:32>(v9196)
  t901 = extract<31:24>(v9196)
  t902 = extract<23:16>(v9196)
  t903 = extract<15:8>(v9196)
  t904 = extract<63:56>(v9173)
  t905 = extract<55:48>(v9173)
  t906 = extract<47:40>(v9173)
  t907 = extract<39:32>(v9173)
  t908 = extract<31:24>(v9173)
  t909 = extract<23:16>(v9173)
  t910 = extract<15:8>(v9173)
  t911 = extract<63:56>(v9320)
  t912 = extract<55:48>(v9320)
  t913 = extract<47:40>(v9320)
  t914 = extract<39:32>(v9320)
  t915 = extract<31:24>(v9320)
  t916 = extract<23:16>(v9320)
  t917 = extract<15:8>(v9320)
  t918 = extract<63:56>(v9237)
  t919 = extract<55:48>(v9237)
  t920 = extract<47:40>(v9237)
  t921 = extract<39:32>(v9237)
  t922 = extract<31:24>(v9237)
  t923 = extract<23:16>(v9237)
  t924 = extract<15:8>(v9237)
  t925 = extract<63:56>(v9180)
  t926 = extract<55:48>(v9180)
  t927 = extract<47:40>(v9180)
  t928 = extract<39:32>(v9180)
  t929 = extract<31:24>(v9180)
  t930 = extract<23:16>(v9180)
  t931 = extract<15:8>(v9180)
  t932 = extract<63:56>(v9182)
  t933 = extract<55:48>(v9182)
  t934 = extract<47:40>(v9182)
  t935 = extract<39:32>(v9182)
  t936 = extract<31:24>(v9182)
  t937 = extract<23:16>(v9182)
  t938 = extract<15:8>(v9182)
  t939 = extract<63:56>(v9107)
  t940 = extract<55:48>(v9107)
  t941 = extract<47:40>(v9107)
  t942 = extract<39:32>(v9107)
  t943 = extract<31:24>(v9107)
  t944 = extract<23:16>(v9107)
  t945 = extract<15:8>(v9107)
  t946 = extract<63:56>(v9252)
  t947 = extract<55:48>(v9252)
  t948 = extract<47:40>(v9252)
  t949 = extract<39:32>(v9252)
  t950 = extract<31:24>(v9252)
  t951 = extract<23:16>(v9252)
  t952 = extract<15:8>(v9252)
  t953 = extract<63:56>(v9249)
  t954 = extract<55:48>(v9249)
  t955 = extract<47:40>(v9249)
  t956 = extract<39:32>(v9249)
  t957 = extract<31:24>(v9249)
  t958 = extract<23:16>(v9249)
  t959 = extract<15:8>(v9249)
  t960 = extract<63:56>(v9447)
  t961 = extract<55:48>(v9447)
  t962 = extract<47:40>(v9447)
  t963 = extract<39:32>(v9447)
  t964 = extract<31:24>(v9447)
  t965 = extract<23:16>(v9447)
  t966 = extract<15:8>(v9447)
  t967 = extract<63:56>(v9444)
  t968 = extract<55:48>(v9444)
  t969 = extract<47:40>(v9444)
  t970 = extract<39:32>(v9444)
  t971 = extract<31:24>(v9444)
  t972 = extract<23:16>(v9444)
  t973 = extract<15:8>(v9444)
  t974 = extract<63:56>(v9243)
  t975 = extract<55:48>(v9243)
  t976 = extract<47:40>(v9243)
  t977 = extract<39:32>(v9243)
  t978 = extract<31:24>(v9243)
  t979 = extract<23:16>(v9243)
  t980 = extract<15:8>(v9243)
  t981 = extract<63:56>(v8906)
  t982 = extract<55:48>(v8906)
  t983 = extract<47:40>(v8906)
  t984 = extract<39:32>(v8906)
  t985 = extract<31:24>(v8906)
  t986 = extract<23:16>(v8906)
  t987 = extract<15:8>(v8906)
  t988 = extract<63:56>(v9608)
  t989 = extract<55:48>(v9608)
  t990 = extract<47:40>(v9608)
  t991 = extract<39:32>(v9608)
  t992 = extract<31:24>(v9608)
  t993 = extract<23:16>(v9608)
  t994 = extract<15:8>(v9608)
  t995 = extract<63:56>(v8916)
  t996 = extract<55:48>(v8916)
  t997 = extract<47:40>(v8916)
  t998 = extract<39:32>(v8916)
  t999 = extract<31:24>(v8916)
  t1000 = extract<23:16>(v8916)
  t1001 = extract<15:8>(v8916)
  t1002 = extract<63:56>(v10002)
  t1003 = extract<55:48>(v10002)
  t1004 = extract<47:40>(v10002)
  t1005 = extract<39:32>(v10002)
  t1006 = extract<31:24>(v10002)
  t1007 = extract<23:16>(v10002)
  t1008 = extract<15:8>(v10002)
  t1009 = extract<63:56>(v10015)
  t1010 = extract<55:48>(v10015)
  t1011 = extract<47:40>(v10015)
  t1012 = extract<39:32>(v10015)
  t1013 = extract<31:24>(v10015)
  t1014 = extract<23:16>(v10015)
  t1015 = extract<15:8>(v10015)
  t1016 = extract<63:56>(v10041)
  t1017 = extract<55:48>(v10041)
  t1018 = extract<47:40>(v10041)
  t1019 = extract<39:32>(v10041)
  t1020 = extract<31:24>(v10041)
  t1021 = extract<23:16>(v10041)
  t1022 = extract<15:8>(v10041)
  t1023 = extract<63:56>(v10101)
  t1024 = extract<55:48>(v10101)
  t1025 = extract<47:40>(v10101)
  t1026 = extract<39:32>(v10101)
  t1027 = extract<31:24>(v10101)
  t1028 = extract<23:16>(v10101)
  t1029 = extract<15:8>(v10101)
  t1030 = extract<63:56>(v10138)
  t1031 = extract<55:48>(v10138)
  t1032 = extract<47:40>(v10138)
  t1033 = extract<39:32>(v10138)
  t1034 = extract<31:24>(v10138)
  t1035 = extract<23:16>(v10138)
  t1036 = extract<15:8>(v10138)
  t1037 = extract<63:56>(v10184)
  t1038 = extract<55:48>(v10184)
  t1039 = extract<47:40>(v10184)
  t1040 = extract<39:32>(v10184)
  t1041 = extract<31:24>(v10184)
  t1042 = extract<23:16>(v10184)
  t1043 = extract<15:8>(v10184)
  t1044 = extract<63:56>(v10197)
  t1045 = extract<55:48>(v10197)
  t1046 = extract<47:40>(v10197)
  t1047 = extract<39:32>(v10197)
  t1048 = extract<31:24>(v10197)
  t1049 = extract<23:16>(v10197)
  t1050 = extract<15:8>(v10197)
  t1051 = extract<63:56>(v10223)
  t1052 = extract<55:48>(v10223)
  t1053 = extract<47:40>(v10223)
  t1054 = extract<39:32>(v10223)
  t1055 = extract<31:24>(v10223)
  t1056 = extract<23:16>(v10223)
  t1057 = extract<15:8>(v10223)
  t1058 = extract<63:56>(v10236)
  t1059 = extract<55:48>(v10236)
  t1060 = extract<47:40>(v10236)
  t1061 = extract<39:32>(v10236)
  t1062 = extract<31:24>(v10236)
  t1063 = extract<23:16>(v10236)
  t1064 = extract<15:8>(v10236)
  t1065 = extract<63:56>(v11349)
  t1066 = extract<55:48>(v11349)
  t1067 = extract<47:40>(v11349)
  t1068 = extract<39:32>(v11349)
  t1069 = extract<31:24>(v11349)
  t1070 = extract<23:16>(v11349)
  t1071 = extract<15:8>(v11349)
  t1072 = extract<63:56>(v12088)
  t1073 = extract<55:48>(v12088)
  t1074 = extract<47:40>(v12088)
  t1075 = extract<39:32>(v12088)
  t1076 = extract<31:24>(v12088)
  t1077 = extract<23:16>(v12088)
  t1078 = extract<15:8>(v12088)
  t1079 = extract<63:56>(v13019)
  t1080 = extract<55:48>(v13019)
  t1081 = extract<47:40>(v13019)
  t1082 = extract<39:32>(v13019)
  t1083 = extract<31:24>(v13019)
  t1084 = extract<23:16>(v13019)
  t1085 = extract<15:8>(v13019)
  t1086 = extract<31:0>(v13075)
  t1087 = extract<63:56>(v13248)
  t1088 = extract<55:48>(v13248)
  t1089 = extract<47:40>(v13248)
  t1090 = extract<39:32>(v13248)
  t1091 = extract<31:24>(v13248)
  t1092 = extract<23:16>(v13248)
  t1093 = extract<15:8>(v13248)
  t1094 = extract<63:56>(v13374)
  t1095 = extract<55:48>(v13374)
  t1096 = extract<47:40>(v13374)
  t1097 = extract<39:32>(v13374)
  t1098 = extract<31:24>(v13374)
  t1099 = extract<23:16>(v13374)
  t1100 = extract<15:8>(v13374)
  t1101 = extract<63:56>(v13833)
  t1102 = extract<55:48>(v13833)
  t1103 = extract<47:40>(v13833)
  t1104 = extract<39:32>(v13833)
  t1105 = extract<31:24>(v13833)
  t1106 = extract<23:16>(v13833)
  t1107 = extract<15:8>(v13833)
  t1108 = extract<63:56>(v13951)
  t1109 = extract<55:48>(v13951)
  t1110 = extract<47:40>(v13951)
  t1111 = extract<39:32>(v13951)
  t1112 = extract<31:24>(v13951)
  t1113 = extract<23:16>(v13951)
  t1114 = extract<15:8>(v13951)
  t1115 = extract<63:56>(v14002)
  t1116 = extract<55:48>(v14002)
  t1117 = extract<47:40>(v14002)
  t1118 = extract<39:32>(v14002)
  t1119 = extract<31:24>(v14002)
  t1120 = extract<23:16>(v14002)
  t1121 = extract<15:8>(v14002)
  t1122 = extract<63:56>(v14434)
  t1123 = extract<55:48>(v14434)
  t1124 = extract<47:40>(v14434)
  t1125 = extract<39:32>(v14434)
  t1126 = extract<31:24>(v14434)
  t1127 = extract<23:16>(v14434)
  t1128 = extract<15:8>(v14434)
  t1129 = extract<63:56>(v14450)
  t1130 = extract<55:48>(v14450)
  t1131 = extract<47:40>(v14450)
  t1132 = extract<39:32>(v14450)
  t1133 = extract<31:24>(v14450)
  t1134 = extract<23:16>(v14450)
  t1135 = extract<15:8>(v14450)
  t1136 = extract<63:56>(v14408)
  t1137 = extract<55:48>(v14408)
  t1138 = extract<47:40>(v14408)
  t1139 = extract<39:32>(v14408)
  t1140 = extract<31:24>(v14408)
  t1141 = extract<23:16>(v14408)
  t1142 = extract<15:8>(v14408)
  t1143 = extract<63:56>(v14464)
  t1144 = extract<55:48>(v14464)
  t1145 = extract<47:40>(v14464)
  t1146 = extract<39:32>(v14464)
  t1147 = extract<31:24>(v14464)
  t1148 = extract<23:16>(v14464)
  t1149 = extract<15:8>(v14464)
  t1150 = extract<63:56>(v14442)
  t1151 = extract<55:48>(v14442)
  t1152 = extract<47:40>(v14442)
  t1153 = extract<39:32>(v14442)
  t1154 = extract<31:24>(v14442)
  t1155 = extract<23:16>(v14442)
  t1156 = extract<15:8>(v14442)
  t1157 = extract<63:56>(v14603)
  t1158 = extract<55:48>(v14603)
  t1159 = extract<47:40>(v14603)
  t1160 = extract<39:32>(v14603)
  t1161 = extract<31:24>(v14603)
  t1162 = extract<23:16>(v14603)
  t1163 = extract<15:8>(v14603)
  t1164 = extract<63:56>(v14414)
  t1165 = extract<55:48>(v14414)
  t1166 = extract<47:40>(v14414)
  t1167 = extract<39:32>(v14414)
  t1168 = extract<31:24>(v14414)
  t1169 = extract<23:16>(v14414)
  t1170 = extract<15:8>(v14414)
  t1171 = extract<63:56>(v14597)
  t1172 = extract<55:48>(v14597)
  t1173 = extract<47:40>(v14597)
  t1174 = extract<39:32>(v14597)
  t1175 = extract<31:24>(v14597)
  t1176 = extract<23:16>(v14597)
  t1177 = extract<15:8>(v14597)
  t1178 = extract<63:56>(v14609)
  t1179 = extract<55:48>(v14609)
  t1180 = extract<47:40>(v14609)
  t1181 = extract<39:32>(v14609)
  t1182 = extract<31:24>(v14609)
  t1183 = extract<23:16>(v14609)
  t1184 = extract<15:8>(v14609)
  t1185 = extract<63:56>(v14436)
  t1186 = extract<55:48>(v14436)
  t1187 = extract<47:40>(v14436)
  t1188 = extract<39:32>(v14436)
  t1189 = extract<31:24>(v14436)
  t1190 = extract<23:16>(v14436)
  t1191 = extract<15:8>(v14436)
  t1192 = extract<63:56>(v14801)
  t1193 = extract<55:48>(v14801)
  t1194 = extract<47:40>(v14801)
  t1195 = extract<39:32>(v14801)
  t1196 = extract<31:24>(v14801)
  t1197 = extract<23:16>(v14801)
  t1198 = extract<15:8>(v14801)
  t1199 = extract<63:56>(v14606)
  t1200 = extract<55:48>(v14606)
  t1201 = extract<47:40>(v14606)
  t1202 = extract<39:32>(v14606)
  t1203 = extract<31:24>(v14606)
  t1204 = extract<23:16>(v14606)
  t1205 = extract<15:8>(v14606)
  t1206 = extract<63:56>(v14454)
  t1207 = extract<55:48>(v14454)
  t1208 = extract<47:40>(v14454)
  t1209 = extract<39:32>(v14454)
  t1210 = extract<31:24>(v14454)
  t1211 = extract<23:16>(v14454)
  t1212 = extract<15:8>(v14454)
  t1213 = extract<63:56>(v14600)
  t1214 = extract<55:48>(v14600)
  t1215 = extract<47:40>(v14600)
  t1216 = extract<39:32>(v14600)
  t1217 = extract<31:24>(v14600)
  t1218 = extract<23:16>(v14600)
  t1219 = extract<15:8>(v14600)
  t1220 = extract<63:56>(v15354)
  t1221 = extract<55:48>(v15354)
  t1222 = extract<47:40>(v15354)
  t1223 = extract<39:32>(v15354)
  t1224 = extract<31:24>(v15354)
  t1225 = extract<23:16>(v15354)
  t1226 = extract<15:8>(v15354)
  t1227 = extract<63:56>(v15855)
  t1228 = extract<55:48>(v15855)
  t1229 = extract<47:40>(v15855)
  t1230 = extract<39:32>(v15855)
  t1231 = extract<31:24>(v15855)
  t1232 = extract<23:16>(v15855)
  t1233 = extract<15:8>(v15855)
  t1234 = extract<63:56>(v15868)
  t1235 = extract<55:48>(v15868)
  t1236 = extract<47:40>(v15868)
  t1237 = extract<39:32>(v15868)
  t1238 = extract<31:24>(v15868)
  t1239 = extract<23:16>(v15868)
  t1240 = extract<15:8>(v15868)
  t1241 = extract<63:56>(v15920)
  t1242 = extract<55:48>(v15920)
  t1243 = extract<47:40>(v15920)
  t1244 = extract<39:32>(v15920)
  t1245 = extract<31:24>(v15920)
  t1246 = extract<23:16>(v15920)
  t1247 = extract<15:8>(v15920)
  t1248 = extract<63:56>(v15933)
  t1249 = extract<55:48>(v15933)
  t1250 = extract<47:40>(v15933)
  t1251 = extract<39:32>(v15933)
  t1252 = extract<31:24>(v15933)
  t1253 = extract<23:16>(v15933)
  t1254 = extract<15:8>(v15933)
  t1255 = extract<63:56>(v15946)
  t1256 = extract<55:48>(v15946)
  t1257 = extract<47:40>(v15946)
  t1258 = extract<39:32>(v15946)
  t1259 = extract<31:24>(v15946)
  t1260 = extract<23:16>(v15946)
  t1261 = extract<15:8>(v15946)
  t1262 = extract<63:56>(v19820)
  t1263 = extract<55:48>(v19820)
  t1264 = extract<47:40>(v19820)
  t1265 = extract<39:32>(v19820)
  t1266 = extract<31:24>(v19820)
  t1267 = extract<23:16>(v19820)
  t1268 = extract<15:8>(v19820)
  t1269 = extract<63:56>(v19993)
  t1270 = extract<55:48>(v19993)
  t1271 = extract<47:40>(v19993)
  t1272 = extract<39:32>(v19993)
  t1273 = extract<31:24>(v19993)
  t1274 = extract<23:16>(v19993)
  t1275 = extract<15:8>(v19993)
  t1276 = extract<63:56>(v20657)
  t1277 = extract<55:48>(v20657)
  t1278 = extract<47:40>(v20657)
  t1279 = extract<39:32>(v20657)
  t1280 = extract<31:24>(v20657)
  t1281 = extract<23:16>(v20657)
  t1282 = extract<15:8>(v20657)
  t1283 = extract<63:56>(v20692)
  t1284 = extract<55:48>(v20692)
  t1285 = extract<47:40>(v20692)
  t1286 = extract<39:32>(v20692)
  t1287 = extract<31:24>(v20692)
  t1288 = extract<23:16>(v20692)
  t1289 = extract<15:8>(v20692)
  t1290 = extract<63:56>(v21174)
  t1291 = extract<55:48>(v21174)
  t1292 = extract<47:40>(v21174)
  t1293 = extract<39:32>(v21174)
  t1294 = extract<31:24>(v21174)
  t1295 = extract<23:16>(v21174)
  t1296 = extract<15:8>(v21174)
  t1297 = extract<63:56>(v21190)
  t1298 = extract<55:48>(v21190)
  t1299 = extract<47:40>(v21190)
  t1300 = extract<39:32>(v21190)
  t1301 = extract<31:24>(v21190)
  t1302 = extract<23:16>(v21190)
  t1303 = extract<15:8>(v21190)
  t1304 = extract<63:56>(v21148)
  t1305 = extract<55:48>(v21148)
  t1306 = extract<47:40>(v21148)
  t1307 = extract<39:32>(v21148)
  t1308 = extract<31:24>(v21148)
  t1309 = extract<23:16>(v21148)
  t1310 = extract<15:8>(v21148)
  t1311 = extract<63:56>(v21204)
  t1312 = extract<55:48>(v21204)
  t1313 = extract<47:40>(v21204)
  t1314 = extract<39:32>(v21204)
  t1315 = extract<31:24>(v21204)
  t1316 = extract<23:16>(v21204)
  t1317 = extract<15:8>(v21204)
  t1318 = extract<63:56>(v21182)
  t1319 = extract<55:48>(v21182)
  t1320 = extract<47:40>(v21182)
  t1321 = extract<39:32>(v21182)
  t1322 = extract<31:24>(v21182)
  t1323 = extract<23:16>(v21182)
  t1324 = extract<15:8>(v21182)
  t1325 = extract<63:56>(v21343)
  t1326 = extract<55:48>(v21343)
  t1327 = extract<47:40>(v21343)
  t1328 = extract<39:32>(v21343)
  t1329 = extract<31:24>(v21343)
  t1330 = extract<23:16>(v21343)
  t1331 = extract<15:8>(v21343)
  t1332 = extract<63:56>(v21154)
  t1333 = extract<55:48>(v21154)
  t1334 = extract<47:40>(v21154)
  t1335 = extract<39:32>(v21154)
  t1336 = extract<31:24>(v21154)
  t1337 = extract<23:16>(v21154)
  t1338 = extract<15:8>(v21154)
  t1339 = extract<63:56>(v21337)
  t1340 = extract<55:48>(v21337)
  t1341 = extract<47:40>(v21337)
  t1342 = extract<39:32>(v21337)
  t1343 = extract<31:24>(v21337)
  t1344 = extract<23:16>(v21337)
  t1345 = extract<15:8>(v21337)
  t1346 = extract<63:56>(v21349)
  t1347 = extract<55:48>(v21349)
  t1348 = extract<47:40>(v21349)
  t1349 = extract<39:32>(v21349)
  t1350 = extract<31:24>(v21349)
  t1351 = extract<23:16>(v21349)
  t1352 = extract<15:8>(v21349)
  t1353 = extract<63:56>(v21176)
  t1354 = extract<55:48>(v21176)
  t1355 = extract<47:40>(v21176)
  t1356 = extract<39:32>(v21176)
  t1357 = extract<31:24>(v21176)
  t1358 = extract<23:16>(v21176)
  t1359 = extract<15:8>(v21176)
  t1360 = extract<63:56>(v21541)
  t1361 = extract<55:48>(v21541)
  t1362 = extract<47:40>(v21541)
  t1363 = extract<39:32>(v21541)
  t1364 = extract<31:24>(v21541)
  t1365 = extract<23:16>(v21541)
  t1366 = extract<15:8>(v21541)
  t1367 = extract<63:56>(v21346)
  t1368 = extract<55:48>(v21346)
  t1369 = extract<47:40>(v21346)
  t1370 = extract<39:32>(v21346)
  t1371 = extract<31:24>(v21346)
  t1372 = extract<23:16>(v21346)
  t1373 = extract<15:8>(v21346)
  t1374 = extract<63:56>(v21194)
  t1375 = extract<55:48>(v21194)
  t1376 = extract<47:40>(v21194)
  t1377 = extract<39:32>(v21194)
  t1378 = extract<31:24>(v21194)
  t1379 = extract<23:16>(v21194)
  t1380 = extract<15:8>(v21194)
  t1381 = extract<63:56>(v21340)
  t1382 = extract<55:48>(v21340)
  t1383 = extract<47:40>(v21340)
  t1384 = extract<39:32>(v21340)
  t1385 = extract<31:24>(v21340)
  t1386 = extract<23:16>(v21340)
  t1387 = extract<15:8>(v21340)
  t1388 = extract<63:56>(v22198)
  t1389 = extract<55:48>(v22198)
  t1390 = extract<47:40>(v22198)
  t1391 = extract<39:32>(v22198)
  t1392 = extract<31:24>(v22198)
  t1393 = extract<23:16>(v22198)
  t1394 = extract<15:8>(v22198)
  t1395 = extract<63:56>(v22295)
  t1396 = extract<55:48>(v22295)
  t1397 = extract<47:40>(v22295)
  t1398 = extract<39:32>(v22295)
  t1399 = extract<31:24>(v22295)
  t1400 = extract<23:16>(v22295)
  t1401 = extract<15:8>(v22295)
  t1402 = extract<63:56>(v22656)
  t1403 = extract<55:48>(v22656)
  t1404 = extract<47:40>(v22656)
  t1405 = extract<39:32>(v22656)
  t1406 = extract<31:24>(v22656)
  t1407 = extract<23:16>(v22656)
  t1408 = extract<15:8>(v22656)
  t1409 = extract<63:56>(v22700)
  t1410 = extract<55:48>(v22700)
  t1411 = extract<47:40>(v22700)
  t1412 = extract<39:32>(v22700)
  t1413 = extract<31:24>(v22700)
  t1414 = extract<23:16>(v22700)
  t1415 = extract<15:8>(v22700)
  t1416 = (v22802 - v22809)
  t1417 = (extract<31:0>(v22821) & extract<31:0>(v22749))
  t1418 = extract<63:56>(v22824)
  t1419 = extract<55:48>(v22824)
  t1420 = extract<47:40>(v22824)
  t1421 = extract<39:32>(v22824)
  t1422 = extract<31:24>(v22823)
  t1423 = extract<23:16>(v22823)
  t1424 = extract<15:8>(v22823)
  t1425 = extract<63:56>(v22365)
  t1426 = extract<55:48>(v22365)
  t1427 = extract<47:40>(v22365)
  t1428 = extract<39:32>(v22365)
  t1429 = extract<31:24>(v22365)
  t1430 = extract<23:16>(v22365)
  t1431 = extract<15:8>(v22365)
  t1432 = (extract<31:0>(v23631) & 0x1)
  t1433 = extract<63:56>(v23674)
  t1434 = extract<55:48>(v23674)
  t1435 = extract<47:40>(v23674)
  t1436 = extract<39:32>(v23674)
  t1437 = extract<31:24>(v23673)
  t1438 = extract<23:16>(v23673)
  t1439 = extract<15:8>(v23673)
  t1440 = extract<63:56>(v23740)
  t1441 = extract<55:48>(v23740)
  t1442 = extract<47:40>(v23740)
  t1443 = extract<39:32>(v23740)
  t1444 = extract<31:24>(v23740)
  t1445 = extract<23:16>(v23740)
  t1446 = extract<15:8>(v23740)
  t1447 = extract<63:56>(v23710)
  t1448 = extract<55:48>(v23710)
  t1449 = extract<47:40>(v23710)
  t1450 = extract<39:32>(v23710)
  t1451 = extract<31:24>(v23710)
  t1452 = extract<23:16>(v23710)
  t1453 = extract<15:8>(v23710)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d46588: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815a149c: mov rbp, rsp
    rbp = v2770;

    // 0x1815a14a6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1815a14f9: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x1815a1513: mov r11, rcx
    r11 = v2903;

    // 0x1815a152f: mov rax, rcx
    rax = v2935;

    // 0x1815a154b: lea ecx, [r10 + rdx]
    rcx = t1;

    // 0x1815a1554: and ecx, edi
    rcx = t2;

    // 0x1815a1556: mov r8, r10
    r8 = v2884;

    // 0x1815a1559: shr r8, 0x1a
    r8 = t3;

    // 0x1815a1565: setb dil
    rdi = t4;

    // 0x1815a1569: lea edx, [rdi + r8]
    rdx = t5;

    // 0x1815a156d: mov r8, rdx
    r8 = v3012;

    // 0x1815a1570: shl r8, 0x1a
    r8 = t6;

    // 0x1815a1574: or rcx, r8
    rcx = t7;

    // 0x1815a1577: mov r8, r10
    r8 = v2884;

    // 0x1815a157a: shr r8, 0x34
    r8 = t8;

    // 0x1815a158b: sete r9b
    r9 = t9;

    // 0x1815a158f: and r9d, edi
    r9 = t10;

    // 0x1815a159c: and rcx, rdx
    rcx = t11;

    // 0x1815a15ac: mov rdi, rdx
    rdi = v3085;

    // 0x1815a15af: sub rdi, r10
    rdi = t12;

    // 0x1815a15b2: add rdi, rcx
    rdi = t13;

    // 0x1815a15b5: add r9d, r8d
    r9 = t14;

    // 0x1815a15b8: shl r9, 0x34
    r9 = t15;

    // 0x1815a15bc: add rdi, r9
    rdi = t16;

    // 0x1815a15bf: imul rdi, rax
    rdi = v3127;

    // 0x1815a15ca: mov rax, r9
    rax = v3139;

    // 0x1815a15d4: sub rax, r10
    rax = t17;

    // 0x1815a15db: add rdx, rax
    rdx = t18;

    // 0x1815a15de: sub rdx, rdi
    rdx = t19;

    // 0x1815a15e1: add rsi, r10
    rsi = t20;

    // 0x1815a15e4: add rsi, rdi
    rsi = t21;

    // 0x1815a15e7: imul rdx, r11
    rdx = v3181;

    // 0x1815a15eb: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815a15fa: mov r11, rcx
    r11 = v3209;

    // 0x1815a15fd: mov rbx, rcx
    rbx = v3209;

    // 0x1815a1600: xor r11, r10
    r11 = t22;

    // 0x1815a1603: imul r11, r10
    r11 = t23;

    // 0x1815a1607: mov rcx, r11
    rcx = v3224;

    // 0x1815a160a: shr rcx, 0x3c
    rcx = t24;

    // 0x1815a160e: mov rax, r11
    rax = v3224;

    // 0x1815a1611: shr rax, 0x20
    rax = t25;

    // 0x1815a1615: shr rax, cl
    rax = t26;

    // 0x1815a1618: add rsi, rdx
    rsi = t27;

    // 0x1815a161b: xor rax, r11
    rax = t28;

    // 0x1815a161e: imul rax, r10
    rax = t29;

    // 0x1815a162c: mov r10, rbx
    r10 = v3215;

    // 0x1815a162f: mov r14, rbx
    r14 = v3215;

    // 0x1815a1632: xor r10, rdx
    r10 = t30;

    // 0x1815a1635: imul r10, rdx
    r10 = t31;

    // 0x1815a1639: mov rcx, r10
    rcx = v3285;

    // 0x1815a163c: shr rcx, 0x3c
    rcx = t32;

    // 0x1815a1640: mov rbx, r10
    rbx = v3285;

    // 0x1815a1643: shr rbx, 0x20
    rbx = t33;

    // 0x1815a1647: shr rbx, cl
    rbx = t34;

    // 0x1815a164a: xor rbx, r10
    rbx = t35;

    // 0x1815a164d: imul rbx, rdx
    rbx = t36;

    // 0x1815a1651: xor rbx, rax
    rbx = t37;

    // 0x1815a165e: xor r11, rbx
    r11 = t38;

    // 0x1815a166b: mov r10, r14
    r10 = v3276;

    // 0x1815a1675: xor r10, rdx
    r10 = t39;

    // 0x1815a1678: imul r10, rdx
    r10 = t40;

    // 0x1815a167c: mov rcx, r10
    rcx = v3363;

    // 0x1815a167f: shr rcx, 0x3c
    rcx = t41;

    // 0x1815a1683: mov rbx, r10
    rbx = v3363;

    // 0x1815a1686: shr rbx, 0x20
    rbx = t42;

    // 0x1815a168a: shr rbx, cl
    rbx = t43;

    // 0x1815a168d: xor rbx, r10
    rbx = t44;

    // 0x1815a1690: imul rbx, rdx
    rbx = t45;

    // 0x1815a1694: xor rbx, rax
    rbx = t46;

    // 0x1815a16a5: xor rcx, rbx
    rcx = t47;

    // 0x1815a16b5: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1815a16c2: or rcx, r11
    rcx = t48;

    // 0x1815a16c5: sete dl
    rdx = t49;

    // 0x1815a16d2: xor r14, r11
    r14 = t50;

    // 0x1815a16d5: imul r14, r11
    r14 = t51;

    // 0x1815a16d9: mov rcx, r14
    rcx = v3474;

    // 0x1815a16dc: shr rcx, 0x3c
    rcx = t52;

    // 0x1815a16e0: mov r15, r14
    r15 = v3474;

    // 0x1815a16e3: shr r15, 0x20
    r15 = t53;

    // 0x1815a16e7: shr r15, cl
    r15 = t54;

    // 0x1815a16ea: xor r15, r14
    r15 = t55;

    // 0x1815a16ed: imul r15, r11
    r15 = t56;

    // 0x1815a16f1: xor r15, rax
    r15 = t57;

    // 0x1815a1706: sete cl
    rcx = t58;

    // 0x1815a1709: and ecx, edx
    rcx = t59;

    // 0x1815a170b: mov rdx, rcx
    rdx = v3536;

    // 0x1815a171f: imul rcx, rdx
    rcx = t60;

    // 0x1815a172a: add rcx, qword ptr [r12 + 0x50]
    rcx = t61;

    // 0x1815a1736: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1815a1741: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815a174d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815a175c: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1815a176b: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1815a1773: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815a1791: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1815a1799: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1815a17c3: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1815a17ff: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1815a183d: mov rdx, r9
    rdx = v3139;

    // 0x1815a1840: mov r12, r14
    r12 = v3644;

    // 0x1815a1843: sub rdx, r14
    rdx = t62;

    // 0x1815a1846: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2841;

    // 0x1815a184d: mov r15, qword ptr [rbp - 0x90]
    r15 = v2871;

    // 0x1815a185a: mov rax, rcx
    rax = v3834;

    // 0x1815a185d: imul rax, rdx
    rax = v3815;

    // 0x1815a1865: add rdx, rsi
    rdx = t63;

    // 0x1815a1868: imul rdx, rcx
    rdx = v3853;

    // 0x1815a1870: mov rax, r9
    rax = v3139;

    // 0x1815a1873: sub rax, r11
    rax = t64;

    // 0x1815a1876: mov r14, r11
    r14 = v3672;

    // 0x1815a1880: add rsi, rax
    rsi = t65;

    // 0x1815a1883: imul rsi, rcx
    rsi = v3899;

    // 0x1815a188b: imul rax, rcx
    rax = v3878;

    // 0x1815a18b0: mov rsi, r12
    rsi = v3813;

    // 0x1815a18b3: mov rax, r12
    rax = v3813;

    // 0x1815a18bd: sub rsi, r10
    rsi = t66;

    // 0x1815a18c0: add rsi, rcx
    rsi = t67;

    // 0x1815a18c3: imul r11, qword ptr [rbp - 0xa0]
    r11 = v3947;

    // 0x1815a18cb: sub rsi, r11
    rsi = t68;

    // 0x1815a18d8: add rcx, rsi
    rcx = t69;

    // 0x1815a18ee: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2903;

    // 0x1815a18f5: imul rcx, rdx
    rcx = v4009;

    // 0x1815a18f9: sub rsi, rcx
    rsi = t70;

    // 0x1815a1906: add r9, rsi
    r9 = t71;

    // 0x1815a190c: add r11, rcx
    r11 = t72;

    // 0x1815a190f: imul r9, r15
    r9 = v4058;

    // 0x1815a1913: add r11, r9
    r11 = t73;

    // 0x1815a1920: mov r12, r8
    r12 = v3780;

    // 0x1815a194e: lea rcx, [r8 + r9]
    rcx = v4158;

    // 0x1815a1952: mov r10, rcx
    r10 = v4160;

    // 0x1815a1955: sub rcx, rsi
    rcx = v4160;

    // 0x1815a1988: add rax, rdi
    rax = t74;

    // 0x1815a198f: add rdi, r14
    rdi = t75;

    // 0x1815a19a3: mov r15, r12
    r15 = v4114;

    // 0x1815a19aa: mov rbx, r12
    rbx = v4114;

    // 0x1815a19dc: mov rax, qword ptr [rbp - 0x10]
    rax = v3674;

    // 0x1815a19e0: sub rax, r15
    rax = t76;

    // 0x1815a19e3: imul rax, rdx
    rax = v4387;

    // 0x1815a19e7: add rax, r15
    rax = t77;

    // 0x1815a1a00: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2884;

    // 0x1815a1a07: lea esi, [rdx + rcx]
    rsi = t78;

    // 0x1815a1a0f: and esi, eax
    rsi = t79;

    // 0x1815a1a15: setb bl
    rbx = t80;

    // 0x1815a1a18: mov rax, qword ptr [rbp - 0x20]
    rax = v2976;

    // 0x1815a1a1c: add eax, ebx
    rax = t81;

    // 0x1815a1a1e: mov rcx, rax
    rcx = v4464;

    // 0x1815a1a21: shl rcx, 0x1a
    rcx = t82;

    // 0x1815a1a25: or rsi, rcx
    rsi = t83;

    // 0x1815a1a30: sete r9b
    r9 = t84;

    // 0x1815a1a34: and r9d, ebx
    r9 = t85;

    // 0x1815a1a37: add r9d, dword ptr [rbp - 0x78]
    r9 = t86;

    // 0x1815a1a3b: shl r9, 0x34
    r9 = t87;

    // 0x1815a1a49: and rsi, rax
    rsi = t88;

    // 0x1815a1a56: mov rbx, r12
    rbx = v4114;

    // 0x1815a1a59: xor rbx, rax
    rbx = v4537;

    // 0x1815a1a60: mov rcx, rbx
    rcx = v4548;

    // 0x1815a1a67: mov r8, rbx
    r8 = v4548;

    // 0x1815a1a71: or rsi, r9
    rsi = t89;

    // 0x1815a1a85: mov rbx, r12
    rbx = v4114;

    // 0x1815a1a88: xor rbx, r9
    rbx = v4595;

    // 0x1815a1a8f: mov rcx, rbx
    rcx = v4606;

    // 0x1815a1a96: mov rax, rbx
    rax = v4606;

    // 0x1815a1ad7: mov r9, r12
    r9 = v4114;

    // 0x1815a1ada: xor r9, r8
    r9 = v4689;

    // 0x1815a1ae1: mov rcx, r9
    rcx = v4700;

    // 0x1815a1ae8: mov rbx, r9
    rbx = v4700;

    // 0x1815a1b2f: mov r9, r12
    r9 = v4114;

    // 0x1815a1b32: mov r11, r12
    r11 = v4114;

    // 0x1815a1b3c: xor r9, r8
    r9 = v4795;

    // 0x1815a1b43: mov rcx, r9
    rcx = v4819;

    // 0x1815a1b4a: mov rbx, r9
    rbx = v4819;

    // 0x1815a1b97: sub r9, rsi
    r9 = t90;

    // 0x1815a1ba7: mov rbx, r8
    rbx = v4935;

    // 0x1815a1baa: sub rbx, rdx
    rbx = t91;

    // 0x1815a1bad: add rbx, rsi
    rbx = t92;

    // 0x1815a1bb6: imul r9, rcx
    r9 = v4925;

    // 0x1815a1bba: mov r10, rcx
    r10 = v4963;

    // 0x1815a1bbd: add rbx, r9
    rbx = t93;

    // 0x1815a1bc0: add r8, qword ptr [rbp - 0x30]
    r8 = t94;

    // 0x1815a1bc4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2935;

    // 0x1815a1bcb: imul rbx, r14
    rbx = v4976;

    // 0x1815a1bcf: sub r8, rbx
    r8 = t95;

    // 0x1815a1bd2: add rdi, rdx
    rdi = t96;

    // 0x1815a1bd5: add rdi, rbx
    rdi = t97;

    // 0x1815a1be2: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3276;

    // 0x1815a1be9: xor r9, rsi
    r9 = t98;

    // 0x1815a1bec: imul r9, rsi
    r9 = t99;

    // 0x1815a1bf0: mov rcx, r9
    rcx = v5033;

    // 0x1815a1bf3: shr rcx, 0x3c
    rcx = t100;

    // 0x1815a1bf7: mov rbx, r9
    rbx = v5033;

    // 0x1815a1bfa: shr rbx, 0x20
    rbx = t101;

    // 0x1815a1bfe: shr rbx, cl
    rbx = t102;

    // 0x1815a1c01: mov r13, qword ptr [rbp - 0x98]
    r13 = v2903;

    // 0x1815a1c08: imul r8, r13
    r8 = v4998;

    // 0x1815a1c0c: add rdi, r8
    rdi = t103;

    // 0x1815a1c13: xor rbx, r9
    rbx = t104;

    // 0x1815a1c16: imul rbx, rsi
    rbx = t105;

    // 0x1815a1c1a: xor rbx, qword ptr [rbp - 0x28]
    rbx = t106;

    // 0x1815a1c28: add rsi, rbx
    rsi = t107;

    // 0x1815a1c35: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3713;

    // 0x1815a1c3c: mov r9, r15
    r9 = v5117;

    // 0x1815a1c3f: xor r9, r8
    r9 = v5115;

    // 0x1815a1c46: mov rcx, r9
    rcx = v5128;

    // 0x1815a1c4d: mov rdi, r9
    rdi = v5128;

    // 0x1815a1c64: mov rbx, r15
    rbx = v5117;

    // 0x1815a1c67: mov r12, r15
    r12 = v5117;

    // 0x1815a1c6a: xor rbx, r9
    rbx = v5164;

    // 0x1815a1c71: mov rcx, rbx
    rcx = v5177;

    // 0x1815a1c78: mov r15, rbx
    r15 = v5177;

    // 0x1815a1c8d: imul rsi, qword ptr [rbp - 0xe8]
    rsi = t108;

    // 0x1815a1ca5: setne dl
    rdx = t109;

    // 0x1815a1cb5: mov r9, r12
    r9 = v5168;

    // 0x1815a1cb8: xor r9, r8
    r9 = v5248;

    // 0x1815a1cbf: mov rcx, r9
    rcx = v5259;

    // 0x1815a1cc6: mov rbx, r9
    rbx = v5259;

    // 0x1815a1cf7: mov r9, r12
    r9 = v5168;

    // 0x1815a1cfa: xor r9, r8
    r9 = v5322;

    // 0x1815a1d01: mov rcx, r9
    rcx = v5333;

    // 0x1815a1d08: mov r15, r9
    r15 = v5333;

    // 0x1815a1d2b: setne dl
    rdx = t109;

    // 0x1815a1d3b: mov r8, r11
    r8 = v4799;

    // 0x1815a1d3e: xor r8, rdi
    r8 = v5403;

    // 0x1815a1d45: mov rcx, r8
    rcx = v5414;

    // 0x1815a1d4c: mov r9, r8
    r9 = v5414;

    // 0x1815a1d53: shr r9, cl
    r9 = v5429;

    // 0x1815a1d6c: mov rcx, r14
    rcx = v4992;

    // 0x1815a1d7f: sub rdi, rsi
    rdi = t110;

    // 0x1815a1d82: imul rdi, rax
    rdi = v5503;

    // 0x1815a1d86: add rdi, rsi
    rdi = t111;

    // 0x1815a1d89: mov rax, r9
    rax = v5454;

    // 0x1815a1d8c: sub rax, rdi
    rax = t112;

    // 0x1815a1d99: add rdx, rax
    rdx = t113;

    // 0x1815a1dad: mov r8, r12
    r8 = v5168;

    // 0x1815a1db0: xor r8, rsi
    r8 = v5561;

    // 0x1815a1db7: mov rcx, r8
    rcx = v5572;

    // 0x1815a1dbe: mov rax, r8
    rax = v5572;

    // 0x1815a1dc8: imul rdx, r10
    rdx = v5535;

    // 0x1815a1dcc: add rdx, rdi
    rdx = t114;

    // 0x1815a1de0: mov rdi, r12
    rdi = v5168;

    // 0x1815a1de3: xor rdi, rsi
    rdi = v5624;

    // 0x1815a1dea: mov rcx, rdi
    rcx = v5635;

    // 0x1815a1df1: mov r9, rdi
    r9 = v5635;

    // 0x1815a1e0c: sub rsi, rdx
    rsi = t115;

    // 0x1815a1e0f: mov r14, rdx
    r14 = v5605;

    // 0x1815a1e12: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x1815a1e19: mov rbx, r13
    rbx = v5062;

    // 0x1815a1e22: imul rsi, rcx
    rsi = v5677;

    // 0x1815a1e26: mov r13, rsi
    r13 = v5711;

    // 0x1815a1e3e: mov r10, rdx
    r10 = v5741;

    // 0x1815a1e52: mov rdi, r12
    rdi = v5168;

    // 0x1815a1e55: xor rdi, rsi
    rdi = v5756;

    // 0x1815a1e5c: mov rcx, rdi
    rcx = v5767;

    // 0x1815a1e63: mov r9, rdi
    r9 = v5767;

    // 0x1815a1e6a: shr r9, cl
    r9 = v5782;

    // 0x1815a1e84: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3838;

    // 0x1815a1e88: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3813;

    // 0x1815a1ea6: mov rdi, r12
    rdi = v5168;

    // 0x1815a1ea9: xor rdi, rsi
    rdi = v5836;

    // 0x1815a1eb0: mov rcx, rdi
    rcx = v5847;

    // 0x1815a1eb7: mov r9, rdi
    r9 = v5847;

    // 0x1815a1ec1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3861;

    // 0x1815a1ec5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4241;

    // 0x1815a1ece: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3907;

    // 0x1815a1ed2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4260;

    // 0x1815a1f12: mov rdi, r12
    rdi = v5168;

    // 0x1815a1f15: xor rdi, rsi
    rdi = v5965;

    // 0x1815a1f1c: mov rcx, rdi
    rcx = v5976;

    // 0x1815a1f23: mov r9, rdi
    r9 = v5976;

    // 0x1815a1f3e: sub r9, r14
    r9 = t116;

    // 0x1815a1f48: sub r9, r13
    r9 = t117;

    // 0x1815a1f55: add rdi, r9
    rdi = t118;

    // 0x1815a1f62: mov r9, r12
    r9 = v5168;

    // 0x1815a1f65: xor r9, rsi
    r9 = v6071;

    // 0x1815a1f6c: mov rcx, r9
    rcx = v6082;

    // 0x1815a1f73: mov rax, r9
    rax = v6082;

    // 0x1815a1f8a: mov rbx, r12
    rbx = v5168;

    // 0x1815a1f8d: xor rbx, r9
    rbx = v6118;

    // 0x1815a1f94: mov rcx, rbx
    rcx = v6129;

    // 0x1815a1f9b: mov r15, rbx
    r15 = v6129;

    // 0x1815a1fc5: mov r10, qword ptr [rbp - 0x90]
    r10 = v2871;

    // 0x1815a1fd2: lea rsi, [rdi + r13]
    rsi = v5715;

    // 0x1815a1fd6: add rsi, r14
    rsi = t119;

    // 0x1815a1fe3: sub r8, rsi
    r8 = t120;

    // 0x1815a1fed: imul r8, rcx
    r8 = v6231;

    // 0x1815a2004: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3922;

    // 0x1815a2008: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3672;

    // 0x1815a2026: mov r9, r12
    r9 = v5168;

    // 0x1815a2029: mov rdi, r12
    rdi = v5168;

    // 0x1815a202c: xor r9, rdx
    r9 = v6316;

    // 0x1815a2033: mov rcx, r9
    rcx = v6329;

    // 0x1815a203a: mov r15, r9
    r15 = v6329;

    // 0x1815a2044: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3659;

    // 0x1815a204b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3861;

    // 0x1815a204f: mov r11, qword ptr [rbp - 0x50]
    r11 = v4241;

    // 0x1815a207e: mov r9, r12
    r9 = v5168;

    // 0x1815a2081: xor r9, rdx
    r9 = v6409;

    // 0x1815a2088: mov rcx, r9
    rcx = v6420;

    // 0x1815a208f: mov r15, r9
    r15 = v6420;

    // 0x1815a20a3: mov r11, qword ptr [rbp - 0x70]
    r11 = v4086;

    // 0x1815a20a7: mov r12, qword ptr [rbp - 0x10]
    r12 = v4399;

    // 0x1815a20e0: mov r11, rdi
    r11 = v6320;

    // 0x1815a20e3: xor r11, r9
    r11 = v6526;

    // 0x1815a20ea: mov rcx, r11
    rcx = v6537;

    // 0x1815a20f1: mov rdi, r11
    rdi = v6537;

    // 0x1815a2105: mov r10, qword ptr [rbp - 0x68]
    r10 = v5068;

    // 0x1815a2109: mov r13, qword ptr [rcx + r10]
    r13 = v6358;

    // 0x1815a210d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3813;

    // 0x1815a2114: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3838;

    // 0x1815a212b: mov rax, rdi
    rax = v6592;

    // 0x1815a212e: sub rax, qword ptr [rbp - 0xf8]
    rax = t121;

    // 0x1815a2135: sub rax, qword ptr [rbp - 0x100]
    rax = t122;

    // 0x1815a213c: sub rax, qword ptr [rbp - 0x108]
    rax = v6620;

    // 0x1815a2143: sub rax, r8
    rax = t123;

    // 0x1815a2150: add rcx, rax
    rcx = t124;

    // 0x1815a2153: add rsi, qword ptr [rbp - 0xe0]
    rsi = t125;

    // 0x1815a215a: add rsi, r8
    rsi = t126;

    // 0x1815a2167: add rax, rsi
    rax = t127;

    // 0x1815a2175: add rax, rcx
    rax = v6672;

    // 0x1815a217c: mov r10, qword ptr [rbp - 0x40]
    r10 = v6175;

    // 0x1815a2180: mov rcx, r10
    rcx = v6712;

    // 0x1815a2183: mov r9, qword ptr [rbp - 0x30]
    r9 = v5693;

    // 0x1815a2187: or rcx, r9
    rcx = v6716;

    // 0x1815a218e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5483;

    // 0x1815a2192: mov rax, rdi
    rax = v6736;

    // 0x1815a2195: or rax, rcx
    rax = v6738;

    // 0x1815a2198: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x1815a21a2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3672;

    // 0x1815a21a9: shr rdx, cl
    rdx = t128;

    // 0x1815a21ac: mov r8, qword ptr [rbp - 0x20]
    r8 = v5543;

    // 0x1815a21b3: imul rax, qword ptr [rbp - 0x60]
    rax = t129;

    // 0x1815a21c2: imul rcx, rdx
    rcx = t130;

    // 0x1815a21c6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4205;

    // 0x1815a21cd: add rdx, rsi
    rdx = t131;

    // 0x1815a21d0: add rcx, rsi
    rcx = t132;

    // 0x1815a21d3: sub rdx, rax
    rdx = t133;

    // 0x1815a21d6: sub rcx, rax
    rcx = t134;

    // 0x1815a21d9: add rax, qword ptr [rbp - 0x128]
    rax = t135;

    // 0x1815a21e0: mov r11, qword ptr [rbp - 0x48]
    r11 = v6239;

    // 0x1815a21e4: imul rdx, r11
    rdx = v6810;

    // 0x1815a21e8: sub rcx, rdx
    rcx = t136;

    // 0x1815a21eb: add rax, rdx
    rax = t137;

    // 0x1815a21f8: add rdx, rax
    rdx = t138;

    // 0x1815a2203: add rdx, rcx
    rdx = v6858;

    // 0x1815a2214: mov rax, qword ptr [rbp - 0x140]
    rax = v3605;

    // 0x1815a221b: imul rdx, rax
    rdx = t139;

    // 0x1815a2229: mov rsi, rax
    rsi = v6902;

    // 0x1815a222c: imul rsi, rcx
    rsi = t140;

    // 0x1815a2233: imul rcx, rax
    rcx = t141;

    // 0x1815a2237: mov rax, qword ptr [rbp - 0x110]
    rax = v4114;

    // 0x1815a223e: add rax, rsi
    rax = v6912;

    // 0x1815a2241: imul rax, rdi
    rax = v6929;

    // 0x1815a2245: add rdx, rax
    rdx = t142;

    // 0x1815a2248: sub rcx, rax
    rcx = t143;

    // 0x1815a224b: sub rsi, rax
    rsi = t144;

    // 0x1815a224e: mov rax, r8
    rax = v6773;

    // 0x1815a2251: imul rax, rcx
    rax = v6949;

    // 0x1815a2255: mov r8, r15
    r8 = v6572;

    // 0x1815a2258: add r8, rsi
    r8 = t145;

    // 0x1815a225b: sub r8, rax
    r8 = t146;

    // 0x1815a225e: imul r8, r9
    r8 = v6981;

    // 0x1815a2262: lea rdi, [rax + r8]
    rdi = t147;

    // 0x1815a2266: add rdx, rdi
    rdx = t148;

    // 0x1815a2269: sub rcx, rdi
    rcx = t149;

    // 0x1815a226c: add rsi, qword ptr [rbp - 0x158]
    rsi = t150;

    // 0x1815a2273: sub rsi, rax
    rsi = t151;

    // 0x1815a2276: sub rsi, r8
    rsi = t152;

    // 0x1815a227d: add rdx, rcx
    rdx = v6995;

    // 0x1815a2280: sub rsi, rcx
    rsi = v7027;

    // 0x1815a2283: or r12, r11
    r12 = v6834;

    // 0x1815a2286: imul rsi, r12
    rsi = v7047;

    // 0x1815a228a: add rsi, rdx
    rsi = t153;

    // 0x1815a2297: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4125;

    // 0x1815a22c6: mov rbx, r13
    rbx = v6570;

    // 0x1815a22cd: mov rdx, r13
    rdx = v6570;

    // 0x1815a230f: mov r10, r13
    r10 = v6570;

    // 0x1815a2316: mov r11, r13
    r11 = v6570;

    // 0x1815a2352: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x1815a2359: mov r9, qword ptr [rbp - 0x10]
    r9 = v6693;

    // 0x1815a2360: mov r9, qword ptr [rbp - 0x60]
    r9 = v6881;

    // 0x1815a2395: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5483;

    // 0x1815a2399: imul r8, rbx
    r8 = v7480;

    // 0x1815a23a1: mov r9, qword ptr [rbp - 0x170]
    r9 = v3618;

    // 0x1815a23a8: sub r9, rcx
    r9 = t154;

    // 0x1815a23ab: mov r14, qword ptr [rbp - 0x20]
    r14 = v5543;

    // 0x1815a23af: mov rdx, r14
    rdx = v7506;

    // 0x1815a23b2: imul rdx, r9
    rdx = v7498;

    // 0x1815a23b6: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3276;

    // 0x1815a23bd: sub rdi, rcx
    rdi = t155;

    // 0x1815a23c0: sub rdi, rdx
    rdi = t156;

    // 0x1815a23c3: imul rdi, qword ptr [rbp - 0x30]
    rdi = v7524;

    // 0x1815a23c8: sub r9, rdx
    r9 = t157;

    // 0x1815a23cb: sub r9, rdi
    r9 = t158;

    // 0x1815a23ce: mov r10, qword ptr [rbp - 0x88]
    r10 = v3672;

    // 0x1815a23d5: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3659;

    // 0x1815a23dc: and rsi, r10
    rsi = t159;

    // 0x1815a23e9: imul rax, rsi
    rax = t160;

    // 0x1815a23ed: sub rsi, rcx
    rsi = t161;

    // 0x1815a23f0: sub rax, rcx
    rax = t162;

    // 0x1815a23f3: sub rsi, rdx
    rsi = t163;

    // 0x1815a23f6: sub rax, rdx
    rax = t164;

    // 0x1815a23f9: add rdx, r13
    rdx = t165;

    // 0x1815a23fc: add rdx, r8
    rdx = t166;

    // 0x1815a23ff: mov rcx, r9
    rcx = v7544;

    // 0x1815a2407: sub rsi, rcx
    rsi = v7585;

    // 0x1815a240a: sub rsi, rdi
    rsi = t167;

    // 0x1815a240d: sub rax, rcx
    rax = v7593;

    // 0x1815a2410: sub rax, rdi
    rax = t168;

    // 0x1815a2413: add rdx, rdi
    rdx = t169;

    // 0x1815a2416: add rdx, rcx
    rdx = v7655;

    // 0x1815a2419: imul rsi, qword ptr [rbp - 0x48]
    rsi = v7631;

    // 0x1815a241e: sub rax, rsi
    rax = t170;

    // 0x1815a2421: add rdx, rsi
    rdx = t171;

    // 0x1815a2429: add rdx, rax
    rdx = v7683;

    // 0x1815a243d: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x1815a2444: add rax, qword ptr [rbp - 0xd0]
    rax = t172;

    // 0x1815a2455: sub rdx, rax
    rdx = t173;

    // 0x1815a2462: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3646;

    // 0x1815a2469: imul rdi, rcx
    rdi = t174;

    // 0x1815a246d: lea rsi, [rdx + rcx]
    rsi = t175;

    // 0x1815a2471: mov rcx, rbx
    rcx = v7488;

    // 0x1815a2474: imul rcx, rsi
    rcx = v7751;

    // 0x1815a2478: add rdi, rdx
    rdi = t176;

    // 0x1815a247b: sub rdi, rcx
    rdi = t177;

    // 0x1815a247e: sub rsi, rcx
    rsi = t178;

    // 0x1815a2481: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3713;

    // 0x1815a2488: add rdx, rbx
    rdx = v7735;

    // 0x1815a248b: sub rdx, rcx
    rdx = t179;

    // 0x1815a248e: add rcx, rax
    rcx = t180;

    // 0x1815a2491: imul rdi, r14
    rdi = v7767;

    // 0x1815a2495: sub rsi, rdi
    rsi = t181;

    // 0x1815a2498: sub rdx, rdi
    rdx = t182;

    // 0x1815a249b: add rcx, rdi
    rcx = t183;

    // 0x1815a249e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6718;

    // 0x1815a24a2: imul rsi, rdi
    rsi = v7813;

    // 0x1815a24a6: sub rdx, rsi
    rdx = t184;

    // 0x1815a24a9: add rcx, rsi
    rcx = t185;

    // 0x1815a24b6: add rax, rcx
    rax = t186;

    // 0x1815a24b9: imul rdx, r12
    rdx = v7843;

    // 0x1815a24bd: add rax, rdx
    rax = t187;

    // 0x1815a24c7: mov rax, qword ptr [rbp - 0x148]
    rax = v4899;

    // 0x1815a24ce: or rax, qword ptr [rbp - 0x168]
    rax = v4670;

    // 0x1815a24d8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2811;

    // 0x1815a24df: or rcx, r12
    rcx = v7901;

    // 0x1815a24e2: or rcx, qword ptr [rbp - 0x160]
    rcx = v7910;

    // 0x1815a24e9: or rcx, rax
    rcx = v7917;

    // 0x1815a24fd: imul rax, rcx
    rax = v7942;

    // 0x1815a250e: imul rcx, r10
    rcx = v7552;

    // 0x1815a2519: mov r13, r15
    r13 = v7376;

    // 0x1815a2526: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3700;

    // 0x1815a252d: sub rdx, rsi
    rdx = v7979;

    // 0x1815a2535: mov r8, qword ptr [rbp - 0x198]
    r8 = v3687;

    // 0x1815a253c: sbb r8, rdi
    r8 = v7991;

    // 0x1815a2551: mov r15, qword ptr [rbp - 0x118]
    r15 = v5741;

    // 0x1815a2561: mov rax, qword ptr [rbp - 0x90]
    rax = v2871;

    // 0x1815a256a: mov r10, r11
    r10 = v7716;

    // 0x1815a2576: mov r9, qword ptr [rbp - 0x38]
    r9 = v6303;

    // 0x1815a2581: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2841;

    // 0x1815a2588: or rcx, qword ptr [rbp - 0x180]
    rcx = v4138;

    // 0x1815a258f: or rcx, r9
    rcx = v8066;

    // 0x1815a2592: or rcx, r15
    rcx = v8055;

    // 0x1815a2595: mov rax, rcx
    rax = v8100;

    // 0x1815a259f: add rcx, rdx
    rcx = v8114;

    // 0x1815a25a2: add rax, rsi
    rax = v7977;

    // 0x1815a25af: mov rcx, rbx
    rcx = v7783;

    // 0x1815a25b2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4367;

    // 0x1815a25bc: mov r9, qword ptr [rbp - 0x28]
    r9 = v5483;

    // 0x1815a25c6: imul r12, rcx
    r12 = v8157;

    // 0x1815a25da: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3739;

    // 0x1815a25ee: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3726;

    // 0x1815a2626: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2935;

    // 0x1815a2643: mov r10, rax
    r10 = v8309;

    // 0x1815a264a: imul rax, r14
    rax = v8226;

    // 0x1815a266a: or r15, qword ptr [rbp - 0x38]
    r15 = v8055;

    // 0x1815a266e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5693;

    // 0x1815a267a: sub r14, rdi
    r14 = v8226;

    // 0x1815a267d: sbb r11, r8
    r11 = v8234;

    // 0x1815a2683: sbb r11, r10
    r11 = v8405;

    // 0x1815a268e: add rdi, rdx
    rdi = v8195;

    // 0x1815a2691: adc r8, rsi
    r8 = v8212;

    // 0x1815a269e: adc r8, r10
    r8 = v8445;

    // 0x1815a26a1: add rdi, r14
    rdi = v8464;

    // 0x1815a26a4: adc r8, r11
    r8 = v8472;

    // 0x1815a26c1: mov r12, r13
    r12 = v7973;

    // 0x1815a26dc: imul rax, qword ptr [rbp - 0xa8]
    rax = v8540;

    // 0x1815a2700: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5454;

    // 0x1815a2707: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6592;

    // 0x1815a2722: mov rdx, rcx
    rdx = v8593;

    // 0x1815a2732: mov r10, qword ptr [rbp - 0x18]
    r10 = v6682;

    // 0x1815a273a: add rcx, rax
    rcx = v8605;

    // 0x1815a274e: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t188;

    // 0x1815a2760: add rax, rcx
    rax = t189;

    // 0x1815a2763: imul rax, r9
    rax = v8646;

    // 0x1815a2767: sub rcx, rax
    rcx = t190;

    // 0x1815a2774: add rdx, rcx
    rdx = t191;

    // 0x1815a2777: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8668;

    // 0x1815a277c: sub rcx, rdx
    rcx = t192;

    // 0x1815a2789: add rsi, rcx
    rsi = t193;

    // 0x1815a278c: imul rsi, rbx
    rsi = v8690;

    // 0x1815a2790: sub rcx, rsi
    rcx = t194;

    // 0x1815a279d: add rdi, rcx
    rdi = t195;

    // 0x1815a27a5: sub rcx, rdi
    rcx = v8702;

    // 0x1815a27b2: add r8, rcx
    r8 = t196;

    // 0x1815a27b5: imul r8, qword ptr [rbp - 0x48]
    r8 = v8734;

    // 0x1815a27ba: sub rcx, r8
    rcx = t197;

    // 0x1815a27c7: add r9, rcx
    r9 = t198;

    // 0x1815a27ce: add rax, qword ptr [rbp - 0x1b8]
    rax = t199;

    // 0x1815a27d5: add rax, rdx
    rax = t200;

    // 0x1815a27d8: add rax, rsi
    rax = t201;

    // 0x1815a27db: add rax, rdi
    rax = v8784;

    // 0x1815a27de: add rax, r8
    rax = t202;

    // 0x1815a27e1: add rax, r9
    rax = v8800;

    // 0x1815a27ee: add rcx, rax
    rcx = t203;

    // 0x1815a27f1: add rcx, qword ptr [rbp - 0x10]
    rcx = t204;

    // 0x1815a27fc: pop rbp
    rbp = v2057;

    // 0x1803983e0: mov rsp, r12
    rsp = v8516;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7391;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7066;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7695;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7873;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7958;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8185;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8556;

    // 0x1800117ed: mov rsi, r9
    rsi = v8888;

    // 0x1800117f0: mov rbx, r8
    rbx = v8866;

    // 0x1800117f3: mov rdi, rcx
    rdi = v8874;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v6453;

    // 0x18001181c: mov r15, rax
    r15 = v9024;

    // 0x18001181f: imul r15, r11
    r15 = t205;

    // 0x180011823: mov r8, r15
    r8 = v9034;

    // 0x180011826: shr r8, 0x20
    r8 = t206;

    // 0x18001182a: mov rcx, r15
    rcx = v9034;

    // 0x18001182d: shr rcx, 0x3c
    rcx = t207;

    // 0x180011831: shr r8, cl
    r8 = t208;

    // 0x180011848: xor r8, r15
    r8 = t209;

    // 0x18001184b: imul r8, r11
    r8 = t210;

    // 0x18001184f: xor r8, rax
    r8 = t211;

    // 0x180011852: shl rbx, 0x34
    rbx = t212;

    // 0x180011856: or rbx, rdx
    rbx = t213;

    // 0x180011863: imul rdx, r8
    rdx = t214;

    // 0x180011871: xor r11, rdx
    r11 = t215;

    // 0x18001187d: imul rcx, r8
    rcx = t216;

    // 0x180011881: xor rcx, r10
    rcx = t217;

    // 0x180011888: imul r8d, r14d
    r8 = t218;

    // 0x18001188c: xor r9d, r8d
    r9 = t219;

    // 0x18001188f: mov r8, rsi
    r8 = v9018;

    // 0x180011892: mov ecx, r9d
    rcx = t219;

    // 0x180011895: shl r8, cl
    r8 = t220;

    // 0x180011898: mov rcx, rbx
    rcx = v9092;

    // 0x18001189b: mov rdx, rdi
    rdx = v9022;

    // 0x180291f30: mov rax, rcx
    rax = v9180;

    // 0x180011976: pop rbx
    rbx = v8894;

    // 0x180011977: pop rdi
    rdi = v8860;

    // 0x180011978: pop rsi
    rsi = v8902;

    // 0x180011979: pop r12
    r12 = v8896;

    // 0x18001197b: pop r14
    r14 = v8886;

    // 0x18001197d: pop r15
    r15 = v8882;

    // 0x180390143: pop rax
    rax = v9196;

    // 0x18039025e: pop rbx
    rbx = v9237;

    // 0x18039025f: pop rax
    rax = v9320;

    // 0x1803901b4: pop rax
    rax = v9447;

    // 0x180c56ced: mov rax, qword ptr [r12]
    rax = v9874;

    // 0x18070603a: mov rbp, rsp
    rbp = v9967;

    // 0x180706044: mov rax, qword ptr [r12]
    rax = v9907;

    // 0x18070604f: mov rax, qword ptr [r12 + 8]
    rax = v9240;

    // 0x180706058: mov rax, qword ptr [r12 + 0x38]
    rax = v9173;

    // 0x180706061: mov rax, qword ptr [r12 + 0x50]
    rax = v9431;

    // 0x18070606d: mov rdi, qword ptr [r12 + 0x178]
    rdi = v8916;

    // 0x180706079: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9928;

    // 0x1807060a5: mov r8, rsi
    r8 = v10093;

    // 0x1807060af: mov rdx, r10
    rdx = v10097;

    // 0x1807060b2: sub rdx, rdi
    rdx = t221;

    // 0x1807060b9: sub rdx, rcx
    rdx = t222;

    // 0x1807060c6: add rsi, rdx
    rsi = t223;

    // 0x1807060c9: mov rax, qword ptr [r12 + 0x78]
    rax = v9180;

    // 0x1807060d9: mov r9, r8
    r9 = v10095;

    // 0x1807060e0: add rcx, rdi
    rcx = t224;

    // 0x1807060e3: add rcx, rsi
    rcx = v10168;

    // 0x1807060e6: mov rax, qword ptr [r12 + 0x80]
    rax = v9182;

    // 0x1807060f5: mov rax, qword ptr [r12 + 0xa0]
    rax = v9252;

    // 0x180706104: mov rax, qword ptr [r12 + 0xc8]
    rax = v9212;

    // 0x180706113: mov rax, qword ptr [r12 + 0x120]
    rax = v9243;

    // 0x18070611f: mov rax, qword ptr [r12 + 0x170]
    rax = v9608;

    // 0x180706146: mov rsi, rax
    rsi = v10251;

    // 0x18070615a: mov r8, rax
    r8 = v10251;

    // 0x18070616e: or rdx, rcx
    rdx = v10277;

    // 0x180706171: mov rcx, r10
    rcx = v10097;

    // 0x180706180: lea rdi, [rax + rsi]
    rdi = v10339;

    // 0x1807061b4: mov rbx, rcx
    rbx = v10379;

    // 0x1807061b7: mov rsi, rcx
    rsi = v10379;

    // 0x1807061ba: xor rbx, rdx
    rbx = v10398;

    // 0x1807061c1: mov rcx, rbx
    rcx = v10411;

    // 0x1807061c8: mov r15, rbx
    r15 = v10411;

    // 0x1807061d2: add rdi, r9
    rdi = v10390;

    // 0x1807061e6: mov r9, rsi
    r9 = v10402;

    // 0x1807061e9: xor r9, rdx
    r9 = v10459;

    // 0x1807061f0: mov rcx, r9
    rcx = v10470;

    // 0x1807061f7: mov rbx, r9
    rbx = v10470;

    // 0x180706222: mov r9, rsi
    r9 = v10402;

    // 0x180706229: xor r9, rdx
    r9 = v10526;

    // 0x180706230: mov rcx, r9
    rcx = v10548;

    // 0x180706237: mov rbx, r9
    rbx = v10548;

    // 0x18070625a: or r9, r14
    r9 = v10519;

    // 0x18070626a: mov r14, rsi
    r14 = v10402;

    // 0x18070626d: xor r14, rbx
    r14 = v10620;

    // 0x180706274: mov rcx, r14
    rcx = v10631;

    // 0x180706282: mov r12, r14
    r12 = v10631;

    // 0x1807062b2: imul rdi, rsi
    rdi = v10440;

    // 0x1807062b6: mov rbx, r10
    rbx = v10097;

    // 0x1807062c6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10095;

    // 0x1807062d3: lea r14, [rax + rdx]
    r14 = v10767;

    // 0x1807062f1: or rax, r14
    rax = v10773;

    // 0x1807062fe: or rcx, r9
    rcx = v10611;

    // 0x180706313: mov rbx, rdx
    rbx = v10845;

    // 0x180706316: xor rbx, r9
    rbx = v10849;

    // 0x18070631d: mov rcx, rbx
    rcx = v10860;

    // 0x180706324: mov r14, rbx
    r14 = v10860;

    // 0x18070633f: mov r13, rdx
    r13 = v10845;

    // 0x180706342: xor r13, rbx
    r13 = v10900;

    // 0x180706349: mov rcx, r13
    rcx = v10911;

    // 0x180706350: mov r9, r13
    r9 = v10911;

    // 0x18070637b: mov rdi, rdx
    rdi = v10845;

    // 0x18070637e: xor rdi, r13
    rdi = v10967;

    // 0x180706385: mov rcx, rdi
    rcx = v10978;

    // 0x18070638c: mov r14, rdi
    r14 = v10978;

    // 0x1807063aa: mov rax, rdx
    rax = v10845;

    // 0x1807063ad: xor rax, rdi
    rax = v11025;

    // 0x1807063b4: mov rcx, rax
    rcx = v11036;

    // 0x1807063bb: mov r13, rax
    r13 = v11036;

    // 0x1807063f2: mov r9, rdx
    r9 = v10845;

    // 0x1807063f9: mov rax, rdx
    rax = v10845;

    // 0x180706411: sub rdi, rdx
    rdi = v11145;

    // 0x180706442: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10054;

    // 0x18070646b: imul rax, r11
    rax = v10823;

    // 0x18070646f: mov r12, qword ptr [rbp - 0x80]
    r12 = v10805;

    // 0x180706480: mov rax, qword ptr [r10 + rax]
    rax = v5715;

    // 0x18070648b: mov rax, qword ptr [rbp - 0x88]
    rax = v10251;

    // 0x1807064b1: add rax, r8
    rax = v11404;

    // 0x1807064b4: mov r10, qword ptr [rbp - 0x50]
    r10 = v10702;

    // 0x1807064b8: imul rax, r10
    rax = v11412;

    // 0x1807064bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v10726;

    // 0x1807064c0: mov rcx, r8
    rcx = v11426;

    // 0x1807064e5: mov rbx, rdi
    rbx = v11253;

    // 0x1807064e8: mov r14, qword ptr [rbp - 0x28]
    r14 = v10041;

    // 0x1807064ec: mov r13, r14
    r13 = v11474;

    // 0x1807064ef: sub r13, r9
    r13 = t225;

    // 0x1807064f2: mov rax, r9
    rax = v11402;

    // 0x1807064f5: add rcx, r13
    rcx = t226;

    // 0x180706502: add rdx, rcx
    rdx = t227;

    // 0x180706505: imul rdx, r10
    rdx = v11498;

    // 0x180706509: mov rcx, r8
    rcx = v11426;

    // 0x18070650c: sub rcx, rdx
    rcx = t228;

    // 0x18070650f: add rdx, r9
    rdx = t229;

    // 0x180706524: mov r8, r11
    r8 = v11532;

    // 0x180706527: xor r8, rdi
    r8 = v11534;

    // 0x18070652e: mov rcx, r8
    rcx = v11545;

    // 0x180706535: mov rdx, r8
    rdx = v11545;

    // 0x180706550: mov r9, r11
    r9 = v11532;

    // 0x180706553: xor r9, r8
    r9 = v11585;

    // 0x18070655a: mov rcx, r9
    rcx = v11596;

    // 0x180706561: mov rdi, r9
    rdi = v11596;

    // 0x18070657f: mov r9, r11
    r9 = v11532;

    // 0x180706582: xor r9, r8
    r9 = v11643;

    // 0x180706589: mov rcx, r9
    rcx = v11654;

    // 0x180706590: mov r10, r9
    r10 = v11654;

    // 0x1807065cb: mov r9, r11
    r9 = v11532;

    // 0x1807065ce: xor r9, r8
    r9 = v11726;

    // 0x1807065d5: mov rcx, r9
    rcx = v11737;

    // 0x1807065dc: mov r10, r9
    r10 = v11737;

    // 0x18070660a: mov rsi, rbx
    rsi = v11472;

    // 0x18070661e: sub rdx, r14
    rdx = t230;

    // 0x180706627: mov rdi, r11
    rdi = v11532;

    // 0x18070662e: mov r8, r11
    r8 = v11532;

    // 0x180706647: sub r10, r11
    r10 = v11861;

    // 0x180706662: mov r8, r11
    r8 = v11532;

    // 0x18070668f: imul rdi, rdx
    rdi = v11816;

    // 0x180706693: add rcx, qword ptr [rbp - 0x40]
    rcx = t231;

    // 0x180706697: add r9, r14
    r9 = t232;

    // 0x18070669a: sub rcx, rdi
    rcx = t233;

    // 0x18070669d: add r9, rdi
    r9 = t234;

    // 0x1807066a0: mov r14, qword ptr [rbp - 0x18]
    r14 = v10095;

    // 0x1807066a8: add r9, rcx
    r9 = v12033;

    // 0x1807066b8: add rcx, r13
    rcx = t235;

    // 0x1807066c5: add rdx, rcx
    rdx = t236;

    // 0x1807066c8: mov r13, qword ptr [rbp - 0x50]
    r13 = v10702;

    // 0x1807066cc: imul rdx, r13
    rdx = v12074;

    // 0x1807066d0: add rax, rdx
    rax = t237;

    // 0x1807066e4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10402;

    // 0x1807066e8: xor rsi, rdi
    rsi = v12107;

    // 0x1807066ef: mov rcx, rsi
    rcx = v12118;

    // 0x1807066f6: mov rax, rsi
    rax = v12118;

    // 0x180706700: mov r8, qword ptr [rbp - 0x10]
    r8 = v10726;

    // 0x180706704: sub r8, rdx
    r8 = t238;

    // 0x18070671b: mov rdi, r11
    rdi = v11532;

    // 0x18070671e: xor rdi, rsi
    rdi = v12175;

    // 0x180706725: mov rcx, rdi
    rcx = v12186;

    // 0x18070672c: mov rdx, rdi
    rdx = v12186;

    // 0x180706754: mov rdi, r11
    rdi = v11532;

    // 0x180706757: xor rdi, rsi
    rdi = v12236;

    // 0x18070675e: mov rcx, rdi
    rcx = v12247;

    // 0x180706765: mov rax, rdi
    rax = v12247;

    // 0x180706783: mov rdi, r11
    rdi = v11532;

    // 0x180706786: xor rdi, rsi
    rdi = v12294;

    // 0x18070678d: mov rcx, rdi
    rcx = v12305;

    // 0x180706794: mov r10, rdi
    r10 = v12305;

    // 0x1807067ca: mov r15, r13
    r15 = v12082;

    // 0x1807067cd: imul r15, r12
    r15 = v12217;

    // 0x1807067ea: mov r10, r11
    r10 = v11532;

    // 0x1807067ed: xor r10, rdi
    r10 = v12418;

    // 0x1807067f4: mov rcx, r10
    rcx = v12429;

    // 0x1807067fb: mov r14, r10
    r14 = v12429;

    // 0x180706828: mov rsi, rcx
    rsi = v12503;

    // 0x180706835: xor r11, rdi
    r11 = v12507;

    // 0x18070683c: mov rcx, r11
    rcx = v12516;

    // 0x180706843: mov r8, r11
    r8 = v12516;

    // 0x18070684f: mov rdx, rsi
    rdx = v12545;

    // 0x180706867: mov rax, r8
    rax = v12576;

    // 0x180706884: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10002;

    // 0x180706888: mov r10, rdi
    r10 = v12616;

    // 0x18070688b: xor r10, rax
    r10 = t239;

    // 0x18070688e: imul r10, rax
    r10 = t240;

    // 0x180706892: mov rcx, r10
    rcx = v12627;

    // 0x180706895: shr rcx, 0x3c
    rcx = t241;

    // 0x180706899: mov rsi, r10
    rsi = v12627;

    // 0x18070689c: shr rsi, 0x20
    rsi = t242;

    // 0x1807068a0: shr rsi, cl
    rsi = t243;

    // 0x1807068a7: add r8, r15
    r8 = v12387;

    // 0x1807068aa: xor rsi, r10
    rsi = t244;

    // 0x1807068ad: imul rsi, rax
    rsi = t245;

    // 0x1807068bb: mov r10, rdi
    r10 = v12616;

    // 0x1807068be: xor r10, rdx
    r10 = t246;

    // 0x1807068c1: imul r10, rdx
    r10 = t247;

    // 0x1807068c5: mov rcx, r10
    rcx = v12690;

    // 0x1807068c8: shr rcx, 0x3c
    rcx = t248;

    // 0x1807068cc: mov rax, r10
    rax = v12690;

    // 0x1807068cf: shr rax, 0x20
    rax = t249;

    // 0x1807068d3: shr rax, cl
    rax = t250;

    // 0x1807068d6: xor rax, r10
    rax = t251;

    // 0x1807068d9: imul rax, rdx
    rax = t252;

    // 0x1807068dd: xor rax, rsi
    rax = t253;

    // 0x1807068ea: mov r10, rdi
    r10 = v12616;

    // 0x1807068ed: xor r10, rdx
    r10 = t254;

    // 0x1807068f0: imul r10, rdx
    r10 = t255;

    // 0x1807068f4: mov rcx, r10
    rcx = v12748;

    // 0x1807068f7: shr rcx, 0x3c
    rcx = t256;

    // 0x1807068fb: mov r11, r10
    r11 = v12748;

    // 0x1807068fe: shr r11, 0x20
    r11 = t257;

    // 0x180706902: shr r11, cl
    r11 = t258;

    // 0x18070690f: xor rcx, rax
    rcx = t259;

    // 0x180706912: xor r11, r10
    r11 = t260;

    // 0x180706915: imul r11, rdx
    r11 = t261;

    // 0x180706919: xor r11, rsi
    r11 = t262;

    // 0x180706926: xor r15, r11
    r15 = t263;

    // 0x180706929: or r15, rcx
    r15 = t264;

    // 0x180706936: mov r10, rdi
    r10 = v12616;

    // 0x180706939: xor r10, rax
    r10 = t265;

    // 0x18070693c: imul r10, rax
    r10 = t266;

    // 0x180706940: mov rcx, r10
    rcx = v12831;

    // 0x180706943: shr rcx, 0x3c
    rcx = t267;

    // 0x180706947: mov r11, r10
    r11 = v12831;

    // 0x18070694a: shr r11, 0x20
    r11 = t268;

    // 0x18070694e: shr r11, cl
    r11 = t269;

    // 0x180706951: xor r11, r10
    r11 = t270;

    // 0x180706954: imul r11, rax
    r11 = t271;

    // 0x180706958: xor r11, rsi
    r11 = t272;

    // 0x180706965: xor rcx, r11
    rcx = t273;

    // 0x180706981: mov rax, rbx
    rax = v12913;

    // 0x180706999: mov rax, qword ptr [rbp - 0x58]
    rax = v10054;

    // 0x1807069a0: mov rax, qword ptr [rbp - 0x18]
    rax = v10095;

    // 0x1807069ab: lea r13, [r8 + r12]
    r13 = v12660;

    // 0x1807069c0: or rcx, r15
    rcx = t274;

    // 0x1807069cd: mov rcx, qword ptr [rcx + r9]
    rcx = v5715;

    // 0x1807069d5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12088;

    // 0x1807069dc: mov r9, qword ptr [rbp - 0x10]
    r9 = v12370;

    // 0x1807069e9: sete cl
    rcx = t275;

    // 0x1807069fc: xor rdi, r10
    rdi = t276;

    // 0x1807069ff: imul rdi, r10
    rdi = t277;

    // 0x180706a03: mov rax, rdi
    rax = v13069;

    // 0x180706a06: shr rax, 0x3c
    rax = t278;

    // 0x180706a0a: mov r15, rdi
    r15 = v13069;

    // 0x180706a0d: shr r15, 0x20
    r15 = t279;

    // 0x180706a11: mov ecx, eax
    rcx = t280;

    // 0x180706a13: shr r15, cl
    r15 = t281;

    // 0x180706a16: xor r15, rdi
    r15 = t282;

    // 0x180706a19: imul r15, r10
    r15 = t283;

    // 0x180706a1d: xor r15, rsi
    r15 = t284;

    // 0x180706a20: sub r15, r8
    r15 = t285;

    // 0x180706a23: sub r15, r12
    r15 = v13119;

    // 0x180706a26: sub r15, rdx
    r15 = v13127;

    // 0x180706a33: add rcx, r15
    rcx = t286;

    // 0x180706a3d: add r13, rdx
    r13 = v13153;

    // 0x180706a4d: mov r15, qword ptr [rbp - 0x18]
    r15 = v13042;

    // 0x180706a55: add rax, rcx
    rax = v13171;

    // 0x180706a5c: mov rax, qword ptr [rbp - 0x68]
    rax = v10015;

    // 0x180706a60: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13019;

    // 0x180706a64: sub rax, rcx
    rax = t287;

    // 0x180706a67: mov r10, qword ptr [rbp - 0x78]
    r10 = v10847;

    // 0x180706a6b: mov rdx, r10
    rdx = v13216;

    // 0x180706a6e: or rdx, qword ptr [rbp - 0x38]
    rdx = v12545;

    // 0x180706a72: mov rsi, rdx
    rsi = v13220;

    // 0x180706a75: mov r12, rdx
    r12 = v13220;

    // 0x180706a80: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10223;

    // 0x180706a84: sub rdi, rcx
    rdi = t288;

    // 0x180706a8b: sub rdi, rsi
    rdi = v13248;

    // 0x180706a8e: mov r8, rbx
    r8 = v12913;

    // 0x180706a91: imul r8, rdi
    r8 = v13267;

    // 0x180706a95: lea rdx, [rsi + rcx]
    rdx = v13206;

    // 0x180706a99: add rsi, r8
    rsi = v13277;

    // 0x180706a9c: sub rax, rsi
    rax = t289;

    // 0x180706a9f: neg rsi
    rsi = t290;

    // 0x180706aa2: imul rsi, qword ptr [rbp - 0x20]
    rsi = v13299;

    // 0x180706aa7: add r8, rsi
    r8 = t291;

    // 0x180706aaa: add rdx, r8
    rdx = t292;

    // 0x180706aad: sub rdi, r8
    rdi = t293;

    // 0x180706ab0: sub rax, rsi
    rax = t294;

    // 0x180706ab3: imul rdi, qword ptr [rbp - 0x28]
    rdi = v13327;

    // 0x180706ab8: add rdx, rdi
    rdx = t295;

    // 0x180706abb: sub rax, rdi
    rax = t296;

    // 0x180706abe: or r15, qword ptr [rbp - 0x30]
    r15 = v12976;

    // 0x180706ac6: add rax, rdx
    rax = v13347;

    // 0x180706ad7: mov rdx, r9
    rdx = v13036;

    // 0x180706ae8: lea rdx, [r9 + rsi]
    rdx = v13393;

    // 0x180706aec: mov r13, rdx
    r13 = v13415;

    // 0x180706aef: sub rdx, rdi
    rdx = v13415;

    // 0x180706b02: mov r8, r9
    r8 = v13036;

    // 0x180706b3c: mov rax, r10
    rax = v13216;

    // 0x180706b58: or rdx, r15
    rdx = v13363;

    // 0x180706b5b: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10184;

    // 0x180706b62: mov rax, qword ptr [rbp - 0xb8]
    rax = v11450;

    // 0x180706b69: sub r13, rax
    r13 = v13593;

    // 0x180706b70: add r13, rax
    r13 = v13595;

    // 0x180706b81: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10138;

    // 0x180706b88: sub rcx, r8
    rcx = t297;

    // 0x180706b8f: add rcx, r8
    rcx = v13529;

    // 0x180706ba2: mov rdi, r8
    rdi = v13658;

    // 0x180706ba5: mov r11, qword ptr [rbp - 0x50]
    r11 = v10702;

    // 0x180706ba9: imul rdi, r11
    rdi = v13666;

    // 0x180706bad: mov r10, qword ptr [rbp - 0xe0]
    r10 = v10197;

    // 0x180706bb4: sub r10, r9
    r10 = t298;

    // 0x180706bb7: sub r10, rdi
    r10 = t299;

    // 0x180706bba: add r10, rax
    r10 = t300;

    // 0x180706bc3: mov r9, r10
    r9 = v13692;

    // 0x180706bc6: mov r14, qword ptr [rbp - 0x38]
    r14 = v12545;

    // 0x180706bce: sub r8, r9
    r8 = v13700;

    // 0x180706bd1: sub r10, r9
    r10 = v13692;

    // 0x180706bd4: add rdi, r9
    rdi = v13708;

    // 0x180706bdc: sub r10, r8
    r10 = v13732;

    // 0x180706bdf: add rdi, r8
    rdi = v13740;

    // 0x180706bf3: add r8, r10
    r8 = v13770;

    // 0x180706bf6: mov r9, qword ptr [rbp - 0xe8]
    r9 = v10210;

    // 0x180706bfd: mov rax, qword ptr [rbp - 0xc0]
    rax = v11349;

    // 0x180706c04: sub rax, r9
    rax = t301;

    // 0x180706c09: mov r10, qword ptr [rbp - 0xa0]
    r10 = v12485;

    // 0x180706c17: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9870;

    // 0x180706c1e: mov r12, qword ptr [rbp - 0x10]
    r12 = v13185;

    // 0x180706c25: mov r12, qword ptr [rbp - 0x68]
    r12 = v13374;

    // 0x180706c48: imul rdi, rax
    rdi = v13794;

    // 0x180706c4c: mov r8, r9
    r8 = v13790;

    // 0x180706c4f: mov rax, qword ptr [rbp - 0x80]
    rax = v10805;

    // 0x180706c56: sub rax, rdi
    rax = t302;

    // 0x180706c59: imul rax, qword ptr [rbp - 0x20]
    rax = v13911;

    // 0x180706c5e: add rax, rdi
    rax = t303;

    // 0x180706c61: add r8, rax
    r8 = t304;

    // 0x180706c64: neg rax
    rax = t305;

    // 0x180706c6b: add rax, r8
    rax = v13931;

    // 0x180706c75: or r15, qword ptr [rbp - 0x28]
    r15 = v12940;

    // 0x180706c7e: or rbx, r15
    rbx = v13970;

    // 0x180706c81: imul rbx, qword ptr [rbp - 0x60]
    rbx = v13248;

    // 0x180706c86: add rbx, qword ptr [rbp - 0x70]
    rbx = t306;

    // 0x180706c91: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10236;

    // 0x180706c98: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10251;

    // 0x180706c9f: sub rcx, rsi
    rcx = v14021;

    // 0x180706ca6: add rcx, rsi
    rcx = v14023;

    // 0x180706cba: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9989;

    // 0x180706cc8: add rcx, rdi
    rcx = v14058;

    // 0x180706ce5: mov r9, qword ptr [rbp - 0x30]
    r9 = v12976;

    // 0x180706ced: add rsi, rdx
    rsi = v14092;

    // 0x180706d0f: add rdx, rcx
    rdx = v14131;

    // 0x180706d31: add rdx, rcx
    rdx = v14158;

    // 0x180706d45: mov rax, qword ptr [rbp - 0xb0]
    rax = v12576;

    // 0x180706d63: add rdx, rcx
    rdx = v14201;

    // 0x180706d81: imul rdi, r11
    rdi = v14234;

    // 0x180706d85: imul r11, rcx
    r11 = v14232;

    // 0x180706da1: sub rdi, rdx
    rdi = v14236;

    // 0x180706dac: sub rdi, rcx
    rdi = v14266;

    // 0x180706dc0: sub rdi, r8
    rdi = v14286;

    // 0x180706dd5: add rdx, r11
    rdx = v14244;

    // 0x180706dd8: add rdx, rcx
    rdx = v14330;

    // 0x180706ddb: add rdx, r8
    rdx = v14338;

    // 0x180706dde: add rdx, r9
    rdx = v14346;

    // 0x180706df2: mov r12, r10
    r12 = v13818;

    // 0x180706dfc: pop rbp
    rbp = v8916;

    // 0x1803db2c4: mov rsp, r12
    rsp = v14380;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9240;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13833;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13640;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13609;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9107;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13782;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9249;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13951;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9444;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9246;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14002;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8906;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14037;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8916;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9198;

    // 0x1801247b9: mov rax, rcx
    rax = v14422;

    // 0x1801247c6: mov r11, rcx
    r11 = v14422;

    // 0x1801247cd: mov rsi, r11
    rsi = v14552;

    // 0x1801247d4: mov rcx, r11
    rcx = v14552;

    // 0x1801248dd: pop rbx
    rbx = v14442;

    // 0x1801248de: pop rbp
    rbp = v14464;

    // 0x1801248df: pop rdi
    rdi = v14408;

    // 0x1801248e0: pop rsi
    rsi = v14450;

    // 0x1801248e1: pop r14
    r14 = v14434;

    // 0x180390143: pop rax
    rax = v14589;

    // 0x18039025e: pop rbx
    rbx = v14597;

    // 0x18039025f: pop rax
    rax = v14677;

    // 0x1803901b4: pop rax
    rax = v14804;

    // 0x181093d60: mov rax, qword ptr [r12]
    rax = v15231;

    // 0x180608131: mov rbp, rsp
    rbp = v15324;

    // 0x18060813b: mov r9, qword ptr [r12 + 0x170]
    r9 = v14965;

    // 0x180608143: mov rsi, qword ptr [r12 + 0x178]
    rsi = v14600;

    // 0x18060814b: mov r15, qword ptr [r12 + 0x198]
    r15 = v15285;

    // 0x18060815a: sub rsi, r14
    rsi = t307;

    // 0x180608172: add rax, rsi
    rax = t308;

    // 0x18060817f: add rdi, rax
    rdi = t309;

    // 0x180608197: mov r10, rdx
    r10 = v15411;

    // 0x18060819a: mov rsi, rdx
    rsi = v15411;

    // 0x18060819d: xor r10, r8
    r10 = v15424;

    // 0x1806081a4: mov rcx, r10
    rcx = v15437;

    // 0x1806081ab: mov rdx, r10
    rdx = v15437;

    // 0x1806081bf: mov rbx, rsi
    rbx = v15428;

    // 0x1806081c2: xor rbx, r11
    rbx = v15466;

    // 0x1806081c9: mov rcx, rbx
    rcx = v15477;

    // 0x1806081d0: mov r13, rbx
    r13 = v15477;

    // 0x18060820a: mov r8, rsi
    r8 = v15428;

    // 0x18060820d: xor r8, rdx
    r8 = v15555;

    // 0x180608214: mov rcx, r8
    rcx = v15577;

    // 0x18060821b: mov r10, r8
    r10 = v15577;

    // 0x180608243: or rcx, rax
    rcx = v15537;

    // 0x180608254: mov r10, rsi
    r10 = v15428;

    // 0x180608257: xor r10, rdx
    r10 = v15660;

    // 0x18060825e: mov rcx, r10
    rcx = v15671;

    // 0x180608265: mov r11, r10
    r11 = v15671;

    // 0x180608295: imul rdi, rax
    rdi = v15403;

    // 0x1806082b3: mov rcx, r15
    rcx = v15772;

    // 0x1806082b9: mov r8, rcx
    r8 = v15776;

    // 0x1806082bc: sub r8, rdi
    r8 = t310;

    // 0x1806082bf: add rdi, r14
    rdi = t311;

    // 0x1806082d0: imul r10, rax
    r10 = v15806;

    // 0x1806082e4: mov r10, qword ptr [r12]
    r10 = v15264;

    // 0x1806082ef: mov rdx, qword ptr [r12 + 8]
    rdx = v14603;

    // 0x1806082fb: mov rdx, qword ptr [r12 + 0x38]
    rdx = v14414;

    // 0x180608304: mov rdx, qword ptr [r12 + 0x78]
    rdx = v14567;

    // 0x180608310: mov rdx, qword ptr [r12 + 0x80]
    rdx = v14424;

    // 0x18060831c: mov r10, qword ptr [r12 + 0xa0]
    r10 = v14430;

    // 0x18060832b: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v14609;

    // 0x180608337: mov r10, qword ptr [r12 + 0xc8]
    r10 = v14436;

    // 0x180608346: mov r10, qword ptr [r12 + 0x120]
    r10 = v14606;

    // 0x18060836a: mov rdi, r10
    rdi = v15959;

    // 0x180608370: mov rbx, r10
    rbx = v15959;

    // 0x18060837d: add r10, r8
    r10 = v15992;

    // 0x180608394: add r10, r8
    r10 = v16034;

    // 0x180608397: imul r10, rax
    r10 = v16042;

    // 0x1806083c9: mov r9, r15
    r9 = v15772;

    // 0x1806083e2: mov r10, rsi
    r10 = v16129;

    // 0x1806083ec: mov rcx, r10
    rcx = v16142;

    // 0x1806083f3: mov r8, r10
    r8 = v16142;

    // 0x18060840a: mov r11, rsi
    r11 = v16129;

    // 0x180608414: mov rcx, r11
    rcx = v16189;

    // 0x18060841b: mov rax, r11
    rax = v16189;

    // 0x18060843d: mov r11, rsi
    r11 = v16129;

    // 0x18060844e: mov rcx, r11
    rcx = v16262;

    // 0x180608455: mov r15, r11
    r15 = v16262;

    // 0x180608491: mov r11, r14
    r11 = v15352;

    // 0x1806084a1: mov r9, qword ptr [rbp - 0x48]
    r9 = v15894;

    // 0x1806084ce: mov rcx, rsi
    rcx = v16411;

    // 0x1806084d5: mov r12, rsi
    r12 = v16411;

    // 0x180608505: mov rdx, rax
    rdx = v16472;

    // 0x180608508: add r8, r11
    r8 = v16351;

    // 0x18060850b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15770;

    // 0x180608513: mov rax, qword ptr [rbp - 0x88]
    rax = v15959;

    // 0x18060853d: add rcx, rax
    rcx = v16537;

    // 0x18060854a: mov r12, qword ptr [rbp - 0x18]
    r12 = v15350;

    // 0x180608551: mov r15, qword ptr [rbp - 0x10]
    r15 = v15354;

    // 0x180608555: add rax, r15
    rax = t312;

    // 0x180608562: add rdi, rax
    rdi = t313;

    // 0x180608571: imul rcx, qword ptr [rbp - 0x80]
    rcx = v16545;

    // 0x180608599: add rax, r15
    rax = t314;

    // 0x1806085a6: add r12, rax
    r12 = t315;

    // 0x1806085b3: mov r15, r10
    r15 = v16586;

    // 0x1806085bd: mov rcx, r15
    rcx = v16667;

    // 0x1806085c4: mov r8, r15
    r8 = v16667;

    // 0x1806085d2: add r12, r11
    r12 = v16351;

    // 0x1806085d5: mov rdx, r12
    rdx = v16700;

    // 0x1806085e9: mov r15, r10
    r15 = v16586;

    // 0x1806085f3: mov rcx, r15
    rcx = v16732;

    // 0x1806085fa: mov r11, r15
    r11 = v16732;

    // 0x180608618: mov r15, r10
    r15 = v16586;

    // 0x180608622: mov rcx, r15
    rcx = v16790;

    // 0x180608629: mov r12, r15
    r12 = v16790;

    // 0x18060866d: add r11, rdi
    r11 = v16627;

    // 0x18060868b: mov rcx, r10
    rcx = v16909;

    // 0x180608692: mov r12, r10
    r12 = v16909;

    // 0x1806086ce: mov r15, qword ptr [rbp - 0x88]
    r15 = v15959;

    // 0x1806086d5: lea rcx, [r15 + rax]
    rcx = v16992;

    // 0x1806086f0: or rbx, rcx
    rbx = v17000;

    // 0x1806086fa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15720;

    // 0x1806086fe: or rcx, qword ptr [rbp - 0x30]
    rcx = v15537;

    // 0x180608707: or rcx, qword ptr [rbp - 0x38]
    rcx = v15626;

    // 0x18060870e: mov r9, rax
    r9 = v17079;

    // 0x18060871f: mov r8, rdi
    r8 = v16627;

    // 0x180608722: xor r8, rax
    r8 = v17094;

    // 0x180608729: mov rcx, r8
    rcx = v17105;

    // 0x180608730: mov rdx, r8
    rdx = v17105;

    // 0x18060874b: mov r8, rdi
    r8 = v16627;

    // 0x18060874e: xor r8, rax
    r8 = v17145;

    // 0x180608755: mov rcx, r8
    rcx = v17156;

    // 0x18060875c: mov r10, r8
    r10 = v17156;

    // 0x180608787: mov r11, rdi
    r11 = v16627;

    // 0x18060878a: xor r11, rax
    r11 = v17212;

    // 0x180608791: mov rcx, r11
    rcx = v17223;

    // 0x180608798: mov r10, r11
    r10 = v17223;

    // 0x1806087b6: mov r11, rdi
    r11 = v16627;

    // 0x1806087b9: xor r11, rax
    r11 = v17270;

    // 0x1806087c0: mov rcx, r11
    rcx = v17281;

    // 0x1806087c7: mov rbx, r11
    rbx = v17281;

    // 0x1806087fe: mov rax, rdi
    rax = v16627;

    // 0x18060880c: sub rdx, rdi
    rdx = v17379;

    // 0x180608812: mov r8, rdi
    r8 = v16627;

    // 0x18060884c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15350;

    // 0x18060886e: add rax, qword ptr [rbp - 0x10]
    rax = t316;

    // 0x18060887c: add rdx, rax
    rdx = t317;

    // 0x18060888b: imul rbx, r14
    rbx = v17057;

    // 0x180608899: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15428;

    // 0x18060889d: xor rsi, rax
    rsi = v17585;

    // 0x1806088a4: mov rcx, rsi
    rcx = v17596;

    // 0x1806088ab: mov r8, rsi
    r8 = v17596;

    // 0x1806088ba: add rdx, r14
    rdx = v17057;

    // 0x1806088de: mov r9, r15
    r9 = v16994;

    // 0x1806088e1: xor r9, r8
    r9 = v17665;

    // 0x1806088e8: mov rcx, r9
    rcx = v17676;

    // 0x1806088ef: mov rsi, r9
    rsi = v17676;

    // 0x180608906: mov r14, r15
    r14 = v16994;

    // 0x180608909: xor r14, r10
    r14 = v17712;

    // 0x180608910: mov rcx, r14
    rcx = v17723;

    // 0x180608917: mov r9, r14
    r9 = v17723;

    // 0x180608939: mov r10, r15
    r10 = v16994;

    // 0x18060893c: xor r10, r8
    r10 = v17774;

    // 0x180608943: mov rcx, r10
    rcx = v17785;

    // 0x18060894a: mov r14, r10
    r14 = v17785;

    // 0x180608986: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15770;

    // 0x180608992: mov r10, qword ptr [rbp - 0x80]
    r10 = v15742;

    // 0x18060899d: imul rax, r10
    rax = v17657;

    // 0x1806089b5: mov r10, r15
    r10 = v16994;

    // 0x1806089b8: xor r10, r9
    r10 = v17925;

    // 0x1806089bf: mov rcx, r10
    rcx = v17936;

    // 0x1806089c6: mov r11, r10
    r11 = v17936;

    // 0x1806089ee: mov r14, r9
    r14 = v18000;

    // 0x1806089fb: mov r10, r15
    r10 = v16994;

    // 0x1806089fe: xor r10, r9
    r10 = v18004;

    // 0x180608a05: mov rcx, r10
    rcx = v18015;

    // 0x180608a0c: mov r11, r10
    r11 = v18015;

    // 0x180608a41: mov r10, qword ptr [rbp - 0x90]
    r10 = v16129;

    // 0x180608a48: mov r9, r10
    r9 = v18100;

    // 0x180608a52: mov rcx, r9
    rcx = v18111;

    // 0x180608a59: mov rsi, r9
    rsi = v18111;

    // 0x180608a67: add rbx, rax
    rbx = v17905;

    // 0x180608a7b: mov r8, r10
    r8 = v18100;

    // 0x180608a85: mov rcx, r8
    rcx = v18174;

    // 0x180608a8c: mov r9, r8
    r9 = v18174;

    // 0x180608ad8: mov r8, r10
    r8 = v18100;

    // 0x180608ae2: mov rcx, r10
    rcx = v18282;

    // 0x180608ae9: mov r11, r10
    r11 = v18282;

    // 0x180608b18: mov r11, r8
    r11 = v18273;

    // 0x180608b22: mov rcx, r11
    rcx = v18354;

    // 0x180608b29: mov r14, r11
    r14 = v18354;

    // 0x180608b5a: mov r13, qword ptr [rbp - 0x28]
    r13 = v15920;

    // 0x180608b5e: mov r15, r13
    r15 = v18422;

    // 0x180608b61: xor r15, r11
    r15 = t318;

    // 0x180608b64: imul r15, r11
    r15 = t319;

    // 0x180608b68: mov rcx, r15
    rcx = v18433;

    // 0x180608b6b: shr rcx, 0x3c
    rcx = t320;

    // 0x180608b6f: mov r10, r15
    r10 = v18433;

    // 0x180608b72: shr r10, 0x20
    r10 = t321;

    // 0x180608b76: shr r10, cl
    r10 = t322;

    // 0x180608b79: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v16363;

    // 0x180608b80: mov r14, qword ptr [rbp - 0xb0]
    r14 = v16977;

    // 0x180608b87: add rcx, r14
    rcx = v18464;

    // 0x180608b91: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16855;

    // 0x180608b99: mov rdi, r13
    rdi = v18422;

    // 0x180608ba6: xor rdi, rax
    rdi = t323;

    // 0x180608ba9: imul rdi, rax
    rdi = t324;

    // 0x180608bad: mov rcx, rdi
    rcx = v18500;

    // 0x180608bb0: shr rcx, 0x3c
    rcx = t325;

    // 0x180608bb4: mov r14, rdi
    r14 = v18500;

    // 0x180608bb7: shr r14, 0x20
    r14 = t326;

    // 0x180608bbb: shr r14, cl
    r14 = t327;

    // 0x180608bbe: xor r10, r15
    r10 = t328;

    // 0x180608bc1: imul r10, r11
    r10 = t329;

    // 0x180608bc5: xor r14, rdi
    r14 = t330;

    // 0x180608bc8: imul r14, rax
    r14 = t331;

    // 0x180608bcc: xor r14, r10
    r14 = t332;

    // 0x180608bd9: xor rdi, r14
    rdi = t333;

    // 0x180608be6: mov r14, r13
    r14 = v18422;

    // 0x180608be9: xor r14, r11
    r14 = t334;

    // 0x180608bec: imul r14, r11
    r14 = t335;

    // 0x180608bf0: mov rcx, r14
    rcx = v18578;

    // 0x180608bf3: shr rcx, 0x3c
    rcx = t336;

    // 0x180608bf7: mov r15, r14
    r15 = v18578;

    // 0x180608bfa: shr r15, 0x20
    r15 = t337;

    // 0x180608bfe: shr r15, cl
    r15 = t338;

    // 0x180608c01: xor r15, r14
    r15 = t339;

    // 0x180608c04: imul r15, r11
    r15 = t340;

    // 0x180608c08: xor r15, r10
    r15 = t341;

    // 0x180608c15: xor r11, r15
    r11 = t342;

    // 0x180608c18: or r11, rdi
    r11 = t343;

    // 0x180608c25: mov r15, r13
    r15 = v18422;

    // 0x180608c28: xor r15, rdi
    r15 = t344;

    // 0x180608c2b: imul r15, rdi
    r15 = t345;

    // 0x180608c2f: mov rcx, r15
    rcx = v18652;

    // 0x180608c32: shr rcx, 0x3c
    rcx = t346;

    // 0x180608c36: mov r14, r15
    r14 = v18652;

    // 0x180608c39: shr r14, 0x20
    r14 = t347;

    // 0x180608c3d: shr r14, cl
    r14 = t348;

    // 0x180608c40: xor r14, r15
    r14 = t349;

    // 0x180608c43: imul r14, rdi
    r14 = t350;

    // 0x180608c47: xor r14, r10
    r14 = t351;

    // 0x180608c54: xor rcx, r14
    rcx = t352;

    // 0x180608c57: or rcx, r11
    rcx = t353;

    // 0x180608c5a: setne cl
    rcx = t354;

    // 0x180608c5d: mov r13, qword ptr [rbp - 0x20]
    r13 = v15770;

    // 0x180608c61: and cl, r13b
    rcx = t355;

    // 0x180608c64: and cl, byte ptr [rbp - 0x60]
    rcx = t355;

    // 0x180608c67: and cl, byte ptr [rbp - 0x58]
    rcx = t355;

    // 0x180608c6d: mov r15, rsi
    r15 = v18418;

    // 0x180608c81: mov rdi, r8
    rdi = v18273;

    // 0x180608c8b: mov rcx, rdi
    rcx = v18773;

    // 0x180608c92: mov rax, rdi
    rax = v18773;

    // 0x180608caa: mov rcx, rax
    rcx = v18813;

    // 0x180608cb0: sub rcx, r12
    rcx = v18833;

    // 0x180608cca: mov rax, r8
    rax = v18273;

    // 0x180608cd4: mov rcx, r8
    rcx = v18870;

    // 0x180608cdb: mov rsi, r8
    rsi = v18870;

    // 0x180608cef: mov r11, rax
    r11 = v18861;

    // 0x180608cf9: mov rcx, r11
    rcx = v18910;

    // 0x180608d00: mov r14, r11
    r14 = v18910;

    // 0x180608d32: mov r10, rax
    r10 = v18861;

    // 0x180608d3c: mov rcx, r10
    rcx = v18988;

    // 0x180608d43: mov r11, r10
    r11 = v18988;

    // 0x180608d79: mov r10, rax
    r10 = v18861;

    // 0x180608d7c: mov r15, rax
    r15 = v18861;

    // 0x180608d86: mov rcx, r10
    rcx = v19070;

    // 0x180608d8d: mov r11, r10
    r11 = v19070;

    // 0x180608d9e: mov r10, r13
    r10 = v18717;

    // 0x180608db6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17858;

    // 0x180608dba: mov r14, qword ptr [rdx + rcx]
    r14 = v4205;

    // 0x180608dcb: mov r8, r15
    r8 = v19061;

    // 0x180608dce: mov r13, r15
    r13 = v19061;

    // 0x180608dd8: mov rcx, r8
    rcx = v19162;

    // 0x180608ddf: mov r11, r8
    r11 = v19162;

    // 0x180608e01: mov rcx, r11
    rcx = v19222;

    // 0x180608e07: sub rcx, r12
    rcx = v19242;

    // 0x180608e0a: sub rcx, r9
    rcx = v19250;

    // 0x180608e1a: mov r15, qword ptr [rbp - 0x50]
    r15 = v16483;

    // 0x180608e2b: mov rdi, r13
    rdi = v19153;

    // 0x180608e35: mov rcx, rdi
    rcx = v19296;

    // 0x180608e3c: mov r8, rdi
    r8 = v19296;

    // 0x180608e5b: sub r8, r12
    r8 = v19347;

    // 0x180608e5e: sub r8, r9
    r8 = v19355;

    // 0x180608e61: sub r8, rdx
    r8 = v19363;

    // 0x180608e78: add rbx, r12
    rbx = v19389;

    // 0x180608e7b: add rbx, r9
    rbx = v19397;

    // 0x180608e7e: add rbx, rdx
    rbx = v19405;

    // 0x180608e85: add rbx, rcx
    rbx = v19413;

    // 0x180608e8c: mov rdx, r14
    rdx = v19145;

    // 0x180608ec2: mov rsi, rdx
    rsi = v19444;

    // 0x180608ec9: mov rcx, rdx
    rcx = v19444;

    // 0x180608ecc: mov r10, rdx
    r10 = v19444;

    // 0x180608f11: mov r8, r10
    r8 = v19515;

    // 0x180608f20: mov r11, qword ptr [rbp - 0x18]
    r11 = v15350;

    // 0x180608f79: mov r12, r13
    r12 = v19797;

    // 0x180608f7c: mov rax, qword ptr [rbp - 0xe0]
    rax = v15855;

    // 0x180608f83: sub r12, rax
    r12 = t356;

    // 0x180608f8a: add r12, rax
    r12 = v19806;

    // 0x180608f8d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15946;

    // 0x180608f94: mov rdi, qword ptr [rbp - 0x78]
    rdi = v15868;

    // 0x180608f98: sub rdi, rdx
    rdi = t357;

    // 0x180608f9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18044;

    // 0x180608f9f: or rcx, qword ptr [rbp - 0x38]
    rcx = v18233;

    // 0x180608fa3: mov r11, qword ptr [rbp - 0x28]
    r11 = v18744;

    // 0x180608fa7: mov rax, r11
    rax = v19849;

    // 0x180608faa: or rax, qword ptr [rbp - 0x10]
    rax = v19193;

    // 0x180608fae: or rax, rcx
    rax = v19842;

    // 0x180608fb1: mov rbx, rax
    rbx = v19860;

    // 0x180608fb4: or rbx, r15
    rbx = v19278;

    // 0x180608fbf: mov r8, qword ptr [rbp - 0x30]
    r8 = v17079;

    // 0x180608fc3: or rbx, r8
    rbx = v19898;

    // 0x180608fca: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v15907;

    // 0x180608fd1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v15881;

    // 0x180608fdb: or rax, r8
    rax = v19898;

    // 0x180608fe2: add rax, rsi
    rax = v19911;

    // 0x180608fec: add r13, rax
    r13 = v19934;

    // 0x180608fef: mov rax, qword ptr [rbp - 0x48]
    rax = v15894;

    // 0x180608ff3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v16085;

    // 0x180608ffa: sub rax, rsi
    rax = v19962;

    // 0x180608ffd: or rcx, r8
    rcx = v19898;

    // 0x180609004: add rcx, rsi
    rcx = v19964;

    // 0x180609007: add rbx, rdx
    rbx = v19828;

    // 0x18060900a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v16100;

    // 0x180609021: mov rsi, r15
    rsi = v20001;

    // 0x180609040: or r10, rax
    r10 = v20021;

    // 0x18060905b: or r10, rax
    r10 = v20130;

    // 0x180609068: mov rdi, r10
    rdi = v20137;

    // 0x18060906f: sub rdi, rcx
    rdi = v20148;

    // 0x180609076: add rdi, rcx
    rdi = v19985;

    // 0x180609083: mov rax, qword ptr [rbp - 0x90]
    rax = v16129;

    // 0x18060908a: mov rdx, rax
    rdx = v20174;

    // 0x180609094: mov rcx, rdx
    rcx = v20185;

    // 0x18060909b: mov r8, rdx
    r8 = v20185;

    // 0x1806090bd: mov rcx, rax
    rcx = v20234;

    // 0x1806090c4: mov rdx, rax
    rdx = v20234;

    // 0x1806090f2: mov rax, qword ptr [rbp - 0xa8]
    rax = v16100;

    // 0x180609100: mov rdx, rcx
    rdx = v20292;

    // 0x180609133: mov rsi, qword ptr [rbp - 0x20]
    rsi = v19425;

    // 0x180609143: mov rsi, qword ptr [rbp - 0x100]
    rsi = v15227;

    // 0x180609159: mov r12, rsi
    r12 = v20414;

    // 0x18060915c: seta bl
    rbx = t358;

    // 0x180609189: sub r9, rdi
    r9 = v20520;

    // 0x180609191: mov rax, qword ptr [rbp - 0xd8]
    rax = v16627;

    // 0x180609198: sub rax, rdi
    rax = v20536;

    // 0x18060919b: add rdi, r9
    rdi = v20532;

    // 0x18060919e: sub rax, r9
    rax = v20538;

    // 0x1806091a1: mov r14, qword ptr [rbp - 0x50]
    r14 = v19278;

    // 0x1806091a9: add rax, rdi
    rax = v20546;

    // 0x1806091b3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v19515;

    // 0x1806091b7: mov rax, rsi
    rax = v20587;

    // 0x1806091ba: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15933;

    // 0x1806091c1: sub rax, rcx
    rax = t359;

    // 0x1806091c4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v15742;

    // 0x1806091c8: imul rax, rdi
    rax = v20593;

    // 0x1806091cc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v17030;

    // 0x1806091d3: sub rdx, rcx
    rdx = t360;

    // 0x1806091d6: sub rdx, rax
    rdx = t361;

    // 0x1806091d9: imul rdx, qword ptr [rbp - 0x70]
    rdx = v20617;

    // 0x1806091de: add rdx, rax
    rdx = t362;

    // 0x1806091e1: add rcx, rdx
    rcx = t363;

    // 0x1806091e4: neg rdx
    rdx = t364;

    // 0x1806091ec: add rdx, rcx
    rdx = v20637;

    // 0x1806091f7: mov rax, qword ptr [rbp - 0xa0]
    rax = v15946;

    // 0x1806091fe: mov rcx, rsi
    rcx = v20587;

    // 0x180609201: sub rcx, rax
    rcx = t365;

    // 0x180609208: add rcx, rax
    rcx = v20676;

    // 0x18060921d: imul rsi, rdi
    rsi = v20711;

    // 0x18060922e: mov r9, qword ptr [rbp - 0x40]
    r9 = v18044;

    // 0x180609236: or r9, qword ptr [rbp - 0x30]
    r9 = v17079;

    // 0x18060923a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v15346;

    // 0x180609241: mov rdx, qword ptr [rbp - 0x88]
    rdx = v15959;

    // 0x180609248: sub rcx, rdx
    rcx = v20740;

    // 0x18060924f: add r9, rdx
    r9 = v20742;

    // 0x18060925c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v15842;

    // 0x180609266: mov r13, qword ptr [rbp - 0x38]
    r13 = v18233;

    // 0x18060927b: sub r11, rdx
    r11 = v20766;

    // 0x18060928f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18744;

    // 0x180609297: or rdi, r13
    rdi = v20776;

    // 0x1806092ac: mov r13, qword ptr [rbp - 0xb8]
    r13 = v16363;

    // 0x1806092b3: sub r13, r9
    r13 = v20841;

    // 0x1806092b6: add r13, qword ptr [rbp - 0xb0]
    r13 = v16977;

    // 0x1806092bd: sub r10, r9
    r10 = v20833;

    // 0x1806092c4: add r9, r10
    r9 = v20867;

    // 0x1806092c7: sub r13, r10
    r13 = v20851;

    // 0x1806092ca: sub r8, r9
    r8 = v20837;

    // 0x1806092cd: mov r10, qword ptr [rbp - 0x10]
    r10 = v19193;

    // 0x1806092d5: add r9, r8
    r9 = v20897;

    // 0x1806092d8: sub r13, r8
    r13 = v20879;

    // 0x1806092df: add r13, r9
    r13 = v20901;

    // 0x1806092ee: sub r11, rbx
    r11 = v20940;

    // 0x1806092fe: add rbx, rdx
    rbx = v20778;

    // 0x18060930b: add rdx, rbx
    rdx = v20974;

    // 0x180609312: add rdx, r8
    rdx = v20976;

    // 0x180609337: or rdi, r10
    rdi = v20895;

    // 0x18060933a: sub rsi, rax
    rsi = v20713;

    // 0x180609344: sub rsi, r15
    rsi = v21038;

    // 0x180609358: add rax, qword ptr [rbp - 0x118]
    rax = v15823;

    // 0x18060935f: add rax, r15
    rax = v21080;

    // 0x180609362: add rax, rcx
    rax = v21088;

    // 0x18060937d: pop rbp
    rbp = v14600;

    // 0x1803bc487: mov rsp, r12
    rsp = v20460;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v19820;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v19993;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19954;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20568;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14552;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14430;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14609;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20657;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14801;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14444;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20692;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14454;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20921;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14600;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14548;

    // 0x1801247b9: mov rax, rcx
    rax = v21162;

    // 0x1801247c6: mov r11, rcx
    r11 = v21162;

    // 0x1801247cd: mov rsi, r11
    rsi = v21292;

    // 0x1801247d4: mov rcx, r11
    rcx = v21292;

    // 0x1801248dd: pop rbx
    rbx = v21182;

    // 0x1801248de: pop rbp
    rbp = v21204;

    // 0x1801248df: pop rdi
    rdi = v21148;

    // 0x1801248e0: pop rsi
    rsi = v21190;

    // 0x1801248e1: pop r14
    r14 = v21174;

    // 0x180390143: pop rax
    rax = v21329;

    // 0x18039025e: pop rbx
    rbx = v21337;

    // 0x18039025f: pop rax
    rax = v21417;

    // 0x1803901b4: pop rax
    rax = v21544;

    // 0x180bdb42d: mov rax, qword ptr [r12]
    rax = v21971;

    // 0x18174a5f6: mov rbp, rsp
    rbp = v22103;

    // 0x18174a5f9: sub rsp, 0x128
    rsp = 0x7fff001fed08;

    // 0x18174a600: mov rdi, qword ptr [r12 + 0x170]
    rdi = v21705;

    // 0x18174a60f: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v22064;

    // 0x18174a64f: mov r10, qword ptr [r12 + 0x178]
    r10 = v21340;

    // 0x18174a65e: sub rcx, r10
    rcx = t366;

    // 0x18174a661: sub rcx, r11
    rcx = t367;

    // 0x18174a66e: add rsi, rcx
    rsi = t368;

    // 0x18174a671: imul rsi, rax
    rsi = v22220;

    // 0x18174a683: mov r9, rdx
    r9 = v22232;

    // 0x18174a686: xor r9, r8
    r9 = v22234;

    // 0x18174a68d: mov rcx, r9
    rcx = v22245;

    // 0x18174a694: mov rdi, r9
    rdi = v22245;

    // 0x18174a69e: add r11, r10
    r11 = t369;

    // 0x18174a6a1: mov rbx, r10
    rbx = v22198;

    // 0x18174a6a8: add r11, rsi
    r11 = t370;

    // 0x18174a6c0: mov r9, rdx
    r9 = v22232;

    // 0x18174a6c3: xor r9, r8
    r9 = v22325;

    // 0x18174a6ca: mov rcx, r9
    rcx = v22336;

    // 0x18174a6d1: mov rsi, r9
    rsi = v22336;

    // 0x18174a6d8: shr rsi, cl
    rsi = v22351;

    // 0x18174a6db: mov r13, qword ptr [r12 + 8]
    r13 = v21343;

    // 0x18174a6f4: mov r9, r13
    r9 = v22365;

    // 0x18174a6f7: xor r9, rdi
    r9 = t371;

    // 0x18174a6fa: imul r9, rdi
    r9 = t372;

    // 0x18174a6fe: mov rcx, r9
    rcx = v22396;

    // 0x18174a701: shr rcx, 0x3c
    rcx = t373;

    // 0x18174a705: mov r8, r9
    r8 = v22396;

    // 0x18174a708: shr r8, 0x20
    r8 = t374;

    // 0x18174a70c: shr r8, cl
    r8 = t375;

    // 0x18174a71c: mov r14, rcx
    r14 = v22427;

    // 0x18174a726: xor r8, r9
    r8 = t376;

    // 0x18174a729: imul r8, rdi
    r8 = t377;

    // 0x18174a737: mov r9, r13
    r9 = v22365;

    // 0x18174a73a: xor r9, rsi
    r9 = t378;

    // 0x18174a73d: imul r9, rsi
    r9 = t379;

    // 0x18174a741: mov rcx, r9
    rcx = v22469;

    // 0x18174a744: shr rcx, 0x3c
    rcx = t380;

    // 0x18174a748: mov rdi, r9
    rdi = v22469;

    // 0x18174a74b: shr rdi, 0x20
    rdi = t381;

    // 0x18174a74f: shr rdi, cl
    rdi = t382;

    // 0x18174a752: xor rdi, r9
    rdi = t383;

    // 0x18174a755: imul rdi, rsi
    rdi = t384;

    // 0x18174a759: xor r8, rdi
    r8 = t385;

    // 0x18174a766: mov r11, r13
    r11 = v22365;

    // 0x18174a769: xor r11, r10
    r11 = t386;

    // 0x18174a76c: imul r11, r10
    r11 = t387;

    // 0x18174a770: mov rcx, r11
    rcx = v22527;

    // 0x18174a773: shr rcx, 0x3c
    rcx = t388;

    // 0x18174a777: mov r9, r11
    r9 = v22527;

    // 0x18174a77a: shr r9, 0x20
    r9 = t389;

    // 0x18174a77e: shr r9, cl
    r9 = t390;

    // 0x18174a78b: add rsi, r8
    rsi = t391;

    // 0x18174a78e: xor r9, r11
    r9 = t392;

    // 0x18174a791: imul r9, r10
    r9 = t393;

    // 0x18174a795: xor r9, rdi
    r9 = t394;

    // 0x18174a7a2: mov r10, r13
    r10 = v22365;

    // 0x18174a7a5: xor r10, r8
    r10 = t395;

    // 0x18174a7a8: imul r10, r8
    r10 = t396;

    // 0x18174a7ac: mov rcx, r10
    rcx = v22595;

    // 0x18174a7af: shr rcx, 0x3c
    rcx = t397;

    // 0x18174a7b3: mov r11, r10
    r11 = v22595;

    // 0x18174a7b6: shr r11, 0x20
    r11 = t398;

    // 0x18174a7ba: shr r11, cl
    r11 = t399;

    // 0x18174a7c7: xor rcx, r9
    rcx = t400;

    // 0x18174a7ca: xor r11, r10
    r11 = t401;

    // 0x18174a7cd: imul r11, r8
    r11 = t402;

    // 0x18174a7db: sub r8, rbx
    r8 = t403;

    // 0x18174a7de: mov r9, qword ptr [r12 + 0x38]
    r9 = v21154;

    // 0x18174a7e3: add r9, r8
    r9 = t404;

    // 0x18174a80a: add r8, qword ptr [r12 + 0x120]
    r8 = t405;

    // 0x18174a819: xor r11, rdi
    r11 = t406;

    // 0x18174a826: xor r8, r11
    r8 = t407;

    // 0x18174a82b: or r8, rcx
    r8 = t408;

    // 0x18174a82e: sete bl
    rbx = t409;

    // 0x18174a83b: mov r9, r13
    r9 = v22365;

    // 0x18174a83e: xor r9, r8
    r9 = t410;

    // 0x18174a841: imul r9, r8
    r9 = t411;

    // 0x18174a845: mov rcx, r9
    rcx = v22762;

    // 0x18174a848: shr rcx, 0x3c
    rcx = t412;

    // 0x18174a84c: mov r10, r9
    r10 = v22762;

    // 0x18174a84f: shr r10, 0x20
    r10 = t413;

    // 0x18174a853: shr r10, cl
    r10 = t414;

    // 0x18174a856: xor r10, r9
    r10 = t415;

    // 0x18174a859: imul r10, r8
    r10 = t416;

    // 0x18174a85d: xor r10, rdi
    r10 = t417;

    // 0x18174a872: sete cl
    rcx = t418;

    // 0x18174a875: and ecx, ebx
    rcx = t419;

    // 0x18174a877: mov r14, rcx
    r14 = v22824;

    // 0x18174a88b: mov r9, rdx
    r9 = v22232;

    // 0x18174a88e: xor r9, rdi
    r9 = v22844;

    // 0x18174a895: mov rcx, r9
    rcx = v22855;

    // 0x18174a89c: mov r8, r9
    r8 = v22855;

    // 0x18174a8a3: shr r8, cl
    r8 = v22870;

    // 0x18174a8b0: mov r11, rdx
    r11 = v22232;

    // 0x18174a8b3: xor r11, r10
    r11 = v22884;

    // 0x18174a8ba: mov rcx, r11
    rcx = v22895;

    // 0x18174a8c1: mov rbx, r11
    rbx = v22895;

    // 0x18174a8d9: imul rsi, r14
    rsi = t420;

    // 0x18174a8f0: sub rdi, rsi
    rdi = t421;

    // 0x18174a8f3: imul rdi, rcx
    rdi = v22972;

    // 0x18174a91d: mov r11, rdx
    r11 = v22232;

    // 0x18174a920: xor r11, r10
    r11 = v23020;

    // 0x18174a927: mov rcx, r11
    rcx = v23031;

    // 0x18174a92e: mov rbx, r11
    rbx = v23031;

    // 0x18174a95d: or rcx, r9
    rcx = v23000;

    // 0x18174a96e: mov r11, rdx
    r11 = v22232;

    // 0x18174a971: xor r11, r10
    r11 = v23116;

    // 0x18174a978: mov rcx, r11
    rcx = v23127;

    // 0x18174a97f: mov r14, r11
    r14 = v23127;

    // 0x18174a9ba: mov r10, r9
    r10 = v23220;

    // 0x18174a9c7: xor rdx, r9
    rdx = v23224;

    // 0x18174a9ce: mov rcx, rdx
    rcx = v23233;

    // 0x18174a9d5: mov r14, rdx
    r14 = v23233;

    // 0x18174a9e5: mov r11, r10
    r11 = v23264;

    // 0x18174a9fd: add rdi, rsi
    rdi = t422;

    // 0x18174aa00: mov rdx, r14
    rdx = v23295;

    // 0x18174aa03: sub rdx, rdi
    rdx = t423;

    // 0x18174aa10: mov r9, r13
    r9 = v22365;

    // 0x18174aa13: xor r9, r8
    r9 = t424;

    // 0x18174aa16: imul r9, r8
    r9 = t425;

    // 0x18174aa1a: mov rcx, r9
    rcx = v23342;

    // 0x18174aa1d: shr rcx, 0x3c
    rcx = t426;

    // 0x18174aa21: mov rsi, r9
    rsi = v23342;

    // 0x18174aa24: shr rsi, 0x20
    rsi = t427;

    // 0x18174aa28: shr rsi, cl
    rsi = t428;

    // 0x18174aa35: add rbx, rdx
    rbx = t429;

    // 0x18174aa38: xor rsi, r9
    rsi = t430;

    // 0x18174aa3b: imul rsi, r8
    rsi = t431;

    // 0x18174aa49: mov r9, r13
    r9 = v22365;

    // 0x18174aa4c: xor r9, r8
    r9 = t432;

    // 0x18174aa4f: imul r9, r8
    r9 = t433;

    // 0x18174aa53: mov rcx, r9
    rcx = v23403;

    // 0x18174aa56: shr rcx, 0x3c
    rcx = t434;

    // 0x18174aa5a: mov rdx, r9
    rdx = v23403;

    // 0x18174aa5d: shr rdx, 0x20
    rdx = t435;

    // 0x18174aa61: shr rdx, cl
    rdx = t436;

    // 0x18174aa64: xor rdx, r9
    rdx = t437;

    // 0x18174aa67: imul rdx, r8
    rdx = t438;

    // 0x18174aa6b: xor rsi, rdx
    rsi = t439;

    // 0x18174aa78: mov r9, r13
    r9 = v22365;

    // 0x18174aa7b: xor r9, r8
    r9 = t440;

    // 0x18174aa7e: imul r9, r8
    r9 = t441;

    // 0x18174aa82: mov rcx, r9
    rcx = v23461;

    // 0x18174aa85: shr rcx, 0x3c
    rcx = t442;

    // 0x18174aa89: mov r10, r9
    r10 = v23461;

    // 0x18174aa8c: shr r10, 0x20
    r10 = t443;

    // 0x18174aa90: shr r10, cl
    r10 = t444;

    // 0x18174aa9d: xor rcx, rsi
    rcx = t445;

    // 0x18174aaa0: xor r10, r9
    r10 = t446;

    // 0x18174aaa3: imul r10, r8
    r10 = t447;

    // 0x18174aaa7: xor r10, rdx
    r10 = t448;

    // 0x18174aab4: xor rsi, r10
    rsi = t449;

    // 0x18174aab7: or rsi, rcx
    rsi = t450;

    // 0x18174aac4: mov r9, r13
    r9 = v22365;

    // 0x18174aacb: xor r9, r8
    r9 = t451;

    // 0x18174aace: imul r9, r8
    r9 = t452;

    // 0x18174aad2: mov rcx, r9
    rcx = v23555;

    // 0x18174aad5: shr rcx, 0x3c
    rcx = t453;

    // 0x18174aad9: mov r10, r9
    r10 = v23555;

    // 0x18174aadc: shr r10, 0x20
    r10 = t454;

    // 0x18174aae0: shr r10, cl
    r10 = t455;

    // 0x18174aae3: xor r10, r9
    r10 = t456;

    // 0x18174aae6: imul r10, r8
    r10 = t457;

    // 0x18174aaea: xor r10, rdx
    r10 = t458;

    // 0x18174aaf7: xor rcx, r10
    rcx = t459;

    // 0x18174aafa: imul rbx, r11
    rbx = v23373;

    // 0x18174ab01: or rcx, rsi
    rcx = t460;

    // 0x18174ab04: sete r8b
    r8 = t461;

    // 0x18174ab08: mov r10, r8
    r10 = v23629;

    // 0x18174ab15: mov r8, r13
    r8 = v22365;

    // 0x18174ab18: xor r8, rsi
    r8 = t462;

    // 0x18174ab1b: imul r8, rsi
    r8 = t463;

    // 0x18174ab1f: mov rcx, r8
    rcx = v23644;

    // 0x18174ab22: shr rcx, 0x3c
    rcx = t464;

    // 0x18174ab26: mov r9, r8
    r9 = v23644;

    // 0x18174ab29: shr r9, 0x20
    r9 = t465;

    // 0x18174ab2d: shr r9, cl
    r9 = t466;

    // 0x18174ab30: and r10d, eax
    r10 = t467;

    // 0x18174ab37: xor r9, r8
    r9 = t468;

    // 0x18174ab3a: imul r9, rsi
    r9 = t469;

    // 0x18174ab3e: xor r9, rdx
    r9 = t470;

    // 0x18174ab41: add rbx, rdi
    rbx = t471;

    // 0x18174ab44: sub r9, rbx
    r9 = t472;

    // 0x18174ab51: add rax, r9
    rax = t473;

    // 0x18174ab54: imul rax, r10
    rax = t474;

    // 0x18174ab58: mov r14, rax
    r14 = v23736;

    // 0x18174ab85: seta r10b
    r10 = t475;

    // 0x18174ab89: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v22049;

    // 0x18174ab9b: mov rax, rcx
    rax = v23795;

    // 0x18174ab9e: mov r9, rcx
    r9 = v23795;

    // 0x18174aba8: mov rcx, rax
    rcx = v23810;

    // 0x18174abaf: mov rdx, rax
    rdx = v23810;

    // 0x18174abc6: mov r8, r9
    r8 = v23801;

    // 0x18174abc9: mov r11, r9
    r11 = v23801;

    // 0x18174abd3: mov rcx, r8
    rcx = v23859;

    // 0x18174abda: mov rax, r8
    rax = v23859;

    // 0x18174abeb: imul rax, rdi
    rax = 0xaa4cd0fbaa92c4a0;

    // 0x18174abf5: lea r15, [rbx + r14]
    r15 = t476;

    // 0x18174abf9: mov r13, r14
    r13 = v23740;

    // 0x18174ac12: sub rsi, r15
    rsi = t477;

    // 0x18174ac20: mov r12, rsi
    r12 = v23972;

    // 0x18174ac4d: mov rdi, r9
    rdi = v23801;

    // 0x18174ac57: mov rcx, rdi
    rcx = v24036;

    // 0x18174ac5e: mov r8, rdi
    r8 = v24036;

    // 0x18174ac9b: mov rdi, r9
    rdi = v23801;

    // 0x18174aca1: imul rdi, rsi
    rdi = 0xd21da6fced9ae72c;

    // 0x18174aca5: mov rcx, rdi
    rcx = v24132;

    // 0x18174acac: mov r8, rdi
    r8 = v24132;

    // 0x18174acc0: xor r8, rax
    r8 = 0x93a5f4130e9aca57;

    // 0x18174acd3: setne r14b
    r14 = 0x1;

    // 0x18174ace4: and r9d, ecx
    r9 = 0x0;

    // 0x18174aceb: movabs rdx, 0xad32669b95a5cb37
    rdx = 0xad32669b95a5cb37;

    // 0x18174acf5: mov rsi, r11
    rsi = v23850;

    // 0x18174acfb: imul rsi, rdx
    rsi = 0xfe58f430876439ac;

    // 0x18174acff: mov rcx, rsi
    rcx = v24240;

    // 0x18174ad02: shr rcx, 0x3c
    rcx = 0xf;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t485;
    *(uint8_t*)0x7fff001fee7e = t486;
    *(uint8_t*)0x7fff001fee7d = t487;
    *(uint8_t*)0x7fff001fee7c = t488;
    *(uint8_t*)0x7fff001fee7b = t489;
    *(uint8_t*)0x7fff001fee7a = t490;
    *(uint8_t*)0x7fff001fee79 = t491;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t499;
    *(uint8_t*)0x7fff001feebe = t500;
    *(uint8_t*)0x7fff001feebd = t501;
    *(uint8_t*)0x7fff001feebc = t502;
    *(uint8_t*)0x7fff001feebb = t503;
    *(uint8_t*)0x7fff001feeba = t504;
    *(uint8_t*)0x7fff001feeb9 = t505;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t506;
    *(uint8_t*)0x7fff001feec6 = t507;
    *(uint8_t*)0x7fff001feec5 = t508;
    *(uint8_t*)0x7fff001feec4 = t509;
    *(uint8_t*)0x7fff001feec3 = t510;
    *(uint8_t*)0x7fff001feec2 = t511;
    *(uint8_t*)0x7fff001feec1 = t512;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t513;
    *(uint8_t*)0x7fff001feee6 = t514;
    *(uint8_t*)0x7fff001feee5 = t515;
    *(uint8_t*)0x7fff001feee4 = t516;
    *(uint8_t*)0x7fff001feee3 = t517;
    *(uint8_t*)0x7fff001feee2 = t518;
    *(uint8_t*)0x7fff001feee1 = t519;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t520;
    *(uint8_t*)0x7fff001feefe = t521;
    *(uint8_t*)0x7fff001feefd = t522;
    *(uint8_t*)0x7fff001feefc = t523;
    *(uint8_t*)0x7fff001feefb = t524;
    *(uint8_t*)0x7fff001feefa = t525;
    *(uint8_t*)0x7fff001feef9 = t526;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t527;
    *(uint8_t*)0x7fff001fef0e = t528;
    *(uint8_t*)0x7fff001fef0d = t529;
    *(uint8_t*)0x7fff001fef0c = t530;
    *(uint8_t*)0x7fff001fef0b = t531;
    *(uint8_t*)0x7fff001fef0a = t532;
    *(uint8_t*)0x7fff001fef09 = t533;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t534;
    *(uint8_t*)0x7fff001fef36 = t535;
    *(uint8_t*)0x7fff001fef35 = t536;
    *(uint8_t*)0x7fff001fef34 = t537;
    *(uint8_t*)0x7fff001fef33 = t538;
    *(uint8_t*)0x7fff001fef32 = t539;
    *(uint8_t*)0x7fff001fef31 = t540;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t548;
    *(uint8_t*)0x7fff001fef7e = t549;
    *(uint8_t*)0x7fff001fef7d = t550;
    *(uint8_t*)0x7fff001fef7c = t551;
    *(uint8_t*)0x7fff001fef7b = t552;
    *(uint8_t*)0x7fff001fef7a = t553;
    *(uint8_t*)0x7fff001fef79 = t554;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t555;
    *(uint8_t*)0x7fff001fefbe = t556;
    *(uint8_t*)0x7fff001fefbd = t557;
    *(uint8_t*)0x7fff001fefbc = t558;
    *(uint8_t*)0x7fff001fefbb = t559;
    *(uint8_t*)0x7fff001fefba = t560;
    *(uint8_t*)0x7fff001fefb9 = t561;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c939e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d46599: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d465aa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815a149b: push rbp
    *(uint8_t*)0x7fff001fee37 = t555;
    *(uint8_t*)0x7fff001fee36 = t556;
    *(uint8_t*)0x7fff001fee35 = t557;
    *(uint8_t*)0x7fff001fee34 = t558;
    *(uint8_t*)0x7fff001fee33 = t559;
    *(uint8_t*)0x7fff001fee32 = t560;
    *(uint8_t*)0x7fff001fee31 = t561;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815a14ba: cmp r13, rax
    *(bytes<0>*)<sym> = 0xab9115bd2d9a94b5;

    // 0x1815a14c0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2811;

    // 0x1815a14d3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1dc775046d84b271;

    // 0x1815a14d9: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2841;

    // 0x1815a14ec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x105fe611ec4b04fe;

    // 0x1815a14f2: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2871;

    // 0x1815a150d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1dc775046d84b272;

    // 0x1815a1516: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2903;

    // 0x1815a1529: cmp r13, rax
    *(bytes<0>*)<sym> = 0xab9115bd2d9a94b6;

    // 0x1815a1532: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2935;

    // 0x1815a154b: lea ecx, [r10 + rdx]
    *(bytes<0>*)<sym> = t562;

    // 0x1815a1554: and ecx, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1815a155d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t564;
    *(uint8_t*)0x7fff001fee16 = t565;
    *(uint8_t*)0x7fff001fee15 = t566;
    *(uint8_t*)0x7fff001fee14 = t567;
    *(uint8_t*)0x7fff001fee13 = t568;
    *(uint8_t*)0x7fff001fee12 = t569;
    *(uint8_t*)0x7fff001fee11 = t570;
    *(uint64_t*)0x7fff001fee10 = v2976;

    // 0x1815a1563: cmp ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1815a1569: lea edx, [rdi + r8]
    *(bytes<0>*)<sym> = t572;

    // 0x1815a157e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t573;
    *(uint8_t*)0x7fff001fedbe = t574;
    *(uint8_t*)0x7fff001fedbd = t575;
    *(uint8_t*)0x7fff001fedbc = t576;
    *(uint8_t*)0x7fff001fedbb = t577;
    *(uint8_t*)0x7fff001fedba = t578;
    *(uint8_t*)0x7fff001fedb9 = t579;
    *(uint64_t*)0x7fff001fedb8 = v3032;

    // 0x1815a1585: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t580;

    // 0x1815a158f: and r9d, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1815a15b5: add r9d, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1815a15cd: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t583;
    *(uint8_t*)0x7fff001fed66 = t584;
    *(uint8_t*)0x7fff001fed65 = t585;
    *(uint8_t*)0x7fff001fed64 = t586;
    *(uint8_t*)0x7fff001fed63 = t587;
    *(uint8_t*)0x7fff001fed62 = t588;
    *(uint8_t*)0x7fff001fed61 = t589;
    *(uint64_t*)0x7fff001fed60 = v2884;

    // 0x1815a15d7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v3154;

    // 0x1815a166e: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t597;
    *(uint8_t*)0x7fff001fed5e = t598;
    *(uint8_t*)0x7fff001fed5d = t599;
    *(uint8_t*)0x7fff001fed5c = t600;
    *(uint8_t*)0x7fff001fed5b = t601;
    *(uint8_t*)0x7fff001fed5a = t602;
    *(uint8_t*)0x7fff001fed59 = t603;
    *(uint64_t*)0x7fff001fed58 = v3276;

    // 0x1815a1697: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t604;
    *(uint8_t*)0x7fff001fee0e = t605;
    *(uint8_t*)0x7fff001fee0d = t606;
    *(uint8_t*)0x7fff001fee0c = t607;
    *(uint8_t*)0x7fff001fee0b = t608;
    *(uint8_t*)0x7fff001fee0a = t609;
    *(uint8_t*)0x7fff001fee09 = t610;
    *(uint64_t*)0x7fff001fee08 = v3268;

    // 0x1815a16fe: cmp r15, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x1815a1709: and ecx, edx
    *(bytes<0>*)<sym> = t612;

    // 0x1815a170e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t613;
    *(uint8_t*)0x7fff001fed4e = t614;
    *(uint8_t*)0x7fff001fed4d = t615;
    *(uint8_t*)0x7fff001fed4c = t616;
    *(uint8_t*)0x7fff001fed4b = t617;
    *(uint8_t*)0x7fff001fed4a = t618;
    *(uint8_t*)0x7fff001fed49 = t619;
    *(uint64_t*)0x7fff001fed48 = v3536;

    // 0x1815a1723: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1815a172f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t620;
    *(uint8_t*)0x7fff001fec7e = t621;
    *(uint8_t*)0x7fff001fec7d = t622;
    *(uint8_t*)0x7fff001fec7c = t623;
    *(uint8_t*)0x7fff001fec7b = t624;
    *(uint8_t*)0x7fff001fec7a = t625;
    *(uint8_t*)0x7fff001fec79 = t626;
    *(uint64_t*)0x7fff001fec78 = v3573;

    // 0x1815a173a: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3592;

    // 0x1815a1746: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t627;
    *(uint8_t*)0x7fff001fecf6 = t628;
    *(uint8_t*)0x7fff001fecf5 = t629;
    *(uint8_t*)0x7fff001fecf4 = t630;
    *(uint8_t*)0x7fff001fecf3 = t631;
    *(uint8_t*)0x7fff001fecf2 = t632;
    *(uint8_t*)0x7fff001fecf1 = t633;
    *(uint64_t*)0x7fff001fecf0 = v3605;

    // 0x1815a1755: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t634;
    *(uint8_t*)0x7fff001fecc6 = t635;
    *(uint8_t*)0x7fff001fecc5 = t636;
    *(uint8_t*)0x7fff001fecc4 = t637;
    *(uint8_t*)0x7fff001fecc3 = t638;
    *(uint8_t*)0x7fff001fecc2 = t639;
    *(uint8_t*)0x7fff001fecc1 = t640;
    *(uint64_t*)0x7fff001fecc0 = v3618;

    // 0x1815a1764: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t641;
    *(uint8_t*)0x7fff001fecde = t642;
    *(uint8_t*)0x7fff001fecdd = t643;
    *(uint8_t*)0x7fff001fecdc = t644;
    *(uint8_t*)0x7fff001fecdb = t645;
    *(uint8_t*)0x7fff001fecda = t646;
    *(uint8_t*)0x7fff001fecd9 = t647;
    *(uint64_t*)0x7fff001fecd8 = v3631;

    // 0x1815a177b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t648;
    *(uint8_t*)0x7fff001fecae = t649;
    *(uint8_t*)0x7fff001fecad = t650;
    *(uint8_t*)0x7fff001fecac = t651;
    *(uint8_t*)0x7fff001fecab = t652;
    *(uint8_t*)0x7fff001fecaa = t653;
    *(uint8_t*)0x7fff001feca9 = t654;
    *(uint64_t*)0x7fff001feca8 = v3646;

    // 0x1815a178a: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3659;

    // 0x1815a17a1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t655;
    *(uint8_t*)0x7fff001fee26 = t656;
    *(uint8_t*)0x7fff001fee25 = t657;
    *(uint8_t*)0x7fff001fee24 = t658;
    *(uint8_t*)0x7fff001fee23 = t659;
    *(uint8_t*)0x7fff001fee22 = t660;
    *(uint8_t*)0x7fff001fee21 = t661;
    *(uint64_t*)0x7fff001fee20 = v3674;

    // 0x1815a17ad: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3687;

    // 0x1815a17bc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3700;

    // 0x1815a17cb: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3713;

    // 0x1815a17da: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3726;

    // 0x1815a17e9: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3739;

    // 0x1815a17f8: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3752;

    // 0x1815a1804: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t662;
    *(uint8_t*)0x7fff001fedd6 = t663;
    *(uint8_t*)0x7fff001fedd5 = t664;
    *(uint8_t*)0x7fff001fedd4 = t665;
    *(uint8_t*)0x7fff001fedd3 = t666;
    *(uint8_t*)0x7fff001fedd2 = t667;
    *(uint8_t*)0x7fff001fedd1 = t668;
    *(uint64_t*)0x7fff001fedd0 = v3765;

    // 0x1815a1861: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t669;
    *(uint8_t*)0x7fff001fee1e = t670;
    *(uint8_t*)0x7fff001fee1d = t671;
    *(uint8_t*)0x7fff001fee1c = t672;
    *(uint8_t*)0x7fff001fee1b = t673;
    *(uint8_t*)0x7fff001fee1a = t674;
    *(uint8_t*)0x7fff001fee19 = t675;
    *(uint64_t*)0x7fff001fee18 = v3838;

    // 0x1815a186c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t676;
    *(uint8_t*)0x7fff001fedde = t677;
    *(uint8_t*)0x7fff001feddd = t678;
    *(uint8_t*)0x7fff001feddc = t679;
    *(uint8_t*)0x7fff001feddb = t680;
    *(uint8_t*)0x7fff001fedda = t681;
    *(uint8_t*)0x7fff001fedd9 = t682;
    *(uint64_t*)0x7fff001fedd8 = v3861;

    // 0x1815a1879: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t683;
    *(uint8_t*)0x7fff001fedae = t684;
    *(uint8_t*)0x7fff001fedad = t685;
    *(uint8_t*)0x7fff001fedac = t686;
    *(uint8_t*)0x7fff001fedab = t687;
    *(uint8_t*)0x7fff001fedaa = t688;
    *(uint8_t*)0x7fff001feda9 = t689;
    *(uint64_t*)0x7fff001feda8 = v3672;

    // 0x1815a1887: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t690;
    *(uint8_t*)0x7fff001fedee = t691;
    *(uint8_t*)0x7fff001feded = t692;
    *(uint8_t*)0x7fff001fedec = t693;
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint64_t*)0x7fff001fede8 = v3907;

    // 0x1815a188f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t697;
    *(uint8_t*)0x7fff001fedfe = t698;
    *(uint8_t*)0x7fff001fedfd = t699;
    *(uint8_t*)0x7fff001fedfc = t700;
    *(uint8_t*)0x7fff001fedfb = t701;
    *(uint8_t*)0x7fff001fedfa = t702;
    *(uint8_t*)0x7fff001fedf9 = t703;
    *(uint64_t*)0x7fff001fedf8 = v3922;

    // 0x1815a18b6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t704;
    *(uint8_t*)0x7fff001fed76 = t705;
    *(uint8_t*)0x7fff001fed75 = t706;
    *(uint8_t*)0x7fff001fed74 = t707;
    *(uint8_t*)0x7fff001fed73 = t708;
    *(uint8_t*)0x7fff001fed72 = t709;
    *(uint8_t*)0x7fff001fed71 = t710;
    *(uint64_t*)0x7fff001fed70 = v3813;

    // 0x1815a1916: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t711;
    *(uint8_t*)0x7fff001fedc6 = t712;
    *(uint8_t*)0x7fff001fedc5 = t713;
    *(uint8_t*)0x7fff001fedc4 = t714;
    *(uint8_t*)0x7fff001fedc3 = t715;
    *(uint8_t*)0x7fff001fedc2 = t716;
    *(uint8_t*)0x7fff001fedc1 = t717;
    *(uint64_t*)0x7fff001fedc0 = v4086;

    // 0x1815a192f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4125;

    // 0x1815a1939: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4138;

    // 0x1815a1965: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x47;
    *(uint8_t*)0x7fff001fed0e = 0xce;
    *(uint8_t*)0x7fff001fed0d = 0x17;
    *(uint8_t*)0x7fff001fed0c = 0xc4;
    *(uint8_t*)0x7fff001fed0b = 0x96;
    *(uint8_t*)0x7fff001fed0a = 0x77;
    *(uint8_t*)0x7fff001fed09 = 0x73;
    *(uint64_t*)0x7fff001fed08 = v4174;

    // 0x1815a196c: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1815a197d: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v4205;

    // 0x1815a1984: add qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t718;
    *(uint8_t*)0x7fff001fedd6 = t719;
    *(uint8_t*)0x7fff001fedd5 = t720;
    *(uint8_t*)0x7fff001fedd4 = t721;
    *(uint8_t*)0x7fff001fedd3 = t722;
    *(uint8_t*)0x7fff001fedd2 = t723;
    *(uint8_t*)0x7fff001fedd1 = t724;
    *(uint64_t*)0x7fff001fedd0 = t129;

    // 0x1815a198b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t725;
    *(uint8_t*)0x7fff001fede6 = t726;
    *(uint8_t*)0x7fff001fede5 = t727;
    *(uint8_t*)0x7fff001fede4 = t728;
    *(uint8_t*)0x7fff001fede3 = t729;
    *(uint8_t*)0x7fff001fede2 = t730;
    *(uint8_t*)0x7fff001fede1 = t731;
    *(uint64_t*)0x7fff001fede0 = v4241;

    // 0x1815a1992: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t732;
    *(uint8_t*)0x7fff001fedf6 = t733;
    *(uint8_t*)0x7fff001fedf5 = t734;
    *(uint8_t*)0x7fff001fedf4 = t735;
    *(uint8_t*)0x7fff001fedf3 = t736;
    *(uint8_t*)0x7fff001fedf2 = t737;
    *(uint8_t*)0x7fff001fedf1 = t738;
    *(uint64_t*)0x7fff001fedf0 = v4260;

    // 0x1815a19b7: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a19c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a19d5: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x51;
    *(uint8_t*)0x7fff001fecbe = 0x44;
    *(uint8_t*)0x7fff001fecbd = 0x48;
    *(uint8_t*)0x7fff001fecbc = 0x88;
    *(uint8_t*)0x7fff001fecbb = 0x8a;
    *(uint8_t*)0x7fff001fecba = 0x80;
    *(uint8_t*)0x7fff001fecb9 = 0xa4;
    *(uint64_t*)0x7fff001fecb8 = v4367;

    // 0x1815a19ea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t739;
    *(uint8_t*)0x7fff001fee26 = t740;
    *(uint8_t*)0x7fff001fee25 = t741;
    *(uint8_t*)0x7fff001fee24 = t742;
    *(uint8_t*)0x7fff001fee23 = t743;
    *(uint8_t*)0x7fff001fee22 = t744;
    *(uint8_t*)0x7fff001fee21 = t745;
    *(uint64_t*)0x7fff001fee20 = v4399;

    // 0x1815a1a07: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x1815a1a0f: and esi, eax
    *(bytes<0>*)<sym> = t747;

    // 0x1815a1a13: cmp esi, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x1815a1a1c: add eax, ebx
    *(bytes<0>*)<sym> = t749;

    // 0x1815a1a2b: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t750;

    // 0x1815a1a34: and r9d, ebx
    *(bytes<0>*)<sym> = t751;

    // 0x1815a1a37: add r9d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t752;

    // 0x1815a1ab7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a1abe: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4670;

    // 0x1815a1b0c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a1b13: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4771;

    // 0x1815a1b21: mov dword ptr [rbp - 0x78], r8d
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1815a1b35: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v4114;

    // 0x1815a1b74: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a1b7b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4899;

    // 0x1815a1b89: mov dword ptr [rbp - 0xb0], r9d
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1815a1c0f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t753;
    *(uint8_t*)0x7fff001fedce = t754;
    *(uint8_t*)0x7fff001fedcd = t755;
    *(uint8_t*)0x7fff001fedcc = t756;
    *(uint8_t*)0x7fff001fedcb = t757;
    *(uint8_t*)0x7fff001fedca = t758;
    *(uint8_t*)0x7fff001fedc9 = t759;
    *(uint64_t*)0x7fff001fedc8 = v5068;

    // 0x1815a1ca2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x977134b69cc3ef4d;

    // 0x1815a1ce4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8c464befa40f08c7;

    // 0x1815a1d28: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4d8386ae47698464;

    // 0x1815a1d60: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x80;
    *(uint8_t*)0x7fff001fece6 = 0xca;
    *(uint8_t*)0x7fff001fece5 = 0xe9;
    *(uint8_t*)0x7fff001fece4 = 0xcf;
    *(uint8_t*)0x7fff001fece3 = 0x8;
    *(uint8_t*)0x7fff001fece2 = 0xfa;
    *(uint8_t*)0x7fff001fece1 = 0x7f;
    *(uint64_t*)0x7fff001fece0 = v5454;

    // 0x1815a1d71: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5483;

    // 0x1815a1d9f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5543;

    // 0x1815a1e1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5693;

    // 0x1815a1e38: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1fbd71f4957633d2;

    // 0x1815a1e41: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5741;

    // 0x1815a1e81: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4bbd43f79c35ffa2;

    // 0x1815a1efa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5b084ac6c7a6dfbe;

    // 0x1815a1f01: mov dword ptr [rbp - 0xac], r8d
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1815a1f37: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t760;
    *(uint8_t*)0x7fff001fed3e = t761;
    *(uint8_t*)0x7fff001fed3d = t762;
    *(uint8_t*)0x7fff001fed3c = t763;
    *(uint8_t*)0x7fff001fed3b = t764;
    *(uint8_t*)0x7fff001fed3a = t765;
    *(uint8_t*)0x7fff001fed39 = t766;
    *(uint64_t*)0x7fff001fed38 = v5685;

    // 0x1815a1f41: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t767;
    *(uint8_t*)0x7fff001fed36 = t768;
    *(uint8_t*)0x7fff001fed35 = t769;
    *(uint8_t*)0x7fff001fed34 = t770;
    *(uint8_t*)0x7fff001fed33 = t771;
    *(uint8_t*)0x7fff001fed32 = t772;
    *(uint8_t*)0x7fff001fed31 = t773;
    *(uint64_t*)0x7fff001fed30 = v5715;

    // 0x1815a1fb6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6175;

    // 0x1815a1fbe: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v6193;

    // 0x1815a1fe9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6239;

    // 0x1815a2001: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb3d3414b0969756;

    // 0x1815a200f: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x1815a2018: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6303;

    // 0x1815a2053: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6358;

    // 0x1815a206b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaff183b44868e5f3;

    // 0x1815a20ab: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff027 = t774;
    *(uint8_t*)0x7fff001ff026 = t775;
    *(uint8_t*)0x7fff001ff025 = t776;
    *(uint8_t*)0x7fff001ff024 = t777;
    *(uint8_t*)0x7fff001ff023 = t778;
    *(uint8_t*)0x7fff001ff022 = t779;
    *(uint8_t*)0x7fff001ff021 = t780;
    *(uint64_t*)0x7fff001ff020 = v6453;

    // 0x1815a20cd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ab4dae344ec5011;

    // 0x1815a20d3: mov dword ptr [rbp - 0x70], ebx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1815a2118: mov word ptr [rcx + r15], r14w
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint16_t*)0x7fff001fec60 = 0x400;

    // 0x1815a2127: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v6592;

    // 0x1815a2178: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t781;
    *(uint8_t*)0x7fff001fee26 = t782;
    *(uint8_t*)0x7fff001fee25 = t783;
    *(uint8_t*)0x7fff001fee24 = t784;
    *(uint8_t*)0x7fff001fee23 = t785;
    *(uint8_t*)0x7fff001fee22 = t786;
    *(uint8_t*)0x7fff001fee21 = t787;
    *(uint64_t*)0x7fff001fee20 = v6693;

    // 0x1815a218a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6718;

    // 0x1815a21ff: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6682;

    // 0x1815a2206: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t788;
    *(uint8_t*)0x7fff001fedd6 = t789;
    *(uint8_t*)0x7fff001fedd5 = t790;
    *(uint8_t*)0x7fff001fedd4 = t791;
    *(uint8_t*)0x7fff001fedd3 = t792;
    *(uint8_t*)0x7fff001fedd2 = t793;
    *(uint8_t*)0x7fff001fedd1 = t794;
    *(uint64_t*)0x7fff001fedd0 = v6881;

    // 0x1815a22dd: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x1815a22e6: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1815a2326: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x180000;

    // 0x1815a232e: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x1815a2342: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3d00000;

    // 0x1815a234f: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xffd00000;

    // 0x1815a235d: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t795;
    *(uint8_t*)0x7fff001fee46 = t796;
    *(uint8_t*)0x7fff001fee45 = t797;
    *(uint8_t*)0x7fff001fee44 = t798;
    *(uint8_t*)0x7fff001fee43 = t799;
    *(uint8_t*)0x7fff001fee42 = t800;
    *(uint8_t*)0x7fff001fee41 = t801;
    *(uint64_t*)0x7fff001fee40 = v7378;

    // 0x1815a2364: mov qword ptr [r15 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t802;
    *(uint8_t*)0x7fff001fee7e = t803;
    *(uint8_t*)0x7fff001fee7d = t804;
    *(uint8_t*)0x7fff001fee7c = t805;
    *(uint8_t*)0x7fff001fee7b = t806;
    *(uint8_t*)0x7fff001fee7a = t807;
    *(uint8_t*)0x7fff001fee79 = t808;
    *(uint64_t*)0x7fff001fee78 = v7391;

    // 0x1815a236b: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t809;
    *(uint8_t*)0x7fff001feebe = t810;
    *(uint8_t*)0x7fff001feebd = t811;
    *(uint8_t*)0x7fff001feebc = t812;
    *(uint8_t*)0x7fff001feebb = t813;
    *(uint8_t*)0x7fff001feeba = t814;
    *(uint8_t*)0x7fff001feeb9 = t815;
    *(uint64_t*)0x7fff001feeb8 = v7066;

    // 0x1815a242c: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t816;
    *(uint8_t*)0x7fff001feec6 = t817;
    *(uint8_t*)0x7fff001feec5 = t818;
    *(uint8_t*)0x7fff001feec4 = t819;
    *(uint8_t*)0x7fff001feec3 = t820;
    *(uint8_t*)0x7fff001feec2 = t821;
    *(uint8_t*)0x7fff001feec1 = t822;
    *(uint64_t*)0x7fff001feec0 = v7695;

    // 0x1815a24c0: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t823;
    *(uint8_t*)0x7fff001fef0e = t824;
    *(uint8_t*)0x7fff001fef0d = t825;
    *(uint8_t*)0x7fff001fef0c = t826;
    *(uint8_t*)0x7fff001fef0b = t827;
    *(uint8_t*)0x7fff001fef0a = t828;
    *(uint8_t*)0x7fff001fef09 = t829;
    *(uint64_t*)0x7fff001fef08 = v7873;

    // 0x1815a24ec: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7924;

    // 0x1815a2512: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t830;
    *(uint8_t*)0x7fff001fef66 = t831;
    *(uint8_t*)0x7fff001fef65 = t832;
    *(uint8_t*)0x7fff001fef64 = t833;
    *(uint8_t*)0x7fff001fef63 = t834;
    *(uint8_t*)0x7fff001fef62 = t835;
    *(uint8_t*)0x7fff001fef61 = t836;
    *(uint64_t*)0x7fff001fef60 = v7958;

    // 0x1815a257d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8066;

    // 0x1815a25a8: mov qword ptr [r13 + 0x148], rcx
    *(uint64_t*)0x7fff001fef88 = v8134;

    // 0x1815a2608: mov qword ptr [r13 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8126;

    // 0x1815a2694: mov qword ptr [r13 + 0x170], r12
    *(uint64_t*)0x7fff001fefb0 = v8185;

    // 0x1815a26c4: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8498;

    // 0x1815a26cb: mov qword ptr [r13 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v8508;

    // 0x1815a26f9: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8556;

    // 0x1815a273d: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8619;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t837;
    *(uint8_t*)0x7fff001feff6 = t838;
    *(uint8_t*)0x7fff001feff5 = t839;
    *(uint8_t*)0x7fff001feff4 = t840;
    *(uint8_t*)0x7fff001feff3 = t841;
    *(uint8_t*)0x7fff001feff2 = t842;
    *(uint8_t*)0x7fff001feff1 = t843;
    *(uint64_t*)0x7fff001feff0 = v8882;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t844;
    *(uint8_t*)0x7fff001fefee = t845;
    *(uint8_t*)0x7fff001fefed = t846;
    *(uint8_t*)0x7fff001fefec = t847;
    *(uint8_t*)0x7fff001fefeb = t848;
    *(uint8_t*)0x7fff001fefea = t849;
    *(uint8_t*)0x7fff001fefe9 = t850;
    *(uint64_t*)0x7fff001fefe8 = v8886;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v8896;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t851;
    *(uint8_t*)0x7fff001fefde = t852;
    *(uint8_t*)0x7fff001fefdd = t853;
    *(uint8_t*)0x7fff001fefdc = t854;
    *(uint8_t*)0x7fff001fefdb = t855;
    *(uint8_t*)0x7fff001fefda = t856;
    *(uint8_t*)0x7fff001fefd9 = t857;
    *(uint64_t*)0x7fff001fefd8 = v8902;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t858;
    *(uint8_t*)0x7fff001fefd6 = t859;
    *(uint8_t*)0x7fff001fefd5 = t860;
    *(uint8_t*)0x7fff001fefd4 = t861;
    *(uint8_t*)0x7fff001fefd3 = t862;
    *(uint8_t*)0x7fff001fefd2 = t863;
    *(uint8_t*)0x7fff001fefd1 = t864;
    *(uint64_t*)0x7fff001fefd0 = v8860;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t865;
    *(uint8_t*)0x7fff001fefce = t866;
    *(uint8_t*)0x7fff001fefcd = t867;
    *(uint8_t*)0x7fff001fefcc = t868;
    *(uint8_t*)0x7fff001fefcb = t869;
    *(uint8_t*)0x7fff001fefca = t870;
    *(uint8_t*)0x7fff001fefc9 = t871;
    *(uint64_t*)0x7fff001fefc8 = v8894;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t872;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x17 = t873;
    *(uint8_t*)0x16 = t874;
    *(uint8_t*)0x15 = t875;
    *(uint8_t*)0x14 = t876;
    *(uint8_t*)0x13 = t877;
    *(uint8_t*)0x12 = t878;
    *(uint8_t*)0x11 = t879;
    *(uint64_t*)0x10 = v9018;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x1f = t880;
    *(uint8_t*)0x1e = t881;
    *(uint8_t*)0x1d = t882;
    *(uint8_t*)0x1c = t883;
    *(uint8_t*)0x1b = t884;
    *(uint8_t*)0x1a = t885;
    *(uint8_t*)0x19 = t886;
    *(uint64_t*)0x18 = v9138;

    // 0x180011888: imul r8d, r14d
    *(bytes<0>*)<sym> = t887;

    // 0x18001188c: xor r9d, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x18001189e: call 0x180291f30
    *(uint64_t*)0x7fff001fef98 = 0x1800118a3;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t889;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t890;
    *(uint8_t*)0x7fff001fee4e = t891;
    *(uint8_t*)0x7fff001fee4d = t892;
    *(uint8_t*)0x7fff001fee4c = t893;
    *(uint8_t*)0x7fff001fee4b = t894;
    *(uint8_t*)0x7fff001fee4a = t895;
    *(uint8_t*)0x7fff001fee49 = t896;
    *(uint64_t*)0x7fff001fee48 = v9240;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t897;
    *(uint8_t*)0x7fff001fee36 = t898;
    *(uint8_t*)0x7fff001fee35 = t899;
    *(uint8_t*)0x7fff001fee34 = t900;
    *(uint8_t*)0x7fff001fee33 = t901;
    *(uint8_t*)0x7fff001fee32 = t902;
    *(uint8_t*)0x7fff001fee31 = t903;
    *(uint64_t*)0x7fff001fee30 = v9196;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v9306;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t904;
    *(uint8_t*)0x7fff001fee7e = t905;
    *(uint8_t*)0x7fff001fee7d = t906;
    *(uint8_t*)0x7fff001fee7c = t907;
    *(uint8_t*)0x7fff001fee7b = t908;
    *(uint8_t*)0x7fff001fee7a = t909;
    *(uint8_t*)0x7fff001fee79 = t910;
    *(uint64_t*)0x7fff001fee78 = v9173;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t911;
    *(uint8_t*)0x7fff001fee2e = t912;
    *(uint8_t*)0x7fff001fee2d = t913;
    *(uint8_t*)0x7fff001fee2c = t914;
    *(uint8_t*)0x7fff001fee2b = t915;
    *(uint8_t*)0x7fff001fee2a = t916;
    *(uint8_t*)0x7fff001fee29 = t917;
    *(uint64_t*)0x7fff001fee28 = v9320;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t918;
    *(uint8_t*)0x7fff001fee26 = t919;
    *(uint8_t*)0x7fff001fee25 = t920;
    *(uint8_t*)0x7fff001fee24 = t921;
    *(uint8_t*)0x7fff001fee23 = t922;
    *(uint8_t*)0x7fff001fee22 = t923;
    *(uint8_t*)0x7fff001fee21 = t924;
    *(uint64_t*)0x7fff001fee20 = v9237;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v9431;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t925;
    *(uint8_t*)0x7fff001feebe = t926;
    *(uint8_t*)0x7fff001feebd = t927;
    *(uint8_t*)0x7fff001feebc = t928;
    *(uint8_t*)0x7fff001feebb = t929;
    *(uint8_t*)0x7fff001feeba = t930;
    *(uint8_t*)0x7fff001feeb9 = t931;
    *(uint64_t*)0x7fff001feeb8 = v9180;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t932;
    *(uint8_t*)0x7fff001feec6 = t933;
    *(uint8_t*)0x7fff001feec5 = t934;
    *(uint8_t*)0x7fff001feec4 = t935;
    *(uint8_t*)0x7fff001feec3 = t936;
    *(uint8_t*)0x7fff001feec2 = t937;
    *(uint8_t*)0x7fff001feec1 = t938;
    *(uint64_t*)0x7fff001feec0 = v9182;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t939;
    *(uint8_t*)0x7fff001feece = t940;
    *(uint8_t*)0x7fff001feecd = t941;
    *(uint8_t*)0x7fff001feecc = t942;
    *(uint8_t*)0x7fff001feecb = t943;
    *(uint8_t*)0x7fff001feeca = t944;
    *(uint8_t*)0x7fff001feec9 = t945;
    *(uint64_t*)0x7fff001feec8 = v9107;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t946;
    *(uint8_t*)0x7fff001feee6 = t947;
    *(uint8_t*)0x7fff001feee5 = t948;
    *(uint8_t*)0x7fff001feee4 = t949;
    *(uint8_t*)0x7fff001feee3 = t950;
    *(uint8_t*)0x7fff001feee2 = t951;
    *(uint8_t*)0x7fff001feee1 = t952;
    *(uint64_t*)0x7fff001feee0 = v9252;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t953;
    *(uint8_t*)0x7fff001feefe = t954;
    *(uint8_t*)0x7fff001feefd = t955;
    *(uint8_t*)0x7fff001feefc = t956;
    *(uint8_t*)0x7fff001feefb = t957;
    *(uint8_t*)0x7fff001feefa = t958;
    *(uint8_t*)0x7fff001feef9 = t959;
    *(uint64_t*)0x7fff001feef8 = v9249;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t960;
    *(uint8_t*)0x7fff001fee36 = t961;
    *(uint8_t*)0x7fff001fee35 = t962;
    *(uint8_t*)0x7fff001fee34 = t963;
    *(uint8_t*)0x7fff001fee33 = t964;
    *(uint8_t*)0x7fff001fee32 = t965;
    *(uint8_t*)0x7fff001fee31 = t966;
    *(uint64_t*)0x7fff001fee30 = v9447;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v9595;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9212;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t967;
    *(uint8_t*)0x7fff001fef36 = t968;
    *(uint8_t*)0x7fff001fef35 = t969;
    *(uint8_t*)0x7fff001fef34 = t970;
    *(uint8_t*)0x7fff001fef33 = t971;
    *(uint8_t*)0x7fff001fef32 = t972;
    *(uint8_t*)0x7fff001fef31 = t973;
    *(uint64_t*)0x7fff001fef30 = v9444;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v9246;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t974;
    *(uint8_t*)0x7fff001fef66 = t975;
    *(uint8_t*)0x7fff001fef65 = t976;
    *(uint8_t*)0x7fff001fef64 = t977;
    *(uint8_t*)0x7fff001fef63 = t978;
    *(uint8_t*)0x7fff001fef62 = t979;
    *(uint8_t*)0x7fff001fef61 = t980;
    *(uint64_t*)0x7fff001fef60 = v9243;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t981;
    *(uint8_t*)0x7fff001fef7e = t982;
    *(uint8_t*)0x7fff001fef7d = t983;
    *(uint8_t*)0x7fff001fef7c = t984;
    *(uint8_t*)0x7fff001fef7b = t985;
    *(uint8_t*)0x7fff001fef7a = t986;
    *(uint8_t*)0x7fff001fef79 = t987;
    *(uint64_t*)0x7fff001fef78 = v8906;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t988;
    *(uint8_t*)0x7fff001fefb6 = t989;
    *(uint8_t*)0x7fff001fefb5 = t990;
    *(uint8_t*)0x7fff001fefb4 = t991;
    *(uint8_t*)0x7fff001fefb3 = t992;
    *(uint8_t*)0x7fff001fefb2 = t993;
    *(uint8_t*)0x7fff001fefb1 = t994;
    *(uint64_t*)0x7fff001fefb0 = v9608;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t995;
    *(uint8_t*)0x7fff001fefbe = t996;
    *(uint8_t*)0x7fff001fefbd = t997;
    *(uint8_t*)0x7fff001fefbc = t998;
    *(uint8_t*)0x7fff001fefbb = t999;
    *(uint8_t*)0x7fff001fefba = t1000;
    *(uint8_t*)0x7fff001fefb9 = t1001;
    *(uint64_t*)0x7fff001fefb8 = v8916;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9198;

    // 0x18039840c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9874;

    // 0x180c56cfe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9907;

    // 0x180c56d0f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9928;

    // 0x180706039: push rbp
    *(uint8_t*)0x7fff001fee37 = t995;
    *(uint8_t*)0x7fff001fee36 = t996;
    *(uint8_t*)0x7fff001fee35 = t997;
    *(uint8_t*)0x7fff001fee34 = t998;
    *(uint8_t*)0x7fff001fee33 = t999;
    *(uint8_t*)0x7fff001fee32 = t1000;
    *(uint8_t*)0x7fff001fee31 = t1001;
    *(uint64_t*)0x7fff001fee30 = v8916;

    // 0x180706048: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9989;

    // 0x180706054: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1002;
    *(uint8_t*)0x7fff001fedee = t1003;
    *(uint8_t*)0x7fff001feded = t1004;
    *(uint8_t*)0x7fff001fedec = t1005;
    *(uint8_t*)0x7fff001fedeb = t1006;
    *(uint8_t*)0x7fff001fedea = t1007;
    *(uint8_t*)0x7fff001fede9 = t1008;
    *(uint64_t*)0x7fff001fede8 = v10002;

    // 0x18070605d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1009;
    *(uint8_t*)0x7fff001fedce = t1010;
    *(uint8_t*)0x7fff001fedcd = t1011;
    *(uint8_t*)0x7fff001fedcc = t1012;
    *(uint8_t*)0x7fff001fedcb = t1013;
    *(uint8_t*)0x7fff001fedca = t1014;
    *(uint8_t*)0x7fff001fedc9 = t1015;
    *(uint64_t*)0x7fff001fedc8 = v10015;

    // 0x180706066: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v10028;

    // 0x180706075: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t1016;
    *(uint8_t*)0x7fff001fee0e = t1017;
    *(uint8_t*)0x7fff001fee0d = t1018;
    *(uint8_t*)0x7fff001fee0c = t1019;
    *(uint8_t*)0x7fff001fee0b = t1020;
    *(uint8_t*)0x7fff001fee0a = t1021;
    *(uint8_t*)0x7fff001fee09 = t1022;
    *(uint64_t*)0x7fff001fee08 = v10041;

    // 0x180706081: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10054;

    // 0x18070609e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf2ff7fa1238aef46;

    // 0x1807060b5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t1023;
    *(uint8_t*)0x7fff001fedf6 = t1024;
    *(uint8_t*)0x7fff001fedf5 = t1025;
    *(uint8_t*)0x7fff001fedf4 = t1026;
    *(uint8_t*)0x7fff001fedf3 = t1027;
    *(uint8_t*)0x7fff001fedf2 = t1028;
    *(uint8_t*)0x7fff001fedf1 = t1029;
    *(uint64_t*)0x7fff001fedf0 = v10101;

    // 0x1807060ce: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t1030;
    *(uint8_t*)0x7fff001fed5e = t1031;
    *(uint8_t*)0x7fff001fed5d = t1032;
    *(uint8_t*)0x7fff001fed5c = t1033;
    *(uint8_t*)0x7fff001fed5b = t1034;
    *(uint8_t*)0x7fff001fed5a = t1035;
    *(uint8_t*)0x7fff001fed59 = t1036;
    *(uint64_t*)0x7fff001fed58 = v10138;

    // 0x1807060dc: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v10095;

    // 0x1807060ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1037;
    *(uint8_t*)0x7fff001fed66 = t1038;
    *(uint8_t*)0x7fff001fed65 = t1039;
    *(uint8_t*)0x7fff001fed64 = t1040;
    *(uint8_t*)0x7fff001fed63 = t1041;
    *(uint8_t*)0x7fff001fed62 = t1042;
    *(uint8_t*)0x7fff001fed61 = t1043;
    *(uint64_t*)0x7fff001fed60 = v10184;

    // 0x1807060fd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1044;
    *(uint8_t*)0x7fff001fed56 = t1045;
    *(uint8_t*)0x7fff001fed55 = t1046;
    *(uint8_t*)0x7fff001fed54 = t1047;
    *(uint8_t*)0x7fff001fed53 = t1048;
    *(uint8_t*)0x7fff001fed52 = t1049;
    *(uint8_t*)0x7fff001fed51 = t1050;
    *(uint64_t*)0x7fff001fed50 = v10197;

    // 0x18070610c: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10210;

    // 0x18070611b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1051;
    *(uint8_t*)0x7fff001fedd6 = t1052;
    *(uint8_t*)0x7fff001fedd5 = t1053;
    *(uint8_t*)0x7fff001fedd4 = t1054;
    *(uint8_t*)0x7fff001fedd3 = t1055;
    *(uint8_t*)0x7fff001fedd2 = t1056;
    *(uint8_t*)0x7fff001fedd1 = t1057;
    *(uint64_t*)0x7fff001fedd0 = v10223;

    // 0x180706127: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1058;
    *(uint8_t*)0x7fff001fed46 = t1059;
    *(uint8_t*)0x7fff001fed45 = t1060;
    *(uint8_t*)0x7fff001fed44 = t1061;
    *(uint8_t*)0x7fff001fed43 = t1062;
    *(uint8_t*)0x7fff001fed42 = t1063;
    *(uint8_t*)0x7fff001fed41 = t1064;
    *(uint64_t*)0x7fff001fed40 = v10236;

    // 0x18070614c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10257;

    // 0x180706161: cmp rcx, rsi
    *(bytes<0>*)<sym> = v10277;

    // 0x180706184: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10251;

    // 0x18070618e: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180706225: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10402;

    // 0x18070627b: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v9870;

    // 0x1807062ae: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v10702;

    // 0x1807062bc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v10726;

    // 0x1807062e4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807062f4: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10805;

    // 0x180706417: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18070641f: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180706461: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v10847;

    // 0x180706484: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1065;
    *(uint8_t*)0x7fff001fed76 = t1066;
    *(uint8_t*)0x7fff001fed75 = t1067;
    *(uint8_t*)0x7fff001fed74 = t1068;
    *(uint8_t*)0x7fff001fed73 = t1069;
    *(uint8_t*)0x7fff001fed72 = t1070;
    *(uint8_t*)0x7fff001fed71 = t1071;
    *(uint64_t*)0x7fff001fed70 = v11349;

    // 0x18070649b: cmp rax, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v11372;

    // 0x1807064d1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v11450;

    // 0x18070664d: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180706654: cmp r10, r8
    *(bytes<0>*)<sym> = v11871;

    // 0x1807066d3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1072;
    *(uint8_t*)0x7fff001fed9e = t1073;
    *(uint8_t*)0x7fff001fed9d = t1074;
    *(uint8_t*)0x7fff001fed9c = t1075;
    *(uint8_t*)0x7fff001fed9b = t1076;
    *(uint8_t*)0x7fff001fed9a = t1077;
    *(uint8_t*)0x7fff001fed99 = t1078;
    *(uint64_t*)0x7fff001fed98 = v12088;

    // 0x1807067c6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v12370;

    // 0x1807067d6: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v12398;

    // 0x18070681e: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v12485;

    // 0x180706852: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12545;

    // 0x180706860: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v12576;

    // 0x180706973: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12891;

    // 0x180706987: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12922;

    // 0x18070698e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12940;

    // 0x1807069a7: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v12976;

    // 0x1807069d1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1079;
    *(uint8_t*)0x7fff001fedc6 = t1080;
    *(uint8_t*)0x7fff001fedc5 = t1081;
    *(uint8_t*)0x7fff001fedc4 = t1082;
    *(uint8_t*)0x7fff001fedc3 = t1083;
    *(uint8_t*)0x7fff001fedc2 = t1084;
    *(uint8_t*)0x7fff001fedc1 = t1085;
    *(uint64_t*)0x7fff001fedc0 = v13019;

    // 0x1807069ee: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13042;

    // 0x180706a11: mov ecx, eax
    *(bytes<0>*)<sym> = t1086;

    // 0x180706a58: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13185;

    // 0x180706a78: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v13220;

    // 0x180706a87: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t1087;
    *(uint8_t*)0x7fff001fedd6 = t1088;
    *(uint8_t*)0x7fff001fedd5 = t1089;
    *(uint8_t*)0x7fff001fedd4 = t1090;
    *(uint8_t*)0x7fff001fedd3 = t1091;
    *(uint8_t*)0x7fff001fedd2 = t1092;
    *(uint8_t*)0x7fff001fedd1 = t1093;
    *(uint64_t*)0x7fff001fedd0 = v13248;

    // 0x180706ac9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1094;
    *(uint8_t*)0x7fff001fedce = t1095;
    *(uint8_t*)0x7fff001fedcd = t1096;
    *(uint8_t*)0x7fff001fedcc = t1097;
    *(uint8_t*)0x7fff001fedcb = t1098;
    *(uint8_t*)0x7fff001fedca = t1099;
    *(uint8_t*)0x7fff001fedc9 = t1100;
    *(uint64_t*)0x7fff001fedc8 = v13374;

    // 0x180706b16: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x180706b20: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180706c22: mov qword ptr [r10], r12
    *(uint64_t*)0x7fff001fee40 = v13820;

    // 0x180706c29: mov qword ptr [r10 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t1101;
    *(uint8_t*)0x7fff001fee7e = t1102;
    *(uint8_t*)0x7fff001fee7d = t1103;
    *(uint8_t*)0x7fff001fee7c = t1104;
    *(uint8_t*)0x7fff001fee7b = t1105;
    *(uint8_t*)0x7fff001fee7a = t1106;
    *(uint8_t*)0x7fff001fee79 = t1107;
    *(uint64_t*)0x7fff001fee78 = v13833;

    // 0x180706c2d: mov qword ptr [r10 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v13640;

    // 0x180706c31: mov qword ptr [r10 + 0x80], r13
    *(uint64_t*)0x7fff001feec0 = v13609;

    // 0x180706c38: mov qword ptr [r10 + 0xa0], r8
    *(uint64_t*)0x7fff001feee0 = v13782;

    // 0x180706c6e: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1108;
    *(uint8_t*)0x7fff001fef0e = t1109;
    *(uint8_t*)0x7fff001fef0d = t1110;
    *(uint8_t*)0x7fff001fef0c = t1111;
    *(uint8_t*)0x7fff001fef0b = t1112;
    *(uint8_t*)0x7fff001fef0a = t1113;
    *(uint8_t*)0x7fff001fef09 = t1114;
    *(uint64_t*)0x7fff001fef08 = v13951;

    // 0x180706c8a: mov qword ptr [r10 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t1115;
    *(uint8_t*)0x7fff001fef66 = t1116;
    *(uint8_t*)0x7fff001fef65 = t1117;
    *(uint8_t*)0x7fff001fef64 = t1118;
    *(uint8_t*)0x7fff001fef63 = t1119;
    *(uint8_t*)0x7fff001fef62 = t1120;
    *(uint8_t*)0x7fff001fef61 = t1121;
    *(uint64_t*)0x7fff001fef60 = v14002;

    // 0x180706ca9: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v14037;

    // 0x180706cf0: mov qword ptr [r10 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v14106;

    // 0x180706d12: mov qword ptr [r10 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v14133;

    // 0x180706d34: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v14160;

    // 0x180706d66: mov qword ptr [r10 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v14213;

    // 0x1801247b3: push r14
    *(uint8_t*)0x7fff001feff7 = t1122;
    *(uint8_t*)0x7fff001feff6 = t1123;
    *(uint8_t*)0x7fff001feff5 = t1124;
    *(uint8_t*)0x7fff001feff4 = t1125;
    *(uint8_t*)0x7fff001feff3 = t1126;
    *(uint8_t*)0x7fff001feff2 = t1127;
    *(uint8_t*)0x7fff001feff1 = t1128;
    *(uint64_t*)0x7fff001feff0 = v14434;

    // 0x1801247b5: push rsi
    *(uint8_t*)0x7fff001fefef = t1129;
    *(uint8_t*)0x7fff001fefee = t1130;
    *(uint8_t*)0x7fff001fefed = t1131;
    *(uint8_t*)0x7fff001fefec = t1132;
    *(uint8_t*)0x7fff001fefeb = t1133;
    *(uint8_t*)0x7fff001fefea = t1134;
    *(uint8_t*)0x7fff001fefe9 = t1135;
    *(uint64_t*)0x7fff001fefe8 = v14450;

    // 0x1801247b6: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1136;
    *(uint8_t*)0x7fff001fefe6 = t1137;
    *(uint8_t*)0x7fff001fefe5 = t1138;
    *(uint8_t*)0x7fff001fefe4 = t1139;
    *(uint8_t*)0x7fff001fefe3 = t1140;
    *(uint8_t*)0x7fff001fefe2 = t1141;
    *(uint8_t*)0x7fff001fefe1 = t1142;
    *(uint64_t*)0x7fff001fefe0 = v14408;

    // 0x1801247b7: push rbp
    *(uint8_t*)0x7fff001fefdf = t1143;
    *(uint8_t*)0x7fff001fefde = t1144;
    *(uint8_t*)0x7fff001fefdd = t1145;
    *(uint8_t*)0x7fff001fefdc = t1146;
    *(uint8_t*)0x7fff001fefdb = t1147;
    *(uint8_t*)0x7fff001fefda = t1148;
    *(uint8_t*)0x7fff001fefd9 = t1149;
    *(uint64_t*)0x7fff001fefd8 = v14464;

    // 0x1801247b8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1150;
    *(uint8_t*)0x7fff001fefd6 = t1151;
    *(uint8_t*)0x7fff001fefd5 = t1152;
    *(uint8_t*)0x7fff001fefd4 = t1153;
    *(uint8_t*)0x7fff001fefd3 = t1154;
    *(uint8_t*)0x7fff001fefd2 = t1155;
    *(uint8_t*)0x7fff001fefd1 = t1156;
    *(uint64_t*)0x7fff001fefd0 = v14442;

    // 0x1801247de: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1157;
    *(uint8_t*)0x7fff001fee4e = t1158;
    *(uint8_t*)0x7fff001fee4d = t1159;
    *(uint8_t*)0x7fff001fee4c = t1160;
    *(uint8_t*)0x7fff001fee4b = t1161;
    *(uint8_t*)0x7fff001fee4a = t1162;
    *(uint8_t*)0x7fff001fee49 = t1163;
    *(uint64_t*)0x7fff001fee48 = v14603;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14589;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v14663;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t1164;
    *(uint8_t*)0x7fff001fee7e = t1165;
    *(uint8_t*)0x7fff001fee7d = t1166;
    *(uint8_t*)0x7fff001fee7c = t1167;
    *(uint8_t*)0x7fff001fee7b = t1168;
    *(uint8_t*)0x7fff001fee7a = t1169;
    *(uint8_t*)0x7fff001fee79 = t1170;
    *(uint64_t*)0x7fff001fee78 = v14414;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v14677;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1171;
    *(uint8_t*)0x7fff001fee26 = t1172;
    *(uint8_t*)0x7fff001fee25 = t1173;
    *(uint8_t*)0x7fff001fee24 = t1174;
    *(uint8_t*)0x7fff001fee23 = t1175;
    *(uint8_t*)0x7fff001fee22 = t1176;
    *(uint8_t*)0x7fff001fee21 = t1177;
    *(uint64_t*)0x7fff001fee20 = v14597;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v14788;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001feeb8 = v14567;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v14424;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v14552;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint64_t*)0x7fff001feee0 = v14430;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t1178;
    *(uint8_t*)0x7fff001feefe = t1179;
    *(uint8_t*)0x7fff001feefd = t1180;
    *(uint8_t*)0x7fff001feefc = t1181;
    *(uint8_t*)0x7fff001feefb = t1182;
    *(uint8_t*)0x7fff001feefa = t1183;
    *(uint8_t*)0x7fff001feef9 = t1184;
    *(uint64_t*)0x7fff001feef8 = v14609;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14804;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v14952;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1185;
    *(uint8_t*)0x7fff001fef0e = t1186;
    *(uint8_t*)0x7fff001fef0d = t1187;
    *(uint8_t*)0x7fff001fef0c = t1188;
    *(uint8_t*)0x7fff001fef0b = t1189;
    *(uint8_t*)0x7fff001fef0a = t1190;
    *(uint8_t*)0x7fff001fef09 = t1191;
    *(uint64_t*)0x7fff001fef08 = v14436;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t1192;
    *(uint8_t*)0x7fff001fef36 = t1193;
    *(uint8_t*)0x7fff001fef35 = t1194;
    *(uint8_t*)0x7fff001fef34 = t1195;
    *(uint8_t*)0x7fff001fef33 = t1196;
    *(uint8_t*)0x7fff001fef32 = t1197;
    *(uint8_t*)0x7fff001fef31 = t1198;
    *(uint64_t*)0x7fff001fef30 = v14801;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v14444;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1199;
    *(uint8_t*)0x7fff001fef66 = t1200;
    *(uint8_t*)0x7fff001fef65 = t1201;
    *(uint8_t*)0x7fff001fef64 = t1202;
    *(uint8_t*)0x7fff001fef63 = t1203;
    *(uint8_t*)0x7fff001fef62 = t1204;
    *(uint8_t*)0x7fff001fef61 = t1205;
    *(uint64_t*)0x7fff001fef60 = v14606;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1206;
    *(uint8_t*)0x7fff001fef7e = t1207;
    *(uint8_t*)0x7fff001fef7d = t1208;
    *(uint8_t*)0x7fff001fef7c = t1209;
    *(uint8_t*)0x7fff001fef7b = t1210;
    *(uint8_t*)0x7fff001fef7a = t1211;
    *(uint8_t*)0x7fff001fef79 = t1212;
    *(uint64_t*)0x7fff001fef78 = v14454;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v14965;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1213;
    *(uint8_t*)0x7fff001fefbe = t1214;
    *(uint8_t*)0x7fff001fefbd = t1215;
    *(uint8_t*)0x7fff001fefbc = t1216;
    *(uint8_t*)0x7fff001fefbb = t1217;
    *(uint8_t*)0x7fff001fefba = t1218;
    *(uint8_t*)0x7fff001fefb9 = t1219;
    *(uint64_t*)0x7fff001fefb8 = v14600;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14548;

    // 0x1803db2f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15231;

    // 0x181093d71: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15264;

    // 0x181093d82: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15285;

    // 0x180608130: push rbp
    *(uint8_t*)0x7fff001fee37 = t1213;
    *(uint8_t*)0x7fff001fee36 = t1214;
    *(uint8_t*)0x7fff001fee35 = t1215;
    *(uint8_t*)0x7fff001fee34 = t1216;
    *(uint8_t*)0x7fff001fee33 = t1217;
    *(uint8_t*)0x7fff001fee32 = t1218;
    *(uint8_t*)0x7fff001fee31 = t1219;
    *(uint64_t*)0x7fff001fee30 = v14600;

    // 0x18060815d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1220;
    *(uint8_t*)0x7fff001fee26 = t1221;
    *(uint8_t*)0x7fff001fee25 = t1222;
    *(uint8_t*)0x7fff001fee24 = t1223;
    *(uint8_t*)0x7fff001fee23 = t1224;
    *(uint8_t*)0x7fff001fee22 = t1225;
    *(uint8_t*)0x7fff001fee21 = t1226;
    *(uint64_t*)0x7fff001fee20 = v15354;

    // 0x18060816e: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v15350;

    // 0x180608186: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v15346;

    // 0x1806081f8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15537;

    // 0x180608206: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v15428;

    // 0x18060823c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15626;

    // 0x180608286: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v15720;

    // 0x1806082a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9fa167b97653d6d4;

    // 0x1806082d4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15742;

    // 0x1806082dd: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v15823;

    // 0x1806082e8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x5;
    *(uint8_t*)0x7fff001fed76 = 0xa1;
    *(uint8_t*)0x7fff001fed75 = 0xbb;
    *(uint8_t*)0x7fff001fed74 = 0x62;
    *(uint8_t*)0x7fff001fed73 = 0x2d;
    *(uint8_t*)0x7fff001fed72 = 0xc3;
    *(uint8_t*)0x7fff001fed71 = 0x1c;
    *(uint64_t*)0x7fff001fed70 = v15842;

    // 0x1806082f4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1227;
    *(uint8_t*)0x7fff001fed56 = t1228;
    *(uint8_t*)0x7fff001fed55 = t1229;
    *(uint8_t*)0x7fff001fed54 = t1230;
    *(uint8_t*)0x7fff001fed53 = t1231;
    *(uint8_t*)0x7fff001fed52 = t1232;
    *(uint8_t*)0x7fff001fed51 = t1233;
    *(uint64_t*)0x7fff001fed50 = v15855;

    // 0x180608300: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t1234;
    *(uint8_t*)0x7fff001fedbe = t1235;
    *(uint8_t*)0x7fff001fedbd = t1236;
    *(uint8_t*)0x7fff001fedbc = t1237;
    *(uint8_t*)0x7fff001fedbb = t1238;
    *(uint8_t*)0x7fff001fedba = t1239;
    *(uint8_t*)0x7fff001fedb9 = t1240;
    *(uint64_t*)0x7fff001fedb8 = v15868;

    // 0x180608309: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v15881;

    // 0x180608318: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15894;

    // 0x180608324: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v15907;

    // 0x180608333: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1241;
    *(uint8_t*)0x7fff001fee0e = t1242;
    *(uint8_t*)0x7fff001fee0d = t1243;
    *(uint8_t*)0x7fff001fee0c = t1244;
    *(uint8_t*)0x7fff001fee0b = t1245;
    *(uint8_t*)0x7fff001fee0a = t1246;
    *(uint8_t*)0x7fff001fee09 = t1247;
    *(uint64_t*)0x7fff001fee08 = v15920;

    // 0x18060833f: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t1248;
    *(uint8_t*)0x7fff001fed2e = t1249;
    *(uint8_t*)0x7fff001fed2d = t1250;
    *(uint8_t*)0x7fff001fed2c = t1251;
    *(uint8_t*)0x7fff001fed2b = t1252;
    *(uint8_t*)0x7fff001fed2a = t1253;
    *(uint8_t*)0x7fff001fed29 = t1254;
    *(uint64_t*)0x7fff001fed28 = v15933;

    // 0x18060834e: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t1255;
    *(uint8_t*)0x7fff001fed96 = t1256;
    *(uint8_t*)0x7fff001fed95 = t1257;
    *(uint8_t*)0x7fff001fed94 = t1258;
    *(uint8_t*)0x7fff001fed93 = t1259;
    *(uint8_t*)0x7fff001fed92 = t1260;
    *(uint8_t*)0x7fff001fed91 = t1261;
    *(uint64_t*)0x7fff001fed90 = v15946;

    // 0x180608359: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15959;

    // 0x180608383: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806083a1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v15770;

    // 0x1806083ad: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v16085;

    // 0x1806083c2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16100;

    // 0x180608440: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v16129;

    // 0x180608476: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v16225;

    // 0x18060847d: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v15227;

    // 0x1806084a9: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v16363;

    // 0x1806084f3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3be3bee48ff3599d;

    // 0x18060852e: cmp rcx, rdi
    *(bytes<0>*)<sym> = v16505;

    // 0x18060857a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v16483;

    // 0x18060865b: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v16855;

    // 0x1806086b0: cmp r12, rax
    *(bytes<0>*)<sym> = 0xedab158fb21f6b2c;

    // 0x1806086c2: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v16977;

    // 0x1806086e6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806086f3: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x18;
    *(uint64_t*)0x7fff001fed98 = v17030;

    // 0x180608711: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17079;

    // 0x180608815: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v16627;

    // 0x180608820: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180608828: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608982: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v17858;

    // 0x180608999: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17887;

    // 0x1806089e7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x38f0ef2f261ff0d;

    // 0x180608a19: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v18044;

    // 0x180608ab2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v18233;

    // 0x180608ac7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x28132b7acc1a744e;

    // 0x180608b07: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4793336bf1f4c3f9;

    // 0x180608b49: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x578ffd8ac0dcd26d;

    // 0x180608b95: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed68 = v18466;

    // 0x180608c73: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v18744;

    // 0x180608ca6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v18813;

    // 0x180608db3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2aee3ba06c48af80;

    // 0x180608def: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v19193;

    // 0x180608dfd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v19222;

    // 0x180608e88: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v19425;

    // 0x180608edb: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x15cc8bc;

    // 0x180608ee2: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xfdd6fff0;

    // 0x180608f0d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v19515;

    // 0x180608f2c: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0xc783ccf;

    // 0x180608f39: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfc783ccf;

    // 0x180608f43: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xff9fc7fa;

    // 0x180608fb7: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19869;

    // 0x180608fbb: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v19278;

    // 0x180609017: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18060902f: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180609032: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x18060904a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180609109: cmp dword ptr [rbp - 0x48], r8d
    *(bytes<0>*)<sym> = 0xf7f2176f;

    // 0x180609125: cmp dword ptr [rbp - 0x18], r14d
    *(bytes<0>*)<sym> = 0xf369d41d;

    // 0x18060913f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v20401;

    // 0x18060914a: mov qword ptr [rsi], r11
    *(uint64_t*)0x7fff001fee40 = v20401;

    // 0x18060914d: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t1262;
    *(uint8_t*)0x7fff001fee4e = t1263;
    *(uint8_t*)0x7fff001fee4d = t1264;
    *(uint8_t*)0x7fff001fee4c = t1265;
    *(uint8_t*)0x7fff001fee4b = t1266;
    *(uint8_t*)0x7fff001fee4a = t1267;
    *(uint8_t*)0x7fff001fee49 = t1268;
    *(uint64_t*)0x7fff001fee48 = v19820;

    // 0x180609151: mov qword ptr [rsi + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t1269;
    *(uint8_t*)0x7fff001fee7e = t1270;
    *(uint8_t*)0x7fff001fee7d = t1271;
    *(uint8_t*)0x7fff001fee7c = t1272;
    *(uint8_t*)0x7fff001fee7b = t1273;
    *(uint8_t*)0x7fff001fee7a = t1274;
    *(uint8_t*)0x7fff001fee79 = t1275;
    *(uint64_t*)0x7fff001fee78 = v19993;

    // 0x180609155: mov qword ptr [rsi + 0x78], r13
    *(uint64_t*)0x7fff001feeb8 = v19954;

    // 0x18060915f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0xc962be3;

    // 0x1806091ac: mov qword ptr [rsi + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v20568;

    // 0x1806091ef: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1276;
    *(uint8_t*)0x7fff001fef0e = t1277;
    *(uint8_t*)0x7fff001fef0d = t1278;
    *(uint8_t*)0x7fff001fef0c = t1279;
    *(uint8_t*)0x7fff001fef0b = t1280;
    *(uint8_t*)0x7fff001fef0a = t1281;
    *(uint8_t*)0x7fff001fef09 = t1282;
    *(uint64_t*)0x7fff001fef08 = v20657;

    // 0x18060920b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1283;
    *(uint8_t*)0x7fff001fef66 = t1284;
    *(uint8_t*)0x7fff001fef65 = t1285;
    *(uint8_t*)0x7fff001fef64 = t1286;
    *(uint8_t*)0x7fff001fef63 = t1287;
    *(uint8_t*)0x7fff001fef62 = t1288;
    *(uint8_t*)0x7fff001fef61 = t1289;
    *(uint64_t*)0x7fff001fef60 = v20692;

    // 0x1806092e2: mov qword ptr [r12 + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v20921;

    // 0x180609315: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v20988;

    // 0x180609327: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v21007;

    // 0x18060932f: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v20784;

    // 0x1803bc497: call 0x1801247b3
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc49c;

    // 0x1801247b3: push r14
    *(uint8_t*)0x7fff001feff7 = t1290;
    *(uint8_t*)0x7fff001feff6 = t1291;
    *(uint8_t*)0x7fff001feff5 = t1292;
    *(uint8_t*)0x7fff001feff4 = t1293;
    *(uint8_t*)0x7fff001feff3 = t1294;
    *(uint8_t*)0x7fff001feff2 = t1295;
    *(uint8_t*)0x7fff001feff1 = t1296;
    *(uint64_t*)0x7fff001feff0 = v21174;

    // 0x1801247b5: push rsi
    *(uint8_t*)0x7fff001fefef = t1297;
    *(uint8_t*)0x7fff001fefee = t1298;
    *(uint8_t*)0x7fff001fefed = t1299;
    *(uint8_t*)0x7fff001fefec = t1300;
    *(uint8_t*)0x7fff001fefeb = t1301;
    *(uint8_t*)0x7fff001fefea = t1302;
    *(uint8_t*)0x7fff001fefe9 = t1303;
    *(uint64_t*)0x7fff001fefe8 = v21190;

    // 0x1801247b6: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1304;
    *(uint8_t*)0x7fff001fefe6 = t1305;
    *(uint8_t*)0x7fff001fefe5 = t1306;
    *(uint8_t*)0x7fff001fefe4 = t1307;
    *(uint8_t*)0x7fff001fefe3 = t1308;
    *(uint8_t*)0x7fff001fefe2 = t1309;
    *(uint8_t*)0x7fff001fefe1 = t1310;
    *(uint64_t*)0x7fff001fefe0 = v21148;

    // 0x1801247b7: push rbp
    *(uint8_t*)0x7fff001fefdf = t1311;
    *(uint8_t*)0x7fff001fefde = t1312;
    *(uint8_t*)0x7fff001fefdd = t1313;
    *(uint8_t*)0x7fff001fefdc = t1314;
    *(uint8_t*)0x7fff001fefdb = t1315;
    *(uint8_t*)0x7fff001fefda = t1316;
    *(uint8_t*)0x7fff001fefd9 = t1317;
    *(uint64_t*)0x7fff001fefd8 = v21204;

    // 0x1801247b8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1318;
    *(uint8_t*)0x7fff001fefd6 = t1319;
    *(uint8_t*)0x7fff001fefd5 = t1320;
    *(uint8_t*)0x7fff001fefd4 = t1321;
    *(uint8_t*)0x7fff001fefd3 = t1322;
    *(uint8_t*)0x7fff001fefd2 = t1323;
    *(uint8_t*)0x7fff001fefd1 = t1324;
    *(uint64_t*)0x7fff001fefd0 = v21182;

    // 0x1801247de: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803bc4a4: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc4a9;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1325;
    *(uint8_t*)0x7fff001fee4e = t1326;
    *(uint8_t*)0x7fff001fee4d = t1327;
    *(uint8_t*)0x7fff001fee4c = t1328;
    *(uint8_t*)0x7fff001fee4b = t1329;
    *(uint8_t*)0x7fff001fee4a = t1330;
    *(uint8_t*)0x7fff001fee49 = t1331;
    *(uint64_t*)0x7fff001fee48 = v21343;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v21329;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21403;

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
    *(uint8_t*)0x7fff001fee7f = t1332;
    *(uint8_t*)0x7fff001fee7e = t1333;
    *(uint8_t*)0x7fff001fee7d = t1334;
    *(uint8_t*)0x7fff001fee7c = t1335;
    *(uint8_t*)0x7fff001fee7b = t1336;
    *(uint8_t*)0x7fff001fee7a = t1337;
    *(uint8_t*)0x7fff001fee79 = t1338;
    *(uint64_t*)0x7fff001fee78 = v21154;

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
    *(uint64_t*)0x7fff001fee28 = v21417;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1339;
    *(uint8_t*)0x7fff001fee26 = t1340;
    *(uint8_t*)0x7fff001fee25 = t1341;
    *(uint8_t*)0x7fff001fee24 = t1342;
    *(uint8_t*)0x7fff001fee23 = t1343;
    *(uint8_t*)0x7fff001fee22 = t1344;
    *(uint8_t*)0x7fff001fee21 = t1345;
    *(uint64_t*)0x7fff001fee20 = v21337;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v21528;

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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v21307;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v21164;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x2c;
    *(uint8_t*)0x7fff001feece = 0xff;
    *(uint8_t*)0x7fff001feecd = 0xfe;
    *(uint8_t*)0x7fff001feecc = 0xfb;
    *(uint8_t*)0x7fff001feecb = 0xeb;
    *(uint8_t*)0x7fff001feeca = 0xa7;
    *(uint8_t*)0x7fff001feec9 = 0x9f;
    *(uint64_t*)0x7fff001feec8 = v21292;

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
    *(uint8_t*)0x7fff001feee7 = 0xf4;
    *(uint8_t*)0x7fff001feee6 = 0x73;
    *(uint8_t*)0x7fff001feee5 = 0x11;
    *(uint8_t*)0x7fff001feee4 = 0xa1;
    *(uint8_t*)0x7fff001feee3 = 0x72;
    *(uint8_t*)0x7fff001feee2 = 0xb9;
    *(uint8_t*)0x7fff001feee1 = 0x9;
    *(uint64_t*)0x7fff001feee0 = v21170;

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
    *(uint8_t*)0x7fff001feeff = t1346;
    *(uint8_t*)0x7fff001feefe = t1347;
    *(uint8_t*)0x7fff001feefd = t1348;
    *(uint8_t*)0x7fff001feefc = t1349;
    *(uint8_t*)0x7fff001feefb = t1350;
    *(uint8_t*)0x7fff001feefa = t1351;
    *(uint8_t*)0x7fff001feef9 = t1352;
    *(uint64_t*)0x7fff001feef8 = v21349;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v21544;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v21692;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1353;
    *(uint8_t*)0x7fff001fef0e = t1354;
    *(uint8_t*)0x7fff001fef0d = t1355;
    *(uint8_t*)0x7fff001fef0c = t1356;
    *(uint8_t*)0x7fff001fef0b = t1357;
    *(uint8_t*)0x7fff001fef0a = t1358;
    *(uint8_t*)0x7fff001fef09 = t1359;
    *(uint64_t*)0x7fff001fef08 = v21176;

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
    *(uint8_t*)0x7fff001fef37 = t1360;
    *(uint8_t*)0x7fff001fef36 = t1361;
    *(uint8_t*)0x7fff001fef35 = t1362;
    *(uint8_t*)0x7fff001fef34 = t1363;
    *(uint8_t*)0x7fff001fef33 = t1364;
    *(uint8_t*)0x7fff001fef32 = t1365;
    *(uint8_t*)0x7fff001fef31 = t1366;
    *(uint64_t*)0x7fff001fef30 = v21541;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v21184;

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
    *(uint8_t*)0x7fff001fef67 = t1367;
    *(uint8_t*)0x7fff001fef66 = t1368;
    *(uint8_t*)0x7fff001fef65 = t1369;
    *(uint8_t*)0x7fff001fef64 = t1370;
    *(uint8_t*)0x7fff001fef63 = t1371;
    *(uint8_t*)0x7fff001fef62 = t1372;
    *(uint8_t*)0x7fff001fef61 = t1373;
    *(uint64_t*)0x7fff001fef60 = v21346;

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
    *(uint8_t*)0x7fff001fef7f = t1374;
    *(uint8_t*)0x7fff001fef7e = t1375;
    *(uint8_t*)0x7fff001fef7d = t1376;
    *(uint8_t*)0x7fff001fef7c = t1377;
    *(uint8_t*)0x7fff001fef7b = t1378;
    *(uint8_t*)0x7fff001fef7a = t1379;
    *(uint8_t*)0x7fff001fef79 = t1380;
    *(uint64_t*)0x7fff001fef78 = v21194;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v21705;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1381;
    *(uint8_t*)0x7fff001fefbe = t1382;
    *(uint8_t*)0x7fff001fefbd = t1383;
    *(uint8_t*)0x7fff001fefbc = t1384;
    *(uint8_t*)0x7fff001fefbb = t1385;
    *(uint8_t*)0x7fff001fefba = t1386;
    *(uint8_t*)0x7fff001fefb9 = t1387;
    *(uint64_t*)0x7fff001fefb8 = v21340;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x94;
    *(uint8_t*)0x7fff001fefd6 = 0xd0;
    *(uint8_t*)0x7fff001fefd5 = 0x49;
    *(uint8_t*)0x7fff001fefd4 = 0xbb;
    *(uint8_t*)0x7fff001fefd3 = 0x13;
    *(uint8_t*)0x7fff001fefd2 = 0x31;
    *(uint8_t*)0x7fff001fefd1 = 0x11;
    *(uint64_t*)0x7fff001fefd0 = v21288;

    // 0x1803bc4b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21971;

    // 0x180bdb43e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x96;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xc1;
    *(uint8_t*)0x7fff001fee44 = 0xb1;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x18;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v22004;

    // 0x180bdb44c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x10;
    *(uint8_t*)0x7fff001fefde = 0xdf;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x11;
    *(uint8_t*)0x7fff001fefda = 0x5;
    *(uint8_t*)0x7fff001fefd9 = 0x8d;
    *(uint64_t*)0x7fff001fefd8 = v22023;

    // 0x180bdb45e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6f;
    *(uint8_t*)0x7fff001fefe6 = 0x19;
    *(uint8_t*)0x7fff001fefe5 = 0x95;
    *(uint8_t*)0x7fff001fefe4 = 0xf6;
    *(uint8_t*)0x7fff001fefe3 = 0x45;
    *(uint8_t*)0x7fff001fefe2 = 0x58;
    *(uint8_t*)0x7fff001fefe1 = 0x5e;
    *(uint64_t*)0x7fff001fefe0 = v22036;

    // 0x180bdb470: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xf5;
    *(uint8_t*)0x7fff001fefee = 0xcb;
    *(uint8_t*)0x7fff001fefed = 0x93;
    *(uint8_t*)0x7fff001fefec = 0xca;
    *(uint8_t*)0x7fff001fefeb = 0x2c;
    *(uint8_t*)0x7fff001fefea = 0xdf;
    *(uint8_t*)0x7fff001fefe9 = 0x2a;
    *(uint64_t*)0x7fff001fefe8 = v22049;

    // 0x180bdb485: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x51;
    *(uint8_t*)0x7fff001feff6 = 0x2;
    *(uint8_t*)0x7fff001feff5 = 0xbf;
    *(uint8_t*)0x7fff001feff4 = 0x88;
    *(uint8_t*)0x7fff001feff3 = 0xc7;
    *(uint8_t*)0x7fff001feff2 = 0x85;
    *(uint8_t*)0x7fff001feff1 = 0x1f;
    *(uint64_t*)0x7fff001feff0 = v22064;

    // 0x18174a5f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t1381;
    *(uint8_t*)0x7fff001fee36 = t1382;
    *(uint8_t*)0x7fff001fee35 = t1383;
    *(uint8_t*)0x7fff001fee34 = t1384;
    *(uint8_t*)0x7fff001fee33 = t1385;
    *(uint8_t*)0x7fff001fee32 = t1386;
    *(uint8_t*)0x7fff001fee31 = t1387;
    *(uint64_t*)0x7fff001fee30 = v21340;

    // 0x18174a608: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v22125;

    // 0x18174a630: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1702f6cfe36c29a9;

    // 0x18174a636: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22166;

    // 0x18174a649: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1702f6cfe36c29aa;

    // 0x18174a6a4: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t1388;
    *(uint8_t*)0x7fff001fedee = t1389;
    *(uint8_t*)0x7fff001feded = t1390;
    *(uint8_t*)0x7fff001fedec = t1391;
    *(uint8_t*)0x7fff001fedeb = t1392;
    *(uint8_t*)0x7fff001fedea = t1393;
    *(uint8_t*)0x7fff001fede9 = t1394;
    *(uint64_t*)0x7fff001fede8 = v22198;

    // 0x18174a6ab: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t1395;
    *(uint8_t*)0x7fff001fee26 = t1396;
    *(uint8_t*)0x7fff001fee25 = t1397;
    *(uint8_t*)0x7fff001fee24 = t1398;
    *(uint8_t*)0x7fff001fee23 = t1399;
    *(uint8_t*)0x7fff001fee22 = t1400;
    *(uint8_t*)0x7fff001fee21 = t1401;
    *(uint64_t*)0x7fff001fee20 = v22295;

    // 0x18174a71f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x2e;
    *(uint8_t*)0x7fff001fed3e = 0x4a;
    *(uint8_t*)0x7fff001fed3d = 0xd7;
    *(uint8_t*)0x7fff001fed3c = 0x89;
    *(uint8_t*)0x7fff001fed3b = 0x22;
    *(uint8_t*)0x7fff001fed3a = 0x13;
    *(uint8_t*)0x7fff001fed39 = 0x78;
    *(uint64_t*)0x7fff001fed38 = v22427;

    // 0x18174a7e6: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t1402;
    *(uint8_t*)0x7fff001fed46 = t1403;
    *(uint8_t*)0x7fff001fed45 = t1404;
    *(uint8_t*)0x7fff001fed44 = t1405;
    *(uint8_t*)0x7fff001fed43 = t1406;
    *(uint8_t*)0x7fff001fed42 = t1407;
    *(uint8_t*)0x7fff001fed41 = t1408;
    *(uint64_t*)0x7fff001fed40 = v22656;

    // 0x18174a803: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x96;
    *(uint8_t*)0x7fff001fed36 = 0xa0;
    *(uint8_t*)0x7fff001fed35 = 0x94;
    *(uint8_t*)0x7fff001fed34 = 0xe;
    *(uint8_t*)0x7fff001fed33 = 0x7c;
    *(uint8_t*)0x7fff001fed32 = 0x53;
    *(uint8_t*)0x7fff001fed31 = 0xd7;
    *(uint64_t*)0x7fff001fed30 = v22681;

    // 0x18174a812: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t1409;
    *(uint8_t*)0x7fff001fed2e = t1410;
    *(uint8_t*)0x7fff001fed2d = t1411;
    *(uint8_t*)0x7fff001fed2c = t1412;
    *(uint8_t*)0x7fff001fed2b = t1413;
    *(uint8_t*)0x7fff001fed2a = t1414;
    *(uint8_t*)0x7fff001fed29 = t1415;
    *(uint64_t*)0x7fff001fed28 = v22700;

    // 0x18174a86a: cmp r10, rcx
    *(bytes<0>*)<sym> = t1416;

    // 0x18174a875: and ecx, ebx
    *(bytes<0>*)<sym> = t1417;

    // 0x18174a87a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1418;
    *(uint8_t*)0x7fff001fed26 = t1419;
    *(uint8_t*)0x7fff001fed25 = t1420;
    *(uint8_t*)0x7fff001fed24 = t1421;
    *(uint8_t*)0x7fff001fed23 = t1422;
    *(uint8_t*)0x7fff001fed22 = t1423;
    *(uint8_t*)0x7fff001fed21 = t1424;
    *(uint64_t*)0x7fff001fed20 = v22824;

    // 0x18174a8e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22952;

    // 0x18174a90c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23007;

    // 0x18174a956: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23094;

    // 0x18174a9a8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174a9af: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23207;

    // 0x18174a9e8: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23264;

    // 0x18174a9f6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xa6;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x5c;
    *(uint8_t*)0x7fff001fed54 = 0x4e;
    *(uint8_t*)0x7fff001fed53 = 0xde;
    *(uint8_t*)0x7fff001fed52 = 0xf7;
    *(uint8_t*)0x7fff001fed51 = 0xef;
    *(uint64_t*)0x7fff001fed50 = v23295;

    // 0x18174aac7: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t1425;
    *(uint8_t*)0x7fff001fee2e = t1426;
    *(uint8_t*)0x7fff001fee2d = t1427;
    *(uint8_t*)0x7fff001fee2c = t1428;
    *(uint8_t*)0x7fff001fee2b = t1429;
    *(uint8_t*)0x7fff001fee2a = t1430;
    *(uint8_t*)0x7fff001fee29 = t1431;
    *(uint64_t*)0x7fff001fee28 = v22365;

    // 0x18174ab30: and r10d, eax
    *(bytes<0>*)<sym> = t1432;

    // 0x18174ab33: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t1433;
    *(uint8_t*)0x7fff001fee1e = t1434;
    *(uint8_t*)0x7fff001fee1d = t1435;
    *(uint8_t*)0x7fff001fee1c = t1436;
    *(uint8_t*)0x7fff001fee1b = t1437;
    *(uint8_t*)0x7fff001fee1a = t1438;
    *(uint8_t*)0x7fff001fee19 = t1439;
    *(uint64_t*)0x7fff001fee18 = v23674;

    // 0x18174ab67: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd2aeb3a03a89001d;

    // 0x18174ab6d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v23759;

    // 0x18174ab7e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd2aeb3a03a89001e;

    // 0x18174ab81: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x51;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0xbf;
    *(uint8_t*)0x7fff001fee0c = 0x88;
    *(uint8_t*)0x7fff001fee0b = 0xc7;
    *(uint8_t*)0x7fff001fee0a = 0x85;
    *(uint8_t*)0x7fff001fee09 = 0x1f;
    *(uint64_t*)0x7fff001fee08 = v22138;

    // 0x18174abfc: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t1440;
    *(uint8_t*)0x7fff001fedce = t1441;
    *(uint8_t*)0x7fff001fedcd = t1442;
    *(uint8_t*)0x7fff001fedcc = t1443;
    *(uint8_t*)0x7fff001fedcb = t1444;
    *(uint8_t*)0x7fff001fedca = t1445;
    *(uint8_t*)0x7fff001fedc9 = t1446;
    *(uint64_t*)0x7fff001fedc8 = v23740;

    // 0x18174ac00: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t1447;
    *(uint8_t*)0x7fff001fedd6 = t1448;
    *(uint8_t*)0x7fff001fedd5 = t1449;
    *(uint8_t*)0x7fff001fedd4 = t1450;
    *(uint8_t*)0x7fff001fedd3 = t1451;
    *(uint8_t*)0x7fff001fedd2 = t1452;
    *(uint8_t*)0x7fff001fedd1 = t1453;
    *(uint64_t*)0x7fff001fedd0 = v23710;

    // 0x18174ac04: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v21967;

    // 0x18174ac18: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23959;

    // 0x18174ac23: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23972;

    // 0x18174ac3c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v24012;

    // 0x18174ac84: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v24099;

    // 0x18174acd0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x46eb3d1cfc3484b8;

    // 0x18174ace7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v24211;
```
