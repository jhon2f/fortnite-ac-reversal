# Devirtualized pseudocode — chain driver_1404569af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404569af` |
| seed | `0x65ed6b963e40cfd1` |
| insns_emulated | `4000` |
| expected_insns | `1349` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd05468977e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1237 |
| raw mem_writes | 6808 |
| stmts after lifting | 2950 |
| constant-only writes before fold | 1307 |
| constant-only writes after fold  | 1307 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd05468977e6
```

## CSE common sub-expressions

```
    t1 = (v2830 & v2828)
    t2 = (0x8 + v2826)
    t3 = (v2850 & v2828)
    t4 = (v2859 >> 0x29)
    t5 = zext<?>(v2900)
    t6 = zext<?>(v2903)
    t7 = (v2904 << 0x29)
    t8 = (v2852 - v2921)
    t9 = (v2923 + v2914)
   t10 = zext<?>(v3007)
   t11 = zext<?>(v3010)
   t12 = zext<?>(v3018)
   t13 = zext<?>(v3021)
   t14 = (v3029 >> 0x1a)
   t15 = zext<?>(v3038)
   t16 = zext<?>(v3041)
   t17 = zext<?>(v3057)
   t18 = zext<?>(v3066)
   t19 = (v3058 << 0x1a)
   t20 = (v3022 | v3074)
   t21 = (v2912 >> 0x34)
   t22 = concat(extract<63:16>(v3088), (extract<15:0>(v3088) + zext<?>(v3097)))
   t23 = (v3111 & v3081)
   t24 = zext<?>(v3121)
   t25 = (v3122 << 0x34)
   t26 = (v3113 | v3124)
   t27 = (v3380 - v3131)
   t28 = (v3409 - v3131)
   t29 = (v3411 - v3392)
   t30 = (v3427 - v3407)
   t31 = -(v3459)
   t32 = (v3461 & v2828)
   t33 = -(v3378)
   t34 = (v3446 >> 0x29)
   t35 = zext<?>(v3510)
   t36 = zext<?>(v3519)
   t37 = (v3480 & v2828)
   t38 = zext<?>(v3543)
   t39 = (v3392 + v3131)
   t40 = (v3544 << 0x29)
   t41 = (v3554 | v3528)
   t42 = (v3570 ^ v3568)
   t43 = (v3572 * v3568)
   t44 = (v3583 >> 0x3c)
   t45 = (v3592 >> 0x20)
   t46 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t47 = (v3601 ^ v3579)
   t48 = (v3619 ^ v3617)
   t49 = (v3621 * v3617)
   t50 = (v3632 >> 0x3c)
   t51 = (v3641 >> 0x20)
   t52 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t53 = (v3615 * v3568)
   t54 = (v3650 ^ v3628)
   t55 = (v3661 * v3617)
   t56 = (v3668 ^ v3657)
   t57 = (v3681 ^ v3672)
   t58 = concat(0x0, ((v3695 == 1) ? 0x1 : 0x0))
   t59 = (v3725 ^ v3710)
   t60 = (v3727 * v3710)
   t61 = (v3738 >> 0x3c)
   t62 = (v3747 >> 0x20)
   t63 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
   t64 = (v3756 ^ v3734)
   t65 = (v3763 * v3710)
   t66 = (v3770 ^ v3679)
   t67 = (v3792 ^ v3774)
   t68 = concat(0x0, ((v3799 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v3816)
   t70 = (v3835 ^ v3833)
   t71 = (v3837 * v3833)
   t72 = (v3848 >> 0x3c)
   t73 = (v3857 >> 0x20)
   t74 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t75 = (v3866 ^ v3844)
   t76 = (v3873 * v3833)
   t77 = (v3880 ^ v3679)
   t78 = (v3891 ^ v3884)
   t79 = concat(0x0, ((v3898 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3913)
   t81 = (v3429 * v3914)
   t82 = (v3921 + v3419)
   t83 = (v4075 * v3914)
   t84 = (v4108 + v4083)
   t85 = -(v4202)
   t86 = (v4204 & v4005)
   t87 = -(v4200)
   t88 = zext<?>(v4244)
   t89 = zext<?>(v4253)
   t90 = (v4221 & v4005)
   t91 = zext<?>(v4277)
   t92 = (v4278 << 0x29)
   t93 = (v4286 | v4262)
   t94 = (v4302 ^ v4300)
   t95 = (v4304 * v4300)
   t96 = (v4315 >> 0x3c)
   t97 = (v4324 >> 0x20)
   t98 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t99 = (v4333 ^ v4311)
  t100 = (v4351 ^ v4349)
  t101 = (v4353 * v4349)
  t102 = (v4364 >> 0x3c)
  t103 = (v4373 >> 0x20)
  t104 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
  t105 = (v4347 * v4300)
  t106 = (v4382 ^ v4360)
  t107 = (v4393 * v4349)
  t108 = (v4400 ^ v4389)
  t109 = (v4411 ^ v4404)
  t110 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
  t111 = (v4438 ^ v4436)
  t112 = (v4451 * v4436)
  t113 = (v4462 >> 0x3c)
  t114 = (v4471 >> 0x20)
  t115 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
  t116 = (v4480 ^ v4458)
  t117 = (v4487 * v4436)
  t118 = (v4494 ^ v4389)
  t119 = (v4518 ^ v4498)
  t120 = concat(0x0, ((v4532 == 1) ? 0x1 : 0x0))
  t121 = (v4293 ^ v4543)
  t122 = (v4545 * v4543)
  t123 = (v4556 >> 0x3c)
  t124 = (v4565 >> 0x20)
  t125 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
  t126 = (v4574 ^ v4552)
  t127 = (v4581 * v4543)
  t128 = (v4588 ^ v4505)
  t129 = (v4599 ^ v4592)
  t130 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
  t131 = (v3893 | v3690)
  t132 = (v4628 | v3794)
  t133 = (v4635 | v4420)
  t134 = (v4642 | v4527)
  t135 = (v4649 | v4608)
  t136 = concat(0x0, ((v4668 == 0) ? 0x1 : 0x0))
  t137 = (v4192 * v4672)
  t138 = (v4698 + v4706)
  t139 = (v4791 * v4710)
  t140 = (v4809 + v4817)
  t141 = (v5461 - v5455)
  t142 = (0x120 + v5884)
  t143 = (v5886 & v5888)
  t144 = zext<?>(v5907)
  t145 = (v5908 << 0x29)
  t146 = (v5931 | v5890)
  t147 = (v5956 - v5938)
  t148 = (v5958 * v4672)
  t149 = (v5970 - v5799)
  t150 = (v5966 + v5972)
  t151 = (v5990 ^ v5988)
  t152 = (v5994 * v5988)
  t153 = (v6005 >> 0x3c)
  t154 = (v6014 >> 0x20)
  t155 = (v6016 >> (zext<64>(extract<7:0>(v6007)) & 0x3f))
  t156 = (v6032 ^ v6030)
  t157 = (v6034 * v6030)
  t158 = (v6045 >> 0x3c)
  t159 = (v6054 >> 0x20)
  t160 = (v6056 >> (zext<64>(extract<7:0>(v6047)) & 0x3f))
  t161 = (v6023 ^ v6001)
  t162 = (v6070 * v5988)
  t163 = (v6063 ^ v6041)
  t164 = (v6081 * v6030)
  t165 = (v6094 ^ v6092)
  t166 = (v6096 * v6092)
  t167 = (v6107 >> 0x3c)
  t168 = (v6116 >> 0x20)
  t169 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
  t170 = (v6125 ^ v6103)
  t171 = (v6132 * v6092)
  t172 = (v6088 ^ v6077)
  t173 = (v6165 + v6158)
  t174 = (v6139 ^ v6077)
  t175 = (v6182 ^ v6175)
  t176 = concat(0x0, ((v6196 == 0) ? 0x1 : 0x0))
  t177 = (v6213 ^ v6211)
  t178 = (v6215 * v6211)
  t179 = (v6226 >> 0x3c)
  t180 = (v6235 >> 0x20)
  t181 = (v6237 >> (zext<64>(extract<7:0>(v6228)) & 0x3f))
  t182 = (v6244 ^ v6222)
  t183 = (v6251 * v6211)
  t184 = (v6258 ^ v6077)
  t185 = (v6269 ^ v6262)
  t186 = concat(0x0, ((v6283 == 0) ? 0x1 : 0x0))
  t187 = (v6278 | v6191)
  t188 = concat(0x0, ((v6310 == 1) ? 0x1 : 0x0))
  t189 = (v6316 ^ v6314)
  t190 = (v6318 * v6314)
  t191 = (v6329 >> 0x3c)
  t192 = (v6338 >> 0x20)
  t193 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
  t194 = (v6347 ^ v6325)
  t195 = (v6354 * v6314)
  t196 = (v6361 ^ v6077)
  t197 = concat(0x0, ((v6394 == 0) ? 0x1 : 0x0))
  t198 = concat(0x0, ((v6394 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6449)
  t200 = (v6167 * v6450)
  t201 = (v6490 - v6486)
  t202 = (v6500 + v6492)
  t203 = (v6510 + v6486)
  t204 = (v6526 ^ v6522)
  t205 = (v6528 * v6522)
  t206 = (v6539 >> 0x3c)
  t207 = (v6548 >> 0x20)
  t208 = (v6550 >> (zext<64>(extract<7:0>(v6541)) & 0x3f))
  t209 = (v6557 ^ v6535)
  t210 = (v6573 ^ v6571)
  t211 = (v6575 * v6571)
  t212 = (v6586 >> 0x3c)
  t213 = (v6595 >> 0x20)
  t214 = (v6597 >> (zext<64>(extract<7:0>(v6588)) & 0x3f))
  t215 = (v6564 * v6522)
  t216 = (v6604 ^ v6582)
  t217 = (v6615 * v6571)
  t218 = (v6611 ^ v6622)
  t219 = (v6635 ^ v6633)
  t220 = (v6637 * v6633)
  t221 = (v6648 >> 0x3c)
  t222 = (v6657 >> 0x20)
  t223 = (v6659 >> (zext<64>(extract<7:0>(v6650)) & 0x3f))
  t224 = (v6673 ^ v6626)
  t225 = (v6666 ^ v6644)
  t226 = (v6682 * v6633)
  t227 = (v6689 ^ v6622)
  t228 = (v6700 ^ v6693)
  t229 = (v6722 - v6514)
  t230 = (v6702 | v6675)
  t231 = concat(extract<63:8>(v6749), ((v6754 == 1) ? 0x1 : 0x0))
  t232 = concat(extract<63:8>(v6749), (((v6754 == 1) ? 0x1 : 0x0) & 0x1))
  t233 = (v6767 ^ v6765)
  t234 = (v6769 * v6765)
  t235 = (v6780 >> 0x3c)
  t236 = (v6789 >> 0x20)
  t237 = (v6791 >> (zext<64>(extract<7:0>(v6782)) & 0x3f))
  t238 = (v6798 ^ v6776)
  t239 = (v6805 * v6765)
  t240 = (v6812 ^ v6622)
  t241 = concat(0x0, ((v6831 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v6838)
  t243 = zext<?>(v6841)
  t244 = (v6864 ^ v6862)
  t245 = (v6866 * v6862)
  t246 = (v6877 >> 0x3c)
  t247 = (v6886 >> 0x20)
  t248 = (v6888 >> (zext<64>(extract<7:0>(v6879)) & 0x3f))
  t249 = (v6895 ^ v6873)
  t250 = (v6902 * v6862)
  t251 = (v6909 ^ v6622)
  t252 = (v6920 - v6514)
  t253 = (v6922 - v6745)
  t254 = (v6949 + v6941)
  t255 = (v6951 * v6849)
  t256 = (v6745 + v7001)
  t257 = (v7016 + v6514)
  t258 = (v7048 - v7029)
  t259 = (v7381 ^ v7379)
  t260 = (v7383 * v7379)
  t261 = (v7394 >> 0x3c)
  t262 = (v7403 >> 0x20)
  t263 = (v7405 >> (zext<64>(extract<7:0>(v7396)) & 0x3f))
  t264 = (v7412 ^ v7390)
  t265 = (v7419 * v7379)
  t266 = (v7426 ^ v3679)
  t267 = (v7437 - v6514)
  t268 = (v7439 - v6745)
  t269 = (v7447 - v7455)
  t270 = (v7473 + v7465)
  t271 = zext<?>(v7501)
  t272 = zext<?>(v7513)
  t273 = (v7543 ^ v7541)
  t274 = (v7545 * v7541)
  t275 = (v7556 >> 0x3c)
  t276 = (v7565 >> 0x20)
  t277 = (v7567 >> (zext<64>(extract<7:0>(v7558)) & 0x3f))
  t278 = (v7574 ^ v7552)
  t279 = (v7581 * v7541)
  t280 = (v7603 + v6158)
  t281 = (v7605 * v7613)
  t282 = (v6479 - v7615)
  t283 = (v7627 + v7619)
  t284 = (v6913 - v7615)
  t285 = (v7667 - v7639)
  t286 = (v7683 + v7675)
  t287 = (v7685 * v7693)
  t288 = (v7710 * v7613)
  t289 = (v7712 + v7716)
  t290 = (v7716 - v7654)
  t291 = (v7639 + v7695)
  t292 = (v7737 - v7745)
  t293 = (v7766 + v7758)
  t294 = (v7758 + v7430)
  t295 = (v7818 ^ v4389)
  t296 = (v7820 - v7838)
  t297 = (v7840 + v7803)
  t298 = (v7848 - v6745)
  t299 = (v7856 - v7455)
  t300 = (v7892 + v7884)
  t301 = (v7838 + v3209)
  t302 = (v7902 + v7016)
  t303 = (v7934 + v7926)
  t304 = (v7967 | v6396)
  t305 = (v7976 | v7969)
  t306 = (v7998 * v8000)
  t307 = (v7978 | v7637)
  t308 = (v8006 * v8000)
  t309 = (v8021 * v8019)
  t310 = (v8023 + v8002)
  t311 = (v8015 * v7996)
  t312 = (v8050 * v8000)
  t313 = (v8000 * v8019)
  t314 = (v8052 + v8046)
  t315 = (v8060 + v8068)
  t316 = (v8046 - v8074)
  t317 = (v8078 + v8056)
  t318 = (v8154 * v7693)
  t319 = (v8189 * v8191)
  t320 = (v8197 + v8193)
  t321 = (v8193 - v8209)
  t322 = (v8232 + v8224)
  t323 = (v8224 - v8242)
  t324 = (v8265 + v8257)
  t325 = (v8267 * v7693)
  t326 = (v7693 | v8072)
  t327 = (v8320 + v8312)
  t328 = (v8341 | v8290)
  t329 = (v8343 | v8207)
  t330 = (v8471 * v8191)
  t331 = (v8483 * v8485)
  t332 = (v8502 * v8485)
  t333 = (v8508 * v8487)
  t334 = (v8504 + v8510)
  t335 = (v8558 - v8479)
  t336 = (v8606 * v8589)
  t337 = (v8612 * v8591)
  t338 = (v8608 + v8614)
  t339 = (v8629 * v8290)
  t340 = (v8674 - v8479)
  t341 = (v8682 - v8585)
  t342 = (v8690 * v8290)
  t343 = (v8746 * v8754)
  t344 = (v8096 + v8060)
  t345 = (v8835 - v8074)
  t346 = (v8843 - v8851)
  t347 = (v8861 + v8853)
  t348 = (v8074 + v8027)
  t349 = (v8086 - v8851)
  t350 = (v8871 + v8851)
  t351 = (v8955 * v8957)
  t352 = (v8963 * v8957)
  t353 = (v8969 * v8965)
  t354 = (v8971 + v8959)
  t355 = (v8983 * v8957)
  t356 = (v8965 * v8953)
  t357 = (v8989 + v8985)
  t358 = (v9001 * v5938)
  t359 = (v9007 * v2986)
  t360 = (v9013 + v7615)
  t361 = (v9023 - v9015)
  t362 = (v9025 + v7803)
  t363 = (v9057 + v9049)
  t364 = (v8257 - v8275)
  t365 = (v9075 + v9067)
  t366 = (v9097 + v9089)
  t367 = (v9003 - v3365)
  t368 = -(v9009)
  t369 = (v9206 * v9111)
  t370 = (v9214 + v9208)
  t371 = (v9216 * v3248)
  t372 = (v9239 * v9241)
  t373 = (v9272 + v9282)
  t374 = (v9274 - v9282)
  t375 = (v9323 * v8591)
  t376 = (v9329 * v9331)
  t377 = (v9325 + v9333)
  t378 = (v9345 * v9331)
  t379 = (v9347 + v8614)
  t380 = (v9337 + v8637)
  t381 = (v9351 - v8637)
  t382 = (v9485 * v8487)
  t383 = (v9491 * v9493)
  t384 = (v9487 + v9495)
  t385 = (v9507 * v9493)
  t386 = (v9509 + v8510)
  t387 = (v9499 + v9521)
  t388 = (v9513 - v9521)
  t389 = (v9531 * v9212)
  t390 = (v9539 + v9523)
  t391 = (v9568 - v8479)
  t392 = (v9576 - v8585)
  t393 = (v9584 - v9592)
  t394 = (v8479 + v8105)
  t395 = (v9606 + v8585)
  t396 = (v9614 + v9592)
  t397 = (v9630 + v9622)
  t398 = (v9009 + v2945)
  t399 = (v9686 + v9678)
  t400 = (v9717 + v3209)
  t401 = (v9719 + v7639)
  t402 = (v9727 + v7695)
  t403 = (v9761 + v9759)
  t404 = (v9790 + v8209)
  t405 = (v9792 + v8242)
  t406 = (v9800 + v8275)
  t407 = (v9834 + v9832)
  t408 = (v9836 + v7948)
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
  t493 = extract<63:56>(v2832)
  t494 = extract<55:48>(v2832)
  t495 = extract<47:40>(v2832)
  t496 = extract<39:32>(v2832)
  t497 = extract<31:24>(v2832)
  t498 = extract<23:16>(v2832)
  t499 = extract<15:8>(v2832)
  t500 = extract<63:56>(v2826)
  t501 = extract<55:48>(v2826)
  t502 = extract<47:40>(v2826)
  t503 = extract<39:32>(v2826)
  t504 = extract<31:24>(v2826)
  t505 = extract<23:16>(v2826)
  t506 = extract<15:8>(v2826)
  t507 = extract<63:56>(v2874)
  t508 = extract<55:48>(v2874)
  t509 = extract<47:40>(v2874)
  t510 = extract<39:32>(v2874)
  t511 = extract<31:24>(v2874)
  t512 = extract<23:16>(v2874)
  t513 = extract<15:8>(v2874)
  t514 = (v2852 - v2832)
  t515 = extract<31:0>(v2874)
  t516 = (v2900 + zext<?>(v2894))
  t517 = extract<63:56>(v2986)
  t518 = extract<55:48>(v2986)
  t519 = extract<47:40>(v2986)
  t520 = extract<39:32>(v2986)
  t521 = extract<31:24>(v2986)
  t522 = extract<23:16>(v2986)
  t523 = extract<15:8>(v2986)
  t524 = extract<31:0>(v2912)
  t525 = (v3007 & 0x3ffffff)
  t526 = extract<31:0>((0x220 + v2912))
  t527 = (v3018 & 0x3ffffff)
  t528 = extract<31:0>(v3031)
  t529 = (v3038 & 0x3ffffff)
  t530 = (v3021 - v3010)
  t531 = (extract<31:0>(v3031) + zext<?>(v3051))
  t532 = (0x3ffffff & v3057)
  t533 = (v3066 - v3041)
  t534 = (extract<15:0>(v3088) + zext<?>(v3097))
  t535 = zext<?>(v3120)
  t536 = extract<63:56>(v3222)
  t537 = extract<55:48>(v3222)
  t538 = extract<47:40>(v3222)
  t539 = extract<39:32>(v3222)
  t540 = extract<31:24>(v3222)
  t541 = extract<23:16>(v3222)
  t542 = extract<15:8>(v3222)
  t543 = extract<63:56>(v3235)
  t544 = extract<55:48>(v3235)
  t545 = extract<47:40>(v3235)
  t546 = extract<39:32>(v3235)
  t547 = extract<31:24>(v3235)
  t548 = extract<23:16>(v3235)
  t549 = extract<15:8>(v3235)
  t550 = extract<63:56>(v3261)
  t551 = extract<55:48>(v3261)
  t552 = extract<47:40>(v3261)
  t553 = extract<39:32>(v3261)
  t554 = extract<31:24>(v3261)
  t555 = extract<23:16>(v3261)
  t556 = extract<15:8>(v3261)
  t557 = extract<63:56>(v3313)
  t558 = extract<55:48>(v3313)
  t559 = extract<47:40>(v3313)
  t560 = extract<39:32>(v3313)
  t561 = extract<31:24>(v3313)
  t562 = extract<23:16>(v3313)
  t563 = extract<15:8>(v3313)
  t564 = extract<63:56>(v3339)
  t565 = extract<55:48>(v3339)
  t566 = extract<47:40>(v3339)
  t567 = extract<39:32>(v3339)
  t568 = extract<31:24>(v3339)
  t569 = extract<23:16>(v3339)
  t570 = extract<15:8>(v3339)
  t571 = extract<63:56>(v3365)
  t572 = extract<55:48>(v3365)
  t573 = extract<47:40>(v3365)
  t574 = extract<39:32>(v3365)
  t575 = extract<31:24>(v3365)
  t576 = extract<23:16>(v3365)
  t577 = extract<15:8>(v3365)
  t578 = extract<63:56>(v3378)
  t579 = extract<55:48>(v3378)
  t580 = extract<47:40>(v3378)
  t581 = extract<39:32>(v3378)
  t582 = extract<31:24>(v3378)
  t583 = extract<23:16>(v3378)
  t584 = extract<15:8>(v3378)
  t585 = (v3469 - 0x1)
  t586 = (0xffffffff + zext<?>(v3504))
  t587 = (v3510 - extract<31:0>(v3495))
  t588 = (v3519 + zext<?>(v3537))
  t589 = extract<63:56>(v3690)
  t590 = extract<55:48>(v3690)
  t591 = extract<47:40>(v3690)
  t592 = extract<39:32>(v3690)
  t593 = extract<31:24>(v3690)
  t594 = extract<23:16>(v3690)
  t595 = extract<15:8>(v3690)
  t596 = extract<63:56>(v3561)
  t597 = extract<55:48>(v3561)
  t598 = extract<47:40>(v3561)
  t599 = extract<39:32>(v3561)
  t600 = extract<31:24>(v3561)
  t601 = extract<23:16>(v3561)
  t602 = extract<15:8>(v3561)
  t603 = extract<63:56>(v3679)
  t604 = extract<55:48>(v3679)
  t605 = extract<47:40>(v3679)
  t606 = extract<39:32>(v3679)
  t607 = extract<31:24>(v3679)
  t608 = extract<23:16>(v3679)
  t609 = extract<15:8>(v3679)
  t610 = extract<63:56>(v3794)
  t611 = extract<55:48>(v3794)
  t612 = extract<47:40>(v3794)
  t613 = extract<39:32>(v3794)
  t614 = extract<31:24>(v3794)
  t615 = extract<23:16>(v3794)
  t616 = extract<15:8>(v3794)
  t617 = (extract<31:0>(v3814) & extract<31:0>(v3708))
  t618 = extract<31:24>(v3816)
  t619 = extract<23:16>(v3816)
  t620 = extract<15:8>(v3816)
  t621 = extract<31:0>(v3902)
  t622 = (v3816 & extract<31:0>(v3902))
  t623 = (v4212 - 0x1)
  t624 = (0xffffffff + zext<?>(v4238))
  t625 = (v4244 - extract<31:0>(v2874))
  t626 = (v4262 - v4212)
  t627 = (v4253 + zext<?>(v4271))
  t628 = extract<31:0>(v4427)
  t629 = extract<63:56>(v4293)
  t630 = extract<55:48>(v4293)
  t631 = extract<47:40>(v4293)
  t632 = extract<39:32>(v4293)
  t633 = extract<31:24>(v4293)
  t634 = extract<23:16>(v4293)
  t635 = extract<15:8>(v4293)
  t636 = extract<63:56>(v4389)
  t637 = extract<55:48>(v4389)
  t638 = extract<47:40>(v4389)
  t639 = extract<39:32>(v4389)
  t640 = extract<31:24>(v4389)
  t641 = extract<23:16>(v4389)
  t642 = extract<15:8>(v4389)
  t643 = extract<31:0>(v4534)
  t644 = (v5890 - v2832)
  t645 = (extract<31:0>(v5905) + zext<?>(v5899))
  t646 = extract<63:56>(v5938)
  t647 = extract<55:48>(v5938)
  t648 = extract<47:40>(v5938)
  t649 = extract<39:32>(v5938)
  t650 = extract<31:24>(v5938)
  t651 = extract<23:16>(v5938)
  t652 = extract<15:8>(v5938)
  t653 = (v6365 - v6372)
  t654 = (extract<31:0>(v6409) & extract<31:0>(v6312))
  t655 = extract<63:56>(v6450)
  t656 = extract<55:48>(v6450)
  t657 = extract<47:40>(v6450)
  t658 = extract<39:32>(v6450)
  t659 = extract<31:24>(v6449)
  t660 = extract<23:16>(v6449)
  t661 = extract<15:8>(v6449)
  t662 = (v6816 - v6823)
  t663 = (((v6754 == 1) ? 0x1 : 0x0) & 0x1)
  t664 = zext<?>(v6837)
  t665 = (extract<31:0>(v6835) & v6838)
  t666 = extract<63:56>(v6842)
  t667 = extract<55:48>(v6842)
  t668 = extract<47:40>(v6842)
  t669 = extract<39:32>(v6842)
  t670 = extract<31:24>(v6841)
  t671 = extract<23:16>(v6841)
  t672 = extract<15:8>(v6841)
  t673 = extract<63:56>(v6745)
  t674 = extract<55:48>(v6745)
  t675 = extract<47:40>(v6745)
  t676 = extract<39:32>(v6745)
  t677 = extract<31:24>(v6745)
  t678 = extract<23:16>(v6745)
  t679 = extract<15:8>(v6745)
  t680 = extract<63:56>(v7001)
  t681 = extract<55:48>(v7001)
  t682 = extract<47:40>(v7001)
  t683 = extract<39:32>(v7001)
  t684 = extract<31:24>(v7001)
  t685 = extract<23:16>(v7001)
  t686 = extract<15:8>(v7001)
  t687 = extract<63:56>(v7016)
  t688 = extract<55:48>(v7016)
  t689 = extract<47:40>(v7016)
  t690 = extract<39:32>(v7016)
  t691 = extract<31:24>(v7016)
  t692 = extract<23:16>(v7016)
  t693 = extract<15:8>(v7016)
  t694 = extract<63:56>(v6514)
  t695 = extract<55:48>(v6514)
  t696 = extract<47:40>(v6514)
  t697 = extract<39:32>(v6514)
  t698 = extract<31:24>(v6514)
  t699 = extract<23:16>(v6514)
  t700 = extract<15:8>(v6514)
  t701 = (extract<31:0>(v7511) & extract<31:0>(v4427))
  t702 = extract<63:56>(v7588)
  t703 = extract<55:48>(v7588)
  t704 = extract<47:40>(v7588)
  t705 = extract<39:32>(v7588)
  t706 = extract<31:24>(v7588)
  t707 = extract<23:16>(v7588)
  t708 = extract<15:8>(v7588)
  t709 = extract<63:56>(v7639)
  t710 = extract<55:48>(v7639)
  t711 = extract<47:40>(v7639)
  t712 = extract<39:32>(v7639)
  t713 = extract<31:24>(v7639)
  t714 = extract<23:16>(v7639)
  t715 = extract<15:8>(v7639)
  t716 = extract<63:56>(v7615)
  t717 = extract<55:48>(v7615)
  t718 = extract<47:40>(v7615)
  t719 = extract<39:32>(v7615)
  t720 = extract<31:24>(v7615)
  t721 = extract<23:16>(v7615)
  t722 = extract<15:8>(v7615)
  t723 = extract<63:56>(v7695)
  t724 = extract<55:48>(v7695)
  t725 = extract<47:40>(v7695)
  t726 = extract<39:32>(v7695)
  t727 = extract<31:24>(v7695)
  t728 = extract<23:16>(v7695)
  t729 = extract<15:8>(v7695)
  t730 = extract<63:56>(v7718)
  t731 = extract<55:48>(v7718)
  t732 = extract<47:40>(v7718)
  t733 = extract<39:32>(v7718)
  t734 = extract<31:24>(v7718)
  t735 = extract<23:16>(v7718)
  t736 = extract<15:8>(v7718)
  t737 = extract<63:56>(v7745)
  t738 = extract<55:48>(v7745)
  t739 = extract<47:40>(v7745)
  t740 = extract<39:32>(v7745)
  t741 = extract<31:24>(v7745)
  t742 = extract<23:16>(v7745)
  t743 = extract<15:8>(v7745)
  t744 = extract<63:56>(v7803)
  t745 = extract<55:48>(v7803)
  t746 = extract<47:40>(v7803)
  t747 = extract<39:32>(v7803)
  t748 = extract<31:24>(v7803)
  t749 = extract<23:16>(v7803)
  t750 = extract<15:8>(v7803)
  t751 = extract<63:56>(v7820)
  t752 = extract<55:48>(v7820)
  t753 = extract<47:40>(v7820)
  t754 = extract<39:32>(v7820)
  t755 = extract<31:24>(v7820)
  t756 = extract<23:16>(v7820)
  t757 = extract<15:8>(v7820)
  t758 = extract<63:56>(v7948)
  t759 = extract<55:48>(v7948)
  t760 = extract<47:40>(v7948)
  t761 = extract<39:32>(v7948)
  t762 = extract<31:24>(v7948)
  t763 = extract<23:16>(v7948)
  t764 = extract<15:8>(v7948)
  t765 = extract<63:56>(v7978)
  t766 = extract<55:48>(v7978)
  t767 = extract<47:40>(v7978)
  t768 = extract<39:32>(v7978)
  t769 = extract<31:24>(v7978)
  t770 = extract<23:16>(v7978)
  t771 = extract<15:8>(v7978)
  t772 = extract<63:56>(v8027)
  t773 = extract<55:48>(v8027)
  t774 = extract<47:40>(v8027)
  t775 = extract<39:32>(v8027)
  t776 = extract<31:24>(v8027)
  t777 = extract<23:16>(v8027)
  t778 = extract<15:8>(v8027)
  t779 = extract<63:56>(v8156)
  t780 = extract<55:48>(v8156)
  t781 = extract<47:40>(v8156)
  t782 = extract<39:32>(v8156)
  t783 = extract<31:24>(v8156)
  t784 = extract<23:16>(v8156)
  t785 = extract<15:8>(v8156)
  t786 = extract<63:56>(v8171)
  t787 = extract<55:48>(v8171)
  t788 = extract<47:40>(v8171)
  t789 = extract<39:32>(v8171)
  t790 = extract<63:56>(v8209)
  t791 = extract<55:48>(v8209)
  t792 = extract<47:40>(v8209)
  t793 = extract<39:32>(v8209)
  t794 = extract<31:24>(v8209)
  t795 = extract<23:16>(v8209)
  t796 = extract<15:8>(v8209)
  t797 = extract<63:56>(v8242)
  t798 = extract<55:48>(v8242)
  t799 = extract<47:40>(v8242)
  t800 = extract<39:32>(v8242)
  t801 = extract<31:24>(v8242)
  t802 = extract<23:16>(v8242)
  t803 = extract<15:8>(v8242)
  t804 = extract<63:56>(v8275)
  t805 = extract<55:48>(v8275)
  t806 = extract<47:40>(v8275)
  t807 = extract<39:32>(v8275)
  t808 = extract<31:24>(v8275)
  t809 = extract<23:16>(v8275)
  t810 = extract<15:8>(v8275)
  t811 = extract<63:56>(v8322)
  t812 = extract<55:48>(v8322)
  t813 = extract<47:40>(v8322)
  t814 = extract<39:32>(v8322)
  t815 = extract<31:24>(v8322)
  t816 = extract<23:16>(v8322)
  t817 = extract<15:8>(v8322)
  t818 = extract<63:56>(v8350)
  t819 = extract<55:48>(v8350)
  t820 = extract<47:40>(v8350)
  t821 = extract<39:32>(v8350)
  t822 = extract<31:24>(v8350)
  t823 = extract<23:16>(v8350)
  t824 = extract<15:8>(v8350)
  t825 = extract<63:56>(v8487)
  t826 = extract<55:48>(v8487)
  t827 = extract<47:40>(v8487)
  t828 = extract<39:32>(v8487)
  t829 = extract<31:24>(v8487)
  t830 = extract<23:16>(v8487)
  t831 = extract<15:8>(v8487)
  t832 = extract<63:56>(v8510)
  t833 = extract<55:48>(v8510)
  t834 = extract<47:40>(v8510)
  t835 = extract<39:32>(v8510)
  t836 = extract<31:24>(v8510)
  t837 = extract<23:16>(v8510)
  t838 = extract<15:8>(v8510)
  t839 = extract<63:56>(v8535)
  t840 = extract<55:48>(v8535)
  t841 = extract<47:40>(v8535)
  t842 = extract<39:32>(v8535)
  t843 = extract<31:24>(v8535)
  t844 = extract<23:16>(v8535)
  t845 = extract<15:8>(v8535)
  t846 = extract<63:56>(v8591)
  t847 = extract<55:48>(v8591)
  t848 = extract<47:40>(v8591)
  t849 = extract<39:32>(v8591)
  t850 = extract<31:24>(v8591)
  t851 = extract<23:16>(v8591)
  t852 = extract<15:8>(v8591)
  t853 = extract<63:56>(v8614)
  t854 = extract<55:48>(v8614)
  t855 = extract<47:40>(v8614)
  t856 = extract<39:32>(v8614)
  t857 = extract<31:24>(v8614)
  t858 = extract<23:16>(v8614)
  t859 = extract<15:8>(v8614)
  t860 = extract<63:56>(v8698)
  t861 = extract<55:48>(v8698)
  t862 = extract<47:40>(v8698)
  t863 = extract<39:32>(v8698)
  t864 = extract<31:24>(v8698)
  t865 = extract<23:16>(v8698)
  t866 = extract<15:8>(v8698)
  t867 = extract<63:56>(v8726)
  t868 = extract<55:48>(v8726)
  t869 = extract<47:40>(v8726)
  t870 = extract<39:32>(v8726)
  t871 = extract<31:24>(v8726)
  t872 = extract<23:16>(v8726)
  t873 = extract<15:8>(v8726)
  t874 = extract<63:56>(v8756)
  t875 = extract<55:48>(v8756)
  t876 = extract<47:40>(v8756)
  t877 = extract<39:32>(v8756)
  t878 = extract<31:24>(v8756)
  t879 = extract<23:16>(v8756)
  t880 = extract<15:8>(v8756)
  t881 = extract<63:56>(v8793)
  t882 = extract<55:48>(v8793)
  t883 = extract<47:40>(v8793)
  t884 = extract<39:32>(v8793)
  t885 = extract<63:56>(v8929)
  t886 = extract<55:48>(v8929)
  t887 = extract<47:40>(v8929)
  t888 = extract<39:32>(v8929)
  t889 = extract<31:24>(v8929)
  t890 = extract<23:16>(v8929)
  t891 = extract<15:8>(v8929)
  t892 = extract<63:56>(v8919)
  t893 = extract<55:48>(v8919)
  t894 = extract<47:40>(v8919)
  t895 = extract<39:32>(v8919)
  t896 = extract<31:24>(v8919)
  t897 = extract<23:16>(v8919)
  t898 = extract<15:8>(v8919)
  t899 = extract<63:56>(v9185)
  t900 = extract<55:48>(v9185)
  t901 = extract<47:40>(v9185)
  t902 = extract<39:32>(v9185)
  t903 = extract<31:24>(v9185)
  t904 = extract<23:16>(v9185)
  t905 = extract<15:8>(v9185)
  t906 = extract<63:56>(v9224)
  t907 = extract<55:48>(v9224)
  t908 = extract<47:40>(v9224)
  t909 = extract<39:32>(v9224)
  t910 = extract<31:24>(v9224)
  t911 = extract<23:16>(v9224)
  t912 = extract<15:8>(v9224)
  t913 = extract<63:56>(v9251)
  t914 = extract<55:48>(v9251)
  t915 = extract<47:40>(v9251)
  t916 = extract<39:32>(v9251)
  t917 = extract<31:24>(v9251)
  t918 = extract<23:16>(v9251)
  t919 = extract<15:8>(v9251)
  t920 = extract<63:56>(v9304)
  t921 = extract<55:48>(v9304)
  t922 = extract<47:40>(v9304)
  t923 = extract<39:32>(v9304)
  t924 = extract<31:24>(v9304)
  t925 = extract<23:16>(v9304)
  t926 = extract<15:8>(v9304)
  t927 = extract<63:56>(v9379)
  t928 = extract<55:48>(v9379)
  t929 = extract<47:40>(v9379)
  t930 = extract<39:32>(v9379)
  t931 = extract<31:24>(v9379)
  t932 = extract<23:16>(v9379)
  t933 = extract<15:8>(v9379)
  t934 = extract<63:56>(v9543)
  t935 = extract<55:48>(v9543)
  t936 = extract<47:40>(v9543)
  t937 = extract<39:32>(v9543)
  t938 = extract<31:24>(v9543)
  t939 = extract<23:16>(v9543)
  t940 = extract<15:8>(v9543)
  t941 = extract<63:56>(v9640)
  t942 = extract<55:48>(v9640)
  t943 = extract<47:40>(v9640)
  t944 = extract<39:32>(v9640)
  t945 = extract<31:24>(v9640)
  t946 = extract<23:16>(v9640)
  t947 = extract<15:8>(v9640)
  t948 = extract<63:56>(v9659)
  t949 = extract<55:48>(v9659)
  t950 = extract<47:40>(v9659)
  t951 = extract<39:32>(v9659)
  t952 = extract<31:24>(v9659)
  t953 = extract<23:16>(v9659)
  t954 = extract<15:8>(v9659)
  t955 = extract<63:56>(v9696)
  t956 = extract<55:48>(v9696)
  t957 = extract<47:40>(v9696)
  t958 = extract<39:32>(v9696)
  t959 = extract<31:24>(v9696)
  t960 = extract<23:16>(v9696)
  t961 = extract<15:8>(v9696)
  t962 = extract<63:56>(v9771)
  t963 = extract<55:48>(v9771)
  t964 = extract<47:40>(v9771)
  t965 = extract<39:32>(v9771)
  t966 = extract<31:24>(v9771)
  t967 = extract<23:16>(v9771)
  t968 = extract<15:8>(v9771)
  t969 = extract<7:0>(v9912)
  t970 = (0x2 * extract<7:0>(v9912))
  t971 = (0x3 * extract<7:0>(v9912))
  t972 = (0x4 * extract<7:0>(v9912))
  t973 = (0x5 * extract<7:0>(v9912))
  t974 = (0x6 * extract<7:0>(v9912))
  t975 = (0x7 * extract<7:0>(v9912))
  t976 = (0x8 * extract<7:0>(v9912))
  t977 = (0x9 * extract<7:0>(v9912))
  t978 = (0xa * extract<7:0>(v9912))
  t979 = (0xb * extract<7:0>(v9912))
  t980 = (0xc * extract<7:0>(v9912))
  t981 = (0xd * extract<7:0>(v9912))
  t982 = (0xe * extract<7:0>(v9912))
  t983 = (0xf * extract<7:0>(v9912))
  t984 = (0x10 * extract<7:0>(v9912))
  t985 = (0x11 * extract<7:0>(v9912))
  t986 = (0x12 * extract<7:0>(v9912))
  t987 = (0x13 * extract<7:0>(v9912))
  t988 = (0x14 * extract<7:0>(v9912))
  t989 = (0x15 * extract<7:0>(v9912))
  t990 = (0x16 * extract<7:0>(v9912))
  t991 = (0x17 * extract<7:0>(v9912))
  t992 = (0x18 * extract<7:0>(v9912))
  t993 = (0x19 * extract<7:0>(v9912))
  t994 = (0x1a * extract<7:0>(v9912))
  t995 = (0x1b * extract<7:0>(v9912))
  t996 = (0x1c * extract<7:0>(v9912))
  t997 = (0x1d * extract<7:0>(v9912))
  t998 = (0x1e * extract<7:0>(v9912))
  t999 = (0x1f * extract<7:0>(v9912))
  t1000 = (0x20 * extract<7:0>(v9912))
  t1001 = (0x21 * extract<7:0>(v9912))
  t1002 = (0x22 * extract<7:0>(v9912))
  t1003 = (0x23 * extract<7:0>(v9912))
  t1004 = (0x24 * extract<7:0>(v9912))
  t1005 = (0x25 * extract<7:0>(v9912))
  t1006 = (0x26 * extract<7:0>(v9912))
  t1007 = (0x27 * extract<7:0>(v9912))
  t1008 = (0x28 * extract<7:0>(v9912))
  t1009 = (0x29 * extract<7:0>(v9912))
  t1010 = (0x2a * extract<7:0>(v9912))
  t1011 = (0x2b * extract<7:0>(v9912))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14125b6d9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14208a743: mov rbp, rsp
    rbp = v2770;

    // 0x14208a74d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14208a767: mov rdi, rcx
    rdi = v2811;

    // 0x14208a76e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14208a77d: mov rdx, rcx
    rdx = v2826;

    // 0x14208a780: and rdx, r14
    rdx = t1;

    // 0x14208a787: lea rax, [rcx + 8]
    rax = t2;

    // 0x14208a78b: and rax, r14
    rax = t3;

    // 0x14208a78e: mov rsi, rcx
    rsi = v2826;

    // 0x14208a791: mov r10, rcx
    r10 = v2826;

    // 0x14208a798: shr rsi, 0x29
    rsi = t4;

    // 0x14208a7a6: mov ecx, esi
    rcx = t5;

    // 0x14208a7a8: adc ecx, 0
    rcx = t6;

    // 0x14208a7ab: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14208a7b3: shl rcx, 0x29
    rcx = t7;

    // 0x14208a7be: sub rax, r9
    rax = t8;

    // 0x14208a7c1: add rax, rcx
    rax = t9;

    // 0x14208a7f0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14208a7f8: add rcx, rsi
    rcx = v2984;

    // 0x14208a807: mov edi, edx
    rdi = t10;

    // 0x14208a809: and edi, ecx
    rdi = t11;

    // 0x14208a80b: lea esi, [rdx + 0x220]
    rsi = t12;

    // 0x14208a811: and esi, ecx
    rsi = t13;

    // 0x14208a813: mov r8, rdx
    r8 = v2912;

    // 0x14208a816: shr r8, 0x1a
    r8 = t14;

    // 0x14208a81a: mov ebx, r8d
    rbx = t15;

    // 0x14208a81d: and ebx, ecx
    rbx = t16;

    // 0x14208a821: adc r8d, 0
    r8 = t17;

    // 0x14208a825: and ecx, r8d
    rcx = t18;

    // 0x14208a828: shl r8, 0x1a
    r8 = t19;

    // 0x14208a82c: or rsi, r8
    rsi = t20;

    // 0x14208a82f: shr rdx, 0x34
    rdx = t21;

    // 0x14208a835: adc dx, 0
    rdx = t22;

    // 0x14208a843: and rcx, rsi
    rcx = t23;

    // 0x14208a846: movzx edx, dx
    rdx = t24;

    // 0x14208a849: shl rdx, 0x34
    rdx = t25;

    // 0x14208a84d: or rcx, rdx
    rcx = t26;

    // 0x14208a886: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14208a891: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14208a89d: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14208a8b5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14208a8c4: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14208a8d0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14208a8df: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14208a8eb: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14208a909: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14208a927: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14208a936: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14208a93e: mov rdx, r9
    rdx = v2921;

    // 0x14208a945: sub rdx, rcx
    rdx = t27;

    // 0x14208a948: imul rdx, r15
    rdx = v3384;

    // 0x14208a957: mov rax, rsi
    rax = v3407;

    // 0x14208a95a: sub rax, rcx
    rax = t28;

    // 0x14208a95d: sub rax, rdx
    rax = t29;

    // 0x14208a960: mov rdi, r10
    rdi = v2861;

    // 0x14208a963: sub rdi, rsi
    rdi = t30;

    // 0x14208a966: mov rsi, r11
    rsi = v3382;

    // 0x14208a96c: mov r10, rbx
    r10 = v3378;

    // 0x14208a973: mov r8, rbx
    r8 = v3378;

    // 0x14208a976: neg r8
    r8 = t31;

    // 0x14208a979: and r8, r14
    r8 = t32;

    // 0x14208a97c: mov r12, r14
    r12 = v2828;

    // 0x14208a97f: mov r9, r11
    r9 = v3382;

    // 0x14208a982: sub r9, rbx
    r9 = t33;

    // 0x14208a989: shr r10, 0x29
    r10 = t34;

    // 0x14208a991: adc r11d, -1
    r11 = t35;

    // 0x14208a995: sub r11d, r10d
    r11 = t36;

    // 0x14208a998: and r9, r14
    r9 = t37;

    // 0x14208a99e: adc r11d, 0
    r11 = t38;

    // 0x14208a9a2: lea r8, [rdx + rcx]
    r8 = t39;

    // 0x14208a9a6: shl r11, 0x29
    r11 = t40;

    // 0x14208a9aa: or r11, r9
    r11 = t41;

    // 0x14208a9b7: mov rsi, r11
    rsi = v3561;

    // 0x14208a9ba: xor rsi, rdx
    rsi = t42;

    // 0x14208a9bd: imul rsi, rdx
    rsi = t43;

    // 0x14208a9c1: mov rcx, rsi
    rcx = v3579;

    // 0x14208a9c4: shr rcx, 0x3c
    rcx = t44;

    // 0x14208a9c8: mov r9, rsi
    r9 = v3579;

    // 0x14208a9cb: shr r9, 0x20
    r9 = t45;

    // 0x14208a9cf: shr r9, cl
    r9 = t46;

    // 0x14208a9d2: xor r9, rsi
    r9 = t47;

    // 0x14208a9d5: mov rbx, r9
    rbx = v3608;

    // 0x14208a9e2: mov r9, r11
    r9 = v3561;

    // 0x14208a9e5: xor r9, rsi
    r9 = t48;

    // 0x14208a9e8: imul r9, rsi
    r9 = t49;

    // 0x14208a9ec: mov rcx, r9
    rcx = v3628;

    // 0x14208a9ef: shr rcx, 0x3c
    rcx = t50;

    // 0x14208a9f3: mov r10, r9
    r10 = v3628;

    // 0x14208a9f6: shr r10, 0x20
    r10 = t51;

    // 0x14208a9fa: shr r10, cl
    r10 = t52;

    // 0x14208a9fd: imul rbx, rdx
    rbx = t53;

    // 0x14208aa01: xor r10, r9
    r10 = t54;

    // 0x14208aa04: imul r10, rsi
    r10 = t55;

    // 0x14208aa08: xor r10, rbx
    r10 = t56;

    // 0x14208aa0b: mov r9, rbx
    r9 = v3657;

    // 0x14208aa1a: xor rcx, r10
    rcx = t57;

    // 0x14208aa21: sete sil
    rsi = t58;

    // 0x14208aa2f: mov rbx, r11
    rbx = v3561;

    // 0x14208aa39: mov r10, r11
    r10 = v3561;

    // 0x14208aa3c: xor r10, rdx
    r10 = t59;

    // 0x14208aa3f: imul r10, rdx
    r10 = t60;

    // 0x14208aa43: mov rcx, r10
    rcx = v3734;

    // 0x14208aa46: shr rcx, 0x3c
    rcx = t61;

    // 0x14208aa4a: mov r11, r10
    r11 = v3734;

    // 0x14208aa4d: shr r11, 0x20
    r11 = t62;

    // 0x14208aa51: shr r11, cl
    r11 = t63;

    // 0x14208aa54: xor r11, r10
    r11 = t64;

    // 0x14208aa57: imul r11, rdx
    r11 = t65;

    // 0x14208aa5b: xor r11, r9
    r11 = t66;

    // 0x14208aa6f: xor rcx, r11
    rcx = t67;

    // 0x14208aa7b: sete cl
    rcx = t68;

    // 0x14208aa7e: and ecx, esi
    rcx = t69;

    // 0x14208aa80: mov r14d, ecx
    r14 = t69;

    // 0x14208aa93: mov r10, rbx
    r10 = v3712;

    // 0x14208aa96: xor r10, rsi
    r10 = t70;

    // 0x14208aa99: imul r10, rsi
    r10 = t71;

    // 0x14208aa9d: mov rcx, r10
    rcx = v3844;

    // 0x14208aaa0: shr rcx, 0x3c
    rcx = t72;

    // 0x14208aaa4: mov r11, r10
    r11 = v3844;

    // 0x14208aaa7: shr r11, 0x20
    r11 = t73;

    // 0x14208aaab: shr r11, cl
    r11 = t74;

    // 0x14208aaae: xor r11, r10
    r11 = t75;

    // 0x14208aab1: imul r11, rsi
    r11 = t76;

    // 0x14208aab5: xor r11, r9
    r11 = t77;

    // 0x14208aac2: xor rsi, r11
    rsi = t78;

    // 0x14208aaca: sete dl
    rdx = t79;

    // 0x14208aad0: mov ecx, r14d
    rcx = t69;

    // 0x14208aad3: and ecx, edx
    rcx = t80;

    // 0x14208aad5: imul rdi, rcx
    rdi = t81;

    // 0x14208aad9: add rdi, rax
    rdi = t82;

    // 0x14208aadc: mov r14, qword ptr [rbp - 0x10]
    r14 = v2811;

    // 0x14208aafc: mov rdi, qword ptr [rbp - 8]
    rdi = v3274;

    // 0x14208ab1b: imul r10, r15
    r10 = v3983;

    // 0x14208ab26: mov r9, r13
    r9 = v3989;

    // 0x14208ab2c: mov rdx, rdi
    rdx = v3952;

    // 0x14208ab2f: mov rdi, r11
    rdi = v3939;

    // 0x14208ab32: mov r15, r12
    r15 = v3476;

    // 0x14208ab3c: mov r12, rdi
    r12 = v4003;

    // 0x14208ab58: or r12, rbx
    r12 = v4029;

    // 0x14208ab5b: mov r11, r12
    r11 = v4066;

    // 0x14208ab61: imul r11, rcx
    r11 = t83;

    // 0x14208ab65: mov rbx, r9
    rbx = v3993;

    // 0x14208ab72: add r8, r11
    r8 = t84;

    // 0x14208ab78: mov rdi, rdx
    rdi = v4001;

    // 0x14208ab82: add rax, r8
    rax = v4134;

    // 0x14208aba1: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x14208aba8: mov rcx, rbx
    rcx = v4087;

    // 0x14208abbb: mov rax, qword ptr [rbp - 0x28]
    rax = v2826;

    // 0x14208abbf: mov rcx, rax
    rcx = v4200;

    // 0x14208abc2: neg rcx
    rcx = t85;

    // 0x14208abc5: and rcx, r15
    rcx = t86;

    // 0x14208abc8: mov r10, rdx
    r10 = v4156;

    // 0x14208abcb: sub r10, rax
    r10 = t87;

    // 0x14208abd6: adc edx, -1
    rdx = t88;

    // 0x14208abd9: sub edx, dword ptr [rbp - 0xb8]
    rdx = t89;

    // 0x14208abdf: and r10, r15
    r10 = t90;

    // 0x14208abe5: adc edx, 0
    rdx = t91;

    // 0x14208abe8: shl rdx, 0x29
    rdx = t92;

    // 0x14208abec: or rdx, r10
    rdx = t93;

    // 0x14208abf9: mov r11, rdx
    r11 = v4293;

    // 0x14208abfc: xor r11, r10
    r11 = t94;

    // 0x14208abff: imul r11, r10
    r11 = t95;

    // 0x14208ac03: mov rcx, r11
    rcx = v4311;

    // 0x14208ac06: shr rcx, 0x3c
    rcx = t96;

    // 0x14208ac0a: mov rbx, r11
    rbx = v4311;

    // 0x14208ac0d: shr rbx, 0x20
    rbx = t97;

    // 0x14208ac11: shr rbx, cl
    rbx = t98;

    // 0x14208ac14: xor rbx, r11
    rbx = t99;

    // 0x14208ac17: mov r15, rbx
    r15 = v4340;

    // 0x14208ac24: mov rbx, rdx
    rbx = v4293;

    // 0x14208ac27: xor rbx, r11
    rbx = t100;

    // 0x14208ac2a: imul rbx, r11
    rbx = t101;

    // 0x14208ac2e: mov rcx, rbx
    rcx = v4360;

    // 0x14208ac31: shr rcx, 0x3c
    rcx = t102;

    // 0x14208ac35: mov r14, rbx
    r14 = v4360;

    // 0x14208ac38: shr r14, 0x20
    r14 = t103;

    // 0x14208ac3c: shr r14, cl
    r14 = t104;

    // 0x14208ac3f: imul r15, r10
    r15 = t105;

    // 0x14208ac43: xor r14, rbx
    r14 = t106;

    // 0x14208ac46: imul r14, r11
    r14 = t107;

    // 0x14208ac4a: xor r14, r15
    r14 = t108;

    // 0x14208ac59: xor r10, r14
    r10 = t109;

    // 0x14208ac5c: sete cl
    rcx = t110;

    // 0x14208ac6f: mov rbx, rdx
    rbx = v4293;

    // 0x14208ac79: xor rbx, r11
    rbx = t111;

    // 0x14208ac7c: imul rbx, r11
    rbx = t112;

    // 0x14208ac80: mov rcx, rbx
    rcx = v4458;

    // 0x14208ac83: shr rcx, 0x3c
    rcx = t113;

    // 0x14208ac87: mov r14, rbx
    r14 = v4458;

    // 0x14208ac8a: shr r14, 0x20
    r14 = t114;

    // 0x14208ac8e: shr r14, cl
    r14 = t115;

    // 0x14208ac91: xor r14, rbx
    r14 = t116;

    // 0x14208ac94: imul r14, r11
    r14 = t117;

    // 0x14208ac98: xor r14, r15
    r14 = t118;

    // 0x14208ac9b: mov rax, r15
    rax = v4389;

    // 0x14208acb1: xor r11, r14
    r11 = t119;

    // 0x14208acb4: sete cl
    rcx = t120;

    // 0x14208acc7: xor rdx, rbx
    rdx = t121;

    // 0x14208acca: imul rdx, rbx
    rdx = t122;

    // 0x14208acce: mov rcx, rdx
    rcx = v4552;

    // 0x14208acd1: shr rcx, 0x3c
    rcx = t123;

    // 0x14208acd5: mov r15, rdx
    r15 = v4552;

    // 0x14208acd8: shr r15, 0x20
    r15 = t124;

    // 0x14208acdc: shr r15, cl
    r15 = t125;

    // 0x14208acdf: xor r15, rdx
    r15 = t126;

    // 0x14208ace2: imul r15, rbx
    r15 = t127;

    // 0x14208ace6: xor r15, rax
    r15 = t128;

    // 0x14208acf5: xor rcx, r15
    rcx = t129;

    // 0x14208acf8: sete al
    rax = t130;

    // 0x14208ad02: or rsi, qword ptr [rbp - 0x48]
    rsi = t131;

    // 0x14208ad06: or rsi, qword ptr [rbp - 0x18]
    rsi = t132;

    // 0x14208ad0a: or rsi, r10
    rsi = t133;

    // 0x14208ad0d: or rsi, r11
    rsi = t134;

    // 0x14208ad12: or rsi, rcx
    rsi = t135;

    // 0x14208ad15: setne al
    rax = t136;

    // 0x14208ad18: mov rdx, rax
    rdx = v4670;

    // 0x14208ad1b: mov rsi, rdi
    rsi = v4132;

    // 0x14208ad1e: mov rcx, rdi
    rcx = v4132;

    // 0x14208ad3b: imul r8, rdx
    r8 = t137;

    // 0x14208ad3f: mov rdi, rdx
    rdi = v4672;

    // 0x14208ad46: add rax, r8
    rax = t138;

    // 0x14208ad49: mov r8, rax
    r8 = v4723;

    // 0x14208ad76: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4761;

    // 0x14208ad9b: imul rcx, rdi
    rcx = t139;

    // 0x14208ad9f: add rdx, rcx
    rdx = t140;

    // 0x14208ada2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2811;

    // 0x14208adaa: add rdx, rax
    rdx = v4781;

    // 0x14208adb6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3300;

    // 0x14208adba: mov r9, rdx
    r9 = v4856;

    // 0x14208adce: mov rax, r14
    rax = v4881;

    // 0x14208addc: mov rcx, rdi
    rcx = v4894;

    // 0x14208adee: add rcx, r10
    rcx = v4907;

    // 0x14208adf1: mov r12, rcx
    r12 = v4922;

    // 0x14208adf4: add rcx, rax
    rcx = v4887;

    // 0x14208ae3b: mov rsi, r8
    rsi = v4964;

    // 0x14208ae92: mov rax, qword ptr [rbp - 0x78]
    rax = v3300;

    // 0x14208aea5: mov rdx, r8
    rdx = v4964;

    // 0x14208af18: mov r12, qword ptr [rbp - 0x108]
    r12 = v4003;

    // 0x14208af1f: sub rax, r12
    rax = v5425;

    // 0x14208af22: mov r13, qword ptr [rbp - 0x30]
    r13 = v3196;

    // 0x14208af26: imul rax, r13
    rax = v5445;

    // 0x14208af2a: mov r8, qword ptr [rbp - 0x70]
    r8 = v3378;

    // 0x14208af2e: sub r8, r12
    r8 = v5459;

    // 0x14208af31: sub r8, rax
    r8 = t141;

    // 0x14208af34: add rax, r12
    rax = v5455;

    // 0x14208af37: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2811;

    // 0x14208af3f: add r8, rax
    r8 = v5477;

    // 0x14208af4c: mov r15, qword ptr [rbp - 0x60]
    r15 = v4156;

    // 0x14208af50: mov rsi, r15
    rsi = v5501;

    // 0x14208af53: xor rsi, rdx
    rsi = v5499;

    // 0x14208af5a: mov rcx, rsi
    rcx = v5512;

    // 0x14208af61: mov r14, rsi
    r14 = v5512;

    // 0x14208af75: mov r9, r15
    r9 = v5501;

    // 0x14208af78: xor r9, rdi
    r9 = v5541;

    // 0x14208af7f: mov rcx, r9
    rcx = v5552;

    // 0x14208af86: mov r10, r9
    r10 = v5552;

    // 0x14208afb8: mov rsi, r15
    rsi = v5501;

    // 0x14208afbb: xor rsi, rdx
    rsi = v5619;

    // 0x14208afc2: mov rcx, rsi
    rcx = v5630;

    // 0x14208afc9: mov rdi, rsi
    rdi = v5630;

    // 0x14208b005: mov rax, qword ptr [rbp - 0x68]
    rax = v3993;

    // 0x14208b00e: or rcx, r9
    rcx = v5612;

    // 0x14208b01f: mov r10, r15
    r10 = v5501;

    // 0x14208b022: xor r10, r9
    r10 = v5731;

    // 0x14208b029: mov rcx, r10
    rcx = v5742;

    // 0x14208b030: mov r11, r10
    r11 = v5742;

    // 0x14208b058: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4940;

    // 0x14208b078: imul rax, r12
    rax = v5707;

    // 0x14208b086: imul rdx, r13
    rdx = v5856;

    // 0x14208b08d: mov r10, qword ptr [rbp - 0x28]
    r10 = v2826;

    // 0x14208b091: lea rcx, [r10 + 0x120]
    rcx = t142;

    // 0x14208b0a2: and rcx, rax
    rcx = t143;

    // 0x14208b0a9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2874;

    // 0x14208b0b0: adc esi, 0
    rsi = t144;

    // 0x14208b0bd: mov rax, qword ptr [rbp - 0x50]
    rax = v4835;

    // 0x14208b0c5: shl rsi, 0x29
    rsi = t145;

    // 0x14208b0c9: or rsi, rcx
    rsi = t146;

    // 0x14208b0da: sub rax, rsi
    rax = t147;

    // 0x14208b0dd: imul rax, qword ptr [rbp - 0x18]
    rax = t148;

    // 0x14208b0e2: mov rcx, rsi
    rcx = v5938;

    // 0x14208b0e5: sub rcx, r9
    rcx = t149;

    // 0x14208b0e8: add rax, rcx
    rax = t150;

    // 0x14208b0f5: mov r9, r10
    r9 = v5884;

    // 0x14208b0f8: mov r8, r10
    r8 = v5884;

    // 0x14208b0fb: xor r9, rsi
    r9 = t151;

    // 0x14208b0fe: imul r9, rsi
    r9 = t152;

    // 0x14208b102: mov rcx, r9
    rcx = v6001;

    // 0x14208b105: shr rcx, 0x3c
    rcx = t153;

    // 0x14208b109: mov rdx, r9
    rdx = v6001;

    // 0x14208b10c: shr rdx, 0x20
    rdx = t154;

    // 0x14208b110: shr rdx, cl
    rdx = t155;

    // 0x14208b11d: mov r11, r8
    r11 = v5992;

    // 0x14208b120: xor r11, r10
    r11 = t156;

    // 0x14208b123: imul r11, r10
    r11 = t157;

    // 0x14208b127: mov rcx, r11
    rcx = v6041;

    // 0x14208b12a: shr rcx, 0x3c
    rcx = t158;

    // 0x14208b12e: mov r13, r11
    r13 = v6041;

    // 0x14208b131: shr r13, 0x20
    r13 = t159;

    // 0x14208b135: shr r13, cl
    r13 = t160;

    // 0x14208b138: xor rdx, r9
    rdx = t161;

    // 0x14208b13b: imul rdx, rsi
    rdx = t162;

    // 0x14208b13f: xor r13, r11
    r13 = t163;

    // 0x14208b142: imul r13, r10
    r13 = t164;

    // 0x14208b150: mov r9, r8
    r9 = v5992;

    // 0x14208b153: xor r9, rsi
    r9 = t165;

    // 0x14208b156: imul r9, rsi
    r9 = t166;

    // 0x14208b15a: mov rcx, r9
    rcx = v6103;

    // 0x14208b15d: shr rcx, 0x3c
    rcx = t167;

    // 0x14208b161: mov r10, r9
    r10 = v6103;

    // 0x14208b164: shr r10, 0x20
    r10 = t168;

    // 0x14208b168: shr r10, cl
    r10 = t169;

    // 0x14208b16b: xor r10, r9
    r10 = t170;

    // 0x14208b16e: imul r10, rsi
    r10 = t171;

    // 0x14208b17d: xor r13, rdx
    r13 = t172;

    // 0x14208b18a: add r9, r13
    r9 = t173;

    // 0x14208b18d: xor r10, rdx
    r10 = t174;

    // 0x14208b19c: xor rsi, r10
    rsi = t175;

    // 0x14208b19f: setne cl
    rcx = t176;

    // 0x14208b1b0: mov r11, r8
    r11 = v5992;

    // 0x14208b1b3: xor r11, r10
    r11 = t177;

    // 0x14208b1b6: imul r11, r10
    r11 = t178;

    // 0x14208b1ba: mov rcx, r11
    rcx = v6222;

    // 0x14208b1bd: shr rcx, 0x3c
    rcx = t179;

    // 0x14208b1c1: mov rbx, r11
    rbx = v6222;

    // 0x14208b1c4: shr rbx, 0x20
    rbx = t180;

    // 0x14208b1c8: shr rbx, cl
    rbx = t181;

    // 0x14208b1cb: xor rbx, r11
    rbx = t182;

    // 0x14208b1ce: imul rbx, r10
    rbx = t183;

    // 0x14208b1d2: xor rbx, rdx
    rbx = t184;

    // 0x14208b1e2: xor rcx, rbx
    rcx = t185;

    // 0x14208b1e5: setne r10b
    r10 = t186;

    // 0x14208b1ef: or rcx, rsi
    rcx = t187;

    // 0x14208b1f2: sete bl
    rbx = t188;

    // 0x14208b1ff: mov r11, r8
    r11 = v5992;

    // 0x14208b202: xor r11, rsi
    r11 = t189;

    // 0x14208b205: imul r11, rsi
    r11 = t190;

    // 0x14208b209: mov rcx, r11
    rcx = v6325;

    // 0x14208b20c: shr rcx, 0x3c
    rcx = t191;

    // 0x14208b210: mov r10, r11
    r10 = v6325;

    // 0x14208b213: shr r10, 0x20
    r10 = t192;

    // 0x14208b217: shr r10, cl
    r10 = t193;

    // 0x14208b21a: xor r10, r11
    r10 = t194;

    // 0x14208b21d: imul r10, rsi
    r10 = t195;

    // 0x14208b221: xor r10, rdx
    r10 = t196;

    // 0x14208b236: setne dl
    rdx = t197;

    // 0x14208b23d: sete r11b
    r11 = t198;

    // 0x14208b24b: xor r15, rdx
    r15 = v6411;

    // 0x14208b252: mov rcx, r15
    rcx = v6420;

    // 0x14208b259: mov rsi, r15
    rsi = v6420;

    // 0x14208b263: and r11d, ebx
    r11 = t199;

    // 0x14208b274: imul r9, r11
    r9 = t200;

    // 0x14208b278: mov rcx, rsi
    rcx = v6479;

    // 0x14208b27b: sub rcx, r9
    rcx = t201;

    // 0x14208b288: add rax, rcx
    rax = t202;

    // 0x14208b28b: imul rax, r12
    rax = v6502;

    // 0x14208b28f: add rax, r9
    rax = t203;

    // 0x14208b29c: mov r15, qword ptr [rbp - 0x70]
    r15 = v3378;

    // 0x14208b2a0: mov r9, r15
    r9 = v6524;

    // 0x14208b2a3: xor r9, r10
    r9 = t204;

    // 0x14208b2a6: imul r9, r10
    r9 = t205;

    // 0x14208b2aa: mov rcx, r9
    rcx = v6535;

    // 0x14208b2ad: shr rcx, 0x3c
    rcx = t206;

    // 0x14208b2b1: mov rdx, r9
    rdx = v6535;

    // 0x14208b2b4: shr rdx, 0x20
    rdx = t207;

    // 0x14208b2b8: shr rdx, cl
    rdx = t208;

    // 0x14208b2bb: xor rdx, r9
    rdx = t209;

    // 0x14208b2c8: mov rbx, r15
    rbx = v6524;

    // 0x14208b2cb: xor rbx, r11
    rbx = t210;

    // 0x14208b2ce: imul rbx, r11
    rbx = t211;

    // 0x14208b2d2: mov rcx, rbx
    rcx = v6582;

    // 0x14208b2d5: shr rcx, 0x3c
    rcx = t212;

    // 0x14208b2d9: mov r9, rbx
    r9 = v6582;

    // 0x14208b2dc: shr r9, 0x20
    r9 = t213;

    // 0x14208b2e0: shr r9, cl
    r9 = t214;

    // 0x14208b2e3: imul rdx, r10
    rdx = t215;

    // 0x14208b2e7: xor r9, rbx
    r9 = t216;

    // 0x14208b2ea: imul r9, r11
    r9 = t217;

    // 0x14208b2ee: xor rdx, r9
    rdx = t218;

    // 0x14208b2fb: mov r11, r15
    r11 = v6524;

    // 0x14208b2fe: xor r11, r10
    r11 = t219;

    // 0x14208b301: imul r11, r10
    r11 = t220;

    // 0x14208b305: mov rcx, r11
    rcx = v6644;

    // 0x14208b308: shr rcx, 0x3c
    rcx = t221;

    // 0x14208b30c: mov rbx, r11
    rbx = v6644;

    // 0x14208b30f: shr rbx, 0x20
    rbx = t222;

    // 0x14208b313: shr rbx, cl
    rbx = t223;

    // 0x14208b320: xor rcx, rdx
    rcx = t224;

    // 0x14208b323: xor rbx, r11
    rbx = t225;

    // 0x14208b326: imul rbx, r10
    rbx = t226;

    // 0x14208b32a: xor rbx, r9
    rbx = t227;

    // 0x14208b337: xor rdx, rbx
    rdx = t228;

    // 0x14208b33a: mov r10, qword ptr [rbp - 0x30]
    r10 = v3196;

    // 0x14208b341: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x14208b352: sub r12, rax
    r12 = t229;

    // 0x14208b35d: imul r12, r11
    r12 = v6724;

    // 0x14208b361: or rdx, rcx
    rdx = t230;

    // 0x14208b364: sete dl
    rdx = t231;

    // 0x14208b367: and dl, r10b
    rdx = t232;

    // 0x14208b374: mov r11, r15
    r11 = v6524;

    // 0x14208b377: xor r11, r10
    r11 = t233;

    // 0x14208b37a: imul r11, r10
    r11 = t234;

    // 0x14208b37e: mov rcx, r11
    rcx = v6776;

    // 0x14208b381: shr rcx, 0x3c
    rcx = t235;

    // 0x14208b385: mov rbx, r11
    rbx = v6776;

    // 0x14208b388: shr rbx, 0x20
    rbx = t236;

    // 0x14208b38c: shr rbx, cl
    rbx = t237;

    // 0x14208b38f: xor rbx, r11
    rbx = t238;

    // 0x14208b392: imul rbx, r10
    rbx = t239;

    // 0x14208b396: xor rbx, r9
    rbx = t240;

    // 0x14208b3ac: sete r10b
    r10 = t241;

    // 0x14208b3b0: movzx ecx, dl
    rcx = t242;

    // 0x14208b3b3: and r10d, ecx
    r10 = t243;

    // 0x14208b3b6: mov rbx, r10
    rbx = v6842;

    // 0x14208b3ca: mov r11, r15
    r11 = v6524;

    // 0x14208b3cd: xor r11, r10
    r11 = t244;

    // 0x14208b3d0: imul r11, r10
    r11 = t245;

    // 0x14208b3d4: mov rcx, r11
    rcx = v6873;

    // 0x14208b3d7: shr rcx, 0x3c
    rcx = t246;

    // 0x14208b3db: mov rdx, r11
    rdx = v6873;

    // 0x14208b3de: shr rdx, 0x20
    rdx = t247;

    // 0x14208b3e2: shr rdx, cl
    rdx = t248;

    // 0x14208b3e5: xor rdx, r11
    rdx = t249;

    // 0x14208b3e8: imul rdx, r10
    rdx = t250;

    // 0x14208b3ec: xor rdx, r9
    rdx = t251;

    // 0x14208b3ef: mov rcx, rdx
    rcx = v6913;

    // 0x14208b3f2: sub rcx, rax
    rcx = t252;

    // 0x14208b3f9: sub rcx, r12
    rcx = t253;

    // 0x14208b406: add r15, rcx
    r15 = t254;

    // 0x14208b413: mov r14, qword ptr [rbp - 0x108]
    r14 = v4003;

    // 0x14208b41a: mov r10, r14
    r10 = v6961;

    // 0x14208b41d: xor r10, r9
    r10 = v6959;

    // 0x14208b424: mov rcx, r10
    rcx = v6972;

    // 0x14208b42b: mov r11, r10
    r11 = v6972;

    // 0x14208b435: imul r15, rbx
    r15 = t255;

    // 0x14208b440: lea rcx, [r12 + r15]
    rcx = t256;

    // 0x14208b448: add rcx, rax
    rcx = t257;

    // 0x14208b45c: sub r12, rcx
    r12 = t258;

    // 0x14208b470: mov rbx, r14
    rbx = v6961;

    // 0x14208b473: mov r15, r14
    r15 = v6961;

    // 0x14208b476: xor rbx, r10
    rbx = v7069;

    // 0x14208b47d: mov rcx, rbx
    rcx = v7082;

    // 0x14208b484: mov r9, rbx
    r9 = v7082;

    // 0x14208b4af: xor r14, rbx
    r14 = v7138;

    // 0x14208b4b6: mov rcx, r14
    rcx = v7147;

    // 0x14208b4bd: mov r11, r14
    r11 = v7147;

    // 0x14208b4db: mov r14, r15
    r14 = v7073;

    // 0x14208b4de: xor r14, rbx
    r14 = v7194;

    // 0x14208b4e5: mov rcx, r14
    rcx = v7205;

    // 0x14208b4ec: mov r15, r14
    r15 = v7205;

    // 0x14208b51d: mov r10, qword ptr [rbp - 0x10]
    r10 = v2811;

    // 0x14208b551: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2965;

    // 0x14208b55f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6143;

    // 0x14208b566: add rcx, qword ptr [r9 + rdi]
    rcx = v5443;

    // 0x14208b571: mov ecx, dword ptr [rbp - 0x100]
    rcx = t69;

    // 0x14208b589: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3561;

    // 0x14208b590: xor r10, r9
    r10 = t259;

    // 0x14208b593: imul r10, r9
    r10 = t260;

    // 0x14208b597: mov rcx, r10
    rcx = v7390;

    // 0x14208b59a: shr rcx, 0x3c
    rcx = t261;

    // 0x14208b59e: mov rdi, r10
    rdi = v7390;

    // 0x14208b5a1: shr rdi, 0x20
    rdi = t262;

    // 0x14208b5a5: shr rdi, cl
    rdi = t263;

    // 0x14208b5a8: xor rdi, r10
    rdi = t264;

    // 0x14208b5ab: imul rdi, r9
    rdi = t265;

    // 0x14208b5af: xor rdi, qword ptr [rbp - 0x90]
    rdi = t266;

    // 0x14208b5b6: mov rcx, rdi
    rcx = v7430;

    // 0x14208b5b9: sub rcx, rax
    rcx = t267;

    // 0x14208b5bc: sub rcx, qword ptr [rbp - 0x20]
    rcx = t268;

    // 0x14208b5c0: mov r15, qword ptr [rbp - 0xc8]
    r15 = v7001;

    // 0x14208b5c7: sub rcx, r15
    rcx = t269;

    // 0x14208b5ca: sub rcx, r12
    rcx = v7457;

    // 0x14208b5d7: add r14, rcx
    r14 = t270;

    // 0x14208b5e4: mov r10d, dword ptr [rbp - 0xe8]
    r10 = t271;

    // 0x14208b5ee: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4615;

    // 0x14208b5f5: and ecx, dword ptr [rbp - 0xf8]
    rcx = t272;

    // 0x14208b5fe: mov rbx, rcx
    rbx = v7521;

    // 0x14208b612: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4293;

    // 0x14208b619: xor r11, r10
    r11 = t273;

    // 0x14208b61c: imul r11, r10
    r11 = t274;

    // 0x14208b620: mov rcx, r11
    rcx = v7552;

    // 0x14208b623: shr rcx, 0x3c
    rcx = t275;

    // 0x14208b627: mov rax, r11
    rax = v7552;

    // 0x14208b62a: shr rax, 0x20
    rax = t276;

    // 0x14208b62e: shr rax, cl
    rax = t277;

    // 0x14208b631: xor rax, r11
    rax = t278;

    // 0x14208b634: imul rax, r10
    rax = t279;

    // 0x14208b646: add r10, r13
    r10 = t280;

    // 0x14208b649: mov r9, qword ptr [rbp - 0x28]
    r9 = v6450;

    // 0x14208b64d: imul r10, r9
    r10 = t281;

    // 0x14208b651: sub rsi, r10
    rsi = t282;

    // 0x14208b65e: add r8, rsi
    r8 = t283;

    // 0x14208b661: mov r11, qword ptr [rbp - 0x58]
    r11 = v5818;

    // 0x14208b665: imul r8, r11
    r8 = v7629;

    // 0x14208b670: mov rsi, r10
    rsi = v7615;

    // 0x14208b67a: sub rdx, r10
    rdx = t284;

    // 0x14208b67d: sub rdx, r8
    rdx = t285;

    // 0x14208b68a: add rcx, rdx
    rcx = t286;

    // 0x14208b68d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6842;

    // 0x14208b694: imul rcx, r10
    rcx = t287;

    // 0x14208b6a9: imul rax, r9
    rax = t288;

    // 0x14208b6ad: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3287;

    // 0x14208b6b4: add rax, rdx
    rax = t289;

    // 0x14208b6be: sub rdx, rsi
    rdx = t290;

    // 0x14208b6c1: lea rax, [r8 + rcx]
    rax = t291;

    // 0x14208b6cc: sub rdx, rax
    rdx = t292;

    // 0x14208b6d9: add r13, rdx
    r13 = t293;

    // 0x14208b6dc: add rdx, rdi
    rdx = t294;

    // 0x14208b6df: mov r9, qword ptr [rbp - 0x38]
    r9 = v2792;

    // 0x14208b6f9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7588;

    // 0x14208b6fd: xor rcx, qword ptr [rbp - 0x88]
    rcx = t295;

    // 0x14208b708: mov rax, qword ptr [rbp - 0xd0]
    rax = v6514;

    // 0x14208b70f: sub rcx, rax
    rcx = t296;

    // 0x14208b712: add rcx, rdi
    rcx = t297;

    // 0x14208b715: sub rcx, qword ptr [rbp - 0x20]
    rcx = t298;

    // 0x14208b719: sub rcx, r15
    rcx = t299;

    // 0x14208b724: sub rcx, r12
    rcx = v7864;

    // 0x14208b727: sub rcx, r14
    rcx = v7876;

    // 0x14208b734: add rsi, rcx
    rsi = t300;

    // 0x14208b737: add rax, qword ptr [rbp - 0x158]
    rax = t301;

    // 0x14208b73e: add rax, qword ptr [rbp - 0x50]
    rax = t302;

    // 0x14208b742: add rax, r12
    rax = v7910;

    // 0x14208b745: add rax, r14
    rax = v7918;

    // 0x14208b752: add rcx, rax
    rcx = t303;

    // 0x14208b759: add rcx, rsi
    rcx = v7936;

    // 0x14208b760: mov rax, qword ptr [rbp - 0x68]
    rax = v6285;

    // 0x14208b764: or rax, qword ptr [rbp - 0x18]
    rax = t304;

    // 0x14208b768: mov r14, qword ptr [rbp - 8]
    r14 = v6198;

    // 0x14208b76c: or r14, rax
    r14 = t305;

    // 0x14208b781: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3222;

    // 0x14208b788: imul rsi, r8
    rsi = t306;

    // 0x14208b78c: or r14, r11
    r14 = t307;

    // 0x14208b78f: mov rax, r11
    rax = v7637;

    // 0x14208b792: imul r14, r8
    r14 = t308;

    // 0x14208b7a0: mov r11, r14
    r11 = v8015;

    // 0x14208b7a3: imul r11, rdi
    r11 = t309;

    // 0x14208b7a7: add r11, rsi
    r11 = t310;

    // 0x14208b7b1: imul r14, rcx
    r14 = t311;

    // 0x14208b7b9: imul r15, r8
    r15 = t312;

    // 0x14208b7bd: imul r8, rdi
    r8 = t313;

    // 0x14208b7c1: add r15, r14
    r15 = t314;

    // 0x14208b7c4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3313;

    // 0x14208b7cb: lea r12, [r15 + rcx]
    r12 = t315;

    // 0x14208b7cf: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6732;

    // 0x14208b7d3: imul r12, rbx
    r12 = v8070;

    // 0x14208b7d7: sub r14, r12
    r14 = t316;

    // 0x14208b7da: add r14, r8
    r14 = t317;

    // 0x14208b809: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3155;

    // 0x14208b80d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7288;

    // 0x14208b814: or rdi, rsi
    rdi = v8138;

    // 0x14208b817: or rdi, rcx
    rdi = v8129;

    // 0x14208b81a: mov rcx, r14
    rcx = v8086;

    // 0x14208b81d: imul rcx, r10
    rcx = t318;

    // 0x14208b828: or rdi, r10
    rdi = v7693;

    // 0x14208b839: mov r8, qword ptr [rbp - 0x28]
    r8 = v6450;

    // 0x14208b83d: imul rcx, r8
    rcx = t319;

    // 0x14208b84b: add rdi, rcx
    rdi = t320;

    // 0x14208b84e: mov r9, rax
    r9 = v8013;

    // 0x14208b851: imul rdi, rax
    rdi = v8199;

    // 0x14208b85c: sub rcx, rdi
    rcx = t321;

    // 0x14208b869: add rdi, rcx
    rdi = t322;

    // 0x14208b86c: imul rdi, rbx
    rdi = v8234;

    // 0x14208b874: sub rcx, rdi
    rcx = t323;

    // 0x14208b881: add rdi, rcx
    rdi = t324;

    // 0x14208b884: imul rdi, r10
    rdi = t325;

    // 0x14208b88c: or r10, rbx
    r10 = t326;

    // 0x14208b89a: sub rdx, r13
    rdx = v7776;

    // 0x14208b8a7: add rax, rdx
    rax = t327;

    // 0x14208b8ae: mov rax, qword ptr [rbp - 8]
    rax = v7978;

    // 0x14208b8b2: or rax, r10
    rax = t328;

    // 0x14208b8b5: or rax, r9
    rax = t329;

    // 0x14208b8c6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3326;

    // 0x14208b8e0: add rsi, rax
    rsi = v8378;

    // 0x14208b8f9: sub rax, rsi
    rax = v8378;

    // 0x14208b903: add rdi, rax
    rdi = v8411;

    // 0x14208b918: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3352;

    // 0x14208b934: add r13, rax
    r13 = v8463;

    // 0x14208b937: imul r13, r8
    r13 = t330;

    // 0x14208b93b: mov rbx, r8
    rbx = v8191;

    // 0x14208b93e: mov r8, qword ptr [rbp - 0x148]
    r8 = v3339;

    // 0x14208b945: imul rbx, r8
    rbx = t331;

    // 0x14208b957: imul rsi, r8
    rsi = t332;

    // 0x14208b965: imul r8, rbx
    r8 = t333;

    // 0x14208b96d: add rsi, r8
    rsi = t334;

    // 0x14208b970: mov r8, r9
    r8 = v8207;

    // 0x14208b973: imul rsi, r9
    rsi = v8525;

    // 0x14208b989: mov rsi, rdi
    rsi = v8455;

    // 0x14208b98c: add rbx, rax
    rbx = v8463;

    // 0x14208b996: sub rbx, r13
    rbx = t335;

    // 0x14208b999: imul rbx, r9
    rbx = v8577;

    // 0x14208b99d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3313;

    // 0x14208b9a4: imul r8, rdi
    r8 = v8589;

    // 0x14208b9b9: imul r9, rdi
    r9 = t336;

    // 0x14208b9c7: imul rdi, r8
    rdi = t337;

    // 0x14208b9d2: add r9, rdi
    r9 = t338;

    // 0x14208b9d5: imul r9, r10
    r9 = t339;

    // 0x14208b9d9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8411;

    // 0x14208b9e0: add rdi, rdx
    rdi = v8370;

    // 0x14208b9e3: sub rdi, qword ptr [rbp - 0x80]
    rdi = v8643;

    // 0x14208b9f2: add rax, rsi
    rax = v8463;

    // 0x14208b9f5: sub rax, r13
    rax = t340;

    // 0x14208b9f8: sub rax, rbx
    rax = t341;

    // 0x14208b9fb: imul rax, r10
    rax = t342;

    // 0x14208ba03: mov rax, r10
    rax = v8290;

    // 0x14208ba06: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7288;

    // 0x14208ba0d: or rax, r10
    rax = v8713;

    // 0x14208ba10: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7483;

    // 0x14208ba17: or rax, rdi
    rax = v8717;

    // 0x14208ba21: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3300;

    // 0x14208ba29: mov rax, qword ptr [rbp - 0x40]
    rax = v8171;

    // 0x14208ba2d: imul rdx, rax
    rdx = t343;

    // 0x14208ba35: mov r8, qword ptr [rbp - 0x110]
    r8 = v7521;

    // 0x14208ba3c: mov rdx, r8
    rdx = v8771;

    // 0x14208ba3f: or rdx, rdi
    rdx = v8724;

    // 0x14208ba49: or rax, rdi
    rax = v8754;

    // 0x14208ba50: mov rax, qword ptr [rbp - 0x10]
    rax = v8322;

    // 0x14208ba5c: or rdi, r10
    rdi = v8715;

    // 0x14208ba5f: add r11, r15
    r11 = t344;

    // 0x14208ba62: sub r11, r12
    r11 = t345;

    // 0x14208ba65: mov rax, qword ptr [rbp - 0x170]
    rax = v8156;

    // 0x14208ba6c: sub r11, rax
    r11 = t346;

    // 0x14208ba79: add r15, r11
    r15 = t347;

    // 0x14208ba7c: add r12, qword ptr [rbp - 0xc8]
    r12 = t348;

    // 0x14208ba83: sub r14, rax
    r14 = t349;

    // 0x14208ba86: add r12, rax
    r12 = t350;

    // 0x14208ba8d: sub r14, r15
    r14 = v8879;

    // 0x14208ba90: add r12, r15
    r12 = v8887;

    // 0x14208ba97: add r12, r14
    r12 = v8907;

    // 0x14208ba9a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2673;

    // 0x14208baa1: mov rax, qword ptr [rbp - 0x20]
    rax = v7948;

    // 0x14208baba: mov r15, qword ptr [rbp - 0x190]
    r15 = v3235;

    // 0x14208bac1: imul r14, r15
    r14 = t351;

    // 0x14208bac5: mov r12, qword ptr [rbp - 8]
    r12 = v8350;

    // 0x14208bac9: imul r12, r15
    r12 = t352;

    // 0x14208bad7: imul rsi, r12
    rsi = t353;

    // 0x14208badb: add rsi, r14
    rsi = t354;

    // 0x14208bae8: imul r14, r15
    r14 = t355;

    // 0x14208baec: imul r12, rax
    r12 = t356;

    // 0x14208baf0: add r12, r14
    r12 = t357;

    // 0x14208bafd: imul r10, qword ptr [rbp - 0xb8]
    r10 = t358;

    // 0x14208bb05: mov r11, qword ptr [rbp - 0x40]
    r11 = v8793;

    // 0x14208bb09: imul r11, qword ptr [rbp - 0x1a8]
    r11 = t359;

    // 0x14208bb11: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7745;

    // 0x14208bb18: add r15, qword ptr [rbp - 0x90]
    r15 = t360;

    // 0x14208bb1f: mov r14, qword ptr [rbp - 0x30]
    r14 = v7820;

    // 0x14208bb23: sub r14, r15
    r14 = t361;

    // 0x14208bb26: add r14, qword ptr [rbp - 0x188]
    r14 = t362;

    // 0x14208bb2d: sub r14, qword ptr [rbp - 0x98]
    r14 = v9033;

    // 0x14208bb34: sub r14, qword ptr [rbp - 0x10]
    r14 = v9041;

    // 0x14208bb42: add rdx, r14
    rdx = t363;

    // 0x14208bb45: sub rcx, qword ptr [rbp - 0x38]
    rcx = t364;

    // 0x14208bb53: add r15, rcx
    r15 = t365;

    // 0x14208bb5a: sub rcx, r15
    rcx = v9067;

    // 0x14208bb67: add rax, rcx
    rax = t366;

    // 0x14208bb6a: mov rcx, r8
    rcx = v8771;

    // 0x14208bb6d: mov r8, qword ptr [rbp - 0x160]
    r8 = v8726;

    // 0x14208bb74: or r8, rcx
    r8 = v9109;

    // 0x14208bb77: sub r10, qword ptr [rbp - 0x150]
    r10 = t367;

    // 0x14208bb82: mov r14, qword ptr [rbp - 0x120]
    r14 = v7342;

    // 0x14208bb89: sub r14, r11
    r14 = t368;

    // 0x14208bba0: or rcx, rdi
    rcx = v8828;

    // 0x14208bba7: add r12, rsi
    r12 = v8975;

    // 0x14208bbaa: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2673;

    // 0x14208bbbf: imul rsi, r8
    rsi = t369;

    // 0x14208bbc3: mov rax, r8
    rax = v9111;

    // 0x14208bbd0: add rdi, rsi
    rdi = t370;

    // 0x14208bbd3: imul rdi, qword ptr [rbp - 0x198]
    rdi = t371;

    // 0x14208bbe9: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3261;

    // 0x14208bbf0: imul rsi, rdi
    rsi = t372;

    // 0x14208bbf8: add rsi, rdi
    rsi = v9241;

    // 0x14208bc02: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4003;

    // 0x14208bc09: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5425;

    // 0x14208bc10: mov r8, qword ptr [rbp - 0x78]
    r8 = v8756;

    // 0x14208bc14: add rsi, r8
    rsi = t373;

    // 0x14208bc17: sub rdi, r8
    rdi = t374;

    // 0x14208bc22: add rdi, rsi
    rdi = v9284;

    // 0x14208bc36: imul rsi, qword ptr [rbp - 0x178]
    rsi = t375;

    // 0x14208bc48: mov r8, qword ptr [rbp - 0x118]
    r8 = v3313;

    // 0x14208bc4f: imul rdi, r8
    rdi = t376;

    // 0x14208bc53: add rsi, rdi
    rsi = t377;

    // 0x14208bc60: imul rdi, r8
    rdi = t378;

    // 0x14208bc64: add rdi, qword ptr [rbp - 0x180]
    rdi = t379;

    // 0x14208bc6b: add rsi, r9
    rsi = t380;

    // 0x14208bc6e: sub rdi, r9
    rdi = t381;

    // 0x14208bc75: add rdi, rsi
    rdi = v9359;

    // 0x14208bc8e: add rsi, qword ptr [rbp - 0x60]
    rsi = v8390;

    // 0x14208bca4: add rdi, qword ptr [rbp - 0x88]
    rdi = v8411;

    // 0x14208bcab: mov r9, qword ptr [rbp - 0x80]
    r9 = v8438;

    // 0x14208bcaf: add rsi, r9
    rsi = v9426;

    // 0x14208bcb2: sub rdi, r9
    rdi = v9418;

    // 0x14208bcb5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8659;

    // 0x14208bcbc: add rsi, r8
    rsi = v9444;

    // 0x14208bcbf: sub rdi, r8
    rdi = v9436;

    // 0x14208bcc6: add rdi, rsi
    rdi = v9446;

    // 0x14208bcda: imul rsi, qword ptr [rbp - 0x50]
    rsi = t382;

    // 0x14208bce9: mov r9, qword ptr [rbp - 0x148]
    r9 = v3339;

    // 0x14208bcf0: imul rdi, r9
    rdi = t383;

    // 0x14208bcf4: add rsi, rdi
    rsi = t384;

    // 0x14208bd01: imul rdi, r9
    rdi = t385;

    // 0x14208bd05: add rdi, qword ptr [rbp - 0x28]
    rdi = t386;

    // 0x14208bd09: mov r9, qword ptr [rbp - 0x18]
    r9 = v8535;

    // 0x14208bd0d: add rsi, r9
    rsi = t387;

    // 0x14208bd10: sub rdi, r9
    rdi = t388;

    // 0x14208bd13: imul rdi, rax
    rdi = t389;

    // 0x14208bd17: add rdi, rsi
    rdi = t390;

    // 0x14208bd33: add rsi, qword ptr [rbp - 0xe0]
    rsi = v8463;

    // 0x14208bd3a: sub rsi, r13
    rsi = t391;

    // 0x14208bd3d: sub rsi, rbx
    rsi = t392;

    // 0x14208bd40: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8698;

    // 0x14208bd44: sub rsi, rdi
    rsi = t393;

    // 0x14208bd4b: add r13, qword ptr [rbp - 0xa0]
    r13 = t394;

    // 0x14208bd52: add r13, rbx
    r13 = t395;

    // 0x14208bd55: add r13, rdi
    r13 = t396;

    // 0x14208bd62: add rcx, r13
    rcx = t397;

    // 0x14208bd65: add rcx, rsi
    rcx = v9632;

    // 0x14208bd6f: add r10, qword ptr [rbp - 0x150]
    r10 = v3365;

    // 0x14208bd7d: add r11, qword ptr [rbp - 0x1b0]
    r11 = t398;

    // 0x14208bd8e: add rax, r11
    rax = t399;

    // 0x14208bd91: add rax, r14
    rax = v9688;

    // 0x14208bd9b: mov rcx, rdx
    rcx = v9193;

    // 0x14208bd9e: mov rax, qword ptr [rbp - 0x90]
    rax = v7615;

    // 0x14208bda5: add rax, qword ptr [rbp - 0x158]
    rax = t400;

    // 0x14208bdac: add rax, qword ptr [rbp - 0xf0]
    rax = t401;

    // 0x14208bdb3: add rax, qword ptr [rbp - 0xf8]
    rax = t402;

    // 0x14208bdba: add rax, qword ptr [rbp - 0x98]
    rax = v9735;

    // 0x14208bdc1: add rax, qword ptr [rbp - 0x10]
    rax = v9743;

    // 0x14208bdc5: mov rdx, rax
    rdx = v9751;

    // 0x14208bdd2: add rax, rdx
    rax = t403;

    // 0x14208bdd5: add rax, qword ptr [rbp - 8]
    rax = v9763;

    // 0x14208bde0: mov rax, qword ptr [rbp - 0x100]
    rax = v7718;

    // 0x14208bde7: add rax, qword ptr [rbp - 0xe8]
    rax = t404;

    // 0x14208bdee: add rax, qword ptr [rbp - 0x68]
    rax = t405;

    // 0x14208bdf2: add rax, qword ptr [rbp - 0x38]
    rax = t406;

    // 0x14208bdf6: add rax, r15
    rax = v9808;

    // 0x14208bdf9: add rax, qword ptr [rbp - 0x40]
    rax = v9816;

    // 0x14208bdfd: mov rdx, rax
    rdx = v9824;

    // 0x14208be0a: add rax, rdx
    rax = t407;

    // 0x14208be0d: add rax, qword ptr [rbp - 0x20]
    rax = t408;

    // 0x14208be11: mov r12, rcx
    r12 = v9715;

    // 0x14208be1b: pop rbp
    rbp = v2057;

    // 0x140485f23: mov rsp, r12
    rsp = v9852;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8919;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9185;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9224;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9251;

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
    rax = v9304;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9379;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9466;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9543;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9640;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9659;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9696;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140485f33: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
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
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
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
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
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
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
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

    // 0x1404569c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14125b6ea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14125b6fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14208a742: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14208a761: cmp r13, rax
    *(bytes<0>*)<sym> = 0xea57e5f70872b7de;

    // 0x14208a76a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2811;

    // 0x14208a783: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t493;
    *(uint8_t*)0x7fff001fee16 = t494;
    *(uint8_t*)0x7fff001fee15 = t495;
    *(uint8_t*)0x7fff001fee14 = t496;
    *(uint8_t*)0x7fff001fee13 = t497;
    *(uint8_t*)0x7fff001fee12 = t498;
    *(uint8_t*)0x7fff001fee11 = t499;
    *(uint64_t*)0x7fff001fee10 = v2832;

    // 0x14208a794: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t500;
    *(uint8_t*)0x7fff001fee0e = t501;
    *(uint8_t*)0x7fff001fee0d = t502;
    *(uint8_t*)0x7fff001fee0c = t503;
    *(uint8_t*)0x7fff001fee0b = t504;
    *(uint8_t*)0x7fff001fee0a = t505;
    *(uint8_t*)0x7fff001fee09 = t506;
    *(uint64_t*)0x7fff001fee08 = v2826;

    // 0x14208a79c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t507;
    *(uint8_t*)0x7fff001fed7e = t508;
    *(uint8_t*)0x7fff001fed7d = t509;
    *(uint8_t*)0x7fff001fed7c = t510;
    *(uint8_t*)0x7fff001fed7b = t511;
    *(uint8_t*)0x7fff001fed7a = t512;
    *(uint8_t*)0x7fff001fed79 = t513;
    *(uint64_t*)0x7fff001fed78 = v2874;

    // 0x14208a7a3: cmp rax, rdx
    *(bytes<0>*)<sym> = t514;

    // 0x14208a7a6: mov ecx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x14208a7a8: adc ecx, 0
    *(bytes<0>*)<sym> = t516;

    // 0x14208a7d5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x19;
    *(uint8_t*)0x7fff001fec86 = 0x21;
    *(uint8_t*)0x7fff001fec85 = 0xc6;
    *(uint8_t*)0x7fff001fec84 = 0x48;
    *(uint8_t*)0x7fff001fec83 = 0xf8;
    *(uint8_t*)0x7fff001fec82 = 0x90;
    *(uint8_t*)0x7fff001fec81 = 0xfb;
    *(uint64_t*)0x7fff001fec80 = v2945;

    // 0x14208a7e9: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v2965;

    // 0x14208a7fb: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t517;
    *(uint8_t*)0x7fff001fec8e = t518;
    *(uint8_t*)0x7fff001fec8d = t519;
    *(uint8_t*)0x7fff001fec8c = t520;
    *(uint8_t*)0x7fff001fec8b = t521;
    *(uint8_t*)0x7fff001fec8a = t522;
    *(uint8_t*)0x7fff001fec89 = t523;
    *(uint64_t*)0x7fff001fec88 = v2986;

    // 0x14208a807: mov edi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x14208a809: and edi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x14208a80b: lea esi, [rdx + 0x220]
    *(bytes<0>*)<sym> = t526;

    // 0x14208a811: and esi, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x14208a81a: mov ebx, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x14208a81d: and ebx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14208a81f: cmp esi, edi
    *(bytes<0>*)<sym> = t530;

    // 0x14208a821: adc r8d, 0
    *(bytes<0>*)<sym> = t531;

    // 0x14208a825: and ecx, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x14208a833: cmp ecx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x14208a846: movzx edx, dx
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x14208a85c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x10abc682da575093;

    // 0x14208a863: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3155;

    // 0x14208a874: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x10abc682da575094;

    // 0x14208a877: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14208a87f: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x14208a88a: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xc7;
    *(uint8_t*)0x7fff001fecde = 0x19;
    *(uint8_t*)0x7fff001fecdd = 0xf4;
    *(uint8_t*)0x7fff001fecdc = 0x9d;
    *(uint8_t*)0x7fff001fecdb = 0x2f;
    *(uint8_t*)0x7fff001fecda = 0x16;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v3209;

    // 0x14208a896: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t536;
    *(uint8_t*)0x7fff001fed96 = t537;
    *(uint8_t*)0x7fff001fed95 = t538;
    *(uint8_t*)0x7fff001fed94 = t539;
    *(uint8_t*)0x7fff001fed93 = t540;
    *(uint8_t*)0x7fff001fed92 = t541;
    *(uint8_t*)0x7fff001fed91 = t542;
    *(uint64_t*)0x7fff001fed90 = v3222;

    // 0x14208a8a2: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t543;
    *(uint8_t*)0x7fff001feca6 = t544;
    *(uint8_t*)0x7fff001feca5 = t545;
    *(uint8_t*)0x7fff001feca4 = t546;
    *(uint8_t*)0x7fff001feca3 = t547;
    *(uint8_t*)0x7fff001feca2 = t548;
    *(uint8_t*)0x7fff001feca1 = t549;
    *(uint64_t*)0x7fff001feca0 = v3235;

    // 0x14208a8ae: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x60;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x4;
    *(uint64_t*)0x7fff001fec98 = v3248;

    // 0x14208a8bd: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t550;
    *(uint8_t*)0x7fff001fec96 = t551;
    *(uint8_t*)0x7fff001fec95 = t552;
    *(uint8_t*)0x7fff001fec94 = t553;
    *(uint8_t*)0x7fff001fec93 = t554;
    *(uint8_t*)0x7fff001fec92 = t555;
    *(uint8_t*)0x7fff001fec91 = t556;
    *(uint64_t*)0x7fff001fec90 = v3261;

    // 0x14208a8cc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3274;

    // 0x14208a8d8: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3287;

    // 0x14208a8e7: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3300;

    // 0x14208a8f3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t557;
    *(uint8_t*)0x7fff001fed1e = t558;
    *(uint8_t*)0x7fff001fed1d = t559;
    *(uint8_t*)0x7fff001fed1c = t560;
    *(uint8_t*)0x7fff001fed1b = t561;
    *(uint8_t*)0x7fff001fed1a = t562;
    *(uint8_t*)0x7fff001fed19 = t563;
    *(uint64_t*)0x7fff001fed18 = v3313;

    // 0x14208a902: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3326;

    // 0x14208a911: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t564;
    *(uint8_t*)0x7fff001fecee = t565;
    *(uint8_t*)0x7fff001feced = t566;
    *(uint8_t*)0x7fff001fecec = t567;
    *(uint8_t*)0x7fff001feceb = t568;
    *(uint8_t*)0x7fff001fecea = t569;
    *(uint8_t*)0x7fff001fece9 = t570;
    *(uint64_t*)0x7fff001fece8 = v3339;

    // 0x14208a920: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3352;

    // 0x14208a92f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t571;
    *(uint8_t*)0x7fff001fece6 = t572;
    *(uint8_t*)0x7fff001fece5 = t573;
    *(uint8_t*)0x7fff001fece4 = t574;
    *(uint8_t*)0x7fff001fece3 = t575;
    *(uint8_t*)0x7fff001fece2 = t576;
    *(uint8_t*)0x7fff001fece1 = t577;
    *(uint64_t*)0x7fff001fece0 = v3365;

    // 0x14208a94c: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3196;

    // 0x14208a96f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t578;
    *(uint8_t*)0x7fff001fedc6 = t579;
    *(uint8_t*)0x7fff001fedc5 = t580;
    *(uint8_t*)0x7fff001fedc4 = t581;
    *(uint8_t*)0x7fff001fedc3 = t582;
    *(uint8_t*)0x7fff001fedc2 = t583;
    *(uint8_t*)0x7fff001fedc1 = t584;
    *(uint64_t*)0x7fff001fedc0 = v3378;

    // 0x14208a98d: cmp r8, 1
    *(bytes<0>*)<sym> = t585;

    // 0x14208a991: adc r11d, -1
    *(bytes<0>*)<sym> = t586;

    // 0x14208a995: sub r11d, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x14208a99b: cmp r9, rsi
    *(bytes<0>*)<sym> = v3528;

    // 0x14208a99e: adc r11d, 0
    *(bytes<0>*)<sym> = t588;

    // 0x14208aa1d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t589;
    *(uint8_t*)0x7fff001fedee = t590;
    *(uint8_t*)0x7fff001feded = t591;
    *(uint8_t*)0x7fff001fedec = t592;
    *(uint8_t*)0x7fff001fedeb = t593;
    *(uint8_t*)0x7fff001fedea = t594;
    *(uint8_t*)0x7fff001fede9 = t595;
    *(uint64_t*)0x7fff001fede8 = v3690;

    // 0x14208aa32: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t596;
    *(uint8_t*)0x7fff001fed8e = t597;
    *(uint8_t*)0x7fff001fed8d = t598;
    *(uint8_t*)0x7fff001fed8c = t599;
    *(uint8_t*)0x7fff001fed8b = t600;
    *(uint8_t*)0x7fff001fed8a = t601;
    *(uint8_t*)0x7fff001fed89 = t602;
    *(uint64_t*)0x7fff001fed88 = v3561;

    // 0x14208aa5e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t603;
    *(uint8_t*)0x7fff001feda6 = t604;
    *(uint8_t*)0x7fff001feda5 = t605;
    *(uint8_t*)0x7fff001feda4 = t606;
    *(uint8_t*)0x7fff001feda3 = t607;
    *(uint8_t*)0x7fff001feda2 = t608;
    *(uint8_t*)0x7fff001feda1 = t609;
    *(uint64_t*)0x7fff001feda0 = v3679;

    // 0x14208aa72: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t610;
    *(uint8_t*)0x7fff001fee1e = t611;
    *(uint8_t*)0x7fff001fee1d = t612;
    *(uint8_t*)0x7fff001fee1c = t613;
    *(uint8_t*)0x7fff001fee1b = t614;
    *(uint8_t*)0x7fff001fee1a = t615;
    *(uint8_t*)0x7fff001fee19 = t616;
    *(uint64_t*)0x7fff001fee18 = v3794;

    // 0x14208aa7e: and ecx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x14208aa83: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = t618;
    *(uint8_t*)0x7fff001fed32 = t619;
    *(uint8_t*)0x7fff001fed31 = t620;
    *(uint32_t*)0x7fff001fed30 = v3816;

    // 0x14208aacd: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = t621;

    // 0x14208aad3: and ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x14208ab03: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3954;

    // 0x14208ab3f: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4003;

    // 0x14208ab4d: cmp rbx, r11
    *(bytes<0>*)<sym> = v4029;

    // 0x14208ab68: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3993;

    // 0x14208ab93: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4156;

    // 0x14208abd2: cmp rcx, 1
    *(bytes<0>*)<sym> = t623;

    // 0x14208abd6: adc edx, -1
    *(bytes<0>*)<sym> = t624;

    // 0x14208abd9: sub edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t625;

    // 0x14208abe2: cmp r10, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x14208abe5: adc edx, 0
    *(bytes<0>*)<sym> = t627;

    // 0x14208ac5f: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = t628;

    // 0x14208ac72: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t629;
    *(uint8_t*)0x7fff001fed46 = t630;
    *(uint8_t*)0x7fff001fed45 = t631;
    *(uint8_t*)0x7fff001fed44 = t632;
    *(uint8_t*)0x7fff001fed43 = t633;
    *(uint8_t*)0x7fff001fed42 = t634;
    *(uint8_t*)0x7fff001fed41 = t635;
    *(uint64_t*)0x7fff001fed40 = v4293;

    // 0x14208ac9e: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t636;
    *(uint8_t*)0x7fff001fedae = t637;
    *(uint8_t*)0x7fff001fedad = t638;
    *(uint8_t*)0x7fff001fedac = t639;
    *(uint8_t*)0x7fff001fedab = t640;
    *(uint8_t*)0x7fff001fedaa = t641;
    *(uint8_t*)0x7fff001feda9 = t642;
    *(uint64_t*)0x7fff001feda8 = v4389;

    // 0x14208acb7: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = t643;

    // 0x14208acfb: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4615;

    // 0x14208ad42: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4672;

    // 0x14208adad: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4835;

    // 0x14208adea: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4907;

    // 0x14208adfb: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4940;

    // 0x14208ae54: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208ae5a: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x963aa;

    // 0x14208aeae: cmp qword ptr [rbp - 0x48], r12
    *(bytes<0>*)<sym> = v4907;

    // 0x14208aeb6: cmp r8, r12
    *(bytes<0>*)<sym> = v4964;

    // 0x14208aed7: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208aee5: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208aef2: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x34151a;

    // 0x14208af14: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x7d;
    *(uint8_t*)0x7fff001fedee = 0x8;
    *(uint8_t*)0x7fff001feded = 0xdd;
    *(uint8_t*)0x7fff001fedec = 0x5;
    *(uint8_t*)0x7fff001fedeb = 0x46;
    *(uint8_t*)0x7fff001fedea = 0x89;
    *(uint8_t*)0x7fff001fede9 = 0x63;
    *(uint64_t*)0x7fff001fede8 = v5425;

    // 0x14208b04e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208b05c: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5443;

    // 0x14208b07c: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v5818;

    // 0x14208b0a5: cmp rcx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t644;

    // 0x14208b0b0: adc esi, 0
    *(bytes<0>*)<sym> = t645;

    // 0x14208b0c1: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v5491;

    // 0x14208b0cc: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t646;
    *(uint8_t*)0x7fff001fed7e = t647;
    *(uint8_t*)0x7fff001fed7d = t648;
    *(uint8_t*)0x7fff001fed7c = t649;
    *(uint8_t*)0x7fff001fed7b = t650;
    *(uint8_t*)0x7fff001fed7a = t651;
    *(uint8_t*)0x7fff001fed79 = t652;
    *(uint64_t*)0x7fff001fed78 = v5938;

    // 0x14208b176: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6143;

    // 0x14208b1a2: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6198;

    // 0x14208b1e9: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6285;

    // 0x14208b233: cmp r10, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x14208b239: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6396;

    // 0x14208b263: and r11d, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x14208b266: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t655;
    *(uint8_t*)0x7fff001fee0e = t656;
    *(uint8_t*)0x7fff001fee0d = t657;
    *(uint8_t*)0x7fff001fee0c = t658;
    *(uint8_t*)0x7fff001fee0b = t659;
    *(uint8_t*)0x7fff001fee0a = t660;
    *(uint8_t*)0x7fff001fee09 = t661;
    *(uint64_t*)0x7fff001fee08 = v6450;

    // 0x14208b359: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6732;

    // 0x14208b3a3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x14208b3b0: movzx ecx, dl
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x14208b3b3: and r10d, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x14208b3b9: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t666;
    *(uint8_t*)0x7fff001fed56 = t667;
    *(uint8_t*)0x7fff001fed55 = t668;
    *(uint8_t*)0x7fff001fed54 = t669;
    *(uint8_t*)0x7fff001fed53 = t670;
    *(uint8_t*)0x7fff001fed52 = t671;
    *(uint8_t*)0x7fff001fed51 = t672;
    *(uint64_t*)0x7fff001fed50 = v6842;

    // 0x14208b3f5: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t673;
    *(uint8_t*)0x7fff001fee16 = t674;
    *(uint8_t*)0x7fff001fee15 = t675;
    *(uint8_t*)0x7fff001fee14 = t676;
    *(uint8_t*)0x7fff001fee13 = t677;
    *(uint8_t*)0x7fff001fee12 = t678;
    *(uint8_t*)0x7fff001fee11 = t679;
    *(uint64_t*)0x7fff001fee10 = v6745;

    // 0x14208b439: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t680;
    *(uint8_t*)0x7fff001fed6e = t681;
    *(uint8_t*)0x7fff001fed6d = t682;
    *(uint8_t*)0x7fff001fed6c = t683;
    *(uint8_t*)0x7fff001fed6b = t684;
    *(uint8_t*)0x7fff001fed6a = t685;
    *(uint8_t*)0x7fff001fed69 = t686;
    *(uint64_t*)0x7fff001fed68 = v7001;

    // 0x14208b444: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t687;
    *(uint8_t*)0x7fff001fede6 = t688;
    *(uint8_t*)0x7fff001fede5 = t689;
    *(uint8_t*)0x7fff001fede4 = t690;
    *(uint8_t*)0x7fff001fede3 = t691;
    *(uint8_t*)0x7fff001fede2 = t692;
    *(uint8_t*)0x7fff001fede1 = t693;
    *(uint64_t*)0x7fff001fede0 = v7016;

    // 0x14208b44b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t694;
    *(uint8_t*)0x7fff001fed66 = t695;
    *(uint8_t*)0x7fff001fed65 = t696;
    *(uint8_t*)0x7fff001fed64 = t697;
    *(uint8_t*)0x7fff001fed63 = t698;
    *(uint8_t*)0x7fff001fed62 = t699;
    *(uint8_t*)0x7fff001fed61 = t700;
    *(uint64_t*)0x7fff001fed60 = v6514;

    // 0x14208b52b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7288;

    // 0x14208b549: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7321;

    // 0x14208b56a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7342;

    // 0x14208b5dd: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7483;

    // 0x14208b5e4: mov r10d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t643;

    // 0x14208b5f5: and ecx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t701;

    // 0x14208b601: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7521;

    // 0x14208b638: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t702;
    *(uint8_t*)0x7fff001fee06 = t703;
    *(uint8_t*)0x7fff001fee05 = t704;
    *(uint8_t*)0x7fff001fee04 = t705;
    *(uint8_t*)0x7fff001fee03 = t706;
    *(uint8_t*)0x7fff001fee02 = t707;
    *(uint8_t*)0x7fff001fee01 = t708;
    *(uint64_t*)0x7fff001fee00 = v7588;

    // 0x14208b669: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t709;
    *(uint8_t*)0x7fff001fed46 = t710;
    *(uint8_t*)0x7fff001fed45 = t711;
    *(uint8_t*)0x7fff001fed44 = t712;
    *(uint8_t*)0x7fff001fed43 = t713;
    *(uint8_t*)0x7fff001fed42 = t714;
    *(uint8_t*)0x7fff001fed41 = t715;
    *(uint64_t*)0x7fff001fed40 = v7639;

    // 0x14208b673: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t716;
    *(uint8_t*)0x7fff001feda6 = t717;
    *(uint8_t*)0x7fff001feda5 = t718;
    *(uint8_t*)0x7fff001feda4 = t719;
    *(uint8_t*)0x7fff001feda3 = t720;
    *(uint8_t*)0x7fff001feda2 = t721;
    *(uint8_t*)0x7fff001feda1 = t722;
    *(uint64_t*)0x7fff001feda0 = v7615;

    // 0x14208b698: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t723;
    *(uint8_t*)0x7fff001fed3e = t724;
    *(uint8_t*)0x7fff001fed3d = t725;
    *(uint8_t*)0x7fff001fed3c = t726;
    *(uint8_t*)0x7fff001fed3b = t727;
    *(uint8_t*)0x7fff001fed3a = t728;
    *(uint8_t*)0x7fff001fed39 = t729;
    *(uint64_t*)0x7fff001fed38 = v7695;

    // 0x14208b6b7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t730;
    *(uint8_t*)0x7fff001fed36 = t731;
    *(uint8_t*)0x7fff001fed35 = t732;
    *(uint8_t*)0x7fff001fed34 = t733;
    *(uint8_t*)0x7fff001fed33 = t734;
    *(uint8_t*)0x7fff001fed32 = t735;
    *(uint8_t*)0x7fff001fed31 = t736;
    *(uint64_t*)0x7fff001fed30 = v7718;

    // 0x14208b6c5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t737;
    *(uint8_t*)0x7fff001fed5e = t738;
    *(uint8_t*)0x7fff001fed5d = t739;
    *(uint8_t*)0x7fff001fed5c = t740;
    *(uint8_t*)0x7fff001fed5b = t741;
    *(uint8_t*)0x7fff001fed5a = t742;
    *(uint8_t*)0x7fff001fed59 = t743;
    *(uint64_t*)0x7fff001fed58 = v7745;

    // 0x14208b6f2: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t744;
    *(uint8_t*)0x7fff001fecae = t745;
    *(uint8_t*)0x7fff001fecad = t746;
    *(uint8_t*)0x7fff001fecac = t747;
    *(uint8_t*)0x7fff001fecab = t748;
    *(uint8_t*)0x7fff001fecaa = t749;
    *(uint8_t*)0x7fff001feca9 = t750;
    *(uint64_t*)0x7fff001feca8 = v7803;

    // 0x14208b704: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t751;
    *(uint8_t*)0x7fff001fee06 = t752;
    *(uint8_t*)0x7fff001fee05 = t753;
    *(uint8_t*)0x7fff001fee04 = t754;
    *(uint8_t*)0x7fff001fee03 = t755;
    *(uint8_t*)0x7fff001fee02 = t756;
    *(uint8_t*)0x7fff001fee01 = t757;
    *(uint64_t*)0x7fff001fee00 = v7820;

    // 0x14208b75c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t758;
    *(uint8_t*)0x7fff001fee16 = t759;
    *(uint8_t*)0x7fff001fee15 = t760;
    *(uint8_t*)0x7fff001fee14 = t761;
    *(uint8_t*)0x7fff001fee13 = t762;
    *(uint8_t*)0x7fff001fee12 = t763;
    *(uint8_t*)0x7fff001fee11 = t764;
    *(uint64_t*)0x7fff001fee10 = v7948;

    // 0x14208b76f: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t765;
    *(uint8_t*)0x7fff001fee2e = t766;
    *(uint8_t*)0x7fff001fee2d = t767;
    *(uint8_t*)0x7fff001fee2c = t768;
    *(uint8_t*)0x7fff001fee2b = t769;
    *(uint8_t*)0x7fff001fee2a = t770;
    *(uint8_t*)0x7fff001fee29 = t771;
    *(uint64_t*)0x7fff001fee28 = v7978;

    // 0x14208b7aa: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t772;
    *(uint8_t*)0x7fff001fed6e = t773;
    *(uint8_t*)0x7fff001fed6d = t774;
    *(uint8_t*)0x7fff001fed6c = t775;
    *(uint8_t*)0x7fff001fed6b = t776;
    *(uint8_t*)0x7fff001fed6a = t777;
    *(uint8_t*)0x7fff001fed69 = t778;
    *(uint64_t*)0x7fff001fed68 = v8027;

    // 0x14208b7f7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xb1;
    *(uint8_t*)0x7fff001fed96 = 0x1d;
    *(uint8_t*)0x7fff001fed95 = 0xb4;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0xe5;
    *(uint8_t*)0x7fff001fed92 = 0xae;
    *(uint8_t*)0x7fff001fed91 = 0x73;
    *(uint64_t*)0x7fff001fed90 = v8105;

    // 0x14208b821: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t779;
    *(uint8_t*)0x7fff001fecc6 = t780;
    *(uint8_t*)0x7fff001fecc5 = t781;
    *(uint8_t*)0x7fff001fecc4 = t782;
    *(uint8_t*)0x7fff001fecc3 = t783;
    *(uint8_t*)0x7fff001fecc2 = t784;
    *(uint8_t*)0x7fff001fecc1 = t785;
    *(uint64_t*)0x7fff001fecc0 = v8156;

    // 0x14208b82b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t786;
    *(uint8_t*)0x7fff001fedf6 = t787;
    *(uint8_t*)0x7fff001fedf5 = t788;
    *(uint8_t*)0x7fff001fedf4 = t789;
    *(uint8_t*)0x7fff001fedf3 = t670;
    *(uint8_t*)0x7fff001fedf2 = t671;
    *(uint8_t*)0x7fff001fedf1 = t672;
    *(uint64_t*)0x7fff001fedf0 = v8171;

    // 0x14208b855: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t790;
    *(uint8_t*)0x7fff001fed4e = t791;
    *(uint8_t*)0x7fff001fed4d = t792;
    *(uint8_t*)0x7fff001fed4c = t793;
    *(uint8_t*)0x7fff001fed4b = t794;
    *(uint8_t*)0x7fff001fed4a = t795;
    *(uint8_t*)0x7fff001fed49 = t796;
    *(uint64_t*)0x7fff001fed48 = v8209;

    // 0x14208b870: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t797;
    *(uint8_t*)0x7fff001fedce = t798;
    *(uint8_t*)0x7fff001fedcd = t799;
    *(uint8_t*)0x7fff001fedcc = t800;
    *(uint8_t*)0x7fff001fedcb = t801;
    *(uint8_t*)0x7fff001fedca = t802;
    *(uint8_t*)0x7fff001fedc9 = t803;
    *(uint64_t*)0x7fff001fedc8 = v8242;

    // 0x14208b888: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t804;
    *(uint8_t*)0x7fff001fedfe = t805;
    *(uint8_t*)0x7fff001fedfd = t806;
    *(uint8_t*)0x7fff001fedfc = t807;
    *(uint8_t*)0x7fff001fedfb = t808;
    *(uint8_t*)0x7fff001fedfa = t809;
    *(uint8_t*)0x7fff001fedf9 = t810;
    *(uint64_t*)0x7fff001fedf8 = v8275;

    // 0x14208b893: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8297;

    // 0x14208b8aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t811;
    *(uint8_t*)0x7fff001fee26 = t812;
    *(uint8_t*)0x7fff001fee25 = t813;
    *(uint8_t*)0x7fff001fee24 = t814;
    *(uint8_t*)0x7fff001fee23 = t815;
    *(uint8_t*)0x7fff001fee22 = t816;
    *(uint8_t*)0x7fff001fee21 = t817;
    *(uint64_t*)0x7fff001fee20 = v8322;

    // 0x14208b8b8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t818;
    *(uint8_t*)0x7fff001fee2e = t819;
    *(uint8_t*)0x7fff001fee2d = t820;
    *(uint8_t*)0x7fff001fee2c = t821;
    *(uint8_t*)0x7fff001fee2b = t822;
    *(uint8_t*)0x7fff001fee2a = t823;
    *(uint8_t*)0x7fff001fee29 = t824;
    *(uint64_t*)0x7fff001fee28 = v8350;

    // 0x14208b8e7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8390;

    // 0x14208b8fc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8411;

    // 0x14208b90a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8438;

    // 0x14208b949: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t825;
    *(uint8_t*)0x7fff001fede6 = t826;
    *(uint8_t*)0x7fff001fede5 = t827;
    *(uint8_t*)0x7fff001fede4 = t828;
    *(uint8_t*)0x7fff001fede3 = t829;
    *(uint8_t*)0x7fff001fede2 = t830;
    *(uint8_t*)0x7fff001fede1 = t831;
    *(uint64_t*)0x7fff001fede0 = v8487;

    // 0x14208b969: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t832;
    *(uint8_t*)0x7fff001fee0e = t833;
    *(uint8_t*)0x7fff001fee0d = t834;
    *(uint8_t*)0x7fff001fee0c = t835;
    *(uint8_t*)0x7fff001fee0b = t836;
    *(uint8_t*)0x7fff001fee0a = t837;
    *(uint8_t*)0x7fff001fee09 = t838;
    *(uint64_t*)0x7fff001fee08 = v8510;

    // 0x14208b977: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t839;
    *(uint8_t*)0x7fff001fee1e = t840;
    *(uint8_t*)0x7fff001fee1d = t841;
    *(uint8_t*)0x7fff001fee1c = t842;
    *(uint8_t*)0x7fff001fee1b = t843;
    *(uint8_t*)0x7fff001fee1a = t844;
    *(uint8_t*)0x7fff001fee19 = t845;
    *(uint64_t*)0x7fff001fee18 = v8535;

    // 0x14208b98f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x98;
    *(uint8_t*)0x7fff001fed56 = 0xe9;
    *(uint8_t*)0x7fff001fed55 = 0x2c;
    *(uint8_t*)0x7fff001fed54 = 0xa0;
    *(uint8_t*)0x7fff001fed53 = 0xd6;
    *(uint8_t*)0x7fff001fed52 = 0xd8;
    *(uint8_t*)0x7fff001fed51 = 0x86;
    *(uint64_t*)0x7fff001fed50 = v8463;

    // 0x14208b9a8: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t846;
    *(uint8_t*)0x7fff001fecbe = t847;
    *(uint8_t*)0x7fff001fecbd = t848;
    *(uint8_t*)0x7fff001fecbc = t849;
    *(uint8_t*)0x7fff001fecbb = t850;
    *(uint8_t*)0x7fff001fecba = t851;
    *(uint8_t*)0x7fff001fecb9 = t852;
    *(uint64_t*)0x7fff001fecb8 = v8591;

    // 0x14208b9cb: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t853;
    *(uint8_t*)0x7fff001fecb6 = t854;
    *(uint8_t*)0x7fff001fecb5 = t855;
    *(uint8_t*)0x7fff001fecb4 = t856;
    *(uint8_t*)0x7fff001fecb3 = t857;
    *(uint8_t*)0x7fff001fecb2 = t858;
    *(uint8_t*)0x7fff001fecb1 = t859;
    *(uint64_t*)0x7fff001fecb0 = v8614;

    // 0x14208b9eb: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8659;

    // 0x14208b9ff: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t860;
    *(uint8_t*)0x7fff001fedde = t861;
    *(uint8_t*)0x7fff001feddd = t862;
    *(uint8_t*)0x7fff001feddc = t863;
    *(uint8_t*)0x7fff001feddb = t864;
    *(uint8_t*)0x7fff001fedda = t865;
    *(uint8_t*)0x7fff001fedd9 = t866;
    *(uint64_t*)0x7fff001fedd8 = v8698;

    // 0x14208ba1a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t867;
    *(uint8_t*)0x7fff001fecd6 = t868;
    *(uint8_t*)0x7fff001fecd5 = t869;
    *(uint8_t*)0x7fff001fecd4 = t870;
    *(uint8_t*)0x7fff001fecd3 = t871;
    *(uint8_t*)0x7fff001fecd2 = t872;
    *(uint8_t*)0x7fff001fecd1 = t873;
    *(uint64_t*)0x7fff001fecd0 = v8726;

    // 0x14208ba31: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t874;
    *(uint8_t*)0x7fff001fedbe = t875;
    *(uint8_t*)0x7fff001fedbd = t876;
    *(uint8_t*)0x7fff001fedbc = t877;
    *(uint8_t*)0x7fff001fedbb = t878;
    *(uint8_t*)0x7fff001fedba = t879;
    *(uint8_t*)0x7fff001fedb9 = t880;
    *(uint64_t*)0x7fff001fedb8 = v8756;

    // 0x14208ba42: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8775;

    // 0x14208ba4c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t881;
    *(uint8_t*)0x7fff001fedf6 = t882;
    *(uint8_t*)0x7fff001fedf5 = t883;
    *(uint8_t*)0x7fff001fedf4 = t884;
    *(uint8_t*)0x7fff001fedf3 = t670;
    *(uint8_t*)0x7fff001fedf2 = t671;
    *(uint8_t*)0x7fff001fedf1 = t672;
    *(uint64_t*)0x7fff001fedf0 = v8793;

    // 0x14208ba58: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8813;

    // 0x14208baa5: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t885;
    *(uint8_t*)0x7fff001fee46 = t886;
    *(uint8_t*)0x7fff001fee45 = t887;
    *(uint8_t*)0x7fff001fee44 = t888;
    *(uint8_t*)0x7fff001fee43 = t889;
    *(uint8_t*)0x7fff001fee42 = t890;
    *(uint8_t*)0x7fff001fee41 = t891;
    *(uint64_t*)0x7fff001fee40 = v8929;

    // 0x14208baa8: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t892;
    *(uint8_t*)0x7fff001fee4e = t893;
    *(uint8_t*)0x7fff001fee4d = t894;
    *(uint8_t*)0x7fff001fee4c = t895;
    *(uint8_t*)0x7fff001fee4b = t896;
    *(uint8_t*)0x7fff001fee4a = t897;
    *(uint8_t*)0x7fff001fee49 = t898;
    *(uint64_t*)0x7fff001fee48 = v8919;

    // 0x14208bb94: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9144;

    // 0x14208bb9c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9159;

    // 0x14208bbb1: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t899;
    *(uint8_t*)0x7fff001fee76 = t900;
    *(uint8_t*)0x7fff001fee75 = t901;
    *(uint8_t*)0x7fff001fee74 = t902;
    *(uint8_t*)0x7fff001fee73 = t903;
    *(uint8_t*)0x7fff001fee72 = t904;
    *(uint8_t*)0x7fff001fee71 = t905;
    *(uint64_t*)0x7fff001fee70 = v9185;

    // 0x14208bbdb: mov qword ptr [rdx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t906;
    *(uint8_t*)0x7fff001fee8e = t907;
    *(uint8_t*)0x7fff001fee8d = t908;
    *(uint8_t*)0x7fff001fee8c = t909;
    *(uint8_t*)0x7fff001fee8b = t910;
    *(uint8_t*)0x7fff001fee8a = t911;
    *(uint8_t*)0x7fff001fee89 = t912;
    *(uint64_t*)0x7fff001fee88 = v9224;

    // 0x14208bbfb: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t913;
    *(uint8_t*)0x7fff001feece = t914;
    *(uint8_t*)0x7fff001feecd = t915;
    *(uint8_t*)0x7fff001feecc = t916;
    *(uint8_t*)0x7fff001feecb = t917;
    *(uint8_t*)0x7fff001feeca = t918;
    *(uint8_t*)0x7fff001feec9 = t919;
    *(uint64_t*)0x7fff001feec8 = v9251;

    // 0x14208bc25: mov qword ptr [rdx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t920;
    *(uint8_t*)0x7fff001fef36 = t921;
    *(uint8_t*)0x7fff001fef35 = t922;
    *(uint8_t*)0x7fff001fef34 = t923;
    *(uint8_t*)0x7fff001fef33 = t924;
    *(uint8_t*)0x7fff001fef32 = t925;
    *(uint8_t*)0x7fff001fef31 = t926;
    *(uint64_t*)0x7fff001fef30 = v9304;

    // 0x14208bc78: mov qword ptr [rdx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t927;
    *(uint8_t*)0x7fff001fef46 = t928;
    *(uint8_t*)0x7fff001fef45 = t929;
    *(uint8_t*)0x7fff001fef44 = t930;
    *(uint8_t*)0x7fff001fef43 = t931;
    *(uint8_t*)0x7fff001fef42 = t932;
    *(uint8_t*)0x7fff001fef41 = t933;
    *(uint64_t*)0x7fff001fef40 = v9379;

    // 0x14208bcc9: mov qword ptr [rdx + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9466;

    // 0x14208bd1a: mov qword ptr [rdx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t934;
    *(uint8_t*)0x7fff001fef66 = t935;
    *(uint8_t*)0x7fff001fef65 = t936;
    *(uint8_t*)0x7fff001fef64 = t937;
    *(uint8_t*)0x7fff001fef63 = t938;
    *(uint8_t*)0x7fff001fef62 = t939;
    *(uint8_t*)0x7fff001fef61 = t940;
    *(uint64_t*)0x7fff001fef60 = v9543;

    // 0x14208bd68: mov qword ptr [rdx + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t941;
    *(uint8_t*)0x7fff001fef6e = t942;
    *(uint8_t*)0x7fff001fef6d = t943;
    *(uint8_t*)0x7fff001fef6c = t944;
    *(uint8_t*)0x7fff001fef6b = t945;
    *(uint8_t*)0x7fff001fef6a = t946;
    *(uint8_t*)0x7fff001fef69 = t947;
    *(uint64_t*)0x7fff001fef68 = v9640;

    // 0x14208bd76: mov qword ptr [rdx + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t948;
    *(uint8_t*)0x7fff001fef96 = t949;
    *(uint8_t*)0x7fff001fef95 = t950;
    *(uint8_t*)0x7fff001fef94 = t951;
    *(uint8_t*)0x7fff001fef93 = t952;
    *(uint8_t*)0x7fff001fef92 = t953;
    *(uint8_t*)0x7fff001fef91 = t954;
    *(uint64_t*)0x7fff001fef90 = v9659;

    // 0x14208bd94: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t955;
    *(uint8_t*)0x7fff001fefb6 = t956;
    *(uint8_t*)0x7fff001fefb5 = t957;
    *(uint8_t*)0x7fff001fefb4 = t958;
    *(uint8_t*)0x7fff001fefb3 = t959;
    *(uint8_t*)0x7fff001fefb2 = t960;
    *(uint8_t*)0x7fff001fefb1 = t961;
    *(uint64_t*)0x7fff001fefb0 = v9696;

    // 0x14208bdd9: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t962;
    *(uint8_t*)0x7fff001fefde = t963;
    *(uint8_t*)0x7fff001fefdd = t964;
    *(uint8_t*)0x7fff001fefdc = t965;
    *(uint8_t*)0x7fff001fefdb = t966;
    *(uint8_t*)0x7fff001fefda = t967;
    *(uint8_t*)0x7fff001fefd9 = t968;
    *(uint64_t*)0x7fff001fefd8 = v9771;

    // 0x140485f26: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140485f2b;

    // 0x140485f33: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140485f37;

    // 0x7d08dd05468963aa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t969;
    *(uint8_t*)0x7d08dd05468963aa = t969;

    // 0x7d08dd05468963ac: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t970;
    *(uint8_t*)0x7d08dd05468963aa = t970;

    // 0x7d08dd05468963ae: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t971;
    *(uint8_t*)0x7d08dd05468963aa = t971;

    // 0x7d08dd05468963b0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t972;
    *(uint8_t*)0x7d08dd05468963aa = t972;

    // 0x7d08dd05468963b2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t973;
    *(uint8_t*)0x7d08dd05468963aa = t973;

    // 0x7d08dd05468963b4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t974;
    *(uint8_t*)0x7d08dd05468963aa = t974;

    // 0x7d08dd05468963b6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t975;
    *(uint8_t*)0x7d08dd05468963aa = t975;

    // 0x7d08dd05468963b8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t976;
    *(uint8_t*)0x7d08dd05468963aa = t976;

    // 0x7d08dd05468963ba: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t977;
    *(uint8_t*)0x7d08dd05468963aa = t977;

    // 0x7d08dd05468963bc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t978;
    *(uint8_t*)0x7d08dd05468963aa = t978;

    // 0x7d08dd05468963be: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t979;
    *(uint8_t*)0x7d08dd05468963aa = t979;

    // 0x7d08dd05468963c0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t980;
    *(uint8_t*)0x7d08dd05468963aa = t980;

    // 0x7d08dd05468963c2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t981;
    *(uint8_t*)0x7d08dd05468963aa = t981;

    // 0x7d08dd05468963c4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t982;
    *(uint8_t*)0x7d08dd05468963aa = t982;

    // 0x7d08dd05468963c6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t983;
    *(uint8_t*)0x7d08dd05468963aa = t983;

    // 0x7d08dd05468963c8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t984;
    *(uint8_t*)0x7d08dd05468963aa = t984;

    // 0x7d08dd05468963ca: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t985;
    *(uint8_t*)0x7d08dd05468963aa = t985;

    // 0x7d08dd05468963cc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t986;
    *(uint8_t*)0x7d08dd05468963aa = t986;

    // 0x7d08dd05468963ce: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t987;
    *(uint8_t*)0x7d08dd05468963aa = t987;

    // 0x7d08dd05468963d0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t988;
    *(uint8_t*)0x7d08dd05468963aa = t988;

    // 0x7d08dd05468963d2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t989;
    *(uint8_t*)0x7d08dd05468963aa = t989;

    // 0x7d08dd05468963d4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t990;
    *(uint8_t*)0x7d08dd05468963aa = t990;

    // 0x7d08dd05468963d6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t991;
    *(uint8_t*)0x7d08dd05468963aa = t991;

    // 0x7d08dd05468963d8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t992;
    *(uint8_t*)0x7d08dd05468963aa = t992;

    // 0x7d08dd05468963da: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t993;
    *(uint8_t*)0x7d08dd05468963aa = t993;

    // 0x7d08dd05468963dc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t994;
    *(uint8_t*)0x7d08dd05468963aa = t994;

    // 0x7d08dd05468963de: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t995;
    *(uint8_t*)0x7d08dd05468963aa = t995;

    // 0x7d08dd05468963e0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t996;
    *(uint8_t*)0x7d08dd05468963aa = t996;

    // 0x7d08dd05468963e2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t997;
    *(uint8_t*)0x7d08dd05468963aa = t997;

    // 0x7d08dd05468963e4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t998;
    *(uint8_t*)0x7d08dd05468963aa = t998;

    // 0x7d08dd05468963e6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t999;
    *(uint8_t*)0x7d08dd05468963aa = t999;

    // 0x7d08dd05468963e8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1000;
    *(uint8_t*)0x7d08dd05468963aa = t1000;

    // 0x7d08dd05468963ea: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1001;
    *(uint8_t*)0x7d08dd05468963aa = t1001;

    // 0x7d08dd05468963ec: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1002;
    *(uint8_t*)0x7d08dd05468963aa = t1002;

    // 0x7d08dd05468963ee: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1003;
    *(uint8_t*)0x7d08dd05468963aa = t1003;

    // 0x7d08dd05468963f0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1004;
    *(uint8_t*)0x7d08dd05468963aa = t1004;

    // 0x7d08dd05468963f2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1005;
    *(uint8_t*)0x7d08dd05468963aa = t1005;

    // 0x7d08dd05468963f4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1006;
    *(uint8_t*)0x7d08dd05468963aa = t1006;

    // 0x7d08dd05468963f6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1007;
    *(uint8_t*)0x7d08dd05468963aa = t1007;

    // 0x7d08dd05468963f8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1008;
    *(uint8_t*)0x7d08dd05468963aa = t1008;

    // 0x7d08dd05468963fa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1009;
    *(uint8_t*)0x7d08dd05468963aa = t1009;

    // 0x7d08dd05468963fc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1010;
    *(uint8_t*)0x7d08dd05468963aa = t1010;

    // 0x7d08dd05468963fe: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1011;
    *(uint8_t*)0x7d08dd05468963aa = t1011;
```
